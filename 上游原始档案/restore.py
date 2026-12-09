from pathlib import Path
import hashlib,json,shutil,urllib.request,tempfile
root=Path(__file__).resolve().parent
for row in json.loads((root/'manifest.json').read_text('utf8')):
    target=root/row['file']
    if target.parent!=root or 'sha256' not in row:raise ValueError(row['file'])
    if target.exists():
        with target.open('rb') as f:
            if hashlib.file_digest(f,'sha256').hexdigest()==row['sha256']:continue
        raise ValueError('Existing file differs: '+target.name)
    with tempfile.TemporaryDirectory(dir=root) as temp:
        p=Path(temp)/'download'
        with urllib.request.urlopen(row.get('restore_url',row['url']),timeout=90) as response,p.open('wb') as f:shutil.copyfileobj(response,f)
        with p.open('rb') as f:
            if hashlib.file_digest(f,'sha256').hexdigest()!=row['sha256']:raise ValueError('Upstream content differs: '+target.name)
        p.rename(target)
