/* Redwood page builders for the explainer kit, matched to Vanderbilt's Oracle HCM as recorded in Dec 2026 (Positions, New
   Position, Hire an Employee, Individual Compensation). Load after engine.js; styles in redwood.css. Values in scenes are
   fictional. */
var RW = (function(){
  var I = C.I, E = C.esc;
  function at(o){ var a = ''; if (o.id) a += ' id="' + o.id + '"'; if (o.if) a += ' data-if="' + o.if + '"'; if (o.cls) a += ' data-cls="' + o.cls + '"'; return a; }
  /* floating-label field. o: {id, label, bind, value, ro, icon:'down'|'cal'|'search'|'more', req, wrap, up, ddIf,
     dd: [[id, text]] or {head:[...], cols:'...', rows:[[id, cell, cell...]], more:true}} */
  function fl(o){
    var dd = '';
    if (o.dd){
      if (Array.isArray(o.dd)) dd = '<div class="gdd' + (o.up ? ' up' : '') + '" data-if="' + o.ddIf + '">' + o.dd.map(function(x){ return '<div' + (x[0] ? ' id="' + x[0] + '" class="hov"' : '') + '><span>' + E(x[1]) + '</span></div>'; }).join('') + '</div>';
      else { var g = ' style="grid-template-columns:' + o.dd.cols + '"';
        dd = '<div class="gdd' + (o.up ? ' up' : '') + '" data-if="' + o.ddIf + '"' + (o.dd.w ? ' style="width:' + o.dd.w + 'px"' : '') + '>' + '<div class="hd"' + g + '>' + o.dd.head.map(function(h){ return '<span>' + E(h) + '</span>'; }).join('') + '</div>' +
          o.dd.rows.map(function(r){ return '<div' + g + (r[0] ? ' id="' + r[0] + '" class="hov"' : '') + '>' + r.slice(1).map(function(c){ return '<span>' + E(c) + '</span>'; }).join('') + '</div>'; }).join('') +
          (o.dd.more ? '<div class="more">More search options</div>' : '') + '</div>'; }
    }
    var v = o.ro !== undefined ? '<span>' + E(o.ro) + '</span>' : o.value !== undefined ? '<span>' + E(o.value) + '</span>'
      : '<span data-bind="' + o.bind + '"></span><span class="caret" data-caret="' + o.bind + '"></span>';
    return '<div style="position:relative"' + (o.wrap ? ' data-if="' + o.wrap + '"' : '') + (o.span ? ' class="sp"' : '') + '><div class="fl' + (o.ro !== undefined ? ' ro' : '') + '"' + (o.id ? ' id="' + o.id + '"' : '') +
      (o.bind ? ' data-focus="' + o.bind + '"' : '') + '><div class="lb">' + E(o.label) + '</div><div class="v">' + v + '</div>' + (o.icon ? I(o.icon === 'more' ? 'dots' : o.icon) : '') + '</div>' +
      (o.req ? '<span class="req">Required</span>' : '') + (o.help ? '<div class="rwhelp">' + E(o.help) + '</div>' : '') + dd + '</div>'; }
  /* dark band header: title, optional search, optional Cancel / Submit */
  function band(o){
    return '<div class="rwb"><div class="tt">' + I('back') + E(o.title) + '</div>' +
      (o.search ? '<div class="sb"' + (o.sid ? ' id="' + o.sid + '"' : '') + (o.bind ? ' data-focus="' + o.bind + '"' : '') + '><span class="grow">' + (o.bind ? '<span data-bind="' + o.bind + '"></span><span class="caret" data-caret="' + o.bind + '"></span><span data-ph="' + o.bind + '">' + E(o.search) + '</span>' : E(o.search)) + '</span>' + I('search') + '</div>' : '') +
      (o.submit ? '<span class="btn2 cx">Cancel</span><span class="btn2 sx" id="' + o.submit + '">Submit</span>' : '') + '</div>'; }
  function chips(list){ return '<div class="rwchips">' + list.map(function(c){ return typeof c === 'string' ? '<span>' + E(c) + '</span>' : '<span' + at(c) + '>' + E(c.t) + '</span>'; }).join('') + '</div>'; }
  /* guided flow page. o: {id, kicker, title, person:{ini,c,name}, steps:[...], k, body, foot:'cont'|'submit'|'both', btnId} */
  function flow(o){
    var n = o.steps.length;
    var rail = '<div class="side"><div class="ct">' + o.k + '<small> | ' + n + '</small></div><ul>' + o.steps.map(function(t, i){
      return '<li class="' + (i + 1 === o.k ? 'on' : i + 1 < o.k ? 'dn' : '') + '">' + E(t) + '</li>'; }).join('') + '</ul></div>';
    var foot = o.foot === 'submit' ? '<span class="lk">Cancel</span><span class="pr" id="' + (o.btnId || 'b-' + o.id) + '">Submit</span>'
      : o.foot === 'both' ? '<span class="lk">Cancel</span><span class="sc" id="' + (o.btnId || 'b-' + o.id) + '">Continue</span><span class="pr">Submit</span>'
      : '<span class="lk">Cancel</span><span class="sc" id="' + (o.btnId || 'b-' + o.id) + '">Continue</span><span class="pr off">Submit</span>';
    var head = o.person ? '<div class="gh2"><div class="bx" style="background:' + o.person.c + '">' + o.person.ini + '</div><div><h3>' + E(o.title) + '</h3><small>' + E(o.person.name) + '</small></div></div>'
      : '<div class="gh2"><div><h3>' + E(o.title) + '</h3></div></div>';
    return C.page(o.id, '<div class="gf"><div class="sheet"><div class="gk">' + E(o.kicker) + '</div>' + head + '<div class="gbody">' + o.body + '</div><div class="gbtn">' + foot + '</div></div>' + rail + '</div>' + (o.extra || '')); }
  /* Info to include: cards with toggles. cards: [{t, p, flag, id}] */
  function toggles(cards){ return '<div class="tg4">' + cards.map(function(c){ return '<div class="tgc"' + (c.id ? ' id="' + c.id + '"' : '') + '><b>' + E(c.t) + '</b><p>' + E(c.p) + '</p><span class="tgs"' + (c.flag ? ' data-cls="' + c.flag + ':on"' : '') + '></span></div>'; }).join('') + '</div>'; }
  /* Additional compensation drawer, shown while flag o.if is on */
  function drawer(o){ return '<div class="dscrim" data-if="' + o.if + '"></div><div class="drw" id="' + (o.id || 'drw') + '" data-if="' + o.if + '"><h3>' + E(o.title || 'Additional compensation') + '</h3>' + o.body +
      '<div class="ft"><span class="c">Cancel</span><span class="s" id="' + (o.save || 'b-dsave') + '">Save</span></div></div>'; }
  function check(label, flag, id){ return '<div class="rwchk"' + (id ? ' id="' + id + '"' : '') + '><i data-cls="' + flag + ':on"></i>' + E(label) + '</div>'; }
  function comments(o){ return '<p class="rwlab">Comments</p><div class="rwta" id="' + o.id + '" data-focus="' + o.bind + '"><span data-bind="' + o.bind + '"></span><span class="caret" data-caret="' + o.bind + '"></span></div><div class="rwhelp">Enter up to 2000 characters.</div>' +
      '<div class="rwdrop" id="' + (o.drop || 'rw-drop') + '"><b>Drag and Drop</b>Select or drop files here.</div>' + (o.files || []).map(function(f){ return '<div class="rwfile" data-in="' + f[0] + '">' + I('clip') + E(f[1]) + '</div>'; }).join(''); }
  return { fl:fl, band:band, chips:chips, flow:flow, toggles:toggles, drawer:drawer, check:check, comments:comments };
})();
