#!/usr/bin/env python3
"""
Zero-Dependency Verified Literature Search & Citation Checker (lit_fetch.py).

Queries live open APIs (arXiv, OpenAlex, Semantic Scholar, CrossRef) using Python
standard library only so papers are never fabricated from memory.
"""

import argparse
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from typing import Any, Dict, List, Optional


USER_AGENT = "codex-research-lit-fetch/2.0 (mailto:research@local)"
ATOM_NS = {"atom": "http://www.w3.org/2005/Atom"}


def http_get(url: str, timeout: int = 20) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="replace")


def parse_arxiv_feed(xml_text: str) -> List[Dict[str, Any]]:
    root = ET.fromstring(xml_text)
    items: List[Dict[str, Any]] = []
    for entry in root.findall("atom:entry", ATOM_NS):
        id_url = (entry.findtext("atom:id", "", ATOM_NS) or "").strip()
        arxiv_id = id_url.rsplit("/", 1)[-1] if id_url else ""
        title = " ".join((entry.findtext("atom:title", "", ATOM_NS) or "").split())
        summary = " ".join((entry.findtext("atom:summary", "", ATOM_NS) or "").split())
        published = (entry.findtext("atom:published", "", ATOM_NS) or "")[:10]
        authors = [
            " ".join((a.findtext("atom:name", "", ATOM_NS) or "").split())
            for a in entry.findall("atom:author", ATOM_NS)
        ]
        if title:
            items.append(
                {
                    "source": "arxiv",
                    "arxiv_id": arxiv_id,
                    "title": title,
                    "authors": authors[:6],
                    "published": published,
                    "url": id_url,
                    "abstract": summary[:450],
                }
            )
    return items


def cmd_arxiv(args: argparse.Namespace) -> int:
    q = urllib.parse.quote(f"all:{args.query}")
    url = (
        f"https://export.arxiv.org/api/query?search_query={q}"
        f"&start=0&max_results={args.limit}&sortBy={args.sort}&sortOrder=descending"
    )
    xml_text = http_get(url, timeout=args.timeout)
    items = parse_arxiv_feed(xml_text)
    print(json.dumps({"query": args.query, "count": len(items), "results": items}, indent=2, ensure_ascii=False))
    return 0


def cmd_openalex(args: argparse.Namespace) -> int:
    params = urllib.parse.urlencode(
        {
            "search": args.query,
            "per-page": args.limit,
            "sort": "cited_by_count:desc" if args.sort == "citations" else "relevance_score:desc",
        }
    )
    url = f"https://api.openalex.org/works?{params}"
    data = json.loads(http_get(url, timeout=args.timeout))
    items: List[Dict[str, Any]] = []
    for w in data.get("results", []):
        loc = w.get("primary_location") or {}
        src = loc.get("source") or {}
        auths = [
            (a.get("author") or {}).get("display_name", "")
            for a in (w.get("authorships") or [])[:6]
        ]
        items.append(
            {
                "source": "openalex",
                "title": w.get("display_name"),
                "year": w.get("publication_year"),
                "venue": src.get("display_name"),
                "cited_by_count": w.get("cited_by_count"),
                "authors": [a for a in auths if a],
                "doi": w.get("doi"),
                "url": loc.get("landing_page_url") or w.get("id"),
            }
        )
    print(json.dumps({"query": args.query, "count": len(items), "results": items}, indent=2, ensure_ascii=False))
    return 0


