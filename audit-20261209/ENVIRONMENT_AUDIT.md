# ENVIRONMENT_AUDIT — 三平台运行环境与归档条件

调查日期：2026-12-09
方法：本机实测（WorkBuddy 当前会话、Codex CLI、文件系统）+ 仓库内设计文档审读。网页端能力基于仓库为网页端做的设计（AI-Toolkit-Web.md、SKILL.md 中的网页分支）与一般性平台知识，推断部分均以「推断」标注，不与实测混淆。

---

## 1. 结论速览

| 平台 | 规则加载 | 文件访问 | 执行脚本 | 自动归档 | 主要限制 |
|---|---|---|---|---|---|
| WorkBuddy（本机） | 自动（AGENTS.md 注入 + 技能链接注册） | 完整（授权工作区） | 可（Bash/PowerShell/Python） | 部分（workspace memory 机制存在，本项目未启用） | 依赖会话工作区设置 |
| Codex CLI（本机） | 自动读工作目录 AGENTS.md | 完整（工作目录内） | 可（经 codex exec） | 无自动；需 AGENTS.md 规定或 --ephemeral 刻意不留痕 | 本机 PATH 无 codex，只能 npx 调 |
| 网页 GPT | 仅用户上传的附件 | 无本地访问；附件 + 沙盒 /mnt/data | 仅 Code Interpreter（推断） | 无；全部依赖用户手动下载 | 材料必须上传；成品必须手动下载；无跨会话记忆 |

## 2. WorkBuddy（实测）

