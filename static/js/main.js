const $ = s => document.querySelector(s);
const esc = s => { const d = document.createElement('div'); d.textContent = s; return d.innerHTML; };
function notify(msg, type = 'danger') {
  $('#alerts').innerHTML = `<div class="alert alert-${type} alert-dismissible fade show">${esc(msg)}<button class="btn-close" data-bs-dismiss="alert"></button></div>`;
  window.scrollTo({ top: 0, behavior: 'smooth' });
}
async function post(url, body) {
  const opt = body instanceof FormData ? { method: 'POST', body } :
    { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) };
  try { return await (await fetch(url, opt)).json(); }
  catch (e) { return { ok: false, error: 'Network error. Is the server running?' }; }
}
function busy(btn, on) { btn.disabled = on; btn.querySelector('.spinner-border')?.classList.toggle('d-none', !on); }
function copyText(t) { navigator.clipboard.writeText(t).then(() => notify('Copied to clipboard.', 'success'), () => notify('Copy failed.')); }
function badge(r) {
  return r.demo ? '<span class="badge bg-warning text-dark mb-2">Demonstration data, not a real AI analysis</span>'
    : '<span class="badge bg-info text-dark mb-2">AI-generated educational explanation, not a verified medical finding</span>';
}
function pretty(text) {
  try { return JSON.stringify(JSON.parse(text.replace(/^[^{]*DEMONSTRATION DATA[^\n]*\n\n/, '').replace(/```json|```/g, '').trim()), null, 2); }
  catch (e) { return text; }
}
