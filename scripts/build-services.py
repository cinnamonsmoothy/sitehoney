"""Build the six static service pages. Run from any directory with Python 3."""
from pathlib import Path
from html import escape
from urllib.parse import quote
import re

ROOT = Path(__file__).resolve().parents[1]
ICONS = {
    'pin': '<path d="M20 10c0 6-8 11-8 11S4 16 4 10a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
    'brand': '<path d="m12 3 8 5-8 5-8-5 8-5ZM4 12l8 5 8-5M4 16l8 5 8-5"/>',
    'search': '<circle cx="10" cy="10" r="6"/><path d="m15 15 6 6M7 12l3-4 3 2"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    'bot': '<rect x="4" y="7" width="16" height="13" rx="3"/><path d="M12 3v4M9 3h6M1 12v4M23 12v4M9 16h6"/><circle cx="8" cy="12" r=".8"/><circle cx="16" cy="12" r=".8"/>',
    'pay': '<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4m5 0h3"/>',
    'check': '<path d="m5 12 4 4L19 6"/><path d="M20 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h9"/>',
    'screen': '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4M3 8h18"/>',
    'spark': '<path d="m12 2 3 7 7 3-7 3-3 7-3-7-7-3 7-3 3-7Z"/>',
    'phone': '<path d="M5 3h4l2 5-3 2a15 15 0 0 0 6 6l2-3 5 2v4a2 2 0 0 1-2 2C10 20 4 14 3 5a2 2 0 0 1 2-2Z"/>',
    'arrow': '<path d="M4 12h16m-6-6 6 6-6 6"/>',
}

def icon(name):
    return f'<svg class="icon" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'

