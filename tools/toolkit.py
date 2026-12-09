"""AI-Toolkit v0.1. Python 3.11+, private single-user archive."""
import argparse
import base64
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

import archive_core as core

ROOT = Path(__file__).resolve().parents[1]
STORE = Path(os.environ.get('AI_TOOLKIT_ARCHIVE', Path.home() / 'AI-Toolkit-Private')).expanduser().resolve()

def uid():
    return str(uuid.uuid4())

def task_path(task):
    return STORE / 'active' / str(uuid.UUID(task))

def snapshot(path, role):
    p = Path(path)
    if p.stat().st_size > 14_000_000:
        raise ValueError('本版单文件最多 14 MB')
    return dict(name=core.safe_name(p.name), role=role, data=base64.b64encode(p.read_bytes()).decode())

def stage(args):
    task = uid()
    files = [snapshot(p, 'input') for p in args.input]
    versions = {row['id']: row['version'] for row in core.read(ROOT/'tools/catalog.json')}
    doc = dict(schema=1, task_id=task, request=args.request, files=files, platform=args.platform,
               tool=args.tool, version=args.version or versions.get(args.tool,'unknown'), started_at=core.stamp())
    names = [f['name'].casefold() for f in files]
    if len(names) != len(set(names)):
        raise ValueError('输入文件重名，请为归档副本指定不同名称')
    if not args.request.strip():
        raise ValueError('任务要求为空')
    core.save(task_path(task) / 'start.json', doc)
    return task

def finalize(args):
    folder = task_path(args.task)
    doc = core.read(folder / 'start.json')
    files = doc['files'] or [dict(name='request.txt', role='input', data=base64.b64encode(doc['request'].encode()).decode())]
    files = files + [snapshot(p, 'output') for p in args.output]
    # Run evidence is a snapshot too, so each revision retains its own receipt.
    for run in sorted(folder.glob('runs/*/run.json')):
        row = snapshot(run, 'output')
        row['name'] = 'run-' + run.parent.name + '.json'
        files.append(row)
    revision = uid()
    package = dict(doc, task_id=revision, parent_task=args.task, files=files, acceptance=args.acceptance)
    with tempfile.TemporaryDirectory(dir=STORE) as tmp:
        p = Path(tmp) / 'package.json'
        core.save(p, package)
        return core.import_package(p, STORE)

def execute(args):
    folder = task_path(args.task)
    start = core.read(folder / 'start.json')
    cmd = list(args.command)
    if cmd[:1] == ['--']:
        cmd.pop(0)
    if not cmd or not shutil.which(cmd[0]):
        raise ValueError('缺少可执行命令')
    cmd[0] = shutil.which(cmd[0])
    dest = folder / 'runs' / uid()
    row = core.record_run(dest, cmd, [], [], start['request'], timeout=args.timeout)
    row.update(task_id=args.task, tool=start['tool'], version=start['version'], agent=start['platform'])
    row['inputs'] = [{'name': f['name'], 'sha256': core.digest(base64.b64decode(f['data']))}
                     for f in start['files']]
    tool = next((item for item in core.read(ROOT/'tools/catalog.json') if item['id']==start['tool']), None)
    if tool:
        row['declared_entry_sha256'] = core.digest((ROOT/tool['entry']).read_bytes())
    if Path(cmd[0]).stem.lower() == 'codex' and '--json' in cmd:
        for line in (dest / 'stdout.bin').read_bytes().splitlines():
            try:
                event = json.loads(line)
            except ValueError:
                continue
            if event.get('type') == 'thread.started':
                row['session_id'] = event.get('thread_id')
            if event.get('type') == 'turn.completed':
                row['token_usage'] = event.get('usage')
    core.save(dest / 'run.json', row)
    print(dest)
    if row['exit_code'] != 0:
        raise SystemExit(row['exit_code'] or 1)

def import_inbox(paths):
    inbox = STORE / 'inbox'
    inbox.mkdir(parents=True, exist_ok=True)
    entries = list(map(Path, paths)) or sorted(p for p in inbox.iterdir() if p.suffix.lower() in ('.json','.zip'))
    errors = []
    for entry in entries:
        try:
            print(entry.name, core.import_package(entry, STORE))
        except Exception as exc:
            errors.append(f'{entry.name}: {exc}')
    if errors:
        raise ValueError('\n'.join(errors))
    return str(inbox)

