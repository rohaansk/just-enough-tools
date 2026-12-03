#!/usr/bin/env python3
"""toolpick: pick the fewest tools an AI coding agent actually needs.

Rule: never add an MCP server, plugin or API if the agent can already do the job
with what it has (reasoning, file edits, shell, built-in web search/fetch, vision).

Usage
  python3 scripts/toolpick.py task "scrape 500 product pages and put them in postgres"
  python3 scripts/toolpick.py scan ../my-project            # suggest tools for a codebase
  python3 scripts/toolpick.py scan . --write-mcp             # also write .mcp.json.suggested
  python3 scripts/toolpick.py search "pdf parsing" --mcp     # plain catalog search
Options
  --agent claude-code|codex|cursor|gemini-cli|copilot|llm-app   (default: claude-code)
  --has shell,web_fetch   --lacks web_search                    (override built-ins)
  --json                                                         machine-readable output
No dependencies beyond the Python 3.9+ standard library. Never reads .env files with secrets.
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import math
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if __package__:      # installed with pip/pipx: the wheel bundles data/*.json as toolpick/data/
    from importlib.resources import files
    DATA = files(__package__) / 'data'
else:                # run from a git clone: python3 scripts/toolpick.py
    DATA = ROOT / 'data'
CAPS = ['text', 'code', 'files', 'shell', 'web_search', 'web_fetch', 'vision', 'pdf']
VERDICT = {
    'none': 'NO TOOL NEEDED',
    'cli': 'NO TOOL NEEDED (uses a CLI in the shell)',
    'library': 'NO TOOL NEEDED (script it with a library)',
    'tool': 'ADD A TOOL',
}


def load(name):
    return json.loads((DATA / name).read_text(encoding='utf-8'))


class KB:
    def __init__(self):
        self.tools = load('tools.json')
        self.by_name = {t['name'].lower(): t for t in self.tools}
        self.intents = load('intents.json')['intents']
        self.intent_by_id = {i['id']: i for i in self.intents}
        self.agents = {k: v for k, v in load('agents.json').items() if not k.startswith('_')}
        self.mcp = {k: v for k, v in load('mcp_install.json').items() if not k.startswith('_')}
        self.signals = load('signals.json')['signals']

    def tool(self, name):
        return self.by_name.get(name.lower())


# ---------------------------------------------------------------------------------- task matching
def _norm(s):
    return ' ' + re.sub(r'[^a-z0-9:/.+#@-]+', ' ', s.lower()) + ' '


def match_intents(kb, text, limit=4):
    t = _norm(text)
    scored = []
    for it in kb.intents:
        score, hits = 0.0, []
        for kw in it['keywords']:
            k = kw.lower()
            if k in ('http://', 'https://'):
                found = k in text.lower()
            else:
                found = (' ' + _norm(k).strip() + ' ') in t
            if found:
                score += 1.0 + 0.6 * k.count(' ')     # multi-word phrases are stronger evidence
                hits.append(kw)
        if score:
            scored.append((score, it, hits))
    scored.sort(key=lambda x: -x[0])
    if not scored:
        return []
    best = scored[0][0]
    # keep intents that are reasonably strong relative to the best match
    return [(s, it, h) for s, it, h in scored if s >= max(1.0, best * 0.35)][:limit]


def escalation(it, text):
    t = _norm(text or '')
    return [k for k in it.get('escalate_keywords', []) if (' ' + _norm(k).strip()) in t]


def decide(it, caps, text=''):
    """Return (verdict_key, how) for an intent given the agent's capabilities and the task wording."""
    if it.get('always_tool'):
        return 'tool', it.get('how', '')
    esc = escalation(it, text)
    if esc:
        native = it.get('how', '')
        return 'tool', (f"Native option exists ({native[:1].lower() + native[1:]}) but your task mentions "
                        f"\"{esc[0]}\", which is where a dedicated tool pays off.") if native else ''

    if set(it.get('requires', [])) <= caps:
        return it.get('native_kind', 'none'), it['how']
    fb = it.get('fallback_requires')
    if fb and set(fb) <= caps:
        return it.get('native_kind', 'none'), it.get('fallback_how') or it['how']
    missing = sorted(set(it.get('requires', [])) - caps)
    return 'tool', f"Your agent lacks: {', '.join(missing)}. " + (it.get('how') or '')


