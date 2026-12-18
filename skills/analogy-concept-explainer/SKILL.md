---
name: analogy-concept-explainer
description: Turn complex technical, AI, math, or engineering concepts into crystal-clear, analogy-driven explainer articles and study notes that anyone grasps in minutes. Combines concrete mental models, side-by-side numeric comparisons, plain-language formula breakdowns, a 16:9 editorial infographic, and optional direct Notion publishing. Use when asked to "用类比讲懂 X", "写一篇类比学习文章", "通俗解释 X 原理", "把 X 讲明白并配图/写进 Notion", or whenever breaking down an intimidating concept for deep intuitive understanding.
---

# Analogy Concept Explainer（类比学习文章生成器）

Transform intimidating technical concepts (AI/LLM, systems, algorithms, math, protocols) into vivid, accurate, zero-jargon explainer articles that make readers say "原来这么简单！" — while staying 100% technically faithful.

## Output Modes & Trigger Rules（3 种模式触发判定线）

Select ONE mode automatically based on user intent:

1. **速懂模式（Quick Chat，默认）**：用户在日常聊天中随口问“X 是啥 / 用类比讲懂 X”且未要求长文或沉淀。
   - 篇幅控制在 **~300 字**，结构：`一句话定锚 → 核心生活类比（含边界）→ 1 组真账对比 → 1 个易混坑`。不主动生成图片。
2. **完整笔记模式（Full Study Note）**：用户明确提到“写文章 / 完整笔记 / 写进 Notion / 博客 / 深度学习 / 配图”。
   - 严格按下方 **7 步蓝图** 产出（必须包含数字对比表与参数速查表）。仅当用户要求配图或导出 Notion/博客时生成 16:9 信息图。
3. **互动教学模式（Interactive Coaching）**：用户提到“考考我 / 陪学 / 我还没学会 / 一步步教”。
   - 每次只讲 **1 块核心**，末尾附 1 道 10 秒生活场景自测题，等用户回答确认消化后再推进下一块（不把整篇 7 步一次倒完）。

---

## Analogy Quality Gate（类比 4 关硬门禁）

Every explainer MUST pass all 4 gates before output:

1. **零门槛日常物**：只选人人见过的实物/场景（快递、查字典、便利贴、开卷考试），禁止用冷门概念解释冷门概念。
2. **因果结构 1-to-1 对齐**：核心机制的输入、瓶颈、收益必须逐一对应，不能只图表面像。
3. **标明真实边界**：用 1 句话点破“类比到此为止，真实机制的特有局限/差异是 XX”，确保因果关系真正属于真实机制而非类比物本身。
4. **零未解释行话偷渡 + 数字/硬件事实自检**：
   - 首次出现的缩写或术语（如 `FP16`、`Embedding`、`Rerank`、`Top-K`）必须随手翻成大白话，**禁止引用外部对话暗号**（确保单篇自洽）。
   - 写数字和硬件例子前自检量级与兼容性（例如：FP16 仅 3~4 位有效数字，量 1.75m 身高最小刻度是 `1mm` 而非 `0.0001mm`；Colab T4 不支持原生 `BF16`；区分“全量重建索引”与“单文档增量更新”）。

---

## The 7-Part Explainer Blueprint（完整笔记模式）

Follow this exact order (**先懂比方，再算真账**):

### 1. One-Sentence Anchor（一句话定锚）
Give the entire essence in 1–2 plain sentences up front. Never open with textbook definitions ("X 是一种基于……的范式") or AI filler ("值得注意的是 / 总而言之").

### 2. Ground the Raw Object or Pain Point（先看原对象 / 原痛点）
- **静态对象类概念**（如权重矩阵、Tokenizer）：把抽象名词翻译成具体数字/形状（例如“`4096 × 4096` = 1,677 万个数字的大表格”）。
- **动态流程/架构类概念**（如 RAG、KV Cache）：用 2 句话钉死原始痛点（没有它时，系统具体在哪一步卡死或瞎编）。

### 3. The Killer Everyday Analogy（先核心生活类比 + 1-to-1 映射 + 边界）
Pick **ONE** vivid analogy, map every moving part 1-to-1, and end with a 1-sentence **类比边界**.

### 4. Contrast Old vs New with Real Numbers（算一笔真账 — 必须用 Markdown 表格）
Place the naive/old approach and the target mechanism side by side in a 3–4 column Markdown table with real numbers (memory, cost, latency, or accuracy) — never vague words like "大幅提升".

