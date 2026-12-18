---
name: product-readme-writer
description: >-
  Write, audit, or rewrite high-converting GitHub & product READMEs (English or bilingual README.md + README_zh.md)
  grounded in real repo files, CLI flags, and screenshots. Covers the 5-second Star/Install gate, 7 product archetypes
  (Native App, Web SaaS, CLI, SDK, AI Agent/MCP, Extension, Starter), GitHub-native visuals (<picture>, Mermaid, <details>),
  anti-AI-slop rules, and scripts/audit-readme.mjs. Trigger on "写 README", "优化产品 README", "双语 README",
  "write a product README", or "audit/polish README.md".
---

# product-readme-writer（高转化产品 README 写作与审计）

把一个真实代码仓库写成**开发者 5 秒内看懂、愿意点 Star 或立刻安装**的产品级 README（支持纯英文或 `README.md` + `README_zh.md` 双语同步），并内置零依赖自动化质检脚本 `scripts/audit-readme.mjs` 做客观验收。

## 核心原则

1. **严格代码锚定与隐私红线（Zero Hallucination & Privacy）**：所有安装命令、环境变量、CLI 参数、API 签名、支持平台与 License **必须直接来自仓库真实文件**。绝不编造 Star、性能基准、用户量或品牌背书；严禁把本机绝对路径（`/Users/...`）、私钥/Token、原始调试日志或内部私有测试数据写进公开 README。
2. **阅读顺序优先（Value & Proof BEFORE Internals）**：大多数仓库不是信息不够，而是**顺序错了**——访客还没搞懂产品解决什么问题，就先撞上内部术语、`Bundle ID`、目录树和一堆安装命令。正确顺序永远是：**价值主张 + 视觉证明 → 核心功能 → 下载/上手 → 隐私与信任背书 → 折叠的工程构建细节（`<details>`）**。
3. **5 秒首屏法则（Above-the-Fold Star/Install Gate）**：首屏（前 ~35–40 行）一口气给出：居中/清晰 Hero（Logo + 产品名 + 一句话价值主张）、语言切换（双语）、精简徽章（≤ 6 枚）、1 行下载/安装入口、以及一眼见真章的视觉证明。
4. **项目原生视觉系统与媒介分工（Anti-Template-Sameness）**：不要把同一套模板生搬硬套到所有仓库，直接从产品本身提取配色、排版与证明方式；同时按媒介分工，**绝不把整页做成一张无法搜索复制的长图**：
   - **GitHub-safe SVG**（纯静态路径、无 `<script>`、无外部 `<image>` URL、显式 `viewBox`）→ Hero 锁版、章节分隔、轻量架构/流程图。
   - **PNG / WebP** → 真实产品截图、设备样机、复杂视觉展示墙。
   - **GIF（仅按需启用，默认不生成）** → 5–10 秒核心交互演示（保留静态图回退）。
   - **Markdown** → 文案、可复制命令、链接、配置表与贡献指南（可搜索、可复制、好维护）。
5. **拒绝 AI 味与营销空话（Anti-AI-Slop）**：禁用 `revolutionary`、`next-gen`、`seamlessly`、`empower`、`game-changing`、`all-in-one`、`supercharge`、`leverage`、`unlock`、`赋能`、`一站式`、`颠覆性`、`全方位`、`极致体验`；用具体动作、真实数字和前后对比说话；克制 Emoji。

---

## 三种执行模式（按需求选范围，不越权改动）

| 模式 | 改动范围 | 默认不动的部分 |
| :--- | :--- | :--- |
| **Whole-README（整页重写）** | 阅读顺序、文案层级、视觉网格、双语同步与折叠工程区 | 未经确认不直接 commit / push / 发布 |
| **Asset-Only（仅出视觉素材）** | 生成项目原生 Hero SVG、架构图或可选 GIF + 嵌入片段 | 不改动现有 README 文案、顺序或链接 |
| **Read-Only Audit（只读体检）** | 运行 `audit-readme.mjs` 并输出 P0/P1 诊断报告 | 不修改仓库任何文件 |

---

## 7 类产品原型速选表（Archetype Selection）

动笔前先判断仓库属于哪一类（完整章节骨架、必填项与示例见 [references/archetypes.md](./references/archetypes.md)）：

| 代号 | 产品类型 | 典型项目 | 首屏最关键转化要素 |
| :--- | :--- | :--- | :--- |
| **A** | **原生终端应用** | iOS / macOS / Desktop App（Swift / Electron / Tauri） | 真实主图/暗黑双图 + App Store/Homebrew/DMG 下载 + 系统版本与隐私权限边界 |
| **B** | **Web SaaS / 自托管应用** | Next.js / Full-stack Web App / Docker 服务 | Live Demo + 1 键部署（Vercel/Docker Compose）+ 架构图 + 折叠 `.env` 配置表 |
| **C** | **CLI 命令行工具** | Go / Rust / Node / Python CLI | 1 行安装 + 终端 GIF/真实 stdout + 高频子命令与管道组合 + Flag 速查表 |
| **D** | **SDK / 库 / 框架** | npm / PyPI / SwiftPM / Crate 包 | Bundle size/依赖徽章 + 30 秒可运行代码（含类型）+ 诚实竞品对比表 + 核心 API |
| **E** | **AI Agent / Skill / MCP** | `SKILL.md` 集合 / MCP Server / Agent 框架 | 多平台一键安装 + 平台兼容矩阵 + 内置工具清单表 + 真实 Prompt→Output 示例 |
| **F** | **浏览器扩展 / IDE 插件** | Chrome / Safari 扩展 / VS Code / Raycast 插件 | 商店安装 + Load Unpacked + 权限最小化说明 + 快捷键表 + 核心工作流动图 |
| **G** | **模板 / Starter / 策展合集** | Boilerplate / Starter Kit / Awesome List | 开箱包含清单 + 目录树 + 1 分钟初始化命令 + 真实上线案例 + 定制替换清单 |