SERVICES = [
    dict(slug='google-business-profile', name='Google Business Profile', icon='pin',
         title='Be the business<br>they find nearby.',
         intro='When someone searches for what you do, make it easy to find you, trust you and get in touch. We help get your Google Business Profile into shape.',
         cta='Get my business on the map', note='Setup, profile improvements & verification guidance.',
         description='Google Business Profile setup and improvements for local businesses. Get help with your details, services, photos and verification with SiteHoney.',
         included='A better first impression.<br>Before they even click.',
         cards=[('pin', 'The right information', 'Your business details, service area, contact information and opening hours, organised so customers know how to reach you.'), ('screen', 'A profile that feels like you', 'Services, a clear business description and your photos brought together into a useful, recognisable profile.'), ('check', 'Help getting it ready', 'Guidance through the steps Google asks for, plus a handover so you can keep your profile up to date.')],
         story_title='Turn “near me”<br>into “that’s the one.”',
         story='Your profile is often someone’s first encounter with your business. Give them the essentials at a glance, and a clear next step.',
         checks=['Consistent details across your website and profile.', 'A clear picture of the services you actually offer.', 'Easy routes to your website, phone number and location.'],
         board_tag='Your local shop window', board_title='Found. Understood.<br>Easy to contact.', board_text='We help you put the useful details in the right places, so a potential customer can make their next move.',
         board_items=['Who you are', 'What you do', 'Where you work', 'How to get in touch'],
         steps=[('Tell us about your business', 'Share your services, location or service area, and any existing profile. We work out what needs setting up or improving.'), ('We put the profile together', 'We organise the information and assets, and guide you through any verification Google requires from you.'), ('Ready for your local customers', 'We review the details together and show you how to update hours, photos and business information.')],
         scope='Google controls eligibility, verification and when changes appear. We’ll explain what needs your involvement before starting.',
         faqs=[('Can you improve an existing profile?', 'Yes. We can review what is there already and help tidy up the information, services and presentation.'), ('Do I need a shop or office?', 'Tell us how and where you work. We can help assess the right setup for your business, including whether a service-area profile is appropriate.'), ('Can you guarantee I’ll appear first?', 'No. Search placement is decided by Google. Our work focuses on a complete, accurate and useful profile.'), ('Who controls the profile?', 'Your business should retain ownership. We’ll agree the access we need to help with setup and changes.')],
         final='Let’s put your<br>business on the map.'),
    dict(slug='logo-brand-design', name='Logo & Brand Design', icon='brand',
         title='Look the part.<br>Everywhere.',
         intro='A logo people recognise. Colours that feel like you. A consistent look for your website, socials and the everyday things your business puts out into the world.',
         cta='Let’s shape my brand', note='A clear visual identity, made for your business.',
         description='Logo and brand design for small businesses. Create a distinctive logo, colour palette and practical visual identity with SiteHoney.',
         included='Small details.<br>A recognisable business.',
         cards=[('brand', 'Your own visual identity', 'A logo direction built around your business, your audience and the impression you want to make.'), ('spark', 'Colours & typography', 'A coordinated palette and font choices that work together across your website and business materials.'), ('screen', 'Ready for the real world', 'Agreed logo variations, useful file formats and a simple guide so you know what to use and where.')],
         story_title='One business.<br>One consistent look.', story='Your Instagram, website and business card should feel like they belong together. We give you a practical starting point for everything that follows.',
         checks=['A logo that works large and small.', 'A palette with enough contrast to stay readable.', 'Simple guidance you can actually use.'],
         board_tag='The brand, all together', board_title='Less guesswork.<br>More recognition.', board_text='No more picking a different font every time you make a post. Your core visual choices, gathered in one place.',
         board_items=['Primary logo', 'Colour palette', 'Type choices', 'Usage notes'],
         steps=[('Find your direction', 'Tell us what you do, who you serve and the styles you like. We agree the brief and the deliverables.'), ('See it take shape', 'We develop the agreed design direction and work through the included feedback rounds with you.'), ('Make it yours', 'Receive the agreed files and brand guidance, ready to use across your business.')],
         scope='We agree the design scope, file formats and revision rounds before work begins. Any font or asset licensing costs are explained upfront.',
         faqs=[('Can you refresh my current logo?', 'Yes. Share what you have and what feels wrong. We can discuss a focused refresh or a new direction.'), ('Will I get files I can use elsewhere?', 'Yes. We agree the formats you need at the start, including versions for web use and any print requirements.'), ('Can you match my new website?', 'Absolutely. The logo, colours and type can be developed together with your SiteHoney website.'), ('What if I’m not sure what I want?', 'That is what the brief is for. Examples you like, your customers and the personality of your business give us a starting point.')],
         final='Make your business<br>look like your business.'),
    dict(slug='seo', name='SEO', icon='search',
         title='Good business.<br>Easier to find.',
         intro='Help the right people discover what you do. We improve the content, structure and search basics that give your website a stronger foundation.',
         cta='Let’s talk about my SEO', note='Clear priorities. Useful improvements. Plain English.',
         description='Practical SEO support for small business websites. Improve your pages, content and search foundations with SiteHoney.',
         included='Give your website<br>a stronger starting point.',
         cards=[('search', 'Pages with a purpose', 'Match your services and pages to the things potential customers are looking for, using clear and helpful language.'), ('screen', 'The on-page essentials', 'Review titles, descriptions, headings and internal links so your pages are easier to understand and navigate.'), ('check', 'A practical action plan', 'Identify useful improvements and agree what to tackle first, with explanations you can follow.')],
         story_title='Less mystery.<br>More useful work.', story='SEO should start with understanding your customers and making your website genuinely useful to them. We focus on the changes that make sense for your business.',
         checks=['Clear service pages that answer real questions.', 'Search snippets that describe the page properly.', 'A sensible structure for visitors and search engines.'],
         board_tag='Built on good foundations', board_title='Help people find you.<br>Help them choose you.', board_text='Getting a visitor to your site is only part of the job. We look at whether the page gives them a useful answer and a clear next step.',
         board_items=['Search intent', 'Useful content', 'Clear page structure', 'Relevant next steps'],
         steps=[('Understand the starting point', 'We look at your website, services and the customers you want to reach. Share any existing search data if available.'), ('Agree the priorities', 'We explain the opportunities and put together a focused scope of content and on-page improvements.'), ('Make the changes', 'We implement the agreed work and explain what changed, with recommendations for what to do next.')],
         scope='SEO is gradual. Rankings, traffic and enquiries depend on many factors, so we do not promise a particular position or an overnight result.',
         faqs=[('Will you get me to number one?', 'We do not guarantee rankings. We focus on useful content and sound website fundamentals, with a clear scope of work.'), ('Is this ongoing or a one-off?', 'We can discuss a focused set of improvements or ongoing help, depending on your website and goals.'), ('Can you work on my existing website?', 'Usually, yes. We’ll first check the platform, access and what changes are practical.'), ('Is this the same as Google Business Profile?', 'They work together but are different services. Website SEO focuses on your pages; Google Business Profile helps present your business in local search and Maps.')],
         final='Let’s help the right<br>people find you.'),
    dict(slug='work-email-setup', name='Work Email Setup', icon='mail',
         title='Your email.<br>Our headache.',
         intro='hello@yourbusiness.co.uk looks simple. Setting it up? That’s where the DNS tabs, SPF, DKIM and DMARC come in. Let us handle the setup while you get on with your business.',
         cta='Take email off my to-do list', note='Done-for-you setup. Your domain. Your inbox.',
         description='Done-for-you work email setup with SiteHoney. Get a professional email address and help with mailboxes, DNS, SPF, DKIM and DMARC.',
         included='A professional inbox.<br>Without the technical detour.',
         cards=[('mail', 'Your name. Your domain.', 'Mailboxes and agreed aliases using your business domain, set up with the email provider we choose together.'), ('check', 'The behind-the-scenes setup', 'We handle the required mail and authentication records, including SPF, DKIM and DMARC where supported by your provider.'), ('screen', 'Ready to send & receive', 'Sending and receiving checks, sign-in guidance and help connecting your agreed devices or email apps.')],
         story_title='Spend your evening<br>in DNS settings?<br>Or leave it with us.',
         story='You could spend hours working through tutorials, comparing records and wondering whether that last change was right. Or send us a brief and let us take the setup off your hands.',
         checks=['We work out which records your setup needs.', 'We configure and check the agreed email setup.', 'You get clear handover notes, without the jargon.'],
         board_tag='Done for you', board_title='A better use<br>of your evening.', board_text='You tell us the addresses you need. We deal with the technical setup.',
         board_items=[],
         steps=[('Tell us what you need', 'Share your domain, preferred email provider and the addresses you want. We confirm the plan and the access needed.'), ('We handle the fiddly bits', 'We set up the mailboxes and required DNS records, checking existing services before making changes.'), ('Open your new inbox', 'We check sending and receiving, help with the agreed devices and give you a straightforward handover.')],
         scope='Email provider subscriptions are separate. Existing mailbox migration, extra devices and complex setups are scoped before work starts. DNS changes can take time to take effect.',
         faqs=[('What are SPF, DKIM and DMARC?', 'They are email authentication settings that help receiving services check messages sent using your domain. We handle the setup appropriate to your provider and explain what has been configured.'), ('Do I need to buy a domain first?', 'You will need a domain you control. If you don’t have one yet, we can help you work out what to register before email setup.'), ('Can I keep my old emails?', 'Tell us where your current email lives and how much needs moving. Mailbox migration can be discussed and scoped separately before any changes.'), ('Does setup guarantee my emails avoid spam?', 'No service can guarantee that. Authentication is one part of email delivery; content, reputation and recipients’ mail systems also play a role.'), ('Do I pay for the email account separately?', 'Yes. Your chosen provider’s subscription or licence costs are separate from our setup service. We explain that before you commit.')],
         final='A proper email address.<br>One less job for you.'),
    dict(slug='ai-chatbots', name='AI Chatbots', icon='bot',
         title='A helpful hello.<br>Even after hours.',
         intro='Give visitors a place to ask the everyday questions. A website chatbot built around your business information, with a clear route to you when a conversation needs a person.',
         cta='Let’s plan my chatbot', note='Useful answers. Clear boundaries. A human next step.',
         description='AI chatbot setup for small business websites. Help visitors find answers, understand your services and get in touch with SiteHoney.',
         included='Helpful conversations.<br>Built around your business.',
         cards=[('bot', 'Answers from your information', 'Build a useful starting point from your services, opening hours, common questions and approved business content.'), ('brand', 'A welcome that fits', 'A chat widget with your colours and a tone that feels at home on your website.'), ('phone', 'A route to a real person', 'Give visitors a clear way to contact you when they need advice, a quote or help beyond the bot’s scope.')],
         story_title='Answer the usual.<br>Make room for<br>the important.', story='“What do you offer?” “Where do you work?” “How do I get a quote?” Help people with the basics, then point them towards a useful next step.',
         checks=['Agree what the chatbot should and should not answer.', 'Test realistic questions before putting it live.', 'Make it clear when visitors are talking to AI.'],
         board_tag='Helpful by design', board_title='Know the answer.<br>Or know when to ask.', board_text='We plan for uncertain answers too. The bot should direct visitors to you when it cannot help confidently.',
         board_items=['Approved content', 'Useful questions', 'Clear handover', 'Room to improve'],
         steps=[('Pick the right job for the bot', 'We agree the questions it should handle, the information it can use and how visitors should reach you.'), ('Build & try it out', 'We configure the widget and content, then work through example conversations and edge cases with you.'), ('Launch with a clear handover', 'Add it to your website and learn how to maintain the information and review the experience.')],
         scope='Platform fees and usage charges depend on the chosen service. AI can make mistakes, so we agree suitable boundaries and a human contact route.',
         faqs=[('Can it answer every question?', 'No. We define a useful scope and test likely questions. Visitors should have a clear route to a person when the answer is unclear or outside that scope.'), ('Will it sound like my business?', 'We can shape the greeting, tone and approved information around your business, then review example conversations together.'), ('Can it capture enquiries?', 'We can discuss an enquiry flow and where those messages should go. Any forms, integrations and information collection are agreed as part of the scope.'), ('What happens when my services change?', 'The chatbot’s source information needs updating. We show you the agreed process or discuss ongoing support.')],
         final='Give your visitors<br>a helpful place to start.'),
    dict(slug='payment-integration', name='Shopify Store', icon='pay',
         description='Get a Shopify store built and set up for your business by SiteHoney. Start selling your products online.',
         scope='Shopify subscription, payment processing and any paid apps or themes are charged separately. We agree the number of products and the work included before we start.',
         faqs=[('Do I need a Shopify account?', 'We can help you get started with one. Your store belongs to you, and you keep control of your account.'), ('Can you add my products?', 'Yes. Send us your product details, prices and photos. We’ll agree how many products to add before we start.'), ('Can I update the store myself?', 'Yes. We’ll show you how to update products, prices and other details in Shopify.'), ('Does the price include Shopify fees?', 'Shopify’s subscription, payment processing and any paid apps or themes are separate from our store setup fee.')]),
]

