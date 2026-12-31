// Set data-sector-filters="false" on the gallery section to hide the filters.
(() => {
  const gallery = document.querySelector('.portfolio-work');
  if (!gallery) return;
  const filters = gallery.querySelector('.portfolio-filters');
  if (!filters) return;
  // Keep projects and sectors alphabetical as new entries are added.
  const compare = (a, b) => a.localeCompare(b, 'en-GB', { sensitivity: 'base' });
  const cards = [...gallery.querySelectorAll('.portfolio-card')].sort((a, b) =>
    compare(a.querySelector('h3').textContent.trim(), b.querySelector('h3').textContent.trim()));
  const grid = gallery.querySelector('.portfolio-grid');
  cards.forEach(card => grid.append(card));
  const buttons = [...filters.querySelectorAll('button[data-filter]')];
  buttons.sort((a, b) => {
    if (a.dataset.filter === 'all') return -1;
    if (b.dataset.filter === 'all') return 1;
    return compare(a.textContent.trim(), b.textContent.trim());
  }).forEach(button => filters.append(button));
  if (gallery.dataset.sectorFilters !== 'true') return;
  filters.hidden = false;
  filters.addEventListener('click', event => {
    const button = event.target.closest('button[data-filter]');
    if (!button || !filters.contains(button)) return;
    buttons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
    cards.forEach(card => {
      card.hidden = button.dataset.filter !== 'all' && card.dataset.sector !== button.dataset.filter;
    });
  });
})();
