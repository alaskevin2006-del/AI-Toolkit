# AUDIT_INDEX — 调查成果索引与完整性说明

调查日期：2026-12-09 15:53–16:30 GMT+8
调查人：WorkBuddy（只读盘点；未修改任何现有文件）

---

## 1. 交付文档索引

| 文档 | 内容 | 关键结论/证据密度 |
|---|---|---|
| [REPOSITORY_AUDIT.md](REPOSITORY_AUDIT.md) | 仓库元信息、目录结构、各区域结论、工作区未提交基线、重复/缺失/冲突清单 | 全部结论带证据位置 |
| [TOOL_INVENTORY.md](TOOL_INVENTORY.md) | 3 技能 + 8 脚本 + 5 数据清单文件的功能/来源/依赖/调用方式/适用场景；来源分类总览 | 依赖版本均实测 |
| [UPSTREAM_INVENTORY.md](UPSTREAM_INVENTORY.md) | 7 个引用上游 + 34 项档案快照的地址/commit/许可证/采用关系；外部抽查结果；许可证汇总 | 34 项 SHA-256 全量校验通过 |
| [ENVIRONMENT_AUDIT.md](ENVIRONMENT_AUDIT.md) | WorkBuddy/Codex CLI/网页 GPT 的规则加载、文件访问、执行与归档条件；可脚本化工作清单 | 本机实测与推断明确区分 |
| [GAP_AND_RISK_REGISTER.md](GAP_AND_RISK_REGISTER.md) | G-01~G-14 共 14 条问题/风险（含优先级）、历史缺失总结、重构风险提示 | 每条附证据 |
| [AUDIT_SUPPLEMENT.md](AUDIT_SUPPLEMENT.md) | 第二轮补充：`.workbuddy` 调查与 .gitignore 建议；12 个 ZIP 内容核验（许可证/依赖/复用价值/分发合规）；945MB 备份方案；Skill 与上游关系实证核查 | 12 项逐项实读；n-gram 重叠检测实证 |

## 2. 调查范围

| 范围 | 覆盖情况 |
|---|---|
| 根级文件 | README.md、AGENTS.md、AI-Toolkit-Web.md、.gitignore、上传工具箱.cmd 全部读取 ✅ |
| skills/ | 3 个 SKILL.md + render.ps1 全部读取 ✅ |
| tools/ | build_web.py 读取；重生成一致性验证 ✅ |
| references/ | sources.json、选择依据.md、维护原则.md、选择记录.md、survey.json 全读；4 个项目副本的文件结构枚举；LICENSE 实读 5 份 ✅ |
| evals/ | 结果.md、验收.md、cases.json、compare.py、code_case.py、input.txt、两个样例脚本头部全读；results/code-results/first-pass 共 15 个输出文件抽查 12 个 ✅ |
| 上游原始档案/ | README.md、manifest.json、restore.py 全读；34 项 SHA-256 全量实盘校验 ✅ |
| Git | log/branch/remote/status/reflog/stash/fsck/ls-remote 全部执行 ✅ |
| 本机环境 | 技能链接、junction、Python×2 环境、python-pptx、PowerPoint、Codex CLI(npx)、config.toml 全部实测 ✅ |
| 外部 | 5 个上游归档 URL 抽查可用 ✅ |

## 3. 证据位置

