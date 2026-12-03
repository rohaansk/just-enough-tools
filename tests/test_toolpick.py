"""Tests for scripts/toolpick.py and the knowledge-base files. Run: python3 -m unittest discover tests"""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import toolpick  # noqa: E402

KB = toolpick.KB()
CC = set(KB.agents['claude-code']['caps'])


def run(argv):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        res = toolpick.main(argv)
    return res, buf.getvalue()


def verdicts(text, agent='claude-code'):
    res, _ = run(['task', text, '--agent', agent, '--json'])
    return {s['intent']: s['needs_tool'] for s in res['steps']}


class KnowledgeBase(unittest.TestCase):
    def test_picks_exist_in_catalog(self):
        for it in KB.intents:
            for p in it['picks']:
                self.assertIsNotNone(KB.tool(p), f'{it["id"]}: pick {p!r} missing from tools.json')

    def test_mcp_ids_exist(self):
        for it in KB.intents:
            for m in it['mcp']:
                self.assertIn(m, KB.mcp, f'{it["id"]}: unknown mcp {m}')
        for s in KB.signals:
            self.assertIn(s['intent'], KB.intent_by_id, s['id'])
            for m in s.get('mcp', []):
                self.assertIn(m, KB.mcp, f'{s["id"]}: unknown mcp {m}')

    def test_mcp_configs_are_well_formed(self):
        for mid, m in KB.mcp.items():
            cfg = m['config']
            self.assertTrue(('command' in cfg) ^ ('url' in cfg), mid)
            if 'url' in cfg:
                self.assertTrue(cfg['url'].startswith('https://'), mid)
            self.assertTrue(m['source'].startswith('https://'), mid)

    def test_capabilities_vocabulary(self):
        for a in KB.agents.values():
            self.assertTrue(set(a['caps']) <= set(toolpick.CAPS))
        for it in KB.intents:
            self.assertTrue(set(it.get('requires', [])) <= set(toolpick.CAPS), it['id'])


class MinimumToolRule(unittest.TestCase):
    def test_pure_coding_needs_nothing(self):
        v = verdicts('refactor the auth module and write unit tests')
        self.assertEqual(v, {'code': False})

    def test_text_work_needs_nothing(self):
        self.assertFalse(any(verdicts('summarize this PDF and translate it to Kannada').values()))

    def test_git_and_github_use_cli(self):
        v = verdicts('open a pull request and fix the failing github actions')
        self.assertFalse(v.get('github'))

    def test_browser_ui_needs_a_tool(self):
        self.assertTrue(verdicts('click through the signup flow and read console errors')['browser'])

    def test_escalation_keywords(self):
        self.assertFalse(verdicts('scrape a few pages from a blog')['crawl'])
        self.assertTrue(verdicts('scrape 500 pages from a JavaScript-heavy site')['crawl'])

    def test_adding_an_sdk_is_not_using_the_service(self):
        self.assertFalse(verdicts('add sentry error tracking to my nextjs app').get('errors', False))
        self.assertTrue(verdicts('fix the top errors from sentry in production')['errors'])

    def test_checkout_page_is_not_payments(self):
        self.assertNotIn('payments', verdicts('fix the checkout page layout on mobile'))

    def test_agent_without_shell_needs_sandbox(self):
        self.assertFalse(verdicts('analyze sales.csv and plot a chart')['data-files'])
        self.assertTrue(verdicts('analyze sales.csv and plot a chart', agent='llm-app')['data-files'])

    def test_lacks_override(self):
        res, _ = run(['task', 'search the web for the latest news on MCP', '--lacks', 'web_search', '--json'])
        self.assertTrue(next(s for s in res['steps'] if s['intent'] == 'web-search')['needs_tool'])

    def test_unknown_task_falls_back_to_search(self):
        res, _ = run(['task', 'zzzz qqqq', '--json'])
        self.assertEqual(res['steps'], [])


class Scanner(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / 'package.json').write_text(json.dumps({'dependencies': {
            'next': '15', 'react': '19', '@supabase/supabase-js': '2', 'stripe': '17', '@sentry/nextjs': '8'}}))
        (self.root / '.env.example').write_text('STRIPE_SECRET_KEY=\nSENTRY_DSN=\n')
        (self.root / '.env').write_text('SUPER_SECRET_TOKEN=sk_live_DO_NOT_LEAK\n')
        (self.root / 'node_modules' / 'pg').mkdir(parents=True)
        (self.root / 'node_modules' / 'pg' / 'package.json').write_text('{"dependencies":{"mongodb":"1"}}')

    def tearDown(self):
        self.tmp.cleanup()

    def scan(self, *extra):
        return run(['scan', str(self.root), '--json', *extra])

    def test_detects_stack_and_recommends_one_browser_tool(self):
        res, _ = self.scan()
        rec = {i['signal']: [m['id'] for m in i['mcp']] for i in res['recommended']}
        self.assertEqual(rec['frontend'], ['chrome-devtools'])        # one pick, not two
        self.assertIn('supabase', rec)
        self.assertIn('sentry', rec)
        self.assertIn('stripe', [i['signal'] for i in res['optional']])

    def test_never_reads_real_env_or_node_modules(self):
        res, out = self.scan()
        self.assertNotIn('SUPER_SECRET_TOKEN', out)
        self.assertNotIn('DO_NOT_LEAK', out)
        self.assertNotIn('MongoDB', ' '.join(res['stack']))

    def test_skips_already_configured_servers(self):
        (self.root / '.mcp.json').write_text(json.dumps({'mcpServers': {'sentry': {'type': 'http', 'url': 'x'}}}))
        res, _ = self.scan()
        self.assertNotIn('sentry', [i['signal'] for i in res['recommended']])

    def test_reads_cursor_mcp_config(self):
        (self.root / '.cursor').mkdir()
        (self.root / '.cursor' / 'mcp.json').write_text(json.dumps({'mcpServers': {'supabase': {'url': 'x'}}}))
        res, _ = self.scan()
        self.assertNotIn('supabase', [i['signal'] for i in res['recommended']])

    def test_write_mcp_never_overwrites(self):
        (self.root / '.mcp.json').write_text('{"mcpServers": {}}')
        self.scan('--write-mcp')
        self.assertEqual((self.root / '.mcp.json').read_text(), '{"mcpServers": {}}')
        sugg = json.loads((self.root / '.mcp.json.suggested').read_text())
        self.assertIn('supabase', sugg['mcpServers'])

    def test_memory_tip(self):
        res, _ = self.scan()
        self.assertIsNotNone(res['memory_tip'])
        (self.root / 'CLAUDE.md').write_text('# notes')
        res, _ = self.scan()
        self.assertIsNone(res['memory_tip'])