def tool_view(kb, name):
    t = kb.tool(name)
    if not t:
        return {'name': name}
    return {k: t.get(k) for k in ('name', 'url', 'description', 'pricing', 'stars', 'tags')}


def mcp_view(kb, mid):
    m = kb.mcp.get(mid)
    return None if not m else {'id': mid, 'name': m['name'], 'source': m['source'], 'config': m['config'], 'setup': m.get('setup')}


# ---------------------------------------------------------------------------------- catalog search
_TOKEN = re.compile(r'[a-z0-9][a-z0-9.+#-]*')
STOP = set('a an and the to of for in on with my our your from into using use i we need want how do can'.split())


def _stem(w):
    """Tiny suffix stemmer: parsing / parser / parses / parse -> pars."""
    for suf in ('ings', 'ing', 'ers', 'er', 'ed', 'es', 's', 'e'):
        if w.endswith(suf) and len(w) - len(suf) >= 3 and not w.endswith('ss'):
            return w[:-len(suf)]
    return w


def search(kb, query, k=8, category=None, mcp_only=False, pricing=None):
    q = [_stem(w) for w in _TOKEN.findall(query.lower()) if w not in STOP]
    if not q:
        return []
    docs = []
    for t in kb.tools:
        if category and t['category'] != category:
            continue
        if mcp_only and 'MCP' not in t.get('tags', []):
            continue
        if pricing and not (t.get('pricing') or '').lower().startswith(pricing.lower()):
            continue
        name = t['name'].lower()
        words = {_stem(w) for w in _TOKEN.findall((t['name'] + ' ' + t['description'] + ' ' + t.get('subcategory', '')).lower())}
        words |= {_stem(w) for w in re.split(r'[-_/]', name) if w}
        docs.append((t, name, words))
    n = len(docs) or 1
    df = {w: sum(1 for _, _, ws in docs if w in ws) for w in q}
    out = []
    for t, name, words in docs:
        hit = [w for w in q if w in words]
        if not hit:
            continue
        s = sum(math.log(1 + n / (1 + df[w])) * (1.6 if w in name else 1.0) for w in hit)
        s *= 0.4 + len(hit) / len(q)                       # reward covering the whole query
        s += 0.25 * math.log10((t.get('stars') or 0) + 1) + (3.0 if t.get('featured') else 0)
        out.append((s, t))
    out.sort(key=lambda x: -x[0])
    return [t for _, t in out[:k]]


# ---------------------------------------------------------------------------------- project scan
SKIP_DIRS = {'.git', 'node_modules', '.venv', 'venv', 'env', '__pycache__', 'dist', 'build', '.next', '.nuxt', 'target',
             'vendor', '.terraform', '.idea', 'coverage', '.cache', '.turbo', '.pytest_cache', 'site-packages'}
ENV_EXAMPLES = ('.env.example', '.env.sample', '.env.template', '.env.dist', 'example.env', 'env.example')
MAX_FILES = 200_000     # big monorepos (e.g. twentyhq/twenty) have ~50k source files; this only guards against scanning ~/


def _walk(root: Path):
    n = 0
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and (not d.startswith('.') or d in ('.github', '.cursor', '.vscode', '.claude'))]
        for f in filenames:
            n += 1
            if n > MAX_FILES:
                return
            yield Path(dirpath) / f


def _read(p: Path, limit=400_000):
    try:
        if p.stat().st_size > limit:
            return ''
        return p.read_text(encoding='utf-8', errors='ignore')
    except OSError:
        return ''


def _req_name(line):
    line = line.split('#')[0].strip()
    if not line or line.startswith(('-', 'git+', 'http')):
        return None
    return re.split(r'[\s=<>~!\[;@]', line, maxsplit=1)[0].lower() or None


