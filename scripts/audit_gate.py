#!/usr/bin/env python3
"""Fail-closed static/public HTML + CSS + Chromium accessibility policy gate.

stdout: JSON; stderr: human summary. All policy/operational failures exit 1.
"""
import argparse
import functools
import html
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import re
import sys
import threading
from urllib.parse import unquote, urlsplit, quote

LEAK = re.compile(r'/home/|C:\\Users|\\\\wsl|\.(?:md|json|py)\b|\b(?:AGENTS|STATUS)\b|visual_design|palettes|scratch|raw_backup', re.I)


class PublicHTML(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.hidden = 0
        self.values = []

    def handle_starttag(self, tag, attrs):
        # All published attributes, even aria/data attributes, are inspectable.
        self.values.extend(value for _, value in attrs if value)
        if tag in ('script', 'style'):
            self.hidden += 1

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.hidden = max(0, self.hidden - 1)

    def handle_data(self, data):
        if not self.hidden:
            self.values.append(data)


def audit(root, base='/'):
    findings = []
    pages = sorted(root.rglob('*.html'))
    if not pages:
        return [{'rule': 'missing-build', 'file': str(root), 'detail': 'No built HTML found'}], 0
    for path in pages:
        parser = PublicHTML()
        source = path.read_text(encoding='utf-8')
        parser.feed(source)
        for value in parser.values:
            value = unquote(html.unescape(value))
            match = LEAK.search(value)
            if match:
                findings.append({'rule': 'internal-leak', 'file': str(path.relative_to(root)), 'detail': value[:200]})
    # Static declarations catch prohibited CSS even if a selector is unused.
    for path in [*pages, *sorted(root.rglob('*.css'))]:
        source = path.read_text(encoding='utf-8')
        css = source if path.suffix == '.css' else '\n'.join(re.findall(r'<style\b[^>]*>(.*?)</style>', source, re.S | re.I))
        css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
        if re.search(r'background(?:-color)?\s*:[^;}]*#(?:f2f6f5|f6f8f7|f5f5f5)\b', css, re.I):
            findings.append({'rule': 'css-milky-background', 'file': str(path.relative_to(root)), 'detail': 'Forbidden tint declaration'})

    from playwright.sync_api import sync_playwright

    base = '/' + base.strip('/') if base.strip('/') else ''

    class Handler(SimpleHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def do_GET(self):
            if base and (self.path == base or self.path.startswith(base + '/')):
                self.path = self.path[len(base):] or '/'
            return super().do_GET()

    server = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Handler, directory=str(root)))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            try:
                for width in (390, 1280):
                    page = browser.new_page(viewport={'width': width, 'height': 900}, device_scale_factor=1)
                    # Audits are local and deterministic; do not silently fetch external styling.
                    page.route('**/*', lambda route: route.continue_() if urlsplit(route.request.url).hostname == '127.0.0.1' else route.abort())
                    errors = []
                    page.on('requestfailed', lambda request: errors.append(request.url))
                    page.on('response', lambda response: errors.append(f'{response.status} {response.url}') if response.status >= 400 else None)
                    for path in pages:
                        errors.clear()
                        url = f'http://127.0.0.1:{server.server_port}{base}/{quote(path.relative_to(root).as_posix())}'
                        page.goto(url, wait_until='networkidle')
                        page.evaluate('document.fonts.ready')
                        for finding in page.evaluate(Path(__file__).with_name('audit_dom.js').read_text()):
                            findings.append({**finding, 'file': str(path.relative_to(root)), 'viewport': width})
                        for error in errors:
                            findings.append({'rule': 'resource-error', 'file': str(path.relative_to(root)), 'detail': error, 'viewport': width})
                    page.close()
            finally:
                browser.close()
    finally:
        server.shutdown()
        server.server_close()
        thread.join()
    return findings, len(pages)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory', nargs='?', default='dist')
    parser.add_argument('--base', default=os.environ.get('BASE_PATH', '/'))
    args = parser.parse_args()
    try:
        findings, pages = audit(Path(args.directory).resolve(), args.base)
    except Exception as error:
        findings, pages = [{'rule': 'audit-error', 'detail': str(error)}], 0
    result = {'status': 'FAIL' if findings else 'PASS', 'pages': pages, 'viewports': [390, 1280], 'violations': len(findings), 'findings': findings}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    print(f"{result['status']}: {pages} pages, {len(findings)} violations", file=sys.stderr)
    for finding in findings:
        print(f"  {finding['rule']}: {finding.get('file', '')} {finding.get('detail', '')}", file=sys.stderr)
    return int(bool(findings))


if __name__ == '__main__':
    sys.exit(main())
