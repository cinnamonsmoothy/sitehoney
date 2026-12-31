"""Refresh the portfolio continuation from the homepage. Run after homepage section edits."""
from pathlib import Path
import re
ROOT = Path(__file__).resolve().parents[1]
home = (ROOT / 'index.html').read_text()
page = ROOT / 'portfolio/index.html'
html = page.read_text()
tail = home[home.index('<section class="process-section"'):home.index('</main>')]
# The portfolio introduction is periwinkle and uses an outlined process boundary.
wave_end = tail.index('</svg>')
wave_path = re.search(r'<path fill="#fffdf6" d="([^"]+)"', tail[:wave_end]).group(1)
edge = wave_path.split('M0 0 H1440 V48', 1)[1].removesuffix(' Z')
outline = '<path d="M1440 48 ' + edge.strip() + '" fill="none" stroke="#000" stroke-width="2.5" vector-effect="non-scaling-stroke"/>'
tail = tail[:wave_end] + outline + tail[wave_end:]
tail = tail.replace('src="assets/', 'src="/assets/').replace('srcset="assets/', 'srcset="/assets/').replace(', assets/', ', /assets/')
# Preserve the shared monthly-plan component in the portfolio pricing card.
tail = re.sub(r'<p class="hosting-note">.*?</p>', '<site-plan-note></site-plan-note>', tail, count=1)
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
