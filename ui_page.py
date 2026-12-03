"""The single web page served by app.py (kept as a Python string so the .exe needs no extra files)."""

PAGE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Tournament Manager Display Configurator Tool</title>
<link rel="icon" type="image/png" href="data:image/png;base64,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">
<style>
  :root { --navy:#1f3864; --line:#d9d9d9; --ok:#1b7f3b; --bad:#b3261e; --warn:#9a6700; --bg:#f6f7f9; }
  * { box-sizing: border-box; }
  body { font-family: "Segoe UI", Arial, sans-serif; margin: 0; background: var(--bg); color: #222; font-size: 14px; }
  header { background: var(--navy); color: #fff; padding: 12px 24px; display: flex; align-items: center; gap: 14px; }
  header h1 { font-size: 18px; margin: 0; font-weight: 600; }
  header .ver { opacity: .7; font-size: 12px; }
  .spacer { flex: 1; }
  main { max-width: 1700px; margin: 14px auto; padding: 0 16px; }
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
  table.edit { font-size: 13px; }
  table.edit th { font-size: 12px; white-space: normal; vertical-align: bottom; }
  table.edit td, table.edit th { padding: 4px 3px; }
  table.edit input.ip { width: 122px; } table.edit input.name { width: 140px; } table.edit input.num { width: 52px; }
  table.edit select { max-width: 96px; }
  table.edit td.n { color: #888; text-align: right; width: 22px; }
  table.edit td.c { text-align: center; white-space: nowrap; }
  table.edit td.ov input[type=color] { width: 26px; height: 22px; margin-left: 4px; vertical-align: middle; }
  td.status { min-width: 190px; }
  td.status .st { font-weight: 600; }
  td.status .cur { font-size: 12px; color: #666; }
  td.status .link { font-size: 12px; padding: 0; }
  button.del { border: 0; background: none; color: #999; padding: 2px 6px; font-size: 14px; }
  button.del:hover:not(:disabled) { background: #fdecea; color: var(--bad); }
  tr.empty button.del, tr.empty .link, tr.empty input[data-k=selected], tr.empty input[data-k=overlay], tr.empty input[type=color] { visibility: hidden; }
  tr.empty td.n { visibility: hidden; }
  tr.empty input, tr.empty select { background: #fafbfc; }
  th.sort { cursor: pointer; user-select: none; } th.sort:hover { background: #e2e7f0; }
  th.sort .arrow { color: var(--navy); font-size: 11px; }
  .tabs { display: flex; gap: 4px; margin-left: 8px; }
  .tab { border-radius: 16px; padding: 4px 14px; }
  .tab.on { background: var(--navy); color: #fff; border-color: var(--navy); }
  .tab.on:hover:not(:disabled) { background: var(--navy); }
  .panel { min-height: 54px; }
  .found-scroll { max-height: 170px; overflow: auto; margin-top: 8px; }
  .bar { margin: 4px 0 8px; }
  .hint { color: #666; font-size: 12px; margin: 0 0 8px; }
  .scroll { overflow-x: auto; }
  .ok { color: var(--ok); } .bad { color: var(--bad); } .warn { color: var(--warn); } .busy { color: #555; font-style: italic; } .gray { color: #777; font-weight: 400; }
  pre { background: #f3f4f7; padding: 8px; border-radius: 6px; margin: 4px 0; font-size: 12px; white-space: pre-wrap; }
  #pw-block { border: 1px solid #e3c36a; background: #fff8e1; border-radius: 8px; padding: 8px 12px; margin: 0 0 10px; }
  #pw-block.flash { border-color: var(--bad); background: #fdecea; }
  input[type=password]::-ms-reveal, input[type=password]::-ms-clear { display: none; }   /* the browser's own eye vanishes after one use; we draw ours */
  .pwwrap { position: relative; display: inline-block; }
  .pwwrap input { padding-right: 32px; }
  button.eye { position: absolute; right: 2px; top: 50%; transform: translateY(-50%); border: 0; background: none; padding: 2px 5px; color: #555; line-height: 0; }
  button.eye:hover { color: var(--navy); background: none !important; }
  button.eye .off { display: none; } button.eye.on .off { display: inline; } button.eye.on .open { display: none; }
  .pwrow.need input[data-pw] { border-color: var(--bad); background: #fdecea; }
  .bang { display: none; width: 20px; height: 20px; line-height: 20px; border-radius: 50%; background: var(--bad); color: #fff; font-weight: 700; text-align: center; }
  .pwrow.need .bang { display: inline-block; }
  #pw-warn { color: var(--bad); font-weight: 600; margin: 6px 0 0; }
  .pwrow { display: flex; align-items: center; gap: 10px; margin: 6px 0 2px; flex-wrap: wrap; }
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
    <div class="row" style="margin-bottom:8px">
      <h2 style="margin:0">1. Add displays</h2>
      <div class="tabs">
        <button class="tab on" data-tab="net">From the network</button>
        <button class="tab" data-tab="ip">By IP address</button>
        <button class="tab" data-tab="csv">From a CSV file</button>
      </div>
      <span class="spacer"></span>
      <label>Network prefix <input type="text" id="prefix" value="10.0.0." size="11"></label>
      <span class="muted" id="detected"></span>
    </div>

    <div class="panel" data-panel="net">
      <div class="row">
        <button id="btn-scan" class="primary">Search</button>
        <label>Addresses <input type="text" id="from" value="1" size="3"> to <input type="text" id="to" value="254" size="3"></label>
        <span class="muted">Looks for displays on the network above. No sheet needed.</span>
        <span class="muted" id="scan-msg"></span>
      </div>
      <div id="found-wrap" hidden>
        <div class="found-scroll"><table><thead><tr><th></th><th>IP</th><th>HDMI</th><th>Display Name</th><th>Type</th><th></th></tr></thead>
          <tbody id="found-body"></tbody></table></div>
        <div class="row" style="margin-top:8px"><button id="btn-addfound">Add selected to the table</button></div>
      </div>
    </div>

    <div class="panel" data-panel="ip" hidden>
      <div class="row"><input type="text" id="add-ip" style="width:180px" placeholder="145 or 10.0.0.145"><button id="btn-addip">Add</button>
        <span class="muted">Reads the display and adds it to the table. A last number on its own uses the prefix above.</span>
        <span class="muted" id="ip-msg"></span></div>
    </div>

    <div class="panel" data-panel="csv" hidden>
      <div class="row">
        <div id="drop" class="drop" style="padding:8px 14px">Choose the sheet's Export CSV or drop it here &nbsp;<input type="file" id="file" accept=".csv,text/csv"></div>
        <span class="muted" id="csv-msg"></span>
      </div>
    </div>
  </div>

  <div class="card">
    <h2>2. Review, edit and send</h2>

    <div id="pw-block">
      <div class="row">
        <b>Tournament Manager password</b>
        <span class="muted">Required to send. Kept only in this page's memory: never saved, never put in downloads.</span>
        <span class="muted"><i>Displays don't report their password, so it is sent but not checked.</i></span>
      </div>
      <div id="pw-warn" hidden></div>
      <div id="pw-list"></div>
      <div class="row" style="margin-top:6px">
        <input type="text" id="add-server" style="width:210px" placeholder="Add server: 20 or 10.0.0.20">
        <button id="btn-add-server">Add server</button><span class="muted" id="server-msg"></span>
      </div>
    </div>

    <div class="row bar">
      <span id="summary"></span>
      <span class="spacer"></span>
      <button class="link" id="btn-savecsv">Save table as CSV</button>
      <button class="link" id="btn-clear">Clear table</button>
      <button class="link" id="btn-log" hidden>Download results</button>
      <button id="btn-check" title="Reads the ticked displays and shows what would change. Changes nothing.">Check displays</button>
      <button id="btn-push" class="primary" title="Writes the table's settings to the ticked displays.">Send settings to displays</button>
    </div>
    <p class="hint"><b>Check displays</b> reads the ticked rows and shows what would change. It changes nothing.
      <b>Send settings</b> writes the table's values to those displays. Type in the empty row at the bottom to add a display. Click a column heading to sort the rows.</p>

    <div class="scroll">
      <table class="edit">
        <thead><tr>
          <th></th><th><input type="checkbox" id="selall" checked title="Tick or untick every row"></th>
          <th>#</th><th class="sort" data-sort="ip">IP</th><th class="sort" data-sort="hdmi">HDMI</th><th class="sort" data-sort="name">Display Name</th><th class="sort" data-sort="type">Type</th>
          <th class="sort" data-sort="fieldset">Field Set ID</th><th class="sort" data-sort="field">Field ID</th><th class="sort" data-sort="pit">Pit Display ID</th><th class="sort" data-sort="server">Server</th><th>Overlay &amp; key color</th>
          <th class="sort" data-sort="status">Status</th>
        </tr></thead>
        <tbody id="tbody"></tbody>
      </table>
    </div>
    <p class="muted">Every cell can be edited. Grey cells don't apply to the chosen Type. Nothing is changed on a display until you click "Send settings".</p>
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
    showDetails:false, pwNote:''}, o || {});
}
function fromExport(x, config) {
  const t = TYPE_LIST.find(n => n.toLowerCase() === String(x.Type || '').trim().toLowerCase());
  return blankRow({ip:x.IP || '', hdmi:String(x.HDMI || '1'), name:x.Name || '', type:t || x.Type || '', fieldset:x.FieldSet ?? '',
    field:x.Field ?? '', pit:x.PitID ?? '', server:x.Server || '', password:x.Password || '',
    overlay:String(x.Overlay).toLowerCase() === 'true', keycolor:x.KeyColor || '#00ff00', config:config || null});
}
const toExport = r => ({IP:r.ip.trim(), HDMI:String(r.hdmi), Name:r.name, Type:r.type, FieldSet:String(r.fieldset), Field:String(r.field),
  PitID:String(r.pit), Server:r.server, Password:r.password, Overlay:r.overlay ? 'true' : 'false', KeyColor:r.keycolor});
const isEmpty = r => !(String(r.ip).trim() || String(r.name).trim() || r.type || String(r.fieldset).trim() || String(r.field).trim() || String(r.pit).trim());
function newRow() {                          // the empty row kept at the bottom; it copies the server of the row above
  const last = [...rows].reverse().find(r => !isEmpty(r));
  return blankRow({server: last ? last.server : (extraServers[0] || ''), password: last ? last.password : ''});
}
function ensureTrailing() { rows = rows.filter(r => !isEmpty(r)); rows.push(newRow()); }
const exists = (ip, hdmi) => rows.some(r => r.ip.trim() === ip && String(r.hdmi) === String(hdmi));

/* ---------- status wording (one place, used everywhere) ---------- */
function effectivePw(r) { return r.password || pwBy[r.server.trim()] || ''; }
function diffOf(r) {
  if (!r.payload || !r.config) return null;
  const p = Object.assign({}, r.payload);
  delete p.pw;                                   // displays don't report their password, so it is never compared
  return diffKeys(p, r.config);
}
function statusOf(r) {
  if (isEmpty(r)) return ['', 'gray'];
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
  return `<tr data-row="${i}"${isEmpty(r) ? ' class="empty"' : ''}>` +
    `<td class="x"><button class="del" data-act="del" title="Remove this row" aria-label="Remove this row">&#10005;</button></td>` +
    `<td class="c"><input type="checkbox" data-k="selected" title="Include this row"></td><td class="n">${i + 1}</td>` +
    `<td><input type="text" class="ip" data-k="ip" ${t('ip')} placeholder="10.0.0.145"></td>` +
    `<td>${sel('hdmi', ['1', '2'], String(r.hdmi))}</td>` +
    `<td><input type="text" class="name" data-k="name" ${t('name')}></td>` +
    `<td>${sel('type', TYPE_LIST, r.type, true)}</td>` +
    `<td><input type="text" class="num" data-k="fieldset" ${t('fieldset')}></td>` +
    `<td><input type="text" class="num" data-k="field" ${t('field')}></td>` +
    `<td><input type="text" class="num" data-k="pit" ${t('pit')}></td>` +
    `<td><input type="text" class="ip" data-k="server" ${t('server')} placeholder="10.0.0.20"></td>` +
    `<td class="c ov"><input type="checkbox" data-k="overlay" title="Overlay on"><input type="color" data-k="keycolor" ${t('keycolor')} title="Key color"></td>` +
    `<td class="status"><div class="st"></div><div class="cur"></div><button class="link" data-act="details">${r.showDetails ? 'Hide details' : 'Details'}</button></td></tr>`;
}
function buildTable() {
  ensureTrailing();
  $('#tbody').innerHTML = rows.map((r, i) => rowHtml(r, i) + (r.showDetails && r.payload
    ? `<tr><td></td><td></td><td></td><td colspan="10"><div class="muted">Will send to http://${esc(r.ip.trim())}/api/config/${parseInt(r.hdmi, 10) - 1}</div>` +
      `<pre>${esc(JSON.stringify(Object.assign({}, r.payload, {pw: r.payload.pw ? '********' : (effectivePw(r) ? '********' : '')}), null, 2))}</pre></td></tr>` : '')).join('');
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
  tr.classList.toggle('empty', isEmpty(r));
  const [text, cls] = statusOf(r);
  const st = tr.querySelector('.st'); st.textContent = text; st.className = 'st ' + cls;
  tr.querySelector('.cur').textContent = r.config && !isEmpty(r) ? 'On the display: ' + describeCur(r.config) : '';
}
function selectedIdx() { return rows.map((r, i) => (r.selected && !r.problem && !isEmpty(r)) ? i : -1).filter(i => i >= 0); }
function updateSummary() {
  const data = rows.filter(r => !isEmpty(r)), bad = data.filter(r => r.problem).length, n = selectedIdx().length;
  $('#summary').textContent = data.length
    ? `${data.length} display(s): ${data.length - bad} ready` + (bad ? `, ${bad} need fixing` : '') + `, ${n} ticked` + (runNote ? ' - ' + runNote : '')
    : 'No displays yet.';
  $('#btn-check').textContent = n ? `Check ${n} display${n === 1 ? '' : 's'}` : 'Check displays';
  $('#btn-push').textContent = n ? `Send settings to ${n} display${n === 1 ? '' : 's'}` : 'Send settings to displays';
  $('#btn-log').hidden = log.length === 0;
}
function refreshAll() { rows.forEach((_, i) => updateRow(i)); updateSummary(); renderPw(); updatePwWarning(); }

/* ---------- validation (done by the app, so the rules match push.py) ---------- */
let vTimer = null, vSeq = 0;
function scheduleValidate() { clearTimeout(vTimer); vTimer = setTimeout(validateNow, 250); }
async function validateNow() {
  clearTimeout(vTimer);
  const seq = ++vSeq;
  rows.forEach(r => { if (isEmpty(r)) { r.problem = null; r.payload = null; } });
  const idx = rows.map((r, i) => isEmpty(r) ? -1 : i).filter(i => i >= 0);
  if (!idx.length) { refreshAll(); return; }
  const res = await api('/api/validate', {rows: idx.map(i => toExport(rows[i]))});
  if (seq !== vSeq) return;                                              // a newer edit is already being checked
  if (res.error) { idx.forEach(i => { rows[i].problem = res.error; }); refreshAll(); return; }
  res.results.forEach((x, k) => { const r = rows[idx[k]]; if (r) { r.problem = x.problem; r.payload = x.payload; r.target = x.target || ''; } });
  refreshAll();
}

/* ---------- sorting: click a column heading ---------- */
let sortKey = '', sortDir = 1;
const ipKey = v => { const m = String(v).trim().match(/^(\d+)\.(\d+)\.(\d+)\.(\d+)(?::(\d+))?$/); return m ? m.slice(1, 6).map(x => +(x || 0)) : null; };
const numKey = v => { const t = String(v).trim(); return t !== '' && !isNaN(t) ? +t : null; };
function sortValue(r, key) {                    // null = blank, always sorted to the bottom
  switch (key) {
    case 'ip': case 'server': return ipKey(r[key]) || (String(r[key]).trim() ? String(r[key]).trim().toLowerCase() : null);
    case 'hdmi': case 'fieldset': case 'field': case 'pit': return numKey(r[key]);
    case 'type': { const n = TYPE_LIST.indexOf(r.type); return n < 0 ? null : n; }
    case 'status': return statusOf(r)[0].toLowerCase() || null;
    default: return String(r[key]).trim() ? String(r[key]).trim() : null;
  }
}
function compareValues(a, b) {
  if (Array.isArray(a) && Array.isArray(b)) { for (let i = 0; i < 5; i++) { if (a[i] !== b[i]) return a[i] - b[i]; } return 0; }
  if (Array.isArray(a)) return -1;
  if (Array.isArray(b)) return 1;
  if (typeof a === 'number' && typeof b === 'number') return a - b;
  return String(a).localeCompare(String(b), undefined, {numeric: true, sensitivity: 'base'});
}
function sortRows(key) {
  if (locked()) return;
  sortDir = (sortKey === key) ? -sortDir : 1; sortKey = key;
  const data = rows.filter(r => !isEmpty(r));
  const dec = data.map((r, i) => ({r, i, v: sortValue(r, key)}));
  dec.sort((x, y) => {
    if (x.v === null || y.v === null) return x.v === y.v ? x.i - y.i : (x.v === null ? 1 : -1);   // blanks last either way
    return (compareValues(x.v, y.v) * sortDir) || x.i - y.i;
  });
  rows = dec.map(d => d.r);
  buildTable();
}
function markSort() {
  document.querySelectorAll('th.sort').forEach(th => {
    const old = th.querySelector('.arrow'); if (old) old.remove();
    if (th.dataset.sort === sortKey) th.insertAdjacentHTML('beforeend', ` <span class="arrow">${sortDir > 0 ? '&#9650;' : '&#9660;'}</span>`);
  });
}
document.querySelector('table.edit thead').addEventListener('click', e => {
  const th = e.target.closest('th.sort'); if (th) { sortRows(th.dataset.sort); markSort(); }
});

/* ---------- editing ---------- */
function onEdit(el, finished) {
  const tr = el.closest('tr'); if (!tr || !el.dataset.k) return;
  const i = +tr.dataset.row, r = rows[i], k = el.dataset.k;
  if (finished && (k === 'ip' || k === 'server')) { const f = fullIp(el.value); if (f !== el.value) el.value = f; }
  const v = el.type === 'checkbox' ? el.checked : el.value;
  if (r[k] === v) return;
  r[k] = v;
  if (k === 'selected') { updateSummary(); renderPw(); updatePwWarning(); return; }
  r.error = ''; r.pushed = false; r.dirty = true; runNote = '';
  updateRow(i); updateSummary(); scheduleValidate();
  if (k === 'server' && finished) { pwKey = null; renderPw(); }
  if (!isEmpty(rows[rows.length - 1])) {                  // the empty row was just used: add a fresh one below it
    rows.push(newRow());
    const j = rows.length - 1;
    $('#tbody').insertAdjacentHTML('beforeend', rowHtml(rows[j], j));
    updateRow(j); updateSummary();
  }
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
$('#btn-clear').addEventListener('click', () => {
  if (rows.some(r => !isEmpty(r)) && confirm('Remove every display from the table?')) { rows = []; runNote = ''; buildTable(); }
});
$('#btn-savecsv').addEventListener('click', () => {
  const cols = ['IP','HDMI','Name','Type','FieldSet','Field','PitID','Server','Password','Overlay','KeyColor'];
  download('displays.csv', [cols, ...rows.filter(r => !isEmpty(r)).map(r => { const x = toExport(r); x.Password = ''; return cols.map(c => x[c]); })]);
});

/* ---------- Tournament Manager password prompt ---------- */
let pwKey = null;
function serversNeedingPw() {                 // selected rows that have no password of their own
  const s = new Set();
  selectedIdx().forEach(i => { if (!rows[i].password) s.add(rows[i].server.trim()); });
  return [...s].filter(Boolean).sort();
}
const showPw = {};                             // which password boxes are showing their text
const extraServers = [];                       // servers added by hand, before any row uses them
function serversShown() {                      // every server used by a row, plus the ones added by hand
  return [...new Set(rows.filter(r => !isEmpty(r)).map(r => r.server.trim()).concat(extraServers).filter(Boolean))].sort();
}
const serverInUse = s => rows.some(r => !isEmpty(r) && r.server.trim() === s);
function rowsDifferFrom(s) { return rows.some(r => !isEmpty(r) && r.server.trim() !== s); }
function renderPw() {
  const servers = serversShown(), list = $('#pw-list');
  const key = servers.map(s => s + (rowsDifferFrom(s) ? '*' : '') + (serverInUse(s) ? '' : '-')).join('|');
  if (key === pwKey) { updatePwWarning(); return; }
  pwKey = key;
  list.innerHTML = servers.length ? servers.map(s => `<div class="pwrow" data-server="${esc(s)}"><span class="bang" title="A password is needed">!</span><span>TM server <b>${esc(s)}</b></span>` +
      `<span class="pwwrap"><input type="${showPw[s] ? 'text' : 'password'}" data-pw="${esc(s)}" value="${esc(pwBy[s] || '')}" placeholder="TM password" style="width:210px" autocomplete="new-password" ${noPw[s] ? 'disabled' : ''}>` +
      `<button type="button" class="eye${showPw[s] ? ' on' : ''}" data-eye="${esc(s)}" title="Show or hide the password" aria-label="Show or hide the password"><svg class="open" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M1 12s4-7 11-7 11 7 11 7-4 7-11 7S1 12 1 12z"/><circle cx="12" cy="12" r="3"/></svg><svg class="off" viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17.9 17.9A10.9 10.9 0 0 1 12 19C5 19 1 12 1 12a18.5 18.5 0 0 1 5.1-5.9M9.9 4.2A9.1 9.1 0 0 1 12 5c7 0 11 7 11 7a18.5 18.5 0 0 1-2.2 3.2M1 1l22 22"/></svg></button></span>` +
      `<label><input type="checkbox" data-nopw="${esc(s)}" ${noPw[s] ? 'checked' : ''}> This server has no password</label>` +
      (rowsDifferFrom(s) ? `<button class="link" data-useall="${esc(s)}" title="Sets the Server column of every row to this server. The password is not copied; each server keeps its own.">Use this server for all displays</button>` : '') +
      (serverInUse(s) ? '' : `<button class="link" data-rmserver="${esc(s)}" title="No display uses this server">Remove</button>`) + `</div>`).join('')
    : '<div class="muted" style="margin-top:4px">No server yet. Type one in the Server column below, or add one here.</div>';
  updatePwWarning();
}
function missingPw() { return serversNeedingPw().filter(s => !pwBy[s] && !noPw[s]); }
function updatePwWarning() {
  const miss = missingPw(), warn = $('#pw-warn');
  document.querySelectorAll('#pw-list .pwrow').forEach(el => el.classList.toggle('need', miss.includes(el.dataset.server)));
  $('#pw-block').classList.toggle('flash', miss.length > 0);
  warn.hidden = miss.length === 0;
  warn.textContent = miss.length ? `Enter the password for ${miss.join(', ')} (or tick "This server has no password") to turn on Send.` : '';
  const push = $('#btn-push');
  push.disabled = working || miss.length > 0;
  push.title = miss.length ? 'Enter the Tournament Manager password first.' : "Writes the table's settings to the ticked displays.";
}
function removeServer(s) {
  const k = extraServers.indexOf(s); if (k >= 0) extraServers.splice(k, 1);
  delete pwBy[s]; delete noPw[s];
  pwKey = null; renderPw();
}
function useServerForAll(s) {
  if (locked()) return;
  rows.forEach(r => { if (r.server.trim() !== s) { r.server = s; r.error = ''; r.pushed = false; if (!isEmpty(r)) r.dirty = true; } });
  document.querySelectorAll('#tbody [data-k="server"]').forEach(el => { el.value = s; });
  runNote = ''; refreshAll(); scheduleValidate();
}
$('#pw-block').addEventListener('click', e => {
  const eye = e.target.closest('[data-eye]');
  if (eye) {
    const sv = eye.dataset.eye; showPw[sv] = !showPw[sv];
    eye.classList.toggle('on', !!showPw[sv]);
    const box = $(`#pw-block input[data-pw="${CSS.escape(sv)}"]`); if (box) { box.type = showPw[sv] ? 'text' : 'password'; box.focus(); }
    return;
  }
  if (e.target.dataset.useall !== undefined) useServerForAll(e.target.dataset.useall);
  if (e.target.dataset.rmserver !== undefined) removeServer(e.target.dataset.rmserver);
});
function addServer() {
  const box = $('#add-server'), msg = $('#server-msg'), v = fullIp(box.value);
  if (!v) { msg.className = 'muted bad'; msg.textContent = 'Type a server address first.'; return; }
  if (!/^\d{1,3}(\.\d{1,3}){3}(:\d+)?$/.test(v)) { msg.className = 'muted bad'; msg.textContent = `'${v}' is not a valid address (for example 10.0.0.20).`; return; }
  if (!extraServers.includes(v)) extraServers.push(v);
  rows.forEach(r => { if (!r.server.trim()) { r.server = v; if (!isEmpty(r)) r.dirty = true; } });   // fill rows that have no server yet
  document.querySelectorAll('#tbody tr').forEach(tr => { const c = tr.querySelector('[data-k="server"]'); const i = tr.dataset.row; if (c && i !== undefined && rows[i]) c.value = rows[i].server; });
  scheduleValidate();
  box.value = ''; msg.className = 'muted ok'; msg.textContent = `Added ${v}.`;
  renderPw();
  const pw = $(`#pw-list input[data-pw="${CSS.escape(v)}"]`); if (pw) pw.focus();
}
$('#btn-add-server').addEventListener('click', addServer);
$('#add-server').addEventListener('keydown', e => { if (e.key === 'Enter') addServer(); });
$('#pw-block').addEventListener('input', e => {
  if (e.target.dataset.pw !== undefined) { pwBy[e.target.dataset.pw] = e.target.value; rows.forEach((_, i) => updateRow(i)); updatePwWarning(); }
});
$('#pw-block').addEventListener('change', e => {
  const s = e.target.dataset.nopw; if (s === undefined) return;
  noPw[s] = e.target.checked;
  const box = $(`#pw-block input[data-pw="${CSS.escape(s)}"]`); if (box) box.disabled = e.target.checked;
  updatePwWarning();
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
  rows = rows.filter(r => !isEmpty(r));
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
function setBusy(on) { working = on; ['#btn-check', '#btn-push', '#btn-clear'].forEach(s => $(s).disabled = on); }
const locked = () => { if (working) alert('Please wait for the current check or push to finish.'); return working; };

async function runCheck() {
  await validateNow();
  const idx = selectedIdx();
  if (!idx.length) { alert('Tick at least one display first.'); return; }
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
  r.busy = 'Sending...'; r.error = ''; updateRow(i);
  const res = await api('/api/push', {row: toExport(r), password: pwBy[s] || '', no_password: !!noPw[s]});
  r.busy = '';
  const stamp = new Date().toLocaleString();
  if (res.ok) { r.config = res.config; r.pwNote = res.note || ''; r.pushed = true; r.dirty = false; log.push([stamp, r.ip.trim(), r.hdmi, r.name, 'OK', '']); }
  else { const m = res.error || 'unknown error'; r.error = 'Failed: ' + m; log.push([stamp, r.ip.trim(), r.hdmi, r.name, 'FAIL', m]); }
  updateRow(i);
}
async function runPush() {
  await validateNow();
  const idx = selectedIdx();
  if (!idx.length) { alert('Tick at least one display first.'); return; }
  const missing = serversNeedingPw().filter(s => !pwBy[s] && !noPw[s]);
  if (missing.length) {
    const blk = $('#pw-block'); blk.scrollIntoView({block:'center'});
    const box = blk.querySelector('#pw-list input[data-pw]:not(:disabled)'); if (box) box.focus();
    alert(`Enter the Tournament Manager password for: ${missing.join(', ')}\n(or tick "This server has no password").`);
    return;
  }
  if (!confirm(`Send the table's settings to ${idx.length} display output(s)? This changes those displays.`)) return;
  // Outputs on the same Pi go one after another; different Pis go in parallel.
  const groups = {};
  idx.forEach(i => { (groups[rows[i].ip.trim()] = groups[rows[i].ip.trim()] || []).push(i); });
  const queue = Object.values(groups);
  const worker = async () => { while (queue.length) { for (const i of queue.shift()) await pushOne(i); } };
  await Promise.all([worker(), worker(), worker(), worker()]);
  const ok = idx.filter(i => rows[i].pushed && !rows[i].error).length;
  runNote = `sent: ${ok} done, ${idx.length - ok} failed`;
}
// Lock the table while a check or push runs, so rows can't move underneath it.
async function guarded(fn) {
  if (working) return;
  setBusy(true);
  try { await fn(); } finally { setBusy(false); refreshAll(); }
}
$('#btn-check').addEventListener('click', () => guarded(runCheck));
$('#btn-push').addEventListener('click', () => guarded(runPush));
$('#btn-log').addEventListener('click', () => download('send_results.csv', [['Time', 'IP', 'HDMI', 'Display Name', 'Result', 'Detail'], ...log]));

/* ---------- keeping the app and this window in step ---------- */
const sid = Math.random().toString(36).slice(2) + Date.now().toString(36);
// One connection stays open while this window is open. When the window closes the app notices and quits;
// if the app stops, the connection drops and the banner appears.
const link = new EventSource('/api/events?sid=' + sid);
link.onopen = () => { $('#lost').hidden = true; };
link.onerror = () => { if (!window.__quitting) $('#lost').hidden = false; };
// Warn before closing if there are edits that have not been pushed.
window.addEventListener('beforeunload', e => { if (!window.__quitting && rows.some(r => r.dirty)) { e.preventDefault(); e.returnValue = ''; } });

/* ---------- start-up ---------- */
$('#btn-quit').addEventListener('click', async () => {
  // One check only: ask when there are unsent changes, otherwise just quit (it can be started again any time).
  if (rows.some(r => r.dirty) && !confirm('Quit the app? Changes in the table that have not been sent to the displays will be lost.')) return;
  window.__quitting = true;
  await api('/api/quit');
  document.body.innerHTML = '<p style="padding:40px;font-family:sans-serif">The app has stopped. You can close this window.</p>';
  window.close();
});
document.querySelectorAll('.tab').forEach(b => b.addEventListener('click', () => {
  document.querySelectorAll('.tab').forEach(x => x.classList.toggle('on', x === b));
  document.querySelectorAll('[data-panel]').forEach(p => { p.hidden = p.dataset.panel !== b.dataset.tab; });
}));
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