---

## 5 步执行流程

### Step 1：仓库盘点（Repo Grounding）
1. 读取项目清单与入口文件（`package.json`、`Cargo.toml`、`Package.swift`、`pyproject.toml`、`Dockerfile`、`docker-compose.yml`、`manifest.json`、`install.sh`、`.github/workflows/`、`LICENSE`）。
2. 扫描 `assets/`、`docs/`、`public/`、`screenshots/` 等目录，列出已有的真实图片/GIF 路径。
3. 若仓库已有 `README.md`，先运行内置质检脚本拿到**改造前基线分数与具体缺陷**（可附加 `--archetype app|saas|cli|sdk|agent|ext|template` 按原型从严校验）：
   ```bash
   node <skill-dir>/scripts/audit-readme.mjs /path/to/repo --archetype app
   ```

### Step 2：原型匹配与定位确认
1. 从 7 类原型（A–G）中选定主原型（混合项目可标“主原型 + 辅模块”，例如 `B + C`），读取 [references/archetypes.md](./references/archetypes.md) 对应骨架。
2. 决定语言策略（英文开源仓库用纯英文，中文独立开发/开源项目推荐 `README.md` + `README_zh.md` 双语同步）。
3. 写出一句话 Hook，并用「5 秒测试」自检：一个陌生开发者只读这一句，能否立刻回答“这是什么、帮我省了什么事”？

### Step 3：起草与 GitHub 原生视觉增强
按以下技巧提升可读性与质感：
- **双主题适配图片**（当仓库同时有亮/暗截图时）：
  ```html
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./docs/hero-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="./docs/hero-light.png">
    <img alt="Product screenshot" src="./docs/hero-light.png" width="100%">
  </picture>
  ```
- **架构图优先用 Mermaid**：节点标签含括号或特殊字符时务必加双引号（如 `A["Client (macOS)"] --> B["Local SQLite"]`），避免渲染报错；单图不超过 8 个节点。
- **长内容用折叠区**：完整环境变量表、多平台详细配置、FAQ 用 `<details><summary>展开查看完整配置</summary>...</details>` 收起，保持主干轻盈。
- **GitHub Alerts 克制使用**：仅在真正重要的前提或破坏性提示处使用 `> [!NOTE]` / `> [!TIP]` / `> [!WARNING]`，全文不超过 2 处。
- **短段落与扫读节奏**：每段不超过 3–4 行；每个代码块必须标注语言（`bash`、`ts`、`json` 等）且可直接复制运行（不要在可复制命令前加 `$ ` 提示符）。

### Step 4：双语同步（如需要）
- `README.md` 用地道英文重写，**不要逐字中式直译**；`README_zh.md` 用自然中文重写，**不要翻译腔**。
- 保证两份文件的章节结构（H2 数量）、命令、徽章、表格项和相对链接 100% 对齐，顶部互相提供语言切换链接。

### Step 5：自动化脚本 + 10 项人工复核验收（Verification Gate）
改完后**必须**再次运行自动化质检脚本，确认改造后分数显著提升且 **0 Error**：
```bash
node <skill-dir>/scripts/audit-readme.mjs /path/to/repo
```
同时人工快速复核：
1. **5 秒首屏过关**：标题、定位、徽章（≤ 6 枚）、首图/演示、安装/体验入口一屏可见。
2. **命令 100% 真实**：每条安装/构建/运行命令都与仓库文件核对无误，无 `$ ` 前缀。
3. **零断链与零假图**：所有相对路径文件与图片在仓库中真实存在（缺图明确标 `TODO`）。
4. **零 AI 营销词**：全文无禁词表词汇，无空泛形容词堆砌。
5. **收尾完整**：包含 License 链接、反馈/贡献入口及作者链接。

---

## 审计模式（Audit Existing README）

当用户要求“帮我看看这个 README 写得怎么样 / 审计并优化 README”时：
1. 先运行 `scripts/audit-readme.mjs` 输出客观得分 + 错误/警告清单。
2. 结合对应原型蓝图（A–G），补充人工诊断（按 `P0 必改` / `P1 增强` 列出缺失的高价值素材，如缺少首屏图、缺少对比表、安装命令过时）。
3. 输出重写方案或直接落盘更新，并附上**改造前 vs 改造后**的脚本得分对比。
