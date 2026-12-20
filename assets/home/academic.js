(() => {
  'use strict';
  // The complete bibliography is server-rendered. JavaScript adds filtering only.
  const tools = document.querySelector('.research-tools');
  const papers = [...document.querySelectorAll('.paper')];
  const search = document.querySelector('#paper-search');
  const filters = [...document.querySelectorAll('[data-filter]')];
  const count = document.querySelector('#result-count');
  const empty = document.querySelector('#no-results');
  let category = 'all';
  let publicationStatus = 'all';
  const statusFilters = [...document.querySelectorAll('[data-status-filter]')];
  const normalized = text => text.toLowerCase().normalize('NFKD');
  const index = papers.map(paper => normalized(paper.textContent));
  function filterPapers() {
    const words = normalized(search.value.trim()).split(/\s+/).filter(Boolean);
    let visible = 0;
    papers.forEach((paper, i) => {
      const match = (category === 'all' || paper.dataset.category === category) && (publicationStatus === 'all' || paper.dataset.status === publicationStatus) && words.every(word => index[i].includes(word));
      paper.hidden = !match;
      if (match) visible++;
    });
    count.textContent = `${visible} of ${papers.length} papers`;
    empty.hidden = visible > 0;
    filters.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.filter === category)));
    statusFilters.forEach(button => button.setAttribute('aria-pressed', String(button.dataset.statusFilter === publicationStatus)));
  }
  tools.hidden = false;
  count.hidden = false;
  filters.forEach(button => button.addEventListener('click', () => { category = button.dataset.filter; filterPapers(); }));
  statusFilters.forEach(button => button.addEventListener('click', () => { publicationStatus = button.dataset.statusFilter; filterPapers(); }));
  search.addEventListener('input', filterPapers);
  document.querySelector('#reset-search').addEventListener('click', () => { category = 'all'; publicationStatus = 'all'; search.value = ''; filterPapers(); search.focus(); });
  filterPapers();

  // Use actual section positions so filtering and expanding news cannot leave a stale active link.
  const navLinks = [...document.querySelectorAll('nav a')];
  const sections = [...document.querySelectorAll('#about, #news, #research, #experience, #honors')];
  function updateNavigation() {
    const offset = document.querySelector('.site-header').getBoundingClientRect().height + 170;
    const active = sections.filter(section => section.getBoundingClientRect().top <= offset).at(-1) || sections[0];
    navLinks.forEach(a => {
      if (a.getAttribute('href') === `#${active.id}`) a.setAttribute('aria-current', 'location');
      else a.removeAttribute('aria-current');
    });
  }
  let scheduled = false;
  document.addEventListener('scroll', () => {
    if (scheduled) return;
    scheduled = true;
    requestAnimationFrame(() => { updateNavigation(); scheduled = false; });
  }, { passive: true });
  window.addEventListener('resize', updateNavigation);
  updateNavigation();
})();
