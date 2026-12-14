"""Build industry pages using SiteHoney's existing service-page components.

Run with Python 3 from any directory. Add an entry to INDUSTRIES to reuse the
same layout, navigation, process animation and footer for another industry.

Use only verified capabilities when adding an industry. Recruitment evidence:
Tikpan's public vacancies have search, sector/location/type filters and email
applications. The owner confirmed job add/remove tools, the blog writer CMS,
£99 + £19/month pricing (blog CMS is an optional paid add-on), the 24-hour target and monthly development time.
Do not infer ATS integrations, CV uploads, alerts or accounts from these features.
"""
from html import escape
from pathlib import Path
from urllib.parse import quote
import re
import runpy

ROOT = Path(__file__).resolve().parents[1]
SHARED = runpy.run_path(str(ROOT / 'scripts' / 'build-services.py'))

INDUSTRIES = [dict(
    slug='recruitment-agencies',
    name='Recruitment Agencies',
    headline=['Bee-autiful', 'Recruitment', 'Website in'],
    headline_emphasis='24 hours',
    description='Recruitment agency websites with searchable vacancies and job management. £99 build and £19/month hosting and maintenance with SiteHoney.',
    intro='Help employers find your agency. Help candidates find their next role. Get a recruitment website with searchable vacancies, jobs you can manage yourself and clear routes for clients and candidates.',
    cta='Launch Your Recruitment Website – £99',
    artwork='01_Recruitment_Agencies',
    artwork_alt='A SiteHoney bee recruiter meeting a candidate across a bright yellow desk.',
    story_title='Built around the way recruitment works.',
    story='An employer needs to know you understand their sector. A candidate wants to find a relevant role. Your team needs to keep vacancies up to date. We bring those jobs together in a website that looks like your agency and is useful every day.',
    projects=[dict(
        name='Tikpan Recruitment Group',
        url='https://tikpanrecruitment.co.uk/',
        image='/assets/industries/tikpan-homepage.png',
        alt='Tikpan Recruitment Group’s navy-blue website with Request Staff and Find Work links.',
        description='A recruitment website bringing specialist sectors, employer enquiries and candidate opportunities together.',
        features=['Dedicated recruitment sector pages', 'Searchable vacancies with filters', 'Individual role pages and email applications'],
        views=[
            dict(),
            dict(
                url='https://tikpanrecruitment.co.uk/vacancies/',
                image='/assets/industries/tikpan-vacancies.png',
                alt='Tikpan’s real vacancy page with keyword search, sector, location and job-type filters.',
                description='The vacancy search: a clear way to narrow down opportunities and open individual role pages.',
                features=['Keyword search for relevant roles', 'Sector, location and job-type filters', 'Clear vacancy cards with role details'],
            ),
            dict(
                url='https://tikpanrecruitment.co.uk/sectors/marine-offshore-fishing/',
                image='/assets/industries/tikpan-sector.png',
                alt='Tikpan’s marine, offshore and fishing recruitment page with its sector-specific headline and imagery.',
                description='A dedicated sector page that brings specialist recruitment services and a clear employer contact route together.',
                features=['Content shaped around the sector', 'Relevant imagery and role information', 'A direct route to request staff'],
            ),
        ],
    )],
    audiences=[
        ('For your clients', 'Help employers take the first step.', 'Show the sectors you know, the roles you recruit for and how your team works. Give hiring managers a direct route to discuss a vacancy by phone, email or WhatsApp.'),
        ('For your candidates', 'Help candidates find the right role.', 'Let people search your vacancies, narrow the list by sector, location and job type, then read the role details and apply by email. Keep the journey clear on mobile too.'),
    ],
    features=[
        ('search', 'Searchable vacancies', 'Keyword search and filters for sector, location and job type help candidates find relevant opportunities.'),
        ('screen', 'Jobs you can manage', 'Add new vacancies and remove filled roles yourself, so your website can keep up with your recruitment desk.'),
        ('brand', 'Individual vacancy pages', 'Give every role its own page with the job details and a direct email application link.'),
        ('phone', 'Clear employer enquiries', 'Give clients a clear explanation of your services and a straightforward way to contact the right person.'),
        ('mail', 'Your sectors & specialisms', 'Dedicated sector pages, your agency story and your team’s details show visitors what you recruit for and who to speak to.'),
        ('check', 'Made for every screen', 'A mobile-friendly website with clear navigation and contact links, checked across desktop, tablet and mobile.'),
    ],
    steps=[
        ('Tell us about your agency', 'Share your specialisms, branding and the clients and candidates you want to reach. We agree your pages and any extras.'),
        ('We build your website', 'We bring your branding, pages and vacancies together, with clear routes for clients and candidates.'),
        ('You review. Then we launch.', 'Check your private preview and request your revisions. Once you’re happy, we connect your domain and put your site live.'),
    ],
    faqs=[
        ('Can you build a website for a new recruitment agency?', 'Yes. We can start with your agency name, logo, specialisms and contact details. If you need a logo or work email too, we can discuss those as separate services.'),
        ('Can we add and remove jobs ourselves?', 'Yes. You can add vacancies and remove roles when they are filled. We agree the vacancy details and website setup with you as part of your brief.'),
        ('Can candidates search and filter our jobs?', 'Yes. We can build keyword search with sector, location and job-type filters, plus individual pages for vacancy details.'),
        ('How do candidates apply?', 'Candidates can apply by email from individual vacancy pages, with a separate route to email a CV. We agree the application route for your site before building it.'),
        ('Can we write our own blog posts?', 'Yes. HoneyPress gives your team a space to write and publish recruitment advice, career tips and agency news. Talk to us about bringing HoneyPress to your website.'),
        ('Can you use our existing branding and domain?', 'Yes. We can work with your logo, colours and content, then help connect your existing domain when the new website is ready to launch.'),
        ('How much does a recruitment website cost?', 'Our recruitment website offer is £99 one-off for the build, with hosting and maintenance at £19/month. The build includes recruitment pages, searchable jobs with sector, location and job-type filters, individual vacancy pages with email application links, and a CMS to add and remove jobs. We agree any additional tools and requirements with you before starting.'),
        ('Can the website be ready in 24 hours?', 'That is our target once we have your content and an agreed brief. If your requirements need a longer build, we explain the timing before work begins.'),
        ('Can you update the site as our agency grows?', 'Yes. The £19/month hosting and maintenance plan includes one hour of development time each month for changes. Larger additions can be scoped and quoted separately.'),
    ],
)]