class Search(unittest.TestCase):
    def test_search_finds_featured(self):
        res, _ = run(['search', 'search api for agents', '--json'])
        self.assertIn('Tavily', [t['name'] for t in res][:5])

    def test_mcp_filter(self):
        res, _ = run(['search', 'postgres', '--mcp', '--json'])
        self.assertTrue(all('MCP' in (t.get('tags') or []) for t in res))


class ScanRegressions(unittest.TestCase):
    """Scanner bugs found by dogfooding real open-source apps (same fixture project as Scanner)."""
    setUp, tearDown, scan = Scanner.setUp, Scanner.tearDown, Scanner.scan

    def test_one_configured_browser_server_covers_the_frontend(self):      # twentyhq/twenty ships playwright MCP
        (self.root / '.mcp.json').write_text(json.dumps({'mcpServers': {'playwright': {'command': 'npx'}}}))
        res, _ = self.scan()
        self.assertNotIn('frontend', [i['signal'] for i in res['recommended']])
        covered = {i['signal']: i['how'] for i in res['already_covered']}
        self.assertIn('Already configured in your MCP config (playwright)', covered['frontend'])
        (self.root / '.mcp.json').unlink()
        res, _ = self.scan()
        self.assertEqual([m['id'] for m in res['recommended'][0]['mcp']], ['chrome-devtools'])

    def test_clickhouse_is_detected_and_native(self):                       # langfuse/langfuse
        self.assertNotIn('ClickHouse', self.scan()[0]['stack'])
        (self.root / 'worker').mkdir()
        (self.root / 'worker' / 'package.json').write_text(json.dumps({'dependencies': {'@clickhouse/client': '1'}}))
        res, _ = self.scan()
        self.assertIn('ClickHouse', res['stack'])
        self.assertIn('clickhouse', [i['signal'] for i in res['already_covered']])

    def test_truncated_scan_is_reported(self):                              # twenty has ~48k files
        res, _ = self.scan()
        self.assertFalse(res['truncated'])
        old, toolpick.MAX_FILES = toolpick.MAX_FILES, 2
        try:
            res, out = run(['scan', str(self.root)])
        finally:
            toolpick.MAX_FILES = old
        self.assertIn('WARNING: stopped at 2 files', out)


class Output(unittest.TestCase):
    def test_piped_output_survives_a_legacy_console_encoding(self):    # Windows pipes default to cp1252
        import os, subprocess
        env = dict(os.environ, PYTHONIOENCODING='cp1252', PYTHONUTF8='0')
        out = subprocess.run([sys.executable, str(ROOT / 'scripts' / 'toolpick.py'), 'search', 'learn-claude-code nano harness'],
                             capture_output=True, env=env)
        self.assertEqual(out.returncode, 0, out.stderr.decode(errors='replace'))
        self.assertIn('「agent harness」', out.stdout.decode('utf-8'))


class TaskRegressions(unittest.TestCase):
    """Wrong verdicts found by dogfooding realistic prompts (one trigger + one non-trigger each)."""

    def test_singular_sentry_error_lives_in_sentry(self):
        self.assertTrue(verdicts('create Linear tickets for each Sentry error from this week')['errors'])
        self.assertFalse(verdicts('set up sentry error tracking in my next.js app').get('errors', False))

    def test_generating_a_hero_image_needs_an_image_model(self):
        self.assertTrue(verdicts('generate a hero image for the landing page')['image-gen'])
        self.assertNotIn('image-gen', verdicts('fix the hero image layout on mobile'))

    def test_rag_as_an_app_feature_needs_a_rag_stack(self):
        v = verdicts('add a RAG chatbot to my app that answers customer questions over our help center')
        self.assertTrue(v['rag'])
        self.assertFalse(v['build-agent'])                       # the framework itself is a library choice
        self.assertFalse(verdicts('use rag over the docs folder in this repo to answer my question')['rag'])

    def test_prs_means_github(self):
        self.assertFalse(verdicts("post a summary of today's merged PRs to our Slack channel")['github'])
        self.assertNotIn('github', verdicts('write a commit message for my staged changes'))

    def test_running_code_for_an_llm_app_needs_a_sandbox(self):
        self.assertTrue(verdicts('my app assistant needs to run python code for users', agent='llm-app')['sandbox'])
        self.assertFalse(verdicts('run python to clean up this csv file').get('sandbox', False))


if __name__ == '__main__':
    unittest.main()
