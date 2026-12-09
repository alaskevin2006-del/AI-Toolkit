# AUDIT_SUPPLEMENT — 补充调查结果（2026-12-09 第二轮）

本文件是第一轮六份文档的补充，不覆盖原结论。调查方式仍为只读；12 个 ZIP 的解压检查在临时目录完成，未改动仓库任何文件。
修订记录：首版 2026-12-09 16:40；变更详见末尾「修订记录」。

---

## S1. `.workbuddy/` 目录调查与 .gitignore 建议

### S1.1 仓库内现状
仓库内 `.workbuddy/` 仅含 `memory/2026-12-09.md`（本轮调查的工作日志，1.1KB）。无缓存、无二进制、无会话数据库。
该日志内容：调查结论摘要与待跟进事项，其中工作性结论已完整沉淀在本审计目录各文档中。

### S1.2 平台目录类型调查（以用户级 `~/.workbuddy/` 实际结构为参照）
实测用户级目录包含以下类型（项目级 `.workbuddy/` 可能按需生成同类内容）：

| 类型 | 示例（实测用户级） | 保留价值 | 隐私风险 | 建议 |
|---|---|---|---|---|
| 长期项目记忆 | `memory/MEMORY.md` | 高（跨会话沉淀） | 低（经筛选的项目笔记） | **可提交** |
| 每日工作日志 | `memory/YYYY-MM-DD.md` | 中（可追溯但属个人流水） | 中（含会话上下文、个人任务流水） | 不提交（由作者决定是否摘录到正式文档） |
| 运行时二进制 | `binaries/`（含多版本 Python/Node） | 低（可重装） | 低 | 不提交 |
| 缓存/索引 | `cache/`、`blobs/`、`artifact-index/`、`changes-index/`、`changes-detail/`、`.skill-list-cache.json` | 低（可再生） | 低 | 不提交 |
| 会话/审计日志 | `audit-log/`、`app/` | 低 | 高（含会话内容） | 不提交 |
| 状态与迁移 | `.workbuddy-sqlite-migrations/`、`*.done` 标记 | 低 | 低 | 不提交 |
| 剪贴板图像 | `clipboard-images/` | 低 | 高（用户截图） | 不提交 |
| 自动化备份 | `automation-backups/` | 中 | 高（自动化任务内容） | 不提交 |
| 连接器配置 | `connectors*/` | 中 | 高（含凭证引用） | 不提交 |

### S1.3 精确 .gitignore 建议（暂不修改正式文件）
现有 .gitignore 已覆盖 `__pycache__/`、`.venv/`、`node_modules/`、`.env*`、`*.pem`、`*.key`、`~$*` 等通用项，无需调整。仅需追加：

```gitignore
# WorkBuddy 平台专属目录：仅长期项目记忆可提交，会话日志/缓存/索引一律不公开
.workbuddy/*
!.workbuddy/memory/
.workbuddy/memory/*
!.workbuddy/memory/MEMORY.md
```

要点：
- 三层规则实现"默认全排除 + 精确白名单 MEMORY.md"：第一行排除整个目录，后两行逐层放行 `memory/` 与其中的 `MEMORY.md`。
- 每日日志（`YYYY-MM-DD.md`）**不**纳入白名单：它是有价值的任务记录，但属个人流水，公开分发会暴露个人工作习惯与会话上下文；沉淀价值应通过作者摘录到 references/evals 等正式位置实现，而非直接公开日志。
- 当前唯一存在的 `memory/2026-12-09.md` 按此规则不提交，内容已同步在 audit 文档，无信息损失。
- 若未来某次任务日志确实需要公开（作者判断），可临时 `git add -f` 单文件加入，无需改规则。
- 其他平台目录（Codex 的 `~/.codex`、`~/.agents`）均在用户目录而非项目内，本项目无需为它们加规则。

---

## S2. 12 个 ZIP 档案内容核验（G-08 补充）