def shared(markup):
    """Use root asset paths because industry pages sit two directories deep."""
    return SHARED['localise'](markup).replace('../assets/', '/assets/')


def build(industry):
    url = 'https://wa.me/447544821621?text=' + quote(
        "Hi SiteHoney, I'd like help creating my recruitment website. Can we have a quick chat?"
    )

    def cta(label, classes='pill'):
        content = escape(label)
        if 'hero-cta' in classes.split():
            content = '<svg class="hero-cta-icon" viewBox="0 0 24 24" width="21" height="21" aria-hidden="true" fill="currentColor"><path d="M13.5 2 4.75 13h6.35l-.6 9 8.75-11h-6.35L13.5 2Z"/></svg><span>' + content + '</span>'
        return f'<a class="{classes}" href="{url}" target="_blank" rel="noopener noreferrer">{content}</a>'

    process = SHARED['PROCESS']
    process = re.sub(r'<div class="process-heading">.*?</div>', '', process, count=1, flags=re.S)
    process = process.replace('aria-labelledby="process-heading"', 'aria-label="How we build your agency website"')
    process = process.replace('Our four-step website process', 'Our three-step website process')
    start = process.index('        <div class="process-step"')
    end = process.index('        <svg class="timeline-flight"', start)
    steps = ''.join(
        f'<div class="process-step" data-process-step="{i}"><div class="process-number" aria-hidden="true">{i + 1}</div>'
        f'<div class="process-step-copy"><h3>{escape(title)}</h3><p>{escape(copy)}</p></div></div>'
        for i, (title, copy) in enumerate(industry['steps'])
    )
    process = process[:start] + steps + '\n' + process[end:]
    footer = shared(SHARED['FOOTER'])
    footer = footer.replace('href="/#pricing"', 'href="#pricing"')
    footer = footer.replace('5 minute phone call.<br>Website live tomorrow.', 'Your next chapter.<br>A sweeter website.')
    footer = footer.replace("It's that simple. What are you waiting for?", 'Tell us about your agency. We’ll take care of the website.')
    footer = re.sub(r'<a class="pill".*?</a>', lambda _: cta('Let’s talk about your agency'), footer, count=1, flags=re.S)
    footer = footer.replace('<h3>Explore</h3>', '<h3>Explore</h3><a href="/industries/recruitment-agencies/">Recruitment Agencies</a>')
    cards = ''.join(
        f'<div class="feature"><div class="symbol" aria-hidden="true">{SHARED["icon"](icon)}</div>'
        f'<h3>{escape(title)}</h3><p>{escape(copy)}</p></div>'
        for icon, title, copy in industry['features']
    )
    audiences = ''.join(
        f'<article class="industry-audience">'
        f'<h3>{escape(title)}</h3><p>{escape(copy)}</p></article>'
        for label, title, copy in industry['audiences']
    )
    faqs = ''.join(
        f'<details name="sitehoney-faq"><summary>{escape(question)}</summary><p>{escape(answer)}</p></details>'
        for question, answer in industry['faqs']
    )
    headline = ''.join(f'<span class="service-title-line">{escape(line)}</span>' for line in industry['headline'])
    if industry.get('headline_emphasis'):
        headline += f'<em class="service-title-line hero-headline-hours"><span>{escape(industry["headline_emphasis"])}</span></em>'
    bee = SHARED['BEE'].replace('#ffd23f', '#ffc901')
    drips = SHARED['DRIPS'].replace('#ffd23f', '#ffc901')
    # Keep the homepage pricing component and tailor its five rows to the included recruitment features.
    pricing_section = re.search(r'<section class="section pricing" id="pricing">.*?</section>', SHARED['LANDING'], re.S).group(0)
    pricing_section = shared(pricing_section).replace('fill="#ffd23f"', 'fill="#ffc901"')
    pricing_section = pricing_section.replace('class="section pricing"', 'class="section pricing recruitment-pricing"')
    pricing_section = pricing_section.replace('<h2>', '<h2 id="start-heading">', 1)
    pricing_section = re.sub(r'<a class="pill".*?</a>', lambda _: cta("Let's build your website"), pricing_section, count=1, flags=re.S)

    included_features = [
        'Custom design, made for every screen',
        'Recruitment pages for your sectors & audiences',
        'Job search with filters for candidates',
        'Vacancy pages with email application links',
        'Your own CMS to add and remove jobs',
    ]
    pricing_section = re.sub(r'<ul>.*?</ul>', '<ul>' + ''.join(f'<li>{escape(item)}</li>' for item in included_features) + '</ul>', pricing_section, count=1, flags=re.S)
    pricing_section = pricing_section.replace('Professional website design & build', 'Recruitment website design & build')
    pricing_section = pricing_section.replace('<div class="price">£99</div>', '<span class="price-from">From</span><div class="price">£99</div>')

    # Match the reference service page's liquid contour, without a pink rim.
    top_edge = re.search(r'<svg class="process-liquid-edge process-liquid-top".*?</svg>', SHARED['PROCESS'], re.S).group(0)
    curve = re.search(r'<path[^>]*d="([^"]+)"', top_edge).group(1)
    outline = 'M1440 48 ' + curve.split('V48 ', 1)[1].removesuffix(' Z')
    section_wave = f'<svg class="industry-section-wave" viewBox="0 0 1440 100" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path class="industry-wave-fill" d="{curve}"/><path class="industry-wave-outline" d="{outline}"/></svg>'
    projects = industry['projects']
    project_views = [dict(project, **view) for project in projects for view in project.get('views', [{}])]
    displayed_projects = [project_views[index % len(project_views)] for index in range(max(3, len(project_views)))]
    work_cards = ''.join(
        f'<article class="industry-work-card" role="group" aria-roledescription="slide" aria-label="Slide {number} of {len(displayed_projects)}">'
        f'<a class="industry-work-image" href="{escape(project["url"], quote=True)}" target="_blank" rel="noopener noreferrer" aria-label="Visit {escape(project["name"], quote=True)}">'
        f'<img src="{escape(project["image"], quote=True)}" width="1265" height="712" alt="{escape(project["alt"], quote=True)}" loading="lazy" decoding="async"></a>'
        f'<div class="industry-work-copy"><h3>{escape(project["name"])}</h3><p>{escape(project["description"])}</p>'
        f'<ul>{"".join(f"<li>{escape(feature)}</li>" for feature in project["features"])}</ul>'
        f'<a class="pill" href="{escape(project["url"], quote=True)}" target="_blank" rel="noopener noreferrer">Visit website</a></div></article>'
        for number, project in enumerate(displayed_projects, 1)
    )
    floating = re.search(r'<a class="floating-whatsapp".*?</a>', SHARED['LANDING'], re.S).group(0)
    page = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#ffc901">
  <title>Recruitment Agency Website Design | SiteHoney</title>
  <meta name="description" content="{escape(industry['description'], quote=True)}">
  <link rel="canonical" href="https://sitehoney.co.uk/industries/{industry['slug']}/">
  <link rel="preload" as="image" href="/assets/illustrations/neobrutalist-people/sectors/{industry['artwork']}-800.webp" fetchpriority="high">
  <link rel="icon" href="/assets/logo/sitehoney-square.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/assets/logo/sitehoney-square.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/assets/landing-system.css">
  <link rel="stylesheet" href="/assets/services.css">
  <link rel="stylesheet" href="/assets/home-editorial.css?v=shared-pricing-section">
  <link rel="stylesheet" href="/assets/service-editorial.css">
  <link rel="stylesheet" href="/assets/navigation.css?v=transparent-footer-logo">
  <link rel="stylesheet" href="/assets/industries.css?v=hero-image-loading">
  <script src="/assets/clean-urls.js" defer></script>
  <script src="/assets/navigation.js?v=hover-menus" defer></script><link rel="stylesheet" href="/assets/vendor/lenis.css"><script src="/assets/vendor/lenis.min.js" defer></script><script src="/assets/smooth-scroll.js?v=gentler-glide" defer></script>
  <script src="/assets/services.js" defer></script>
  <script src="/assets/service-process.js" defer></script>
  <script src="/assets/pricing-headline.js?v=shared-pricing" defer></script>
  <script src="/assets/industries.js?v=roomier-sector-titles" defer></script>
