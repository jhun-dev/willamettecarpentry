import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # project root
M = json.load(open(sys.argv[1]))
def get(item):
    src, fallback, rel, maxdim = item
    dest = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    if os.path.exists(dest) and os.path.getsize(dest) > 1000:
        return rel, 'skip'
    for u in ([src, fallback] if src != fallback else [src]):
        r = subprocess.run(['curl', '-sL', '-A', 'Mozilla/5.0', '-o', dest, '-w', '%{http_code}', u], capture_output=True, text=True)
        if r.stdout.strip() == '200' and os.path.getsize(dest) > 1000:
            break
    else:
        return rel, 'FAIL ' + src
    o = subprocess.run(['sips', '-g', 'pixelWidth', '-g', 'pixelHeight', dest], capture_output=True, text=True).stdout.split()
    try:
        w, h = int(float(o[o.index('pixelWidth:') + 1])), int(float(o[o.index('pixelHeight:') + 1]))
        if max(w, h) > maxdim:
            subprocess.run(['sips', '-Z', str(maxdim), dest], capture_output=True)
    except Exception as ex:
        return rel, 'DIMFAIL'
    return rel, 'ok'
with ThreadPoolExecutor(12) as ex:
    res = list(ex.map(get, M))
bad = [r for r in res if not r[1] in ('ok', 'skip')]
print(len(res), 'done;', len(bad), 'bad'); [print(b) for b in bad]
