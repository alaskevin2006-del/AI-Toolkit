# AI-Toolkit
v0.1 的工具清单在 [tools/catalog.json](tools/catalog.json)。运行 `python tools/toolkit.py list` 可查看能力、版本、依赖和调用示例。脚本需要 Python 3.11 或更高版本。

## 网页端 GPT
将 [AI-Toolkit-Web.md](AI-Toolkit-Web.md) 上传到项目，在项目说明中写“根据任务选择合订本中的方法，完成后按合订本生成归档包”。日常只需提交任务和材料。完成后下载一个 ZIP，拖到「导入归档.cmd」。也可把一批包放进私人档案的 inbox，再双击该脚本。重复投递会复用同一任务；冲突会保留旧记录并报告文件名。[包格式与示例](tools/web.md)

## 本地任务
Codex 和 WorkBuddy 从 AGENTS.md 进入，按任务选择技能或脚本，由 Agent 执行下列步骤。默认私人档案是用户主目录下的 AI-Toolkit-Private，可设置 AI_TOOLKIT_ARCHIVE 为仓库外的独立目录。每个用户使用自己的可信本地目录。PowerShell 示例在仓库根目录执行。

```powershell
$task = python -X utf8 tools/toolkit.py begin --platform Codex --tool skill-validator --request '检查写作技能的元数据' --input skills/author-edit/SKILL.md
python -X utf8 tools/toolkit.py run $task -- python -X utf8 vendor/skill-validator/quick_validate.py skills/author-edit
```

run 打印本次运行目录。将该目录的 stdout.bin 作为校验成果，或指定实际生成的文件，然后执行：

```powershell
python -X utf8 tools/toolkit.py finish $task --output <成果路径> --acceptance '已核对字段，正文待审阅'
python -X utf8 tools/toolkit.py feedback <finish返回的task_id> '建议下次补充中文字段用例' --kind solution
python -X utf8 tools/toolkit.py search skill-validator
python -X utf8 tools/toolkit.py check
```

每份材料使用一个 --input，每件成果使用一个 --output。begin 在执行前保存输入字节。工具版本优先采用调用者提供的 --version，其次读取索引；未知记 unknown。纯写作可从 begin 直接进入 finish。每次 finish 创建不可覆盖的修订，parent_task 关联相同任务起点。生成文件使用不同的归档文件名，单文件最多 14 MB，完整本地包最多 20 MB。大成果另行保留并提交带大小和哈希的清单，注明它只归档了清单。

run 保存指定命令、执行状态、耗时、可执行文件哈希与输出流；Codex CLI 使用 exec --json 时还提取实际返回的会话标识和用量。含凭据的命令不要交给运行包装器。WorkBuddy 用同一流程，--platform 改为 WorkBuddy。AI 可代填反馈的任务、工具、版本；工具修改前先 search。kind 可用 issue、hypothesis、solution、experience、preference、request、adopted、superseded。已验证经验、正式采纳、替代分别附 --evidence 说明测试或用户决定；后续状态用新记录引用旧 ID。

## 引入工具和恢复
先检索工具 ID 的历史反馈。为候选在索引增加一项，按现有条目填写用途、来源、commit、许可、依赖、调用、局限与入口。运行原版完成一个小任务并归档；获准分发的原版程序单独放 vendor，保留许可与哈希。更新索引后运行 `python tools/build_web.py` 与 `python tools/toolkit.py check`。上游资料见[来源清单](上游原始档案/manifest.json)，12 项固定提交下载核验见[逐项结果](references/pinned-downloads.json)。

查看历史可运行 `git log --oneline -- <路径>` 与 `git diff 2a9b847 HEAD -- <路径>`。三项整合技能的建设前版本保留在 2a9b847。历史工具树可用 `git archive --format=zip -o ../toolkit-history.zip 2a9b847` 导出到新位置。私人档案及原始 ZIP 另做文件备份；先停止写入，再复制整个档案到独立磁盘。恢复到新的空目录，设置 AI_TOOLKIT_ARCHIVE 后运行 check。仅索引丢失时运行 reindex；若清单或对象丢失，先从备份恢复。遗留 .import.lock 只在确认没有导入进程且备份已完成后人工移除。[建设基线与验收](V0.1-验收.md)
桌面工具库有写作、提示词和演示文稿三个入口。直接说你要的交付物即可。例如“把这段话整理成发给组员的通知”或“我想让网页版模型核对这份纪要，帮我写可复制的指令”。

