"""Render the remaining homepage sectors with the established industry components.

No booking engines, portals, feeds, medical systems, tracking or other specialist
integrations are implied. HoneyPress is showcased separately from build inclusions.
"""
from copy import deepcopy
from html import escape, unescape
from urllib.parse import quote
from pathlib import Path
import re
import runpy

ROOT = Path(__file__).resolve().parents[1]
SECTORS = runpy.run_path(str(ROOT / 'scripts/sector-content.py'))['SECTORS']


def build_sector(sector, recruitment, render):
    data = deepcopy(recruitment)
    data.update(
        slug=sector['slug'], name=sector['name'],
        headline=['Bee-autiful', sector['title'], 'Website in'],
        intro=sector['intro'],
        cta=f"Launch Your {sector['title']} Website – £99",
        artwork=sector['art'],
        artwork_alt=f"SiteHoney bee illustration for {sector['name'].lower()} businesses.",
        description=f"Website design for {sector['name'].lower()}. Clear service pages, mobile-friendly design and direct enquiries. From £99, plus £19/month hosting and maintenance.",
        story_title=sector['story_title'], story=sector['story'],
        audiences=[('', title, text) for title, text in sector['audiences']],
        features=[(icon, title, text) for icon, (title, text) in zip(['brand', 'screen', 'search'], sector['services'])] + [
            ('phone', 'Straightforward enquiries', 'Clear phone, email and WhatsApp links help visitors contact your business through the routes you choose.'),
            ('check', 'Made for every screen', 'A clear, mobile-friendly layout helps people explore your website on phones, tablets and desktops.'),
            ('mail', 'Your branding throughout', 'Your logo, colours, photographs and content come together in a website shaped around your business.'),
        ],
        steps=[
            ('Tell us about your business', 'Share your services, branding and the people you want to reach. We agree your pages, content and requirements before building.'),
            ('We build your website', 'We bring your branding and content together with clear service pages and straightforward contact routes.'),
            ('You review. Then we launch.', 'Review your private preview and request your revisions. Once you are happy, we connect your domain and put your website live.'),
        ],
        faqs=[
            (f"Can you build a website for a new {sector['title'].lower()} business?", 'Yes. We can start with your business name, services, branding and contact details. We agree the pages and content with you before building.'),
            ('What is included in the website build?', 'A custom design, essential business and service pages, a mobile-friendly layout, clear contact links and two rounds of revisions. We agree the page list and requirements before work begins.'),
            ('What do you need from us?', 'Your logo and colours if you have them, service details, contact information and any photographs or approved credentials you want to publish. We help you work through the brief.'),
            ('Can we use our existing domain?', 'Yes. We can help connect your existing domain when the approved website is ready to launch.'),
            ('Can we publish our own articles?', 'Yes. Ask us about HoneyPress, which gives your team a space to write and publish posts on your website. It is a separate tool from the core website build.'),
            ('How much does the website cost?', 'Website builds start from £99 one-off. Hosting and maintenance is £19/month, billed separately. Cancel anytime. We agree the scope before starting and quote any additional tools separately.'),
            ('Can the website be ready in 24 hours?', 'That is our target once we have your content and an agreed brief. If your requirements need longer, we explain the timing before work begins.'),
            ('What does hosting and maintenance include?', 'Hosting, maintenance and one hour of development time each month for website changes. Larger additions are scoped and quoted separately.'),
        ],
    )
    # Optional sector-specific details use the same page structure.
    for key in ('description', 'artwork_alt', 'faqs'):
        if key in sector:
            data[key] = sector[key]
    page = render(data)
    page = page.replace('Recruitment Agency Website Design | SiteHoney', escape(sector['name']) + ' Website Design | SiteHoney')
    message = 'https://wa.me/447544821621?text=' + quote(f"Hi SiteHoney, I'm interested in getting a {sector['title'].lower()} website built for my business. Can we have a quick 5-minute call to discuss it?")
    page = re.sub(r'https://wa\.me/447544821621\?text=[^"\s]+', lambda _: message, page)
    page = page.replace('Good people.<br>Great connections.', sector['note'])
    page = page.replace('Built for both sides<br>of the conversation.', 'Make the right<br>first impression.')
    page = page.replace('A proper recruitment website.<br>Made for your agency.', f"A proper {escape(sector['title'].lower())} website.<br>Made for your business.")
    page = page.replace('Your own branding, useful features and a clear route to an enquiry or application.', 'Your own branding, clear information and a straightforward route to an enquiry.')
    page = page.replace('Let’s build your recruitment website', f"Let’s build your {escape(sector['title'].lower())} website")
    tools = re.search(r'<section class="section industry-tools".*?</section>', page, re.S).group(0)
    wave = re.search(r'<svg class="industry-section-wave".*?</svg>', tools, re.S).group(0)
    items = ''.join(f'<li><span aria-hidden="true">{i}</span>{escape(item)}</li>' for i, item in enumerate(sector['demo_items'], 1))
    replacement = f'''<section class="section industry-tools" id="manage-your-site" aria-labelledby="management-heading">{wave}
    <div class="wrap industry-tool-row"><div class="industry-tool-copy"><h2 id="management-heading">{escape(sector['demo_title'])}</h2><p>{escape(sector['demo_copy'])}</p></div>
    <div class="industry-enquiry-preview"><h3>A clear next step.</h3><ol>{items}</ol><p>Clear information. Direct contact. A conversation with your team.</p></div></div></section>'''
    page = page.replace(tools, replacement)
    page = page.replace('You know what hiring managers and candidates want to understand. Give that knowledge a home on your website.', 'You know the questions your customers ask. Give that knowledge a home on your website.')
    page = page.replace('Share interview advice, explain a sector you recruit in or introduce a new member of the team.', escape(sector['blog']))
    if sector.get('blog_heading'):
        page = page.replace('Write a blog.<br><span class="industry-blog-title-line">Share your expertise.</span>', escape(sector['blog_heading']) + '<br><span class="industry-blog-title-line">' + escape(sector['blog_heading_ending']) + '</span>')
        page = page.replace('You know the questions your customers ask. Give that knowledge a home on your website.', escape(sector['blog_intro']))
    page = page.replace('What makes a great hiring brief?', escape(sector['article']))
    page = re.sub(r'<p data-article-typing>.*?</p>', lambda _: '<p data-article-typing>' + escape(sector['article_copy']) + '</p>', page, flags=re.S)
    price = re.search(r'<section class="section pricing.*?</section>', page, re.S).group(0)
    included = ['Custom design, made for every screen', sector['services'][0][0], sector['services'][1][0], 'Clear phone, email & WhatsApp contact links', 'Two rounds of revisions & launch support']
    new_price = re.sub(r'<ul>.*?</ul>', '<ul>' + ''.join(f'<li>{escape(item)}</li>' for item in included) + '</ul>', price, count=1, flags=re.S)
    new_price = new_price.replace('Recruitment website design &amp; build', escape(sector['title']) + ' website design &amp; build').replace('Recruitment website design & build', escape(sector['title']) + ' website design &amp; build')
    page = page.replace(price, new_price)
    page = page.replace('A little more help<br>for your agency.', 'A little more help<br>for your business.')
    page = page.replace('your agency’s', 'your business’s').replace('your agency.', 'your business.').replace('your agency<', 'your business<')
    page = page.replace('Tell us about your agency', 'Tell us about your business').replace('Let’s talk about your agency', 'Let’s talk about your business')
    page = page.replace('How we build your agency website', 'How we build your business website')
    page = page.replace('/industries/recruitment-agencies/#', f"/industries/{sector['slug']}/#")
    page = page.replace('<a href="/industries/recruitment-agencies/">Recruitment Agencies</a>', f'<a href="/industries/{sector["slug"]}/">{escape(sector["name"])}</a>')
    return page


