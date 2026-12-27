# Module 05 — Zhuang Liu Lab Writing & Reporting Guide

Adapted from [zlab-princeton-internal/writing-guide](https://github.com/zlab-princeton-internal/writing-guide) (Zhuang Liu Lab @ Princeton University, by Zhuang Liu).

This reference governs **two scopes** in StarForge:
1. **All user-facing communication (`Carbon High` mandatory baseline)**: chat progress explanations, milestone briefings, daily morning/evening reports, weekly digests, and Markdown research notes (`RESEARCH_STATE.md`, `research/*.md`).
2. **Academic paper & artifact writing** (when explicitly requested by the user).

---

## Part A — Mandatory Rules for StarForge Chat Updates, Daily Reports & Weekly Digests

Every response, status update, daily report, and weekly digest sent to the user MUST follow these rules from the Zhuang Liu Lab Writing Guide:

1. **Write for the reader, never for yourself (`G.1`)**:
   - Lead with what the user needs to decide or know right now, not a chronological diary of tool calls.
   - Do **not** use unnecessary jargon or invent codenames/acronyms. When a technical term or acronym is necessary, spell it out in plain words on first use (`L.9`) and keep naming identical everywhere (`F.1`).
2. **State the core point clearly in 2–3 sentences (`G.2`)**:
   - Open every report or weekly digest with a 2–3 sentence bottom-line summary: what changed, what is verified, and what blocks or comes next.
3. **One main point per short paragraph (`S.1`, `S.2`)**:
   - Keep paragraphs short and focused so the reader can summarize each paragraph in one sentence. Split dense walls of text; merge trivial 1-line fragments.
4. **Tie numbers directly to core conclusions (`G.4`, `F.6`)**:
   - Report only metrics that answer the current scientific or engineering question. Use sensible precision (1 decimal place for percentages, e.g., `34.4%`, not `34.4128%`), and ensure 100% fidelity against raw JSON/JSONL files (post-verified by Codex CLI).
5. **Never overclaim; show failure cases & limitations plainly (`G.5`, `S.6`, `S.7`)**:
   - State sample sizes, unfinished runs, statistical limits, and failure modes explicitly. Distinguish early pilots (`n=30`) from full evaluations, and distinguish execution completion from scientific proof.
6. **Clean, restrained language & formatting (`L.1`, `L.2`, `L.4`, `L.6`, `F.2`, `F.3`, `F.4`)**:
   - Cut filler words (`L.1`) and mix short and medium sentences (`L.4`).
   - **Zero hype or self-praise (`L.2`)**: never use words like `novel`, `critical`, `great`, `突破`, `重大突破`, `坐实`, `彻底`, `完美`. Let raw numbers speak.
   - **Zero AI clichés (`L.6`)**: avoid `delve`, `underscore`, `tapestry`, `值得强调的是`, `综上所述`. Use plain, concrete wording.
   - **Avoid em-dashes (`——` / `---`, `F.2`)**: remove em-dashes from prose; use commas, periods, or colons instead.
   - **Use bold sparingly (`F.3`)**: highlight only key labels or decision anchors; never bold entire sentences or scatter bold across every phrase in a paragraph.
7. **Cross-check with more than one strong model (`LLM.3`, `LLM.4`)**:
   - Never rely on Gemini alone to certify experimental conclusions or numbers; always pair with independent Codex CLI verification (`Module 03`) before presenting results as confirmed.

---

## Part B — Complete Zhuang Liu Lab Writing Guide Reference (`README_CN.md`)

> 来源：[zlab-princeton-internal/writing-guide](https://github.com/zlab-princeton-internal/writing-guide)（相关：[Figure Guide](https://github.com/zlab-princeton-internal/figure-guide)）

### 总体原则（General Principles）
- **G.1 始终记住你是在为读者写作，不是为自己写。** 不要使用专业术语或引入新术语，除非绝对必要（大多数好论文只有一个新术语）。
- **G.2 务必非常清楚地说明你最重要的贡献是什么。** 通常应能用 2–3 句话描述清楚，不要让读者猜测或解析。
- **G.3 讲一个有矛盾的故事。** 在 motivation 部分先把读者无法回避的矛盾建立起来（现有方法不足、两个目标冲突、或常识与证据不符），再给出解决方案。
- **G.4 确保大部分实验是支撑核心贡献的证据，而不是零散的“有趣”分析。** 覆盖关键数据集、设置与核心基线，全部围绕核心论点展开。
- **G.5 不要 overclaim。** 接受较小的扎实贡献，绝不接受夸大论断；不确定时倾向严谨并加适当限定条件。

### 结构（Structure）
- **S.1** 每个段落围绕一个要点，读者应能毫不费力地用一句话总结；做不到就拆分。
- **S.2** 单栏段落通常 5–8 行，双栏最多约 14 行（不含引用）；少于 3 行则合并。
- **S.3** Abstract 控制在 18 行以内（单栏），越简练越好。
- **S.4** 不要在 Introduction 中放具体方法细节（数据版本、工具、超参数等放到方法部分）。
- **S.5** 确保核心贡献章节有足够篇幅与细节。
- **S.6** 多展示 failure cases（尤其是 VLM、VQA、生成与具身任务），帮读者看清方法实际表现与失效边界。
- **S.7** 明确讨论工作的 limitations。
- **S.8** 默认将 Related Work 放在 Conclusion 之前以保持 Introduction 到 Method 的叙事连贯。
- **S.9** Related Work 简明控制在 2–4 个扎实段落，每话题用 `\paragraph{}` 开头而非 subsection。
- **S.10** Conclusion 必须超越 Abstract，给出 Abstract 中没有的启示、解读或前瞻讨论（可用 "Conclusion and Discussion"）。
- **S.11** 方法与分析章节可使用简短具体的标题或问题句，代替笼统标签。
- **S.12** 不使用 subsubsection，也不出现只含一个 subsection 的 section。

### 语言（Language）
- **L.1** 不丢意思的前提下尽量删减冗余词句（如 "in order to" → "to"）。
- **L.2** 不用客观好词自夸贡献（如 `novel`、`critical`、`great`）；视情况可用中性词如 `new`、`comprehensive`。
- **L.3** 不允许语法、拼写或 typo 错误（包括图表 caption）。
- **L.4** 长短句混合，避免过度堆叠 `which`、`that`、`and`、`xxing` 从句，适时断句。
- **L.5** 无引用时不宣称 "commonly assumed" 或 "widely believed"。
- **L.6** 避免 AI 套话（如 `delve`、`underscore`），改用平实具体的词。
- **L.7** 每节内保持统一时态（一般现在时为主）。
- **L.8** 正式文本不使用缩略形式（`isn't` → `is not`）。
- **L.9** 缩写首次出现必须写全称，不假设读者预先知道。
- **L.10** 准确区分 "i.e.,"（即）与 "e.g.,"（例如），不混用。

### 格式（Formatting）
- **F.1** 全文命名与格式一致（如 `GPT-6` 不与 `GPT 6` 混用，`pre-training` 不与 `pretraining` 混用）。
- **F.2** 尽量不用破折号（`---` / `--` / `——`），除非绝对必要；AI 写的破折号务必清理。
- **F.3** 只在必要处使用粗体；绝不整句加粗或在一段内零散加粗多个短语。
- **F.4** 仅在句首、标题和专有名词处大写首字母，冒号、列表项与图表标签不乱用大写。
- **F.5** 段落标题统一格式，仅首词大写。
- **F.6** 使用合适精度（百分比通常保留 1 位小数，如 `81.2%`）。
- **F.7** 正文与表格内的数字数学环境格式各自全文一致。

### 排版、图表与引用（Layout, Figures, Citations, Appendix, Project, LLM, Submission, Code, Dissemination）
- **LA.1–LA.4**：消除 widow line / widow paragraph；写作期不提前为页数硬压内容；图表紧贴对应描述文字；检查自动排版后的空白间距。
- **C.1–C.10**：引用精准且全部核实真实性（不盲信 LLM 生成 bib）；正确区分 `\citet` 与 `\citep`；会议用标准 4 字母缩写、去页码卷号、有正式版用正式版；去重、留空格、按时间排序、柔和链接配色。
- **AP.1–AP.8**：Appendix 与正文同标准；不留半页大片空白；每节必须有文字说明；长附录加目录；标题用 "Appendix"。
- **P.1–P.5**：单文件 `main.tex`；方法名用 `\newcommand`；清理过时文件；配合拼写语法检查。
- **LLM.1–LLM.4**：不让 LLM 无监督直接改写全文，先提最小修改建议再人工判断；遵守投稿会议 LLM 披露规则；用强 coding agent（如 Codex）对照本指南逐条通检全文，并用多个强模型开新 session 多轮复核。
- **SUB.1–SUB.4 / CR.1–CR.4 / D.1–D.6**：会议投稿版严丝合缝贴合页数上限；投稿摘要与 PDF 一致且去 LaTeX 命令；发布前删掉全部批注与无用文件；代码仓库 README 放清核心运行命令、标题、链接与引用；传播保持克制不炒作（呼应 G.1）。