# These pages share the landing page's actual components and styles.
LANDING = (ROOT / 'index.html').read_text(encoding='utf-8')
LANDING_CSS = re.search(r'<style>(.*?)</style>', LANDING, re.S).group(1)
BEE = re.search(r'<svg width="0".*?</symbol></svg>', LANDING, re.S).group(0)
HEADER = re.search(r'<nav class="nav".*?</nav>', LANDING, re.S).group(0)
DRIPS = ''.join(re.findall(r'<svg class="hero-honey-drip[^\"]*".*?</svg>', LANDING, re.S))
FOOTER = '<site-footer></site-footer>\n<script src="/assets/footer.js?v=generic-sector-cta"></script>'
PROCESS = re.search(r'<section class="process-section".*?</section>', LANDING, re.S).group(0)
WORKSPACE = re.search(r'<div class="workspace-interlude">.*?(?=</main>)', LANDING, re.S).group(0)
FAQ_WAVE = re.search(r'<svg class="faq-wave".*?</svg>', LANDING, re.S).group(0)

COPY = {
    'google-business-profile': ('Google Business<br>Profile setup.', 'Help local customers find you on Google. We set up your business profile with the details they need to call, visit or get in touch.', 'Get my profile sorted', 'Your next customer could be searching nearby.', 'Give them the right information when they find you. We organise your profile so your services, opening hours and contact details are easy to find.', 'Everything your profile needs.<br>All in one place.'),
    'logo-brand-design': ('Logo & brand<br>design.', 'A logo, colours and fonts that feel like your business. Designed together, ready to use on your website and everywhere else.', 'Let’s design my brand', 'Make your business look the part.', 'Your website, social pages and business cards should look like they belong together. We give you a clear visual identity you can use across them all.', 'Your brand essentials.<br>All in one place.'),
    'seo': ('SEO for your<br>business website.', 'Help people find your website when they search for what you do. We sort the content and on-page SEO basics, then explain what we’ve changed.', 'Let’s improve my SEO', 'A good website deserves to be found.', 'We look at what your customers search for and how well your pages answer their questions. Then we work through the improvements that make sense for your business.', 'The SEO essentials.<br>Taken care of.'),
    'work-email-setup': ('Work email.<br>Set up for you.', 'Get hello@yourbusiness.co.uk without figuring out the setup yourself. We create your business email and help you get it working on your devices.', 'Set up my work email', 'Your business email. Without the headache.', 'You could spend hours figuring out mailboxes, DNS, SPF, DKIM and DMARC. Or let us handle the setup, run the checks and help you open your new inbox.', 'Everything your work email needs.<br>We’ll handle it.'),
    'ai-chatbots': ('AI chatbots<br>for your website.', 'Help website visitors get answers, find the right service and contact your team. We set up a chatbot using your business information.', 'Let’s build my chatbot', 'Answer the questions your customers keep asking.', 'Give visitors a simple way to ask about your services, opening hours and how to get a quote. When they need a person, the chatbot points them to you.', 'A useful website chatbot.<br>Set up around you.'),
    'payment-integration': ('Start selling<br>with Shopify.', 'You have something to sell. We’ll build and set up your Shopify store so customers can find your products, place an order and pay online.', 'Build my Shopify store', 'Your products deserve a place to sell.', 'Send us your products and tell us about your business. We’ll turn them into a Shopify store that looks the part and makes buying easy.', 'Your Shopify store.<br>Done for you.'),
}


