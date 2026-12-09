# REPOSITORY_AUDIT — AI-Toolkit 仓库现状调查报告

调查日期：2026-12-09
调查方式：只读盘点（文件读取、目录枚举、Git 查询、外部 URL 抽查、本机环境实测）
证据位置：本目录其余五份文档；原始证据为仓库内文件与 Git 记录本身。

---

## 1. 仓库元信息

| 项目 | 值 | 证据 |
|---|---|---|
| 本地路径 | `D:\Desktop\AI-Toolkit`（经 junction `C:\Users\Kevin\Desktop` → `D:\Desktop`，两路径为同一目录） | `Get-Item C:\Users\Kevin\Desktop` 显示 Junction 指向 `D:\Desktop` |
| 远端 | `https://github.com/alaskevin2006-del/AI-Toolkit.git` | `git remote -v` |
| 分支 | 仅 `main`（本地 + origin/main） | `git branch -a` |
| HEAD | `821dc45` "Update AI-Toolkit"，2026-11-29 22:20:56 +0800，作者 Lin Kaixin | `git log -1` |
| 提交历史 | **仅此一个 initial commit**，无 stash、无悬空对象、无 reflog 前史 | `git reflog --all`、`git fsck` |
| HEAD 文件数 | 74 个 | `git ls-tree -r HEAD` |
| 远端状态 | `git ls-remote origin HEAD` = `821dc45...`，与本地 HEAD 一致 | `git ls-remote` |
| 工作区状态 | 7 个已跟踪文件有未提交修改；2 个未跟踪条目（`references/维护原则.md`、`上游原始档案/`） | 见 §4 |

## 2. 目录结构与实际用途

```
AI-Toolkit/
├── AGENTS.md            # 本地 Agent 路由入口（Codex/WorkBuddy 自动或按路径读取）
├── README.md            # 使用说明 + 目录与维护规则（含上传、换机、复测指引）
├── AI-Toolkit-Web.md    # 网页端合订本，由 tools/build_web.py 从 AGENTS.md+SKILL.md 生成（已验证一致）
├── .gitignore           # 通用忽略 + 上游原始档案本体忽略（工作区版新增 6 行，未提交）
├── 上传工具箱.cmd        # 一键 git add/commit/push，带远端与分支安全校验，无 force push
├── skills/              # 三个运行时技能（工具库核心，独立开发）
│   ├── author-edit/SKILL.md
│   ├── prompt-brief/SKILL.md
│   └── presentation-design/SKILL.md + scripts/render.ps1
├── tools/
│   └── build_web.py     # 生成网页合订本（约 8 行脚本）
├── references/          # 冻结的上游材料（部分文件副本）+ 选型记录
│   ├── sources.json     # references 内 10 条上游文件记录（repo/commit/sha256）
│   ├── 选择依据.md       # 写作/提示词方向的 6 个上游考察与取舍
│   ├── 维护原则.md       # 6 条维护原则的来源核对表（未跟踪、未提交）
│   ├── content-guide/ humanizer-zh/ spec-kit/ agentskills/  # 四个项目的部分文件原始副本
│   └── presentations/   # survey.json（9 项目调查）+ 选择记录.md + python-pptx-LICENSE.txt
├── evals/               # 案例、实测结果、评测脚本与产物
│   ├── 结果.md           # 写作/提示词三组对照实验（YAML frontmatter：case_id 等）
│   ├── cases.json       # 合成测试材料（写作 3 项 + 提示词 1 项 + 会议原话）
│   ├── compare.py       # 三组对照评测脚本（依赖 Codex CLI）
│   ├── code_case.py     # 代码交接任务留出样例（复用 compare 的 call）
│   ├── code-results/ results/ first-pass/  # 各轮原始输出与执行结果
│   └── presentations/   # PPT 双样例评测：脚本、PPTX、渲染 PNG、验收.md
└── 上游原始档案/         # 34 项上游快照（945MB，.gitignore 排除，仅本机保存）
    ├── README.md        # 存档说明（同步白名单 = 说明+清单+恢复脚本）
    ├── manifest.json    # 34 条记录：file/url/commit/bytes/sha256
    └── restore.py       # 校验 + 下载恢复脚本
```