def collect(root: Path):
    deps, env_names, env_values, images, files, ext = set(), set(), [], set(), [], {}
    configured_mcp, has_memory_file = set(), False
    text_cache = {}
    for p in _walk(root):
        rel = p.relative_to(root).as_posix()
        files.append(rel)
        name = p.name
        e = name.rsplit('.', 1)[-1].lower() if '.' in name else ''
        ext[e] = ext.get(e, 0) + 1
        if name == 'package.json':
            try:
                j = json.loads(_read(p))
                for key in ('dependencies', 'devDependencies', 'peerDependencies', 'optionalDependencies'):
                    deps.update(k.lower() for k in (j.get(key) or {}))
            except (ValueError, AttributeError):
                pass
        elif re.match(r'requirements.*\.txt$', name) or name in ('requirements.in', 'constraints.txt'):
            for line in _read(p).splitlines():
                n = _req_name(line)
                if n:
                    deps.add(n)
        elif name == 'pyproject.toml':
            txt = _read(p)
            for m in re.finditer(r'^\s*"([A-Za-z0-9_.\-\[\]]+)\s*[<>=~!;\["]?', txt, re.M):   # PEP 621 list items
                deps.add(re.split(r'[\[<>=~!;]', m.group(1))[0].lower())
            for m in re.finditer(r'^([A-Za-z0-9_.\-]+)\s*=\s*["{]', txt, re.M):                 # poetry tables
                deps.add(m.group(1).lower())
        elif name in ('Pipfile',):
            for m in re.finditer(r'^([A-Za-z0-9_.\-]+)\s*=', _read(p), re.M):
                deps.add(m.group(1).lower())
        elif name == 'go.mod':
            for m in re.finditer(r'^\s*(?:require\s+)?([a-z0-9.\-]+\.[a-z]+/[^\s]+)\s+v', _read(p), re.M):
                deps.add(m.group(1).lower())
        elif name == 'Cargo.toml':
            sect = None
            for line in _read(p).splitlines():
                if line.startswith('['):
                    sect = line.strip()
                elif sect and 'dependencies' in sect:
                    m = re.match(r'^([A-Za-z0-9_\-]+)\s*=', line)
                    if m:
                        deps.add(m.group(1).lower())
        elif name == 'Gemfile':
            deps.update(m.group(1).lower() for m in re.finditer(r'''^\s*gem\s+['"]([^'"]+)''', _read(p), re.M))
        elif name == 'composer.json':
            try:
                j = json.loads(_read(p))
                deps.update(k.lower() for k in (j.get('require') or {}))
            except ValueError:
                pass
        elif name.lower() in ENV_EXAMPLES:           # example env files only: never the real .env
            for line in _read(p).splitlines():
                m = re.match(r'^\s*(?:export\s+)?([A-Z][A-Z0-9_]*)\s*=\s*(.*)$', line)
                if m:
                    env_names.add(m.group(1))
                    env_values.append(m.group(2).lower())
        elif re.match(r'(docker-)?compose.*\.ya?ml$', name):
            images.update(m.group(1).lower() for m in re.finditer(r'^\s*image:\s*["\']?([^\s"\']+)', _read(p), re.M))
        elif name in ('.mcp.json', 'mcp.json') or rel.endswith(('.cursor/mcp.json', '.vscode/mcp.json')):
            try:
                configured_mcp.update((json.loads(_read(p)).get('mcpServers') or json.loads(_read(p)).get('servers') or {}).keys())
            except (ValueError, AttributeError):
                pass
        if name in ('CLAUDE.md', 'AGENTS.md', 'GEMINI.md', '.cursorrules') or rel.startswith('.cursor/rules/'):
            has_memory_file = True
    return dict(deps=deps, env_names=env_names, env_values=env_values, images=images, files=files, ext=ext,
                truncated=len(files) >= MAX_FILES,
                configured_mcp={c.lower() for c in configured_mcp}, has_memory_file=has_memory_file, root=root,
                text_cache=text_cache)


def _dep_match(pattern, deps):
    pattern = pattern.lower()
    if pattern.endswith('*'):
        return any(d.startswith(pattern[:-1]) for d in deps)
    return pattern in deps


