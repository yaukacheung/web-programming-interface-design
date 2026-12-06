
(async () => {
  const box = document.getElementById('search-box');
  const out = document.getElementById('search-results');
  if (!box || !out) return;
  const prefix = document.body.dataset.prefix || '';
  const res = await fetch(prefix + 'search-index.json');
  const docs = await res.json();
  box.addEventListener('input', () => {
    const q = box.value.trim().toLowerCase();
    out.innerHTML = '';
    if (q.length < 2) return;
    docs.filter(d => (d.title + ' ' + d.text).toLowerCase().includes(q)).slice(0, 8).forEach(d => {
      const a = document.createElement('a');
      a.href = prefix + d.url;
      a.textContent = d.title;
      out.appendChild(a);
    });
  });
})();
