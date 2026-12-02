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
        self.assertGreaterEqual(report['pages'], 5)
        self.assertEqual(report['viewports'], [320, 390, 768, 1024, 1440])

    def fixture(self, body, css='', files=None):
        with tempfile.TemporaryDirectory() as temp:
            Path(temp, 'index.html').write_text('<!doctype html><html><head><meta charset="utf-8"><style>body{background:white;color:#111315;font-size:18px}' + css + '</style></head><body>' + body + '</body></html>')
            for name, content in (files or {}).items():
                Path(temp, name).write_text(content)
            return self.run_gate(temp)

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
            'G1-alpha-teal': ('<div>Research</div>', 'div{background:rgba(23,94,86,.06)}', 'milky-background'),
            'G1-opacity-teal': ('<div></div>', 'div{background:#175e56;opacity:.06;height:100px}', 'milky-background'),
            'G1-ancestor-opacity': ('<section><div></div></section>', 'section{opacity:.06}div{background:#175e56;height:100px}', 'milky-background'),
            'G1-blue-tint': ('<div>Research</div>', 'div{background:#F0F9FF}', 'milky-background'),
            'G1-green-tint': ('<div>Research</div>', 'div{background:#E6F2F0}', 'milky-background'),
            'G1-constant-gradient': ('<div></div>', 'div{height:100px;background:linear-gradient(#F2F6F5,#F2F6F5)}', 'milky-background'),
            'G1-near-white-composited': ('<section><div></div></section>', 'section{background:#111315}div{height:100px;background:rgba(255,255,255,.96)}', 'milky-background'),
            'G1-canonical-stop-ramp': ('<div></div>', 'div{height:100px;background:linear-gradient(white,#111315)}', 'background-unverifiable'),
            'G2-inset-shadow': ('<div>Research</div>', 'div{box-shadow:inset 4px 0 0 teal}', 'inset-accent-bar'),
            'G2-before-bar': ('<div>Research</div>', 'div{position:relative;height:60px}div::before{content:"";position:absolute;left:0;top:0;width:4px;height:100%;background:teal}', 'pseudo-accent-bar'),
            'G2-after-bar': ('<div>Research</div>', 'div::after{content:"";display:block;width:6px;height:40px;background:teal}', 'pseudo-accent-bar'),
            'G2-hard-gradient': ('<div>Research</div>', 'div{background:linear-gradient(to right,teal 4px,white 4px)}', 'gradient-accent-bar'),
            'G3-wrapper-tile': ('<section><div class="tile">★</div></section><h2>Research</h2>', '.tile{width:48px;height:48px;border-radius:12px}h2{margin:8px 0}', 'heading-icon-tile'),
            'G3-spacer-tile': ('<div class="tile">★</div><div style="height:8px"></div><h2>Research</h2>', '.tile{width:48px;height:48px;border-radius:12px}h2{margin:0}', 'heading-icon-tile'),
            'G4-text-fill': ('<p>Research</p>', 'p{color:#111315;-webkit-text-fill-color:#aaa}', 'low-contrast'),
            'G4-scaled-text': ('<p>Research</p>', 'p{font-size:18px;transform:scale(.5);transform-origin:top left}', 'small-text'),
            'G4-scaled-ancestor': ('<section><p>Research</p></section>', 'section{transform:scale(.5);transform-origin:top left}', 'small-text'),
            'G4-svg-fill': ('<svg width="200" height="60"><text x="0" y="30" fill="#aaa">Research</text></svg>', '', 'low-contrast'),
            'G4-svg-viewbox-scale': ('<svg width="100" height="30" viewBox="0 0 200 60"><text x="0" y="30" fill="#111315">Research</text></svg>', '', 'small-text'),
            'G5-only-320': ('<p>Research</p>', '@media(max-width:350px){p{color:#aaa}}', 'low-contrast'),
            'G5-only-768': ('<p>Research</p>', '@media(min-width:760px) and (max-width:780px){p{font-size:10px}}', 'small-text'),
            'G5-only-1024': ('<p>Research</p>', '@media(min-width:1010px) and (max-width:1040px){p{color:#aaa}}', 'low-contrast'),
            'G5-only-1440': ('<p>Research</p>', '@media(min-width:1400px){p{color:#aaa}}', 'low-contrast'),
            'G6-comment': ('<!-- /home/jin/secret --> <p>Research</p>', '', 'internal-leak'),
            'G6-yaml-text': ('<p>content.yaml</p>', '', 'internal-leak'),
            'G6-yml-text': ('<p>content.yml</p>', '', 'internal-leak'),
            'G6-astro-text': ('<p>BaseLayout.astro</p>', '', 'internal-leak'),
            'G6-toml-text': ('<p>config.toml</p>', '', 'internal-leak'),
            'G6-env-text': ('<p>config.env</p>', '', 'internal-leak'),
            'G7-agents-file': ('<p>AGENTS.md</p>', '', 'internal-leak'),
            'G7-status-file': ('<p>STATUS.md</p>', '', 'internal-leak'),
            'G7-experiments-file': ('<p>experiments.md</p>', '', 'internal-leak'),
            'G7-visual-design': ('<p>visual_design</p>', '', 'internal-leak'),
            'G7-palettes-path': ('<p>palettes/teal</p>', '', 'internal-leak'),
            'G7-scratch-path': ('<p>/scratch/draft</p>', '', 'internal-leak'),
            'G7-scratchpad': ('<p>scratchpad</p>', '', 'internal-leak'),
            'G8-mixed-radii': ('<div class="card"><div class="card">Research</div></div>', '.card{border-top:1px solid black;border-radius:0 12px 0 0}', 'nested-cards'),
            'G8-mixed-border-widths': ('<div class="card"><div class="card">Research</div></div>', '.card{border-radius:12px;border-style:solid;border-width:0 1px 0 0}', 'nested-cards'),
        }
        for color in ('purple', '#800080', 'rgb(128 0 128)', 'hsl(280 70% 40%)', 'oklch(50% .2 300)', 'oklab(.5 .15 -.15)', 'lab(40% 60 -60)', 'lch(40% 70 310)', 'color(srgb .5 0 .8)'):
            fixtures[f'G8-purple-{color}'] = ('<div></div>', f'div{{height:30px;background:linear-gradient({color},white)}}', 'purple-gradient')
        for name, (body, css, rule) in fixtures.items():
            with self.subTest(name=name):
                code, report = self.fixture(body, css)
                self.assertEqual(code, 1, report)
                self.assertIn(rule, {f['rule'] for f in report['findings']}, report)
                print(f'  {name}: exit {code}, {rule} detected', flush=True)

    def test_normal_research_and_exceptions(self):
        fixtures = {
            'LLM-agents': ('<p>Uncertainty-aware LLM agents</p>', ''),
            'from-scratch': ('<p>Training from scratch</p>', ''),
            'status': ('<p>The status of calibration</p>', ''),
            'palettes': ('<p>Comparing color palettes in research</p>', ''),
            'github-readme': ('<a href="https://github.com/lab/research/blob/main/README.md">README.md</a>', ''),
            'canonical-dark': ('<section>Research</section>', 'section{background:#111315;color:white}'),
            'small-button': ('<button>Research</button>', 'button{background:#175e56;color:white;font-size:18px;border:0}'),
            'small-pastel-badge': ('<span data-audit-background="badge">Research</span>', 'span{display:inline-block;background:#F0F9FF;color:#111315}'),
            'photo': ('<img width="240" height="120" alt="Photo" src="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 width=%22240%22 height=%22120%22%3E%3Crect width=%22240%22 height=%22120%22 fill=%22teal%22/%3E%3C/svg%3E">', ''),
        }
        for name, (body, css) in fixtures.items():
            with self.subTest(name=name):
                code, report = self.fixture(body, css)
                self.assertEqual(code, 0, report)
                print(f'  {name}: PASS', flush=True)
        code, report = self.fixture('<p>Research</p>', files={'bundle.js': 'const extension=".json"; const agents="LLM agents";'})
        self.assertEqual(code, 0, report)

    def test_artifact_path_leaks(self):
        paths = ('/home/jin/', '/mnt/c/Users/', r'C:\Users\jin', 'D:/Users/jin', 'file:///private/draft', r'\\wsl.localhost\Ubuntu', '/tmp/draft', 'src/data/people.yaml', 'raw_backup')
        for index, suffix in enumerate(('.css', '.js', '.svg', '.xml', '.txt', '.webmanifest')):
            for leaked_path in paths:
                with self.subTest(suffix=suffix, path=leaked_path):
                    # File need not be linked by the HTML to be a published leak.
                    code, report = self.fixture('<p>Research</p>', files={'asset' + suffix: leaked_path})
                    self.assertEqual(code, 1, report)
                    self.assertIn('artifact-path-leak', {f['rule'] for f in report['findings']}, report)
            print(f'  {suffix}: all {len(paths)} path shapes blocked', flush=True)

    def test_missing_build_fails_closed(self):
        with tempfile.TemporaryDirectory() as temp:
            code, report = self.run_gate(temp)
            self.assertEqual(code, 1)
            self.assertEqual(report['findings'][0]['rule'], 'missing-build')


if __name__ == '__main__':
    unittest.main(verbosity=2)
