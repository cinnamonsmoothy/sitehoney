// Every page using shared navigation also receives the global footer.
if (!document.querySelector('script[src*="/assets/footer.js"]')) {
  const footerScript = document.createElement('script');
  footerScript.src = '/assets/footer.js?v=shared-footer';
  document.body.append(footerScript);
}

(() => {
  const navigation = document.querySelector('#site-nav');
  if (!navigation) return;
  const menus = [...navigation.querySelectorAll('.services-menu')];
  const process = document.querySelector('#how');
  const sticky = process?.querySelector('.process-stick');
  const pricingSections = [...document.querySelectorAll('section.pricing, section#pricing')];

  function updateVisibility() {
    let pinned = false;
    if (sticky) {
      const style = getComputedStyle(sticky);
      const bounds = process.getBoundingClientRect();
      const top = parseFloat(style.top) || 0;
      pinned = style.position === 'sticky' && bounds.top <= top &&
        bounds.bottom > top + sticky.getBoundingClientRect().height;
    }
    const pricingVisible = pricingSections.some(section => {
      const bounds = section.getBoundingClientRect();
      const header = navigation.getBoundingClientRect();
      const line = header.top + header.height / 2;
      return bounds.top <= line && bounds.bottom > line;
    });
    navigation.classList.toggle('is-scrolled', scrollY > 36);
    navigation.classList.toggle('is-process-hidden', pinned);
    navigation.classList.toggle('is-pricing-hidden', pricingVisible);
    navigation.inert = pinned || pricingVisible;
    if (navigation.inert) closeMenus();
  }
  addEventListener('scroll', updateVisibility, { passive: true });
  addEventListener('resize', updateVisibility, { passive: true });
  addEventListener('pageshow', updateVisibility);
  document.fonts?.ready.then(updateVisibility);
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
})();
