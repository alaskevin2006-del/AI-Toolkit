# TOOL_INVENTORY — AI-Toolkit 工具与脚本清单

调查日期：2026-12-09。分类：`独立开发`=本库原创；`修改/衍生`=基于上游材料改写；`生成物`=由脚本产出；`工具脚本`=维护用程序。
依赖与版本均以本机实测或仓库内记录为准，无法确认处标「未知」。

---

## 1. 技能（Skills，核心能力）

| 名称 | 位置 | 功能 | 来源分类 | 依赖 | 调用方式 | 适用场景 |
|---|---|---|---|---|---|---|
| author-edit | skills/author-edit/SKILL.md | 撰写或最小修改中英文沟通、报告、讲稿与归档材料；去套话、保留作者声音、区分事实与待核实事项 | 独立开发（方法参考：18F content-guide、humanizer-zh、spec-kit、agentskills 规范、Anthropic 教程、errata-ai/Google，见 references/选择依据.md） | 无（纯文本规则） | 本地 Agent 读 SKILL.md；网页端上传同一文件或合订本；已链接到 WorkBuddy 用户技能目录 | 通知/邮件/申请、实验记录、纪要、日记、英文讲稿、技术与项目材料 |
| prompt-brief | skills/prompt-brief/SKILL.md | 把口述、零散要求或旧提示词转成可交给网页模型或本地 Agent 的执行指令，含反向执行检查与验收条件 | 独立开发（参考 spec-kit spec-template 的场景化验收、RFC 2119 要求强度） | 无 | 同上 | 交接给下游模型/Agent 的提示词制作与修订 |
| presentation-design | skills/presentation-design/SKILL.md | 策划、制作、修改、验收可编辑演示文稿（编排、证据摆放、参考稿、生成、验收五段） | 独立开发（职责划分参考 siril9/presentation-skill，情境路由参考 icgma/slide-skill；生成库选 python-pptx 1.0.2） | 生成 PPTX 时：python-pptx 1.0.2（本机装在 `~/.workbuddy/binaries/python/envs/default`）；渲染：Windows PowerPoint（实测已装 Office16） | 本地 Agent 读 SKILL.md；网页端上传合订本（无脚本） | 课程/学术报告、算法讲解、项目决策、比赛路演、套模板改稿、成品验收 |

