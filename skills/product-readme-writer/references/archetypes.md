# 7 Product Archetype Blueprints

Use this reference after selecting the primary archetype (A–G) in `SKILL.md`. Omit any section that has no real backing in the repository (never invent features or screenshots).

---

## A. 原生终端应用（iOS / macOS / Desktop App）

**适用**：SwiftUI iOS/macOS App、Electron/Tauri 桌面应用。

**推荐骨架**：
1. **Hero**：应用图标（`<img width="72">`）+ 应用名 + 一句话定位 + 语言切换 + 精简徽章（Platform / OS Version / Release / License）+ 主 CTA（App Store / Download DMG / Homebrew Cask）
2. **首屏主图**：1 张高质感界面图（优先 `<picture>` 亮暗双主题）或 2–3 张并排表格截图 / 核心交互 GIF
3. **Why（痛点）**：2–3 句话讲清楚现有方案哪里难用、你为什么做它
4. **Core Features**：3–5 个可扫描特性块（短标题 + 1 句结果导向说明 + 必要配图）
5. **Install / Download**：
   - App Store 链接 / TestFlight / GitHub Releases `.dmg`
   - Homebrew Cask（如有：`brew install --cask ...`）
   - 明确系统版本要求（如 `macOS 14+`、`iOS 17+`）
6. **Permissions & Privacy（高转化信任项）**：说明数据是否 100% 本地 / iCloud 同步、为什么申请某个系统权限（辅助功能 / 录屏 / 相机）、是否收集遥测
7. **Build from Source（开源项）**：Xcode / SwiftPM / Tauri 构建命令（放 `<details>` 折叠免打扰普通用户）
8. **Roadmap / Feedback / License**

---

## B. Web SaaS / 自托管应用（Next.js / Full-Stack / Docker）

**适用**：独立 SaaS、开源可自托管 Web 应用、带后端/数据库的全栈产品。

**推荐骨架**：
1. **Hero**：Logo + 名称 + 一句话定位 + Live Demo 链接 + 精简徽章（CI / Deploy / License / Stack）
2. **Hero Screenshot / Demo GIF**：产品主工作台真实截图（支持 `<picture>` 亮暗切换）
3. **Key Capabilities**：3–5 条核心功能（带真实指标或截图）
4. **Architecture（选填但极加分）**：简洁 Mermaid 流程图（≤ 8 节点，展示前端 / API / DB / AI / Webhook 关系）
5. **Quick Deploy（1 键上线）**：
   - Deploy with Vercel 按钮 或 `docker compose up -d`
6. **Local Development**：
   - 前置要求（Node / pnpm / Docker / Postgres 等）
   - 3–4 行可复制命令（clone → install → `.env` → dev）
7. **Environment Variables**：用 `<details><summary>Environment Variables</summary>` 包裹表格（Variable | Required | Default | Description）
8. **Tech Stack / Security / Contributing / License**

---

## C. CLI 命令行工具（Go / Rust / Node / Python）

**适用**：开发者终端工具、脚手架、自动化命令行程序。

**推荐骨架**：
1. **Hero**：名称 + 一句话定位 + 精简徽章（Release / Homebrew or npm / CI / License）
2. **Terminal Demo**：1 张终端录屏 GIF（VHS / asciinema）或一段极干净的真实命令行输入 + stdout 输出块
3. **Install**：按主流包管理器列出（Homebrew / npm / Cargo / pipx / `curl` 二进制），每条命令经仓库核实
4. **Quick Start（30 秒跑通）**：最常用的 2–3 条真实命令（含管道/CI 组合用法）
5. **Commands & Flags**：核心子命令表格，完整 `--help` 或全部 flags 放 `<details>` 折叠
6. **Configuration & Shell Completion**：配置文件路径（如 `~/.config/<tool>/config.toml`）、环境变量、zsh/bash/fish 补全命令
7. **Why This vs Alternatives（选填）**：3–5 行诚实对比表
8. **Contributing / License**

