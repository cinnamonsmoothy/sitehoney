"""Copy original generated files into the library without altering pixels."""
import json
import shutil
from pathlib import Path

root = Path(__file__).resolve().parent
source_root = Path(r'C:\Users\hamza\.codex\generated_images\01a2133d-b157-7e50-aa9f-b6ac6a25ce50')
mapping = root / 'generation-results.json'
if not mapping.is_file():
    mapping = root / 'observed-sources.json'
for item in json.loads(mapping.read_text(encoding='utf-8')):
    source = source_root / item['source']
    destination = root / 'originals' / f"{item['id']:02d}-{item['slug']}.png"
    if source.is_file() and not destination.exists():
        shutil.copy2(source, destination)
        print(destination.name)
