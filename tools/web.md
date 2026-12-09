## 网页任务与一次投递
根据交付物选用本合订本中的方法，按需组合。程序需当前环境拥有相应脚本和依赖才能宣称执行。完成后生成一个 ZIP 供下载，根目录放 UTF-8 manifest.json 和实际附件。示例（每个新任务生成新的小写 UUID）：

    {"schema":1,"task_id":"780f331d-c6c2-435b-bb5d-1cc1b3b8d689","platform":"web","tool":"author-edit","version":"unknown","request":"用户原话","acceptance":"已核对原文，待用户审阅","files":[{"name":"原文.txt","role":"input"},{"name":"成果.txt","role":"output"}]}

输入只有聊天文本时把它保存为原文.txt。缺少任务依赖材料时向用户指出。已归档的输入可用 sha256_ref 替代 ZIP 内文件，只有本地已确认的哈希可引用。每个文件名使用不同的简单名称，支持中文，最多 100 字符。总包及解压上限 20 MB，最多 256 个文件。文本平台可交付同结构单 JSON，每项带 UTF-8 文件字节的 Base64 data。保留未知版本 unknown。将下载包放入私人 inbox，双击仓库「导入归档.cmd」；也可直接把包拖到该脚本。
