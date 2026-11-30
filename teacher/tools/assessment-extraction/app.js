'use strict';
const $ = id => document.getElementById(id);
let token = null, downloadURL = null;
const local = location.hostname === '127.0.0.1' && ['/', '/index.html'].includes(location.pathname);
if (local) {
  for (const link of document.querySelectorAll('[data-tools-link],[data-schedule-link]')) link.href = '#return-help';
  try {
    const returnURL = new URL(new URLSearchParams(location.search).get('return'));
    if (['http:', 'https:'].includes(returnURL.protocol) && !returnURL.username && !returnURL.password && returnURL.pathname.endsWith('/teacher/tools/index.html')) {
      document.querySelector('[data-tools-link]').href = returnURL.href;
      document.querySelector('[data-schedule-link]').href = new URL('../schedule-teacher.html', returnURL).href;
    }
  } catch (_) { /* Explicit setup instructions remain available. */ }
  fetch('/api/status').then(r => { if (!r.ok) throw Error('Helper unavailable'); return r.json(); }).then(data => {
    token = data.token; $('extract').disabled = false;
    $('connection').textContent = 'Connected to the loopback Python application.';
    $('status').textContent = 'Choose exports, then extract results.';
  }).catch(() => { $('connection').textContent = 'Connection failed. Restart the helper and reload this page.'; });
} else {
  $('connection').textContent = 'Static mode: launch the local application to extract files.';
  const url = new URL($('local-launch').href);
  url.searchParams.set('return', new URL('../index.html', location.href).href);
  $('local-launch').href = url.href;
}
function base64(file) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader(); reader.onerror = () => reject(Error('Could not read ' + file.name));
    reader.onload = () => resolve({name: file.name, data: reader.result.split(',')[1]}); reader.readAsDataURL(file);
  });
}
$('extract-form').addEventListener('submit', async event => {
  event.preventDefault();
  if (!token) return;
  $('results').hidden = true; $('status').dataset.error = 'false';
  if (downloadURL) { URL.revokeObjectURL(downloadURL); downloadURL = null; }
  try {
    const files = [...$('workbooks').files];
    if (!files.length || files.length > 20) throw Error('Choose between 1 and 20 Excel exports.');
    if (files.some(f => !/^[0-9]+[a-z](?:[-_ ][^/\\:\x00-\x1f]*)?\.(xls|xlsx)$/i.test(f.name))) throw Error('Each filename must start with its class, for example 10A-results.xls.');
    if (new Set(files.map(f => f.name.toLowerCase())).size !== files.length) throw Error('Filenames must be unique.');
    if (files.some(f => !f.size || f.size > 5 * 1024 * 1024) || files.reduce((n,f) => n + f.size, 0) > 25 * 1024 * 1024) throw Error('Limit: 5 MiB per file and 25 MiB total. Empty files are not supported.');
    $('extract').disabled = true; $('extract-form').setAttribute('aria-busy', 'true');
    $('status').textContent = `Reading and extracting ${files.length} file(s)…`;
    const response = await fetch('/api/extract', {method:'POST', headers:{'Content-Type':'application/json', 'X-Extraction-Token':token}, body:JSON.stringify({files:await Promise.all(files.map(base64))})});
    const result = await response.json();
    if (!response.ok) throw Error(result.error || 'Extraction failed.');
    const bytes = Uint8Array.from(atob(result.archive), c => c.charCodeAt(0));
    downloadURL = URL.createObjectURL(new Blob([bytes], {type:'application/zip'}));
    $('download').href = downloadURL; $('download').download = 'assessment-results.zip';
    $('output-files').replaceChildren(...result.files.map(name => {const li=document.createElement('li');li.textContent=name;return li;}));
    $('results').hidden = false;
    $('status').textContent = result.partial ? 'Partial extraction. Review these failures before using the results: ' + result.warning : 'Extraction complete. Download and review the generated CSVs.';
    $('status').dataset.error = String(result.partial);
  } catch (error) { $('status').textContent = error.message; $('status').dataset.error = 'true'; }
  finally { $('extract').disabled = false; $('extract-form').removeAttribute('aria-busy'); }
});