def cmd_s2(args: argparse.Namespace) -> int:
    params = urllib.parse.urlencode(
        {
            "query": args.query,
            "limit": args.limit,
            "fields": "title,year,venue,citationCount,authors,externalIds,url,tldr",
        }
    )
    url = f"https://api.semanticscholar.org/graph/v1/paper/search?{params}"
    try:
        data = json.loads(http_get(url, timeout=args.timeout))
    except urllib.error.HTTPError as exc:
        if exc.code == 429:
            print(
                json.dumps(
                    {
                        "query": args.query,
                        "error": "Semantic Scholar rate-limited (HTTP 429). Use `openalex` or `arxiv` instead.",
                        "results": [],
                    },
                    indent=2,
                )
            )
            return 0
        raise

    items: List[Dict[str, Any]] = []
    for p in data.get("data", []):
        ext = p.get("externalIds") or {}
        tldr = (p.get("tldr") or {}).get("text") if isinstance(p.get("tldr"), dict) else None
        items.append(
            {
                "source": "semantic_scholar",
                "title": p.get("title"),
                "year": p.get("year"),
                "venue": p.get("venue"),
                "citation_count": p.get("citationCount"),
                "authors": [a.get("name") for a in (p.get("authors") or [])[:6] if a.get("name")],
                "arxiv_id": ext.get("ArXiv"),
                "doi": ext.get("DOI"),
                "url": p.get("url"),
                "tldr": tldr,
            }
        )
    print(json.dumps({"query": args.query, "count": len(items), "results": items}, indent=2, ensure_ascii=False))
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    if args.arxiv:
        clean_id = args.arxiv.strip().replace("arXiv:", "")
        url = f"https://export.arxiv.org/api/query?id_list={urllib.parse.quote(clean_id)}"
        items = parse_arxiv_feed(http_get(url, timeout=args.timeout))
        if items and items[0].get("title"):
            print(json.dumps({"status": "VERIFIED", "match": items[0]}, indent=2, ensure_ascii=False))
            return 0
        print(json.dumps({"status": "NOT_FOUND", "arxiv_id": clean_id}, indent=2))
        return 1

    if args.doi:
        clean_doi = args.doi.strip().replace("https://doi.org/", "")
        url = f"https://api.crossref.org/works/{urllib.parse.quote(clean_doi)}"
        try:
            data = json.loads(http_get(url, timeout=args.timeout)).get("message", {})
            titles = data.get("title") or []
            print(
                json.dumps(
                    {
                        "status": "VERIFIED",
                        "match": {
                            "source": "crossref",
                            "doi": clean_doi,
                            "title": titles[0] if titles else None,
                            "venue": (data.get("container-title") or [None])[0],
                            "year": ((data.get("issued") or {}).get("date-parts") or [[None]])[0][0],
                        },
                    },
                    indent=2,
                    ensure_ascii=False,
                )
            )
            return 0
        except urllib.error.HTTPError:
            print(json.dumps({"status": "NOT_FOUND", "doi": clean_doi}, indent=2))
            return 1

    if args.title:
        params = urllib.parse.urlencode({"search": args.title, "per-page": 3})
        url = f"https://api.openalex.org/works?{params}"
        data = json.loads(http_get(url, timeout=args.timeout))
        target_norm = " ".join(args.title.lower().split())
        for w in data.get("results", []):
            cand = " ".join((w.get("display_name") or "").lower().split())
            if cand == target_norm or (target_norm in cand) or (cand in target_norm and len(cand) > 15):
                loc = w.get("primary_location") or {}
                src = loc.get("source") or {}
                print(
                    json.dumps(
                        {
                            "status": "VERIFIED",
                            "match": {
                                "source": "openalex",
                                "title": w.get("display_name"),
                                "year": w.get("publication_year"),
                                "venue": src.get("display_name"),
                                "doi": w.get("doi"),
                                "cited_by_count": w.get("cited_by_count"),
                            },
                        },
                        indent=2,
                        ensure_ascii=False,
                    )
                )
                return 0
        print(json.dumps({"status": "NOT_FOUND", "title": args.title}, indent=2, ensure_ascii=False))
        return 1

    raise ValueError("Provide one of --arxiv, --doi, or --title.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lit_fetch.py",
        description="Zero-dependency live literature search & citation verifier",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_ax = sub.add_parser("arxiv", help="Search arXiv Atom API")
    p_ax.add_argument("query")
    p_ax.add_argument("--limit", type=int, default=8)
    p_ax.add_argument("--sort", choices=("relevance", "submittedDate", "lastUpdatedDate"), default="relevance")
    p_ax.add_argument("--timeout", type=int, default=20)
    p_ax.set_defaults(func=cmd_arxiv)

    p_oa = sub.add_parser("openalex", help="Search OpenAlex API")
    p_oa.add_argument("query")
    p_oa.add_argument("--limit", type=int, default=8)
    p_oa.add_argument("--sort", choices=("relevance", "citations"), default="relevance")
    p_oa.add_argument("--timeout", type=int, default=20)
    p_oa.set_defaults(func=cmd_openalex)

    p_s2 = sub.add_parser("s2", help="Search Semantic Scholar API")
    p_s2.add_argument("query")
    p_s2.add_argument("--limit", type=int, default=8)
    p_s2.add_argument("--timeout", type=int, default=20)
    p_s2.set_defaults(func=cmd_s2)

    p_v = sub.add_parser("verify", help="Verify a paper exists by arXiv ID, DOI, or title")
    p_v.add_argument("--arxiv")
    p_v.add_argument("--doi")
    p_v.add_argument("--title")
    p_v.add_argument("--timeout", type=int, default=20)
    p_v.set_defaults(func=cmd_verify)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        return args.func(args)
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
