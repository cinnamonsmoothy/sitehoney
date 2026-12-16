"""Refresh shared service-card art from the actual service-page hero markup."""
from pathlib import Path
from html.parser import HTMLParser
import json, re
ROOT = Path(__file__).resolve().parents[1]
SLUGS = ['google-business-profile','logo-brand-design','seo','work-email-setup','ai-chatbots','payment-integration']
class HeroArt(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.source=source; self.depth=0; self.start=None; self.end=None
        self.offsets=[0]
        for match in re.finditer(r'\n', source): self.offsets.append(match.end())
    def source_position(self):
        line,column=self.getpos(); return self.offsets[line-1]+column
    def handle_starttag(self, tag, attrs):
        if self.start is None and tag=='div' and 'service-art' in dict(attrs).get('class','').split():
            self.start=self.source_position()
        if self.start is not None and self.end is None and tag=='div': self.depth+=1
    def handle_endtag(self, tag):
        if self.start is not None and self.end is None and tag=='div':
            self.depth-=1
            if self.depth==0: self.end=self.source_position()+len('</div>')
def build():
    art={}
    for slug in SLUGS:
        source=(ROOT/slug/'index.html').read_text()
        parser=HeroArt(source);parser.feed(source)
        assert parser.start is not None and parser.end is not None, slug
        markup=source[parser.start:parser.end]
        markup=markup.replace('../assets/','/assets/')
        art[slug]=markup
    (ROOT/'assets/service-card-art.json').write_text(json.dumps(art,ensure_ascii=False,indent=2)+'\n')
    return len(art)
if __name__=='__main__': print(f'Refreshed {build()} service hero illustrations for cards.')
