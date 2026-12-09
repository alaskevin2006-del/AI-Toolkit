# GAP_AND_RISK_REGISTER — 问题、缺口与重构风险登记

调查日期：2026-12-09
编号规则：G=缺口/风险。每条含证据与建议。优先级：P1=重构前必须处理；P2=重构时应处理；P3=可延后。

---

| 编号 | 类别 | 问题描述 | 证据 | 影响 | 优先级 |
|---|---|---|---|---|---|
| G-01 | Git 历史 | 整个仓库仅 1 个 initial commit（2026-11-29），所有文件的演进过程（11-29 至 11-30 的技能编写、评测、档案建设）无法从 Git 追溯 | `git log` 仅 821dc45；`git reflog` 无前史 | 历史版本缺失；无法用 Git 恢复中间状态；重构若出错无回滚点 | P1 |
| G-02 | 同步状态 | 7 个文件的工作区修改 + 2 个未跟踪条目未提交未推送；远端 README/AGENTS.md 与本地不一致，远端引用"维护原则.md"会 404 | `git status` 实测；`git ls-remote` 与本地 diff 对照 | 换机/磁盘故障丢失本轮演进；GitHub 访问者看到旧文档；后续重构基线不明 | P1 |
| G-03 | 档案恢复 | 上游原始档案 12 个 zip 的 manifest URL 为分支快照（zip/main、zip/master、zip/release 等），restore.py 按 URL 下载后以归档时 commit 的 SHA 校验，分支前进后将下载到新内容、SHA 不符而恢复失败 | manifest.json 实读：PresentBench=zip/main、howtotalk=zip/master、SillyTavern=zip/release 等 12 条 | 换机后这 12 项可能无法自动恢复；须在分支前进前将 URL 改为 commit 形式（codeload 支持 zip/<sha>） | P1 |
| G-04 | 档案单点 | 945MB 上游档案仅存本机，被 .gitignore 排除，远端无副本；唯一恢复途径是上游 GitHub 仍在 | .gitignore 规则 + 远端树无档案文件；外部抽查 5 个 URL 当前 200（抽查≠保证） | 本机磁盘故障且上游失效=档案永久丢失；重要上游材料无异地备份 | P1 |
| G-05 | 环境耦合 | 技能链接路径 `/c/Users/Kevin/Desktop/AI-Toolkit/...` 依赖桌面 junction（C:\Users\Kevin\Desktop → D:\Desktop）；junction 改变则三技能在 WorkBuddy 全部失效 | 链接与 junction 实测 | 换机需重建链接；README 已有"换电脑复制目录"指引但未覆盖链接重建步骤 | P2 |
| G-06 | 评测可复现性 | compare.py/code_case.py 依赖 PATH 中 `codex`，本机实测无此命令（仅 npx 可用）→ README 复测命令当前跑不起来；且脚本不锁定模型，模型随 ~/.codex/config.toml 漂移（评测记录 gpt-6.2-sol，现配置 gpt-6-astra） | 实测 `shutil.which('codex')` 前提；config.toml 实读；结果.md 记录 | "相同模型和输入复测"的维护规则实际无法严格执行，对照基线漂移 | P1 |
| G-07 | 环境文档化 | python-pptx 1.0.2 装在 WorkBuddy managed venv（`~/.workbuddy/binaries/python/envs/default`），系统默认 python 无 pptx；README/选择记录均未写明具体环境路径 | 两个 Python 实测对比 | 换机/环境重建时样例复现脚本报 ImportError，排查成本高 | P2 |
| G-08 | 来源动机缺失 | 上游档案 12 个 zip（ChatGPTNextWeb、aichat、CustomTkinter、openai-python、keyring、SocialSim、CPED、Emotional-Support-Conversation、SillyTavern、relational-attunement、howtotalk、PresentBench）在本库全部文档中无"为何收集、考察结论"记录；其中部分项目许可未核验 | 全仓 Grep 三份选型/维护文档均未提及；档案实盘存在 | 后续整理无法判断这些材料是继续保留、剔除还是纳入引用；直接删除有丢失考察成果的风险 | P1 |
| G-09 | 仓库卫生 | `evals/__pycache__/compare.cpython-314.pyc` 已提交进 HEAD（Python 3.14 字节码，与当前 3.13 环境不匹配）；.gitignore 已忽略该目录但对已跟踪文件无效 | `git ls-tree -r HEAD` 含该文件；本地 3.13 实测 | 无用二进制污染仓库、可能引发误读 | P3 |
| G-10 | 自动归档 | 三平台均无"自动记录任务初始材料、调用信息与成果"的现成规则：AGENTS.md 无记录要求；WorkBuddy workspace memory 机制存在但本项目零日志；Codex 依赖调用者显式 -o | AGENTS.md 实读；`.workbuddy` 目录不存在实测 | 已解决问题的经验只靠 evals 手工沉淀；非评测类任务的输入输出与过程无系统留存，问题解决经验可能重复流失 | P2 |
| G-11 | 合订本一致性 | AI-Toolkit-Web.md 是生成物，当前与源一致（实测重生成逐字相同）；但一致性依赖人记得重跑 build_web.py，无自动校验 | 实测一致 + 代码审读 | 漏跑脚本时网页端拿到过期规则 | P3 |
| G-12 | 一键上传副作用 | 上传工具箱.cmd `git add -A -- .` 会把所有未跟踪文件（含本次调查目录、未来任何新文件）无条件纳入提交 | 脚本实读 | 误传个人材料或未完成成果；README 提醒"个人资料放工具箱之外"，但无逐项确认机制 | P2 |
| G-13 | 评测样本局限 | 现有评测为单模型、小样本、非盲评、合成材料；结果.md 已自述"无证据表明工具库普遍超越直接提问" | 结果.md 原文 | 架构重构若以"现有技能优于基线"为前提会缺乏证据；跨模型、真实任务的效果未知 | P3（不阻塞重构，但决策时须按现状表述） |
| G-14 | 验证覆盖不均 | references 内落盘文件的 SHA-256 本次未逐文件重算（仅档案目录 34 项全量校验）；sources.json 无 restore 脚本可自动校验 references | 调查方法记录 | 引用材料的防篡改/防误改保障弱于档案目录 | P3 |

---

## 历史缺失总结

1. **版本历史缺失**：单 commit，无法追溯任意文件的既往版本（G-01）。
2. **演进中间态缺失**：11-29~11-30 的技能起草、评测迭代中间产物仅剩 evals 内有意保留的 first-pass/results 两轮快照；其他中间版本已不可考（G-01）。
3. **部分档案动机缺失**：12 个 zip 的考察过程无记录（G-08）。
4. **未提交改动悬空**：工作区 7 改 + 2 未跟踪（G-02），这是当前最现实的"信息丢失风险"——任何磁盘操作、错误 reset 或误删都会让本轮演进消失。

## 重构风险提示（供架构设计阶段使用）

- **基线选择**：架构设计应把「本地工作区（含未提交修改）」作为事实基线，而非 GitHub 远端；两者目前文档层不一致（G-02）。
- **档案迁移**：任何重组方案必须先解决 G-03/G-04（档案可恢复性 + 异地备份）再移动目录，避免 945MB 快照在重构中成为孤悬资产。
- **评测再跑**：重构后的复测无法在当前机器直接执行（G-06），需先修复调用路径或明确放弃"同模型复测"承诺。
- **风险级联**：G-02 与 G-08 若在重构前未处理，架构文档引用"维护原则.md"或声称档案有明确用途时，会出现引用悬空与用途不明。
