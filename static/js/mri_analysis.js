const file = $('#file'); let text = '';
file.addEventListener('change', () => {
  const f = file.files[0]; if (!f) return;
  if (!['image/png', 'image/jpeg'].includes(f.type)) { file.value = ''; return notify('Only PNG, JPG and JPEG images are allowed.'); }
  $('#preview').src = URL.createObjectURL(f); $('#fname').textContent = f.name; $('#previewBox').classList.remove('d-none');
});
$('#remove').addEventListener('click', () => { file.value = ''; $('#previewBox').classList.add('d-none'); });
$('#analyze').addEventListener('click', async e => {
  if (!file.files[0]) return notify('Please choose an image first.');
  const fd = new FormData(); fd.append('image', file.files[0]);
  busy(e.currentTarget, true); $('#out').innerHTML = 'Analyzing...';
  const r = await post('/analyze-mri', fd); busy(e.currentTarget, false);
  if (!r.ok) { $('#out').textContent = 'No result.'; return notify(r.error); }
  text = r.text; $('#out').innerHTML = badge(r) + `<div class="result text-body">${esc(r.text)}</div>`;
  $('#copy').classList.remove('d-none'); notify('Analysis complete.', 'success');
});
$('#copy').addEventListener('click', () => copyText(text));