def fire(sig, ctx):
    ev = []
    for d in sig.get('deps', []):
        if _dep_match(d, ctx['deps']):
            ev.append(f'dependency {d}')
    for pre in sig.get('env', []):
        hit = sorted(n for n in ctx['env_names'] if n.startswith(pre))
        if hit:
            ev.append(f'env {hit[0]}')
    for v in sig.get('env_values', []):
        if any(v in x for x in ctx['env_values']):
            ev.append(f'env value {v}')
    for img in sig.get('images', []):
        if any(i.split('/')[-1].split(':')[0].startswith(img) for i in ctx['images']):
            ev.append(f'docker image {img}')
    for pat in sig.get('files', []):
        hit = next((f for f in ctx['files'] if fnmatch.fnmatch(f, pat) or fnmatch.fnmatch(f.split('/')[-1], pat)), None)
        if hit:
            ev.append(f'file {hit}')
    for glob, rx in sig.get('text', []):
        for f in ctx['files']:
            if fnmatch.fnmatch(f.split('/')[-1], glob):
                if f not in ctx['text_cache']:
                    ctx['text_cache'][f] = _read(ctx['root'] / f, 200_000)
                if re.search(rx, ctx['text_cache'][f]):
                    ev.append(f'{f} matches {glob}')
                    break
    for e, n in (sig.get('ext_min') or {}).items():
        if ctx['ext'].get(e, 0) >= n:
            ev.append(f"{ctx['ext'][e]} .{e} files")
    return sorted(set(ev))


def scan(kb, root, caps):
    ctx = collect(root)
    detected, high, optional, native = [], [], [], []
    for sig in kb.signals:
        ev = fire(sig, ctx)
        if not ev:
            continue
        it = kb.intent_by_id[sig['intent']]
        verdict, how = decide(it, caps)
        options = [m for m in sig.get('mcp', []) if m in kb.mcp]
        have = [m for m in options if m in ctx['configured_mcp'] or kb.mcp[m]['name'].split()[0].lower() in ctx['configured_mcp']]
        # one configured option covers the whole signal: never suggest a second browser / database server
        mcps = [] if have else options
        how, why = sig.get('native_how') or how, sig.get('why', '')
        if have:
            how = why = f"Already configured in your MCP config ({have[0]})."
        views = [mcp_view(kb, m) for m in mcps]
        item = dict(signal=sig['id'], label=sig['label'], evidence=ev[:4], intent=it['id'],
                    verdict=VERDICT['tool' if sig['level'] == 'high' and mcps else verdict],
                    how=how, why=why, when=sig.get('when', ''),
                    mcp=views[:1], alternatives=views[1:])      # fewest tools: one pick, rest are alternatives
        detected.append(item)
        if sig['level'] == 'high' and mcps:
            high.append(item)
        elif sig['level'] == 'optional' and mcps:
            optional.append(item)
        else:
            native.append(item)
    # merge optional items that suggest the same server (e.g. Context7 from two signals)
    merged = {}
    for item in optional:
        key = item['mcp'][0]['id']
        if key in merged:
            merged[key]['label'] += ' + ' + item['label']
            merged[key]['evidence'] = (merged[key]['evidence'] + item['evidence'])[:5]
        else:
            merged[key] = dict(item)
    optional = [i for i in merged.values() if not any(i['mcp'][0]['id'] == h['mcp'][0]['id'] for h in high)]
    memory_tip = None if ctx['has_memory_file'] else (
        'No CLAUDE.md / AGENTS.md found. Create one with build, test and style commands: it is the cheapest '
        '"tool" there is and every agent reads it.')
    return dict(root=str(root), files_scanned=len(ctx['files']), truncated=ctx['truncated'],
                configured_mcp=sorted(ctx['configured_mcp']),
                recommended=high, optional=optional, already_covered=native, memory_tip=memory_tip,
                stack=[d['label'] for d in detected])