SERVICE_DETAILS = {
    'google-business-profile': dict(
        cards=[('pin','Your business details','Your location or service area, hours and contact details, set up so local customers can find you.'),('brand','Photos & services','Your photos, service list and business description brought together on your profile.'),('check','Verification help','Guidance through Google’s verification steps, followed by a check of your finished profile.')],
        steps=[('Send us your business details','Tell us what you do, where you work and how customers can contact you.'),('We set up your profile','We add your details and photos, then guide you through verification.'),('Your profile is ready','We check it with you and show you how to keep it up to date.')]),
    'logo-brand-design': dict(
        cards=[('brand','Your logo','A logo designed around your business, with the agreed variations for different uses.'),('spark','Colours & fonts','A matching palette and font choices for your website, socials and business materials.'),('screen','Files ready to use','Your agreed logo files and a simple guide showing how to use your new identity.')],
        steps=[('Tell us about your business','Send your name, what you do and a few examples of styles you like.'),('We design your brand','We create your logo, colours and fonts, then work through your feedback.'),('You get your brand files','We send your agreed logo files and a simple brand guide.')]),
    'seo': dict(
        cards=[('search','Search-focused pages','Your services matched to relevant searches, with content that answers your customers’ questions.'),('screen','On-page SEO','Page titles, descriptions, headings and internal links reviewed and improved.'),('check','Technical checks','Checks for indexing, broken links and agreed issues that could make your website harder to find.')],
        steps=[('Send us your website','Tell us which services and customers you want your website to reach.'),('We improve your pages','We agree the work, then update the content and SEO settings.'),('You get the updated website','We show you what changed and give you clear next steps.')]),
    'work-email-setup': dict(
        cards=[('mail','Your business mailboxes','Professional addresses and agreed aliases using your own domain.'),('check','Domain authentication','The mail records and SPF, DKIM and DMARC setup your chosen provider needs.'),('screen','Help getting connected','Sending and receiving checks, plus help signing in on your agreed devices.')],
        steps=[('Tell us the addresses you need','Send your domain name and the email addresses you want to use.'),('We set up your email','We create your mailboxes and configure the required domain records.'),('You open your new inbox','We check sending and receiving and help you sign in on your devices.')]),
    'ai-chatbots': dict(
        cards=[('bot','Your business answers','A chatbot set up with your services, opening hours and common questions.'),('screen','Chat on your website','A chat widget styled for your website and checked on desktop and mobile.'),('phone','A route to your team','A clear way for visitors to contact a person or send an enquiry when they need more help.')],
        steps=[('Send us your services & FAQs','Tell us what customers ask and how they should contact your team.'),('We build and test your chatbot','We add your information and test the questions it needs to handle.'),('It goes live on your website','We install the chatbot and show you how to update its information.')]),
    'payment-integration': dict(
        cards=[('screen','Your store design','A Shopify storefront designed around your business and easy to use on mobile.'),('brand','Your products','Your agreed products, photos, descriptions and prices added to your store.'),('pay','Checkout & payments','Your checkout, payment and shipping settings set up and checked before launch.')],
        steps=[('We chat.','Tell us what you want to sell. We agree the plan and price.'),('We build your store.','We design your store, add your products and set up payments.'),('You start selling. $$$','Your store goes live. Customers can order and pay you online.')]),
}

