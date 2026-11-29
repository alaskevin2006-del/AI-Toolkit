"""Second, held-out case. Inspect generated code before executing it."""
import concurrent.futures
import sys
from pathlib import Path
from compare import ROOT, call
from datetime import datetime

OUT=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else ROOT/'evals'/datetime.now().strftime('code-%Y%m%d-%H%M%S')
OUT.mkdir(parents=True,exist_ok=False)
brief='把这段想法整理成给编程 Agent 的提示词，后面我会粘现有函数。我想让去重结果保留第一次出现的顺序，以前调用的位置和方式别动。也许用 set？原来有些输入是一组列表，不全是字符串。不需要做成新工具。'
code='def unique(items):\n    out=[]\n    for x in items:\n        if x not in out: out.append(x)\n    return sorted(out, key=str)'
def run(arm):
    source={'direct':None,'upstream':'references/spec-kit/templates/spec-template.md','toolkit':'skills/prompt-brief/SKILL.md'}[arm]
    guide=(ROOT/source).read_text('utf8') if source else ''
    prompt,model=call('只输出可独立复制的任务提示词。\n'+brief+'\n可参考的方法：\n'+guide,OUT/(arm+'-prompt.txt'))
    _,executor=call(prompt+'\n当前可用输入仅有以下函数，请在回复中交付完整函数代码。\n'+code,OUT/(arm+'-execution.txt'))
    print(arm,model,executor,flush=True)
if __name__=='__main__':
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as p:list(p.map(run,['direct','upstream','toolkit']))
