#!/usr/bin/env python3
"""Validate data/tools.json: required fields, known categories, safe URLs, no duplicates."""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
tools = json.loads((ROOT / 'data' / 'tools.json').read_text(encoding='utf-8'))
cats = {c['id'] for c in json.loads((ROOT / 'data' / 'categories.json').read_text(encoding='utf-8'))['categories']}
PRICING = {'', 'Free', 'Free tier', 'Paid', 'OSS', 'OSS + Cloud'}
URL_OK = re.compile(r'^https?://[A-Za-z0-9.-]+(?::\d+)?(?:[/?#][^\s<>()"\']*)?$')


def key(url):
    u = url.lower().strip().rstrip('/')
    u = re.sub(r'^https?://(www\.)?', '', u)
    u = re.sub(r'\.git$', '', u)
    m = re.match(r'github\.com/([^/]+/[^/#?]+)', u)
    return 'github.com/' + m.group(1) if m else u.split('#')[0]


errors, warnings, seen = [], [], {}
for i, t in enumerate(tools):
    where = f"#{i} {t.get('name', '?')}"
    for f in ('name', 'url', 'description', 'category'):
        if not t.get(f):
            errors.append(f'{where}: missing {f}')
    if t.get('category') not in cats:
        errors.append(f"{where}: unknown category {t.get('category')!r}")
    if not URL_OK.match(t.get('url', '')):
        errors.append(f"{where}: url must be a plain http(s) URL without spaces, quotes or brackets")
    if t.get('pricing', '') not in PRICING:
        errors.append(f"{where}: pricing must be one of {sorted(PRICING)}")
    if len(t.get('description', '')) > 220:
        warnings.append(f'{where}: description longer than 220 characters')
    if re.search(r'<\s*script|javascript:', t.get('name', '') + t.get('description', ''), re.I):
        errors.append(f'{where}: suspicious markup in name/description')
    if t.get('missing'):
        warnings.append(f'{where}: GitHub repo not found on last star refresh (renamed or deleted?)')
    k = key(t.get('url', ''))
    if k in seen:
        errors.append(f'{where}: duplicate url (also #{seen[k]})')
    seen[k] = i

if warnings:
    print(f'{len(warnings)} warning(s):')
    print('\n'.join('  ' + w for w in warnings[:50]))
if errors:
    print('\n'.join(errors[:200]))
    sys.exit(f'{len(errors)} problem(s) found')
print(f'OK: {len(tools)} tools, {len(cats)} categories')