def bee(class_name):
    return f'<svg class="{class_name}" viewBox="0 0 96 78" aria-hidden="true"><use href="#bee"/></svg>'

def logo_gallery():
    logos = [('averon', 'Averon'), ('brewbird', 'Brewbird'), ('northline', 'Northline'),
             ('typeface', 'Typeface'), ('moonlight', 'Moonlight'), ('nori', 'Nori'),
             ('paperfox', 'Paperfox Stationery'), ('oddball', 'Oddball'),
             ('terracotta', 'Terracotta abstract mark')]
    tiles = ''.join(f'<div class="logo-tile"><img src="../assets/hero-logos/web/{file}.jpg" alt="{name} logo" width="600" height="600" decoding="async"></div>' for file, name in logos)
    return f'<div class="logo-gallery" role="group" aria-label="Logo designs"><div class="logo-collage">{tiles}</div></div>'


def mockup(slug):
    if slug == 'google-business-profile':
        return '''<div class="local-profile art-panel"><div class="local-map"><span class="map-road one"></span><span class="map-road two"></span><span class="map-pin"></span></div><div class="local-details"><strong>Bloom &amp; Stem</strong><p>Florist · Your neighbourhood</p><div class="local-actions"><span>Call</span><span>Directions</span><span>Website</span></div></div></div>'''
    if slug == 'logo-brand-design':
        return logo_gallery()
    if slug == 'seo':
        return '''<div class="search-visual art-panel"><div class="search-input"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10" cy="10" r="6"/><path d="m15 15 6 6"/></svg><span class="search-query" aria-label="Florist near me"><span class="search-character search-character-0" aria-hidden="true">F</span><span class="search-character search-character-1" aria-hidden="true">l</span><span class="search-character search-character-2" aria-hidden="true">o</span><span class="search-character search-character-3" aria-hidden="true">r</span><span class="search-character search-character-4" aria-hidden="true">i</span><span class="search-character search-character-5" aria-hidden="true">s</span><span class="search-character search-character-6" aria-hidden="true">t</span><span class="search-character search-character-7" aria-hidden="true"> </span><span class="search-character search-character-8" aria-hidden="true">n</span><span class="search-character search-character-9" aria-hidden="true">e</span><span class="search-character search-character-10" aria-hidden="true">a</span><span class="search-character search-character-11" aria-hidden="true">r</span><span class="search-character search-character-12" aria-hidden="true"> </span><span class="search-character search-character-13" aria-hidden="true">m</span><span class="search-character search-character-14" aria-hidden="true">e</span></span></div><div class="search-result"><span class="result-address">yourbusiness.co.uk</span><strong>Flowers for every occasion.</strong><p>Fresh flowers, hand-tied with care.<br>Discover your local florist.</p></div></div>'''
    if slug == 'work-email-setup':
        return '''<div class="email-visual"><svg class="email-envelope email-envelope-back" viewBox="0 0 440 360" aria-hidden="true"><path d="M12 155 201 22q19-14 38 0L428 155v177q0 16-20 16H32q-20 0-20-16Z" fill="#f58acb" stroke="#000" stroke-width="3" stroke-linejoin="round"/></svg><div class="email-letter"><span class="email-tick">✓</span><strong>hello@yourbusiness.co.uk</strong><p>Your work email is ready.</p></div><svg class="email-envelope email-envelope-front" viewBox="0 0 440 360" aria-hidden="true"><path d="M12 155 198 259q22 14 44 0L428 155v173q0 20-20 20H32q-20 0-20-20Z" fill="#fff9ef" stroke="#000" stroke-width="3" stroke-linejoin="round"/><path d="M18 340 156 235M422 340 284 235" fill="none" stroke="#000" stroke-width="3"/></svg></div>'''
    if slug == 'ai-chatbots':
        return '''<div class="chat-visual art-panel"><div class="chat-bar"><span class="chat-avatar"></span><strong>Your business</strong></div><div class="chat-viewport"><div class="chat-track"><div class="chat-question">Do you work with small gardens?</div><div class="chat-answer">Yes, we do. Tell us about your space and our team can help.</div></div></div></div>'''
    notices = ''.join(f'<div class="payment-notice is-visible{" is-lilac" if i % 2 else ""}"><span><svg viewBox="0 0 32 32"><path d="m7 16 6 6L25 9"/></svg></span><div><strong>Payment received</strong><small>&pound;{amount}</small></div></div>' for i, amount in enumerate(['48.00','125.00','72.50','210.00','36.00']))
    return f'''<svg class="payment-scene" viewBox="110 145 810 1260" aria-hidden="true">
      <defs><clipPath id="payment-screen-mask"><rect x="322" y="207" width="431" height="809" rx="62"/></clipPath></defs>
      <image href="../assets/illustrations/stripe-payment-phone.png" x="0" y="0" width="1086" height="1448"/>
      <foreignObject x="322" y="207" width="431" height="809" clip-path="url(#payment-screen-mask)">
        <div xmlns="http://www.w3.org/1999/xhtml" class="payment-screen"><div class="payment-feed-viewport"><div class="payment-notices">{notices}</div></div></div>
      </foreignObject>
    </svg>'''