解压至临时目录逐项检查。来源、commit 已由 manifest.json 记录（无误）；以下补充**功能、许可证、依赖、复用价值**。收集动机在现有材料中无记录，一律标「未知」。

| 档案 | 功能 | 许可证（实读快照） | 运行依赖 | 与本库主题相关性 | 复用价值 | 公开分发 |
|---|---|---|---|---|---|---|
| PresentBench--PresentBench | 幻灯片生成细粒度评分基准（评测代码） | Apache-2.0（代码）；**数据集许可未在仓库内声明，仍需独立核对** | Python（requirements.txt） | 高（PPT 验收） | 中-高：评分维度可借鉴；不引入运行时 | 代码可；数据集待核 |
| SovereignRose--relational-attunement | AI 智能体的情商/关系调焦指南（中英，纯文本） | MIT | 无 | 高（写作语气/关系判断） | 中：方法参考 | 可 |
| ironyjk--howtotalk | 13 个沟通/说服/对话框架的统一路由入口（纯文本） | MIT | 无 | 高（文体/受众判断） | 中：方法参考 | 可 |
| thu-coai--Emotional-Support-Conversation | 清华 ESConv 情感支持对话数据集+代码（ACL 2021）；zip 含 ESConv.json 完整真实对话（9MB）与训练 checkpoint | CC BY-NC 4.0 + README 声明「仅学术研究使用」 | Python | 中（对话研究） | 低-中：研究语料；非工具场景 | **不宜**（许可限制+真实对话数据） |
| scutcyr--CPED | 华工中文个性化情感对话数据集+代码（AAAI 2022）；zip 含完整 train/test/valid CSV（约 20MB 真实中文对话） | Apache-2.0（仓库代码）；**数据集分发条款在 luge.ai，需注册/单独核对** | Python（无依赖清单文件） | 中（中文对话研究） | 低-中：中文语料参考 | **不宜**（真实对话数据，条款待核） |
| Cognition-and-Language-Group--SocialSim | 中南大学情感支持对话数据集（AAAI 2025）；zip 含 3229 条完整对话+用户画像 JSON（38MB 真实数据） | CC BY-NC 4.0 | Python（pyproject+uv） | 中（对话研究） | 低-中：研究数据 | 许可允许分享但禁商用；**真实对话数据，谨慎** |
| SillyTavern--SillyTavern | 角色扮演向 LLM 前端（多后端） | AGPL-3.0 | Node.js + Electron | 低（LLM 客户端主题） | 低：非本库场景；AGPL 传染性，复用代码需注意 | 可（AGPL 条件） |
| ChatGPTNextWeb--NextChat | 私人 AI 助手 Web 应用（NextChat） | MIT | Node.js + yarn + Tauri(Rust，桌面端) | 低（LLM 客户端主题） | 低-中：独立产品 | 可 |
| sigoden--aichat | Rust 全功能 LLM CLI（Shell 助手/RAG/Agent） | Apache-2.0 或 MIT（双许可，两文件均在） | Rust（Cargo） | 中（本地 Agent 工具候选） | 中：Codex CLI 的补充/替代候选 | 可 |
| TomSchimansky--CustomTkinter | Python 现代化 GUI 库 | MIT | Python | 低（GUI 开发） | 低-中：仅未来做 GUI 工具时 | 可 |
| openai--openai-python | OpenAI 官方 Python SDK | Apache-2.0 | Python 3.10+（pyproject+uv） | 中（脚本调 OpenAI API 的依赖候选） | 中：本地脚本依赖候选 | 可 |
| jaraco--keyring | Python 跨平台凭据存储库 | **快照根目录无 LICENSE 文件**；pyproject.toml 声明 `license = "MIT"` | Python ≥3.10 | 中（凭据管理候选） | 中：若需再分发应向上游补取 LICENSE 文件 | 可（MIT 声明） |

**与第一轮结论的差异**：G-08 原记录「12 个 zip 采用动机无记录」仍成立；新增了每项的许可证与内容核验结论，其中三个数据集 zip 确认**含完整真实对话数据**且许可受限（ESC「仅学术研究」、SocialSim CC BY-NC、CPED 条款待核），比先前估计更需要谨慎处理。