</head>
<body class="service-page editorial-service industry-page industry-{industry['slug']}">
<a class="skip-link" href="#site-main">Skip to content</a>
{bee}{shared(SHARED['HEADER'])}
<header class="hero service-hero" id="home">
  <div class="wrap hero-inner">
    <div class="hero-copy">
      <h1>{headline}</h1>
      <p class="hero-desc">{escape(industry['intro'])}</p>
      <div class="hero-actions">{cta(industry['cta'], 'pill hero-cta')}</div>
    </div>
    <div class="service-art industry-hero-art">
      <figure class="industry-portrait"><img src="/assets/illustrations/neobrutalist-people/sectors/{industry['artwork']}-800.webp" width="800" height="800" alt="{escape(industry['artwork_alt'], quote=True)}" fetchpriority="high" loading="eager" decoding="sync"></figure>
      <span class="industry-art-note" aria-hidden="true">Good people.<br>Great connections.</span>
    </div>
  </div>
  {drips}
</header>
<main id="site-main">
  <section class="section intro-section" id="first-impression" aria-labelledby="industry-intro-heading">
    <div class="wrap service-editorial-row">
      <div class="service-editorial-copy">
        <h2 id="industry-intro-heading">{escape(industry['story_title'])}</h2>
        <p>{escape(industry['story'])}</p>
      </div>
      <figure class="service-portrait"><img src="/assets/illustrations/service-scenes/19-sharing-screen.jpg" width="1000" height="750" alt="Two SiteHoney bee colleagues looking at a website together." loading="lazy" decoding="async"></figure>
    </div>
  </section>
  <section class="section industry-audiences" aria-labelledby="audiences-heading">
    {section_wave}
    <div class="wrap">
      <div class="section-head"><h2 id="audiences-heading">Built for both sides<br>of the conversation.</h2></div>
      <div class="industry-audience-grid">{audiences}</div>
    </div>
  </section>
  <section class="section" id="included" aria-labelledby="included-heading">
    {section_wave}
    <div class="wrap">
      <div class="section-head"><h2 id="included-heading">A proper recruitment website.<br>Made for your agency.</h2><p>Your own branding, useful features and a clear route to an enquiry or application. We agree the page list and setup with you before we start.</p></div>
      <div class="features">{cards}</div>
      <div class="included-cta">{cta("Let’s build your recruitment website", "pill home-section-cta")}</div>
    </div>
  </section>
  <section class="section industry-tools" id="manage-your-site" aria-labelledby="management-heading">
    {section_wave}
    <div class="wrap industry-tool-row">
      <div class="industry-tool-copy"><h2 id="management-heading">New vacancy?<br>Put it on your site.</h2><p>Your vacancies change throughout the week. Add a new role when it opens and remove it when it is filled, using your website’s job management tools.</p><p>On the candidate side, a searchable vacancy list leads to a page with the role details and an email application link.</p></div>
      <figure class="industry-demo-figure">
        <div class="industry-job-demo" data-job-demo>
          <h3>Find your next role.</h3>
          <form class="industry-job-filters" role="search" aria-label="Sample vacancy search">
            <label class="industry-demo-search">Search jobs<input type="search" name="keywords" placeholder="Job title or keyword" aria-label="Search sample jobs"></label>
            <label>Sector<select name="sector" aria-label="Sector"><option value="">All sectors</option><option>Marine</option><option>Engineering</option><option>Recruitment</option></select></label>
            <label>Location<select name="location" aria-label="Location"><option value="">All locations</option><option>Aberdeen</option><option>Leeds</option><option>London</option></select></label>
            <label>Job type<select name="type" aria-label="Job type"><option value="">All types</option><option>Full-time</option><option>Part-time</option></select></label>
          </form>
          <p class="industry-demo-count" role="status" aria-live="polite" aria-atomic="true">3 roles</p>
          <div class="industry-demo-results-area">
          <div class="industry-demo-results">
            <article data-sample-job data-sector="Marine" data-location="Aberdeen" data-type="Full-time"><h4>Marine Engineer</h4><p>Aberdeen · Marine · Full-time</p></article>
            <article data-sample-job data-sector="Engineering" data-location="Leeds" data-type="Full-time"><h4>Project Engineer</h4><p>Leeds · Engineering · Full-time</p></article>
            <article data-sample-job data-sector="Recruitment" data-location="London" data-type="Part-time"><h4>Recruitment Consultant</h4><p>London · Recruitment · Part-time</p></article>
          </div>
          <p class="industry-demo-empty" hidden>No sample roles match. Try another search or clear the filters.</p>
          </div>
          <button type="button" class="industry-reset-filters">Clear filters</button>
        </div>
      </figure>
    </div>
  </section>
  {process}
  <section class="section industry-blog-section" aria-labelledby="blog-heading">
    <div class="wrap industry-tool-row industry-tool-row--blog">
      <div class="industry-tool-copy"><h2 id="blog-heading">Write a blog.<br><span class="industry-blog-title-line">Share your expertise.</span></h2><p>You know what hiring managers and candidates want to understand. Give that knowledge a home on your website.</p><p>Meet HoneyPress, your space to write and publish articles on your website. Share interview advice, explain a sector you recruit in or introduce a new member of the team.</p></div>
      <figure class="industry-demo-figure industry-blog-figure" aria-label="HoneyPress article editor demonstrating an article being written.">
        <div class="industry-blog-editor" aria-hidden="true" data-blog-editor>
          <div class="industry-editor-bar"><strong>HoneyPress</strong><span>Draft</span></div>
          <div class="industry-editor-toolbar"><span class="industry-toolbar-icon" aria-label="Bold"><svg viewBox="0 0 24 24"><path d="M7 4h6a4 4 0 0 1 0 8H7m0-8v16h7a4 4 0 0 0 0-8H7"/></svg></span><span class="industry-toolbar-icon" aria-label="Italic"><svg viewBox="0 0 24 24"><path d="M10 4h9M5 20h9M14.5 4l-5 16"/></svg></span><span class="industry-toolbar-icon" aria-label="Heading"><svg viewBox="0 0 24 24"><path d="M4 5v14M14 5v14M4 12h10M18 14c4-3 6 1 2 3l-2 2h5"/></svg></span><span class="industry-toolbar-icon" aria-label="Bulleted list"><svg viewBox="0 0 24 24"><path d="M8 5h13M8 12h13M8 19h13M3 5h.01M3 12h.01M3 19h.01"/></svg></span><span class="industry-toolbar-icon" aria-label="Numbered list"><svg viewBox="0 0 24 24"><path d="M9 5h12M9 12h12M9 19h12M3 3h1v5M3 11c3-2 4 1 1 3l-1 1h3M3 18h3v3H3"/></svg></span><span class="industry-toolbar-icon" aria-label="Quote"><svg viewBox="0 0 24 24"><path d="M4 4h6v9c0 5-2 7-6 7v-4c2 0 2-1 2-3H4ZM14 4h6v9c0 5-2 7-6 7v-4c2 0 2-1 2-3h-2Z"/></svg></span><span class="industry-toolbar-icon" aria-label="Add link"><svg viewBox="0 0 24 24"><path d="M10 13a5 5 0 0 0 7 0l4-4a5 5 0 0 0-7-7l-2 2M14 11a5 5 0 0 0-7 0l-4 4a5 5 0 0 0 7 7l2-2"/></svg></span><span class="industry-editor-publish">Publish</span></div>
          <div class="industry-editor-paper"><h3>What makes a great hiring brief?</h3><p data-article-typing>Great hires start with a clear brief. Before you advertise a role, think about the person who will thrive in your team.

