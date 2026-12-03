"""The single web page served by app.py (kept as a Python string so the .exe needs no extra files)."""

PAGE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tournament Manager Display Configurator Tool</title>
<link rel="icon" type="image/png" href="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEAAAABACAYAAACqaXHeAAAJ+UlEQVR42u2be4xdVRXGf2vvc+5zememUFqmL4G+KO9nARGhBhAlPIJD1IgREsWQ8DQKSgjBSKiBQMF3UCABE0JjMFQxJQRUng1QBEJ1CtRSKNPCtPO+r3P2Xv5x7pTSDs6d9t4ytOzk5ObO3JOzv+98e62111pbGG10dlqWLXMAs0+85ihEzwc9TdH5qLYjBEzEocSI9ArSBfIkKg+//dztL2+PadshO35XQHT6oisX2cBch+pZxgZpVY+qB/VM6CEGqV3exRVE/uZiv2TDyjtXgkoNso5CgAqIAjLrpKtuFiPXiQnExxVQHKICIqOQNvF0gCoqimBNkEZ9rOp1yfpnl15f+/8I1q1gBJTZX/xO2kdty4Iwc7aLSh5VRcTyaR6qDhGxYdbEUfkvJuzrfPsf91VGlGABobPTsPp1CtP14SDMnu2iYgRiETF82kcNg/ooDsLswS6yRw28s/JBOvczrF6NHTEOs0487OYglb+kBj78FEh9XDSAWPVRFIT5BYWO/lT/ivsep7PTCsCsE646WgJ5Sb2LAbuHgd/OPuDE2EBjPWb980tXJfIw7iYxAajKHgw+UYKqiAlQ424CkOmLrjjcWnkRNNjDwW+nBImd02ONGC40NgxRPOw18L2xYSiGC43AYlVP4uf3kiEqqh6BxYEI85Lorj6XZ63Be8WrItuGVJ+ceUcBI2CMwTtfx5zEoB4R5gWottejfhFQhd6+YbKZFKmURRXMBDDrRqAaOYqlEq2TsogIqjpGfORBtT2oJ9gRwHsljj1XXvJlzjn9aAr5bOJdJwABKAyXyjz65Cv8+v7HAcVaQXXsICmob38hFIcr3HHDt7jo/JMn7NI+4uDZHDyng+/9+B7y2RRax2IY8+0bIwwXKxx3+IFcdP7JxLHD16j1XvHeb/O5O68Pn5lIGqLYcd4Zx3LqogUMDpcxZuwFGoy99oVqFHPI3OnJuhLBOc9Pf/FnHn/2ddKpAPVNNIUiyWtSYLvniBEq1ZjPHzOPm66+gCCwqCqHzJ/BiqdewwhjWrdgfHMRAis89tRrLPntctpb8/imgk9A+6KDwGAyZge3Y61h5ctvcvwRB3HBWceN+xE7ldnZ0j9MLpsin0vjnG+aadfIY7KW/OI24p4qxdUDmNRHZR1YQymfYUv/0E49aqcICEZigdrV8GFAqx4TGqb9aC65QwtorGz63X/pf2wTJhdsXQ5ekjkE1uzso3Ymx9DkyKaWuZt29RyyCycRb66CU1oXT0GsjDqBnZ2TmWi7dhQ08ky7/CDyx7XjBmIwgmQM5beG0VhrmbmGiW0CgQd8ybHfpQdQOGVfXH+UGLpCwPCqfnoeWI/J2IZK0DQv/yKIGUeoKIIfcky5eDZtZ04lHqiBbwkovzFE921r0Eg/dIkNGkEzwGuk+EqcMJwNkhyT/v9I0w1E7PPNmbSf14EbiEDB5izVd0q8t2QNvuSQtN0hFphYBEhivcOpGdq+Mg1fjOl9ZCO+7JCUGXXyYoW4P2LyeR3s840Z+MEo2WRlLVFPlQ1LunD9EZK14BpvfRtLgAeTsYn1XjAJgMycFt67dQ0aeST8KAkj4NvOnMqUi2fjhxzqwWQMbjDmvSVdRBvL2HyAuua4HtNY6XuCKWnSs3LEm6vEm6vkjmxl+k/mY1IGrfhk76oJeNcfUThlX/a79AB8yYFXTMrgK57un6+hsq7YVPCNJUBBUobovRLFV/oI2kMQcIMx2UMKdFw/H9ti0dpycAMR+ePamXb5QWjkE3mHBlXovu0NSv8exLY0F3zjvUCtsti99C0Gn9uCLYRAjYQFk+i4fgG2PUX0foXcYa3sf83c5L5YIRDEChvvfJPiy33YQvPBN56AmrQ18nTfuobBZzYTtH5IQmZOno5r51H4wj5Mu2oOkjJo1YMVTNqy6TdrGXxmM7YQ7hbwzXGDChIKOGHjHW+gFUfrl/YjHojwQzHpWVk6rp2HjxStODCCyVnev3sd/Y+/T9C6+8A3h4CaN8CABIZNv1yLOqX1jKmJf480CWhGJNgS0PPAenqXd+928M0NhbVGQtqw6Vdr6RsB6GvVa6/YQsiWP21gy0Pv7lbZ77ICRJLkSF0kCInEf78OjZTJX+vAlzw2Z+l9pJue+9djWoJdiu9FpL75NIqAOPY45wkDO2qbyaiMtRh6//guUva0LJrMwMt99C7bQKol/DDnvhMiCwKL954ods0lYNtc+1GHzGZyWwsbNvUSWFP/3AV67u5C7hU0VkzWsivVFZEkMduSy3Ds4Qdsnd941BDUC35ouIyIEMWO+Qfuz6P3/pCnX+wisHb8VkdH8n27HndEkWPRkQdx5MLZRJEjDC1Dw2Wok9cxCfBeyWfTPPVCF739w7S35okix8K501k4d/qESSeMgC+Vqzzx7GryuXRd6TozdvpLSYUBG3v6+f719/DBlkHCcNfahmLnR712ZYShpW+gyGU33Me6dz8gkwrHLI+RdIRdUdcKNEYYHC4zc//JnHrCQtoKufEpX4Rq5Jg2pZXLvn36Rwxn0osl3P3gk7z9bg/pVLC1+FLvGBgq8c+V/2HtOx9QaMnUnaytmwAAawyVasRwqVoXu6NVmA5fMJMXlv9sVAJO/frNPP1CF5PGAWBbg5jLpMmkQ5z3zXGDznvCMGByOhx3UdQYIZdJ0d6a/9jftBVyTJk8iZZ8etwEaM1ejQf8TsUBqoobI2ITEYyRHau4dZV6k4/tf6+1noQJvxcwRqhUYorlyihLoErfQPFj7+0fLNLTO0QlinZQQDadIpMJG16ICRoNvliq8rkZUzjp6DlJdbaWGB4psnZMbf/Y+8894xgOnT+TTDpAVbfW/lWVF15dS9fa7rrdW922YzxGsJ4q8oxpk1n+hx8wdd/Whr6pvoEi5373drrWdpNNhw1bDkEj3/5wscxpJx7M1H1bKZaq2B3qdYogmI+p4yX9PbrD7iJ2jrZCjjNOOYxVr68jn03h3QQjwHsll03zzItr6BsojjtOqPnZUf+cJqBYrvL351aTy6QaagwbtgS29fUL587glOPnY4zZ5TKeKijKcy+9wb9Wvz1xbcC2JJTKEaVytaE2IJMOyWVTTfACqr6RbfHeK9lMSD6bamyWTZvQi6DqA0R6Rcw+2sCjMN4r/hNvoRz7GIHie40qa5ImUd17eoVRjxhUWWMUnhAxoKJ7D37RRAE8YdTzkHdRhGD2GgIE410Uqechs2HlXa8qfoUJ0oKq2/PfvjoTpEXxKzasvOtVAyDe3qg+BhGdAA3gzW0tFlH1MeLtjUlKrLPTrn9+6Sp10S02zAWg8R6MP7ZhLlAX3bL++aWrRg5NJcfmli3UmSf1PhKE2a/WTo7tSUdotAY+jKPSX995tv0cOlcLy5b5vf7g5GdHZz87PM3efXz+fygig+NuUbVuAAAAAElFTkSuQmCC">
<style>
  :root { --navy:#1f3864; --line:#d9d9d9; --ok:#1b7f3b; --bad:#b3261e; --warn:#9a6700; --bg:#f6f7f9; }
  * { box-sizing: border-box; }
  body { font-family: "Segoe UI", Arial, sans-serif; margin: 0; background: var(--bg); color: #222; font-size: 14px; }
  header { background: var(--navy); color: #fff; padding: 12px 24px; display: flex; align-items: center; gap: 14px; }
  header h1 { font-size: 18px; margin: 0; font-weight: 600; }
  header .ver { opacity: .7; font-size: 12px; }
  .spacer { flex: 1; }
  main { max-width: 1500px; margin: 18px auto; padding: 0 24px; }
  .card { background: #fff; border: 1px solid var(--line); border-radius: 8px; padding: 16px; margin-bottom: 14px; }
  h2 { font-size: 16px; margin: 0 0 10px; color: var(--navy); }
  h3 { font-size: 14px; margin: 0 0 6px; }
  p { margin: 6px 0; }
  .grid3 { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 14px; margin-top: 12px; }
  .box { border: 1px solid var(--line); border-radius: 8px; padding: 12px; background: #fcfcfd; }
  .row { display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }
  button { font: inherit; padding: 6px 12px; border: 1px solid #b5bcc9; background: #fff; border-radius: 6px; cursor: pointer; }
  button:hover:not(:disabled) { background: #eef1f6; }
  button:disabled { opacity: .5; cursor: not-allowed; }
  button.primary { background: var(--navy); color: #fff; border-color: var(--navy); }
  button.primary:hover:not(:disabled) { background: #2b4a85; }
  button.link { border: 0; background: none; color: #2b5cb8; padding: 0 4px; text-decoration: underline; }
  header button { background: transparent; color: #fff; border-color: rgba(255,255,255,.5); }
  input[type=text], input[type=password], select { font: inherit; border: 1px solid #b5bcc9; border-radius: 5px; padding: 4px 6px; background: #fff; }
  input:disabled, select:disabled { background: #ececec; color: #999; }
  input[type=color]:disabled { opacity: .3; }
  input[type=color] { width: 40px; height: 26px; padding: 0; border: 1px solid #b5bcc9; border-radius: 5px; background: #fff; }
  .muted { color: #666; font-size: 13px; }
  .drop { border: 2px dashed #aab4c8; border-radius: 8px; padding: 12px; text-align: center; }
  .drop.over { background: #eef3fb; border-color: var(--navy); }
  table { border-collapse: collapse; width: 100%; }
  th { text-align: left; background: #eef1f6; font-weight: 600; white-space: nowrap; }
  td, th { padding: 5px 6px; border-bottom: 1px solid var(--line); vertical-align: middle; }
  table.edit input.ip { width: 125px; } table.edit input.name { width: 150px; } table.edit input.num { width: 64px; }
  table.edit td.n { color: #888; text-align: right; }
  table.edit td.c { text-align: center; }
  td.cur { min-width: 190px; font-size: 13px; }
  td.status { min-width: 180px; font-weight: 600; }
  .scroll { overflow-x: auto; }
  .ok { color: var(--ok); } .bad { color: var(--bad); } .warn { color: var(--warn); } .busy { color: #555; font-style: italic; } .gray { color: #777; font-weight: 400; }
  pre { background: #f3f4f7; padding: 8px; border-radius: 6px; margin: 4px 0; font-size: 12px; white-space: pre-wrap; }
  #pw-block { border: 1px solid #e3c36a; background: #fff8e1; border-radius: 8px; padding: 10px 12px; margin: 0 0 12px; }
  #pw-block.flash { border-color: var(--bad); background: #fdecea; }
  .pwrow { display: flex; align-items: center; gap: 10px; margin: 6px 0; flex-wrap: wrap; }
  footer { text-align: center; color: #777; font-size: 12px; margin: 20px 0; }
  [hidden] { display: none !important; }
</style>
</head>
<body>
<header>
  <h1>Tournament Manager Display Configurator Tool</h1><span class="ver">v__VERSION__</span>
  <span class="spacer"></span>
  <button id="btn-quit" title="Stop the app">Quit</button>
</header>
<div id="lost" hidden style="background:#fdecea;color:#b3261e;padding:10px 24px;font-weight:600">The app has stopped, so nothing here will work. Close this window and start Tournament Manager Display Configurator again.</div>
<main>

  <div class="card">
    <h2>1. Add displays</h2>
    <div class="row">
      <label>Network prefix <input type="text" id="prefix" value="10.0.0." size="11"></label>
      <label>Addresses <input type="text" id="from" value="1" size="3"> to <input type="text" id="to" value="254" size="3"></label>
      <span class="muted" id="detected"></span>
    </div>
    <div class="grid3">
      <div class="box">
        <h3>From a CSV file</h3>
        <div id="drop" class="drop">
          <p>Choose the sheet's Export CSV or drop it here</p>
          <input type="file" id="file" accept=".csv,text/csv">
        </div>
        <p class="muted" id="csv-msg"></p>
      </div>
      <div class="box">
        <h3>From the network</h3>
        <p class="muted">Looks for displays on the network above. No sheet needed.</p>
        <div class="row"><button id="btn-scan" class="primary">Search</button></div>
        <p class="muted" id="scan-msg"></p>
        <div id="found-wrap" hidden>
          <div class="scroll"><table><thead><tr><th></th><th>IP</th><th>HDMI</th><th>Display Name</th><th>Type</th><th></th></tr></thead>
            <tbody id="found-body"></tbody></table></div>
          <div class="row" style="margin-top:8px"><button id="btn-addfound">Add selected to the table</button></div>
        </div>
      </div>
      <div class="box">
        <h3>By IP address</h3>
        <p class="muted">Reads the display and adds it to the table. A last number on its own uses the prefix above (this works in the table's IP and Server cells too).</p>
        <div class="row"><input type="text" id="add-ip" size="16" placeholder="145 or 10.0.0.145"><button id="btn-addip">Add</button></div>
        <p class="muted" id="ip-msg"></p>
      </div>
    </div>
  </div>

  <div class="card">
    <h2>2. Review, edit and push</h2>
    <div class="row" style="margin-bottom:10px">
      <span id="summary"></span>
      <span class="spacer"></span>
      <button id="btn-blank">Add blank row</button>
      <button id="btn-clear">Clear table</button>
      <button id="btn-savecsv">Save table as CSV</button>
      <button id="btn-check">Check selected</button>
      <button id="btn-push" class="primary">Push selected</button>
      <button id="btn-log" disabled>Save push results</button>
    </div>
    <div class="row" style="margin-bottom:10px">
      <label>TM server for all displays <input type="text" id="bulk-server" size="16" placeholder="20 or 10.0.0.20"></label>
      <button id="btn-bulk-server">Apply to all rows</button>
      <span class="muted" id="bulk-msg"></span>
    </div>
    <div id="pw-block">
      <div><b>Tournament Manager password.</b> It is required to push. Enter it once per server. It is kept only in this page's memory: never saved, and never put in downloads.</div>
      <div class="row" style="margin-top:8px"><label>Add another server <input type="text" id="add-server" size="16" placeholder="20 or 10.0.0.20"></label>
        <button id="btn-add-server">Add server</button><span class="muted" id="server-msg"></span></div>
      <div id="pw-list"></div>
    </div>
    <div class="scroll">
      <table class="edit">
        <thead><tr>
          <th><input type="checkbox" id="selall" checked title="Select all"></th>
          <th>#</th><th>IP</th><th>HDMI</th><th>Display Name</th><th>Type</th>
          <th>Field Set ID</th><th>Field ID</th><th>Pit Display ID</th><th>Server</th><th>Overlay</th><th>Key Color</th>
          <th>On the display now</th><th>Status</th><th></th>
        </tr></thead>
        <tbody id="tbody"></tbody>
      </table>
    </div>
    <p class="muted">Every cell can be edited. Grey cells don't apply to the chosen Type. "Check selected" reads each display and
      compares it with the table; nothing is changed on a display until you click "Push selected".</p>
  </div>
</main>
<footer>Runs only on this computer. Closing this window quits the app.</footer>

<script>
const $ = s => document.querySelector(s);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const same = (a, b) => String(a ?? "").toLowerCase() === String(b ?? "").toLowerCase();
const TYPES = {1:'Audience', 2:'Pit', 3:'Field'};
const TYPE_LIST = ['Audience', 'Pit', 'Field'];
const LABELS = {displayname:'display name', server:'server', pw:'password', displaytype:'type', fieldsetid:'field set ID',
                fieldid:'field ID', pitdisplayid:'pit display ID', overlay:'overlay', keycolor:'key color'};

let rows = [], found = [], log = [], runNote = '', working = false;
const pwBy = {}, noPw = {};          // Tournament Manager passwords typed this session (memory only)

async function api(path, body) {
  try {
    const r = await fetch(path, {method:'POST', headers:{'Content-Type':'application/json','X-TM':'1'}, body:JSON.stringify(body || {})});
    return await r.json();
  } catch (e) {
    return {error: 'Lost connection to the app. It may have been closed: start it again.'};
  }
}
function csvQuote(v) { v = String(v ?? ''); return /[",\n\r]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; }
function download(name, lines) {
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([lines.map(l => l.map(csvQuote).join(',')).join('\r\n') + '\r\n'], {type:'text/csv'}));
  a.download = name; document.body.appendChild(a); a.click(); a.remove();
}

/* ---------- describing a display's settings ---------- */
function targetOf(c) {
  const t = TYPES[c.displaytype] || '?';
  if (t === 'Audience') return `Field Set ${c.fieldsetid}`;
  if (t === 'Pit') return `Pit Display ${c.pitdisplayid}`;
  return `Field Set ${c.fieldsetid} / Field ${c.fieldid}`;
}
const describeCur = c => `${c.displayname} - ${TYPES[c.displaytype] || '?'}: ${targetOf(c)}${c.overlay ? ' (overlay on)' : ''}`;
const diffKeys = (payload, cur) => Object.keys(payload).filter(k => !same(cur[k], payload[k]));

/* ---------- the row model ---------- */
function blankRow(o) {
  return Object.assign({ip:'', hdmi:'1', name:'', type:'', fieldset:'', field:'', pit:'', server:'', password:'', overlay:false,
    keycolor:'#00ff00', selected:true, dirty:false, problem:null, payload:null, target:'', config:null, error:'', busy:'', pushed:false,
    showDetails:false}, o || {});
}
function fromExport(x, config) {
  const t = TYPE_LIST.find(n => n.toLowerCase() === String(x.Type || '').trim().toLowerCase());
  return blankRow({ip:x.IP || '', hdmi:String(x.HDMI || '1'), name:x.Name || '', type:t || x.Type || '', fieldset:x.FieldSet ?? '',
    field:x.Field ?? '', pit:x.PitID ?? '', server:x.Server || '', password:x.Password || '',
    overlay:String(x.Overlay).toLowerCase() === 'true', keycolor:x.KeyColor || '#00ff00', config:config || null});
}
const toExport = r => ({IP:r.ip.trim(), HDMI:String(r.hdmi), Name:r.name, Type:r.type, FieldSet:String(r.fieldset), Field:String(r.field),
  PitID:String(r.pit), Server:r.server, Password:r.password, Overlay:r.overlay ? 'true' : 'false', KeyColor:r.keycolor});
const exists = (ip, hdmi) => rows.some(r => r.ip.trim() === ip && String(r.hdmi) === String(hdmi));

/* ---------- status wording (one place, used everywhere) ---------- */
function effectivePw(r) { return r.password || pwBy[r.server.trim()] || ''; }
function diffOf(r) {
  if (!r.payload || !r.config) return null;
  const p = Object.assign({}, r.payload);
  if (!p.pw) { const e = effectivePw(r); if (e) p.pw = e; else delete p.pw; }
  return diffKeys(p, r.config);
}
function statusOf(r) {
  if (r.busy) return [r.busy, 'busy'];
  if (r.problem) return ['Fix: ' + r.problem, 'bad'];
  if (r.error) return [r.error, 'bad'];
  const d = diffOf(r);
  if (d) return d.length ? ['Will change: ' + d.map(k => LABELS[k] || k).join(', '), 'warn']
                         : [r.pushed ? 'Done - verified' : 'Matches the display', 'ok'];
  return ['Not checked yet', 'gray'];
}

/* ---------- the table ---------- */
function sel(key, options, value, blank) {
  const list = options.slice();
  if (value !== '' && !list.includes(value)) list.push(value);          // keep odd imported values visible
  return `<select data-k="${key}">${blank ? '<option value="">Choose...</option>' : ''}` +
         list.map(o => `<option ${o === value ? 'selected' : ''}>${esc(o)}</option>`).join('') + '</select>';
}
function rowHtml(r, i) {
  const t = k => `value="${esc(r[k])}"`;
  return `<tr data-row="${i}">` +
    `<td><input type="checkbox" data-k="selected"></td><td class="n">${i + 1}</td>` +
    `<td><input type="text" class="ip" data-k="ip" ${t('ip')} placeholder="10.0.0.145"></td>` +
    `<td>${sel('hdmi', ['1', '2'], String(r.hdmi))}</td>` +
    `<td><input type="text" class="name" data-k="name" ${t('name')}></td>` +
    `<td>${sel('type', TYPE_LIST, r.type, true)}</td>` +
    `<td><input type="text" class="num" data-k="fieldset" ${t('fieldset')}></td>` +
    `<td><input type="text" class="num" data-k="field" ${t('field')}></td>` +
    `<td><input type="text" class="num" data-k="pit" ${t('pit')}></td>` +
    `<td><input type="text" class="ip" data-k="server" ${t('server')} placeholder="10.0.0.20"></td>` +
    `<td class="c"><input type="checkbox" data-k="overlay"></td>` +
    `<td><input type="color" data-k="keycolor" ${t('keycolor')}></td>` +
    `<td class="cur"></td><td class="status"></td>` +
    `<td><button class="link" data-act="details">${r.showDetails ? 'Hide details' : 'Details'}</button>` +
    `<button class="link" data-act="del">Remove</button></td></tr>`;
}
function buildTable() {
  const tb = $('#tbody');
  if (!rows.length) {
    tb.innerHTML = '<tr><td colspan="15" class="muted" style="padding:14px">No displays yet. Add some above, or use "Add blank row".</td></tr>';
  } else {
    tb.innerHTML = rows.map((r, i) => rowHtml(r, i) + (r.showDetails && r.payload
      ? `<tr><td></td><td></td><td colspan="13"><div class="muted">Will send to http://${esc(r.ip.trim())}/api/config/${parseInt(r.hdmi, 10) - 1}</div>` +
        `<pre>${esc(JSON.stringify(Object.assign({}, r.payload, {pw: r.payload.pw ? '********' : (effectivePw(r) ? '********' : '')}), null, 2))}</pre></td></tr>` : '')).join('');
  }
  refreshAll();
}
function updateRow(i) {
  const tr = $(`#tbody tr[data-row="${i}"]`); if (!tr) return;
  const r = rows[i], q = k => tr.querySelector(`[data-k="${k}"]`);
  const set = r.type === 'Audience' || r.type === 'Field';
  q('fieldset').disabled = !set; q('field').disabled = r.type !== 'Field'; q('pit').disabled = r.type !== 'Pit';
  q('keycolor').disabled = !r.overlay;
  q('overlay').checked = r.overlay;
  q('selected').checked = r.selected && !r.problem; q('selected').disabled = !!r.problem;
  const [text, cls] = statusOf(r);
  const st = tr.querySelector('.status'); st.textContent = text; st.className = 'status ' + cls;
  tr.querySelector('.cur').textContent = r.config ? describeCur(r.config) : '';
}
function selectedIdx() { return rows.map((r, i) => (r.selected && !r.problem) ? i : -1).filter(i => i >= 0); }
function updateSummary() {
  const bad = rows.filter(r => r.problem).length;
  $('#summary').textContent = rows.length
    ? `${rows.length} display(s): ${rows.length - bad} ready` + (bad ? `, ${bad} need fixing` : '') + `, ${selectedIdx().length} selected` + (runNote ? ' - ' + runNote : '')
    : '';
  $('#btn-log').disabled = log.length === 0;
}
function refreshAll() { rows.forEach((_, i) => updateRow(i)); updateSummary(); renderPw(); }

/* ---------- validation (done by the app, so the rules match push.py) ---------- */
let vTimer = null, vSeq = 0;
function scheduleValidate() { clearTimeout(vTimer); vTimer = setTimeout(validateNow, 250); }
async function validateNow() {
  clearTimeout(vTimer);
  const seq = ++vSeq;
  if (!rows.length) { refreshAll(); return; }
  const res = await api('/api/validate', {rows: rows.map(toExport)});
  if (seq !== vSeq) return;                                              // a newer edit is already being checked
  if (res.error) { rows.forEach(r => { r.problem = res.error; }); refreshAll(); return; }
  res.results.forEach((x, i) => { rows[i].problem = x.problem; rows[i].payload = x.payload; rows[i].target = x.target || ''; });
  refreshAll();
}

/* ---------- editing ---------- */
function onEdit(el, finished) {
  const tr = el.closest('tr'); if (!tr || !el.dataset.k) return;
  const i = +tr.dataset.row, r = rows[i], k = el.dataset.k;
  if (finished && (k === 'ip' || k === 'server')) { const f = fullIp(el.value); if (f !== el.value) el.value = f; }
  const v = el.type === 'checkbox' ? el.checked : el.value;
  if (r[k] === v) return;
  r[k] = v;
  if (k === 'selected') { updateSummary(); renderPw(); return; }
  r.error = ''; r.pushed = false; r.dirty = true; runNote = '';
  updateRow(i); updateSummary(); scheduleValidate();
  if (k === 'server' && finished) renderPw();
}
$('#tbody').addEventListener('input', e => onEdit(e.target));
$('#tbody').addEventListener('change', e => onEdit(e.target, true));
$('#tbody').addEventListener('click', e => {
  const act = e.target.dataset.act; if (!act) return;
  const i = +e.target.closest('tr').dataset.row;
  if (act === 'details') { rows[i].showDetails = !rows[i].showDetails; buildTable(); }
  if (act === 'del') { if (locked()) return; rows.splice(i, 1); buildTable(); validateNow(); }
});
$('#selall').addEventListener('change', e => { rows.forEach(r => { r.selected = e.target.checked; }); refreshAll(); });
function applyServer() {
  if (locked()) return;
  const box = $('#bulk-server'), msg = $('#bulk-msg'), v = fullIp(box.value);
  if (!v) { msg.className = 'muted bad'; msg.textContent = 'Type the server address first.'; return; }
  if (!rows.length) { msg.className = 'muted bad'; msg.textContent = 'There are no rows yet.'; return; }
  box.value = v;
  rows.forEach(r => { if (r.server !== v) { r.server = v; r.error = ''; r.pushed = false; r.dirty = true; } });
  document.querySelectorAll('#tbody [data-k="server"]').forEach(el => { el.value = v; });
  msg.className = 'muted ok'; msg.textContent = `Server set to ${v} on ${rows.length} row(s).`;
  runNote = ''; refreshAll(); scheduleValidate();
}
$('#btn-bulk-server').addEventListener('click', applyServer);
$('#bulk-server').addEventListener('keydown', e => { if (e.key === 'Enter') applyServer(); });
$('#btn-blank').addEventListener('click', () => {
  const last = rows[rows.length - 1];
  rows.push(blankRow({server: last ? last.server : '', password: last ? last.password : '', dirty: true}));
  buildTable(); validateNow();
  const ip = $(`#tbody tr[data-row="${rows.length - 1}"] [data-k="ip"]`); if (ip) ip.focus();
});
$('#btn-clear').addEventListener('click', () => {
  if (rows.length && confirm('Remove every display from the table?')) { rows = []; runNote = ''; buildTable(); }
});
$('#btn-savecsv').addEventListener('click', () => {
  const cols = ['IP','HDMI','Name','Type','FieldSet','Field','PitID','Server','Password','Overlay','KeyColor'];
  download('displays.csv', [cols, ...rows.map(r => { const x = toExport(r); x.Password = ''; return cols.map(c => x[c]); })]);
});

/* ---------- Tournament Manager password prompt ---------- */
let pwKey = null;
function serversNeedingPw() {                 // selected rows that have no password of their own
  const s = new Set();
  selectedIdx().forEach(i => { if (!rows[i].password) s.add(rows[i].server.trim()); });
  return [...s].filter(Boolean).sort();
}
const extraServers = [];                       // servers added by hand, before any row uses them
function serversShown() {                      // every server in the table plus the ones added by hand
  return [...new Set(rows.map(r => r.server.trim()).concat(extraServers).filter(Boolean))].sort();
}
function renderPw() {
  const servers = serversShown(), key = servers.join('|'), list = $('#pw-list');
  if (key === pwKey) return;
  pwKey = key;
  $('#pw-block').classList.remove('flash');
  list.innerHTML = servers.length ? servers.map(s => `<div class="pwrow"><span>TM server <b>${esc(s)}</b></span>` +
      `<input type="password" data-pw="${esc(s)}" value="${esc(pwBy[s] || '')}" placeholder="TM password" ${noPw[s] ? 'disabled' : ''}>` +
      `<label><input type="checkbox" data-nopw="${esc(s)}" ${noPw[s] ? 'checked' : ''}> This server has no password</label></div>`).join('')
    : '<div class="muted" style="margin-top:6px">No servers yet. Add one above, or set it in the table.</div>';
}
function addServer() {
  const box = $('#add-server'), msg = $('#server-msg'), v = fullIp(box.value);
  if (!v) { msg.className = 'muted bad'; msg.textContent = 'Type a server address first.'; return; }
  if (!/^\d{1,3}(\.\d{1,3}){3}(:\d+)?$/.test(v)) { msg.className = 'muted bad'; msg.textContent = `'${v}' is not a valid address (for example 10.0.0.20).`; return; }
  if (!extraServers.includes(v)) extraServers.push(v);
  box.value = ''; msg.className = 'muted ok'; msg.textContent = `Added ${v}.`;
  renderPw();
  const pw = $(`#pw-list input[data-pw="${CSS.escape(v)}"]`); if (pw) pw.focus();
}
$('#btn-add-server').addEventListener('click', addServer);
$('#add-server').addEventListener('keydown', e => { if (e.key === 'Enter') addServer(); });
$('#pw-block').addEventListener('input', e => {
  $('#pw-block').classList.remove('flash');
  if (e.target.dataset.pw !== undefined) { pwBy[e.target.dataset.pw] = e.target.value; rows.forEach((_, i) => updateRow(i)); }
});
$('#pw-block').addEventListener('change', e => {
  const s = e.target.dataset.nopw; if (s === undefined) return;
  noPw[s] = e.target.checked; $('#pw-block').classList.remove('flash');
  const box = $(`#pw-block input[data-pw="${CSS.escape(s)}"]`); if (box) box.disabled = e.target.checked;
});

/* ---------- adding displays: CSV ---------- */
async function loadCsv(name, text) {
  if (locked()) return;
  const res = await api('/api/parse', {text}), msg = $('#csv-msg');
  if (res.error) { msg.textContent = res.error; msg.className = 'bad'; return; }
  if (rows.length && !confirm(`Replace the ${rows.length} display(s) in the table with the ${res.rows.length} from ${name}?`)) return;
  rows = res.rows.map(x => fromExport(x)); runNote = '';
  msg.textContent = `Loaded ${name}: ${rows.length} display(s).`; msg.className = 'muted ok';
  buildTable(); validateNow();
}
$('#file').addEventListener('change', async e => {
  const f = e.target.files[0]; if (f) await loadCsv(f.name, await f.text()); e.target.value = '';
});
const drop = $('#drop');
['dragenter', 'dragover'].forEach(ev => drop.addEventListener(ev, e => { e.preventDefault(); drop.classList.add('over'); }));
['dragleave', 'drop'].forEach(ev => drop.addEventListener(ev, e => { e.preventDefault(); drop.classList.remove('over'); }));
drop.addEventListener('drop', async e => { const f = e.dataTransfer.files[0]; if (f) await loadCsv(f.name, await f.text()); });

/* ---------- adding displays: network search and IP ---------- */
function prefixValue() {
  let p = $('#prefix').value.trim();
  try { localStorage.setItem('tmPrefix', p); } catch (e) {}
  return p && !p.endsWith('.') ? p + '.' : p;
}
function fullIp(v) {                       // "145" -> "10.0.0.145"; anything else is left alone
  v = String(v).trim();
  return /^\d{1,3}$/.test(v) ? prefixValue() + v : v;
}
function renderFound() {
  $('#found-wrap').hidden = found.length === 0;
  $('#found-body').innerHTML = found.map((f, i) =>
    `<tr><td><input type="checkbox" data-f="${i}" ${f.pick ? 'checked' : ''} ${f.already ? 'disabled' : ''}></td><td>${esc(f.ip)}</td><td>${esc(f.hdmi)}</td>` +
    `<td>${esc(f.config.displayname)}</td><td>${esc(TYPES[f.config.displaytype] || '?')}</td>` +
    `<td class="muted">${f.already ? 'in the table' : ''}</td></tr>`).join('');
}
$('#found-body').addEventListener('change', e => { if (e.target.dataset.f !== undefined) found[+e.target.dataset.f].pick = e.target.checked; });
$('#btn-scan').addEventListener('click', async () => {
  const msg = $('#scan-msg'), btn = $('#btn-scan'), prefix = prefixValue();
  const start = parseInt($('#from').value, 10) || 1, end = parseInt($('#to').value, 10) || 254;
  btn.disabled = true; btn.textContent = 'Searching...'; msg.className = 'muted busy'; msg.textContent = `Searching ${prefix}${start} to ${prefix}${end}...`;
  const res = await api('/api/scan', {prefix, start, end});
  btn.disabled = false; btn.textContent = 'Search';
  if (res.error) { msg.className = 'muted bad'; msg.textContent = res.error; found = []; renderFound(); return; }
  found = [];
  res.found.forEach(d => d.outputs.forEach(o => {
    const already = exists(d.ip, o.hdmi);
    found.push({ip:d.ip, hdmi:o.hdmi, config:o.config, row:o.row, already, pick:!already});
  }));
  msg.className = found.length ? 'muted ok' : 'muted warn';
  msg.textContent = found.length ? `Found ${found.length} display output(s).`
    : 'No displays found. Check that this computer is on the displays\' network and the Pis are powered on.';
  renderFound();
});
function addDeviceRows(list) {
  list.forEach(x => rows.push(fromExport(x.row, x.config)));
  runNote = ''; buildTable(); validateNow();
}
$('#btn-addfound').addEventListener('click', () => {
  if (locked()) return;
  const add = found.filter(f => f.pick && !f.already);
  if (!add.length) { $('#scan-msg').className = 'muted warn'; $('#scan-msg').textContent = 'Tick at least one display to add.'; return; }
  addDeviceRows(add);
  add.forEach(f => { f.already = true; f.pick = false; });
  $('#scan-msg').className = 'muted ok'; $('#scan-msg').textContent = `Added ${add.length} display(s) to the table.`;
  renderFound();
});
async function addByIp() {
  if (locked()) return;
  const raw = $('#add-ip').value.trim(), msg = $('#ip-msg'); if (!raw) return;
  const ip = fullIp(raw);
  msg.className = 'muted busy'; msg.textContent = `Reading ${ip}...`;
  const res = await api('/api/read', {targets: [{ip, hdmi:1}, {ip, hdmi:2}]});
  if (res.error) { msg.className = 'muted bad'; msg.textContent = res.error; return; }
  const good = res.results.filter(x => x.ok && !exists(x.ip, x.hdmi));
  if (!good.length) {
    const dup = res.results.some(x => x.ok);
    msg.className = 'muted bad';
    msg.textContent = dup ? `${ip} is already in the table.` : `Can't reach ${ip}: ${res.results[0].error}`;
    return;
  }
  addDeviceRows(good);
  msg.className = 'muted ok'; msg.textContent = `Added ${good.length} display output(s) from ${ip}.`;
  $('#add-ip').value = '';
}
$('#btn-addip').addEventListener('click', addByIp);
$('#add-ip').addEventListener('keydown', e => { if (e.key === 'Enter') addByIp(); });

/* ---------- check and push ---------- */
function setBusy(on) { working = on; ['#btn-check', '#btn-push', '#btn-blank', '#btn-clear'].forEach(s => $(s).disabled = on); }
const locked = () => { if (working) alert('Please wait for the current check or push to finish.'); return working; };

async function runCheck() {
  await validateNow();
  const idx = selectedIdx();
  if (!idx.length) { alert('Select at least one display first.'); return; }
  idx.forEach(i => { rows[i].busy = 'Checking...'; rows[i].error = ''; }); refreshAll();
  const res = await api('/api/read', {targets: idx.map(i => ({ip: rows[i].ip.trim(), hdmi: rows[i].hdmi}))});
  idx.forEach(i => { rows[i].busy = ''; });
  idx.forEach((i, k) => {
    const r = rows[i], x = res.results && res.results[k];
    if (!x) { r.error = "Can't check: " + (res.error || 'unknown error'); return; }
    if (x.ok) { r.config = x.config; r.pushed = false; }
    else { r.config = null; r.error = "Can't reach: " + x.error; }
  });
}

async function pushOne(i) {
  const r = rows[i], s = r.server.trim();
  r.busy = 'Pushing...'; r.error = ''; updateRow(i);
  const res = await api('/api/push', {row: toExport(r), password: pwBy[s] || '', no_password: !!noPw[s]});
  r.busy = '';
  const stamp = new Date().toLocaleString();
  if (res.ok) { r.config = res.config; r.pushed = true; r.dirty = false; log.push([stamp, r.ip.trim(), r.hdmi, r.name, 'OK', '']); }
  else { const m = res.error || 'unknown error'; r.error = 'Failed: ' + m; log.push([stamp, r.ip.trim(), r.hdmi, r.name, 'FAIL', m]); }
  updateRow(i);
}
async function runPush() {
  await validateNow();
  const idx = selectedIdx();
  if (!idx.length) { alert('Select at least one display first.'); return; }
  const missing = serversNeedingPw().filter(s => !pwBy[s] && !noPw[s]);
  if (missing.length) {
    const blk = $('#pw-block'); blk.classList.add('flash'); blk.scrollIntoView({block:'center'});
    const box = blk.querySelector('#pw-list input[type=password]:not(:disabled)'); if (box) box.focus();
    alert(`Enter the Tournament Manager password for: ${missing.join(', ')}\n(or tick "This server has no password").`);
    return;
  }
  if (!confirm(`Push the table's settings to ${idx.length} display output(s)?`)) return;
  // Outputs on the same Pi go one after another; different Pis go in parallel.
  const groups = {};
  idx.forEach(i => { (groups[rows[i].ip.trim()] = groups[rows[i].ip.trim()] || []).push(i); });
  const queue = Object.values(groups);
  const worker = async () => { while (queue.length) { for (const i of queue.shift()) await pushOne(i); } };
  await Promise.all([worker(), worker(), worker(), worker()]);
  const ok = idx.filter(i => rows[i].pushed && !rows[i].error).length;
  runNote = `pushed: ${ok} done, ${idx.length - ok} failed`;
}
// Lock the table while a check or push runs, so rows can't move underneath it.
async function guarded(fn) {
  if (working) return;
  setBusy(true);
  try { await fn(); } finally { setBusy(false); refreshAll(); }
}
$('#btn-check').addEventListener('click', () => guarded(runCheck));
$('#btn-push').addEventListener('click', () => guarded(runPush));
$('#btn-log').addEventListener('click', () => download('push_results.csv', [['Time', 'IP', 'HDMI', 'Display Name', 'Result', 'Detail'], ...log]));

/* ---------- keeping the app and this window in step ---------- */
const sid = Math.random().toString(36).slice(2) + Date.now().toString(36);
// One connection stays open while this window is open. When the window closes the app notices and quits;
// if the app stops, the connection drops and the banner appears.
const link = new EventSource('/api/events?sid=' + sid);
link.onopen = () => { $('#lost').hidden = true; };
link.onerror = () => { if (!window.__quitting) $('#lost').hidden = false; };
// Warn before closing if there are edits that have not been pushed.
window.addEventListener('beforeunload', e => { if (rows.some(r => r.dirty)) { e.preventDefault(); e.returnValue = ''; } });

/* ---------- start-up ---------- */
$('#btn-quit').addEventListener('click', async () => {
  if (!confirm('Stop the app? You can start it again any time.')) return;
  window.__quitting = true;
  await api('/api/quit');
  document.body.innerHTML = '<p style="padding:40px;font-family:sans-serif">The app has stopped. You can close this window.</p>';
  window.close();
});
(async () => {
  buildTable();
  let saved = ''; try { saved = localStorage.getItem('tmPrefix') || ''; } catch (e) {}
  const info = await api('/api/info');
  const prefixes = info.prefixes || [];
  $('#prefix').value = saved || prefixes[0] || '10.0.0.';
  if (prefixes.length) {
    $('#detected').innerHTML = 'This computer is on: ' + prefixes.map(p => `<button class="link" data-p="${esc(p)}">${esc(p)}</button>`).join(' ');
    $('#detected').addEventListener('click', e => { if (e.target.dataset.p) $('#prefix').value = e.target.dataset.p; });
  }
})();
</script>
</body>
</html>
"""
