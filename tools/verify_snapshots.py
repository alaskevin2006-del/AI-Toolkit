"""Verify pinned downloads without replacing the locally preserved branch archives."""
import concurrent.futures
import hashlib
import json
import tempfile
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / '上游原始档案'

def contents(path):
    with zipfile.ZipFile(path) as archive:
        result = {}
        for info in archive.infolist():
            if not info.is_dir():
                with archive.open(info) as stream:
                    result[info.filename.split('/', 1)[1]] = hashlib.file_digest(stream, 'sha256').hexdigest()
        return result

def verify(row):
    url = row['url'].split('/zip/')[0] + '/zip/' + row['commit']
    result = dict(file=row['file'], url=url, commit=row['commit'])
    try:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'download.zip'
            with urllib.request.urlopen(url, timeout=15) as response, path.open('wb') as output:
                import shutil
                shutil.copyfileobj(response, output)
            result['payload_matches'] = contents(path) == contents(ROOT / row['file'])
            with path.open('rb') as stream:
                result['download_sha256'] = hashlib.file_digest(stream, 'sha256').hexdigest()
    except Exception as exc:
        result['error'] = type(exc).__name__ + ': ' + str(exc)
    return result

if __name__ == '__main__':
    rows = json.loads((ROOT / 'manifest.json').read_text('utf8'))
    branches = [r for r in rows if r['file'].endswith('.zip') and r.get('commit','-') not in r['url']]
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        print(json.dumps(list(pool.map(verify, branches)), indent=2))