**技能接入状态（本机实测 2026-12-09）**：
- `C:\Users\Kevin\.workbuddy\skills\` 下三者为符号链接，分别指向本仓库 `skills/` 下同名目录；WorkBuddy 会话技能列表已含三者，链接有效。
- 链接路径为 `/c/Users/Kevin/Desktop/AI-Toolkit/...`，依赖 Windows 桌面 junction（`C:\Users\Kevin\Desktop` → `D:\Desktop`）。换机或桌面重定向变更时链接会断裂（风险见 GAP_AND_RISK_REGISTER G-05）。

## 2. 程序脚本

| 脚本 | 位置 | 功能 | 来源分类 | 依赖 | 调用方式 | 适用场景 |
|---|---|---|---|---|---|---|
| build_web.py | tools/build_web.py | 从 AGENTS.md + 三个 SKILL.md（去 frontmatter）拼装网页合订本 AI-Toolkit-Web.md | 独立开发 | Python 3 标准库 | `python tools/build_web.py`（直接覆写仓库根合订本） | SKILL.md/AGENTS.md 修改后重新生成网页附件 |
| render.ps1 | skills/presentation-design/scripts/render.ps1 | 用 PowerPoint COM 打开 PPTX，逐页导出 1440 宽 PNG，并做两层启发式检查（形状越界、文本框底界溢出） | 独立开发 | Windows PowerShell 5.1 + 本机 PowerPoint（COM） | `powershell -File render.ps1 -Deck <pptx> -Output <空目录>` | 成品验收的逐页渲染与自动边界提示 |
| compare.py | evals/compare.py | 三组对照实验：直接/上游/工具库，各 4 任务 + 下游执行回测；并发 3 线程 | 独立开发 | **PATH 中需有 `codex` 命令 + 已登录 Codex CLI**（本机 PATH 无 codex，见 ENVIRONMENT_AUDIT §3.2） | `python evals/compare.py [新结果目录]` | 修改技能后的同材料复测 |
| code_case.py | evals/code_case.py | 代码交接任务留出样例（复用 compare.call），三组生成提示词并交执行者改代码 | 独立开发 | 同上 | `python evals/code_case.py [新目录]` | 提示词驱动代码交付的复查 |
| build_examples.py | evals/presentations/build_examples.py | 用 python-pptx 重建两个"按流程迭代"样例 PPT | 独立开发（评测复现用） | python-pptx 1.0.2（managed venv default） | 运行会覆写同名样例 PPTX（README 提示先复制） | 复现/复测流程稿 |
| direct_source.py | evals/presentations/direct_source.py | 重建两个"直接生成"对照样例 PPT | 独立开发（评测复现用） | 同上 | 同上 | 复现/复测直接稿 |
| restore.py | 上游原始档案/restore.py | 按 manifest.json 校验本地档案；缺失文件从记录的 URL 下载并校验 SHA-256 后落盘 | 独立开发 | Python 3 标准库 + 网络 | `python restore.py` | 换电脑后恢复 945MB 上游快照 |
| 上传工具箱.cmd | 上传工具箱.cmd | 校验远端与分支后 git add -A → commit → push（无 force push） | 独立开发 | Windows cmd + Git | 双击运行 | 日常同步到 GitHub |

## 3. 数据与清单文件

| 文件 | 功能 | 维护方式 |
|---|---|---|
| sources.json | references 内上游文件的可复核记录（repo/commit/原路径/SHA-256/落盘路径） | 手工；替换上游文件时按 README 要求核对并更新 |
| manifest.json | 上游原始档案 34 项清单（file/url/commit/bytes/sha256） | 手工；新增档案时追加 |
| cases.json | evals 合成测试材料（写作 3 例 + 提示词 1 例 + 会议原话） | 手工；案例标识稳定，按次保存输出 |
| survey.json | 演示方向 9 个上游项目的调查快照（commit/push 时间/许可证/核查文件/issue） | 手工；选型证据 |
| AI-Toolkit-Web.md | 网页端合订本（AGENTS.md + 3×SKILL.md） | **生成物**，勿手改；改源后跑 build_web.py |

## 4. 工具版本与运行依赖汇总

| 组件 | 版本/状态 | 证据 |
|---|---|---|
| python-pptx | 1.0.2 | managed venv `default` 实测 import 输出 1.0.2 |
| Python（脚本运行环境） | 3.13（WorkBuddy managed，系统 PATH 默认 python 无 pptx） | 实测 |
| PowerPoint | 已安装（`C:\Program Files\Microsoft Office\Root\Office16\POWERPNT.EXE`） | 注册表 + 文件实测 |
| Codex CLI | 0.175.0，仅 `npx @openai/codex` 可用；登录态存在（`~/.codex/config.toml`，model=gpt-6-astra，ChatGPT OAuth） | 实测 |
| 评测时模型 | gpt-6.2-sol（evals/结果.md 记录）；当前 config 为 gpt-6-astra | 文件记录 |
| 其他依赖 | 无。三个文字技能零依赖；档案恢复仅标准库 | 代码审读 |

## 5. 来源分类总览

| 分类 | 条目 |
|---|---|
| 独立开发 | 3 个 SKILL.md、build_web.py、render.ps1、compare.py、code_case.py、两个 PPT 样例脚本、restore.py、上传工具箱.cmd |
| 生成物 | AI-Toolkit-Web.md |
| 修改/衍生 | 无直接改写上游文件的情况；上游材料以"部分文件原始副本"存于 references（未改动，SHA 可证） |
| 来源未确认 | 上游原始档案中 12 个 zip（ChatGPTNextWeb、aichat、CustomTkinter、openai-python、keyring、SocialSim、CPED、Emotional-Support-Conversation、SillyTavern、relational-attunement、howtotalk、PresentBench 数据许可）在本库文档中无采用关系记录（清单本身来源明确） |
