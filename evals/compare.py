"""Run three separate model conditions on supplied synthetic inputs. Requires Codex CLI login."""
import concurrent.futures
import json
import shutil
import os
import subprocess
import sys
from datetime import datetime
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = json.loads((ROOT/'evals/cases.json').read_text('utf8'))
OUT = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else ROOT/'evals'/datetime.now().strftime('run-%Y%m%d-%H%M%S')


def call(prompt, dest):
    with tempfile.TemporaryDirectory() as tmp:
        binary=shutil.which(os.environ.get('AI_TOOLKIT_CODEX','codex'))
        if not binary:
            raise RuntimeError('设置 AI_TOOLKIT_CODEX 为已安装 Codex CLI 的完整路径')
        cmd=[binary,'exec','--ephemeral','--skip-git-repo-check','--ignore-user-config','--ignore-rules','-s','read-only','-o',str(dest),'-']
        if os.environ.get('AI_TOOLKIT_MODEL'):
            cmd[2:2]=['-m',os.environ['AI_TOOLKIT_MODEL']]
        r=subprocess.run(cmd,input='只使用下面的材料。不调用工具、不访问文件。\n'+prompt,cwd=tmp,encoding='utf8',errors='replace',capture_output=True,timeout=240)
        if r.returncode or not dest.is_file():raise RuntimeError('Model run failed: '+dest.name)
        model=next((line for line in r.stderr.splitlines() if line.startswith('model:')), 'model: unreported')
        return dest.read_text('utf8'),model

def run(arm):
    styles={'direct':('',''),'upstream':('references/content-guide/pages/plain-language.md','references/spec-kit/templates/spec-template.md'),'toolkit':('skills/author-edit/SKILL.md','skills/prompt-brief/SKILL.md')}
    guide=[(ROOT/f).read_text('utf8') if f else '' for f in styles[arm]]
    request='分别完成四个独立任务。只输出 JSON 对象，键 notice、journal、talk、prompt，值为相应的成品字符串。前三项的可用写作参考：\n'+guide[0]+'\n'+json.dumps(CASES['writing'],ensure_ascii=False)+'\n第四项的可用任务规范参考：\n'+guide[1]+'\n第四项：'+CASES['brief']
    raw,model=call(request,OUT/(arm+'.txt'))
    result=json.loads(raw[raw.index('{'):raw.rindex('}')+1])
    _,executor=call(result['prompt']+'\n会议原话：\n'+CASES['material'],OUT/(arm+'-execution.txt'))
    print(arm,model,executor,flush=True)

if __name__=='__main__':
    OUT.mkdir(parents=True,exist_ok=False)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:list(pool.map(run,['direct','upstream','toolkit']))