### 5. Core Mechanism / Formula in Plain Language（核心公式或 3–5 步人话流程）
Include at most **ONE** core equation or **3–5 step** dataflow, with every symbol/step translated into plain speech right underneath.

### 6. Top Misconception / X vs Y（最容易搞混的 1 个坑）
Call out the #1 mistake practitioners make and separate the two most-confused concepts in 1–2 punchy lines (e.g., "RAG 管考场带什么参考书，微调管怎么答题和说话风格").

### 7. Practical Payoffs + Parameter Cheat Sheet（实战好处 + 参数速查表 — 必须用 Markdown 表格）
- 2–3 concrete engineering payoffs.
- Compact 3–5 row Markdown table of knobs the reader will actually tune: **参数名 | 大白话含义 + 调大/调小会怎样 | 常用起点**（不只给默认值，要说明调偏了会出什么现象）。

---

## Visual Infographic Standard（配图规范）

Trigger ONLY when the user asks for an illustration, cover, or Notion/blog export:

1. **Generate a 16:9 editorial technical diagram** using whatever image-generation tool/subagent is available in the current host environment (if none is available, output a crisp Mermaid/HTML diagram instead):
   - **Aesthetic**: Clean light-cream editorial tech diagram, crisp typography, generous whitespace, high contrast, zero clutter.
   - **Layout**: Left-to-right flow (`输入` → `核心对比/机制` → `最终输出`), cool slate blue = frozen/old, warm coral/amber = trainable/new.
   - **Dual labeling**: Pair exact numbers/dimensions with short analogy tags, plus a 3-badge takeaway strip at the bottom.
2. **Mandatory visual QA**: Inspect the generated image before delivery to confirm every Chinese/English label, number, and equation is sharp and typo-free. Regenerate if any text is garbled.

---

## Optional Notion Publishing Standard（写入 Notion 规范）

Use the bundled zero-dependency script `<SKILL_DIR>/scripts/publish_notion.py` (resolve `<SKILL_DIR>` to this skill's absolute directory):

1. **Token handling**: Retrieve the Notion Integration Token from a secure secret store (e.g., KeyBox or host secret-prompt tool) into a temporary file or `NOTION_TOKEN` env var. Never ask for or print plaintext tokens in chat.
2. **Find target parent page**:
   ```bash
   python3 <SKILL_DIR>/scripts/publish_notion.py --token-file <secret_file> --search "大模型"
   ```
3. **Upload image + create page in one shot** (uses Notion `/v1/file_uploads` and converts headings, callouts, fenced code blocks, nested lists, tables, inline/block equations, links, and bold/code spans into native Notion blocks):
   ```bash
   python3 <SKILL_DIR>/scripts/publish_notion.py \
     --token-file <secret_file> \
     --parent-id <parent_page_id> \
     --title "<文章标题>" \
     --icon "🧩" \
     --image <path/to/infographic.jpg> \
     --image-caption "<图注>" \
     --markdown <path/to/article.md>
   ```

---

## Proven Analogy Patterns（持续沉淀库）

> **Guardrail**: Do NOT edit this file during normal Q&A. Only append a 1-line entry when the user explicitly asks to distill/update this skill.

| Concept | Everyday Analogy | Core 1-to-1 Mapping |
| --- | --- | --- |
| **Tokenizer** | 固定编号的密码本 | 文本切块 → 查表变数字；中文词收得少 → 被迫拆底层字节更费 Token |
| **Self-Attention & Causal Mask** | 图书馆查资料 + 防抄答案眼罩 | Query 提问 / Key 标签 / Value 内容；下三角遮罩禁止往右偷看未来词 |
| **Learning Rate** | 蒙眼走下山谷找最低点 | 梯度 = 坡度方向，学习率 = 每一步迈多大（太大跨过谷底震荡，太小挪不动） |
| **Overfitting（过拟合）** | 死背 10 套模拟卷答案 | 练习题（Train Loss）满分，一遇新考卷（Val Loss）直接反弹抓瞎 |
| **LoRA 微调** | 《百科全书》贴透明修正贴纸 | 原书 $W$ 冻住不撕，只改极薄贴纸 $A \times B$（<1% 参数），输出叠加 $Wx + (BA)x$ |
| **RAG** | 带“语义书签”的开卷考试 | 提问时先挑最像的 Top-K 卡片贴进考卷再答题；边界：语义像≠逻辑真对口 |
| **QLoRA 4-bit 量化** | 65,536 格细卷尺 → 16 档非均匀粗尺 | 原底座 4-bit 省显存，算到当前层临时反量化回 16-bit 算完即扔 |