## 使用
- **本机 Codex、WorkBuddy**：三个技能已通过目录链接接入用户技能目录，原件都在本项目的 skills 内。在新会话使用。若客户端不扫描链接，给它本目录的 AGENTS.md 路径，要求按入口读取所需技能。文字技能无需安装依赖。制作和渲染 PPT 所需环境见下文。
- **网页模型**：只做写作时上传 skills/author-edit/SKILL.md，只做提示词时上传 skills/prompt-brief/SKILL.md。长期混用可将 AI-Toolkit-Web.md 上传到一个项目，在项目说明里写“根据交付物选用附件中的对应方法”。上传本身不会自动影响其他聊天。
- **换电脑**：复制目录即可。支持 Agent Skills 的客户端可以将三个技能目录链接或复制到它的技能目录；不支持自动发现时读取 AGENTS.md。网页附件、原始数据、授权的系统操作是三个独立输入，工具库只提供方法。

## 目录与维护
AGENTS.md 是路由；skills 是实际执行规则；references 保存冻结的上游材料与许可；evals 保存案例、实测结果和评价。提示词是交给下游的成品，运行所需材料或占位符须随成品交代。
修改优先从失败样例开始，把它与原材料、好坏判断写入 evals。修改对应技能后，用相同模型和输入复测，先看下游成品。新增独立交付类型时才增加 skills/<名称>/SKILL.md 和 AGENTS.md 中的一条路由。替换上游文件时核对许可证、提交和校验值。
入口尽量短，接近 60 行时检查能否把专项细节链接到对应技能。跨多次执行的复杂改动可留一份进展文档，记下未解决的问题与恢复验证的方法。修订规则前写出一条能区分新旧行为的验收例，并核对旧规则中仍适用的部分。
复测沿用同一案例标识和输入，按次保存输出与评价。Markdown 验收页用 YAML 属性记录稳定的 `case_id`、对应的 `skills`、本轮 `reviewed` 日期及 `status`。当下结论写在验收页；要追溯判断时读它链接的历史输出。后续运行使用新目录。Obsidian 中可用 `[skills:prompt-brief]` 找到提示词验收页，普通 Agent 也可以直接搜索这些字段。[六项来源与适用范围](references/维护原则.md)

网页合订本从原件生成。运行 `python tools/build_web.py` 后重新上传即可。按需复测用 `python evals/compare.py 新结果目录`（需要已登录的 Codex CLI，会进行六次模型调用；默认使用合成测试材料）。[资源取舍](references/选择依据.md) · [对照实验](evals/结果.md)

## 制作演示文稿
说清谁来听、要讲多久，再附材料、模板或参考页。例如“给初学者讲清这段二分查找，做三页可编辑 PPT”。本地 Agent 读取 [制作技能](skills/presentation-design/SKILL.md)；网页版可以上传同一文件或更新后的合订本。有文件工具时生成 PPTX，只有文本能力时交付逐页可制作稿。
Windows 已装 PowerPoint 时，可用技能内 scripts/render.ps1 将 PPTX 导成逐页 PNG 并提示部分边界问题。Python 样例依赖 python-pptx==1.0.2；其他平台可用本地办公软件导出 PDF 再转图片。[实测与成品](evals/presentations/验收.md) · [开源选型](references/presentations/选择记录.md)

## 上传到 GitHub
「上传工具箱.cmd」现在仅运行检查并展示工作树和暂存区摘要。发布前逐文件暂存公开内容，检查 git diff --cached，按需手动提交与推送。私人会话、上游原包与审计目录默认留在本机。

上游原文件、来源清单和跨电脑恢复方式见[上游原始档案](上游原始档案/README.md)。
