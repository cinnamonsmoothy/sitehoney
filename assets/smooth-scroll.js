// Smooth wheel movement while keeping native touch, focus and keyboard scrolling.
(() => {
  if (!window.Lenis) return;
  const preference = matchMedia('(prefers-reduced-motion: reduce)');
  let scrolling;
  function configure() {
    scrolling?.destroy();
    scrolling = null;
    if (preference.matches) return;
    scrolling = new Lenis({
      autoRaf: true,
      lerp: 0.105,
      smoothWheel: true,
      syncTouch: false,
      // Decorative overflow and horizontal carousels must not take over the
      // page's vertical wheel gesture when the pointer passes over them.
      allowNestedScroll: false,
      anchors: true,
      prevent: node => {
        if (node.matches?.('textarea, select, [contenteditable]:not([contenteditable="false"])')) return true;
        // Preserve native scrolling only for genuinely scrollable menus.
        if (!node.matches?.('.services-menu-list')) return false;
        const overflow = getComputedStyle(node).overflowY;
        return /^(auto|scroll)$/.test(overflow) && node.scrollHeight > node.clientHeight + 1;
      }
    });
  }
  preference.addEventListener('change', configure);
  configure();
})();
