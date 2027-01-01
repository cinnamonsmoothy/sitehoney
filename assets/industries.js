// A browser-only demonstration. These sample roles are not real vacancies.
(() => {
  const demo = document.querySelector('[data-job-demo]');
  if (!demo) return;
  const form = demo.querySelector('form');
  const jobs = [...demo.querySelectorAll('[data-sample-job]')];
  const count = demo.querySelector('.industry-demo-count');
  const empty = demo.querySelector('.industry-demo-empty');
  // An invisible, inaccessible copy reserves the full results height. Because
  // it stays in normal layout, it also adapts to wrapping, fonts and resizing.
  const reserve = demo.querySelector('.industry-demo-results').cloneNode(true);
  reserve.classList.add('industry-demo-reserve');
  reserve.setAttribute('aria-hidden', 'true');
  reserve.inert = true;
  reserve.querySelectorAll('[data-sample-job]').forEach(job => job.removeAttribute('data-sample-job'));
  demo.querySelector('.industry-demo-results-area').append(reserve);
  function filterJobs() {
    const keywords = form.elements.keywords.value.trim().toLowerCase();
    const sector = form.elements.sector.value;
    const location = form.elements.location.value;
    const type = form.elements.type.value;
    let visible = 0;
    jobs.forEach(job => {
      job.hidden = !(
        job.textContent.toLowerCase().includes(keywords) &&
        (!sector || job.dataset.sector === sector) &&
        (!location || job.dataset.location === location) &&
        (!type || job.dataset.type === type)
      );
      if (!job.hidden) visible++;
    });
    count.textContent = `${visible} ${visible === 1 ? 'role' : 'roles'}`;
    empty.hidden = visible !== 0;
  }
  form.addEventListener('submit', event => event.preventDefault());
  form.addEventListener('input', filterJobs);
  form.addEventListener('change', filterJobs);
  demo.querySelector('.industry-reset-filters').addEventListener('click', () => {
    form.reset();
    filterJobs();
  });
})();

(() => {
  const carousel = document.querySelector('[data-work-carousel]');
  if (!carousel) return;
  const track = carousel.querySelector('.industry-work-track');
  const originals = [...track.querySelectorAll('.industry-work-card')];
  if (originals.length < 2) return;
  const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
  // A complete copy on either side keeps the next card visible at both ends.
  // Copies are excluded from keyboard navigation and the accessibility tree.
  const copy = slide => {
    const clone = slide.cloneNode(true);
    clone.setAttribute('aria-hidden', 'true');
    clone.inert = true;
    return clone;
  };
  track.prepend(...originals.map(copy));
  track.append(...originals.map(copy));
  const slides = [...track.querySelectorAll('.industry-work-card')];
  const count = originals.length;
  const leftOf = index => slides[index].offsetLeft - slides[0].offsetLeft;
  let target = count;
  let moving = false;
  let settleTimer;
  function jump(index) {
    const snap = track.style.scrollSnapType;
    track.style.scrollSnapType = 'none';
    track.scrollTo({ left: leftOf(index), behavior: 'instant' });
    track.style.scrollSnapType = snap;
  }
  function settle() {
    const nearest = slides.reduce((best, slide, index) =>
      Math.abs(leftOf(index) - track.scrollLeft) < Math.abs(leftOf(best) - track.scrollLeft) ? index : best, 0);
    target = count + ((nearest % count) + count) % count;
    moving = false;
    // Move to the identical middle copy without changing what the user sees.
    if (nearest !== target) jump(target);
  }
  function move(direction) {
    if (moving) return;
    target += direction;
    moving = true;
    track.scrollTo({ left: leftOf(target), behavior: reducedMotion.matches ? 'instant' : 'smooth' });
  }
  track.addEventListener('scroll', () => {
    clearTimeout(settleTimer);
    settleTimer = setTimeout(settle, 160);
  }, { passive: true });
  track.addEventListener('scrollend', settle);
  new ResizeObserver(() => {
    moving = false;
    jump(target);
  }).observe(track);
  jump(target);
  carousel.querySelector('[data-work-previous]').addEventListener('click', () => move(-1));
  carousel.querySelector('[data-work-next]').addEventListener('click', () => move(1));
  track.addEventListener('keydown', event => {
    if (event.target !== track || !['ArrowLeft', 'ArrowRight'].includes(event.key)) return;
    event.preventDefault();
    move(event.key === 'ArrowRight' ? 1 : -1);
  });
})();

// A fixed-height article preview, animated only while the editor is on screen.
(() => {
  const editor = document.querySelector('[data-blog-editor]');
  const text = editor?.querySelector('[data-article-typing]');
  if (!text) return;
  const article = text.textContent;
  const reserve = text.cloneNode(true);
  reserve.removeAttribute('data-article-typing');
  reserve.classList.add('industry-editor-reserve');
  const body = document.createElement('div');
  body.className = 'industry-editor-body';
  text.replaceWith(body);
  body.append(reserve, text);
  const preference = matchMedia('(prefers-reduced-motion: reduce)');
  let visible = false;
  let timer;
  let index = 0;
  function type() {
    if (!visible || preference.matches) return;
    index++;
    text.textContent = article.slice(0, index);
    if (index < article.length) timer = setTimeout(type, 32);
    else timer = setTimeout(() => { index = 0; type(); }, 4500);
  }
  function update() {
    clearTimeout(timer);
    if (preference.matches) text.textContent = article;
    else if (visible) type();
  }
  new IntersectionObserver(entries => {
    visible = entries[0].isIntersecting;
    update();
  }, { threshold: 0.15 }).observe(editor);
  preference.addEventListener('change', update);
})();