**主题聚类观察**（客观描述，非动机推断）：5 项对话/情商相关（relational-attunement、howtotalk、ESC、CPED、SocialSim）、3 项 LLM 客户端/前端（NextChat、aichat、SillyTavern）、3 项 Python 库/SDK（CustomTkinter、keyring、openai-python）、1 项 PPT 评测（PresentBench）。真实收集动机：未知（作者未在任何文档记录）。

---

## S3. 945MB 上游原始档案：备份与恢复方案

### S3.1 现状
34 项 SHA-256 全部通过；27 个 zip（约 940MB）+ 7 个文档/网页快照（约 190KB）。仅本机一份，远端无副本。

### S3.2 分类（决定备份策略的关键）

| 类别 | 条目数 | 组成 | 恢复稳定性 |
|---|---|---|---|
| A. commit 精确快照 | 15 个 zip | URL 为 `codeload.github.com/.../zip/<commit>` | **可稳定重下**：只要 commit 对象存在于 GitHub，`zip/<sha>` 长期可下（抽查 5 个全 200）。风险=上游删库/改名/GC |
| B. 分支快照 | 12 个 zip | URL 为 `zip/main`、`zip/master`、`zip/release` 等 | **不可稳定恢复**：分支前进后下载内容与记录的 SHA 不符，restore.py 会拒绝（校验失败） |
| C. 文档/网页快照 | 7 项 | 4 个 raw.githubusercontent 分支 URL + RFC2119 + 2 个官网 HTML | raw URL 与官网 HTML 均**不可 pin**（内容随上游更新）；RFC2119 永久稳定 |
| D. 不宜公开分发 | 3 个 zip（ESC、CPED、SocialSim） | 含完整真实对话数据；许可受限（详见 S2） | 物理备份必须加密；不上传公开仓库 |

### S3.3 低成本方案（按成本排序）

**方案一（零成本，先行）**：修复 B 类恢复路径，全库转向"重下可恢复"。
- 把 12 个 B 类条目在 manifest.json 中的 `url` 从分支形式改为 `https://codeload.github.com/<owner>/<repo>/zip/<commit>`（commit 用现有记录的字段，已验证存在）。
- 改后 27 个 zip 全部可经 restore.py 从 GitHub 重下；本机仍保留原 zip（改 URL 不影响已下载文件的校验逻辑——restore.py 对已存在文件只做 SHA 比对，跳过下载）。
- 剩余不可稳定重下的仅 6 个 C 类小文件（Assertion-Evidence.html 42KB、PresentBench.html 72KB、4 个 raw md 合计约 45KB，共 <200KB）——这 6 个文件是**唯一必须物理备份**的内容，复制一份到可靠位置（网盘/另一磁盘）即可。
- 此方案下 945MB 的物理备份优先级降为"可选"（上游 GitHub 失效概率低，且 27/34 可重下）。

**方案二（推荐，单网盘加密备份）**：`7z a -t7z -mhe -p... archive.7z 上游原始档案`（AES-256 加密，945MB 压缩后约 800-900MB，zip 内容多为文本/JSON，压缩率有限）→ 上传个人网盘（OneDrive/百度网盘/微云任一）。一次全量 + 之后仅在新档案加入时增量。加密是硬要求（S2 确认含真实对话数据集）。

**方案三（可选，GitHub 分层）**：
- **不建议**全量上传（体积 945MB 超出仓库合理规模，且 D 类不满足许可）。
- 若想利用 GitHub 做异地备份：可建**私有仓库**（或 GitHub Releases 附件，单文件 ≤2GB 满足）上传加密分卷；公开仓库只放 manifest.json + restore.py（现状已是）。
- 许可层面：除 D 类外，其余条目许可证允许复制分发（MIT/Apache-2.0/AGPL 等，AGPL 只约束修改后分发其代码，存储快照无碍）；PresentBench 数据集待核。