def check():
    errors = []
    index = core.read(ROOT / 'tools/catalog.json')
    for tool in index:
        path = ROOT / tool['entry']
        if not path.is_file():
            errors.append('缺少工具 ' + tool['entry'])
        elif tool.get('sha256') and core.digest(path.read_bytes()) != tool['sha256']:
            errors.append('工具内容变更 ' + tool['id'])
    built = subprocess.run([sys.executable, str(ROOT/'tools/build_web.py'), '--check'])
    if built.returncode:
        errors.append('网页合订本需要重新生成')
    tracked = subprocess.check_output(['git','ls-files','-ci','--exclude-standard','-z'],cwd=ROOT)
    if tracked:
        errors.append('存在受忽略规则保护但已跟踪的文件，请核查 git ls-files -ci --exclude-standard')
    if (STORE/'tasks').exists() or (STORE/'index.json').exists():
        errors.extend(core.check(STORE))
    if errors:
        raise ValueError('\n'.join(errors))
    return '检查通过'

def main():
    if STORE.is_relative_to(ROOT) or ROOT.is_relative_to(STORE):
        raise ValueError('请设置与正式仓库独立的私人归档目录')
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action', required=True)
    sub.add_parser('list')
    sub.add_parser('check')
    a = sub.add_parser('begin')
    for key in ['request','platform','tool']:
        a.add_argument('--'+key, required=True)
    a.add_argument('--version')
    a.add_argument('--input', action='append', default=[])
    a = sub.add_parser('finish')
    a.add_argument('task')
    a.add_argument('--output', action='append', required=True)
    a.add_argument('--acceptance', required=True)
    a = sub.add_parser('run')
    a.add_argument('task')
    a.add_argument('--timeout', type=int, default=240)
    a.add_argument('command', nargs=argparse.REMAINDER)
    a = sub.add_parser('import')
    a.add_argument('packages', nargs='*')
    a = sub.add_parser('feedback')
    a.add_argument('task')
    a.add_argument('text')
    a.add_argument('--kind', choices=['issue','hypothesis','solution','experience','preference','request','adopted','superseded'], default='issue')
    a.add_argument('--evidence', default='')
    a = sub.add_parser('search')
    a.add_argument('query')
    sub.add_parser('reindex')
    args = parser.parse_args()
    if args.action == 'list':
        return core.read(ROOT / 'tools/catalog.json')
    if args.action == 'check':
        return check()
    if args.action == 'begin':
        return stage(args)
    if args.action == 'finish':
        return finalize(args)
    if args.action == 'run':
        return execute(args)
    if args.action == 'import':
        return import_inbox(args.packages)
    if args.action == 'search':
        return core.search(STORE, args.query)
    if args.action == 'feedback':
        task = str(uuid.UUID(args.task))
        doc = core.read(STORE / 'tasks' / (task+'.json'))
        if args.kind in ('adopted','experience','superseded') and not args.evidence:
            raise ValueError('请提供采纳、验证或替代依据')
        record = dict(id=uid(), task_id=task, raw_text=args.text, tool=doc.get('tool','unknown'),
                      version=doc.get('version','unknown'), kind=args.kind, evidence=args.evidence,
                      status='evidence-supplied' if args.evidence else 'unverified', created_at=core.stamp())
        core.save(STORE/'feedback'/(record['id']+'.json'),record)
        return record
    if args.action == 'reindex':
        STORE.mkdir(parents=True,exist_ok=True)
        lock = STORE/'.import.lock'
        with lock.open('x'):
            pass
        try:
            if core.check(STORE,index=False):
                raise ValueError('请先从备份恢复缺失对象')
            if (STORE/'index.json').exists():
                for key,expected in core.read(STORE/'index.json').items():
                    manifest = STORE/'tasks'/(str(uuid.UUID(key))+'.json')
                    if not manifest.exists() or core.digest(manifest.read_bytes())!=expected:
                        raise ValueError('已登记任务缺失或改变，请先核对备份')
            return core.rebuild(STORE)
        finally:
            lock.unlink()

if __name__ == '__main__':
    try:
        value = main()
        if value is not None:
            print(value if isinstance(value,str) else json.dumps(value,ensure_ascii=False,indent=2))
    except Exception as exc:
        sys.exit(f'失败: {exc}')