- **仓库内证据**：调查结论直接对应上述文件路径与内容；Git 证据为 commit `821dc45` 及工作区 diff。
- **本机证据**：`C:\Users\Kevin\.workbuddy\skills\`（链接）、`C:\Users\Kevin\.codex\config.toml`（登录态）、`~/.workbuddy/binaries/python/envs/default`（python-pptx）、注册表与 Program Files（PowerPoint）。
- **外部证据**：manifest.json 中各 URL；本次抽查 5 个 HTTP 200。
- 本调查未生成截图或临时数据；全部结论可通过对上述文件重新读取复现。

## 4. 与验收标准的对应关系

| 验收要求 | 完成情况 |
|---|---|
| 文件清单与调查结果交叉校验 | ✅ 74 个 HEAD 文件 + 2 个未跟踪条目 + 档案 34 项全部纳入（见 §2 覆盖表） |
| 重要目录/工具/规则/脚本/历史材料均已纳入 | ✅ skills、tools、references、evals、上游原始档案、AGENTS/README/合订本/上传脚本全覆盖 |
| 调查前后 Git 状态无未授权修改 | ✅ 调查前基线（git status --porcelain）与调查后对比一致，新增仅为 `audit-20261209/` 目录（本任务唯一允许的写入） |
| 结论可追溯 | ✅ 各文档结论均注明证据位置；推断与实测区分标注 |
| 未确认信息明确标记 | ✅ 采用关系不明的 12 个 zip、SlidesGen-Bench/PresentBench 许可、网页端推断能力等均标"未知/推断" |
| 架构设计方可独立恢复上下文 | ✅ 六文档自洽 + 交叉引用；README/AGENTS/选型文档路径均给出 |

## 5. 未完成事项（本次调查的边界）

1. **references 落盘文件的 SHA-256 逐文件重算**：未做（sources.json 字段完整，可随时复核；档案目录 34 项已全量校验）。
2. **12 个"采用关系未知" zip 的收集动机**：内容、许可证、依赖、复用价值已核验（见 AUDIT_SUPPLEMENT S2），收集动机仍标未知——其用途解释应问仓库作者（恺欣）或留待架构设计阶段定夺，不应由调查者猜测补写。
3. **Codex CLI 对 AGENTS.md 的实际加载行为实验**：未做端到端验证（会消耗模型调用），仅依据仓库设计前提与 CLI 通用行为记录。
4. **网页 GPT 端实测**：未在真实网页端上传合订本验证（平台能力以仓库设计文档 + 一般知识记录，推断已标注）。
5. **远端 GitHub 仓库浏览**：仅用 git 协议核对 HEAD，未登录网页端核对仓库设置（visibility、branch 保护等）。
6. **所有上游 URL 全量外部核验**：仅抽查 5 个；其余以 manifest 记录 + 本机 SHA 校验为据。
7. **PresentBench 数据集许可、CPED 数据集分发条款**：仓库内无声明，需查 HuggingFace 与 luge.ai 原页（本轮未做外部核验）。
8. **manifest.json 的 12 个分支 URL 修复**：已给出方案（AUDIT_SUPPLEMENT S3.3），按本阶段约束未改正式文件。

## 6. 调查前后 Git 状态对照（完整性证据）

调查前 `git status --porcelain`（基线）：
```
 M .gitignore / M AGENTS.md / M AI-Toolkit-Web.md / M README.md
 M evals/presentations/验收.md / M evals/结果.md / M skills/prompt-brief/SKILL.md
?? references/维护原则.md
?? 上游原始档案/
```
调查后唯一变化：新增 `?? audit-20261209/`（本任务交付物）与 `?? .workbuddy/`（WorkBuddy 会话机制日志目录，仅含 `memory/2026-12-09.md` 一条工作记录，不属于调查成果；注意：上传工具箱.cmd 的 `git add -A` 未来会把该目录一并提交，是否加入 .gitignore 由仓库作者决定，本次调查未擅自修改 .gitignore）。原有修改与未跟踪条目与基线完全一致，未对原有内容做任何写入、删除、移动或重命名。

## 7. 修订记录

| 时间 | 变更 |
|---|---|
| 2026-12-09 16:05 | 首版六份文档发布 |
| 2026-12-09 16:35 | 第二轮：新增 [AUDIT_SUPPLEMENT.md](AUDIT_SUPPLEMENT.md)（.workbuddy 调查与 .gitignore 建议 / 12 ZIP 核验 / 备份方案 / Skill 关系实证）；更新本文档 §1 索引、§5 未完成事项（原第 2 条拆分为 2+7+8）；新增 §7 修订记录。原六份文档正文未改动 |

## 8. 审计包

完整审计目录（7 份文档 + 必要证据）已打包为 `AI-Toolkit-audit-20261209.zip`（位于本目录），供网页端 GPT 一次性读取。包内不含：evals 二进制产物（PPTX/PNG）、`__pycache__`、`.workbuddy` 会话日志、945MB 上游档案本体。
