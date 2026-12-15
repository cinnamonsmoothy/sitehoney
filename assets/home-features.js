// Only the homepage feature illustrations. No continuous JavaScript animation loop.
(() => {
  const illustrations = [...document.querySelectorAll('body.home-page #included [data-feature-art]')];
  if (!illustrations.length) return;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const visible = new Set();
  function updatePlayback() {
    illustrations.forEach(art => {
      art.classList.toggle('is-animated', visible.has(art) && !document.hidden && !reduced.matches);
    });
  }
  function fit(art) {
    const scale = Math.min(art.clientWidth / 320, art.clientHeight / 220, 1.15);
    art.style.setProperty('--art-scale', scale.toFixed(4));
  }
  illustrations.forEach(fit);
  if ('ResizeObserver' in window) {
    const sizes = new ResizeObserver(entries => entries.forEach(entry => fit(entry.target)));
    illustrations.forEach(art => sizes.observe(art));
  } else addEventListener('resize', () => illustrations.forEach(fit), { passive: true });
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) visible.add(entry.target);
        else visible.delete(entry.target);
      });
      updatePlayback();
    }, { threshold: 0 });
    illustrations.forEach(art => observer.observe(art));
  }
  reduced.addEventListener('change', updatePlayback);
  document.addEventListener('visibilitychange', updatePlayback);
  updatePlayback();
})();