# ---------------------------------------------------------------------------------- output
def caps_for(kb, args):
    if args.agent not in kb.agents:
        sys.exit(f"Unknown agent {args.agent!r}. Choose from: {', '.join(kb.agents)}")
    caps = set(kb.agents[args.agent]['caps'])
    for c in filter(None, (args.has or '').split(',')):
        caps.add(c.strip())
    for c in filter(None, (args.lacks or '').split(',')):
        caps.discard(c.strip())
    return caps


def fmt_tool(t):
    bits = [f"**{t['name']}**"]
    if t.get('pricing'):
        bits.append(f"({t['pricing']})")
    s = ' '.join(bits)
    if t.get('url'):
        s += f" - {t['url']}"
    if t.get('description'):
        s += f"\n      {t['description']}"
    return s


def mcp_json(views):
    body = ',\n'.join(f'    "{v["id"]}": ' + json.dumps(v['config']) for v in views)
    return '{\n  "mcpServers": {\n' + body + '\n  }\n}'


def run_task(kb, args):
    caps = caps_for(kb, args)
    hits = match_intents(kb, args.text)
    result = {'task': args.text, 'agent': args.agent, 'capabilities': sorted(caps), 'steps': []}
    for score, it, kws in hits:
        verdict, how = decide(it, caps, args.text)
        step = dict(intent=it['id'], title=it['title'], matched=kws, verdict=VERDICT[verdict], how=how,
                    escalate=it.get('escalate', ''),
                    picks=[tool_view(kb, p) for p in it['picks']][:5],
                    mcp=[mcp_view(kb, m) for m in it['mcp'] if m in kb.mcp])
        step['needs_tool'] = verdict == 'tool'
        result['steps'].append(step)
    if not hits:
        result['fallback_search'] = [tool_view(kb, t['name']) for t in search(kb, args.text, k=6)]
    result['summary'] = ('No tools needed: your agent can do all of this itself.'
                         if hits and not any(s['needs_tool'] for s in result['steps'])
                         else 'Add only the tools marked ADD A TOOL.' if hits else
                         'No rule matched. Check first whether your agent can do this with its shell or web access.')
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return result
    agent_name = kb.agents[args.agent]['name']
    print(f"\nTask: {args.text}\nAgent: {agent_name}  (built-ins: {', '.join(sorted(caps))})\n")
    for i, s in enumerate(result['steps'], 1):
        print(f"{i}. {s['title']}  ->  {s['verdict']}")
        if s['how']:
            print(f"   How: {s['how']}")
        if s['needs_tool']:
            if s['escalate']:
                print(f"   Why a tool: {s['escalate']}")
            for t in s['picks']:
                print('   - ' + fmt_tool(t))
            if s['mcp']:
                print('   MCP options: ' + ', '.join(f"{m['name']} [{m['id']}]" for m in s['mcp']))
        elif s['escalate'] and s['picks']:
            names = ', '.join(t['name'] for t in s['picks'][:4])
            print(f"   Only add a tool if: {s['escalate']} Options: {names}.")
        print()
    if 'fallback_search' in result:
        print('No rule matched. Catalog matches to consider (verify your agent can\'t already do it):')
        for t in result['fallback_search']:
            print('   - ' + fmt_tool(t))
        print()
    print(result['summary'])
    chosen = {}
    for s in result['steps']:
        if s['needs_tool'] and s['mcp']:
            chosen.setdefault(s['mcp'][0]['id'], s['mcp'][0])     # first-choice MCP per step only
    if chosen:
        print('\nSuggested .mcp.json (first choice per step; alternatives listed above):')
        print(mcp_json(list(chosen.values())))
    return result


