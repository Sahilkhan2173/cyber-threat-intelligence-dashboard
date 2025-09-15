async function loadStats(){
  const res = await fetch('/api/stats');
  if(!res.ok) return;
  const s = await res.json();

  const totalEl = document.getElementById('stat-total');
  if(totalEl) totalEl.textContent = s.total || 0;

  const byTypeEl = document.getElementById('stat-by-type');
  if(byTypeEl){
    byTypeEl.innerHTML = '';
    const entries = Object.entries(s.by_type || {});
    if(entries.length === 0) byTypeEl.innerHTML = '<span class="text-muted">No data</span>';
    entries.forEach(([k,v]) => {
      const d = document.createElement('div');
      d.className = 'badge text-bg-secondary';
      d.textContent = `${k}: ${v}`;
      byTypeEl.appendChild(d);
    });
  }

  const daily = s.daily || [];
  const ctx1 = document.getElementById('chartDaily');
  if(ctx1){
    new Chart(ctx1, {
      type: 'line',
      data: {
        labels: daily.map(d => d.date),
        datasets: [{ label: 'Lookups/Feed Items', data: daily.map(d => d.count) }]
      }
    });
  }

  const src = s.top_sources || {};
  const ctx2 = document.getElementById('chartSources');
  if(ctx2){
    const labels = Object.keys(src);
    const values = Object.values(src);
    new Chart(ctx2, { type: 'bar', data: { labels, datasets: [{ label: 'Count', data: values }] } });
  }
}
window.addEventListener('DOMContentLoaded', loadStats);