// Match the homepage headline: keep every deliberate line flush at both edges.
(() => {
  const copy = document.querySelector('.industry-page .hero-copy');
  const heading = copy?.querySelector('h1');
  if (!copy || !heading) return;
  const lines = [...heading.querySelectorAll('.service-title-line')];
  const cta = copy.querySelector('.hero-cta');
  const ctaLabel = cta?.querySelector('span');
  const fullCtaLabel = ctaLabel?.textContent;
  function renderedWidth(line) {
    const walker = document.createTreeWalker(line, NodeFilter.SHOW_TEXT);
    let width = 0;
    while (walker.nextNode()) {
      const range = document.createRange();
      range.selectNodeContents(walker.currentNode);
      width += range.getBoundingClientRect().width;
    }
    return width;
  }
  // One visible gap between every line, independent of font size or descenders.
  const spacingContext = document.createElement('canvas').getContext('2d');
  function inkBounds(line) {
    const style = getComputedStyle(line);
    spacingContext.font = `${style.fontStyle} ${style.fontWeight} ${style.fontSize} ${style.fontFamily}`;
    const metrics = spacingContext.measureText(line.textContent.trim());
    if (!Number.isFinite(metrics.fontBoundingBoxAscent) || !Number.isFinite(metrics.fontBoundingBoxDescent)) return null;
    const rect = line.getBoundingClientRect();
    const baseline = rect.top + (rect.height - metrics.fontBoundingBoxAscent - metrics.fontBoundingBoxDescent) / 2 + metrics.fontBoundingBoxAscent;
    return { top: baseline - metrics.actualBoundingBoxAscent, bottom: baseline + metrics.actualBoundingBoxDescent };
  }
  function matchHeadingLineSpacing() {
    if (!spacingContext || lines.length < 2) return;
    const actualInk = lines.map(inkBounds);
    if (actualInk.some(value => !value)) return;
    const desired = parseFloat(getComputedStyle(heading).rowGap) || 0;
    lines.slice(1).forEach((line, offset) => {
      const i = offset + 1;
      const current = actualInk[i].top - actualInk[i - 1].bottom;
      line.style.marginTop = `${desired - current}px`;
    });
  }
  function measure() {
    if (ctaLabel) ctaLabel.textContent = matchMedia('(max-width: 600px)').matches ? 'Launch Your Website – £99' : fullCtaLabel;
    heading.style.fontSize = '';
    lines.forEach(line => { line.style.fontSize = ''; line.style.marginTop = ''; });
    const available = Math.max(100, copy.clientWidth - 3);
    let widths = lines.map(renderedWidth);
    const widest = Math.max(0, ...widths);
    if (!widths[0] || !widest) return;
    if (widest > available) {
      const size = parseFloat(getComputedStyle(heading).fontSize);
      heading.style.fontSize = `${size * available / widest}px`;
      widths = lines.map(renderedWidth);
    }
    if (cta) cta.style.fontSize = '';
    const buttonStyle = cta && getComputedStyle(cta);
    const icon = cta?.querySelector('svg');
    const buttonSpace = buttonStyle ? parseFloat(buttonStyle.paddingLeft) + parseFloat(buttonStyle.paddingRight) + parseFloat(buttonStyle.borderLeftWidth) + parseFloat(buttonStyle.borderRightWidth) + (icon?.getBoundingClientRect().width || 0) + parseFloat(buttonStyle.columnGap || 0) : 0;
    const buttonWidth = ctaLabel ? renderedWidth(ctaLabel) + buttonSpace : 0;
    const widthScale = parseFloat(getComputedStyle(copy).getPropertyValue('--hero-width-scale')) || 1;
    const target = matchMedia('(max-width: 800px)').matches ? available : Math.min(available, Math.max(widths[0], buttonWidth) * widthScale);
    lines.forEach(line => {
      // Repeat after resizing: nested emphasis and font rounding can change
      // the rendered width slightly on the first pass.
      for (let pass = 0; pass < 3; pass++) {
        const width = line.getBoundingClientRect().width;
        if (!width) break;
        const size = parseFloat(getComputedStyle(line).fontSize);
        line.style.fontSize = `${size * target / width}px`;
      }
    });
    copy.style.setProperty('--hero-headline-width', `${target}px`);
    matchHeadingLineSpacing();
    if (ctaLabel) {
      const labelWidth = renderedWidth(ctaLabel);
      const availableLabel = Math.max(1, target - buttonSpace - 2);
      if (labelWidth > availableLabel) {
        cta.style.fontSize = `${parseFloat(getComputedStyle(cta).fontSize) * availableLabel / labelWidth}px`;
      }
    }
  }
  measure();
  addEventListener('resize', measure, { passive: true });
  document.fonts?.ready.then(measure);
})();

// Align the HoneyPress paragraphs with the heading's longest text line.
(() => {
  const line = document.querySelector('.industry-blog-title-line');
  const copy = line?.closest('.industry-tool-copy');
  if (!line || !copy) return;
  function measureBlogHeading() {
    const range = document.createRange();
    range.selectNodeContents(line);
    copy.style.setProperty('--blog-heading-width', `${range.getBoundingClientRect().width}px`);
  }
  measureBlogHeading();
  document.fonts?.ready.then(measureBlogHeading);
  new ResizeObserver(measureBlogHeading).observe(line);
})();