用途归纳：`skills` 是可执行能力；`references` 是冻结证据；`evals` 是质量验证；`上游原始档案` 是完整上游快照备份；`AGENTS.md`/`README.md`/`AI-Toolkit-Web.md` 是三平台入口（本地 Agent / 用户 / 网页模型）。

## 3. 各区域调查结论

### 3.1 skills（核心资产，均为独立开发）
- 三个技能均为**本库独立编写**，未直接复制任何上游 SKILL.md 全文；上游材料以方法参考形式经 `references/选择依据.md` 和 `references/presentations/选择记录.md` 记录取舍。
- 三技能已通过符号链接接入用户技能目录 `C:\Users\Kevin\.workbuddy\skills\`（实测三个链接均指向本仓库 `skills/` 子目录）。WorkBuddy 当前会话技能列表已含三者，链接有效。
- `presentation-design/scripts/render.ps1` 是唯一随技能分发的程序脚本（PowerPoint COM 导出 PNG + 两处边界启发式检查），依赖本机 Office。
- SKILL.md 均带 YAML frontmatter（name/description），符合渐进加载式 Skill 规范（该规范来源：agentskills/specification，见 UPSTREAM_INVENTORY）。

### 3.2 references（冻结的上游证据）
- `sources.json` 记录 10 条（8 条有 `local` 落盘路径，2 条仅哈希无本地文件——anthropics 教程的 LICENSE 与 notebook 仅记录来源）。记录字段完整：repo、commit、原路径、SHA-256。
- 随库保留的四个项目（content-guide、humanizer-zh、spec-kit、agentskills）均为**部分文件的原始副本**，不是完整仓库；完整源码快照在 `上游原始档案/`。
- 许可证已随材料保留（CC0 / MIT / CC BY 4.0 / MIT-0），与 sources.json 记录可互证。
- 两份选型文档（选择依据.md、选择记录.md）清楚记录了"采用什么、舍弃什么、为什么"，是本库最重要的决策依据文件。

### 3.3 evals（实测证据链完整）
- 写作/提示词实验：三组（直接 / 上游方法 / 工具库）× 四任务 + 代码交接留出样例，脚本、输入、全部原始输出、二次执行结果、结论与局限说明齐备（`结果.md`）。
- PPT 实验：双样例（算法 / 项目）× 双条件（直接生成 / 流程迭代），含生成脚本、四个 PPTX、渲染 PNG（初稿与终稿分开）、验收记录与复现指引（`presentations/验收.md`）。
- 评测结论明确承认局限：单模型、小样本、非盲评；"无证据表明工具库普遍超越直接提问"——未夸大效果。
- 已知缺陷：`evals/__pycache__/compare.cpython-314.pyc` 被提交进 HEAD（Python 3.14 编译产物，与当前 3.13 环境不匹配，属仓库卫生问题）。

### 3.4 上游原始档案（备份体系）
- 34 条清单全部通过 SHA-256 实盘校验（verified=34, failed=0），无缺失、无清单外文件。
- 945MB，`.gitignore`（工作区未提交版）忽略档案本体，仅同步 README/manifest/restore 三个元数据文件。
- 注意：远端 HEAD 的 `.gitignore` 仍是旧版（无忽略规则），但 HEAD 树本身也不含档案文件——远端从未包含这些档案。

### 3.5 Git 与同步机制
- `上传工具箱.cmd`：校验 push 远端、main 分支后才 `git add -A -- . && commit && push`，无 force push。存在风险：`git add -A` 会把未跟踪的新增文件（含本次调查目录）一并提交；远端若有新提交需人工先核对。
- 本仓库只有 1 个 commit，**所有文件的演进历史无法从 Git 追溯**（详见 GAP_AND_RISK_REGISTER G-01）。

## 4. 调查时的工作区未提交状态（基线）

| 文件 | 状态 | 内容 |
|---|---|---|
| .gitignore | M | 新增上游档案忽略规则 6 行 |
| AGENTS.md | M | 新增"调整工具库本身"路由一行 |
| AI-Toolkit-Web.md | M | 与 AGENTS.md 同步 + prompt-brief 两条新增 |
| README.md | M | 维护规则 2 段 + 上游档案链接 |
| skills/prompt-brief/SKILL.md | M | 新增"修订已有指令""持续学习/复习"两段 |
| evals/结果.md、evals/presentations/验收.md | M | 各加 YAML frontmatter（case_id/skills/reviewed/status） |
| references/维护原则.md | ?? 未跟踪 | 维护原则来源核对表（README 已引用它） |
| 上游原始档案/ | ?? 未跟踪 | 34 项快照 + 3 元数据文件 |

未提交内容性质：2026-11-30 前后的一轮正常演进（维护规则细化、验收页结构化、档案体系上线），**尚未推送 GitHub**。远端 README/AGENTS.md 仍是旧版，与本地工作区不一致。

## 5. 重复、缺失、冲突与失效内容

**重复**：
- `AGENTS.md` 与 `AI-Toolkit-Web.md` 头部路由段落相同——属设计使然（合订本由脚本生成），实测 `build_web.py` 重生成结果与现文件逐字一致，不构成维护负担。
- `results/` 与 `code-results/`、`first-pass/` 分轮保存输出，内容不重复（不同轮次）。

**缺失**：
- 无 LICENSE 文件为本库整体声明许可证（本库文本以原创为主，上游引用已随附许可）。
- 无 CI、无 pre-commit 检查、无自动化同步（仅手动 cmd 上传）。
- `references/维护原则.md` 未提交；远端仓库 README 中指向它的链接对远端访问者无效。

**冲突**：未发现文件内容冲突。唯一不一致是本地工作区与远端 HEAD 的文档版本差异（见 §4）。

**失效**：
- `evals/compare.py` 依赖 PATH 中的 `codex` 命令，本机实测 PATH 无 codex（仅 `npx @openai/codex` 可用）→ README 的复测命令当前不能直接运行（见 ENVIRONMENT_AUDIT）。
- `evals/__pycache__/compare.cpython-314.pyc` 无用的编译缓存已入库。

**来源不明**：
- `上游原始档案` 中 ChatGPTNextWeb、aichat、CustomTkinter、openai-python、keyring、SocialSim、CPED、Emotional-Support-Conversation、SillyTavern、relational-attunement、howtotalk 等 12 个 zip 在现有 references/evals 文档中**没有提及采用关系**——它们为何归档、考察结论是什么，未在任何已读文档中记录（来源与 commit 本身已由 manifest.json 完整记录）。见 GAP_AND_RISK_REGISTER G-08。

## 6. 主要结论

1. 仓库结构清晰、职责分明（skills/references/evals/档案 四层），设计意图在 README 与两份选型文档中表述完整、可独立理解。
2. 质量验证文化是最大亮点：evals 有对照实验、原始输出、留出样例与诚实的局限说明；验收页已开始用 YAML 结构化（未提交修改）。
3. 上游证据链扎实：references 部分副本 + 945MB 完整快照 + 双清单 + SHA-256 全校验通过。
4. 主要薄弱点：Git 历史单薄（1 commit）、工作区演进未推送、档案仅本机单点备份、评测脚本与本机环境脱节（codex 不在 PATH）、部分档案的采用动机无记录。
5. 未发现现有规则文档互相矛盾之处；个人偏好（去套话、保留作者声音、按案例复测、入口短小）已固化在 SKILL.md 与 README 中，本次调查未修改任何原文件。
