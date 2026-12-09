"""Single-user local archive, derived from the four feasibility prototypes."""
import argparse, base64, hashlib, json, os, re, subprocess, time, uuid, zipfile
from pathlib import Path
from datetime import datetime, timezone

def digest(data): return hashlib.sha256(data).hexdigest()
def canonical(obj): return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode('utf8')
def read(p): return json.loads(Path(p).read_text('utf-8-sig'))
def save(p, obj):
    p=Path(p); p.parent.mkdir(parents=True, exist_ok=True)
    tmp=p.with_name(p.name+'.'+uuid.uuid4().hex+'.tmp')
    tmp.write_bytes(canonical(obj)); os.replace(tmp,p)
def stamp(): return datetime.now(timezone.utc).isoformat()
def safe_name(name):
    if not isinstance(name,str) or not name or len(name)>100 or re.search(r'[\\/:*?"<>|\x00-\x1f]',name) or name.endswith((' ','.')) or name in ('.','..'):
        raise ValueError('unsafe filename')
    if name.split('.')[0].upper() in {'CON','PRN','AUX','NUL',*[f'{x}{i}' for x in ('COM','LPT') for i in range(1,10)]}:
        raise ValueError('reserved filename')
    return name
def load_package(p):
    p=Path(p)
    if p.stat().st_size>20_000_000: raise ValueError('package too large')
    if p.suffix.lower()=='.zip':
        with zipfile.ZipFile(p) as z:
            names=z.namelist()
            if len(names)!=len(set(names)) or 'manifest.json' not in names: raise ValueError('zip manifest/duplicate')
            if sum(i.file_size for i in z.infolist())>20_000_000: raise ValueError('expanded package too large')
            if len(names)>257: raise ValueError('too many files')
            for n in names: safe_name(n)
            m=json.loads(z.read('manifest.json').decode('utf-8-sig'))
            declared={f['name'] for f in m['files'] if 'sha256_ref' not in f}
            if set(names)!={'manifest.json'}|declared: raise ValueError('unexpected zip entry')
            for f in m['files']:
                if f['name'].casefold()=='manifest.json': raise ValueError('reserved package name')
                if 'sha256_ref' not in f: f['data']=base64.b64encode(z.read(f['name'])).decode()
            return m
    return read(p)
def import_package(package, archive, fail_after_commit=False):
    a=Path(archive); a.mkdir(parents=True,exist_ok=True)
    lock=a/'.import.lock'
    try: fd=os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY)
    except FileExistsError: raise ValueError('archive locked; inspect owner before manual recovery')
    os.close(fd)
    try:
        m=load_package(package)
        if m.get('schema')!=1 or not isinstance(m.get('request'),str) or not m['request'].strip(): raise ValueError('missing request/schema')
        task=m.get('task_id'); uuid.UUID(task)
        if task!=str(uuid.UUID(task)): raise ValueError('noncanonical task id')
        if not isinstance(m.get('files'),list) or not m['files']: raise ValueError('missing files')
        if len(m['files'])>256: raise ValueError('too many files')
        # Never silently rebuild over an indexed task deletion or manifest edit.
        if (a/'index.json').exists():
            for key,expected in read(a/'index.json').items():
                old=a/'tasks'/(str(uuid.UUID(key))+'.json')
                if not old.is_file() or digest(old.read_bytes())!=expected:
                    raise ValueError('indexed task changed or missing; restore backup')
        seen=set(); fs=[]; blobs={}
        for f in m['files']:
            name=safe_name(f['name'])
            if name.casefold() in seen: raise ValueError('filename collision')
            seen.add(name.casefold())
            if f.get('role') not in ('input','output'): raise ValueError('bad role')
            if ('data' in f)==('sha256_ref' in f): raise ValueError('choose payload or local hash reference')
            if 'data' in f: data=base64.b64decode(f['data'],validate=True)
            else:
                h=f['sha256_ref']
                if not re.fullmatch('[a-f0-9]{64}',h): raise ValueError('invalid hash reference')
                data=(a/'objects'/h).read_bytes()
                if digest(data)!=h: raise ValueError('reference corrupt')
            h=digest(data)
            if 'sha256' in f and f['sha256']!=h: raise ValueError('payload hash mismatch')
            blobs[h]=data; fs.append({'name':name,'role':f['role'],'sha256':h,'size':len(data)})
        if {f['role'] for f in fs}!={'input','output'}: raise ValueError('input/output required')
        doc={'schema':1,'task_id':task,'request':m['request'],'files':fs}
        for key in ('platform','tool','version','parent_task','acceptance','started_at'):
            value=m.get(key,'unknown')
            if not isinstance(value,str): raise ValueError('invalid metadata: '+key)
            doc[key]=value
        dest=a/'tasks'/f'{task}.json'
        if dest.exists():
            if read(dest)!=doc: raise ValueError('task id conflict')
            if check(a, index=False): raise ValueError('existing archive corrupt')
            rebuild(a); return {'state':'duplicate','task_id':task}
        for h,data in blobs.items():
            p=a/'objects'/h; p.parent.mkdir(exist_ok=True)
            if p.exists() and digest(p.read_bytes())!=h: raise ValueError('object corrupt')
            if not p.exists():
                tmp=p.with_suffix('.'+uuid.uuid4().hex+'.tmp')
                tmp.write_bytes(data)
                os.replace(tmp,p)
        save(dest,doc)
        if fail_after_commit: raise RuntimeError('injected crash after task commit')
        rebuild(a); return {'state':'imported','task_id':task}
    finally: lock.unlink()
