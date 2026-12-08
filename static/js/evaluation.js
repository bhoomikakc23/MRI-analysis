(async function () {
  const res = await (await fetch('/evaluation-results')).json();
  if (!res.ok || !res.summary.length) { $('#empty').classList.remove('d-none'); $('#chart').classList.add('d-none'); return; }
  new Chart($('#chart'), { type: 'bar',
    data: { labels: res.summary.map(s => `${LABELS[s.technique]} (n=${s.count})`),
            datasets: [{ label: 'Average rating (1-5)', data: res.summary.map(s => s.average), backgroundColor: '#1e88e5', borderRadius: 8 }] },
    options: { scales: { y: { min: 0, max: 5 } } } });
  $('#tbl tbody').innerHTML = res.results.map(r => `<tr><td>${r.id}</td><td>${esc(LABELS[r.technique])}</td><td>${esc(r.user_input)}</td>
    <td>${r.accuracy}</td><td>${r.clarity}</td><td>${r.completeness}</td><td>${r.relevance}</td><td>${r.effectiveness}</td>
    <td><strong>${r.average}</strong></td><td>${esc(r.created_at)}</td></tr>`).join('');
})();