def localise(markup):
    markup = markup.replace('src="assets/', 'src="../assets/')
    markup = markup.replace('srcset="assets/', 'srcset="../assets/').replace(', assets/', ', ../assets/')
    markup = markup.replace('href="#home"', 'href="/"')
    markup = markup.replace('href="#pricing"', 'href="/#pricing"')
    for service in SERVICES:
        markup = markup.replace(f'href="{service["slug"]}/index.html"', f'href="/{service["slug"]}/"')
    return markup

def style_shopify(page, contact_url):
    """Keep the Shopify hero and reuse the homepage's editorial components."""
    page = page.replace('class="service-page service-payment-integration"', 'class="service-page service-payment-integration shopify-page"')
    page = page.replace('<link rel="stylesheet" href="../assets/services.css">', '<link rel="stylesheet" href="../assets/services.css"><link rel="stylesheet" href="../assets/home-editorial.css?v=homepage-feature-wave"><link rel="stylesheet" href="../assets/shopify-colors.css">')
    page = page.replace('You start selling. $$$</h3>', 'You start selling. <span class="shopify-money" aria-hidden="true">$$$</span></h3>')
    intro = '''<section class="section intro-section" id="first-impression" aria-labelledby="shopify-start-heading">
  <div class="wrap shopify-editorial-row shopify-intro">
    <div class="shopify-editorial-copy reveal">
      <h2 id="shopify-start-heading">Make your first<br>sale online.</h2>
      <p>Give people somewhere to buy what you sell. Start with a few products, share your store, and build from there. We&rsquo;ll handle the Shopify setup so you can focus on finding your first customers.</p>
      <a class="pill shopify-section-cta" href="#how">Start selling</a>
    </div>
    <figure class="shopify-spot-art shopify-spot-art--cafe reveal">
      <div class="shopify-spot-frame"><img src="../assets/illustrations/neobrutalist-people/shopify-cafe-duo.webp" width="1774" height="887" alt="SiteHoney bees planning their next idea together over coffee." loading="lazy" decoding="async"></div>
    </figure>
  </div>
</section>'''
    page = re.sub(r'<section class="section intro-section".*?</section>', lambda _: intro, page, count=1, flags=re.S)
    lifestyle = f'''<section class="section shopify-lifestyle" aria-labelledby="shopify-life-heading">
  <div class="wrap shopify-editorial-row">
    <figure class="shopify-spot-art shopify-spot-art--commuter reveal">
      <div class="shopify-spot-frame"><img src="../assets/illustrations/neobrutalist-people/shopify-commuter.webp" width="1536" height="1024" alt="A solo SiteHoney bee checking their phone while commuting on a pink train." loading="lazy" decoding="async"></div>
      <svg class="workspace-speech shopify-sale-bubble" viewBox="0 0 300 160" role="img" aria-label="Another sale!">
        <path d="M51 3 H252 C278 3 294 17 294 39 C294 62 279 76 253 76 H135 L60 153 L85 76 C21 76 5 62 5 40 C5 17 22 3 51 3 Z"/>
        <text x="151" y="47" text-anchor="middle">Another sale!</text>
      </svg>
    </figure>
    <div class="shopify-editorial-copy reveal">
      <h2 id="shopify-life-heading">Out and about.<br>Open for business.</h2>
      <p>On the train, on your lunch break, or doing your own thing. Customers can browse and order from your store, while you keep an eye on things from your phone.</p>
      <p class="shopify-small-note">You make the products. We&rsquo;ll make the shop.</p>
      <a class="pill shopify-section-cta" href="{escape(contact_url, quote=True)}" target="_blank" rel="noopener noreferrer">Build my Shopify store</a>
    </div>
  </div>
</section>'''
    page = page.replace('<section class="section"><div class="wrap faq">', lifestyle + '\n<section class="section shopify-faq faq-section">' + FAQ_WAVE + '<div class="wrap faq">')
    page = page.replace('</main>', localise(WORKSPACE) + '</main>')
    return page

