'use strict';
const search = document.getElementById('tool-search');
const cards = [...document.querySelectorAll('.tool-card')];
function filterTools() {
  const query = search.value.trim().toLocaleLowerCase();
  let count = 0;
  for (const card of cards) {
    card.hidden = !card.textContent.toLocaleLowerCase().includes(query);
    if (!card.hidden) count++;
  }
  for (const group of document.querySelectorAll('.tool-group')) {
    group.hidden = ![...group.querySelectorAll('.tool-card')].some(card => !card.hidden);
  }
  document.getElementById('result-status').textContent = `${count} ${count === 1 ? 'tool' : 'tools'} available`;
  document.getElementById('empty-results').hidden = count !== 0;
}
search.addEventListener('input', filterTools);
filterTools();
