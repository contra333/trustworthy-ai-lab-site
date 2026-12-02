#!/usr/bin/env python3
"""Verify content preservation, static links and responsive native navigation."""
import functools
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import re
import subprocess
import threading
from urllib.parse import urlsplit, unquote

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
BASE = '/' + (os.environ.get('SITE_BASE') or os.environ.get('BASE_PATH', '')).strip('/')
BASE = BASE.rstrip('/')
ROUTES = ('', 'professor/', 'people/', 'photos/', 'contact/', 'publications/', 'news/archive/')
data = json.loads(subprocess.check_output([
    'node', '--input-type=module', '-e',
    "import fs from 'node:fs'; import yaml from 'js-yaml'; console.log(JSON.stringify(Object.fromEntries(['site','research','people','photos','news','contact'].map(n=>[n,yaml.load(fs.readFileSync('src/data/'+n+'.yaml','utf8'))]))));"
], cwd=ROOT, text=True))

def normal(text):
    return re.sub(r'\s+', ' ', text).strip()

class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def do_GET(self):
        if BASE and self.path.startswith(BASE + '/'):
            self.path = self.path[len(BASE):]
        return super().do_GET()

server = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Handler, directory=str(ROOT / 'dist')))
thread = threading.Thread(target=server.serve_forever, daemon=True)
thread.start()
try:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        try:
            page = browser.new_page()
            origin = f'http://127.0.0.1:{server.server_port}'
            for width in (320, 390, 768, 1024, 1440):
                page.set_viewport_size({'width': width, 'height': 900})
                for route in ROUTES:
                    response = page.goto(f'{origin}{BASE}/{route}', wait_until='networkidle')
                    assert response.status == 200, route
                    assert page.locator('h1').count() == 1, route
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), (route, width)
                    for anchor in page.locator('a:visible').all():
                        box = anchor.bounding_box()
                        assert box['width'] >= 44 and box['height'] >= 44, (route, width, anchor.inner_text(), box)
                    if width < 768:
                        summary = page.locator('.mobile-menu summary')
                        summary.focus()
                        page.keyboard.press('Enter')
                        assert page.locator('.mobile-menu[open] nav a:visible').count() == 5
                        page.keyboard.press('Enter')
                    for link in page.locator('a[href]').evaluate_all('(items)=>items.map(a=>a.getAttribute("href"))'):
                        if not link.startswith('/'):
                            continue
                        assert link.startswith(BASE + '/'), (route, link)
                        target = unquote(urlsplit(link).path[len(BASE):]).lstrip('/')
                        destination = ROOT / 'dist' / target
                        assert destination.is_file() or (destination / 'index.html').is_file(), (route, link)
            print('PASS: seven routes at five widths, no overflow, 44px links, native keyboard menu, static internal links')

            page.goto(f'{origin}{BASE}/')
            home = normal(page.locator('main').text_content())
            for text in [data['site']['question'], *data['site']['introduction'], *data['site']['join_us']['description'][:2], *data['site']['join_us']['tracks']]:
                assert normal(text) in home, text
            for item in [*data['research']['themes'], *data['research']['current']['projects']]:
                assert normal(item['title']) in home and normal(item['question']) in home
            assert page.locator('.training li').count() == 5
            assert page.locator('.disclosure li').count() == 8
            assert not page.locator('.disclosure').get_attribute('open')
            news_text = normal(' '.join(page.locator('.disclosure li').all_text_contents()))
            for item in data['news']['expanded']['items']:
                assert normal(item) in news_text
            page.goto(f'{origin}{BASE}/photos/')
            assert page.locator('figure').count() == 40
            assert page.locator('figure img').count() == 69
            assert page.locator('figure.album-multi').count() == 15
            assert page.locator('figcaption').count() == 40
            for actual, album in zip(page.locator('figcaption').all_text_contents(), data['photos']['albums']):
                expected = re.sub(r'\[(\d{4})\.(\d{1,2})\]', lambda m: f'{m[1]}.{int(m[2]):02} ', album['caption'])
                assert normal(actual) == normal(expected), (actual, expected)
            page.goto(f'{origin}{BASE}/publications/')
            assert page.locator('.bibliography li').count() == 11
            assert all(text.strip() for text in page.locator('.bibliography p').all_text_contents())
            for item in data['people']['publications']:
                assert normal(item.lstrip().lstrip('·')) in normal(page.locator('main').inner_text())
            page.goto(f'{origin}{BASE}/news/archive/')
            assert page.locator('main li').count() == 54
            archive = normal(page.locator('main').text_content())
            for items in data['news']['archive'].values():
                for item in items:
                    assert normal(item) in archive
            page.goto(f'{origin}{BASE}/contact/')
            contact = normal(page.locator('main').text_content())
            for item in data['contact']['paragraphs'][:3]:
                assert normal(item) in contact
            print('PASS: original research, Join Us, Korean news and Contact; 40 albums / 69 photos; 11 publications; 54 archived news items')

            page.route('**/*', lambda route: route.abort() if route.request.resource_type == 'font' else route.continue_())
            for route in ROUTES:
                page.goto(f'{origin}{BASE}/{route}')
                page.evaluate('document.documentElement.style.zoom="2"')
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), ('200% font fallback', route)
            print('PASS: seven routes with fonts blocked and 200% zoom')
        finally:
            browser.close()
finally:
    server.shutdown()
    server.server_close()
    thread.join()
