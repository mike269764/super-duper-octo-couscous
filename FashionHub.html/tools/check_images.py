import re
import glob
import urllib.request

html_files = glob.glob('*.html')
img_re = re.compile(r'<img\s+[^>]*src=["']([^"']+)["']', re.I)

results = []
for fn in html_files:
    with open(fn, 'r', encoding='utf-8') as f:
        text = f.read()
    for m in img_re.finditer(text):
        url = m.group(1)
        results.append((fn, url))

if not results:
    print('No images found in HTML files.')

for fn, url in results:
    try:
        req = urllib.request.Request(url, method='HEAD', headers={'User-Agent':'ImageChecker/1.0'})
        with urllib.request.urlopen(req, timeout=10) as resp:
            code = resp.getcode()
            ctype = resp.headers.get('Content-Type', '')
            length = resp.headers.get('Content-Length', 'unknown')
            print(f"{fn}: {url} -> {code}, {ctype}, {length}")
    except Exception as e:
        print(f"{fn}: {url} -> ERROR: {e}")