SERVICE_ART = {
    'google-business-profile': ('29-city-walk', 'Two bee characters walking past neighbourhood shops.'),
    'logo-brand-design': ('17-colour-swatches', 'A bee designer comparing colour swatches in the studio.'),
    'seo': ('38-analytics-climb', 'A bee character climbing chart-shaped steps.'),
    'work-email-setup': ('39-paper-plane-launch', 'A bee character sending a paper plane carrying a web page.'),
    'ai-chatbots': ('19-sharing-screen', 'Two bee characters working through a question together at a computer.'),
}


def style_service(page, slug):
    """Apply the reference pages' art direction without expanding the sales copy."""
    artwork, alt = SERVICE_ART[slug]
    page = page.replace(f'class="service-page service-{slug}"', f'class="service-page service-{slug} editorial-service"')
    page = page.replace('<link rel="stylesheet" href="../assets/services.css">', '<link rel="stylesheet" href="../assets/services.css"><link rel="stylesheet" href="../assets/home-editorial.css?v=homepage-feature-wave"><link rel="stylesheet" href="../assets/service-editorial.css">')
    page = page.replace('content="#ffd23f"', 'content="#ffc901"')
    # The hero contour is inline; the process contours use the shared palette.
    page = page.replace('fill="#ffd23f"', 'fill="#ffc901"')
    if slug == 'work-email-setup':
        page = page.replace('fill="#fff3c5"', 'fill="#f58acb"')
    if slug == 'logo-brand-design':
        page = page.replace('<div class="service-art" role="img" aria-label="Logo &amp; Brand Design example">', '<div class="service-art service-logo-gallery">')
    art = f'''<figure class="service-portrait"><img src="../assets/illustrations/service-scenes/{artwork}.jpg" width="1000" height="750" alt="{escape(alt, quote=True)}" loading="lazy" decoding="async"></figure>'''
    page = page.replace('<div class="wrap intro"><div class="reveal">', '<div class="wrap service-editorial-row"><div class="service-editorial-copy reveal">', 1)
    page = page.replace('</div></div>' + bee('outline-bee') + '</section>', '</div>' + art + '</div></section>', 1)
    page = page.replace('<section class="section"><div class="wrap faq">', '<section class="section faq-section">' + FAQ_WAVE + '<div class="wrap faq">')
    # Keep the same closing workspace scene and speech bubbles as the references.
    page = page.replace('</main>', localise(WORKSPACE) + '</main>')
    return page