Describe the work they’ll do, the skills that matter and what makes the opportunity worth exploring.</p></div>
          <div class="industry-editor-footer">Your ideas. Ready to share.</div>
        </div>
      </figure>
    </div>
  </section>
  <section class="section industry-case-study" id="our-work" aria-labelledby="work-heading">
    {section_wave}
    <div class="wrap industry-work-wrap">
      <div class="section-head"><h2 id="work-heading">Our Work</h2><p>See how we bring specialist sectors, searchable jobs and clear client and candidate journeys together in a recruitment website.</p></div>
      <div class="industry-work-carousel" role="region" aria-roledescription="carousel" aria-label="Our recruitment website work" data-work-carousel>
        <div class="industry-work-track" id="recruitment-work-slides" tabindex="0" aria-label="Project slides. Use the back and forward arrow buttons, or swipe to explore.">{work_cards}</div>
        <div class="industry-work-controls"><button type="button" data-work-previous aria-controls="recruitment-work-slides" aria-label="Back"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M20 12H4m6-6-6 6 6 6"/></svg></button><button type="button" data-work-next aria-controls="recruitment-work-slides" aria-label="Forward"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 12h16m-6-6 6 6-6 6"/></svg></button></div>
      </div>
    </div>
  </section>
  {pricing_section}
  <section class="section industry-related" aria-labelledby="related-heading">
    {section_wave}<div class="wrap"><div class="section-head"><h2 id="related-heading">A little more help<br>for your agency.</h2><p>Optional services you can discuss alongside your website.</p></div><div class="industry-related-grid"><a href="/logo-brand-design/"><h3>Logo &amp; brand design</h3><p>A logo, colours and fonts that work together across your website and business.</p></a><a href="/seo/"><h3>SEO</h3><p>Search-focused content and on-page improvements for your agency’s website.</p></a><a href="/work-email-setup/"><h3>Work email setup</h3><p>Professional email addresses using your agency’s own domain, with setup support.</p></a></div></div></section>
  <section class="section faq-section" aria-labelledby="faq-heading">
    {section_wave}
    <div class="wrap faq"><h2 id="faq-heading">A few things<br>you might be wondering.</h2>{faqs}</div>
  </section>
  {shared(SHARED['WORKSPACE'])}
</main>
{footer}
{floating}
</body>
</html>
'''

    return re.sub(r'https://wa\.me/447544821621\?text=[^"\s]+', lambda _: url, page)


if __name__ == '__main__':
    for industry in INDUSTRIES:
        destination = ROOT / 'industries' / industry['slug']
        destination.mkdir(parents=True, exist_ok=True)
        (destination / 'index.html').write_text('\n'.join(line.rstrip() for line in build(industry).splitlines()) + '\n', encoding='utf-8')
    other_sectors = runpy.run_path(str(ROOT / 'scripts/build-sector-pages.py'))
    extra_count = other_sectors['build_all'](INDUSTRIES[0], build)
    print(f'Built {len(INDUSTRIES) + extra_count} industry page(s).')
