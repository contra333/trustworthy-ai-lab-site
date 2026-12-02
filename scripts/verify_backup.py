"""Compare the public site with the archived pages, HTML links and exact image bytes.

Requires beautifulsoup4, requests, PyYAML. Run from any working directory.
"""
import hashlib
import json
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import parse_qs, urljoin, urlsplit

import yaml
import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
BACKUP = ROOT / 'raw_backup'
BASE = 'https://sites.google.com/view/hye-young-jung/'
BLOCKS = 'section p, section h1, section h2, section h3, section h4, section h5, section h6'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def fetch(url):
    # Stop at redirects so a changed source can never lead into an editor.
    for attempt in range(3):
        try:
            r = requests.get(url, timeout=60, allow_redirects=False)
            if r.status_code != 200:
                raise ValueError(f'{r.status_code} {url}')
            return r.content
        except (requests.RequestException, ValueError):
            if attempt == 2:
                raise


def parse(data):
    return BeautifulSoup(data.decode('utf-8'), 'html.parser')


def paragraph(node):
    return ''.join('\n' if x.name == 'br' else str(x) for x in node.descendants
                   if x.name == 'br' or isinstance(x, str))


def paragraphs(doc):
    return [paragraph(n) for n in doc.select(BLOCKS)]


def links(doc, url):
    rows = []
    for a in doc.select('a[href]'):
        href = a['href']
        target = urljoin(url, href)
        if urlsplit(target).netloc == 'www.google.com' and urlsplit(target).path == '/url':
            target = parse_qs(urlsplit(target).query).get('q', [target])[0]
        rows.append(dict(label=a.get_text() or a.get('aria-label',''), href=href, target=target))
    return rows


def images(doc):
    rows = []
    for node in doc.select('img[src], [style*="url("]'):
        urls = [node['src']] if node.name == 'img' else re.findall(r'url\(["\']?([^)"\']+)', node['style'])
        for url in urls:
            rows.append((node, url))
    return rows


def full(url):
    return re.sub(r'=w\d+(?:-[\w-]+)?$', '=s0', url)


def data_strings(value):
    if isinstance(value, str):
        yield value.strip()
    elif isinstance(value, dict):
        for key, child in value.items():
            yield str(key)
            yield from data_strings(child)
    elif isinstance(value, list):
        for child in value:
            yield from data_strings(child)


def main():
    manifest = json.loads((BACKUP/'manifest.json').read_text())
    inventory = json.loads((BACKUP/'links.json').read_text())
    missing = []
    files = (ROOT/'src/data').glob('*.yaml')
    data = {f.stem: yaml.safe_load(f.read_text()) for f in files}
    strings = set(data_strings(data))
    checks = []
    ntext = nlinks = nimages = 0
    reached = {'home'}
    root = parse(fetch(BASE))
    if paragraphs(root) != paragraphs(parse((BACKUP/'pages/index.html').read_bytes())):
        missing.append('root alias content')
    for page, info in manifest['pages'].items():
        url = BASE + page
        live = parse(fetch(url))
        raw = (BACKUP/info['html']).read_bytes()
        archived = parse(raw)
        blocks = paragraphs(live)
        for block in blocks:
            if block.strip() and block.strip() not in strings:
                missing.append(f'{page} YAML: {block[:40]}')
        for node in live.select('section'):
            for value in node.find_all(string=True):
                if value.strip() and value.find_parent(['p','h1','h2','h3','h4','h5','h6','script','style']) is None:
                    missing.append(f'{page} unexpected text: {value[:40]}')
        anchors = links(live,url)
        refs = images(live)
        if sha(raw) != info['sha256'] or blocks != paragraphs(archived) or (BACKUP/info['text']).read_text() != '\n'.join(blocks)+'\n':
            missing.append(page+' text/html')
        if anchors != inventory[page]:
            missing.append(page+' links')
        for a in anchors:
            if a['target'].startswith(BASE):
                reached.add(urlsplit(a['target']).path.rstrip('/').split('/')[-1])
        if len(refs) != len(info['images']):
            missing.append(page+' image count')
        for (_, url), asset in zip(refs, info['images']):
            checks.extend([(url,asset['published']), (full(url),asset['full_size'])])
        ntext += len(blocks)
        nlinks += len(anchors)
        nimages += len(refs)
    slides = [a for a in manifest['pages']['photos']['images'] if a['role'] != 'background']
    albums = data['photos']['albums']
    if [x for album in albums for x in album['images']] != ['raw_backup/'+a['full_size'] for a in slides]:
        missing.append('photos YAML image sequence')
    if reached != set(manifest['pages']):
        missing.append('internal page inventory')
    def compare(pair):
        url, file = pair
        data = (BACKUP/file).read_bytes()
        return file if sha(data) != Path(file).stem or data != fetch(url) else None
    with ThreadPoolExecutor(8) as pool:
        missing.extend(filter(None,pool.map(compare,dict.fromkeys(checks))))
    print(f'pages={len(reached)} paragraphs={ntext} image_occurrences={nimages} link_occurrences={nlinks}')
    print(f'differences={len(missing)}', *missing, sep='\n')
    return int(bool(missing))


if __name__ == '__main__':
    raise SystemExit(main())
