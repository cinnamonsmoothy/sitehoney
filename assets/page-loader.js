(() => {
  'use strict';
  const logoUrl = new URL('logo/sitehoney-wordmark-footer.svg', document.currentScript.src).href;
  const artUrl = new URL('illustrations/neobrutalist-people/loader-designer.webp', document.currentScript.src).href;
  // Deform only the fingers: opposite offsets make alternating keystrokes,
  // while the wrist, laptop and the rest of the original artwork stay still.
  const typingMap = 'data:image/svg+xml,' + encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="640" height="640" viewBox="0 0 640 640">
    <defs>
      <radialGradient id="down"><stop stop-color="#80ff80"/><stop offset="1" stop-color="#808080"/></radialGradient>
      <radialGradient id="up"><stop stop-color="#800080"/><stop offset="1" stop-color="#808080"/></radialGradient>
    </defs>
    <path fill="#808080" d="M0 0h640v640H0z"/>
    <ellipse cx="326" cy="330" rx="18" ry="17" fill="url(#down)"/>
    <ellipse cx="304" cy="334" rx="15" ry="12" fill="url(#up)"/>
  </svg>`);
  const loader = document.createElement('div');
  loader.className = 'honey-loader';
  loader.setAttribute('role', 'status');
  loader.setAttribute('aria-label', 'Loading SiteHoney');
  loader.innerHTML = `<div class="honey-loader-content" aria-hidden="true">
    <img class="honey-loader-logo" src="${logoUrl}" alt="" width="168" height="44">
    <div class="honey-loader-card">
      <div class="honey-loader-chrome"><span></span><span></span><span></span><i></i></div>
      <div class="honey-loader-scene">
        <svg class="honey-loader-art" viewBox="0 0 640 640" width="640" height="640" aria-hidden="true" focusable="false">
          <defs>
            <filter id="honey-loader-typing" x="0" y="0" width="640" height="640" filterUnits="userSpaceOnUse" color-interpolation-filters="sRGB">
              <feImage href="${typingMap}" x="0" y="0" width="640" height="640" result="finger-map"/>
              <feComponentTransfer in="finger-map" result="centred-map">
                <feFuncR type="linear" intercept="-0.00196078431372549"/>
                <feFuncG type="linear" intercept="-0.00196078431372549"/>
              </feComponentTransfer>
              <feDisplacementMap in="SourceGraphic" in2="centred-map" scale="0" xChannelSelector="R" yChannelSelector="G">
                <animate attributeName="scale" values="0;12;0;-10;0;9;0;0" keyTimes="0;.14;.28;.42;.56;.7;.84;1" dur=".9s" repeatCount="indefinite"/>
              </feDisplacementMap>
            </filter>
          </defs>
          <image href="${artUrl}" width="640" height="640" filter="url(#honey-loader-typing)"/>
        </svg>
        <div class="honey-loader-track"><span></span><span></span><span></span><span></span></div>
      </div>
    </div>
  </div>`;
  document.body.appendChild(loader);
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  const artwork = loader.querySelector('.honey-loader-art');
  function syncTypingMotion() {
    if (reducedMotion.matches || loader.hidden) {
      artwork.pauseAnimations();
      artwork.setCurrentTime(0);
    } else artwork.unpauseAnimations();
  }
  syncTypingMotion();
  reducedMotion.addEventListener('change', syncTypingMotion);
  const root = document.documentElement;
  const previousOverflow = root.style.overflow;
  root.style.overflow = 'hidden';
  const started = performance.now();
  let leaving = false;
  let timer;
  let fallback;
  function finish() {
    clearTimeout(timer);
    clearTimeout(fallback);
    loader.hidden = true;
    artwork.pauseAnimations();
    reducedMotion.removeEventListener('change', syncTypingMotion);
    root.style.overflow = previousOverflow;
  }
  function reveal() {
    if (leaving) return;
    leaving = true;
    clearTimeout(fallback);
    timer = setTimeout(() => {
      loader.classList.add('is-leaving');
      root.style.overflow = previousOverflow;
      timer = setTimeout(finish, reducedMotion.matches ? 0 : 550);
    }, Math.max(0, (reducedMotion.matches ? 0 : 850) - (performance.now() - started)));
  }
  loader.addEventListener('transitionend', event => {
    if (event.target === loader && loader.classList.contains('is-leaving')) finish();
  });
  // Loading external resources must never leave the site covered indefinitely.
  fallback = setTimeout(reveal, 4500);
  if (document.readyState === 'complete') reveal();
  else window.addEventListener('load', reveal, { once: true });
  window.addEventListener('pageshow', event => { if (event.persisted) finish(); });
})();
