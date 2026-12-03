#!/usr/bin/env python3
"""Refresh GitHub star counts in data/tools.json and flag archived repos.

Needs a token:  GITHUB_TOKEN=ghp_... python3 scripts/update_stars.py
Uses the GraphQL API in batches of 80 repos (about 80 requests for the whole list).
"""
import json
import os
import pathlib
import re
import sys
import time
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
PATH = ROOT / 'data' / 'tools.json'
TOKEN = os.environ.get('GITHUB_TOKEN')
if not TOKEN:
    sys.exit('Set GITHUB_TOKEN first.')

tools = json.loads(PATH.read_text(encoding='utf-8'))
# github.com pages that look like owner/repo but aren't repos (e.g. github.com/features/copilot)
NOT_OWNERS = {'features', 'marketplace', 'apps', 'orgs', 'topics', 'collections', 'sponsors', 'enterprise',
              'solutions', 'about', 'pricing', 'security', 'customer-stories', 'readme', 'site', 'settings', 'resources'}
gh = {}
for i, t in enumerate(tools):
    m = re.match(r'https://github\.com/([^/]+)/([^/#?]+)', t['url'])
    if m and m.group(1).lower() not in NOT_OWNERS:
        gh[i] = (m.group(1), m.group(2).removesuffix('.git'))


def query(batch):
    parts = []
    for n, (i, (o, r)) in enumerate(batch):
        parts.append(f'r{n}: repository(owner: {json.dumps(o)}, name: {json.dumps(r)}) '
                     '{ stargazerCount isArchived pushedAt }')
    body = json.dumps({'query': '{' + ' '.join(parts) + '}'}).encode()
    req = urllib.request.Request('https://api.github.com/graphql', data=body,
                                 headers={'Authorization': f'bearer {TOKEN}', 'Content-Type': 'application/json'})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                out = json.load(resp)
            if out.get('errors') and not out.get('data'):
                raise RuntimeError(out['errors'][0].get('message'))
            return out.get('data') or {}
        except Exception as e:
            if attempt == 2:
                raise
            print('retrying after error:', e)
            time.sleep(5 * (attempt + 1))


items = list(gh.items())
updated = archived = missing = 0
for start in range(0, len(items), 80):
    batch = items[start:start + 80]
    try:
        data = query(batch)
    except Exception as e:  # keep going; one bad batch shouldn't kill the run
        print('batch failed:', e)
        continue
    for n, (i, _) in enumerate(batch):
        node = data.get(f'r{n}')
        if not node:
            tools[i]['missing'] = True
            missing += 1
            continue
        tools[i].pop('missing', None)
        tools[i]['stars'] = node['stargazerCount']
        tools[i]['archived'] = node['isArchived']
        tools[i]['pushed'] = (node['pushedAt'] or '')[:10]
        updated += 1
        archived += node['isArchived']

PATH.write_text(json.dumps(tools, indent=1, ensure_ascii=False), encoding='utf-8')
print(f'updated {updated}, archived {archived}, missing/renamed {missing}')
