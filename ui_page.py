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
  header label { font-size: 13px; opacity: .9; }
  .spacer { flex: 1; }
  main { max-width: 1700px; margin: 14px auto; padding: 0 16px; }
  .card { background: #fff; border: 1px solid var(--line); border-radius: 8px; padding: 16px; margin-bottom: 14px; }
  h2 { font-size: 16px; margin: 0 0 10px; color: var(--navy); }
  p { margin: 6px 0; }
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
  table.edit input.ip { width: 122px; } table.edit input.mac { width: 134px; } table.edit input.name { width: 230px; } table.edit input.shows { width: 150px; }
  table.edit select { max-width: 230px; }
  table.edit td.n { color: #888; text-align: right; width: 22px; }
  table.edit td.c { text-align: center; white-space: nowrap; }
  table.edit td.ov input[type=color] { width: 26px; height: 22px; margin-left: 4px; vertical-align: middle; }
  td.shows .der { font-size: 11px; color: #888; min-height: 13px; }
  td.nm { white-space: nowrap; }
  button.auto { border: 0; background: none; color: #2b5cb8; padding: 0 4px; font-size: 15px; }
  td.status { min-width: 190px; }
  td.status .st { font-weight: 600; }
  td.status .cur { font-size: 12px; color: #666; }
  td.status .link { font-size: 12px; padding: 0; }
  button.del { border: 0; background: none; color: #999; padding: 2px 6px; font-size: 14px; }
  button.del:hover:not(:disabled) { background: #fdecea; color: var(--bad); }
  tr.empty button.del, tr.empty button.dup, tr.empty .link, tr.empty button.auto, tr.empty input[data-k=selected], tr.empty input[data-k=overlay], tr.empty input[type=color] { visibility: hidden; }
  tr.empty td.n { visibility: hidden; }
  tr.empty input, tr.empty select { background: #fafbfc; }
  th.sort { cursor: pointer; user-select: none; } th.sort:hover { background: #e2e7f0; }
  th.sort .arrow { color: var(--navy); font-size: 11px; }
  body:not(.adv) .adv, body:not(.adv) .advf { display: none; }
  table.edit.show-srv th.srv, table.edit.show-srv td.srv, table.edit.show-hd th.hd, table.edit.show-hd td.hd, table.edit.show-ov th.ovc, table.edit.show-ov td.ovc { display: table-cell; }
  input.ipcell::placeholder { font-style: italic; color: #b26a00; opacity: 1; }
  .advbar { background: #f0f4fb; border: 1px solid #cdd8ee; border-radius: 8px; padding: 6px 10px; margin: 0 0 8px; }
  .advbar label.big { font-weight: 600; }
  button.dup { color: #2b5cb8; }
  .tabs { display: flex; gap: 4px; margin-left: 8px; }
  .tab { border-radius: 16px; padding: 4px 14px; }
  .tab.on { background: var(--navy); color: #fff; border-color: var(--navy); }
  .tab.on:hover:not(:disabled) { background: var(--navy); }
  .panel { min-height: 54px; }
  .found-scroll { max-height: 230px; overflow: auto; margin-top: 8px; }
  .bar { margin: 4px 0 8px; }
  .hint { color: #666; font-size: 12px; margin: 4px 0 8px; }
  .scroll { overflow-x: auto; }
  .ok { color: var(--ok); } .bad { color: var(--bad); } .warn { color: var(--warn); } .busy { color: #555; font-style: italic; } .gray { color: #777; font-weight: 400; }
  pre { background: #f3f4f7; padding: 8px; border-radius: 6px; margin: 4px 0; font-size: 12px; white-space: pre-wrap; }
  #restored { background: #eaf4ff; border: 1px solid #b7d4f5; border-radius: 8px; padding: 8px 12px; margin-bottom: 14px; }
  #pw-block { border: 1px solid #e3c36a; background: #fff8e1; border-radius: 8px; padding: 8px 12px; margin: 0 0 10px; }
  #pw-block.flash { border-color: var(--bad); background: #fdecea; }
  input[type=password]::-ms-reveal, input[type=password]::-ms-clear { display: none; }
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
  .gen label { margin-right: 10px; }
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

  <div id="restored" hidden class="row"><span>Your table from last time was restored (passwords are never saved).</span>
    <button class="link" id="btn-fresh">Start fresh</button></div>

  <div class="card">
    <div class="row"><h2 style="margin:0">1. Plan the event</h2><span class="muted">Do this ahead of time. No IP addresses are needed yet.</span></div>
    <div class="row" style="margin-top:8px">
      <div id="dbdrop" class="drop" style="padding:8px 14px">Choose the Tournament Manager file (.db) or drop it here &nbsp;<input type="file" id="dbfile"></div>
      <span class="muted" id="db-msg"></span>
    </div>
    <p class="hint">Only the field sets, fields and pit displays are read. Nothing else in the file is read, and the file is not changed or kept. If Tournament Manager has it open, copy the file first. No file? Type field numbers straight into the table instead.</p>
    <div id="gen-wrap" class="gen" hidden>
      <div class="row">
        <b>Create a row for:</b>
        <label><input type="checkbox" id="g-field" checked> each match field</label>
        <label><input type="checkbox" id="g-fieldskills" checked> each skills field</label>
        <label><input type="checkbox" id="g-aud" checked> audience display (match)</label>
        <label><input type="checkbox" id="g-audskills"> audience display (skills)</label>
        <label><input type="checkbox" id="g-pit" checked> each pit display</label>
        <button id="btn-gen" class="primary">Create rows</button>
        <span class="muted" id="gen-msg"></span>
      </div>
    </div>
    <div class="row" style="margin-top:10px">
      <label><input type="checkbox" id="auto-on" checked> <b>Name displays automatically</b></label>
      <label>Field <input type="text" id="nm-field" size="26"></label>
      <label>Pit <input type="text" id="nm-pit" size="20"></label>
      <label>Audience <input type="text" id="nm-aud" size="20"></label>
    </div>
    <p class="hint">Fill-ins: {field} {fieldname} {set} {setname} {pit} {pitname}. Typing in a Name cell overrides just that row; the &#8634; beside it brings the automatic name back. Untick the box to name everything by hand.</p>
  </div>

  <div class="card">
    <h2>2. Displays</h2>

    <div id="pw-block">
      <div class="row">
        <b>Tournament Manager server and password</b>
        <span class="muted">Needed to send. The password is kept only in this page's memory: never saved, never put in downloads.</span>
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
      <button class="link" id="btn-clearip" title="Empties the IP column (and keeps everything else) for the next event">Clear IPs</button>
      <button class="link" id="btn-clear">Clear table</button>
      <button class="link" id="btn-log" hidden>Download results</button>
      <button id="btn-check" title="Reads the ticked displays and shows what would change. Changes nothing.">Check displays</button>
      <button id="btn-push" class="primary" title="Writes the table's settings to the ticked displays.">Send settings to displays</button>
    </div>
    <div class="row advbar">
      <label class="big" title="Shows the HDMI, Overlay, MAC and Server columns"><input type="checkbox" id="adv"> Show advanced columns</label>
      <span class="muted">(HDMI output, Overlay, MAC address, Server)</span>
      <span class="spacer"></span>
      <label><b>Network prefix</b> <input type="text" id="prefix" value="10.0.0." size="11"></label>
      <span class="muted" id="detected"></span>
      <span class="muted" id="pfx-note"></span>
    </div>
    <p class="hint">Rows with no IP yet are waiting: <b>Find the displays</b> below fills them in. <b>Check displays</b> reads the ticked rows and changes nothing; <b>Send settings</b> writes the table to them.
      Field displays: pick the field and its field set follows. Click a column heading to sort.</p>

    <div class="scroll">
      <table class="edit" id="main-table">
        <thead><tr>
          <th></th><th><input type="checkbox" id="selall" checked title="Tick or untick every row"></th>
          <th>#</th><th class="sort" data-sort="type">Type</th><th class="sort" data-sort="shows">Display Type</th><th class="sort" data-sort="name">Display Name</th>
          <th class="sort adv hd" data-sort="hdmi">HDMI</th><th class="sort" data-sort="ip">IP <span class="muted" id="ip-note" style="font-weight:400"></span></th>
          <th class="sort adv" data-sort="mac">MAC</th><th class="sort adv srv" data-sort="server">Server</th>
          <th class="adv ovc">Overlay &amp; key color</th><th class="sort" data-sort="status">Status</th>
        </tr></thead>
        <tbody id="tbody"></tbody>
      </table>
    </div>
    <p class="muted">Every cell can be edited. Nothing is changed on a display until you click "Send settings".</p>
  </div>

  <div class="card">
    <div class="row" style="margin-bottom:8px">
      <h2 style="margin:0">3. Find the displays and fill in their IPs</h2>
      <div class="tabs">
        <button class="tab on" data-tab="net">Search the network</button>
        <button class="tab" data-tab="ip">By IP address</button>
        <button class="tab" data-tab="csv">From a CSV file</button>
      </div>
    </div>

    <div class="panel" data-panel="net">
      <div class="row">
        <button id="btn-scan" class="primary">Search</button>
        <label>Addresses <input type="text" id="from" value="1" size="3"> to <input type="text" id="to" value="254" size="3"></label>
        <span class="muted">Do this once the displays are powered up on the event network. It searches the Network prefix set in section 2.</span>
        <span class="muted" id="scan-msg"></span>
      </div>
      <div id="found-wrap" hidden>
        <div class="row" style="margin-top:8px">
          <button id="btn-inorder" class="primary" title="Gives the found displays, lowest IP first, to the rows that have no IP, top to bottom.">Fill IPs in order</button>
          <button id="btn-byname" title="Uses a row when its name is the same as the name already on a found display.">Match by name</button>
          <span class="muted">Or pick a row for each display below. Unplug a display to see which one disappears.</span>
        </div>
        <div class="found-scroll"><table><thead><tr><th></th><th>IP</th><th>HDMI</th><th>Name on the display</th><th>Type</th><th class="advf">MAC</th><th>Put on row</th><th></th></tr></thead>
          <tbody id="found-body"></tbody></table></div>
        <div class="row" style="margin-top:8px"><button id="btn-addfound">Add ticked displays as new rows</button>
          <span class="muted">A display's MAC address is remembered once it is on a row, so next time a search can fill its IP in by itself.</span></div>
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
</main>
<footer>Runs only on this computer. Closing this window quits the app. Your table is saved automatically on this computer (never the passwords).</footer>

<script>
const $ = s => document.querySelector(s);
const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const same = (a, b) => String(a ?? "").toLowerCase() === String(b ?? "").toLowerCase();
const TYPES = {1:'Audience', 2:'Pit', 3:'Field'};
const TYPE_LIST = ['Audience', 'Pit', 'Field'];
const LABELS = {displayname:'display name', server:'server', pw:'password', displaytype:'type', fieldsetid:'field set ID',
                fieldid:'field ID', pitdisplayid:'pit display ID', overlay:'overlay', keycolor:'key color'};

let rows = [], found = [], log = [], runNote = '', working = false, ready = false, saveFailed = false;
let layout = null;                                   // field sets / fields / pit displays read from the TM file
const naming = {on:true, field:'Field {field}', pit:'Pit {pit} - {pitname}', aud:'Audience - {setname}'};
const pwBy = {}, noPw = {};                          // Tournament Manager passwords typed this session (memory only)
const extraServers = [];                             // servers added by hand, before any row uses them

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
    keycolor:'#00ff00', mac:'', autoName:true, selected:true, dirty:false, problem:null, missing:[], payload:null, target:'', config:null,
    error:'', busy:'', pushed:false, showDetails:false, pwNote:''}, o || {});
}
function fromExport(x, config, mac) {
  const t = TYPE_LIST.find(n => n.toLowerCase() === String(x.Type || '').trim().toLowerCase());
  return blankRow({ip:x.IP || '', hdmi:String(x.HDMI || '1'), name:x.Name || '', type:t || x.Type || '', fieldset:x.FieldSet ?? '',
    field:x.Field ?? '', pit:x.PitID ?? '', server:x.Server || '', password:x.Password || '', autoName:!String(x.Name || '').trim() && !config, mac:mac || '',
    overlay:String(x.Overlay).toLowerCase() === 'true', keycolor:x.KeyColor || '#00ff00', config:config || null});
}
const toExport = r => ({IP:r.ip.trim(), HDMI:String(r.hdmi), Name:r.name, Type:r.type, FieldSet:String(r.fieldset), Field:String(r.field),
  PitID:String(r.pit), Server:r.server, Password:r.password, Overlay:r.overlay ? 'true' : 'false', KeyColor:r.keycolor});
const isEmpty = r => !(String(r.ip).trim() || String(r.name).trim() || r.type || String(r.fieldset).trim() || String(r.field).trim() || String(r.pit).trim());
function defaultServer() {
  const last = [...rows].reverse().find(r => !isEmpty(r) && r.server.trim());
  return last ? last.server : (extraServers[0] || '');
}
function newRow() { const last = [...rows].reverse().find(r => !isEmpty(r)); return blankRow({server: defaultServer(), password: last ? last.password : ''}); }
function ensureTrailing() { rows = rows.filter(r => !isEmpty(r)); rows.push(newRow()); }
const exists = (ip, hdmi) => rows.some(r => r.ip.trim() === ip && String(r.hdmi) === String(hdmi));
const hasIp = r => !!String(r.ip).trim();

/* ---------- what a display shows: one value, the rest follows ---------- */
function showsValue(r) { return r.type === 'Audience' ? String(r.fieldset) : r.type === 'Pit' ? String(r.pit) : r.type === 'Field' ? String(r.field) : ''; }
function showsText(r) {                                  // used when there is no TM file: "4" or "2/4" (set/field)
  if (r.type !== 'Field') return showsValue(r);
  const fs = String(r.fieldset).trim(), f = String(r.field).trim();
  return fs && f && fs !== '1' ? `${fs}/${f}` : f;
}
function setShows(r, v) {                                // returns true if anything changed
  v = String(v).trim();
  const before = [r.fieldset, r.field, r.pit].join('|');
  if (r.type === 'Audience') r.fieldset = v;
  else if (r.type === 'Pit') r.pit = v;
  else if (r.type === 'Field') {
    const f = layout && layout.fields.find(x => String(x.id) === v);
    if (f) { r.field = String(f.id); r.fieldset = String(f.set); }
    else if (v.includes('/')) { const [a, b] = v.split('/').map(s => s.trim()); r.fieldset = a; r.field = b; }
    else { r.field = v; if (v && !String(r.fieldset).trim()) r.fieldset = '1'; }
  }
  return before !== [r.fieldset, r.field, r.pit].join('|');
}
function showsOptions(r) {
  if (!layout) return null;
  if (r.type === 'Audience') return layout.sets.map(s => [String(s.id), `Set ${s.id} - ${s.name}`]);
  if (r.type === 'Pit') return layout.pits.map(p => [String(p.id), `Pit ${p.id} - ${p.name}${layout.multi_division && p.division ? ' (' + p.division + ')' : ''}`]);
  if (r.type === 'Field') return layout.fields.map(f => [String(f.id), `Field ${f.id} - ${f.name} (Set ${f.set})`]);
  return null;
}
function showsCell(r) {
  const opts = showsOptions(r), val = showsValue(r);
  if (!opts) return `<input type="text" class="shows" data-k="shows" value="${esc(showsText(r))}" ${r.type ? '' : 'disabled'} placeholder="${r.type === 'Field' ? 'field, or set/field' : r.type === 'Pit' ? 'pit ID' : r.type ? 'field set ID' : 'pick a type'}">`;
  const list = opts.slice(); if (val !== '' && !list.some(o => o[0] === val)) list.push([val, val]);
  return `<select data-k="shows"><option value="">Choose...</option>` + list.map(o => `<option value="${esc(o[0])}" ${o[0] === val ? 'selected' : ''}>${esc(o[1])}</option>`).join('') + `</select>`;
}

/* ---------- automatic names ---------- */
function fill(t, m) {
  return t.replace(/\{(\w+)\}/g, (_, k) => m[k] ?? '').replace(/\s+/g, ' ').replace(/^[\s\-:]+|[\s\-:]+$/g, '').replace(/(\s-\s*){2,}/g, ' - ').trim();
}
function autoNameOf(r) {
  const f = layout && layout.fields.find(x => String(x.id) === String(r.field));
  const s = layout && layout.sets.find(x => String(x.id) === String(r.fieldset));
  const p = layout && layout.pits.find(x => String(x.id) === String(r.pit));
  if (r.type === 'Field' && String(r.field).trim()) return fill(naming.field, {field:r.field, fieldname:f ? f.name : '', set:r.fieldset, setname:s ? s.name : ''});
  if (r.type === 'Pit' && String(r.pit).trim()) return fill(naming.pit, {pit:r.pit, pitname:p ? p.name : ''});
  if (r.type === 'Audience' && String(r.fieldset).trim()) return fill(naming.aud, {set:r.fieldset, setname:s ? s.name : ''});
  return '';
}
function applyAuto(r) {
  if (!naming.on || !r.autoName) return false;
  const n = autoNameOf(r);
  if (n !== r.name) { r.name = n; return true; }
  return false;
}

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
  if (!hasIp(r)) return ['Needs IP', 'gray'];
  if (r.error) return [r.error, 'bad'];
  const d = diffOf(r);
  if (d) return d.length ? ['Will change: ' + d.map(k => LABELS[k] || k).join(', '), 'warn']
                         : [r.pushed ? 'Done - verified' : 'Matches the display', 'ok'];
  if (!r.server.trim()) return ['Needs server', 'warn'];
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
    `<td class="x"><button class="del" data-act="del" title="Remove this row" aria-label="Remove this row">&#10005;</button><button class="del dup" data-act="dup" title="Duplicate this display (another monitor showing the same thing)">&#10697;</button></td>` +
    `<td class="c"><input type="checkbox" data-k="selected" title="Include this row"></td><td class="n">${i + 1}</td>` +
    `<td>${sel('type', TYPE_LIST, r.type, true)}</td>` +
    `<td class="shows">${showsCell(r)}<div class="der"></div></td>` +
    `<td class="nm"><input type="text" class="name" data-k="name" ${t('name')}><button class="auto" data-act="auto" title="Use the automatic name again">&#8634;</button></td>` +
    `<td class="adv hd">${sel('hdmi', ['1', '2'], String(r.hdmi))}</td>` +
    `<td><input type="text" class="ip ipcell" data-k="ip" ${t('ip')} placeholder="needs IP"></td>` +
    `<td class="adv"><input type="text" class="mac" data-k="mac" ${t('mac')} placeholder="aa:bb:cc:dd:ee:ff"></td>` +
    `<td class="adv srv"><input type="text" class="ip" data-k="server" ${t('server')} placeholder="10.0.0.20"></td>` +
    `<td class="c ov adv ovc"><input type="checkbox" data-k="overlay" title="Overlay on"><input type="color" data-k="keycolor" ${t('keycolor')} title="Key color"></td>` +
    `<td class="status"><div class="st"></div><div class="cur"></div><button class="link" data-act="details">${r.showDetails ? 'Hide details' : 'Details'}</button></td></tr>`;
}
function buildTable() {
  ensureTrailing();
  $('#tbody').innerHTML = rows.map((r, i) => rowHtml(r, i) + (r.showDetails && r.payload
    ? `<tr><td></td><td></td><td></td><td colspan="9"><div class="muted">Will send to http://${esc(r.ip.trim())}/api/config/${parseInt(r.hdmi, 10) - 1}</div>` +
      `<pre>${esc(JSON.stringify(Object.assign({}, r.payload, {pw: r.payload.pw ? '********' : (effectivePw(r) ? '********' : '')}), null, 2))}</pre></td></tr>` : '')).join('');
  refreshAll(); renderFound();
}
function updateRow(i) {
  const tr = $(`#tbody tr[data-row="${i}"]`); if (!tr) return;
  const r = rows[i], q = k => tr.querySelector(`[data-k="${k}"]`);
  q('keycolor').disabled = !r.overlay;
  q('overlay').checked = r.overlay;
  q('selected').checked = r.selected && !r.problem; q('selected').disabled = !!r.problem;
  const nm = q('name'); if (document.activeElement !== nm && nm.value !== r.name) nm.value = r.name;
  const auto = autoNameOf(r);
  tr.querySelector('button.auto').style.visibility = (!r.autoName && naming.on && auto && auto !== r.name) ? 'visible' : 'hidden';
  tr.querySelector('.der').textContent = r.type === 'Field' && String(r.field).trim() ? `Field Set ${r.fieldset || '?'} / Field ${r.field}` : '';
  tr.querySelector('button.dup').style.visibility = (r.type === 'Audience' || r.type === 'Pit') ? 'visible' : 'hidden';
  tr.classList.toggle('empty', isEmpty(r));
  const [text, cls] = statusOf(r);
  const st = tr.querySelector('.st'); st.textContent = text; st.className = 'st ' + cls;
  tr.querySelector('.cur').textContent = r.config && !isEmpty(r) ? 'On the display: ' + describeCur(r.config) : '';
}
const eligibleCheck = r => r.selected && !isEmpty(r) && !r.problem && hasIp(r);
function checkIdx() { return rows.map((r, i) => eligibleCheck(r) ? i : -1).filter(i => i >= 0); }
function selectedIdx() { return checkIdx().filter(i => rows[i].server.trim()); }
function updateSummary() {
  const data = rows.filter(r => !isEmpty(r)), bad = data.filter(r => r.problem).length;
  const wait = data.filter(r => !r.problem && !hasIp(r)).length, n = selectedIdx().length, c = checkIdx().length;
  $('#summary').textContent = data.length
    ? `${data.length} display(s)` + (bad ? `, ${bad} need fixing` : '') + (wait ? `, ${wait} waiting for an IP` : '') + `, ${n} ready to send` + (runNote ? ' - ' + runNote : '')
    : 'No displays yet. Load the Tournament Manager file above, or type in the empty row.';
  $('#btn-check').textContent = c ? `Check ${c} display${c === 1 ? '' : 's'}` : 'Check displays';
  $('#btn-push').textContent = n ? `Send settings to ${n} display${n === 1 ? '' : 's'}` : 'Send settings to displays';
  $('#btn-log').hidden = log.length === 0;
}
function updateColumns() {
  const servers = new Set(rows.filter(r => !isEmpty(r)).map(r => r.server.trim()).filter(Boolean));
  const used = rows.filter(r => !isEmpty(r)), t = $('#main-table').classList;
  t.toggle('show-srv', servers.size > 1);
  t.toggle('show-hd', used.some(r => String(r.hdmi) !== '1'));
  t.toggle('show-ov', used.some(r => r.overlay));
}
function refreshAll() { rows.forEach((_, i) => updateRow(i)); updateSummary(); updateColumns(); renderPw(); updatePwWarning(); scheduleSave(); }

/* ---------- validation (done by the app, so the rules match push.py) ---------- */
let vTimer = null, vSeq = 0;
function scheduleValidate() { clearTimeout(vTimer); vTimer = setTimeout(validateNow, 250); }
async function validateNow() {
  clearTimeout(vTimer);
  const seq = ++vSeq;
  rows.forEach(r => { if (isEmpty(r)) { r.problem = null; r.payload = null; r.missing = []; } });
  const idx = rows.map((r, i) => isEmpty(r) ? -1 : i).filter(i => i >= 0);
  if (!idx.length) { refreshAll(); return; }
  const res = await api('/api/validate', {rows: idx.map(i => toExport(rows[i])), plan: true});
  if (seq !== vSeq) return;                                              // a newer edit is already being checked
  if (res.error) { idx.forEach(i => { rows[i].problem = res.error; }); refreshAll(); return; }
  res.results.forEach((x, k) => { const r = rows[idx[k]]; if (r) { r.problem = x.problem; r.payload = x.payload; r.target = x.target || ''; r.missing = x.missing || []; } });
  refreshAll();
}

/* ---------- sorting: click a column heading ---------- */
let sortKey = '', sortDir = 1;
const ipKey = v => { const m = String(v).trim().match(/^(\d+)\.(\d+)\.(\d+)\.(\d+)(?::(\d+))?$/); return m ? m.slice(1, 6).map(x => +(x || 0)) : null; };
const numKey = v => { const t = String(v).trim(); return t !== '' && !isNaN(t) ? +t : null; };
function sortValue(r, key) {                    // null = blank, always sorted to the bottom
  switch (key) {
    case 'ip': case 'server': return ipKey(r[key]) || (String(r[key]).trim() ? String(r[key]).trim().toLowerCase() : null);
    case 'hdmi': return numKey(r.hdmi);
    case 'shows': return numKey(showsValue(r));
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
  document.querySelectorAll('#main-table th.sort').forEach(th => {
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
  let changed;
  if (k === 'shows') changed = setShows(r, v);
  else { changed = r[k] !== v; if (changed) r[k] = v; }
  if (!changed) return;
  if (k === 'selected') { updateSummary(); renderPw(); updatePwWarning(); scheduleSave(); return; }
  if (k === 'name') r.autoName = false;
  if (k === 'mac') r.mac = v.trim().toLowerCase().replace(/-/g, ':');
  if (k === 'type') tr.querySelector('td.shows').firstElementChild.outerHTML = showsCell(r);
  if (k === 'type' || k === 'shows') applyAuto(r);
  r.error = ''; r.pushed = false; r.dirty = true; runNote = '';
  if (k === 'ip' && finished && v.trim() && String(r.hdmi) === '1') {            // an HDMI 2 row right below shares this Pi's IP
    const nx = rows[i + 1];
    if (nx && String(nx.hdmi) === '2' && !hasIp(nx)) { nx.ip = v.trim(); const inp = $(`#tbody tr[data-row="${i + 1}"] [data-k="ip"]`); if (inp) inp.value = nx.ip; updateRow(i + 1); }
  }
  updateRow(i); updateSummary(); scheduleValidate(); scheduleSave();
  if (k === 'server' && finished) { pwKey = null; renderPw(); }
  if (k === 'ip' && finished) renderFound();
  if (!isEmpty(rows[rows.length - 1])) {                  // the empty row was just used: add a fresh one below it
    rows.push(newRow());
    const j = rows.length - 1;
    $('#tbody').insertAdjacentHTML('beforeend', rowHtml(rows[j], j));
    updateRow(j); updateSummary();
  }
}
$('#tbody').addEventListener('input', e => onEdit(e.target));
$('#tbody').addEventListener('change', e => onEdit(e.target, true));
$('#tbody').addEventListener('keydown', e => {                    // Enter in an IP box: save it and jump to the next IP box
  if (e.key !== 'Enter' || e.target.dataset.k !== 'ip') return;
  e.preventDefault(); onEdit(e.target, true);
  const next = e.target.closest('tr').nextElementSibling; const inp = next && next.querySelector('[data-k="ip"]');
  if (inp) { inp.focus(); inp.select(); }
});
$('#tbody').addEventListener('click', e => {
  const act = e.target.dataset.act; if (!act) return;
  const i = +e.target.closest('tr').dataset.row;
  if (act === 'details') { rows[i].showDetails = !rows[i].showDetails; buildTable(); }
  if (act === 'del') { if (locked()) return; rows.splice(i, 1); buildTable(); validateNow(); }
  if (act === 'dup') {
    if (locked()) return;
    const r = rows[i]; if (r.type !== 'Audience' && r.type !== 'Pit') return;
    rows.splice(i + 1, 0, blankRow({type:r.type, fieldset:r.fieldset, pit:r.pit, server:r.server, hdmi:'1', overlay:r.overlay, keycolor:r.keycolor, autoName:r.autoName, name:r.name}));
    buildTable(); validateNow();
  }
  if (act === 'auto') { rows[i].autoName = true; applyAuto(rows[i]); updateRow(i); scheduleValidate(); }
});
$('#selall').addEventListener('change', e => { rows.forEach(r => { r.selected = e.target.checked; }); refreshAll(); });
$('#btn-clear').addEventListener('click', () => {
  if (rows.some(r => !isEmpty(r)) && confirm('Remove every display from the table?')) { rows = []; runNote = ''; buildTable(); }
});
$('#btn-clearip').addEventListener('click', () => {
  if (locked()) return;
  if (!rows.some(r => hasIp(r))) return;
  if (!confirm('Empty the IP column for every row? Everything else stays (and each display\'s MAC address is kept for next time).')) return;
  rows.forEach(r => { r.ip = ''; r.config = null; r.error = ''; r.pushed = false; r.dirty = true; });
  runNote = ''; buildTable(); validateNow();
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
    : '<div class="muted" style="margin-top:4px">No server yet. Add the address of the Tournament Manager server below (the computer running Tournament Manager).</div>';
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

/* ---------- planning the event: the Tournament Manager file ---------- */
function renderLayout() {
  $('#gen-wrap').hidden = !layout;
}
async function loadDb(file) {
  const msg = $('#db-msg'); msg.className = 'muted busy'; msg.textContent = `Reading ${file.name}...`;
  let res;
  try {
    const r = await fetch('/api/tmdb', {method:'POST', headers:{'X-TM':'1', 'Content-Type':'application/octet-stream'}, body:file});
    res = await r.json();
  } catch (e) { res = {error: 'Lost connection to the app. It may have been closed: start it again.'}; }
  if (res.error) { msg.className = 'muted bad'; msg.textContent = res.error; return; }
  layout = res.layout; layout.name = file.name;
  const L = layout;
  msg.className = 'muted ok';
  msg.textContent = `${file.name}: ${L.sets.length} field set(s), ${L.fields.length} field(s), ${L.pits.length} pit display(s).` +
    (L.multi_division ? ' This event has several divisions; pit displays are labelled with theirs.' : '');
  renderLayout();
  rows.forEach(r => applyAuto(r));
  buildTable(); validateNow();
}
$('#dbfile').addEventListener('change', async e => { const f = e.target.files[0]; if (f) await loadDb(f); e.target.value = ''; });
const dbdrop = $('#dbdrop');
['dragenter', 'dragover'].forEach(ev => dbdrop.addEventListener(ev, e => { e.preventDefault(); dbdrop.classList.add('over'); }));
['dragleave', 'drop'].forEach(ev => dbdrop.addEventListener(ev, e => { e.preventDefault(); dbdrop.classList.remove('over'); }));
dbdrop.addEventListener('drop', async e => { const f = e.dataTransfer.files[0]; if (f) await loadDb(f); });

$('#btn-gen').addEventListener('click', () => {
  if (!layout || locked()) return;
  const on = id => $(id).checked, want = [];
  layout.fields.forEach(f => {
    const s = layout.sets.find(x => x.id === f.set), skills = s && s.kind !== 'match';
    if (skills ? on('#g-fieldskills') : on('#g-field')) want.push({type:'Field', fieldset:String(f.set), field:String(f.id)});
  });
  layout.sets.forEach(s => { if (s.kind === 'match' ? on('#g-aud') : on('#g-audskills')) want.push({type:'Audience', fieldset:String(s.id)}); });
  if (on('#g-pit')) layout.pits.forEach(p => want.push({type:'Pit', pit:String(p.id)}));
  rows = rows.filter(r => !isEmpty(r));
  let added = 0, skipped = 0; const srv = defaultServer();
  want.forEach(w => {
    const dup = rows.some(r => r.type === w.type && (w.type === 'Field' ? String(r.field) === w.field : w.type === 'Pit' ? String(r.pit) === w.pit : String(r.fieldset) === w.fieldset));
    if (dup) { skipped++; return; }
    const r = blankRow(Object.assign({server:srv, hdmi:'1'}, w)); applyAuto(r); rows.push(r); added++;
  });
  runNote = ''; buildTable(); validateNow();
  const m = $('#gen-msg'); m.className = 'muted ' + (added ? 'ok' : 'warn');
  m.textContent = added ? `Added ${added} row(s)` + (skipped ? `; ${skipped} were already in the table.` : '.') : (skipped ? 'Those rows are already in the table.' : 'Nothing ticked.');
});

/* ---------- automatic naming settings ---------- */
function readNaming() {
  naming.on = $('#auto-on').checked; naming.field = $('#nm-field').value; naming.pit = $('#nm-pit').value; naming.aud = $('#nm-aud').value;
}
function showNaming() {
  $('#auto-on').checked = naming.on; $('#nm-field').value = naming.field; $('#nm-pit').value = naming.pit; $('#nm-aud').value = naming.aud;
}
function renameAll() {
  readNaming();
  rows.forEach((r, i) => { if (applyAuto(r)) { r.dirty = true; r.pushed = false; } updateRow(i); });
  scheduleValidate(); scheduleSave();
}
['#auto-on', '#nm-field', '#nm-pit', '#nm-aud'].forEach(s => $(s).addEventListener('input', renameAll));
$('#adv').addEventListener('change', e => { document.body.classList.toggle('adv', e.target.checked); renderFound(); scheduleSave(); });

/* ---------- adding displays: CSV ---------- */
async function loadCsv(name, text) {
  if (locked()) return;
  const res = await api('/api/parse', {text}), msg = $('#csv-msg');
  if (res.error) { msg.textContent = res.error; msg.className = 'bad'; return; }
  if (rows.some(r => !isEmpty(r)) && !confirm(`Replace the displays in the table with the ${res.rows.length} from ${name}?`)) return;
  rows = res.rows.map(x => fromExport(x)); rows.forEach(r => applyAuto(r)); runNote = '';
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

/* ---------- finding displays and giving their IPs to rows ---------- */
function prefixValue() {
  let p = $('#prefix').value.trim();
  try { localStorage.setItem('tmPrefix', p); } catch (e) {}
  return p && !p.endsWith('.') ? p + '.' : p;
}
function updatePrefixNote() {
  const p = prefixValue();
  $('#pfx-note').textContent = `Typing just a last number (like 12) in an IP box uses ${p}12`;
  $('#ip-note').textContent = `(12 = ${p}12)`;
}
function fullIp(v) {                       // "145" -> "10.0.0.145"; anything else is left alone
  v = String(v).trim();
  return /^\d{1,3}$/.test(v) ? prefixValue() + v : v;
}
const waitingRows = () => rows.map((r, i) => ({r, i})).filter(x => !isEmpty(x.r) && !hasIp(x.r));
function renderFound() {
  $('#found-wrap').hidden = found.length === 0;
  const free = waitingRows();
  $('#found-body').innerHTML = found.map((f, i) =>
    `<tr><td><input type="checkbox" data-f="${i}" ${f.pick ? 'checked' : ''} ${f.already ? 'disabled' : ''}></td><td>${esc(f.ip)}</td><td>${esc(f.hdmi)}</td>` +
    `<td>${esc(f.config.displayname)}</td><td>${esc(TYPES[f.config.displaytype] || '?')}</td><td class="advf">${esc(f.mac || '')}</td>` +
    `<td>${f.already ? '' : `<select data-assign="${i}"><option value="">Put on row...</option>` +
      free.map(x => `<option value="${x.i}">#${x.i + 1} ${esc(x.r.name || x.r.type || 'blank')}</option>`).join('') + `</select>`}</td>` +
    `<td class="muted">${f.already ? 'in the table' : ''}</td></tr>`).join('');
}
function assign(f, i) {                    // give one found display output to one row
  const r = rows[i];
  r.ip = f.ip; r.hdmi = String(f.hdmi); if (f.mac) r.mac = f.mac; r.config = f.config;
  r.error = ''; r.pushed = false; r.dirty = true; f.already = true; f.pick = false;
}
function finishAssign(n, extra) {
  runNote = ''; buildTable(); validateNow();
  const left = waitingRows().length, free = found.filter(f => !f.already).length, m = $('#scan-msg');
  m.className = 'muted ' + (n ? 'ok' : 'warn');
  m.textContent = `Filled in ${n} IP(s).` + (left ? ` ${left} row(s) still need an IP.` : '') + (free ? ` ${free} found display(s) are not on a row.` : '') + (extra || '');
}
function byAddress(a, b) {
  const x = ipKey(a.ip) || [0, 0, 0, 0, 0], y = ipKey(b.ip) || [0, 0, 0, 0, 0];
  return compareValues(x, y) || (+a.hdmi - +b.hdmi);
}
function matchByMac() {                    // the same Pi as last time, found by its MAC address
  let n = 0;
  waitingRows().forEach(x => {
    if (!x.r.mac) return;
    const f = found.find(g => !g.already && g.mac && g.mac === x.r.mac && String(g.hdmi) === String(x.r.hdmi));
    if (f) { assign(f, x.i); n++; }
  });
  return n;
}
$('#found-body').addEventListener('change', e => {
  if (e.target.dataset.f !== undefined) found[+e.target.dataset.f].pick = e.target.checked;
  if (e.target.dataset.assign !== undefined && e.target.value !== '' && !locked()) { assign(found[+e.target.dataset.assign], +e.target.value); finishAssign(1); }
});
$('#btn-inorder').addEventListener('click', () => {
  if (locked()) return;
  const free = found.filter(f => !f.already).sort(byAddress), slots = waitingRows();
  const n = Math.min(free.length, slots.length);
  if (!n) { $('#scan-msg').className = 'muted warn'; $('#scan-msg').textContent = slots.length ? 'No unused displays found.' : 'Every row already has an IP.'; return; }
  for (let k = 0; k < n; k++) assign(free[k], slots[k].i);
  finishAssign(n);
});
$('#btn-byname').addEventListener('click', () => {
  if (locked()) return;
  let n = 0;
  waitingRows().forEach(x => {
    const nm = x.r.name.trim().toLowerCase(); if (!nm) return;
    const f = found.find(g => !g.already && String(g.config.displayname).trim().toLowerCase() === nm && (found.filter(h => !h.already && String(h.config.displayname).trim().toLowerCase() === nm).length === 1));
    if (f) { assign(f, x.i); n++; }
  });
  finishAssign(n, n ? '' : ' No row has a name that matches exactly one found display.');
});
$('#btn-scan').addEventListener('click', async () => {
  const msg = $('#scan-msg'), btn = $('#btn-scan'), prefix = prefixValue();
  const start = parseInt($('#from').value, 10) || 1, end = parseInt($('#to').value, 10) || 254;
  btn.disabled = true; btn.textContent = 'Searching...'; msg.className = 'muted busy'; msg.textContent = `Searching ${prefix}${start} to ${prefix}${end}...`;
  const res = await api('/api/scan', {prefix, start, end, macs:true});
  btn.disabled = false; btn.textContent = 'Search';
  if (res.error) { msg.className = 'muted bad'; msg.textContent = res.error; found = []; renderFound(); return; }
  found = [];
  res.found.forEach(d => d.outputs.forEach(o => {
    const already = exists(d.ip, o.hdmi);
    found.push({ip:d.ip, hdmi:o.hdmi, config:o.config, row:o.row, mac:d.mac || '', already, pick:!already});
  }));
  if (!found.length) {
    msg.className = 'muted warn';
    msg.textContent = 'No displays found. Check that this computer is on the displays\' network and the Pis are powered on.';
    renderFound(); return;
  }
  const n = matchByMac();
  if (n) finishAssign(n, ' (matched by MAC address from last time)');
  else { msg.className = 'muted ok'; msg.textContent = `Found ${found.length} display output(s).`; renderFound(); }
});
function addDeviceRows(list) {
  rows = rows.filter(r => !isEmpty(r));
  list.forEach(x => rows.push(fromExport(x.row, x.config, x.mac)));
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
function setBusy(on) { working = on; ['#btn-check', '#btn-push', '#btn-clear', '#btn-clearip'].forEach(s => $(s).disabled = on); }
const locked = () => { if (working) alert('Please wait for the current check or push to finish.'); return working; };

async function runCheck() {
  await validateNow();
  const idx = checkIdx();
  if (!idx.length) { alert('Tick at least one display that has an IP first.'); return; }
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
  if (!idx.length) { alert('Nothing is ready to send. A row needs an IP and a server, and must be ticked.'); return; }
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

/* ---------- saving the plan automatically (never the passwords) ---------- */
let saveT = null;
function scheduleSave() { if (ready) { clearTimeout(saveT); saveT = setTimeout(saveNow, 700); } }
async function saveNow() {
  const keep = ['ip', 'hdmi', 'name', 'type', 'fieldset', 'field', 'pit', 'server', 'overlay', 'keycolor', 'selected', 'autoName', 'mac'];
  const state = {v:2, rows: rows.filter(r => !isEmpty(r)).map(r => Object.fromEntries(keep.map(k => [k, r[k]]))),
    layout, naming, adv: $('#adv').checked, servers: extraServers, prefix: $('#prefix').value};
  const res = await api('/api/state_save', {state});
  saveFailed = !res.ok;
}
function restore(st) {
  if (!st || !Array.isArray(st.rows)) return false;
  if (!st.rows.length && !st.layout) return false;
  layout = st.layout || null;
  Object.assign(naming, st.naming || {});
  rows = st.rows.map(x => blankRow(Object.assign({}, x, {selected: x.selected !== false})));
  (st.servers || []).forEach(s => { if (!extraServers.includes(s)) extraServers.push(s); });
  $('#adv').checked = !!st.adv; document.body.classList.toggle('adv', !!st.adv);
  if (st.prefix) $('#prefix').value = st.prefix;
  return true;
}
$('#btn-fresh').addEventListener('click', () => {
  if (!confirm('Throw away the restored table and event layout and start with an empty one?')) return;
  rows = []; layout = null; found = []; extraServers.length = 0; renderLayout(); showNaming();
  $('#restored').hidden = true; $('#db-msg').textContent = ''; buildTable(); saveNow();
});

/* ---------- keeping the app and this window in step ---------- */
const sid = Math.random().toString(36).slice(2) + Date.now().toString(36);
// One connection stays open while this window is open. When the window closes the app notices and quits;
// if the app stops, the connection drops and the banner appears.
const link = new EventSource('/api/events?sid=' + sid);
link.onopen = () => { $('#lost').hidden = true; };
link.onerror = () => { if (!window.__quitting) $('#lost').hidden = false; };
// The table is saved automatically, so closing is safe; only warn if saving has been failing.
window.addEventListener('beforeunload', e => { if (!window.__quitting && saveFailed && rows.some(r => !isEmpty(r))) { e.preventDefault(); e.returnValue = ''; } });

/* ---------- start-up ---------- */
$('#btn-quit').addEventListener('click', async () => {
  if (saveFailed && rows.some(r => !isEmpty(r)) && !confirm('Your table could not be saved on this computer. Quit anyway?')) return;
  if (!saveFailed) await saveNow();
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
  let saved = ''; try { saved = localStorage.getItem('tmPrefix') || ''; } catch (e) {}
  const info = await api('/api/info');
  const prefixes = info.prefixes || [];
  $('#prefix').value = saved || prefixes[0] || '10.0.0.';
  if (prefixes.length) {
    $('#detected').innerHTML = 'This computer is on: ' + prefixes.map(p => `<button class="link" data-p="${esc(p)}">${esc(p)}</button>`).join(' ');
    $('#detected').addEventListener('click', e => { if (e.target.dataset.p) $('#prefix').value = e.target.dataset.p; updatePrefixNote(); });
  }
  const st = (await api('/api/state_load')).state;
  const was = restore(st);
  showNaming(); renderLayout(); buildTable(); updatePrefixNote();
  $('#prefix').addEventListener('input', updatePrefixNote);
  if (was) { $('#restored').hidden = false; if (layout) $('#db-msg').textContent = `Event layout from ${layout.name || 'last time'} restored.`; validateNow(); }
  ready = true;
})();
</script>
</body>
</html>
"""