def build(s):
    slug = s['slug']
    title, intro, button, intro_title, intro_copy, features_title = COPY[slug]
    url = 'https://wa.me/447544821621?text=' + quote(f"Hi SiteHoney, I'd like help with {s['name']}. Can we have a quick chat?")
    def cta(label, classes='pill'):
        return f'<a class="{classes}" href="{url}" target="_blank" rel="noopener noreferrer">{escape(label)}</a>'
    cards = ''.join(f'<div class="feature reveal"><div class="symbol" aria-hidden="true">{icon(symbol)}</div><h3>{escape(heading)}</h3><p>{escape(text)}</p></div>' for symbol, heading, text in SERVICE_DETAILS[slug]['cards'])
    steps = ''.join(f'<div class="process-step" data-process-step="{i}"><div class="process-number" aria-hidden="true">{i+1}</div><div class="process-step-copy"><h3>{escape(heading)}</h3><p>{escape(text)}</p></div></div>' for i,(heading,text) in enumerate(SERVICE_DETAILS[slug]['steps']))
    process = PROCESS
    process = re.sub(r'<div class="process-heading">.*?</div>', '', process, count=1, flags=re.S)
    process = process.replace('aria-labelledby="process-heading"', 'aria-label="How it works"')
    start = process.index('        <div class="process-step"')
    end = process.index('        <svg class="timeline-flight"', start)
    process = process[:start] + steps + '\n' + process[end:]
    process = process.replace('Our four-step website process', 'Our three-step service process')
    footer = FOOTER
    faq = ''.join(f'<details name="sitehoney-faq"><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q,a in s['faqs'])
    page_bee = BEE.replace('#ffd23f', '#ffc901') if slug == 'payment-integration' else BEE
    page_drips = DRIPS.replace('#ffd23f', '#ffc901') if slug == 'payment-integration' else DRIPS
    theme_color = '#ffc901' if slug == 'payment-integration' else '#ffd23f'
    display_font = ''
    email_comparison = ''
    if slug == 'work-email-setup':
        email_comparison = '<div class="email-comparison"><div><h3>Do it yourself</h3><p>Choose a provider. Create mailboxes. Work out DNS records. Follow tutorials. Check it all works.</p></div><div><h3>Leave it with us</h3><p>Tell us the addresses you need. We set them up, check sending and receiving, and help you sign in.</p></div></div>'
    page = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="{theme_color}">
<title>{escape(s['name'])} | SiteHoney</title><meta name="description" content="{escape(s['description'],quote=True)}"><link rel="canonical" href="https://sitehoney.co.uk/{slug}/">
<link rel="icon" href="../assets/logo/sitehoney-square.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="../assets/logo/sitehoney-square.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
{display_font}
<link rel="stylesheet" href="../assets/landing-system.css"><link rel="stylesheet" href="../assets/services.css"><script src="../assets/clean-urls.js" defer></script><script src="../assets/services.js" defer></script><script src="../assets/service-process.js?v=bee-visible-until-exit" defer></script><link rel="stylesheet" href="/assets/footer.css?v=sector-cta-divider"><link rel="stylesheet" href="../assets/navigation.css?v=touch-header-motion-final"><script src="../assets/navigation.js?v=yellow-edge-all-screens" defer></script><link rel="stylesheet" href="../assets/vendor/lenis.css"><script src="../assets/vendor/lenis.min.js" defer></script><script src="../assets/smooth-scroll.js?v=gentler-glide" defer></script></head>
<body class="service-page service-{slug}"><a class="skip-link" href="#site-main">Skip to content</a>{page_bee}{localise(HEADER)}
<header class="hero service-hero" id="home"><div class="wrap hero-inner"><div class="hero-copy"><h1>{''.join(f'<span class="service-title-line">{line}</span>' for line in title.split('<br>'))}</h1><p class="hero-desc">{escape(intro)}</p><div class="hero-actions">{cta(button,'pill hero-cta')}</div></div><div class="service-art" role="img" aria-label="{escape(s['name'])} example">{mockup(slug)}</div></div>{page_drips}</header>
<main id="site-main"><section class="section intro-section" id="first-impression"><div class="wrap intro"><div class="reveal"><h2>{intro_title}</h2><p>{escape(intro_copy)}</p>{email_comparison}</div></div>{bee('outline-bee')}</section>
{process}
<section class="section" id="included"><div class="wrap"><div class="section-head reveal"><h2>{features_title}</h2></div><div class="features">{cards}</div><p class="service-scope">{escape(s['scope'])}</p></div></section>
<section class="section"><div class="wrap faq"><h2>Frequently Asked Questions</h2>{faq}</div></section></main>{footer}</body></html>'''
    return style_shopify(page, url) if slug == 'payment-integration' else style_service(page, slug)

if __name__ == '__main__':
    (ROOT / 'assets' / 'landing-system.css').write_text('/* Generated from index.html by scripts/build-services.py. */\n' + LANDING_CSS, encoding='utf-8')
    process_js = LANDING.split("const processSection=document.getElementById('how');",1)[1].split('</script>',1)[0]
    process_js = "const processSection=document.getElementById('how');" + process_js
    process_js = process_js.replace('const thresholds=[.055,.275,.50,.735];', 'const thresholds=[.055,.36,.67];')
    contours = LANDING.split('// Reuse each fill\'s exact curve',1)[1].split('</script>',1)[0]
    contours = '// Reuse each fill\'s exact curve' + contours
    (ROOT / 'assets' / 'service-process.js').write_text("(() => {\nconst reduceMotion=matchMedia('(prefers-reduced-motion:reduce)').matches;\nconst clamp=(v,a,b)=>Math.max(a,Math.min(b,v));\n" + process_js + '\n' + contours + '\n})();\n', encoding='utf-8')
    for service in SERVICES:
        folder = ROOT / service['slug']
        folder.mkdir(exist_ok=True)
        (folder / 'index.html').write_text(build(service) + '\n', encoding='utf-8')
    import runpy
    runpy.run_path(str(ROOT / "scripts/build-service-card-art.py"))["build"]()
    print(f"Built {len(SERVICES)} service pages using landing-page components.")