def rebuild(a):
    a=Path(a); rows={p.stem:digest(p.read_bytes()) for p in sorted((a/'tasks').glob('*.json'))}
    save(a/'index.json',rows); return rows
def check(a,index=True):
    a=Path(a); errors=[]; actual={}
    for p in sorted((a/'tasks').glob('*.json')):
        actual[p.stem]=digest(p.read_bytes())
        try:
            m=read(p)
            for f in m['files']:
                h=f['sha256']
                if not re.fullmatch('[a-f0-9]{64}',h): raise ValueError('invalid hash')
                b=a/'objects'/h
                if not b.exists(): errors.append('missing object: '+f['name'])
                elif digest(b.read_bytes())!=h: errors.append('hash mismatch: '+f['name'])
        except (ValueError,KeyError): errors.append('invalid manifest: '+p.name)
    if index:
        try:
            if read(a/'index.json')!=actual: errors.append('index mismatch (task deletion or stale index)')
        except (ValueError,FileNotFoundError): errors.append('index missing/invalid')
    return errors
def record_run(dest, command, inputs, outputs, request, timeout=20):
    dest=Path(dest); dest.mkdir(parents=True,exist_ok=False)
    def inventory(paths):
        return [{'path':str(Path(p).resolve()),'sha256':digest(Path(p).read_bytes()) if Path(p).is_file() else None} for p in paths]
    before=inventory(inputs); started=stamp(); start=time.monotonic()
    try:
        r=subprocess.run(command,capture_output=True,timeout=timeout,shell=False)
        code=r.returncode; out=r.stdout; err=r.stderr; failure=None
    except (subprocess.TimeoutExpired,OSError) as e:
        code=None; out=b''; err=b''; failure=type(e).__name__
    (dest/'stdout.bin').write_bytes(out); (dest/'stderr.bin').write_bytes(err)
    doc={'run_id':str(uuid.uuid4()),'request':request,'command':command,'started_at':started,'elapsed_seconds':time.monotonic()-start,'exit_code':code,'failure':failure,'inputs':before,'outputs':inventory(outputs),'executable':inventory([command[0]]),'agent':'Codex orchestrated subprocess','model':None,'session_id':None,'token_usage':None,'unknown_reason':'wrapper does not receive model/session/token fields; version must be separately probed','stdout_sha256':digest(out),'stderr_sha256':digest(err)}
    save(dest/'run.json',doc); return doc
def search(a,query):
    return [read(p) for p in (Path(a)/'feedback').glob('*.json') if query.casefold() in canonical(read(p)).decode().casefold()]
