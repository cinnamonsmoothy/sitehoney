"""Index original PNGs without changing their pixels."""
import html
import json
import struct
from pathlib import Path

root = Path(__file__).resolve().parent
prompts = json.loads((root / 'prompts.json').read_text(encoding='utf-8'))
lookup = {job['id']: job for job in prompts}
manifest = []
for path in sorted((root / 'originals').glob('*.png')):
    number = int(path.name.split('-', 1)[0])
    job = lookup[number]
    original_path = path
    refinement = root / 'refinements' / f"{number:02d}-{job['slug']}-v2.png"
    if refinement.is_file():
        path = refinement
    with path.open('rb') as image:
        header = image.read(24)
    width, height = struct.unpack('>II', header[16:24])
    manifest.append({
        'id': number, 'name': job['slug'].replace('-', ' '),
        'set': job['set'], 'file': path.relative_to(root).as_posix(),
        'original_file': original_path.relative_to(root).as_posix(),
        'refined': path != original_path,
        'width': width, 'height': height,
        'native_4k': max(width, height) >= 3840,
        'review': 'Generated candidate; exact palette, flat fills and template fidelity are not certified.',
    })
(root / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n', encoding='utf-8')
cards = []
for item in manifest:
    title = html.escape(item['name'].title())
    file = html.escape(item['file'])
    category = html.escape(item['set'])
    cards.append(f'<article data-set="{category}"><a href="{file}" target="_blank"><img src="{file}" loading="lazy" alt="{title}"></a><h2>{item["id"]:02d}. {title}</h2><p>{category} · {item["width"]} × {item["height"]}</p><a download href="{file}">Download PNG</a></article>')
categories = ''.join(f'<option>{html.escape(name)}</option>' for name in dict.fromkeys(item['set'] for item in manifest))
page = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Artwork library</title>
<style>body{margin:0;padding:32px;font:16px system-ui;background:#f7f7f7;color:#111}header{max-width:1000px;margin-bottom:30px}h1{font-size:32px;margin-bottom:8px}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:24px}article{background:white;border:1px solid #ddd;padding:14px;border-radius:12px}img{width:100%;height:250px;object-fit:contain}h2{font-size:17px;margin:14px 0 6px}p{color:#555;line-height:1.5}article p{font-size:13px}a{color:#075e54}select{padding:10px;margin-top:10px;font:inherit}small{color:#555}</style>
<header><h1>Artwork library</h1><p>COUNT individual illustrations. Square and standard rectangular compositions, without logos or banners.</p><p><small>These are generated originals. The generator did not honour the requested 4K resolution; actual dimensions appear on each card. Some candidates retain subtle shading or other deviations from the strict studio rules.</small></p><label>Collection <select id="filter"><option value="">All artwork</option>OPTIONS</select></label></header>
<main class="grid">CARDS</main><script>document.querySelector('#filter').addEventListener('change',e=>document.querySelectorAll('article').forEach(a=>a.hidden=!!e.target.value&&a.dataset.set!==e.target.value));</script></html>'''
page = page.replace('COUNT', str(len(manifest))).replace('OPTIONS', categories).replace('CARDS', '\n'.join(cards))
(root / 'index.html').write_text(page, encoding='utf-8')
print(json.dumps({'saved': len(manifest), 'native_4k': sum(item['native_4k'] for item in manifest), 'gallery': str(root / 'index.html')}))