---

## D. SDK / 库 / 框架（npm / PyPI / SwiftPM / Crate）

**适用**：供开发者 `import` 调用的代码库、UI 组件库、底层引擎。

**推荐骨架**：
1. **Hero**：名称 + 一句话定位 + 精简徽章（npm/PyPI Version / Minzipped Size / CI / Coverage or TypeScript / License）
2. **30-Second Quick Start**：安装命令 + 10–20 行带完整类型的最小可运行代码 + 实际输出
3. **Why（诚实对比表）**：对比 2–3 个主流替代品（尺寸、特性、适用边界——如实写出不适合的场景）
4. **Core API**：按使用频率列出 3–5 个核心函数/组件及简短示例，长参数说明折叠或链接 `docs/`
5. **Runtime & Compatibility**：Node / Browser / Edge / Swift / Python 版本支持矩阵
6. **Benchmarks（如有真实数据）**：标明测试环境与复现命令，无实测数据绝不编造
7. **Contributing / License**

---

## E. AI Agent / Skill / MCP Server

**适用**：`SKILL.md` 技能库、MCP 服务器、Agent 工作流工具。

**推荐骨架**：
1. **Hero**：名称 + 一句话定位 + 语言切换 + 精简徽章（Validate CI / Release / License / Skills Count / Multi-Platform）
2. **Quick Install（多入口）**：按推荐顺序给 2–3 种安装方式（Universal `npx skills add` / Claude Plugin Marketplace / `install.sh` / MCP JSON snippet）
3. **Platform Compatibility Matrix**：表格标明 Claude Code / Codex / Cursor / OpenCode / Antigravity / Windsurf 路径与参数
4. **Included Tools / Skills**：按场景分组表格（名称直链 + 一句话能力与触发时机）
5. **Example Prompt & Output**：展示 1–2 个真实提问与 Agent 产出结构
6. **Security & Privacy Boundaries**：明确是否接触密钥/网络/本地写操作（零明文、只读等）
7. **Updating / Contributing / License**

---

## F. 浏览器扩展 / IDE 插件（Chrome / VS Code / Raycast）

**适用**：Chrome/Edge/Firefox/Safari 扩展、VS Code/Cursor 插件、Raycast Extension。

**推荐骨架**：
1. **Hero**：图标 + 名称 + 一句话定位 + 商店直达链接（Chrome Web Store / VS Code Marketplace / Raycast Store）+ 精简徽章
2. **Workflow GIF**：5–10 秒动图直接展示「触发 → 执行 → 结果」
3. **Core Features & Shortcuts**：特性列表 + 快捷键速查表（macOS / Windows）
4. **Install**：
   - 商店一键安装
   - 本地开发者模式安装（`Load Unpacked` / `.vsix` 步骤）
5. **Permissions Explained（转化关键）**：逐条解释 `manifest.json` 里申请的每个权限用途，打消隐私顾虑
6. **Development / Privacy Policy / License**

---

## G. 模板 / Starter Kit / 策展合集（Boilerplate / Awesome List）

**适用**：项目脚手架模板（如 `ios-indie-starter`、`nextjs-saas-starter`）、高质量资源策展仓库。

**推荐骨架**：
1. **Hero**：名称 + 一句话定位（能帮你省掉几天重复搭架子）+ `Use this template` CTA + 精简徽章
2. **What's Included**：清晰列出开箱自带的核心模块（Auth / Billing / Theme / CI / StoreKit 等）
3. **Project Structure**：精简目录树（只列关键目录与职责注释）
4. **1-Minute Bootstrap**：从克隆/模板创建到跑起来的 3 步命令
5. **Customization Checklist**：上手后需要替换的 4–6 个具体文件/配置项（如 Bundle ID、品牌色、域名、密钥）
6. **Built With This Starter（真实案例）**：用这套模板真实上线的产品列表（最强信任背书）
7. **License & Credits**
