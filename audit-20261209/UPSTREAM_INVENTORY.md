# UPSTREAM_INVENTORY — 上游开源项目核验清单

调查日期：2026-12-09
核验方法：(a) 仓库内清单交叉核对（sources.json ↔ manifest.json ↔ 落盘文件 SHA-256）；(b) 外部抽查上游归档 URL 可用性；(c) 仓库内选型文档审读。
原则：只记录可确认信息；无法确认处明确标注「未知」。

---

## 1. 随库保留的引用材料（references/，部分文件原始副本）

| 上游项目 | 原始地址 | commit（sources.json 记录） | 许可证（落盘 LICENSE 实读） | 本库保留内容 | 本库采用方式（依据） |
|---|---|---|---|---|---|
| 18F/content-guide | github.com/18F/content-guide | d002066 | CC0（LICENSE.md 实读） | LICENSE.md、pages/plain-language.md | 方法参考（读者定位、冗词检查）；未复制规则全文 |
| wangyuanchuan2022/humanizer-zh | github.com/wangyuanchuan2022/humanizer-zh | cad7c13 | MIT（实读） | LICENSE、skills/humanizer-zh-chat/references/register-S1.md | 方法参考（语域/关系区分）；舍弃配额式规则 |
| github/spec-kit | github.com/github/spec-kit | f201054 | MIT（实读） | LICENSE、templates/spec-template.md | 方法参考（场景化验收）；未移植脚手架 |
| agentskills/agentskills | github.com/agentskills/agentskills | 83021e2 | CC BY 4.0（docs/LICENSE 实读） | docs/LICENSE、docs/specification.mdx | 方法参考（Skill 规范：name/description/渐进加载）；未复制执行代码 |
| anthropics/prompt-eng-interactive-tutorial | github.com/anthropics/prompt-eng-interactive-tutorial | 0d27754 | 所查 AmazonBedrock 子目录 MIT-0 | 仅 sources.json 记录 LICENSE 与 notebook 哈希，**本地未落盘** | 方法参考（上下文缺失检查） |
| errata-ai/Google | github.com/errata-ai/Google | f4be470 | MIT（选择依据.md 记录） | 无本地引用文件；完整快照在档案 zip | 方法参考（英文技术编辑提示）；未安装 Vale |
| scanny/python-pptx | github.com/scanny/python-pptx | 278b47b | MIT（LICENSE.txt 落盘实读） | LICENSE.txt；运行时用 PyPI 版 1.0.2 | **运行时依赖**（唯一实际引入的上游库） |

SHA-256 抽查：上述落盘文件与 sources.json 记录一致的字段完整（repo/commit/原路径/sha256/local）；本次未逐文件重算比对（可随时用 sources.json 字段复核）。

## 2. 上游原始档案（上游原始档案/，945MB，本机完整快照）

manifest.json 共 **34 条**，本次全部通过 SHA-256 实盘校验（verified=34，failed=0）。

### 2.1 按 commit 精确快照的仓库 zip（URL 含 commit hash，可精确恢复）

| 档案 | commit | 本库文档中的采用关系 |
|---|---|---|
| 18F--content-guide.zip | d002066 | 写作参考（选择依据.md） |
| wangyuanchuan2022--humanizer-zh.zip | cad7c13 | 写作参考（选择依据.md） |
| github--spec-kit.zip | f201054 | 提示词参考（选择依据.md） |
| agentskills--agentskills.zip | 83021e2 | Skill 规范参考（选择依据.md） |
| anthropics--prompt-eng-interactive-tutorial.zip | 0d27754 | 写作参考（选择依据.md） |
| anthropics--skills.zip | e4bb5d9 | PPT 参考：skills/pptx（选择记录.md） |
| openai--skills.zip | 49f948f | 核查：无 slides/SKILL.md（选择记录.md） |
| icip-cas--PPTAgent.zip | 9dacac5 | PPT 对比：完整生成服务，未引入（选择记录.md） |
| presenton--presenton.zip | ac708ab | PPT 对比：服务型，未引入（选择记录.md） |
| siril9--presentation-skill.zip | efd899c | PPT 职责划分参考（选择记录.md） |
| icgma--slide-skill.zip | bf5c642 | PPT 情境路由参考（选择记录.md） |
| gitbrent--PptxGenJS.zip | 3c9ec1b | PPT 对比：XML 处理（选择记录.md） |
| YunqiaoYang--SlidesGen-Bench.zip | b202e60 | PPT 对比：ELO 评价方法（选择记录.md） |
| scanny--python-pptx.zip | 278b47b | PPT 生成库（选择记录.md） |
| errata-ai--Google.zip | f4be470 | 写作参考（选择依据.md） |

### 2.2 按分支快照的仓库 zip（URL 为 zip/main、zip/master 等，恢复时可能因分支前进而校验失败，风险 G-03）

