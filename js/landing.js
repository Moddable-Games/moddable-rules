const pills = document.querySelectorAll('.filter-pill');
const playableToggle = document.querySelector('.filter-toggle');
const cards = document.querySelectorAll('.game-card');
const searchInput = document.querySelector('.search-input');

// Each card's data-type is its filter group (the build folds standalone classics
// and the like into theirs). Playable narrows whichever group is chosen, and the
// counts on the group buttons follow it.
function filterCards() {
  const activePill = document.querySelector('.filter-pill.active');
  const filter = activePill ? activePill.dataset.filter : 'all';
  const onlyPlayable = playableToggle?.getAttribute('aria-pressed') === 'true';
  const query = searchInput ? searchInput.value.toLowerCase().trim() : '';
  const counts = { all: 0 };

  cards.forEach(card => {
    const type = card.dataset.type;
    const playableOk = !onlyPlayable || card.dataset.playable === 'true';
    if (playableOk) {
      counts.all++;
      counts[type] = (counts[type] || 0) + 1;
    }
    const matchesFilter = filter === 'all' || type === filter;
    const title = card.querySelector('.card-title').textContent.toLowerCase();
    const desc = card.querySelector('.card-desc').textContent.toLowerCase();
    const matchesSearch = !query || title.includes(query) || desc.includes(query);
    card.style.display = (matchesFilter && playableOk && matchesSearch) ? '' : 'none';
  });

  pills.forEach(pill => {
    const count = pill.querySelector('.filter-count');
    if (count) count.textContent = counts[pill.dataset.filter] || 0;
  });
}

pills.forEach(pill => {
  pill.addEventListener('click', () => {
    pills.forEach(p => p.classList.remove('active'));
    pill.classList.add('active');
    filterCards();
  });
});

if (playableToggle) {
  playableToggle.addEventListener('click', () => {
    const on = playableToggle.getAttribute('aria-pressed') === 'true';
    playableToggle.setAttribute('aria-pressed', String(!on));
    filterCards();
  });
}

if (searchInput) {
  searchInput.addEventListener('input', filterCards);
}

fetch('api/stats.json')
  .then(r => r.ok ? r.json() : null)
  .then(stats => {
    if (!stats) return;
    const g = document.getElementById('stat-games');
    const v = document.getElementById('stat-variants');
    if (g) g.textContent = stats.games.total;
    if (v) v.textContent = stats.content.variants + stats.content.componentGames;
  })
  .catch(() => {});
