// Shared pricing note: use <site-plan-note> wherever the monthly plan is shown.
(() => {
  if (customElements.get('site-plan-note')) return;
  class SitePlanNote extends HTMLElement {
    connectedCallback() {
      if (this.shadowRoot) return;
      const root = this.attachShadow({ mode: 'open' });
      root.innerHTML = `
        <link rel="stylesheet" href="/assets/site-plan-note.css?v=black-selection">
        <div class="plan-note">
          <div class="plan-first">Hosting, maintenance, 24/7 support and SiteHoney Portal access</div>
          <div class="plan-price"><span>£19/month. Cancel anytime.</span><button type="button" aria-label="What is included in the monthly plan?" aria-expanded="false" aria-controls="plan-details">?</button></div>
        </div>
        <div id="plan-details" class="plan-popup" popover="manual" role="tooltip">
          <p>Your £19/month includes hosting, ongoing maintenance and 24/7 support, plus one hour of development time each month for website changes.</p>
          <p>The SiteHoney Portal gives you one place to manage your website and access useful site management tools.</p>
        </div>`;
      const button = root.querySelector('button');
      const popup = root.querySelector('.plan-popup');
      let pinned = false;
      let open = false;
      const place = () => {
        if (!open) return;
        const anchor = button.getBoundingClientRect();
        const mobile = window.matchMedia('(max-width:800px)').matches;
        const width = mobile ? Math.min(280, window.innerWidth - 40) : Math.min(280, Math.max(100, window.innerWidth - anchor.right - 24));
        popup.style.width = width + 'px';
        const height = popup.getBoundingClientRect().height;
        const note = this.getBoundingClientRect();
        popup.style.left = (mobile ? Math.max(20, Math.min(window.innerWidth - width - 20, note.left + note.width / 2 - width / 2)) : anchor.right + 12) + 'px';
        popup.style.top = (mobile ? note.bottom + 12 : Math.max(12, Math.min(window.innerHeight - height - 12, anchor.top + anchor.height / 2 - height / 2))) + 'px';
      };
      const show = () => {
        if (!open) { popup.showPopover(); open = true; button.setAttribute('aria-expanded', 'true'); }
        place();
      };
      const close = () => {
        pinned = false;
        if (open) popup.hidePopover();
        open = false;
        button.setAttribute('aria-expanded', 'false');
      };
      button.addEventListener('pointerenter', event => { if (event.pointerType === 'mouse') show(); });
      button.addEventListener('pointerleave', () => { if (!pinned && root.activeElement !== button) close(); });
      button.addEventListener('focus', show);
      button.addEventListener('blur', () => { if (!pinned) close(); });
      button.addEventListener('click', () => { pinned = !pinned; if (pinned) show(); else close(); });
      const outside = event => { if (!event.composedPath().includes(this)) close(); };
      const keydown = event => { if (event.key === 'Escape') close(); };
      document.addEventListener('click', outside);
      document.addEventListener('keydown', keydown);
      window.addEventListener('resize', place);
      window.addEventListener('scroll', place, true);
      this.cleanup = () => {
        close();
        document.removeEventListener('click', outside);
        document.removeEventListener('keydown', keydown);
        window.removeEventListener('resize', place);
        window.removeEventListener('scroll', place, true);
      };
    }
    disconnectedCallback() { this.cleanup?.(); }
  }
  customElements.define('site-plan-note', SitePlanNote);
})();