### S3.4 恢复预案核对清单
- 换机：`git clone` + 复制加密 7z 解压，或直接跑修复后的 `restore.py`（全自动校验）。
- 上游失效：依赖方案一/二的物理备份兜底；定期（如每季度）跑一次 SHA 校验确认本机副本未损坏。
- 恢复失败时的预期行为：restore.py 对 SHA 不符会报错拒绝覆盖——正确且安全，保留现有文件。

---

## S4. 三个 Skill 与上游项目的关系核查

### S4.1 逐字复制检测（本轮新增实证）
对三个 SKILL.md 正文与全部上游参照材料做 n-gram 重叠检测：

| 对比对 | 8-gram 重叠 | 12-gram 重叠 | 重叠内容性质 |
|---|---|---|---|
| 三个 SKILL vs references 四份材料（18F/humanizer-S1/spec-template/agentskills） | 3–23 个 | **0–1 个** | 唯一 12-gram 为 YAML 键 `description:` |
| presentation-design vs anthropics/skills 的 pptx/SKILL.md | 25 | 3 | 全部来自 frontmatter（`name: presentation-*` 同名字段） |
| presentation-design vs siril9/presentation-skill 的 SKILL.md | 25 | 11 | **全部 11 个**均为 frontmatter 中 `name: presentation-*` 的技能名字段，正文零重叠 |

结论：**正文不存在任何 12 字以上的逐字复制**。三个 SKILL.md 正文均为独立撰写。

### S4.2 四类关系定性

| 关系 | 判定 |
|---|---|
| 直接复制 | **无**。未发现任何上游 SKILL/文档正文被原样采用；references 内文件为原始副本（未修改，SHA 可证），但仅作查证材料，非规则本体 |
| 修改上游文件 | **无**。references 内落盘文件与上游 SHA 一致；未对上游文件做任何改写 |
| 方法借鉴 | **有**，且已逐项记录于 references/选择依据.md 与 presentations/选择记录.md：author-edit 借鉴 18F（读者定位/冗词）、humanizer-zh（语域区分）、agentskills（Skill 格式）；prompt-brief 借鉴 spec-kit（场景化验收）、RFC 2119（要求强度）；presentation-design 借鉴 anthropics pptx 与 siril9（任务范围与职责划分）、icgma（情境路由）、PptxGenJS/python-pptx（选型结论） |
| 独立综合编写 | **三个 SKILL.md 正文全部为独立综合编写**（基于本库自身评测迭代，非上游规则改写） |
| 实际调用 | **仅 python-pptx 1.0.2**（evals/presentations 两个脚本 import，实测安装于 managed venv）+ **Windows PowerPoint COM**（render.ps1）。其余上游项目从未被 import、执行或安装——「参考过」不等于「调用过」 |

### S4.3 方法借鉴的证据（定性）
- author-edit「每句新增内容都问『作者凭什么知道，读者为什么现在需要知道』」对应 18F plain-language 的读者导向与「删掉读者不需要的」检查；「熟人回复可以一句结束，亲疏程度以原对话为准」对应 humanizer-zh 的语域区分思路（但未采用其配额式规则）。
- prompt-brief「用能区分两者的验收条件替换『专业、全面』」对应 spec-kit spec-template 的场景式可观察验收（未移植其模板字段与脚手架）。
- presentation-design「先渲染代表性的标题页、正文页、数据页核对版心」与 anthropics pptx 的「读→分析→渲染检查」工作流方向一致，但本库将其翻译为模型判断规则，未安装其任何脚本（其 SKILL 依赖 pptxgenjs + 辅助脚本，本库用 python-pptx + PowerPoint COM，实现路线完全不同）。

---

## 修订记录

| 时间 | 变更 |
|---|---|
| 2026-12-09 16:35 | 首版：S1 .workbuddy 调查与 .gitignore 建议；S2 十二个 ZIP 核验；S3 备份方案；S4 Skill 关系核查 |
