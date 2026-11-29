# AI-Toolkit
桌面工具库有写作、提示词和演示文稿三个入口。直接说你要的交付物即可。例如“把这段话整理成发给组员的通知”或“我想让网页版模型核对这份纪要，帮我写可复制的指令”。

## 使用
- **本机 Codex、WorkBuddy**：三个技能已通过目录链接接入用户技能目录，原件都在本项目的 skills 内。在新会话使用。若客户端不扫描链接，给它本目录的 AGENTS.md 路径，要求按入口读取所需技能。文字技能无需安装依赖。制作和渲染 PPT 所需环境见下文。
- **网页模型**：只做写作时上传 skills/author-edit/SKILL.md，只做提示词时上传 skills/prompt-brief/SKILL.md。长期混用可将 AI-Toolkit-Web.md 上传到一个项目，在项目说明里写“根据交付物选用附件中的对应方法”。上传本身不会自动影响其他聊天。
- **换电脑**：复制目录即可。支持 Agent Skills 的客户端可以将三个技能目录链接或复制到它的技能目录；不支持自动发现时读取 AGENTS.md。网页附件、原始数据、授权的系统操作是三个独立输入，工具库只提供方法。

## 目录与维护
AGENTS.md 是路由；skills 是实际执行规则；references 保存冻结的上游材料与许可；evals 保存案例、实测结果和评价。提示词是交给下游的成品，运行所需材料或占位符须随成品交代。
修改优先从失败样例开始，把它与原材料、好坏判断写入 evals。修改对应技能后，用相同模型和输入复测，先看下游成品。新增独立交付类型时才增加 skills/<名称>/SKILL.md 和 AGENTS.md 中的一条路由。替换上游文件时核对许可证、提交和校验值。
网页合订本从原件生成。运行 `python tools/build_web.py` 后重新上传即可。按需复测用 `python evals/compare.py 新结果目录`（需要已登录的 Codex CLI，会进行六次模型调用；默认使用合成测试材料）。[资源取舍](references/选择依据.md) · [对照实验](evals/结果.md)

## 制作演示文稿
说清谁来听、要讲多久，再附材料、模板或参考页。例如“给初学者讲清这段二分查找，做三页可编辑 PPT”。本地 Agent 读取 [制作技能](skills/presentation-design/SKILL.md)；网页版可以上传同一文件或更新后的合订本。有文件工具时生成 PPTX，只有文本能力时交付逐页可制作稿。
Windows 已装 PowerPoint 时，可用技能内 scripts/render.ps1 将 PPTX 导成逐页 PNG 并提示部分边界问题。Python 样例依赖 python-pptx==1.0.2；其他平台可用本地办公软件导出 PDF 再转图片。[实测与成品](evals/presentations/验收.md) · [开源选型](references/presentations/选择记录.md)

## 上传到 GitHub
双击同目录的「上传工具箱.cmd」。它会把本工具箱中新增、修改、删除的非忽略文件提交并推送到 GitHub 的 main 分支；首次可能需要登录 GitHub 和配置 Git 提交身份。新增的个人资料请放在工具箱之外。若远端已有本机没有的提交，先核对合并，再次双击即可。
