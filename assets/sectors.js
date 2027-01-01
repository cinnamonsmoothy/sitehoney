(() => {
  'use strict';
  document.querySelectorAll('.sectors-marquee').forEach(viewport => {
    const group = viewport.querySelector('.sector-group');
    if (!group) return;

    const duplicate = group.cloneNode(true);
    duplicate.setAttribute('aria-hidden', 'true');
    duplicate.inert = true;
    group.after(duplicate);

    const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
    let touching = false;
    let activeTouch = false;
    let touchTimer;
    let hovered = false;
    let focused = false;
    let inView = false;
    let groupWidth = group.getBoundingClientRect().width;
    let frame = 0;
    let lastTime = 0;
    let position = viewport.scrollLeft;

    const running = () => !touching && !hovered && !focused && inView && !document.hidden && !reducedMotion.matches;
    function tick(time) {
      if (!running()) { frame = 0; return; }
      const elapsed = lastTime ? Math.min(time - lastTime, 64) : 0;
      lastTime = time;
      // A fractional position keeps the speed steady at every screen refresh rate.
      position = (position + elapsed * .035) % groupWidth;
      viewport.scrollLeft = position;
      frame = requestAnimationFrame(tick);
    }
    function sync() {
      if (frame) cancelAnimationFrame(frame);
      frame = 0;
      lastTime = 0;
      position = viewport.scrollLeft;
      if (running() && groupWidth > 0) frame = requestAnimationFrame(tick);
    }
    function resumeAfterTouch() {
      clearTimeout(touchTimer);
      touchTimer = setTimeout(() => { touching = false; sync(); }, 1200);
    }
    function syncMotionPreference() {
      duplicate.hidden = reducedMotion.matches;
      sync();
    }
    viewport.addEventListener('pointerenter', event => {
      if (event.pointerType === 'mouse') { hovered = true; sync(); }
    });
    viewport.addEventListener('pointerleave', event => {
      if (event.pointerType === 'mouse') { hovered = false; sync(); }
    });
    viewport.addEventListener('pointerdown', event => {
      if (event.pointerType !== 'mouse') {
        clearTimeout(touchTimer);
        activeTouch = true;
        touching = true;
        sync();
      }
    });
    ['pointerup', 'pointercancel'].forEach(type => {
      viewport.addEventListener(type, event => {
        if (event.pointerType !== 'mouse') { activeTouch = false; resumeAfterTouch(); }
      });
    });
    viewport.addEventListener('scroll', () => {
      if (touching && !activeTouch) resumeAfterTouch();
    }, { passive: true });
    viewport.addEventListener('focusin', () => { focused = true; sync(); });
    viewport.addEventListener('focusout', event => {
      if (!viewport.contains(event.relatedTarget)) { focused = false; sync(); }
    });
    document.addEventListener('visibilitychange', sync);
    reducedMotion.addEventListener('change', syncMotionPreference);
    new ResizeObserver(() => {
      groupWidth = group.getBoundingClientRect().width;
      sync();
    }).observe(group);
    new IntersectionObserver(entries => {
      inView = entries[0].isIntersecting;
      sync();
    }).observe(viewport);
    syncMotionPreference();
  });
})();
