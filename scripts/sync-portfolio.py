"""Refresh the portfolio continuation from the homepage. Run after homepage section edits."""
from pathlib import Path
import re
ROOT = Path(__file__).resolve().parents[1]
home = (ROOT / 'index.html').read_text()
page = ROOT / 'portfolio/index.html'
html = page.read_text()
tail = home[home.index('<section class="process-section"'):home.index('</main>')]
tail = tail.replace('src="assets/', 'src="/assets/').replace('srcset="assets/', 'srcset="/assets/').replace(', assets/', ', /assets/')
start_marker = '<!-- homepage-continuation:start -->'
end_marker = '<!-- homepage-continuation:end -->'
if start_marker in html:
    start = html.index(start_marker)
    end = html.index(end_marker, start) + len(end_marker)
else:
    start = html.index('<section class="process-section"')
    end = html.index('</main>', start)
html = html[:start] + start_marker + '\n' + tail + '\n' + end_marker + '\n' + html[end:]
page.write_text(html)
print('Portfolio continuation refreshed from the homepage.')
