// The single footer implementation for every existing and future SiteHoney page.
(() => {
  if (customElements.get('site-footer')) return;
  const services = [
    ['/', 'Website Design'],
    ['/google-business-profile/', 'Google Business Profile'],
    ['/logo-brand-design/', 'Logo & Brand Design'],
    ['/seo/', 'SEO'],
    ['/work-email-setup/', 'Work Email Setup'],
    ['/ai-chatbots/', 'AI Chatbots'],
    ['/payment-integration/', 'Shopify Store']
  ];
  const sectors = [
    ['recruitment-agencies', 'Recruitment Agencies', 'recruitment'],
    ['trades-construction', 'Trades & Construction', 'trades'],
    ['beauty-wellness', 'Beauty & Wellness', 'beauty & wellness'],
    ['healthcare-care', 'Healthcare & Care', 'healthcare & care'],
    ['property-estate-agents', 'Property & Estate Agents', 'property'],
    ['food-hospitality', 'Food & Hospitality', 'food & hospitality'],
    ['accountants-bookkeepers', 'Accountants & Bookkeepers', 'accountancy'],
    ['cleaning-companies', 'Cleaning Companies', 'cleaning'],
    ['solicitors-law-firms', 'Solicitors & Law Firms', 'legal services'],
    ['security-companies', 'Security Companies', 'security'],
    ['transport-logistics', 'Transport & Logistics', 'transport & logistics'],
    ['consultants-professionals', 'Consultants & Professionals', 'consultancy'],
    ['garages-mechanics', 'Garages & Mechanics', 'mechanic'],
    ['news-media', 'News & Media', 'news and media']
  ].sort((a, b) => a[1].localeCompare(b[1], 'en-GB'));
  const escape = text => text.replaceAll('&', '&amp;').replaceAll('"', '&quot;').replaceAll('<', '&lt;');
  const path = location.pathname.replace(/index\.html$/, '').replace(/\/?$/, '/');
  const sector = sectors.find(([slug]) => path === `/industries/${slug}/`);
  const service = services.find(([href]) => href === path && href !== '/');
  const homepageMessage = "Hi SiteHoney, I'm interested in getting a website built for my business. Can we have a quick 5-minute call to discuss it?";
  const message = path === '/our-work/'
    ? "Hi SiteHoney, I've been looking at your work and would like a website for my business. Can we have a quick chat?"
    : sector
    ? homepageMessage.replace('a website', `a ${sector[2]} website`)
    : service
      ? `Hi SiteHoney, I'm interested in ${service[1]}. Can we have a quick chat?`
      : homepageMessage;
  const whatsapp = 'https://wa.me/447544821621?text=' + encodeURIComponent(message);

  // Page-specific CTA copy lives here alongside the shared footer implementation.
  const serviceCtas = {
    '/google-business-profile/': 'Let’s set up your<br>Google Business Profile.',
    '/logo-brand-design/': 'Let’s design<br>your logo and brand.',
    '/seo/': 'Let’s improve<br>your website’s SEO.',
    '/work-email-setup/': 'Let’s set up<br>your work email.',
    '/ai-chatbots/': 'Let’s build<br>your AI chatbot.',
    '/payment-integration/': 'Let’s build<br>your Shopify store.'
  };
  const ctaCopy = sector ? {
    title: '5 minute phone call.<br>Website live tomorrow.',
    description: "It's that simple. What are you waiting for?",
    button: `Let’s talk about your ${sector[0] === 'recruitment-agencies' ? 'agency' : 'business'}`
  } : service ? {
    title: serviceCtas[path],
    description: 'Tell us what you need. We’ll explain the next steps and give you a quote.',
    button: path === '/payment-integration/' ? 'Start selling products online today' : 'Let’s have a quick chat'
  } : {
    title: '5 minute phone call.<br>Website live tomorrow.',
    description: "It's that simple. What are you waiting for?",
    button: 'Get online in 24 hours'
  };

  const links = entries => entries.map(([href, label]) => `<a href="${href}"${href === path ? ' aria-current="page"' : ''}>${escape(label)}</a>`).join('');

  class SiteFooter extends HTMLElement {
    connectedCallback() {
      if (this.querySelector('footer')) return;
      this.innerHTML = `<footer class="site-footer" aria-label="SiteHoney footer">
        <div class="footer-wrap">
          <div class="footer-cta">
            <div class="footer-cta-content">
              <h2>${ctaCopy.title}</h2>
              <p>${escape(ctaCopy.description)}</p>
            </div>
            <div class="footer-cta-action">
              <a class="pill" href="${whatsapp}" target="_blank" rel="noopener noreferrer">${escape(ctaCopy.button)}</a>
              <a class="footer-direct-call" href="tel:+447544821621" aria-label="Call SiteHoney on 07544 821 621">07544 821 621</a>
            </div>
          </div>
          <div class="footer-main">
            <div class="footer-identity">
              <a class="brand" href="/" aria-label="SiteHoney home"><img class="brand-logo" src="/assets/logo/sitehoney-brand-footer.svg" alt="SiteHoney" width="2172" height="724"></a>
              <p>Sweet websites. Built fast.<br>Made for businesses going places.</p>
            </div>
            <nav class="footer-navigation" aria-label="Footer navigation">
              <div class="footer-quick-links">
              <div class="footer-column footer-explore"><h3>Explore</h3>${links([['/our-work/', 'Our Work'], ['/#how', 'How It Works'], ['/#included', 'What’s Included'], ['/#pricing', 'Pricing']])}</div>
              <div class="footer-column footer-contact"><h3>Let’s talk</h3>
                <a href="tel:+447544821621">07544 821 621</a>
                <a href="${whatsapp}" target="_blank" rel="noopener noreferrer">Message us on WhatsApp</a>
                <a href="mailto:hello@sitehoney.co.uk">hello@sitehoney.co.uk</a>
                <span>UK-based website design</span>
              </div>
              </div>
              <div class="footer-column"><h3>Services</h3>${links(services)}</div>
              <div class="footer-sectors">
                <div class="footer-column"><h3>Sectors</h3>${links(sectors.slice(0, Math.ceil(sectors.length / 2)).map(([slug, label]) => [`/industries/${slug}/`, label]))}</div>
                <div class="footer-column"><h3 class="footer-second-sectors-heading">Sectors</h3>${links(sectors.slice(Math.ceil(sectors.length / 2)).map(([slug, label]) => [`/industries/${slug}/`, label]))}</div>
              </div>

            </nav>
          </div>
          <div class="footer-bottom">
            <span>© <span id="year">${new Date().getFullYear()}</span> SiteHoney. All rights reserved.</span>
            <a href="https://app.sitehoney.co.uk">Login</a>
            ${links([['/terms/', 'Terms & Conditions']])}
            <span>Made with a little buzz.</span>
          </div>
        </div>
      </footer>`;
    }
  }
  customElements.define('site-footer', SiteFooter);
  // Pages using the shared navigation automatically get this footer as well.
  if (!document.querySelector('site-footer')) {
    const footer = document.createElement('site-footer');
    const shortcut = document.querySelector('.floating-whatsapp');
    if (shortcut) shortcut.before(footer);
    else document.body.append(footer);
  }
  if (!document.querySelector('link[href*="/assets/footer.css"]')) {
    const stylesheet = document.createElement('link');
    stylesheet.rel = 'stylesheet';
    stylesheet.href = '/assets/footer.css?v=sector-cta-divider';
    document.head.append(stylesheet);
  }
})();