- **入口**：当前会话工作区为 `D:\Desktop\AI-Toolkit`；项目上下文自动注入 `AGENTS.md` 全文（本次会话实测）。
- **技能**：`C:\Users\Kevin\.workbuddy\skills\` 中 author-edit、presentation-design、prompt-brief 为符号链接指向本仓库，会话可用技能列表已含三者（实测）。README 所述"已通过目录链接接入用户技能目录"属实。
- **执行**：具备 Bash/PowerShell/文件读写能力，可运行 `python`、`npx` 等；本次调查全程在该环境完成（含跑 SHA 校验、调用外部 URL 检查）。
- **归档条件**：WorkBuddy 具备 workspace memory 机制（`<workspace>/.workbuddy/memory/` 每日日志 + MEMORY.md），**但本仓库下不存在 `.workbuddy` 目录**——本项目尚未产生任何自动日志。可行条件：在授权工作区内持续使用 WorkBuddy 处理本仓库任务即可触发；当前无规则文件要求记录格式（潜在缺口，见 GAP_AND_RISK_REGISTER G-10）。
- **跨平台复用**：三个文字技能零依赖，任何支持"读 Markdown 规则"的 Agent 均可使用；presentation-design 的执行分支（python-pptx / PowerPoint / LibreOffice）已按环境在 SKILL.md 中写明降级路径。

## 3. Codex CLI（实测）

- **可用性**：本机无 `codex` 命令（PATH 实测为空），`npx --yes @openai/codex --version` 返回 `codex-cli 0.175.0`（实测，含一条无碍的临时目录清理警告）。
- **登录态**：`~/.codex/config.toml` 存在，`model_provider=openai`、`model=gpt-6-astra`、ChatGPT OAuth 登录（文件实测）。`~/.codex-global-state.sqlite` 存在（会话状态）。
- **规则加载**：Codex CLI 原生支持读取工作目录的 AGENTS.md 作为项目规则（仓库设计前提；evals/README 均依赖此机制）。推断部分：具体加载行为取决于 CLI 版本，未在本轮做行为实验。
- **执行方式（仓库内既有脚本采用的调用形态）**：`codex exec --ephemeral --skip-git-repo-check --ignore-user-config --ignore-rules -s read-only -o <输出文件> -`——即临时目录、只读、禁止工具、输出落盘（evals/compare.py 实读代码）。
- **归档条件**：`-o` 可把模型输出写入指定文件；`--ephemeral` 会话本身不留本地痕迹。可行条件：只要在工作区内以非 ephemeral 方式运行，或像 compare.py 一样显式指定输出文件，即可自动保存任务成果；**任务初始材料与调用信息**需在 AGENTS.md 中规定记录位置，当前 AGENTS.md 无此类规定。
- **与仓库的脱节点**：compare.py 用 `shutil.which('codex')` 定位可执行文件，本机不存在 → README 所述复测命令当前不可直接运行（实测依据）。修复方向：改用 `npx @openai/codex` 或安装原生 codex（不属本次调查改动范围）。

## 4. 网页 GPT（仓库设计 + 一般知识）

仓库为网页端准备了两级机制，本次核实均可用：

- **合订本**：`AI-Toolkit-Web.md`（build_web.py 生成，实测重生成与现文件逐字一致），含 AGENTS.md 路由 + 三个技能正文（不含 frontmatter、不含 scripts/）。
- **上传方式**：README 规定——只做写作上传 `skills/author-edit/SKILL.md`；只做提示词上传 `skills/prompt-brief/SKILL.md`；长期混用把合订本传到一个项目并写"根据交付物选用附件中的对应方法"。上传本身不影响其他聊天（README 原话）。

平台能力与限制（推断部分已标注）：
- **规则加载**：网页模型只能读取会话中显式提供的附件，不自动发现本地文件（prompt-brief SKILL.md 原文："网页模型只能处理已提供材料或已启用的工具"）。
- **文件访问**：无本地文件系统；附件与 Code Interpreter 沙盒 `/mnt/data`（推断）是唯一持久暂存区，会话结束即失。
- **执行**：有文件工具时可生成 PPTX（presentation-design SKILL.md 原文："有文件工具时生成 PPTX，只有文本能力时交付逐页可制作稿"）；不能执行 render.ps1（Windows COM），渲染验收步骤只能由用户在本地完成。
- **需用户手动参与的环节**：① 上传合订本/技能文件；② 粘贴任务材料（网页模型不能自行读取本地材料）；③ 成品下载回本地（PPTX 等）；④ 渲染验收（PowerPoint 打开、逐页导图）必须本地执行。
- **自动归档**：不可行。网页端无本地写入能力，任务初始材料、调用信息、成果的留存全部依赖用户手动下载/复制（推断 + prompt-brief 原文佐证）。

## 5. 程序化脚本可代替 Agent 重复执行的工作

已存在且可直接运行/接近可运行（维护 Agent 无需重做）：

| 工作 | 脚本 | 当前状态 | 代替什么 |
|---|---|---|---|
| 生成网页合订本 | tools/build_web.py | ✅ 可运行（标准库） | Agent 手工拼接/复制同步 |
| 三组对照复测 | evals/compare.py + code_case.py | ⚠️ 本机缺 PATH codex，需 npx 适配或装原生 CLI | Agent 手工发起六次模型调用 |
| PPT 样例复现 | evals/presentations/build_examples.py、direct_source.py | ✅ 可运行（managed venv default 有 python-pptx 1.0.2） | Agent 手工重建样例 |
| PPT 逐页渲染+边界检查 | skills/presentation-design/scripts/render.ps1 | ✅ 可运行（本机有 Office） | Agent 肉眼逐页检查 |
| 上游档案校验/恢复 | 上游原始档案/restore.py | ✅ 可运行（标准库；SHA 校验部分已实测通过） | Agent 手工核对 34 项 SHA |
| 同步 GitHub | 上传工具箱.cmd | ✅ 可运行（cmd + Git） | 手工 git add/commit/push 序列 |

尚缺的程序化机制：合订本过期检查（源改后未重跑 build_web.py 的提示）、evals 模型版本锁定、档案定期校验定时任务——均非脚本，属流程缺口（见 GAP_AND_RISK_REGISTER）。

## 6. 跨平台复用结论

- 三个文字技能（author-edit、prompt-brief、presentation-design 的纯文本部分）在 WorkBuddy、Codex CLI、网页 GPT 三端均可加载，是设计上的最大公约数。
- presentation-design 的完整闭环（生成 + 渲染验收）只有本地 Agent + Windows Office 环境可完整执行；网页端只能交付可制作稿或未渲染的 PPTX。
- 评测体系（evals）锁定 Codex CLI + OpenAI 模型，无法在 WorkBuddy/网页端原样复跑（依赖 `codex exec` 调用形态与登录态）。
