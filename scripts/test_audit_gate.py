#!/usr/bin/env python3
"""Integration proof: policy fixtures must exit 1 for their intended reason."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
GATE = ROOT / 'scripts/audit_gate.py'


class AuditGateTests(unittest.TestCase):
    def run_gate(self, directory):
        result = subprocess.run([sys.executable, str(GATE), str(directory)], capture_output=True, text=True)
        return result.returncode, json.loads(result.stdout)

    def test_clean_build(self):
        code, report = self.run_gate(ROOT / 'dist')
        self.assertEqual(code, 0, report)
        self.assertEqual(report['pages'], 5)

    def test_policy_fixtures(self):
        fixtures = {
            'milky': ('<p>Research</p>', 'body{background:#F2F6F5}', 'milky-background'),
            'left-bar': ('<p>Research</p>', 'p{border-left:4px solid teal}', 'accent-left-border'),
            'low-contrast-footer': ('<footer>Research</footer>', 'footer{color:#aaa}', 'low-contrast'),
            'path-leak': ('<p>/home/jin/project</p>', '', 'internal-leak'),
            'tiny-source': ('<small>Source</small>', 'small{font-size:10px}', 'small-text'),
            'purple-gradient': ('<p>Research</p>', 'body{background:linear-gradient(purple,white)}', 'purple-gradient'),
            'icon-tile': ('<div class="tile">★</div><h1>Research</h1>', '.tile{width:48px;height:48px;border-radius:12px}', 'heading-icon-tile'),
            'attribute-leak': ('<a href="notes.json">Research</a>', '', 'internal-leak'),
            'opacity-footer': ('<footer>Research</footer>', 'footer{opacity:.2}', 'low-contrast'),
            'unused-css': ('<p>Research</p>', '.unused{background:rgb(246,248,247)}', 'css-milky-background'),
            'nested-cards': ('<div class="card"><div class="card">Research</div></div>', '.card{border:1px solid black;border-radius:8px}', 'nested-cards'),
            'inherited-small': ('<section><p>Research</p></section>', 'section{font-size:10px}', 'small-text'),
        }
        for name, (body, css, rule) in fixtures.items():
            with self.subTest(name=name), tempfile.TemporaryDirectory() as temp:
                Path(temp, 'index.html').write_text('<!doctype html><html><head><meta charset="utf-8"><style>body{background:white;color:#111315;font-size:18px}' + css + '</style></head><body>' + body + '</body></html>')
                code, report = self.run_gate(temp)
                self.assertEqual(code, 1, report)
                self.assertIn(rule, {f['rule'] for f in report['findings']}, report)
                print(f'  {name}: exit {code}, {rule} detected', flush=True)

    def test_missing_build_fails_closed(self):
        with tempfile.TemporaryDirectory() as temp:
            code, report = self.run_gate(temp)
            self.assertEqual(code, 1)
            self.assertEqual(report['findings'][0]['rule'], 'missing-build')


if __name__ == '__main__':
    unittest.main(verbosity=2)
