# Notion Diary Correction

使用 AI 和 Notion CLI 修改英文日记，同时保留原文，并在同一页面生成美式英语润色稿和中文改错说明。

## 功能

该 skill 会将 Notion 日记页面整理为固定结构：

1. 保留原始日记内容，不覆盖原文。
2. 添加 `Corrected Version (American English)`，用自然的美式英语润色内容。
3. 在润色稿和改错表之间添加分隔线。
4. 添加 `Detailed Corrections` 表格，使用中文解释重要的语法、词汇和表达修改。
5. 仅在用户明确要求编辑时写入 Notion 页面。

## 前置条件

- 已安装支持 Agent Skills 的 AI 工具，例如 Codex、Claude Code、OpenCode、Gemini CLI 或 Hermes Agent。
- 已安装并可运行 [`ntn`](https://developers.notion.com/cli/get-started/authentication) CLI。
- 已创建 Notion internal connection 或 personal access token，并授予它目标页面的访问权限。

## 安装

从仓库根目录安装：

```bash
./scripts/install.sh notion-diary-correction --tool codex
```

其他 AI 工具的安装命令见仓库根目录的 [README](../../README.md)，目录兼容性见 [Compatibility](../../docs/COMPATIBILITY.md)。

## 配置 Notion 环境变量

### 1. 创建并授权 Notion connection

在 Notion Creator dashboard 创建 internal connection，并在 Configuration 中启用至少读取和更新内容的能力。随后在目标页面打开 `•••` 菜单，选择 **Connections**，将该 connection 添加到页面。新建 connection 默认没有任何页面访问权限。

### 2. 设置 token

临时设置当前终端环境变量：

```zsh
export NOTION_API_TOKEN="ntn_your_token_here"
```

如果需要在 zsh 中长期使用，可将同一行写入 `~/.zshrc`，然后重新打开终端或执行：

```zsh
source ~/.zshrc
```

验证 CLI 是否能够使用 token：

```zsh
ntn doctor
ntn pages get <page-id>
```

`NOTION_API_TOKEN` 会优先于 `ntn login` 保存的凭据，适合脚本和 CI。不要把 token 写进 skill、代码、README、截图或 Git 提交；泄露后应立即在 Notion 中刷新 token。

## 如何使用

将 Notion 页面链接或 page ID 和明确的编辑请求交给 AI：

```text
使用 notion-diary-correction 处理这个页面：
https://www.notion.so/My-Diary-0123456789abcdef0123456789abcdef

保留原文，添加美式英语润色稿和中文详细改错表，并写回这个页面。
```

如果只需要查看结果而不希望修改 Notion，可以明确说明：

```text
使用 notion-diary-correction 改正这篇日记，但不要写入 Notion；请在聊天中返回结果。
```

## 使用效果

输入页面中的原文：

```text
I haven't drove my car for four days. I really like drive it.
```

处理后的页面结构：

```markdown
I haven't drove my car for four days. I really like drive it.

---

## Corrected Version (American English)

I haven't driven my car for four days. I really enjoy driving it.

---

## Detailed Corrections

| Original | Correction | Why |
| --- | --- | --- |
| I haven't drove | I haven't driven | 现在完成时使用 `have + 过去分词`，`drive` 的过去分词是 `driven`。 |
| like drive | enjoy driving | `enjoy` 后面接动名词；这里表达爱好时 `driving` 更自然。 |
```

## 常见问题

### `ntn pages get` 或 `ntn pages edit` 失败

先运行 `ntn doctor`。如果认证正常但页面仍无法读取，通常是 connection 未被添加到目标页面，或 token 没有对应的内容权限。

### 不希望 AI 自动修改页面

在请求中加入“不要写回 Notion”。该 skill 应返回格式化结果，但不会调用写入操作。

### 页面已经有旧的润色内容

先说明希望“替换现有润色和改错部分”还是“追加新的版本”。默认不应在没有明确要求时覆盖已有内容。

## 安全

Notion token 可访问被授权的页面。请遵循 Notion 的 [API key 安全建议](https://developers.notion.com/guides/get-started/handling-api-keys)：使用环境变量或密钥管理器，避免提交 `.env` 文件、token 和私密日记内容。

## 参考

- [Skill instructions](SKILL.md)
- [Notion internal connections](https://developers.notion.com/guides/get-started/internal-connections)
- [Notion CLI authentication](https://developers.notion.com/cli/get-started/authentication)
