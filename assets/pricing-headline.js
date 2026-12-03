// Four left-aligned lines share one font size and match the price card's height.
(() => {
  const layout = document.querySelector('.home-page .pricing .price-layout');
  const title = layout?.querySelector('h2');
  const card = layout?.querySelector('.price-card');
  const lines = title ? [...title.children] : [];
  if (!card || lines.length !== 4) return;
  const sideBySide = matchMedia('(min-width: 1351px)');

  function textWidth(line) {
    const range = document.createRange();
    range.selectNodeContents(line);
    return range.getBoundingClientRect().width;
  }

  function fitHeadline() {
    title.style.fontSize = '';
    lines.forEach(line => { line.style.fontSize = ''; });
    if (!sideBySide.matches) return;
    const width = title.clientWidth - 1;
    const height = card.getBoundingClientRect().height;
    if (!width || !height) return;

    // Set the font once on the heading. Every line inherits that exact size.
    title.style.fontSize = `${height / lines.length}px`;
    for (let pass = 0; pass < 3; pass++) {
      const widest = Math.max(...lines.map(textWidth));
      if (!widest || widest <= width) break;
      title.style.fontSize = `${parseFloat(getComputedStyle(title).fontSize) * width / widest}px`;
    }
  }

  let pending = false;
  function scheduleFit() {
    if (pending) return;
    pending = true;
    requestAnimationFrame(() => { pending = false; fitHeadline(); });
  }
  scheduleFit();
  document.fonts?.ready.then(scheduleFit);
  window.addEventListener('resize', scheduleFit, { passive: true });
  if ('ResizeObserver' in window) new ResizeObserver(scheduleFit).observe(card);
})();
