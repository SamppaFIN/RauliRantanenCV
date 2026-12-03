"""Lists every Finnish text in index.html that has no English or Swedish translation in i18n.json.

Usage (from the repo root):  python3 tools/check_i18n.py
The page switches language in the browser, so nothing is generated; this only checks completeness.
Exit code 1 means something is missing.
"""
import json
import re
import sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else '.'
data = json.load(open(ROOT + '/i18n.json', encoding='utf-8'))
same = set(data['same'])
page = open(ROOT + '/index.html', encoding='utf-8').read()
body = page[page.index('<body'):]
body = re.sub(r'<style.*?</style>|<script.*?</script>|<svg.*?</svg>', '', body, flags=re.S)

texts = []
for m in re.finditer(r'>([^<>]+)<', body):
    t = m.group(1).strip()
    if t and re.search(r'[A-Za-zÅÄÖåäö]', t) and t not in same and t not in texts:
        texts.append(t)
title = re.search(r'<title>(.*?)</title>', page).group(1)
texts.append(title)
attrs = []
for m in re.finditer(r'\b(alt|aria-label)="([^"]+)"', page):
    if m.group(2) not in ('Suomeksi', 'In English', 'På svenska'):
        attrs.append(m.group(2))
attrs.append(re.search(r'<meta name="description" content="([^"]+)"', page).group(1))

missing = 0
for lang in ('en', 'sv'):
    for t in texts:
        if t not in data['site'][lang]:
            print('%s text: %s' % (lang, t)); missing += 1
    for a in attrs:
        if a not in data['attrs'][lang]:
            print('%s attr: %s' % (lang, a)); missing += 1
    for k in ('subject', 'body'):
        if not data['mail'].get(lang, {}).get(k):
            print('%s mail %s' % (lang, k)); missing += 1
print('missing:', missing)
sys.exit(1 if missing else 0)