def sync_sector_banners(page):
    """Keep every moving banner in sync with sectors that supply banner copy."""
    if 'sectors-marquee' not in page:
        return page
    def update_group(match):
        cards = match[2]
        for sector in SECTORS:
            if not sector.get('banner_copy'):
                continue
            href = '/industries/' + sector['slug'] + '/'
            art = '/assets/illustrations/neobrutalist-people/sectors/' + sector['art']
            card = (f'<a class="sector-card sector-card-link" href="{href}">'
                f'<div class="sector-card-art"><img src="{art}-800.webp" srcset="{art}-480.webp 480w, {art}-800.webp 800w" '
                'sizes="(max-width: 600px) 205px, (max-width: 1174px) 216px, (max-width: 1467px) 18.4vw, 270px" '
                'width="800" height="800" alt="" loading="lazy" decoding="async"></div>'
                f'<div class="sector-card-copy"><h3>{escape(sector["name"])}</h3><p>{escape(sector["banner_copy"])}</p></div></a>')
            pattern = r'<a class="sector-card sector-card-link" href="' + re.escape(href) + r'">.*?</a>'
            if re.search(pattern, cards, re.S):
                cards = re.sub(pattern, lambda _: card, cards, flags=re.S)
            else:
                cards += '\n' + card + '\n'
        return match[1] + cards + match[3]
    page = re.sub(r'(<div class="sector-group">)(.*?)(</div>\s*</div>\s*</div>)', update_group, page, flags=re.S)
    return re.sub(r'Business sectors\. Scroll to explore all \d+ sectors\.', f'Business sectors. Scroll to explore all {len(SECTORS) + 1} sectors.', page)


def connect_sectors():
    entries = sorted([('recruitment-agencies', 'Recruitment Agencies')] + [(s['slug'], s['name']) for s in SECTORS], key=lambda item: item[1].casefold())
    links = ''.join(f'<a href="/industries/{slug}/">{escape(name)}</a>' for slug, name in entries)
    # All production pages, including the homepage source used by build-services.
    for path in [ROOT / 'index.html', *ROOT.glob('*/index.html'), *ROOT.glob('industries/*/index.html')]:
        if not path.is_file(): continue
        page = path.read_text()
        page = re.sub(r'(<details class="services-menu industries-menu"[^>]*><summary>Sectors</summary><div class="services-menu-list">).*?(</div></details>)', lambda m: m[1] + links + m[2], page, flags=re.S)
        if path == ROOT / 'index.html':
            page = re.sub(r'(<div class="sector-card-copy"><h3>)(.*?)(</h3>)', lambda m: m[1] + escape(unescape(m[2]).title()) + m[3], page)
            for sector in SECTORS:
                pattern = r'<article class="sector-card">(?:(?!</article>).)*' + re.escape(sector['art']) + r'(?:(?!</article>).)*</article>'
                page = re.sub(pattern, lambda m: m[0].replace('<article class="sector-card">', f'<a class="sector-card sector-card-link" href="/industries/{sector["slug"]}/">', 1).removesuffix('</article>') + '</a>', page, flags=re.S)
        page = sync_sector_banners(page)
        path.write_text(page)


def build_all(recruitment, render):
    for sector in SECTORS:
        destination = ROOT / 'industries' / sector['slug'] / 'index.html'
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text('\n'.join(line.rstrip() for line in build_sector(sector, recruitment, render).splitlines()) + '\n')
    connect_sectors()
    return len(SECTORS)
