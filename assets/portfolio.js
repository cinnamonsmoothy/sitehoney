// Set data-sector-filters="false" on the gallery section to hide the filters.
(() => {
  const gallery = document.querySelector('.portfolio-work');
  if (!gallery) return;
  const grid = gallery.querySelector('.portfolio-grid');
  if (!grid) return;
  const filters = gallery.querySelector('.portfolio-filters');
  const more = gallery.querySelector('.portfolio-more');
  const moreButton = more?.querySelector('button');
  const status = gallery.querySelector('.portfolio-results-status');
  const mobile = window.matchMedia('(max-width:680px)');
  const batchSize = () => mobile.matches ? 3 : 12;
  let limit = batchSize();
  let selectedSector = 'all';
  // Keep projects and sectors alphabetical as new entries are added.
  const compare = (a, b) => a.localeCompare(b, 'en-GB', { sensitivity: 'base' });
  const cards = [...grid.querySelectorAll('.portfolio-card')].sort((a, b) =>
    compare(a.querySelector('h3').textContent.trim(), b.querySelector('h3').textContent.trim()));
  cards.forEach(card => grid.append(card));
  const matchingCards = () => cards.filter(card => selectedSector === 'all' || card.dataset.sector === selectedSector);
  const render = (announce = false) => {
    const matches = matchingCards();
    const visible = new Set(matches.slice(0, limit));
    cards.forEach(card => { card.hidden = !visible.has(card); });
    grid.dataset.visibleCount = String(visible.size);
    if (more) more.hidden = matches.length <= limit;
    if (announce && status) status.textContent = `Showing ${visible.size} of ${matches.length} websites.`;
  };
  moreButton?.addEventListener('click', () => {
    const firstNewCard = matchingCards()[limit];
    limit += batchSize();
    render(true);
    // Keep keyboard focus in the new results, including when the button disappears.
    firstNewCard?.focus({ preventScroll: true });
  });
  mobile.addEventListener('change', () => {
    limit = batchSize();
    render();
  });
  if (filters) {
    const buttons = [...filters.querySelectorAll('button[data-filter]')];
    buttons.sort((a, b) => {
      if (a.dataset.filter === 'all') return -1;
      if (b.dataset.filter === 'all') return 1;
      return compare(a.textContent.trim(), b.textContent.trim());
    }).forEach(button => filters.append(button));
    if (gallery.dataset.sectorFilters === 'true') {
      filters.hidden = false;
      filters.addEventListener('click', event => {
        const button = event.target.closest('button[data-filter]');
        if (!button || !filters.contains(button)) return;
        selectedSector = button.dataset.filter;
        limit = batchSize();
        buttons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
        render(true);
      });
    }
  }
  render();
})();
