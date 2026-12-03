"""The pip/pipx-installed picker must find its rules inside the package, not in a git clone.

Builds the same layout the wheel has (toolpick/__init__.py + toolpick/data/*.json, as mapped in
pyproject.toml) in a temp dir, then imports it in an isolated interpreter with no repo on the path.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAPPING = dict(re.findall(r'^"([^"]+)" = "(toolpick/[^"]+)"$',
                          (ROOT / 'pyproject.toml').read_text(encoding='utf-8'), re.M))


class InstalledPackage(unittest.TestCase):
    def test_wheel_bundles_every_data_file_the_picker_loads(self):
        src = (ROOT / 'scripts' / 'toolpick.py').read_text(encoding='utf-8')
        loaded = set(re.findall(r"load\('([a-z_]+\.json)'\)", src))
        self.assertTrue(loaded)
        for name in loaded:
            self.assertEqual(MAPPING.get(f'data/{name}'), f'toolpick/data/{name}', f'{name} missing from the wheel')
        self.assertEqual(MAPPING['scripts/toolpick.py'], 'toolpick/__init__.py')

    def test_installed_layout_loads_bundled_data(self):
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp)
            for src, dest in MAPPING.items():
                (site / dest).parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / src, site / dest)
            code = (f'import sys; sys.path.insert(0, {tmp!r}); import json, toolpick; kb = toolpick.KB(); '
                    'print(json.dumps([str(toolpick.DATA), len(kb.tools), len(kb.intents)]))')
            # -I: no repo dir, cwd or PYTHONPATH on sys.path, like a real site-packages install
            out = subprocess.run([sys.executable, '-I', '-c', code], cwd=tmp, capture_output=True, text=True)
            self.assertEqual(out.returncode, 0, out.stderr)
            data_dir, n_tools, n_intents = json.loads(out.stdout)
            self.assertTrue(Path(data_dir).resolve().is_relative_to(Path(tmp).resolve()), data_dir)
            self.assertGreater(n_tools, 1000)
            self.assertGreater(n_intents, 5)


if __name__ == '__main__':
    unittest.main()
