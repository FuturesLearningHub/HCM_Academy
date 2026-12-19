/* HCM Academy · Completion report.
   Reads the Oracle Learning export (HCM Academy Results, from docs/Oracle_Specialization_Completion_Report_JobAid.md)
   in this tab, with no libraries and no network: CSV, or .xlsx unzipped in the browser.
   Each course (SCORM) is Complete or Not complete. A person has completed HCM Academy when every course is Complete and
   the post-assessment is 80% or more. Growth is the post-assessment score minus the pre-assessment score, in points.
   Every number is a plain calculation. No AI. No em or en dashes in visible text. */
(function(){
'use strict';

var CAT = window.HCMA_CATALOG, PASS = CAT.pass, DAY = 86400000;
var SECS = CAT.sections, COURSE = {};
CAT.courses.forEach(function(c){ COURSE[c.code] = c; });
var LEVELS = [{ k:'bu', one:'Business unit', many:'business units' }, { k:'dept', one:'Department', many:'departments' }, { k:'mgr', one:'Line manager', many:'line managers' }, { k:'person', one:'Person', many:'people' }];
var BANDS = [{ min:90, label:'Strong' }, { min:80, label:'Meets 80%' }, { min:60, label:'Developing' }, { min:0, label:'Start here' }];
var FILL = ['#efe9df', '#f2dfb4', '#CFAE70', '#946E24'], INK = ['#5e4f35', '#5e4612', '#2a2112', '#ffffff'];

var $ = function(s, r){ return (r || document).querySelector(s); };
var $$ = function(s, r){ return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
function esc(t){ return String(t === undefined || t === null ? '' : t).replace(/[&<>"']/g, function(c){ return { '&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;', "'":'&#39;' }[c]; }); }
function norm(s){ return String(s || '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim(); }
function num(v){ if(v === null || v === undefined) return null; var s = String(v).replace(/[,%\s]/g, ''); if(s === '' || s === '-') return null; var n = parseFloat(s); return isFinite(n) ? n : null; }
function ok(x){ return x !== null && x !== undefined && isFinite(x); }
function avg(a){ a = a.filter(ok); return a.length ? a.reduce(function(s, x){ return s + x; }, 0) / a.length : null; }
function median(a){ a = a.filter(ok).sort(function(x, y){ return x - y; }); if(!a.length) return null; var m = Math.floor(a.length / 2); return a.length % 2 ? a[m] : (a[m - 1] + a[m]) / 2; }
function pct(a, b){ return b ? Math.round(a / b * 100) : 0; }
function f0(n){ return ok(n) ? String(Math.round(n)) : ''; }
function sgn(n){ return ok(n) ? (n > 0 ? '+' : n < 0 ? '−' : '') + Math.abs(Math.round(n)) : ''; }
function fmtD(d){ return d ? d.toLocaleDateString('en-US', { month:'short', day:'numeric', year:'numeric' }) : ''; }
function iso(d){ return d ? d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2) : ''; }
function plural(n, one, many){ return n + ' ' + (n === 1 ? one : many); }
function daysBetween(a, b){ return Math.round((b - a) / DAY); }
function toast(t){ var e = document.createElement('div'); e.className = 'toast'; e.setAttribute('role', 'status'); e.textContent = t; document.body.appendChild(e); setTimeout(function(){ e.remove(); }, 2800); }
function band(v){ if(!ok(v)) return null; for(var i = 0; i < BANDS.length; i++) if(v >= BANDS[i].min) return { i:BANDS.length - 1 - i, label:BANDS[i].label }; return { i:0, label:BANDS[BANDS.length - 1].label }; }
function bandPill(v){ var b = band(v); return b ? '<span class="band b' + b.i + '">' + esc(b.label) + '</span>' : ''; }
function cband(v){ return v >= 90 ? 3 : v >= 60 ? 2 : v >= 30 ? 1 : 0; }

/* ---------- dates ---------- */
var MON = { jan:0, feb:1, mar:2, apr:3, may:4, jun:5, jul:6, aug:7, sep:8, oct:9, nov:10, dec:11 };
function parseDate(v){
  if(v === null || v === undefined || v === '') return null;
  if(v instanceof Date) return isNaN(v) ? null : v;
  var s = String(v).trim(), m;
  if(/^\d{5}(\.\d+)?$/.test(s)){ var n = parseFloat(s); if(n > 20000 && n < 80000) return new Date(Math.round((n - 25569) * DAY) + 12 * 3600000); }
  if((m = s.match(/^(\d{4})-(\d{1,2})-(\d{1,2})/))) return new Date(+m[1], +m[2] - 1, +m[3], 12);
  if((m = s.match(/^(\d{1,2})\/(\d{1,2})\/(\d{2,4})/))){ var y = +m[3]; if(y < 100) y += 2000; return new Date(y, +m[1] - 1, +m[2], 12); }
  if((m = s.match(/^(\d{1,2})[-\s]([A-Za-z]{3})[A-Za-z]*[-\s,]+(\d{2,4})/))){ var y2 = +m[3]; if(y2 < 100) y2 += 2000; if(MON[m[2].toLowerCase()] !== undefined) return new Date(y2, MON[m[2].toLowerCase()], +m[1], 12); }
  if((m = s.match(/^([A-Za-z]{3})[A-Za-z]*\.?\s+(\d{1,2}),?\s+(\d{4})/))){ if(MON[m[1].toLowerCase()] !== undefined) return new Date(+m[3], MON[m[1].toLowerCase()], +m[2], 12); }
  var d = new Date(s); return isNaN(d) ? null : new Date(d.getFullYear(), d.getMonth(), d.getDate(), 12);
}

/* ---------- reading files: CSV and .xlsx, no libraries ---------- */
function parseCSV(text){
  text = text.replace(/^﻿/, '');
  var first = text.split(/\r?\n/, 1)[0] || '';
  var counts = { ',':(first.match(/,/g) || []).length, '\t':(first.match(/\t/g) || []).length, ';':(first.match(/;/g) || []).length };
  var d = Object.keys(counts).sort(function(a, b){ return counts[b] - counts[a]; })[0];
  var rows = [], row = [], cell = '', q = false;
  for(var i = 0; i < text.length; i++){
    var c = text[i];
    if(q){ if(c === '"'){ if(text[i + 1] === '"'){ cell += '"'; i++; } else q = false; } else cell += c; }
    else if(c === '"') q = true;
    else if(c === d){ row.push(cell); cell = ''; }
    else if(c === '\n' || c === '\r'){ if(c === '\r' && text[i + 1] === '\n') i++; row.push(cell); rows.push(row); row = []; cell = ''; }
    else cell += c;
  }
  if(cell !== '' || row.length){ row.push(cell); rows.push(row); }
  return rows.filter(function(r){ return r.some(function(x){ return String(x).trim() !== ''; }); });
}
function u16(b, o){ return b[o] | (b[o + 1] << 8); }
function u32(b, o){ return (b[o] | (b[o + 1] << 8) | (b[o + 2] << 16) | (b[o + 3] << 24)) >>> 0; }
async function unzip(buf){
  var b = new Uint8Array(buf), e = -1;
  for(var i = b.length - 22; i >= Math.max(0, b.length - 70000); i--) if(u32(b, i) === 0x06054b50){ e = i; break; }
  if(e < 0) throw new Error('This does not look like an Excel .xlsx file.');
  var n = u16(b, e + 10), p = u32(b, e + 16), files = {};
  for(var k = 0; k < n; k++){
    var method = u16(b, p + 10), size = u32(b, p + 20), nl = u16(b, p + 28), xl = u16(b, p + 30), cl = u16(b, p + 32), lo = u32(b, p + 42);
    files[new TextDecoder().decode(b.subarray(p + 46, p + 46 + nl))] = { method:method, size:size, lo:lo };
    p += 46 + nl + xl + cl;
  }
  return async function(name){
    var f = files[name]; if(!f) return null;
    var start = f.lo + 30 + u16(b, f.lo + 26) + u16(b, f.lo + 28), data = b.subarray(start, start + f.size);
    if(f.method === 0) return new TextDecoder().decode(data);
    return await new Response(new Blob([data]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).text();
  };
}
async function parseXLSX(buf){
  var get = await unzip(buf), P = new DOMParser();
  var xml = function(t){ return t ? P.parseFromString(t, 'application/xml') : null; };
  var tags = function(d, t){ return d ? Array.prototype.slice.call(d.getElementsByTagNameNS('*', t)) : []; };
  var wb = xml(await get('xl/workbook.xml')), rels = xml(await get('xl/_rels/workbook.xml.rels'));
  var sheet = tags(wb, 'sheet')[0], rid = sheet && (sheet.getAttribute('r:id') || sheet.getAttributeNS('http://schemas.openxmlformats.org/officeDocument/2006/relationships', 'id'));
  var target = 'worksheets/sheet1.xml';
  tags(rels, 'Relationship').forEach(function(r){ if(r.getAttribute('Id') === rid) target = r.getAttribute('Target'); });
  var path = target.charAt(0) === '/' ? target.slice(1) : 'xl/' + target.replace(/^\.\//, '');
  var ss = tags(xml(await get('xl/sharedStrings.xml')), 'si').map(function(si){ return tags(si, 't').map(function(t){ return t.textContent; }).join(''); });
  var sh = xml(await get(path)); if(!sh) throw new Error('The first sheet in this workbook could not be read.');
  var out = [];
  tags(sh, 'row').forEach(function(r){
    var row = [];
    tags(r, 'c').forEach(function(c){
      var ref = c.getAttribute('r') || '', col = 0, m = ref.match(/^[A-Z]+/);
      if(m) for(var i = 0; i < m[0].length; i++) col = col * 26 + m[0].charCodeAt(i) - 64; else col = row.length + 1;
      var t = c.getAttribute('t'), v = tags(c, 'v')[0], val = v ? v.textContent : '';
      if(t === 's') val = ss[+val] || ''; else if(t === 'inlineStr') val = tags(c, 't').map(function(x){ return x.textContent; }).join('');
      row[col - 1] = val;
    });
    for(var j = 0; j < row.length; j++) if(row[j] === undefined) row[j] = '';
    if(row.some(function(x){ return String(x).trim() !== ''; })) out.push(row);
  });
  return out;
}

/* ---------- columns: the job aid's names first, then common Oracle variants ---------- */
var FIELDS = [
  { k:'name',     label:'Learner Name',     req:true, syn:['learner name', 'learner display name', 'display name', 'oracle name', 'person name', 'full name', 'employee name', 'worker name', 'name', 'learner'] },
  { k:'pid',      label:'Person Number',    syn:['person number', 'employee number', 'employee id', 'person id', 'worker number', 'emplid'] },
  { k:'bu',       label:'Business Unit',    syn:['business unit', 'business unit name', 'bu', 'division'] },
  { k:'dept',     label:'Department',       syn:['department', 'department name', 'dept', 'organization', 'organization name'] },
  { k:'mgr',      label:'Line Manager',     syn:['line manager', 'line manager name', 'manager', 'manager name', 'supervisor', 'supervisor name'] },
  { k:'code',     label:'Keywords (course code)', req:true, syn:['keywords', 'keyword', 'course code', 'code', 'learning item number', 'course number'] },
  { k:'title',    label:'Learning Item Title', syn:['learning item title', 'learning item', 'learning item name', 'course title', 'course name', 'title', 'course'] },
  { k:'status',   label:'Enrollment Status', syn:['enrollment status', 'status', 'completion status', 'learning status', 'assignment status'] },
  { k:'result',   label:'Result',           syn:['result', 'success status', 'pass fail'] },
  { k:'assigned', label:'Enrollment Date',  syn:['enrollment date', 'enrolled date', 'enrolled on', 'assigned date', 'assignment date', 'date assigned', 'assigned', 'start date'] },
  { k:'done',     label:'Completion Date',  syn:['completion date', 'completed date', 'date completed', 'completed on', 'completed'] },
  { k:'score',    label:'Score',            syn:['score', 'raw score', 'scaled score', 'assessment score', 'final', 'final percent', 'final pct'] }
];
var WIDE_KEYS = ['name', 'pid', 'bu', 'dept', 'mgr', 'assigned', 'score'];
function autoMap(headers, keys){
  var H = headers.map(norm), used = {}, map = {};
  FIELDS.forEach(function(f){
    if(keys && keys.indexOf(f.k) < 0) return;
    for(var s = 0; s < f.syn.length; s++) for(var i = 0; i < H.length; i++) if(!used[i] && H[i] === f.syn[s]){ map[f.k] = i; used[i] = 1; return; }
    for(var s2 = 0; s2 < f.syn.length; s2++){
      if(f.syn[s2].length < 5) continue;
      for(var i2 = 0; i2 < H.length; i2++) if(!used[i2] && H[i2].indexOf(f.syn[s2]) === 0){ map[f.k] = i2; used[i2] = 1; return; }
    }
  });
  return map;
}
var CODE_RE = /HCMA[\s_-]*ORA[\s_-]*(PRE|POST|\d{1,2}[\s_.-]+\d{1,2}(?!\d))/i;
/* HCMA-ORA-3-6, HCMA-ORA-03_06 and HCMA-ORA-03-06 are all course 03-06 */
function normCode(x){ var t = String(x).toUpperCase(), d = t.match(/\d+/g); return d ? ('0' + d[0]).slice(-2) + '-' + ('0' + d[1]).slice(-2) : t; }
function codeCols(headers){ var out = {}; headers.forEach(function(h, i){ var m = String(h).match(CODE_RE); if(m) out[normCode(m[1])] = i; }); return out; }
function findHeader(rows){
  var best = 0, bestScore = -1;
  for(var i = 0; i < Math.min(rows.length, 25); i++){
    var sc = Object.keys(autoMap(rows[i])).length + Object.keys(codeCols(rows[i])).length;
    if(sc > bestScore){ bestScore = sc; best = i; }
  }
  return best;
}

/* ---------- state ---------- */
var FILES = [];     /* { name, headers, rows, map, wide, codes } */
var PEOPLE = [];    /* everyone in the file, with their raw course records */
var BASE = [];      /* everyone enrolled on or before the as-of date */
var REQ = [];       /* the course codes a person must finish (the catalog, plus any other code in the file) */
var NOTES = [];
var SNAP = null;    /* the published report, once opened in the leader view */
var ADMIN = /^#admin\b/.test(location.hash);
var F = { bu:'', dept:'', mgr:'', status:'', asOf:today(), q:'' };
var SORT = { k:'name', dir:1 };
var LAG_ALL = false;
function today(){ var d = new Date(); d.setHours(12, 0, 0, 0); return d; }

var RANK = { none:0, prog:1, done:2 };
function stOf(s){
  var t = norm(s);
  if(!t) return '';
  if(/withdr|cancel|dropped|exempt|inactive|terminat|deleted|denied|rejected/.test(t)) return 'out';
  if(/not complete|incomplete|not taken|not started|not attempted|^no$/.test(t)) return 'none';
  if(/complet|passed|^pass|finish|satisf|^yes$|^fail/.test(t)) return 'done';
  if(/progress|started|attempt|ongoing/.test(t)) return 'prog';
  return 'none';
}
function resOf(s){ var t = norm(s); return /^pass|passed/.test(t) ? 'pass' : /^fail|failed/.test(t) ? 'fail' : null; }
function scoreOf(v){ var n = num(v); if(n === null) return null; if(n > 0 && n <= 1) n = n * 100; return n >= 0 && n <= 100 ? Math.round(n * 10) / 10 : null; }
function codeOf(kw, title){
  var m = String(kw || '').match(CODE_RE) || String(title || '').match(CODE_RE);
  if(m) return normCode(m[1]);
  var t = norm(title); if(!t) return null;
  if(/pre assessment/.test(t)) return 'PRE';
  if(/post assessment|final assessment/.test(t)) return 'POST';
  for(var i = 0; i < CAT.courses.length; i++) if(norm(CAT.courses[i].title) === t) return CAT.courses[i].code;
  return null;
}
function better(a, b){
  if(!a) return b;
  var e = { st:a.st, d:a.d, s:a.s, res:a.res };
  if(RANK[b.st] > RANK[e.st]) e.st = b.st;
  if(b.d && (!e.d || b.d > e.d)) e.d = b.d;
  if(b.res === 'pass' || (b.res === 'fail' && !e.res)) e.res = b.res;
  if(ok(b.s) && (!ok(e.s) || b.s > e.s)) e.s = b.s;
  return e;
}

function build(){
  var byKey = {}, list = [], seen = {}, noId = 0, other = 0, out = {}, unscored = 0;
  NOTES = [];
  FILES.forEach(function(file){
    var m = file.map, g = function(r, k){ return m[k] === undefined ? '' : String(r[m[k]] === undefined ? '' : r[m[k]]).trim(); };
    file.rows.forEach(function(r){
      var name = g(r, 'name'), pid = g(r, 'pid');
      if(!name && !pid) return;
      var key = pid ? 'p:' + pid.toLowerCase() : 'n:' + norm(name);
      var p = byKey[key];
      if(!p){ p = byKey[key] = { key:key, name:name, pid:pid, bu:'', dept:'', mgr:'', assigned:null, c:{} }; list.push(p); if(!pid) noId++; }
      ['name', 'bu', 'dept', 'mgr'].forEach(function(k){ var v = g(r, k); if(v) p[k] = v; });
      var as = parseDate(g(r, 'assigned')); if(as && (!p.assigned || as < p.assigned)) p.assigned = as;
      var put = function(code, st, d, s, res){
        if(st === 'out'){ out[key] = 1; return; }
        if(code === 'POST' && !res && ok(s)) res = s >= PASS ? 'pass' : 'fail';
        if(code !== 'POST' && code !== 'PRE' && st === 'prog' && d) st = 'done';
        seen[code] = 1;
        p.c[code] = better(p.c[code], { st:st || (d ? 'done' : 'none'), d:d, s:s, res:res });
      };
      if(file.wide){
        Object.keys(file.codes).forEach(function(code){
          var cell = String(r[file.codes[code]] === undefined ? '' : r[file.codes[code]]).trim();
          var res = code === 'POST' ? resOf(cell) : null, s = code === 'POST' ? scoreOf(g(r, 'score')) : null;
          put(code, res ? 'done' : stOf(cell), null, s, res);
        });
      } else {
        var code = codeOf(g(r, 'code'), g(r, 'title'));
        if(!code){ other++; return; }
        var d = parseDate(g(r, 'done')), s = code === 'PRE' || code === 'POST' ? scoreOf(g(r, 'score')) : null;
        var st = stOf(g(r, 'status')) || stOf(g(r, 'result'));
        if(st !== 'out' && (code === 'PRE' || code === 'POST') && ok(s) && st !== 'done') st = 'done';
        put(code, st, d, s, code === 'POST' ? resOf(g(r, 'result')) : null);
      }
    });
  });
  var codes = Object.keys(seen).filter(function(c){ return /^\d{2}-\d{2}$/.test(c); });
  var order = CAT.courses.map(function(c){ return c.code; });
  REQ = order.concat(codes.filter(function(c){ return order.indexOf(c) < 0; }).sort());
  PEOPLE = list.filter(function(p){ return !out[p.key]; });
  PEOPLE.forEach(function(p){
    p.bu = p.bu || 'No business unit'; p.dept = p.dept || 'No department'; p.mgr = p.mgr || 'No manager listed';
    if(p.c.POST && p.c.POST.st === 'done' && !p.c.POST.res) unscored++;
  });
  var outN = list.length - PEOPLE.length, missing = order.filter(function(c){ return !seen[c]; }).length;
  if(noId) NOTES.push(plural(noId, 'person has', 'people have') + ' no Person Number, so they were matched by name.');
  if(outN) NOTES.push(plural(outN, 'withdrawn or cancelled enrollment is', 'withdrawn or cancelled enrollments are') + ' left out.');
  if(other) NOTES.push(plural(other, 'row is not an HCM Academy course', 'rows are not HCM Academy courses') + ' (no HCMA-ORA code) and were skipped.');
  if(missing && missing < order.length) NOTES.push(missing + ' of the ' + order.length + ' courses have no rows in the file; they count as Not complete for everyone.');
  if(codes.length > order.length) NOTES.push('The file has ' + (REQ.length - order.length) + ' course code(s) not in this page’s list; they count toward completion.');
  if(unscored) NOTES.push(plural(unscored, 'post-assessment is', 'post-assessments are') + ' marked complete with no score; without a score of 80% or more they do not count as passed.');
  if(!seen.PRE) NOTES.push('The file has no pre-assessment rows (HCMA-ORA-PRE), so growth cannot be shown.');
}

/* Everything that depends on the as-of date: a course finished after it counts as not yet finished. */
function derive(p){
  var a = F.asOf, at = function(e){ return e && !(e.d && e.d > a) ? e : null; };
  p.in = !(p.assigned && p.assigned > a);
  var cd = 0, prog = false, last = null, sec = {};
  REQ.forEach(function(code){
    var e = p.c[code], s = COURSE[code] ? COURSE[code].sec : parseInt(code, 10);
    if(e && e.st === 'done' && at(e)){ cd++; sec[s] = (sec[s] || 0) + 1; if(e.d && (!last || e.d > last)) last = e.d; }
    else if(e && e.st === 'prog') prog = true;
  });
  p.cd = cd; p.sec = sec;
  var pre = at(p.c.PRE), post = at(p.c.POST);
  p.preTaken = !!(pre && (pre.st === 'done' || ok(pre.s)));
  p.pre = p.preTaken && ok(pre.s) ? pre.s : null;
  p.postTaken = !!(post && (post.st === 'done' || ok(post.s)));
  p.post = p.postTaken && ok(post.s) ? post.s : null;
  p.passed = p.postTaken && post.res === 'pass';
  p.failed = p.postTaken && post.res === 'fail';
  [pre, post].forEach(function(e){ if(e && e.d && (!last || e.d > last)) last = e.d; });
  p.last = last;
  p.status = p.passed && cd >= REQ.length ? 'done' : (p.preTaken || cd || prog || p.postTaken) ? 'prog' : 'none';
  p.finished = p.status === 'done' ? (post.d && (!last || post.d >= last) ? post.d : last) : null;
  p.days = p.finished && p.assigned ? Math.max(0, daysBetween(p.assigned, p.finished)) : null;
  p.growth = ok(p.pre) && ok(p.post) ? p.post - p.pre : null;
  var since = last || p.assigned;
  p.idle = p.status === 'prog' && since ? daysBetween(since, a) : null;
  p.stall = p.idle !== null && p.idle >= 30;
  p.waiting = p.status === 'none' && p.assigned ? daysBetween(p.assigned, a) : null;
}

/* ---------- filtering and grouping ---------- */
function inScope(p){
  if(F.bu && p.bu !== F.bu) return false;
  if(F.dept && p.dept !== F.dept) return false;
  if(F.mgr && p.mgr !== F.mgr) return false;
  if(F.status === 'fail') return p.failed && !p.passed;
  if(F.status === 'stall') return p.stall;
  if(F.status && p.status !== F.status) return false;
  return true;
}
function scope(){ return BASE.filter(inScope); }
function childLevel(){ if(!F.bu) return 0; if(!F.dept) return 1; if(!F.mgr) return 2; return 3; }
function secCount(n){ return REQ.filter(function(c){ return (COURSE[c] ? COURSE[c].sec : parseInt(c, 10)) === n; }).length; }
function groupBy(ps, k){
  var g = {}, out = [];
  ps.forEach(function(p){ var v = p[k]; if(!g[v]){ g[v] = { name:v, people:[] }; out.push(g[v]); } g[v].people.push(p); });
  return out.map(stats);
}
function stats(g){
  var ps = g.people, both = ps.filter(function(p){ return p.growth !== null; }), N = REQ.length || 1;
  g.n = ps.length;
  g.done = ps.filter(function(p){ return p.status === 'done'; }).length;
  g.prog = ps.filter(function(p){ return p.status === 'prog'; }).length;
  g.none = g.n - g.done - g.prog;
  g.cdAvg = avg(ps.map(function(p){ return p.cd / N * 100; }));
  g.allCourses = ps.filter(function(p){ return p.cd >= REQ.length; }).length;
  g.preTaken = ps.filter(function(p){ return p.preTaken; }).length;
  g.preScored = ps.filter(function(p){ return ok(p.pre); });
  g.preAvg = avg(ps.map(function(p){ return p.pre; }));
  g.postTaken = ps.filter(function(p){ return p.postTaken; }).length;
  g.postScored = ps.filter(function(p){ return ok(p.post); });
  g.postAvg = avg(ps.map(function(p){ return p.post; }));
  g.passed = ps.filter(function(p){ return p.passed; }).length;
  g.failed = ps.filter(function(p){ return p.failed && !p.passed; }).length;
  g.both = both.length;
  g.bothPre = avg(both.map(function(p){ return p.pre; })); g.bothPost = avg(both.map(function(p){ return p.post; }));
  g.growth = avg(both.map(function(p){ return p.growth; }));
  g.improved = both.filter(function(p){ return p.growth > 0; }).length;
  g.days = median(ps.map(function(p){ return p.days; }));
  g.daysN = ps.filter(function(p){ return p.days !== null; }).length;
  g.stall = ps.filter(function(p){ return p.stall; }).length;
  g.meetPre = g.preScored.filter(function(p){ return p.pre >= PASS; }).length;
  g.meetPost = g.postScored.filter(function(p){ return p.post >= PASS; }).length;
  g.secPct = SECS.map(function(s){ var c = secCount(s.n); return c && g.n ? ps.reduce(function(t, p){ return t + (p.sec[s.n] || 0); }, 0) / (c * g.n) * 100 : null; });
  return g;
}

/* ---------- SVG helpers: every chart draws at its card's real width, so 12px text is 12px ---------- */
function boxW(el){ var w = Math.round(el.getBoundingClientRect().width); return Math.max(420, w || 560); }
function svg(w, h, body, label){ return '<svg viewBox="0 0 ' + w + ' ' + h + '" role="img" aria-label="' + esc(label || '') + '">' + body + '</svg>'; }
function t(x, y, s, cls, anchor){ return '<text x="' + x + '" y="' + y + '"' + (cls ? ' class="' + cls + '"' : '') + (anchor ? ' text-anchor="' + anchor + '"' : '') + '>' + esc(s) + '</text>'; }
function trunc(s, n){ s = String(s); return s.length > n ? s.slice(0, n - 1) + '…' : s; }
function bindCells(el, fn){
  $$('g.cell', el).forEach(function(c){
    var go = function(){ fn(c); };
    c.addEventListener('click', go);
    c.addEventListener('keydown', function(e){ if(e.key === 'Enter' || e.key === ' '){ e.preventDefault(); go(); } });
  });
}
function cellAttrs(name, label, pkey){ return ' class="cell" tabindex="0" role="button" aria-label="' + esc(label) + '" data-name="' + esc(name) + '"' + (pkey ? ' data-pkey="' + esc(pkey) + '"' : ''); }

/* ---------- rendering ---------- */
function render(){
  PEOPLE.forEach(derive);
  BASE = PEOPLE.filter(function(p){ return p.in; });
  var ps = scope(), all = stats({ people:ps }), lvl = childLevel(), L = LEVELS[lvl];
  $('#fCount').innerHTML = '<b>' + ps.length + '</b> of ' + BASE.length + ' people';
  $('#asofLab').textContent = 'As of ' + fmtD(F.asOf);
  $('#compKick').textContent = 'Pre-assessment, ' + REQ.length + ' courses, post-assessment';
  crumbs();
  var groups = lvl < 3 ? groupBy(ps, L.k).sort(function(a, b){ return b.n - a.n || (a.name < b.name ? -1 : 1); }) : [];
  tiles(all);
  insights(ps, all, groups, L);
  stdChart(all, groups, L); meetChart(all, groups, L);
  explorer(groups, ps, L);
  hist(ps); dumbbell(groups, L, ps);
  heat(groups, ps, L, all); lagChart(ps); pace(ps);
  funnel(all); weeks(ps); compChart(groups, L);
  lists(ps);
  table();
}
function crumbs(){
  var parts = ['<button type="button" data-lv="-1">Everyone</button>'];
  if(F.bu) parts.push('<span class="sep">/</span>' + (F.dept ? '<button type="button" data-lv="0">' + esc(F.bu) + '</button>' : '<b>' + esc(F.bu) + '</b>'));
  if(F.dept) parts.push('<span class="sep">/</span>' + (F.mgr ? '<button type="button" data-lv="1">' + esc(F.dept) + '</button>' : '<b>' + esc(F.dept) + '</b>'));
  if(F.mgr) parts.push('<span class="sep">/</span><b>' + esc(F.mgr) + '</b>');
  $('#crumbs').innerHTML = parts.join(' ');
  $('#pictureH').innerHTML = F.mgr ? esc(F.mgr) + '&rsquo;s team' : F.dept ? esc(F.dept) : F.bu ? esc(F.bu) : 'The picture';
}
var NONE = '<span style="font-size:1.4rem">None yet</span>';
function tile(lab, big, small, sub, meter, dark){ return '<div class="tile' + (dark ? ' dark' : '') + '"><div class="lab">' + lab + '</div><div class="big">' + big + (small ? '<small>' + small + '</small>' : '') + '</div><div class="sub">' + sub + '</div>' + (ok(meter) ? '<div class="meter" aria-hidden="true"><i style="width:' + Math.max(0, Math.min(100, meter)) + '%"></i></div>' : '') + '</div>'; }
function tiles(a){
  var h = '';
  h += tile('Completed HCM Academy', pct(a.done, a.n) + '%', a.done + ' of ' + a.n, '<b>' + a.prog + '</b> in progress, <b>' + a.none + '</b> not started', pct(a.done, a.n), true);
  h += tile('Courses complete', a.n ? f0(a.cdAvg) + '%' : NONE, a.n ? 'on average' : '', '<b>' + a.allCourses + '</b> ' + (a.allCourses === 1 ? 'person has' : 'people have') + ' all ' + REQ.length + ' complete', a.cdAvg);
  h += tile('Passed the final', a.postTaken ? pct(a.passed, a.postTaken) + '%' : NONE, a.postTaken ? a.passed + ' of ' + a.postTaken : '', a.failed ? '<b>' + a.failed + '</b> of those who took it are below 80%' : a.postTaken ? 'Nobody is below 80%' : 'The post-assessment, 80% to pass', a.postTaken ? pct(a.passed, a.postTaken) : null);
  h += tile('Average growth', a.both ? '<span class="' + (a.growth >= 0 ? 'up' : 'down') + '">' + sgn(a.growth) + '</span>' : NONE, a.both ? 'points' : '', a.both ? '<b>' + pct(a.improved, a.both) + '%</b> improved. ' + f0(a.bothPre) + '% to ' + f0(a.bothPost) + '% for the ' + a.both + ' with both scores' : 'Appears once people take the post-assessment', a.both ? pct(a.improved, a.both) : null);
  h += tile('Pre-assessment average', ok(a.preAvg) ? f0(a.preAvg) + '%' : NONE, ok(a.preAvg) ? a.preTaken + ' took it' : '', ok(a.preAvg) ? bandPill(a.preAvg) + ' <b>' + pct(a.meetPre, a.preScored.length) + '%</b> already at 80% or more' : a.preTaken + ' of ' + a.n + ' took it', a.preAvg);
  h += tile('Median days to finish', ok(a.days) ? f0(a.days) : NONE, ok(a.days) ? 'days' : '', '<b>' + a.stall + '</b> stalled: nothing finished in 30 days', null);
  $('#tiles').innerHTML = h;
}
function card(kind, lab, say, why, extra){ return '<div class="in-card ' + kind + (extra ? ' ' + extra : '') + '"><p class="lab">' + lab + '</p><p class="say">' + say + '</p><p class="why">' + why + '</p></div>'; }
function insights(ps, all, groups, L){
  var out = [], MIN = 3;
  var gC = groups.filter(function(g){ return g.n >= MIN; }).sort(function(a, b){ return b.done / b.n - a.done / a.n || b.cdAvg - a.cdAvg; });
  if(gC.length >= 2){
    var lo = gC[gC.length - 1];
    out.push(card('good', 'Completion leader', esc(gC[0].name) + ': <b>' + pct(gC[0].done, gC[0].n) + '%</b> finished.', gC[0].done + ' of ' + gC[0].n + ', with ' + f0(gC[0].cdAvg) + '% of courses complete on average.' + (lo !== gC[0] ? ' Lowest: ' + esc(lo.name) + ' at ' + pct(lo.done, lo.n) + '% (' + f0(lo.cdAvg) + '% of courses).' : '')));
  }
  var gG = groups.filter(function(g){ return g.both >= MIN; }).sort(function(a, b){ return b.growth - a.growth; });
  if(gG.length >= 2 && gG[0].growth > 0) out.push(card('good', 'Most growth', esc(gG[0].name) + ' grew most: <b>' + sgn(gG[0].growth) + ' points</b>.', 'Average ' + f0(gG[0].bothPre) + '% on the pre-assessment to ' + f0(gG[0].bothPost) + '% on the post for ' + plural(gG[0].both, 'person', 'people') + ', against ' + sgn(all.growth) + ' across this view.'));
  var gM = groups.filter(function(g){ return g.postScored.length >= MIN; }).sort(function(a, b){ return b.postAvg - a.postAvg; });
  if(gM.length >= 2) out.push(card('good', 'Highest post-assessment scores', esc(gM[0].name) + ' averages <b>' + f0(gM[0].postAvg) + '%</b>.', pct(gM[0].meetPost, gM[0].postScored.length) + '% of ' + gM[0].postScored.length + ' scored 80% or more. Across this view: ' + f0(all.postAvg) + '% average.'));
  var sp = all.secPct.map(function(v, i){ return { v:v, s:SECS[i] }; }).filter(function(x){ return ok(x.v); }).sort(function(a, b){ return a.v - b.v; });
  if(sp.length >= 2 && all.n && sp[sp.length - 1].v - sp[0].v >= 5) out.push(card('act', 'Section that lags', 'Section ' + sp[0].s.n + ', ' + esc(sp[0].s.name) + ': <b>' + f0(sp[0].v) + '%</b> of its courses complete.', 'Highest: Section ' + sp[sp.length - 1].s.n + ', ' + esc(sp[sp.length - 1].s.name) + ', at ' + f0(sp[sp.length - 1].v) + '%. See <b>Where the courses lag</b>.'));
  var cr = courseRates(ps).filter(function(c){ return c.n; });
  if(cr.length && all.prog >= MIN){
    var started = ps.filter(function(p){ return p.cd > 0; });
    var cs = courseRates(started).sort(function(a, b){ return a.v - b.v; })[0];
    if(cs && started.length >= MIN) out.push(card('act', 'Course people skip', esc(cs.label) + ': <b>' + f0(cs.v) + '%</b>.', 'The least-finished course among the ' + started.length + ' people who have started the courses. Worth a reminder, or a look at the course.'));
  }
  if(all.failed) out.push(card('risk', 'Final not passed', plural(all.failed, 'person is', 'people are') + ' below 80% on the post-assessment.', 'They get one retake. After a second miss the assessment closes and their manager is told (job aid, Part 6). The list is under Follow-ups.'));
  if(all.stall) out.push(card('act', 'Stalled', plural(all.stall, 'person has', 'people have') + ' not finished a course in 30 days.', 'In progress, with no completion since. The list is under Follow-ups.'));
  var wait = ps.filter(function(p){ return p.waiting !== null && p.waiting >= 14; }).length;
  if(wait) out.push(card('act', 'Not started yet', plural(wait, 'person', 'people') + ' enrolled 14 or more days ago and have not begun.', 'Not even the pre-assessment. The list is under Follow-ups.'));
  var gP = groups.filter(function(g){ return g.daysN >= MIN; }).sort(function(a, b){ return a.days - b.days; });
  if(gP.length >= 2) out.push(card('good', 'Fastest pace', esc(gP[0].name) + ' finishes in <b>' + f0(gP[0].days) + ' days</b>.', 'Median days from enrollment to completing HCM Academy, for ' + gP[0].daysN + ' people. Across this view: ' + f0(all.days) + ' days.'));
  var top = ps.filter(function(p){ return p.growth !== null && p.growth > 0; }).sort(function(a, b){ return b.growth - a.growth; }).slice(0, 5);
  if(top.length) out.push(card('good', 'Biggest individual gains', top.map(function(p){ return esc(p.name) + ' <b>' + sgn(p.growth) + '</b>'; }).join(', ') + '.', 'Points from the pre-assessment to the post-assessment. Worth recognizing.', 'p-names'));
  if(NOTES.length) out.push(card('info', 'About the data', 'Checked ' + plural(PEOPLE.length, 'person', 'people') + ' and ' + REQ.length + ' courses.', NOTES.map(esc).join(' ')));
  $('#insights').innerHTML = out.join('') || '<p class="empty">Not enough people in this view for comparisons yet.</p>';
}

function groupRows(all, groups, L){
  var lvl = childLevel();
  if(lvl === 3) return [{ name:'This team', g:all, bold:true }].concat(all.people.filter(function(p){ return ok(p.pre) || ok(p.post); }).slice(0, 14).map(function(p){ return { name:p.name, g:{ preAvg:p.pre, postAvg:p.post, preScored:ok(p.pre) ? [p] : [], postScored:ok(p.post) ? [p] : [], meetPre:p.pre >= PASS ? 1 : 0, meetPost:p.post >= PASS ? 1 : 0 } }; }));
  return [{ name:'Overall', g:all, bold:true }].concat(groups.slice(0, 12).map(function(g){ return { name:g.name, g:g }; }));
}
function stdChart(all, groups, L){
  var el = $('#cStd'), rows = groupRows(all, groups, L), lvl = childLevel();
  $('#stdH').textContent = 'Pre and post averages by ' + (lvl < 3 ? L.one.toLowerCase() : 'person');
  if(!ok(all.preAvg) && !ok(all.postAvg)){ el.innerHTML = '<p class="empty">No scores in this view yet.</p>'; return; }
  var W = boxW(el), rowH = 30, pad = 170, H = rows.length * rowH + 30, x = function(v){ return pad + v / 100 * (W - pad - 70); }, b = '';
  [[0, 60], [60, 80], [80, 90], [90, 100]].forEach(function(z, i){ b += '<rect x="' + x(z[0]) + '" y="4" width="' + (x(z[1]) - x(z[0])) + '" height="' + (rows.length * rowH) + '" fill="' + FILL[i] + '" opacity=".35"/>'; });
  [0, 20, 40, 60, 80, 100].forEach(function(v){ b += t(x(v), rows.length * rowH + 22, v + '%', 'm', 'middle'); });
  b += '<line x1="' + x(PASS) + '" x2="' + x(PASS) + '" y1="0" y2="' + (rows.length * rowH + 8) + '" stroke="#1C1C1C" stroke-width="2"/>';
  rows.forEach(function(r, i){
    var y = 4 + i * rowH + rowH / 2, a = r.g.preAvg, z = r.g.postAvg;
    b += t(0, y + 4, trunc(r.name, 24), r.bold ? 'b' : '');
    if(ok(a) && ok(z)) b += '<line x1="' + x(a) + '" x2="' + x(z) + '" y1="' + y + '" y2="' + y + '" stroke="#946E24" stroke-width="3" opacity=".5"/>';
    if(ok(a)) b += '<circle cx="' + x(a) + '" cy="' + y + '" r="6" fill="#9a9a9a"><title>' + esc(r.name) + ', pre ' + f0(a) + '%</title></circle>';
    if(ok(z)) b += '<circle cx="' + x(z) + '" cy="' + y + '" r="7" fill="#946E24" stroke="#fff" stroke-width="2"><title>' + esc(r.name) + ', post ' + f0(z) + '%</title></circle>';
    b += t(W - 2, y + 4, (ok(a) ? f0(a) : '') + (ok(z) ? ' → ' + f0(z) : ''), r.bold ? 'b' : 'm', 'end');
  });
  el.innerHTML = svg(W, H, b, 'Average pre-assessment and post-assessment scores against 80%');
}
function meetChart(all, groups, L){
  var el = $('#cMeet'), rows = groupRows(all, groups, L).filter(function(r){ return r.g.preScored.length || r.g.postScored.length; }), lvl = childLevel();
  $('#meetH').textContent = 'Who meets the Standard, by ' + (lvl < 3 ? L.one.toLowerCase() : 'person');
  if(!rows.length){ el.innerHTML = '<p class="empty">No scores in this view yet.</p>'; return; }
  var W = boxW(el), rowH = 38, pad = 170, H = rows.length * rowH + 4, w = W - pad - 46, x = function(v){ return pad + v / 100 * w; }, b = '';
  rows.forEach(function(r, i){
    var y = 2 + i * rowH, pre = r.g.preScored.length ? pct(r.g.meetPre, r.g.preScored.length) : null, post = r.g.postScored.length ? pct(r.g.meetPost, r.g.postScored.length) : null;
    b += t(0, y + 20, trunc(r.name, 24), r.bold ? 'b' : '');
    b += '<rect x="' + pad + '" y="' + (y + 4) + '" width="' + w + '" height="12" rx="3" fill="#f2f0ec"/>';
    if(pre !== null) b += '<rect x="' + pad + '" y="' + (y + 4) + '" width="' + (x(pre) - pad) + '" height="12" rx="3" fill="#b9b9b9"><title>Pre: ' + pre + '% of ' + r.g.preScored.length + '</title></rect>' + t(x(pre) + 5, y + 14, pre + '%', 'm');
    b += '<rect x="' + pad + '" y="' + (y + 19) + '" width="' + w + '" height="12" rx="3" fill="#f2f0ec"/>';
    if(post !== null) b += '<rect x="' + pad + '" y="' + (y + 19) + '" width="' + (x(post) - pad) + '" height="12" rx="3" fill="#CFAE70"><title>Post: ' + post + '% of ' + r.g.postScored.length + '</title></rect>' + t(x(post) + 5, y + 29, post + '%', 'b');
  });
  el.innerHTML = svg(W, H, b, 'Share scoring 80% or more, pre and post') + '<div class="key"><span><i style="background:#b9b9b9"></i>Pre</span><span><i style="background:var(--gold)"></i>Post</span></div>';
}
function drill(name){
  var lvl = childLevel();
  if(lvl === 0) F.bu = name; else if(lvl === 1) F.dept = name; else if(lvl === 2) F.mgr = name;
  syncFilters(); render(); $('#crumbs').scrollIntoView({ behavior:'smooth', block:'start' });
}
function rowKeys(tb, fn){ $$('tr.go', tb).forEach(function(r){ var go = function(){ fn(r); }; r.addEventListener('click', go); r.addEventListener('keydown', function(e){ if(e.key === 'Enter'){ e.preventDefault(); go(); } }); }); }
function explorer(groups, ps, L){
  var lvl = childLevel(), th = $('#expl thead'), tb = $('#expl tbody');
  $('#explH').textContent = lvl < 3 ? 'By ' + L.one.toLowerCase() : 'The people in ' + (F.mgr ? F.mgr + '’s team' : 'this view');
  if(lvl < 3){
    th.innerHTML = '<tr><th scope="col">' + L.one + '</th><th scope="col" class="num">People</th><th scope="col" class="num">Completed</th><th scope="col" class="num">Courses complete</th><th scope="col" class="num">Pre avg</th><th scope="col" class="num">Post avg</th><th scope="col" class="num">Growth</th><th scope="col" class="num">Passed final</th><th scope="col" class="num">Below 80%</th><th scope="col" class="num">Median days</th><th scope="col" class="num">Stalled</th><th scope="col">Band</th></tr>';
    tb.innerHTML = groups.map(function(g){
      return '<tr class="go" tabindex="0" data-name="' + esc(g.name) + '"><td>' + esc(g.name) + '</td><td class="num">' + g.n + '</td><td class="num">' + pct(g.done, g.n) + '%</td><td class="num">' + f0(g.cdAvg) + '%</td><td class="num">' + (ok(g.preAvg) ? f0(g.preAvg) + '%' : '') + '</td><td class="num">' + (ok(g.postAvg) ? f0(g.postAvg) + '%' : '') + '</td><td class="num ' + (g.growth > 0 ? 'up' : g.growth < 0 ? 'down' : '') + '">' + (g.both ? sgn(g.growth) : '') + '</td><td class="num">' + (g.postTaken ? g.passed + ' of ' + g.postTaken : '') + '</td><td class="num">' + (g.failed || '') + '</td><td class="num">' + f0(g.days) + '</td><td class="num">' + (g.stall || '') + '</td><td>' + bandPill(g.postAvg) + '</td></tr>';
    }).join('') || '<tr><td colspan="12" class="note">Nobody in this view.</td></tr>';
    rowKeys(tb, function(r){ drill(r.getAttribute('data-name')); });
  } else {
    th.innerHTML = '<tr><th scope="col">Person</th><th scope="col">Status</th><th scope="col" class="num">Courses</th><th scope="col" class="num">Pre</th><th scope="col" class="num">Post</th><th scope="col" class="num">Growth</th><th scope="col">Completed</th><th scope="col">Band</th></tr>';
    tb.innerHTML = ps.map(function(p){
      return '<tr class="go" tabindex="0" data-pkey="' + esc(p.key) + '"><td>' + esc(p.name) + '</td><td>' + statusPill(p) + '</td><td class="num">' + p.cd + ' of ' + REQ.length + '</td><td class="num">' + (ok(p.pre) ? f0(p.pre) + '%' : '') + '</td><td class="num">' + (ok(p.post) ? f0(p.post) + '%' : '') + '</td><td class="num ' + (p.growth > 0 ? 'up' : p.growth < 0 ? 'down' : '') + '">' + sgn(p.growth) + '</td><td>' + fmtD(p.finished) + '</td><td>' + bandPill(p.post) + '</td></tr>';
    }).join('') || '<tr><td colspan="8" class="note">Nobody in this view.</td></tr>';
    rowKeys(tb, function(r){ openPerson(r.getAttribute('data-pkey')); });
  }
}
function hist(ps){
  var el = $('#cHist'), bins = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90], W = boxW(el), H = 220, pad = 30, bw = (W - pad) / bins.length;
  var count = function(k){ return bins.map(function(lo, i){ return ps.filter(function(p){ var v = p[k]; return ok(v) && v >= lo && (i === bins.length - 1 ? v <= 100 : v < lo + 10); }).length; }); };
  var a = count('pre'), c = count('post'), max = Math.max.apply(null, a.concat(c, [1])), y = function(v){ return H - 30 - v / max * (H - 50); }, b = '';
  if(!a.some(Boolean) && !c.some(Boolean)){ el.innerHTML = '<p class="empty">No scores in this view yet.</p>'; return; }
  var bx = pad + PASS / 100 * (W - pad);
  b += '<line x1="' + bx + '" x2="' + bx + '" y1="10" y2="' + (H - 30) + '" stroke="#1C1C1C" stroke-dasharray="4 3"/>' + t(bx + 4, 18, '80% to pass', 'm');
  bins.forEach(function(lo, i){
    var x0 = pad + i * bw, hi = i === bins.length - 1 ? 100 : lo + 9;
    b += '<rect x="' + (x0 + 3) + '" y="' + y(a[i]) + '" width="' + Math.max(1, bw / 2 - 4) + '" height="' + (H - 30 - y(a[i])) + '" fill="#cfcfcf" rx="2"><title>Pre ' + lo + ' to ' + hi + '%: ' + a[i] + '</title></rect>';
    b += '<rect x="' + (x0 + bw / 2 + 1) + '" y="' + y(c[i]) + '" width="' + Math.max(1, bw / 2 - 4) + '" height="' + (H - 30 - y(c[i])) + '" fill="#CFAE70" rx="2"><title>Post ' + lo + ' to ' + hi + '%: ' + c[i] + '</title></rect>';
    b += t(x0 + bw / 2, H - 12, lo + (i === bins.length - 1 ? '+' : 's'), 'm', 'middle');
  });
  b += '<line class="gl" x1="' + pad + '" x2="' + W + '" y1="' + (H - 30) + '" y2="' + (H - 30) + '"/>' + t(0, y(max) + 4, max, 'm') + t(0, H - 30, 0, 'm');
  el.innerHTML = svg(W, H, b, 'How many people at each score band, pre and post');
}
function dumbbell(groups, L, ps){
  var el = $('#cDumb'), lvl = childLevel(), rows = groups.filter(function(g){ return g.both; }).sort(function(a, b){ return b.growth - a.growth; }).slice(0, 16);
  $('#dumbH').textContent = 'Growth by ' + (lvl < 3 ? L.one.toLowerCase() : 'person');
  if(lvl === 3) rows = ps.filter(function(p){ return p.growth !== null; }).map(function(p){ return { name:p.name, bothPre:p.pre, bothPost:p.post, growth:p.growth }; }).sort(function(a, b){ return b.growth - a.growth; }).slice(0, 16);
  if(!rows.length){ el.innerHTML = '<p class="empty">Growth appears once people in this view take both assessments.</p>'; return; }
  var W = boxW(el), pad = 170, rh = 26, H = rows.length * rh + 26;
  var lo = Math.min.apply(null, rows.map(function(r){ return Math.min(r.bothPre, r.bothPost); })), hi = Math.max.apply(null, rows.map(function(r){ return Math.max(r.bothPre, r.bothPost); }));
  lo = Math.max(0, Math.floor(lo / 10) * 10 - 10); hi = Math.min(100, Math.ceil(hi / 10) * 10 + 10); if(hi <= lo) hi = lo + 10;
  var x = function(v){ return pad + (v - lo) / (hi - lo) * (W - pad - 50); }, b = '';
  for(var v = lo; v <= hi; v += 10) b += '<line class="gl" x1="' + x(v) + '" x2="' + x(v) + '" y1="4" y2="' + (H - 20) + '"/>' + t(x(v), H - 6, v + '%', 'm', 'middle');
  if(PASS >= lo && PASS <= hi) b += '<line x1="' + x(PASS) + '" x2="' + x(PASS) + '" y1="2" y2="' + (H - 20) + '" stroke="#1C1C1C" stroke-width="2"/>';
  rows.forEach(function(r, i){
    var y = 14 + i * rh, col = r.growth >= 0 ? '#946E24' : '#A94438';
    b += t(0, y + 4, trunc(r.name, 24), '');
    b += '<line x1="' + x(r.bothPre) + '" x2="' + x(r.bothPost) + '" y1="' + y + '" y2="' + y + '" stroke="' + col + '" stroke-width="3"/>';
    b += '<circle cx="' + x(r.bothPre) + '" cy="' + y + '" r="5" fill="#9a9a9a"/><circle cx="' + x(r.bothPost) + '" cy="' + y + '" r="6" fill="' + col + '"><title>' + esc(r.name) + ': ' + f0(r.bothPre) + '% to ' + f0(r.bothPost) + '%</title></circle>';
    b += t(W - 2, y + 4, sgn(r.growth), r.growth >= 0 ? 'b' : 'm', 'end');
  });
  el.innerHTML = svg(W, H, b, 'Pre and post averages by group, with growth in points');
}
function heat(groups, ps, L, all){
  var el = $('#cHeat'), lvl = childLevel(), rows = groups.slice(0, 24).map(function(g){ return { name:g.name, n:g.n, all:g.cdAvg, sec:g.secPct }; });
  $('#heatH').textContent = 'Sections by ' + (lvl < 3 ? L.one.toLowerCase() : 'person');
  if(lvl === 3) rows = ps.map(function(p){ return { name:p.name, n:1, all:p.cd / (REQ.length || 1) * 100, sec:SECS.map(function(s){ var c = secCount(s.n); return c ? (p.sec[s.n] || 0) / c * 100 : null; }), person:p }; }).sort(function(a, b){ return b.all - a.all; }).slice(0, 40);
  if(!rows.length){ el.innerHTML = '<p class="empty">Nobody in this view.</p>'; return; }
  rows.unshift({ name:'All in this view', n:all.n, all:all.cdAvg, sec:all.secPct, bold:true });
  var cols = ['All courses'].concat(SECS.map(function(s){ return s.n + ' ' + s.short; })), W = boxW(el), pad = 200, cw = (W - pad - 50) / cols.length, rh = 30, b = '';
  cols.forEach(function(c, j){ b += t(pad + j * cw + cw / 2, 14, c, j ? 'm' : 'b', 'middle'); });
  b += t(W - 4, 14, 'People', 'm', 'end');
  rows.forEach(function(g, i){
    var y = 22 + i * rh, vals = [g.all].concat(g.sec), label = g.name + ': ' + f0(g.all) + '% of courses complete' + (g.bold ? '' : '. Select to drill in.');
    b += '<g' + (g.bold ? '' : cellAttrs(g.name, label, g.person && g.person.key)) + '><rect class="bg" x="0" y="' + y + '" width="' + W + '" height="' + (rh - 2) + '" fill="transparent"/>';
    b += t(0, y + 18, trunc(g.name, 30), g.bold ? 'b' : '');
    vals.forEach(function(v, j){
      var k = ok(v) ? cband(v) : -1, fill = k < 0 ? '#f6f6f6' : FILL[k], ink = k < 0 ? '#767676' : INK[k];
      b += '<rect class="c" x="' + (pad + j * cw + 2) + '" y="' + y + '" width="' + (cw - 4) + '" height="' + (rh - 4) + '" rx="4" fill="' + fill + '"' + (ok(v) && v >= 99.5 ? ' stroke="#1C1C1C" stroke-width="1"' : '') + '><title>' + esc(g.name) + ', ' + cols[j] + ': ' + (ok(v) ? f0(v) + '% complete' : 'no courses') + '</title></rect>';
      b += '<text x="' + (pad + j * cw + cw / 2) + '" y="' + (y + 17) + '" text-anchor="middle" style="fill:' + ink + ';font-weight:600">' + (ok(v) ? f0(v) : '') + '</text>';
    });
    b += t(W - 4, y + 18, g.n, 'm', 'end') + '</g>';
  });
  el.innerHTML = svg(W, 26 + rows.length * rh, b, 'Share of each section’s courses complete, by group');
  $('#heatKey').innerHTML = [['0 to 29%', 0], ['30 to 59%', 1], ['60 to 89%', 2], ['90% or more', 3]].map(function(x){ return '<span><i style="background:' + FILL[x[1]] + '"></i>' + x[0] + '</span>'; }).join('') + '<span><i style="background:#fff;outline:1px solid #1C1C1C"></i>All complete</span>';
  bindCells(el, function(c){ var pk = c.getAttribute('data-pkey'); if(pk) openPerson(pk); else drill(c.getAttribute('data-name')); });
}
function courseRates(ps){
  return REQ.map(function(code){
    var c = COURSE[code], n = ps.filter(function(p){ var e = p.c[code]; return e && e.st === 'done' && !(e.d && e.d > F.asOf); }).length;
    return { code:code, label:'HCMA-ORA-' + code + ' ' + (c ? c.title : ''), sec:c ? c.sec : parseInt(code, 10), n:n, of:ps.length, v:ps.length ? n / ps.length * 100 : 0 };
  });
}
function lagChart(ps){
  var el = $('#cLag'), rows = courseRates(ps).sort(function(a, b){ return a.v - b.v || (a.code < b.code ? -1 : 1); });
  $('#lagNote').textContent = 'Share of the ' + plural(ps.length, 'person', 'people') + ' in this view';
  if(!ps.length){ el.innerHTML = '<p class="empty">Nobody in this view.</p>'; return; }
  var shown = LAG_ALL ? rows : rows.slice(0, 12), W = boxW(el), pad = Math.min(330, W * 0.55), rh = 24, w = W - pad - 80, b = '';
  shown.forEach(function(r, i){
    var y = i * rh;
    b += t(0, y + 16, trunc(r.label, Math.floor(pad / 7.4)), '') + '<rect x="' + pad + '" y="' + (y + 5) + '" width="' + w + '" height="13" rx="3" fill="#f2f0ec"/><rect x="' + pad + '" y="' + (y + 5) + '" width="' + Math.max(1, r.v / 100 * w) + '" height="13" rx="3" fill="' + FILL[cband(r.v)] + '"><title>' + esc(r.label) + ': ' + r.n + ' of ' + r.of + ' complete</title></rect>';
    b += t(pad + w + 6, y + 16, f0(r.v) + '% · ' + r.n, 'm');
  });
  el.innerHTML = svg(W, shown.length * rh + 4, b, 'Courses ordered by the share of people who completed them') +
    (rows.length > 12 ? '<p class="no-print" style="margin:0"><button type="button" class="btn ghost sm" id="lagMore" aria-expanded="' + LAG_ALL + '">' + (LAG_ALL ? 'Show the 12 lowest' : 'Show all ' + rows.length + ' courses') + '</button></p>' : '');
  var mb = $('#lagMore'); if(mb) mb.addEventListener('click', function(){ LAG_ALL = !LAG_ALL; lagChart(scope()); $('#lagMore').focus(); });
}
function pace(ps){
  var el = $('#cPace'), ds = ps.map(function(p){ return p.days; }).filter(ok);
  var prog = ps.filter(function(p){ return p.status === 'prog' && p.assigned; }), since = median(prog.map(function(p){ return daysBetween(p.assigned, F.asOf); }));
  if(!ds.length){ el.innerHTML = '<p class="empty">' + (ps.some(function(p){ return p.assigned; }) ? 'Appears once people in this view complete HCM Academy.' : 'The file has no Enrollment Date, so days to finish cannot be counted.') + '</p>'; return; }
  var bins = [[0, 13, 'Under 14'], [14, 29, '14 to 29'], [30, 44, '30 to 44'], [45, 59, '45 to 59'], [60, 89, '60 to 89'], [90, 1e9, '90 or more']];
  var c = bins.map(function(x){ return ds.filter(function(d){ return d >= x[0] && d <= x[1]; }).length; }), max = Math.max.apply(null, c.concat([1]));
  var W = boxW(el), H = 200, pad = 24, bw = (W - pad) / bins.length, b = '';
  bins.forEach(function(x, i){
    var h = c[i] / max * (H - 70), x0 = pad + i * bw;
    b += '<rect x="' + (x0 + 6) + '" y="' + (H - 30 - h) + '" width="' + (bw - 12) + '" height="' + h + '" rx="2" fill="#CFAE70"><title>' + x[2] + ' days: ' + c[i] + '</title></rect>';
    if(c[i]) b += t(x0 + bw / 2, H - 36 - h, c[i], 'b', 'middle');
    b += t(x0 + bw / 2, H - 12, x[2], 'm', 'middle');
  });
  b += '<line class="gl" x1="' + pad + '" x2="' + W + '" y1="' + (H - 30) + '" y2="' + (H - 30) + '"/>';
  el.innerHTML = svg(W, H, b, 'People by days from enrollment to completion') +
    '<p class="note">Median <b>' + f0(median(ds)) + ' days</b> for ' + plural(ds.length, 'person', 'people') + ' who finished. ' + (ok(since) ? 'The ' + prog.length + ' still in progress enrolled a median of ' + f0(since) + ' days ago.' : '') + '</p>';
}
function funnel(a){
  var el = $('#cFunnel'), ps = a.people;
  var steps = [['Enrolled', a.n], ['Took the pre-assessment', a.preTaken], ['Completed a course', ps.filter(function(p){ return p.cd > 0; }).length], ['Completed all ' + REQ.length + ' courses', a.allCourses], ['Took the post-assessment', a.postTaken], ['Passed it (80% or more)', a.passed], ['Completed HCM Academy', a.done]];
  var W = boxW(el), rh = 32, pad = 200, max = Math.max(1, a.n), b = '';
  steps.forEach(function(s, i){
    var y = i * rh, w = s[1] / max * (W - pad - 70);
    b += t(0, y + 20, s[0], i === steps.length - 1 ? 'b' : '');
    b += '<rect x="' + pad + '" y="' + (y + 6) + '" width="' + Math.max(2, w) + '" height="20" rx="3" fill="' + (i < 4 ? '#CFAE70' : i < 6 ? '#946E24' : '#1C1C1C') + '"/>';
    b += t(pad + Math.max(2, w) + 6, y + 21, s[1] + (i ? ' · ' + pct(s[1], a.n) + '%' : ''), 'm');
  });
  el.innerHTML = svg(W, steps.length * rh + 4, b, 'People at each step from enrolled to complete');
}
function weeks(ps){
  var el = $('#cWeeks'), ds = ps.filter(function(p){ return p.finished; }).map(function(p){ return p.finished; }).sort(function(a, b){ return a - b; });
  if(!ds.length){ el.innerHTML = '<p class="empty">No completions with a date in this view yet.</p>'; return; }
  var wk = function(d){ var x = new Date(d); x.setDate(x.getDate() - ((x.getDay() + 6) % 7)); x.setHours(12, 0, 0, 0); return x; };
  var first = wk(ds[0]), last = wk(F.asOf > ds[ds.length - 1] ? F.asOf : ds[ds.length - 1]), cols = [];
  for(var d = new Date(first); d <= last; d = new Date(d.getTime() + 7 * DAY)) cols.push({ d:d, n:0 });
  if(cols.length > 60) cols = cols.slice(-60);
  ds.forEach(function(x){ var k = wk(x).getTime(); cols.forEach(function(c){ if(Math.abs(c.d.getTime() - k) < DAY) c.n++; }); });
  var run = ds.filter(function(x){ return wk(x) < cols[0].d; }).length; cols.forEach(function(c){ run += c.n; c.run = run; });
  var W = boxW(el), H = 210, pad = 34, bw = (W - pad) / cols.length, mx = Math.max.apply(null, cols.map(function(c){ return c.n; }).concat([1])), mr = Math.max(1, run), b = '', line = '';
  cols.forEach(function(c, i){
    var x0 = pad + i * bw, h = c.n / mx * (H - 60);
    b += '<rect x="' + (x0 + 1) + '" y="' + (H - 28 - h) + '" width="' + Math.max(1, bw - 2) + '" height="' + h + '" fill="#CFAE70" rx="1"><title>Week of ' + fmtD(c.d) + ': ' + c.n + ' completed, ' + c.run + ' in all</title></rect>';
    line += (i ? 'L' : 'M') + (x0 + bw / 2) + ' ' + (H - 28 - c.run / mr * (H - 50));
  });
  b += '<path d="' + line + '" fill="none" stroke="#1C1C1C" stroke-width="2"/>';
  b += '<line class="gl" x1="' + pad + '" x2="' + W + '" y1="' + (H - 28) + '" y2="' + (H - 28) + '"/>';
  b += t(pad, H - 10, fmtD(cols[0].d), 'm') + t(W, H - 10, fmtD(cols[cols.length - 1].d), 'm', 'end') + t(W, 14, run + ' completed in all', 'b', 'end');
  el.innerHTML = svg(W, H, b, 'HCM Academy completions by week, with running total');
}
function compChart(groups, L){
  var el = $('#cDept'), lvl = childLevel();
  $('#compH').textContent = 'Completion by ' + (lvl < 3 ? L.one.toLowerCase() : 'person');
  el.closest('.card').classList.toggle('no-print', lvl === 3);
  if(lvl === 3){ el.innerHTML = '<p class="note">Each person&rsquo;s status is in the table below.</p>'; return; }
  var rows = groups.slice().sort(function(a, b){ return b.done / b.n - a.done / a.n || b.cdAvg - a.cdAvg; }).slice(0, 30);
  var W = boxW(el), pad = 240, rh = 26, b = '';
  rows.forEach(function(g, i){
    var y = i * rh, w = W - pad - 120, a = g.done / g.n * w, p = g.prog / g.n * w, n = g.none / g.n * w;
    b += '<g' + cellAttrs(g.name, g.name + ': ' + g.done + ' completed, ' + g.prog + ' in progress, ' + g.none + ' not started. Select to drill in.') + '><rect class="bg" x="0" y="' + y + '" width="' + W + '" height="' + rh + '" fill="transparent"/>' + t(0, y + 17, trunc(g.name, 34), '');
    b += '<rect class="c" x="' + pad + '" y="' + (y + 5) + '" width="' + a + '" height="16" fill="#CFAE70"/><rect x="' + (pad + a) + '" y="' + (y + 5) + '" width="' + p + '" height="16" fill="#D8D2C4"/><rect x="' + (pad + a + p) + '" y="' + (y + 5) + '" width="' + n + '" height="16" fill="#f3f1ec"/>';
    b += t(W - 114, y + 18, pct(g.done, g.n) + '% · ' + g.done + ' of ' + g.n, 'm') + '<title>' + esc(g.name) + ': ' + g.done + ' completed, ' + g.prog + ' in progress, ' + g.none + ' not started</title></g>';
  });
  el.innerHTML = rows.length ? svg(W, rows.length * rh + 4, b, 'Completion by group') : '<p class="empty">Nobody in this view.</p>';
  bindCells(el, function(c){ drill(c.getAttribute('data-name')); });
}
function lists(ps){
  var N = REQ.length;
  var L1 = ps.filter(function(p){ return p.status === 'prog'; }).sort(function(a, b){ return b.cd - a.cd || (b.idle || 0) - (a.idle || 0); });
  var L2 = ps.filter(function(p){ return p.status === 'none'; }).sort(function(a, b){ return (a.assigned || 0) - (b.assigned || 0); });
  var L3 = ps.filter(function(p){ return p.failed && !p.passed; }).sort(function(a, b){ return (a.post || 0) - (b.post || 0); });
  var L4 = ps.filter(function(p){ return p.passed && ((p.growth !== null && p.growth >= 20) || p.post >= 95); }).sort(function(a, b){ return (b.growth || 0) - (a.growth || 0); });
  var box = function(id, title, sub, arr, right){
    return '<div class="list"><div class="list-h"><div><h3>' + title + ' <span class="note">(' + arr.length + ')</span></h3><p class="note">' + sub + '</p></div>' + (arr.length ? '<button type="button" class="btn ghost sm" data-copy="' + id + '" aria-label="Copy the ' + esc(title) + ' list">Copy list</button>' : '') + '</div><ul>' + (arr.map(function(p){ return '<li><a href="#" data-pkey="' + esc(p.key) + '">' + esc(p.name) + '</a><span>' + right(p) + '</span></li>'; }).join('') || '<li class="note">Nobody right now.</li>') + '</ul></div>';
  };
  window.__lists = { nudge:L1, none:L2, fail:L3, rec:L4 };
  $('#lists').innerHTML =
    box('nudge', 'Nudge to finish', 'In progress, closest to done first. Idle: nothing finished in 30 days', L1, function(p){ return (p.cd >= N ? (p.failed ? 'all courses, final below 80%' : 'all courses, final not taken') : p.cd + ' of ' + N + ' courses') + (p.stall ? ' · <b>idle ' + p.idle + ' days</b>' : ''); }) +
    box('none', 'Not started', 'Enrolled, nothing taken yet. Longest waiting first', L2, function(p){ return p.waiting !== null ? 'enrolled ' + plural(p.waiting, 'day', 'days') + ' ago' : 'enrolled'; }) +
    box('fail', 'Final below 80%', 'One retake left, or a manager follow-up after a second miss', L3, function(p){ return (ok(p.post) ? f0(p.post) + '%' : 'no score') + (ok(p.pre) ? ' · pre ' + f0(p.pre) + '%' : ''); }) +
    box('rec', 'Recognize', 'Passed, and grew 20 points or more, or scored 95% or more', L4, function(p){ return (p.growth !== null ? sgn(p.growth) + ' · ' + f0(p.pre) + '% → ' : '') + f0(p.post) + '%'; });
  $$('#lists [data-copy]').forEach(function(btn){ btn.addEventListener('click', function(){
    var arr = window.__lists[btn.getAttribute('data-copy')], txt = arr.map(function(p){ return [p.name, p.pid, p.mgr, p.dept].filter(Boolean).join('\t'); }).join('\n');
    (navigator.clipboard ? navigator.clipboard.writeText(txt) : Promise.reject()).then(function(){ toast('Copied ' + plural(arr.length, 'name', 'names') + ' with person number, manager and department.'); }, function(){ toast('Copy was blocked by the browser.'); });
  }); });
  $$('#lists [data-pkey]').forEach(function(a){ a.addEventListener('click', function(e){ e.preventDefault(); openPerson(a.getAttribute('data-pkey')); }); });
}
function statusPill(p){
  if(p.status === 'done') return '<span class="pill ok">Completed</span>';
  var x = p.failed && !p.passed ? ' <span class="pill due">Final below 80%</span>' : p.stall ? ' <span class="pill due">Stalled</span>' : '';
  if(p.status === 'prog') return '<span class="pill go">In progress</span>' + x;
  return '<span class="pill no">Not started</span>';
}
function statusText(p){ return { done:'Completed', prog:'In progress', none:'Not started' }[p.status]; }
var COLS = [
  { k:'name', label:'Name' }, { k:'pid', label:'Person #' }, { k:'bu', label:'Business unit' }, { k:'dept', label:'Department' }, { k:'mgr', label:'Line manager' },
  { k:'status', label:'Status', v:function(p){ return { done:2, prog:1, none:0 }[p.status]; }, h:statusPill },
  { k:'assigned', label:'Enrolled', cls:'nw', v:function(p){ return p.assigned ? p.assigned.getTime() : 0; }, h:function(p){ return fmtD(p.assigned); } },
  { k:'cd', label:'Courses', num:true, h:function(p){ return p.cd + ' of ' + REQ.length + '<span class="bar" aria-hidden="true"><i style="width:' + pct(p.cd, REQ.length) + '%"></i></span>'; } },
  { k:'pre', label:'Pre', num:true, h:function(p){ return ok(p.pre) ? f0(p.pre) + '%' : p.preTaken ? 'Taken' : ''; } },
  { k:'post', label:'Final', num:true, h:function(p){ return ok(p.post) ? f0(p.post) + '%' : p.postTaken ? 'Taken' : ''; } },
  { k:'growth', label:'Growth', num:true, h:function(p){ return p.growth === null ? '' : '<span class="' + (p.growth > 0 ? 'up' : p.growth < 0 ? 'down' : '') + '">' + sgn(p.growth) + '</span>'; } },
  { k:'finished', label:'Completed', cls:'nw', v:function(p){ return p.finished ? p.finished.getTime() : 0; }, h:function(p){ return fmtD(p.finished); } }
];
function table(){
  var q = norm(F.q), ps = scope().filter(function(p){ return !q || norm([p.name, p.pid, p.bu, p.dept, p.mgr].join(' ')).indexOf(q) >= 0; });
  var col = COLS.filter(function(c){ return c.k === SORT.k; })[0], val = col.v || function(p){ var v = p[col.k]; return v === null || v === undefined ? (col.num ? -999 : '') : typeof v === 'string' ? v.toLowerCase() : v; };
  ps.sort(function(a, b){ var x = val(a), y = val(b); return (x < y ? -1 : x > y ? 1 : 0) * SORT.dir; });
  $('#peopleKick').textContent = plural(ps.length, 'person', 'people');
  $('#tbl thead').innerHTML = '<tr>' + COLS.map(function(c){ return '<th scope="col"' + (c.num ? ' class="num"' : '') + (SORT.k === c.k ? ' aria-sort="' + (SORT.dir > 0 ? 'ascending' : 'descending') + '"' : '') + '><button type="button" data-k="' + c.k + '">' + c.label + '</button></th>'; }).join('') + '</tr>';
  $('#tbl tbody').innerHTML = ps.slice(0, 2000).map(function(p){ return '<tr class="go" tabindex="0" data-pkey="' + esc(p.key) + '">' + COLS.map(function(c){ return '<td' + (c.num || c.cls ? ' class="' + (c.num ? 'num ' : '') + (c.cls || '') + '"' : '') + '>' + (c.h ? c.h(p) : esc(p[c.k])) + '</td>'; }).join('') + '</tr>'; }).join('') || '<tr><td colspan="' + COLS.length + '" class="note">Nobody matches.</td></tr>';
  $$('#tbl th button').forEach(function(bt){ bt.addEventListener('click', function(){ var k = bt.getAttribute('data-k'); SORT = { k:k, dir:SORT.k === k ? -SORT.dir : (['name', 'bu', 'dept', 'mgr', 'pid'].indexOf(k) >= 0 ? 1 : -1) }; table(); var nb = $('#tbl th button[data-k="' + k + '"]'); if(nb) nb.focus(); }); });
  rowKeys($('#tbl tbody'), function(r){ openPerson(r.getAttribute('data-pkey')); });
  window.__tableRows = ps;
}
function openPerson(key){
  var p = BASE.filter(function(x){ return x.key === key; })[0]; if(!p) return;
  var d = $('#person'), at = function(e){ return e && e.st === 'done' && !(e.d && e.d > F.asOf) ? e : null; };
  var secs = SECS.map(function(s){
    var codes = REQ.filter(function(c){ return (COURSE[c] ? COURSE[c].sec : parseInt(c, 10)) === s.n; });
    return '<div><h3>' + s.n + ' ' + esc(s.name) + ' <span class="note">(' + (p.sec[s.n] || 0) + ' of ' + codes.length + ')</span></h3><ul>' + codes.map(function(c){
      var e = at(p.c[c]);
      return '<li>' + esc(COURSE[c] ? COURSE[c].title : 'HCMA-ORA-' + c) + (e ? '<span class="ok">Complete' + (e.d ? ' ' + esc(fmtD(e.d)) : '') + '</span>' : '<span>Not complete</span>') + '</li>';
    }).join('') + '</ul></div>';
  }).join('');
  $('#pBody').innerHTML = '<button type="button" class="btn ghost sm x" id="pClose">Close</button>' +
    '<div><p class="eyebrow">' + esc([p.bu, p.dept].join(' · ')) + '</p><h2 id="pName">' + esc(p.name) + '</h2><p class="note">' + (p.pid ? 'Person ' + esc(p.pid) + ' · ' : '') + 'Line manager: ' + esc(p.mgr) + '</p></div>' +
    '<div>' + statusPill(p) + '</div>' +
    '<div class="facts"><div><span>Courses complete</span><b>' + p.cd + ' of ' + REQ.length + '</b></div><div><span>Pre-assessment</span><b>' + (ok(p.pre) ? f0(p.pre) + '%' : p.preTaken ? 'Taken' : 'Not taken') + '</b></div><div><span>Final (post)</span><b>' + (ok(p.post) ? f0(p.post) + '%' : p.postTaken ? 'Taken' : 'Not taken') + '</b>' + (p.passed ? 'Passed' : p.failed ? 'Below 80%' : '') + '</div><div><span>Growth</span><b class="' + (p.growth > 0 ? 'up' : p.growth < 0 ? 'down' : '') + '">' + (p.growth !== null ? sgn(p.growth) : 'None yet') + '</b>' + (p.growth !== null ? 'points' : '') + '</div><div><span>' + (p.days !== null ? 'Days to finish' : 'Since last course') + '</span><b>' + (p.days !== null ? p.days : p.idle !== null ? p.idle : 'None') + '</b>' + (p.days === null && p.idle !== null ? 'days' : '') + '</div></div>' +
    '<p class="note">Enrolled ' + (fmtD(p.assigned) || 'date not in the file') + (p.finished ? ' · Completed HCM Academy ' + fmtD(p.finished) : '') + '</p>' +
    '<div class="secs">' + secs + '</div>';
  $('#pClose').addEventListener('click', function(){ d.close(); });
  if(d.showModal) d.showModal(); else d.setAttribute('open', '');
  $('#pClose').focus();
}

/* ---------- filters ---------- */
function opts(sel, values, cur, allLabel){ sel.innerHTML = '<option value="">' + allLabel + '</option>' + values.map(function(v){ return '<option' + (v === cur ? ' selected' : '') + '>' + esc(v) + '</option>'; }).join(''); }
function uniq(ps, k){ var s = {}; ps.forEach(function(p){ s[p[k]] = 1; }); return Object.keys(s).sort(); }
function syncFilters(){
  opts($('#fBu'), uniq(PEOPLE, 'bu'), F.bu, 'All business units');
  opts($('#fDept'), uniq(PEOPLE.filter(function(p){ return !F.bu || p.bu === F.bu; }), 'dept'), F.dept, 'All departments');
  opts($('#fMgr'), uniq(PEOPLE.filter(function(p){ return (!F.bu || p.bu === F.bu) && (!F.dept || p.dept === F.dept); }), 'mgr'), F.mgr, 'All line managers');
  $('#fStatus').value = F.status; $('#fAsOf').value = iso(F.asOf);
}
function csvCell(v){ v = v === null || v === undefined ? '' : String(v); if(/^[=+\-@\t\r]/.test(v)) v = "'" + v; return /[",\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; }
function download(name, text, type){ var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([text], { type:type })); a.download = name; document.body.appendChild(a); a.click(); a.remove(); setTimeout(function(){ URL.revokeObjectURL(a.href); }, 2000); }
function wire(){
  $('#fBu').addEventListener('change', function(e){ F.bu = e.target.value; F.dept = ''; F.mgr = ''; syncFilters(); render(); });
  $('#fDept').addEventListener('change', function(e){ F.dept = e.target.value; F.mgr = ''; if(F.dept && !F.bu){ var p = PEOPLE.filter(function(x){ return x.dept === F.dept; })[0]; if(p) F.bu = p.bu; } syncFilters(); render(); });
  $('#fMgr').addEventListener('change', function(e){ F.mgr = e.target.value; if(F.mgr){ var p = PEOPLE.filter(function(x){ return x.mgr === F.mgr && (!F.dept || x.dept === F.dept); })[0]; if(p){ F.bu = F.bu || p.bu; F.dept = F.dept || p.dept; } } syncFilters(); render(); });
  $('#fStatus').addEventListener('change', function(e){ F.status = e.target.value; render(); });
  $('#fAsOf').addEventListener('change', function(e){ F.asOf = parseDate(e.target.value) || today(); render(); });
  $('#fReset').addEventListener('click', function(){ F.bu = F.dept = F.mgr = F.status = F.q = ''; F.asOf = SNAP ? SNAP.asOf : today(); $('#q').value = ''; syncFilters(); render(); });
  $('#crumbs').addEventListener('click', function(e){ var b = e.target.closest('button[data-lv]'); if(!b) return; var lv = +b.getAttribute('data-lv'); if(lv < 0){ F.bu = F.dept = F.mgr = ''; } else if(lv === 0){ F.dept = F.mgr = ''; } else if(lv === 1){ F.mgr = ''; } syncFilters(); render(); });
  $('#q').addEventListener('input', function(e){ F.q = e.target.value; table(); });
  $('#dlBtn').addEventListener('click', function(){
    var rows = window.__tableRows || [];
    var head = ['Name', 'Person Number', 'Business Unit', 'Department', 'Line Manager', 'Status', 'Enrolled', 'Courses Complete', 'Courses in HCM Academy', 'Pre-Assessment %', 'Final (Post-Assessment) %', 'Final Result', 'Growth (points)', 'Completed HCM Academy', 'Days to Finish', 'HCMA-ORA-PRE'].concat(REQ.map(function(c){ return 'HCMA-ORA-' + c + (COURSE[c] ? ' ' + COURSE[c].title : ''); }), ['HCMA-ORA-POST']);
    var done = function(p, c){ var e = p.c[c]; return e && e.st === 'done' && !(e.d && e.d > F.asOf); };
    var csv = [head.map(csvCell).join(',')].concat(rows.map(function(p){
      return [p.name, p.pid, p.bu, p.dept, p.mgr, statusText(p), iso(p.assigned), p.cd, REQ.length, f0(p.pre), f0(p.post), p.passed ? 'Pass' : p.failed ? 'Fail' : p.postTaken ? 'Taken' : 'Not taken', p.growth === null ? '' : Math.round(p.growth), iso(p.finished), p.days === null ? '' : p.days, p.preTaken ? 'Complete' : 'Not complete']
        .concat(REQ.map(function(c){ return done(p, c) ? 'Complete' : 'Not complete'; }), [p.passed ? 'Pass' : p.failed ? 'Fail' : 'Not taken']).map(csvCell).join(',');
    })).join('\r\n');
    download('hcm-academy-completion-' + iso(F.asOf) + '.csv', '﻿' + csv, 'text/csv');
    toast('Saved to your computer. It holds employee data: keep it somewhere approved.');
  });
  $('#printBtn').addEventListener('click', function(){ $('#pdScope').textContent = scopeText(); $('#printDlg').showModal(); });
  $('#printDlg').addEventListener('close', function(){ if($('#printDlg').returnValue === 'go') setTimeout(function(){ window.print(); }, 60); });
  $('#printDlg').addEventListener('click', function(e){ if(e.target === e.currentTarget) e.currentTarget.close('cancel'); });
  window.addEventListener('beforeprint', preparePrint);
  window.addEventListener('afterprint', endPrint);
  /* Clear (admin) and Lock (leaders) reload the page, so no name or score stays in memory or on screen. */
  $('#clearBtn').addEventListener('click', function(){ FILES = []; PEOPLE = []; BASE = []; SNAP = null; $('#dash').innerHTML = ''; location.reload(); });
  $('#person').addEventListener('click', function(e){ if(e.target === e.currentTarget) e.currentTarget.close(); });
}

/* ---------- print and PDF ----------
   The report is the dashboard as filtered now. Before printing, the page is laid out at the
   paper's width and every chart is drawn again for it; afterwards it goes back to the screen. */
var PAPER = { landscape:{ w:980, size:'letter landscape' }, portrait:{ w:720, size:'letter portrait' } };
var savedTitle = document.title, printing = false;
function scopeText(){ return [F.bu, F.dept, F.mgr ? F.mgr + '’s team' : ''].filter(Boolean).join(' › ') || 'Everyone'; }
function radio(name){ var r = $('input[name="' + name + '"]:checked'); return r ? r.value : ''; }
function preparePrint(){
  if(printing || $('#dash').hidden) return;
  printing = true;
  var page = PAPER[radio('pdPage')] || PAPER.landscape, full = radio('pdWhat') === 'full';
  var st = $('#pageStyle'); if(!st){ st = document.createElement('style'); st.id = 'pageStyle'; document.head.appendChild(st); }
  st.textContent = '@page{ size:' + page.size + '; margin:.45in .45in .55in; @bottom-left{ content:"HCM Academy · Completion report · ' + (full ? 'Confidential: names employees' : 'Summary') + '"; font:8pt Inter, sans-serif; color:#777; } @bottom-right{ content:"Page " counter(page) " of " counter(pages); font:8pt Inter, sans-serif; color:#777; } }';
  document.documentElement.style.setProperty('--paper-w', page.w + 'px');
  document.body.classList.add('printing');
  document.body.classList.toggle('p-summary', !full);
  document.body.classList.toggle('p-portrait', page === PAPER.portrait);
  document.body.classList.toggle('p-break-sections', !$('#pdBreaks') || $('#pdBreaks').checked);
  var ps = scope(), a = stats({ people:ps });
  var stat = { done:'Completed', prog:'In progress', none:'Not started', fail:'Final below 80%', stall:'Stalled' }[F.status];
  $('#printHead').innerHTML = '<p class="eyebrow">HCM Academy · Completion report</p><h1>' + esc(scopeText()) + (stat ? ' <em>· ' + esc(stat) + '</em>' : '') + '</h1>' +
    '<div class="meta"><span><b>' + plural(ps.length, 'person', 'people') + '</b> in this report</span><span>Completed: <b>' + pct(a.done, a.n) + '%</b></span><span>The Standard: <b>80% on the post-assessment</b></span><span>Data as of <b>' + fmtD(F.asOf) + '</b></span><span>Prepared <b>' + fmtD(new Date()) + '</b> from ' + esc(SNAP ? 'the report published ' + fmtD(SNAP.published) : FILES.map(function(f){ return f.name; }).join(', ')) + '</span></div>' +
    '<p class="conf">' + (full ? 'Confidential. This report names employees. Share it only with people who are approved to see this data.' : 'Summary report. Group results only, apart from any drill-down to a single team.') + '</p>';
  document.title = 'HCM Academy completion report - ' + scopeText().replace(/[›’]/g, function(c){ return c === '›' ? '-' : "'"; }) + ' - ' + iso(new Date());
  render();
}
function endPrint(){
  if(!printing) return;
  printing = false;
  document.body.classList.remove('printing', 'p-summary', 'p-break-sections', 'p-portrait');
  document.title = savedTitle;
  render();
}
window.__hcmaPrint = { prepare:preparePrint, end:endPrint };

/* ---------- files in ---------- */
async function readFile(file){
  var rows;
  if(/\.xlsx$/i.test(file.name)) rows = await parseXLSX(await file.arrayBuffer());
  else if(/\.xls$/i.test(file.name)) throw new Error(file.name + ' is an old .xls file. Open it in Excel and save it as .xlsx or CSV.');
  else rows = parseCSV(await file.text());
  addRows(file.name, rows);
}
function addRows(name, rows){
  if(!rows.length) throw new Error(name + ' is empty.');
  var h = findHeader(rows), headers = rows[h].map(function(x){ return String(x).trim(); }), codes = codeCols(headers), wide = Object.keys(codes).length >= 3;
  FILES.push({ name:name, headers:headers, rows:rows.slice(h + 1), map:autoMap(headers, wide ? WIDE_KEYS : null), wide:wide, codes:codes });
}
function fileCards(){
  $('#files').innerHTML = FILES.map(function(f, fi){
    var fields = FIELDS.filter(function(x){ return !f.wide || WIDE_KEYS.indexOf(x.k) >= 0; });
    var missing = fields.filter(function(x){ return f.map[x.k] === undefined; }), req = missing.filter(function(x){ return x.req; });
    var sel = function(x){ return '<label' + (f.map[x.k] === undefined ? ' class="miss"' : '') + '>' + esc(f.wide && x.k === 'score' ? 'Final %' : x.label) + '<select data-f="' + fi + '" data-k="' + x.k + '"><option value="">Not in this file</option>' + f.headers.map(function(hd, i){ return '<option value="' + i + '"' + (f.map[x.k] === i ? ' selected' : '') + '>' + esc(hd || 'Column ' + (i + 1)) + '</option>'; }).join('') + '</select></label>'; };
    return '<div class="file"><div class="file-h"><div><b>' + esc(f.name) + '</b> <span class="meta">' + plural(f.rows.length, 'row', 'rows') + ' · ' + (f.wide ? 'summary layout, ' + Object.keys(f.codes).length + ' course columns' : 'detail layout, ' + (fields.length - missing.length) + ' of ' + fields.length + ' columns found') + '</span></div><button type="button" class="btn ghost sm" data-rm="' + fi + '">Remove</button></div>' +
      (req.length ? '<p class="warn">Choose the ' + req.map(function(x){ return x.label; }).join(' and ') + ' column below.</p>' : '') +
      '<details class="cols"' + (req.length ? ' open' : '') + '><summary>Check which column is which</summary><div class="maps">' + fields.map(sel).join('') + '</div></details></div>';
  }).join('');
  $$('#files select').forEach(function(s){ s.addEventListener('change', function(){ var f = FILES[+s.getAttribute('data-f')], k = s.getAttribute('data-k'); if(s.value === '') delete f.map[k]; else f.map[k] = +s.value; go(); }); });
  $$('#files [data-rm]').forEach(function(b){ b.addEventListener('click', function(){ FILES.splice(+b.getAttribute('data-rm'), 1); go(); }); });
}
function go(){
  if(!SNAP){ fileCards(); build(); }
  if(!PEOPLE.length){ $('#dash').hidden = true; $('#printBtn').hidden = $('#publishBtn').hidden = true; if(FILES.length) toast('No people found yet. Check the Learner Name and Keywords columns.'); return; }
  $('#dash').hidden = false; $('#printBtn').hidden = $('#clearBtn').hidden = false; $('#publishBtn').hidden = !ADMIN;
  syncFilters(); render();
}
async function take(files){
  for(var i = 0; i < files.length; i++){ try{ await readFile(files[i]); }catch(e){ toast(e.message || 'That file could not be read.'); } }
  go();
  if(PEOPLE.length) $('#dash').scrollIntoView({ behavior:'smooth', block:'start' });
}
function sample(){
  FILES = []; addRows('Sample: invented people (not real data).csv', window.HCMA_SAMPLE(today(), CAT)); go();
  $('#dash').scrollIntoView({ behavior:'smooth', block:'start' });
}

/* ---------- the leader view: an encrypted snapshot ----------
   The admin page (completion/admin/, which opens this page with #admin) reads the Oracle export and can encrypt
   everyone loaded into report.enc.json: gzip, then AES-256-GCM under a key from the passcode by PBKDF2-SHA256
   (600,000 rounds), random salt and IV each time. Committing that file to the repository publishes it. The leader
   view (completion/) fetches it from this same site and decrypts it in the tab. The passcode is never stored or sent. */
var KDF_ITER = 600000, FORMAT = 'hcma-completion', FILE_NAME = 'report.enc.json';
var enc = new TextEncoder();
function b64(bytes){ var s = '', i; for(i = 0; i < bytes.length; i += 0x8000) s += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000)); return btoa(s); }
function unb64(t){ var s = atob(t), b = new Uint8Array(s.length); for(var i = 0; i < s.length; i++) b[i] = s.charCodeAt(i); return b; }
async function pipe(bytes, stream){ return new Uint8Array(await new Response(new Blob([bytes]).stream().pipeThrough(stream)).arrayBuffer()); }
async function keyFrom(pw, salt, iter){
  var base = await crypto.subtle.importKey('raw', enc.encode(pw.normalize('NFC')), 'PBKDF2', false, ['deriveKey']);
  return crypto.subtle.deriveKey({ name:'PBKDF2', hash:'SHA-256', salt:salt, iterations:iter }, base, { name:'AES-GCM', length:256 }, false, ['encrypt', 'decrypt']);
}
function aad(meta){ return enc.encode([FORMAT, meta.v, meta.published, meta.kdf.iter].join('|')); }
function ser(p){
  var c = {}; Object.keys(p.c).forEach(function(k){ var e = p.c[k]; c[k] = [e.st, iso(e.d), ok(e.s) ? e.s : null, e.res]; });
  return [p.name, p.pid, p.bu, p.dept, p.mgr, iso(p.assigned), c];
}
function deser(a, i){
  var c = {}; Object.keys(a[6] || {}).forEach(function(k){ var e = a[6][k]; c[k] = { st:e[0], d:parseDate(e[1]), s:e[2], res:e[3] }; });
  return { key:(a[1] ? 'p:' + String(a[1]).toLowerCase() : 'n:' + i), name:a[0], pid:a[1], bu:a[2], dept:a[3], mgr:a[4], assigned:parseDate(a[5]), c:c };
}
async function publish(pw){
  var published = new Date().toISOString();
  var body = { asOf:iso(F.asOf), source:FILES.map(function(f){ return f.name; }), notes:NOTES.slice(), req:REQ.slice(), people:PEOPLE.map(ser) };
  var meta = { format:FORMAT, v:1, published:published, kdf:{ name:'PBKDF2-SHA256', iter:KDF_ITER, salt:'' }, cipher:{ name:'AES-256-GCM', iv:'' } };
  var salt = crypto.getRandomValues(new Uint8Array(16)), iv = crypto.getRandomValues(new Uint8Array(12));
  meta.kdf.salt = b64(salt); meta.cipher.iv = b64(iv);
  var key = await keyFrom(pw, salt, KDF_ITER);
  var plain = await pipe(enc.encode(JSON.stringify(body)), new CompressionStream('gzip'));
  meta.data = b64(new Uint8Array(await crypto.subtle.encrypt({ name:'AES-GCM', iv:iv, additionalData:aad(meta) }, key, plain)));
  return JSON.stringify(meta);
}
async function unlock(file, pw){
  var key = await keyFrom(pw, unb64(file.kdf.salt), file.kdf.iter);
  var plain = await crypto.subtle.decrypt({ name:'AES-GCM', iv:unb64(file.cipher.iv), additionalData:aad(file) }, key, unb64(file.data));
  return JSON.parse(new TextDecoder().decode(await pipe(new Uint8Array(plain), new DecompressionStream('gzip'))));
}
function openSnapshot(file, body){
  SNAP = { published:new Date(file.published), asOf:parseDate(body.asOf) || new Date(file.published) };
  NOTES = body.notes || []; REQ = body.req || CAT.courses.map(function(c){ return c.code; });
  PEOPLE = (body.people || []).map(deser);
  F.asOf = SNAP.asOf; F.bu = F.dept = F.mgr = F.status = F.q = '';
  $('#lockSec').hidden = true;
  $('#snapLine').hidden = false;
  $('#snapLine').innerHTML = 'Report published <b>' + esc(fmtD(SNAP.published)) + '</b>, with data as of <b>' + esc(fmtD(SNAP.asOf)) + '</b>. Read only.';
  go();
  $('#crumbs').scrollIntoView({ block:'start' });
}
function makePass(){
  var A = 'abcdefghjkmnpqrstuvwxyzABCDEFGHJKMNPQRSTUVWXYZ23456789', out = [], r = crypto.getRandomValues(new Uint32Array(20));
  for(var g = 0; g < 4; g++){ var w = ''; for(var i = 0; i < 5; i++) w += A[r[g * 5 + i] % A.length]; out.push(w); }
  return out.join('-');
}
function initAdmin(){
  $('#startSec').hidden = false;
  document.title = 'Admin | ' + document.title;
  var dlg = $('#pubDlg'), msg = $('#pubMsg');
  var say = function(tx, bad){ msg.textContent = tx; msg.className = 'lock-msg note' + (bad ? ' bad' : ''); };
  $('#publishBtn').addEventListener('click', function(){
    $('#pubCount').textContent = PEOPLE.length; $('#pubPw').value = ''; $('#pubPw2').value = ''; say('');
    $('#pubStep1').hidden = false; $('#pubStep2').hidden = true; dlg.showModal(); $('#pubPw').focus();
  });
  $('#pubGen').addEventListener('click', function(){ var p = makePass(); $('#pubPw').value = p; $('#pubPw2').value = p; say('Made a random passcode. Copy it into your password manager now.'); $('#pubPw').select(); });
  $('#pubCancel').addEventListener('click', function(){ dlg.close(); });
  $('#pubDone').addEventListener('click', function(){ dlg.close(); });
  $('#pubGo').addEventListener('click', async function(){
    var pw = $('#pubPw').value, btn = this;
    if(pw.length < 16) return say('Use at least 16 characters, or choose Make one.', true);
    if(pw !== $('#pubPw2').value) return say('The two passcodes do not match.', true);
    if(!PEOPLE.length) return say('Open the Oracle report first.', true);
    btn.disabled = true; say('Encrypting…');
    try{
      download(FILE_NAME, await publish(pw), 'application/json');
      $('#pubLink').textContent = location.origin + location.pathname.replace(/admin\/?$/, '');
      $('#pubStep1').hidden = true; $('#pubStep2').hidden = false; $('#pubDone').focus();
    }catch(e){ say('Could not encrypt: ' + (e && e.message || e), true); }
    btn.disabled = false;
  });
  var drop = $('#drop'), inp = $('#fileIn');
  ['dragenter', 'dragover'].forEach(function(ev){ drop.addEventListener(ev, function(e){ e.preventDefault(); drop.classList.add('over'); }); });
  ['dragleave', 'drop'].forEach(function(ev){ drop.addEventListener(ev, function(e){ e.preventDefault(); drop.classList.remove('over'); }); });
  drop.addEventListener('drop', function(e){ if(e.dataTransfer && e.dataTransfer.files.length) take(e.dataTransfer.files); });
  inp.addEventListener('change', function(){ if(inp.files.length) take(inp.files); inp.value = ''; });
  $('#pickBtn').addEventListener('click', function(e){ e.preventDefault(); inp.click(); });
  $('#sampleBtn').addEventListener('click', function(e){ e.preventDefault(); sample(); });
}
function initView(){
  var msg = $('#lockMsg'), file = null;
  $('#lockSec').hidden = false;
  $('#clearBtn').textContent = 'Lock';
  var say = function(tx, bad){ msg.textContent = tx; msg.className = 'lock-msg note' + (bad ? ' bad' : ''); };
  fetch(FILE_NAME, { cache:'no-store', credentials:'omit' }).then(function(r){ if(!r.ok) throw new Error(r.status); return r.json(); }).then(function(j){
    if(j.format !== FORMAT || j.v !== 1) throw new Error('format');
    file = j; $('#pubWhen').innerHTML = 'Latest report published <b>' + esc(fmtD(new Date(j.published))) + '</b>.';
  }).catch(function(){ $('#pubWhen').textContent = 'No report has been published yet.'; $('#lockGo').disabled = true; });
  $('#lockForm').addEventListener('submit', async function(e){
    e.preventDefault();
    if(!file) return;
    var pw = $('#lockPw').value; if(!pw) return;
    $('#lockGo').disabled = true; say('Opening…');
    try{ var body = await unlock(file, pw); $('#lockPw').value = ''; say(''); openSnapshot(file, body); }
    catch(err){ say('That passcode did not open the report. Check it and try again.', true); $('#lockPw').select(); }
    $('#lockGo').disabled = false;
  });
  $('#lockPw').focus();
}
/* a file dropped anywhere on the page should not navigate away from it */
['dragover', 'drop'].forEach(function(ev){ window.addEventListener(ev, function(e){ if(!$('#drop').contains(e.target)) e.preventDefault(); }); });
window.addEventListener('hashchange', function(){ if(/^#admin\b/.test(location.hash) !== ADMIN) location.reload(); });
wire();
if(ADMIN) initAdmin(); else initView();
var rz, lastW = window.innerWidth; window.addEventListener('resize', function(){ clearTimeout(rz); rz = setTimeout(function(){ if(window.innerWidth !== lastW && PEOPLE.length && !$('#dash').hidden && !printing){ lastW = window.innerWidth; render(); } }, 200); });
})();
