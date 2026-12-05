"""Package the indexed artwork and its local gallery."""
import json
import zipfile
from pathlib import Path

root = Path(__file__).resolve().parent
manifest = json.loads((root / 'manifest.json').read_text(encoding='utf-8'))
archive = root / 'artwork-library.zip'
files = [root / name for name in ('README.txt', 'index.html', 'manifest.json', 'prompts.json')]
files.extend(root / name for name in ('quality-checks.json', 'refinement-prompts.json', 'group-refinement-prompts.json') if (root / name).is_file())
files.extend(root / item['file'] for item in manifest)
files.extend(sorted((root / 'originals').glob('*.png')))
files = list(dict.fromkeys(files))
with zipfile.ZipFile(archive, 'w', compression=zipfile.ZIP_STORED) as bundle:
    for path in files:
        bundle.write(path, arcname=root.name + '/' + path.relative_to(root).as_posix())
with zipfile.ZipFile(archive) as bundle:
    assert len([name for name in bundle.namelist() if name.endswith('.png')]) == sum(path.suffix == '.png' for path in files)
print(json.dumps({'archive': str(archive), 'scenes': len(manifest), 'png_files':sum(path.suffix == '.png' for path in files), 'bytes': archive.stat().st_size}))
