const FIELDS = [['accuracy', 'Accuracy'], ['clarity', 'Clarity'], ['completeness', 'Completeness'], ['relevance', 'Relevance'], ['effectiveness', 'Prompt Effectiveness']];
const store = {};
document.querySelectorAll('.chip').forEach(c => c.addEventListener('click', () => $('#term').value = c.textContent));
$('#cmp').addEventListener('change', e => $('#techB').disabled = !e.target.checked);
$('#clear').addEventListener('click', () => { $('#term').value = ''; $('#results').innerHTML = ''; });

function card(r, term, i) {
  const rows = FIELDS.map(([k, l]) => `<div class="d-flex justify-content-between mb-1"><label class="small">${l}</label>
    <select class="form-select form-select-sm w-auto" data-k="${k}">${[5, 4, 3, 2, 1].map(n => `<option>${n}</option>`).join('')}</select></div>`).join('');
  return `<div class="col-lg-6"><div class="card p-4 h-100" data-i="${i}"><h5>${LABELS[r.technique]}</h5>
  <small class="text-body-secondary">Exact prompt sent</small><pre class="prompt">${esc(r.prompt)}</pre>
  ${badge(r)}<div class="result mb-3">${esc(pretty(r.text))}</div>
  <button class="btn btn-outline-primary btn-sm mb-3 copy"><i class="bi bi-clipboard"></i> Copy</button>
  <h6>Rate this response (1-5, educational prototype)</h6>${rows}
  <button class="btn btn-primary btn-sm mt-2 save">Save rating</button></div></div>`;
}
$('#gen').addEventListener('click', async e => {
  const term = $('#term').value.trim();
  if (!term) return notify('Please enter an MRI-related term or question.');
  const techs = [$('#techA').value]; if ($('#cmp').checked && $('#techB').value !== techs[0]) techs.push($('#techB').value);
  busy(e.currentTarget, true); $('#results').innerHTML = '<p>Generating...</p>';
  const rs = await Promise.all(techs.map(t => post('/generate-prompt', { input: term, technique: t })));
  busy(e.currentTarget, false); $('#results').innerHTML = '';
  rs.forEach((r, i) => {
    if (!r.ok) return notify(r.error);
    store[i] = { ...r, term }; $('#results').insertAdjacentHTML('beforeend', card(r, term, i));
  });
});
$('#results').addEventListener('click', async e => {
  const c = e.target.closest('.card'); if (!c) return; const d = store[c.dataset.i];
  if (e.target.closest('.copy')) return copyText(d.text);
  if (e.target.closest('.save')) {
    const body = { technique: d.technique, user_input: d.term, response: d.text };
    c.querySelectorAll('select[data-k]').forEach(s => body[s.dataset.k] = s.value);
    const r = await post('/evaluate', body);
    r.ok ? notify(`Rating saved. Average: ${r.average}/5`, 'success') : notify(r.error);
  }
});
