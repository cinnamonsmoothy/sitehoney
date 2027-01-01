// Any service card on a page receives the shared hero artwork.
if (!document.querySelector('script[src*="/assets/service-card-art.js"]')) {
  const illustrations=document.createElement('script');
  illustrations.src='/assets/service-card-art.js?v=mobile-art-fixes';
  illustrations.defer=true;document.head.append(illustrations);
}

// Every page using shared navigation also receives the global footer.
if (!document.querySelector('script[src*="/assets/footer.js"]')) {
  const footerScript = document.createElement('script');
  footerScript.src = '/assets/footer.js?v=garages-mechanics';
  document.body.append(footerScript);
}

(() => {
  const navigation = document.querySelector('#site-nav');
  if (!navigation) return;
  // Top-level links live here so existing and future pages share the same menu.
  const primaryLinks = [['/our-work/', 'Our Work']];
  const menuContainer = navigation.querySelector('.nav-menus');
  primaryLinks.forEach(([href, label]) => {
    let link = menuContainer?.querySelector(`a[href="${href}"]`);
    if (!link && menuContainer) {
      link = document.createElement('a');
      link.href = href;
      link.className = 'nav-portfolio';
      link.textContent = label;
      menuContainer.append(link);
    }
    if (link && location.pathname.replace(/index\.html$/, '').replace(/\/?$/, '/') === href) {
      link.setAttribute('aria-current', 'page');
    }
  });
  // Sort the source list before creating the mobile copy, so both menus match.
  const sectorMenu = navigation.querySelector('.industries-menu .services-menu-list');
  if (sectorMenu) {
    [...sectorMenu.querySelectorAll('a')]
      .sort((a, b) => a.textContent.localeCompare(b.textContent, 'en-GB'))
      .forEach(link => sectorMenu.append(link));
    sectorMenu.style.setProperty('--sector-menu-rows', Math.ceil(sectorMenu.children.length / 2));
  }
  const menus = [...navigation.querySelectorAll('.services-menu')];
  const mobileViewport = matchMedia('(max-width: 800px)');
  const process = document.querySelector('#how');
  const sticky = process?.querySelector('.process-stick');
  const pricingSections = [...document.querySelectorAll('section.pricing, section#pricing')];
  const stepSections = [...document.querySelectorAll('section.process-section, section:has(.process-timeline)')];

  let visibilityFrame = 0;
  let mobileStepsHidden = false;
  let mobileHeaderTop = 0;
  let mobileHeaderBottom = 84;

  function measureHeader() {
    // Measure only on layout changes, never on each touch-scroll event.
    mobileHeaderTop = parseFloat(getComputedStyle(navigation).top) || 0;
    mobileHeaderBottom = mobileHeaderTop + navigation.offsetHeight;
  }

  function updateVisibility() {
    visibilityFrame = 0;
    let processHidden = false;
    let pricingHidden = false;
    if (mobileViewport.matches) {
      // A small dead band prevents the slide reversing around a boundary.
      const buffer = mobileStepsHidden ? 16 : 0;
      // Return while the steps still have room below the header, before the next title arrives.
      const bottomThreshold = mobileHeaderBottom + 64 + (mobileStepsHidden ? 0 : 16);
      mobileStepsHidden = stepSections.some(section => {
        const bounds = section.getBoundingClientRect();
        return bounds.top <= mobileHeaderBottom + buffer && bounds.bottom > bottomThreshold;
      });
      processHidden = mobileStepsHidden;
    } else {
      mobileStepsHidden = false;
      if (sticky) {
        const style = getComputedStyle(sticky);
        const bounds = process.getBoundingClientRect();
        const top = parseFloat(style.top) || 0;
        processHidden = style.position === 'sticky' && bounds.top <= top &&
          bounds.bottom > top + sticky.getBoundingClientRect().height;
      }
    }
    // Hide before the visible yellow wave reaches the header on every screen size.
    // Use the measured resting header bounds so its exit motion cannot move the trigger.
    pricingHidden = pricingSections.some(section => {
      const bounds = section.getBoundingClientRect();
      let yellowTop = bounds.top;
      section.querySelectorAll('.pricing-honey-top').forEach(edge => {
        if (edge.getClientRects().length) yellowTop = Math.min(yellowTop, edge.getBoundingClientRect().top);
      });
      return yellowTop <= mobileHeaderBottom + 48 && bounds.bottom > mobileHeaderBottom;
    });
    navigation.classList.toggle('is-scrolled', scrollY > 36);
    navigation.classList.toggle('is-process-hidden', processHidden);
    navigation.classList.toggle('is-pricing-hidden', pricingHidden);
    const hidden = processHidden || pricingHidden;
    if (navigation.inert !== hidden) {
      navigation.inert = hidden;
      if (hidden) closeMenus();
    }
  }
  function scheduleVisibility() {
    if (!visibilityFrame) visibilityFrame = requestAnimationFrame(updateVisibility);
  }
  function refreshHeader() {
    measureHeader();
    scheduleVisibility();
  }
  addEventListener('scroll', scheduleVisibility, { passive: true });
  addEventListener('resize', refreshHeader, { passive: true });
  addEventListener('pageshow', refreshHeader);
  document.fonts?.ready.then(refreshHeader);
  if ('ResizeObserver' in window) new ResizeObserver(refreshHeader).observe(navigation);
  measureHeader();
  updateVisibility();



  function closeMenus(except) {
    menus.forEach(menu => { if (menu !== except) menu.open = false; });
  }
  menus.forEach(menu => {
    let closeTimer;
    const canHover = matchMedia('(hover: hover) and (pointer: fine)');
    menu.addEventListener('pointerenter', event => {
      if (!canHover.matches || event.pointerType === 'touch' || navigation.inert) return;
      clearTimeout(closeTimer);
      closeMenus(menu);
      menu.open = true;
    });
    menu.addEventListener('pointerleave', event => {
      if (!canHover.matches || event.pointerType === 'touch') return;
      clearTimeout(closeTimer);
      closeTimer = setTimeout(() => {
        if (!menu.contains(document.activeElement)) menu.open = false;
      }, 180);
    });
    menu.addEventListener('toggle', () => { if (menu.open) closeMenus(menu); });
  });
  document.addEventListener('pointerdown', event => {
    if (!menus.some(menu => menu.contains(event.target))) closeMenus();
  }, { capture: true });
  navigation.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    const openMenu = menus.find(menu => menu.open);
    if (!openMenu) return;
    closeMenus();
    openMenu.querySelector('summary').focus();
  });
  navigation.querySelectorAll('.services-menu-list a').forEach(link => {
    if (link.pathname === location.pathname) link.setAttribute('aria-current', 'page');
    link.addEventListener('click', () => closeMenus());
  });

  // A native dialog provides full-screen navigation, focus trapping and Escape.
  const toggle = document.createElement('button');
  toggle.type = 'button';
  toggle.className = 'mobile-menu-toggle';
  toggle.setAttribute('aria-label', 'Open menu');
  toggle.setAttribute('aria-expanded', 'false');
  toggle.setAttribute('aria-controls', 'mobile-site-menu');
  toggle.innerHTML = '<span></span><span></span>';
  navigation.querySelector('.nav-inner').append(toggle);

  const dialog = document.createElement('dialog');
  dialog.id = 'mobile-site-menu';
  dialog.className = 'mobile-site-menu';
  dialog.setAttribute('aria-label', 'Site navigation');
  dialog.setAttribute('data-lenis-prevent', '');
  const header = document.createElement('div');
  header.className = 'mobile-menu-header';
  const brand = navigation.querySelector('.brand').cloneNode(true);
  brand.querySelector('img').className = 'mobile-menu-logo';
  const contact = navigation.querySelector('.navlinks > .pill:not(.portal-login)').cloneNode(true);
  contact.className = 'mobile-menu-contact';
  const close = document.createElement('button');
  close.type = 'button';
  close.className = 'mobile-menu-close';
  close.setAttribute('aria-label', 'Close menu');
  close.autofocus = true;
  close.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 6 12 12M18 6 6 18"/></svg>';
  header.append(brand, contact, close);
  const content = document.createElement('nav');
  content.className = 'mobile-menu-content';
  content.setAttribute('aria-label', 'Mobile navigation');
  const home = document.createElement('a');
  home.href = '/';
  home.className = 'mobile-menu-home';
  home.textContent = 'Home';
  content.append(home);
  menus.forEach(menu => {
    const group = document.createElement('details');
    group.className = 'mobile-menu-group';
    group.open = menu.classList.contains('industries-menu') && location.pathname.startsWith('/industries/');
    const summary = document.createElement('summary');
    summary.textContent = menu.querySelector('summary').textContent;
    const links = menu.querySelector('.services-menu-list').cloneNode(true);
    links.className = 'mobile-menu-links';
    group.append(summary, links);
    content.append(group);
  });
  primaryLinks.forEach(([href, label]) => {
    const link = document.createElement('a');
    link.href = href;
    link.className = 'mobile-menu-home mobile-menu-portfolio';
    link.textContent = label;
    content.append(link);
  });
  dialog.append(header, content);
  document.body.append(dialog);
  let previousOverflow;
  function closeMobileMenu() {
    if (!dialog.open) return;
    dialog.close();
  }
  toggle.addEventListener('click', () => {
    closeMenus();
    previousOverflow = document.documentElement.style.overflow;
    document.documentElement.style.overflow = 'hidden';
    dialog.showModal();
    toggle.setAttribute('aria-expanded', 'true');
  });
  close.addEventListener('click', closeMobileMenu);
  dialog.addEventListener('close', () => {
    document.documentElement.style.overflow = previousOverflow || '';
    toggle.setAttribute('aria-expanded', 'false');
    if (mobileViewport.matches) toggle.focus();
  });
  dialog.querySelectorAll('a').forEach(link => {
    if (link.pathname === location.pathname && link.origin === location.origin) link.setAttribute('aria-current', 'page');
    link.addEventListener('click', closeMobileMenu);
  });
  mobileViewport.addEventListener('change', () => {
    if (!mobileViewport.matches) closeMobileMenu();
    refreshHeader();
  });
})();
