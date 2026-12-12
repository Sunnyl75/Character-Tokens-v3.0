"""Validate the avatar package, write a hash manifest, and rebuild its archive."""
from pathlib import Path
from html.parser import HTMLParser
import base64
import collections
import csv
import hashlib
import io
import json
import zipfile
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
rows = list(csv.DictReader((ROOT / 'prompts/mume-subrace-prompts.csv').open(encoding='utf-8-sig')))
assert len(rows) == 42
assert len({(r['category'], r['gender']) for r in rows}) == 42
for row in rows:
    assert 'approved female Firebeard tight crop' in row['prompt']
    if row['family'] == 'Dwarf' and row['gender'] == 'F':
        assert 'elaborately' in row['prompt'] and 'beautifully' in row['prompt']
    if row['category'] == 'Noldorin Elf':
        assert row['recommendation'] == 'Adapt'
        assert 'Change the blond hair' in row['edit_prompt']
    if row['category'] == 'Morruhk':
        assert row['suggested_output'] == f"Orc-{row['gender']}-Morruhk.png"

for entry in json.loads((ROOT / 'images/manifest.json').read_text()):
    p = ROOT / entry['file']
    im = Image.open(p)
    assert im.mode == 'RGBA' and im.width == im.height
    assert im.getchannel('A').getextrema() == (0, 255)
    assert hashlib.sha256(p.read_bytes()).hexdigest() == entry['sha256']

class ReportCheck(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.refs = []
        self.images = 0
        self.dossiers = 0
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids
            self.ids.add(a['id'])
        if tag == 'a' and a.get('href', '').startswith('#'):
            self.refs.append(a['href'][1:])
        if tag == 'img':
            im = Image.open(io.BytesIO(base64.b64decode(a['src'].split(',', 1)[1])))
            im.verify()
            self.images += 1
        if tag == 'article' and a.get('class') == 'dossier':
            self.dossiers += 1

check = ReportCheck()
check.feed((ROOT / 'research/mume-subrace-portrait-review.html').read_text())
assert check.dossiers == 21 and check.images == 171
assert not set(check.refs) - check.ids
archive = ROOT / 'mume-token-research-and-prompts.zip'
manifest_path = ROOT / 'FILE-MANIFEST.json'
files = sorted(p for p in ROOT.rglob('*') if p.is_file() and p not in (archive, manifest_path)
               and '__pycache__' not in p.parts)
manifest = [{'path': str(p.relative_to(ROOT)), 'size_bytes': p.stat().st_size,
             'sha256': hashlib.sha256(p.read_bytes()).hexdigest()} for p in files]
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as z:
    for p in files + [manifest_path]:
        z.write(p, str(p.relative_to(ROOT)))
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    assert len(z.namelist()) == len(files) + 1
print(f'Validated 42 prompts, 21 dossiers, {check.images} embedded previews and both RGBA images.')
print('Recommendations:', dict(collections.Counter(r['recommendation'] for r in rows)))
print(f'Archived {len(files) + 1} files; ZIP size {archive.stat().st_size:,} bytes.')