def run_scan(kb, args):
    caps = caps_for(kb, args)
    root = Path(args.path).resolve()
    if not root.is_dir():
        sys.exit(f'Not a directory: {root}')
    r = scan(kb, root, caps)
    if args.write_mcp:
        servers = {}
        for item in r['recommended'] + (r['optional'] if args.include_optional else []):
            for v in item['mcp']:
                servers[v['id']] = v['config']
        out = root / '.mcp.json.suggested'
        if servers:
            out.write_text(json.dumps({'mcpServers': servers}, indent=2) + '\n', encoding='utf-8')
            r['wrote'] = str(out)
    if args.json:
        print(json.dumps(r, indent=2, ensure_ascii=False))
        return r
    print(f"\nScanned {r['files_scanned']} files in {r['root']}")
    if r['truncated']:
        print(f'WARNING: stopped at {MAX_FILES} files; scan a subfolder (e.g. one package) to see the rest.')
    print('Detected: ' + (', '.join(r['stack']) or 'nothing specific'))
    if r['configured_mcp']:
        print('Already configured MCP servers: ' + ', '.join(r['configured_mcp']))
    print('\n## Recommended (worth adding for this project)')
    if not r['recommended']:
        print('   Nothing. Your agent covers this project with its built-in tools.')
    for it in r['recommended']:
        print(f"- {it['label']}  [{'; '.join(it['evidence'])}]\n   {it['why']}")
        for v in it['mcp']:
            print(f"   -> {v['name']}  ({v['source']})")
        if it.get('alternatives'):
            print('      alternative: ' + ', '.join(v['name'] for v in it['alternatives']))
    print('\n## Optional (only if...)')
    if not r['optional']:
        print('   Nothing.')
    for it in r['optional']:
        names = ', '.join(v['name'] for v in it['mcp'])
        print(f"- {it['label']}: {names}\n   Only if {it['when']}. Otherwise: {it['how']}")
    print('\n## Already covered by your agent (no tool needed)')
    for it in r['already_covered']:
        print(f"- {it['label']}: {it['why'] or it['how']}")
    if r['memory_tip']:
        print('\n## Tip\n- ' + r['memory_tip'])
    if r.get('wrote'):
        print(f"\nWrote {r['wrote']}. Review it, fill in any <placeholders>, then merge into .mcp.json yourself.")
    elif args.write_mcp:
        print('\nNothing to write: no MCP servers recommended.')
    return r


def run_search(kb, args):
    res = search(kb, args.query, k=args.limit, category=args.category, mcp_only=args.mcp, pricing=args.pricing)
    if args.json:
        print(json.dumps([tool_view(kb, t['name']) for t in res], indent=2, ensure_ascii=False))
        return res
    for t in res:
        print('- ' + fmt_tool(t))
    if not res:
        print('No matches.')
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(prog='toolpick', description='Pick the fewest tools your AI agent needs.')
    sub = ap.add_subparsers(dest='cmd', required=True)

    def common(p):
        p.add_argument('--agent', default='claude-code')
        p.add_argument('--has', help='comma-separated built-ins to add: ' + ','.join(CAPS))
        p.add_argument('--lacks', help='comma-separated built-ins to remove')
        p.add_argument('--json', action='store_true')

    p = sub.add_parser('task', help='describe a task in plain English')
    p.add_argument('text')
    common(p)
    p = sub.add_parser('scan', help='scan a project folder and suggest tools')
    p.add_argument('path', nargs='?', default='.')
    p.add_argument('--write-mcp', action='store_true', help='write .mcp.json.suggested (never touches .mcp.json)')
    p.add_argument('--include-optional', action='store_true', help='include optional servers in the suggested file')
    common(p)
    p = sub.add_parser('search', help='keyword search over the catalog')
    p.add_argument('query')
    p.add_argument('--category')
    p.add_argument('--mcp', action='store_true', help='only tools with an MCP server')
    p.add_argument('--pricing', help='Free | Free tier | Paid | OSS')
    p.add_argument('--limit', type=int, default=10)
    p.add_argument('--json', action='store_true')
    args = ap.parse_args(argv)
    if hasattr(sys.stdout, 'reconfigure'):     # Windows pipes default to cp1252, which can't print many tool names
        sys.stdout.reconfigure(encoding='utf-8')
    kb = KB()
    return {'task': run_task, 'scan': run_scan, 'search': run_search}[args.cmd](kb, args)


def cli():
    """Console-script entry point: main() returns the result dict, which sys.exit() would print as an error."""
    main()


if __name__ == '__main__':
    main()