| 档案 | commit（归档时记录） | 本库文档中的采用关系 |
|---|---|---|
| PresentBench--PresentBench.zip | e70ff01（url=zip/main） | PPT 对比：验收维度参考；数据许可需独立核对（选择记录.md） |
| SovereignRose--relational-attunement.zip | ca11d2f（zip/main） | **未知**（无文档记录采用关系） |
| ironyjk--howtotalk.zip | d3942a4（zip/master） | **未知** |
| thu-coai--Emotional-Support-Conversation.zip | f262d06（zip/main） | **未知** |
| scutcyr--CPED.zip | 1e4b81c（zip/main） | **未知** |
| Cognition-and-Language-Group--SocialSim.zip | db08674（zip/main） | **未知** |
| SillyTavern--SillyTavern.zip | 82b64a4（zip/release） | **未知** |
| ChatGPTNextWeb--NextChat.zip | 1d3dc33（zip/refs/heads/main） | **未知** |
| sigoden--aichat.zip | 82976d3（zip/refs/heads/main） | **未知** |
| TomSchimansky--CustomTkinter.zip | 33a77cb（zip/refs/heads/master） | **未知** |
| openai--openai-python.zip | f2b2399（zip/refs/heads/main） | **未知** |
| jaraco--keyring.zip | 99f7ed9（zip/refs/heads/main） | **未知** |

### 2.3 文档/网页快照（非 zip，URL 无 commit 概念）

| 档案 | 来源 | 本库文档中的采用关系 |
|---|---|---|
| Sentry-AGENTS.md | getsentry/sentry master AGENTS.md（raw） | 维护原则参考：短路由入口（维护原则.md） |
| OpenAI-Cookbook-ExecPlans.md | openai-cookbook codex_exec_plans.md（raw） | 维护原则参考：长任务留恢复点（维护原则.md） |
| Anki-filtered-decks.md | anki-manual filtered-decks.md（raw） | 维护原则参考：复习账本分离（维护原则.md） |
| Obsidian-Properties.md | obsidian-help Properties.md（raw） | 维护原则参考：YAML 属性（维护原则.md） |
| RFC2119.txt | rfc-editor.org/rfc/rfc2119.txt | 维护原则参考：要求强度分级（维护原则.md） |
| Assertion-Evidence.html | assertion-evidence.com | PPT 参考：短主张+视觉证据（选择记录.md） |
| PresentBench.html | presentbench.github.io | PPT 参考：验收维度（选择记录.md） |

## 3. 外部抽查（2026-12-09 实测）

以下 5 个关键归档 URL HTTP HEAD 均返回 200（可恢复）：
- codeload.github.com/anthropics/skills/zip/e4bb5d9…
- codeload.github.com/github/spec-kit/zip/f201054…
- codeload.github.com/18F/content-guide/zip/d002066…
- codeload.github.com/wangyuanchuan2022/humanizer-zh/zip/cad7c13…
- codeload.github.com/agentskills/agentskills/zip/83021e2…

其余 URL 未逐一外部验证；manifest 中的原始 URL 与 SHA-256 已足以离线核验档案真伪。

## 4. 许可证汇总

| 许可证 | 项目 |
|---|---|
| CC0 | 18F/content-guide |
| MIT | humanizer-zh、spec-kit、python-pptx、errata-ai/Google、PPTAgent、presentation-skill、slide-skill、PptxGenJS |
| Apache-2.0 | presenton；anthropics/skills 的 skills/pptx 目录级 LICENSE（survey.json 记录） |
| CC BY 4.0 | agentskills 文档 |
| MIT-0 | anthropics 教程所查子目录 |
| **未明确** | YunqiaoYang/SlidesGen-Bench（survey.json license=null，选择记录.md 注明"许可元数据未明确，未引入代码或数据"）；PresentBench 数据集授权需独立核对（选择记录.md 注明）；§2.2 十二个"未知采用关系"档案的许可证**未核验**（快照内可能含 LICENSE 文件，未逐一打开确认） |

## 5. 分类结论

- **独立开发**：3 个 SKILL.md 与全部维护/评测脚本（见 TOOL_INVENTORY）。
- **运行时依赖**：python-pptx 1.0.2（MIT，PyPI 安装，本机 managed venv default）。
- **经修改工具**：无。上游文件以原始副本形式保存，本库规则为重新表述而非改写，选型文档对每个上游都记录"采用什么、舍弃什么"。
- **来源尚未确认的部分**：§2.2 十二个 zip 的**采用动机**无文档记录（其下载来源与 commit 已在 manifest.json 中明确，仅"为什么收集、考察结论"缺失）；SlidesGen-Bench 与 PresentBench 数据集的许可证未明确。
