"""Read-only resolution and interior-colour spot checks; no image changes."""
import json
from pathlib import Path
from PIL import Image

root = Path(__file__).resolve().parent
palette = {(35,160,148),(255,201,0),(144,168,237),(255,144,232),(255,112,81),(241,243,51),(0,0,0),(255,255,255)}
report = []
all_pngs = sorted(root.rglob('*.png'))
for path in all_pngs:
    with Image.open(path) as image:
        image.verify()
manifest = json.loads((root / 'manifest.json').read_text(encoding='utf-8'))
for item in manifest:
    path = root / item['file']
    with Image.open(path) as image:
        image = image.convert('RGB')
        checks = []
        off_palette = 0
        interior_samples = 0
        for y in range(16, image.height - 8, 48):
            for x in range(16, image.width - 8, 48):
                points = [(x,y),(x-4,y),(x+4,y),(x,y-4),(x,y+4)]
                pixels = [image.getpixel(point) for point in points]
                spread = max(max(pixel[channel] for pixel in pixels)-min(pixel[channel] for pixel in pixels) for channel in range(3))
                if spread > 4:
                    continue
                interior_samples += 1
                color = pixels[0]
                if color not in palette:
                    off_palette += 1
                    if len(checks) < 8:
                        checks.append({'x':x,'y':y,'rgb':color,'local_channel_spread':spread})
        report.append({'file':path.name,'width':image.width,'height':image.height,'native_4k':max(image.size)>=3840,'near_uniform_interior_samples':interior_samples,'off_palette_samples':off_palette,'examples':checks})
(root / 'quality-checks.json').write_text(json.dumps({'method':'Read-only spot checks on low-contrast interior patches. Boundary antialiasing is filtered approximately; this is not full visual certification.','images':report},indent=2)+'\n',encoding='utf-8')
print(json.dumps({'readable_pngs':len(all_pngs),'selected_scenes':len(report),'native_4k':sum(item['native_4k'] for item in report),'images_with_off_palette_interior_samples':sum(item['off_palette_samples']>0 for item in report)}))
