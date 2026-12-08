let text = '';
document.querySelectorAll('.sample').forEach(b => b.addEventListener('click', () => $('#report').value = SAMPLES[b.dataset.i].text));
$('#clear').addEventListener('click', () => { $('#report').value = ''; $('#out').textContent = 'Results will appear here.'; $('#copy').classList.add('d-none'); });
$('#explain').addEventListener('click', async e => {
  const report = $('#report').value.trim();
  if (!report) return notify('Please paste an MRI report first.');
  busy(e.currentTarget, true); $('#out').textContent = 'Explaining...';
  const r = await post('/explain-report', { report, style: $('#style').value }); busy(e.currentTarget, false);
  if (!r.ok) { $('#out').textContent = 'No result.'; return notify(r.error); }
  text = r.text; $('#out').innerHTML = badge(r) + `<div class="result text-body">${esc(r.text)}</div>`;
  $('#copy').classList.remove('d-none');
});
$('#copy').addEventListener('click', () => copyText(text));
