/* Create Job Requisition as recorded at Vanderbilt (Oracle Requisition Approval Process recording): the Job Requisitions list,
   the charcoal title bar with Save and Close, Submit, and Cancel, and the eleven numbered sections with Edit buttons.
   Redrawn Dec 23, 2026 (final internal review: the older drawing did not look like Oracle). Oracle's blue outline is charcoal
   here (house rule). Shared by Create a requisition and Background checks. Names and numbers are fictional.
   reqPage({ id, title, how, ... }) adds one requisition page. Field ids and value names take the page id as a prefix. */
(function(){
  var st = document.createElement('style'); st.textContent =
  '.rqbar{ position:absolute; left:0; top:86px; width:1440px; height:62px; background:#413F3D; color:#fff; }' +
  '.rqbar b{ position:absolute; left:28px; top:15px; font:400 24px Inter; }' +
  '.rqbar .bs{ position:absolute; right:28px; top:14px; display:flex; gap:10px; }' +
  '.rqbar .bs span{ height:34px; padding:0 16px; border:1px solid rgba(255,255,255,.75); border-radius:4px; font:500 14px Inter; display:flex; align-items:center; }' +
  '.rqbar .bs span.go{ background:#fff; color:#1c1c1c; }' +
  '.rqbg{ position:absolute; left:0; top:148px; width:1440px; bottom:0; min-height:1852px; background:#EFEEEC; }' +
  '.rqs{ position:absolute; left:220px; top:172px; width:1000px; }' +
  '.rq{ background:#fff; margin-bottom:14px; border:2px solid #fff; position:relative; }' +
  '.rq.op{ border-color:#413F3D; }' +
  '.rq .h{ display:flex; align-items:center; gap:14px; height:52px; padding:0 18px; }' +
  '.rq .h i{ width:26px; height:26px; border-radius:50%; border:1.5px solid #413F3D; font:500 13px Inter; font-style:normal; display:flex; align-items:center; justify-content:center; }' +
  '.rq .h h3{ margin:0; flex:1; font:400 20px Inter; color:#312D2A; }' +
  '.rq.op .h i{ background:#413F3D; color:#fff; }' +
  '.rq.lt .h h3{ color:#8D8984; } .rq.lt .h i{ border-color:#A9A5A0; color:#8D8984; }' +
  '.rq .h .ed{ display:flex; gap:7px; align-items:center; height:32px; padding:0 14px; border:1px solid #6F6A65; border-radius:3px; font:500 13.5px Inter; } .rq .h .ed svg{ width:14px; height:14px; }' +
  '.rq .b{ margin:0 18px; padding:18px 14px 22px; border-top:1px solid #DEDBD7; }' +
  '.rq .g{ display:grid; grid-template-columns:340px 340px; gap:15px 124px; align-items:start; }' +
  '.rq .flabel{ font-size:13px; font-weight:600; color:#312D2A; margin:0 0 5px; } .rq .flabel i{ font-style:normal; margin-right:1px; }' +
  '.rq .field{ height:36px; border-radius:1px; font-size:14.5px; padding:0 10px; border-color:#A19C96; } .rq .field.focus{ border-color:#312D2A; }' +
  '.rq .field svg{ width:15px; height:15px; }' +
  '.rq .rov{ font-size:14.5px; color:#5A5652; padding:2px 0 3px; }' +
  '.rq .dd{ top:62px; border-radius:0; padding:0; border-color:#8F8A85; } .rq .dd div{ padding:7px 10px; font-size:14px; } .rq .dd div small{ font-size:12px; }' +
  '.rq .cw{ text-align:center; padding-top:22px; } .rq .cw span{ display:inline-flex; width:236px; height:36px; align-items:center; justify-content:center; background:#413F3D; color:#fff; border-radius:3px; font:500 14.5px Inter; }' +
  '.rq .tx{ border:1px solid #A19C96; background:#fff; padding:9px 11px; font-size:14px; line-height:1.45; }' +
  '.rq .tb{ display:flex; gap:20px; align-items:center; height:34px; padding:0 12px; border:1px solid #C9C4BE; border-bottom:0; background:#FAF9F8; font-size:14px; color:#413F3D; }' +
  '.rq .ck{ display:flex; gap:9px; align-items:center; font-size:14px; margin:11px 0; color:#413F3D; } .rq .ck::before{ content:"\\2713"; font-weight:700; font-size:15px; }' +
  '.rq .dz{ height:66px; border:1px solid #DEDBD7; background:#FBFAF9; display:flex; gap:12px; align-items:center; justify-content:center; font-size:14.5px; } .rq .dz svg{ width:22px; height:22px; }' +
  '.rq .fr{ display:flex; gap:10px; align-items:center; border-bottom:1px solid #E6E3DF; padding:10px 6px; font-size:14px; } .rq .fr svg{ width:16px; height:16px; }' +
  '.rq .bh{ display:flex; align-items:center; font:400 18px Inter; padding-bottom:10px; border-bottom:1px solid #DEDBD7; margin-bottom:14px; } .rq .bh span{ margin-left:auto; }' +
  '.rq .sb2{ display:inline-flex; height:32px; padding:0 14px; border:1px solid #6F6A65; border-radius:3px; font:500 13.5px Inter; align-items:center; background:#fff; } .rq .sb2.dk{ background:#413F3D; color:#fff; border-color:#413F3D; }' +
  '.rql{ position:absolute; left:0; top:86px; width:1440px; height:196px; background:#413F3D; color:#fff; } .rql b{ position:absolute; left:124px; top:22px; font:700 23px Inter; display:flex; gap:12px; align-items:center; } .rql b svg{ width:20px; height:20px; color:#fff; }' +
  '.rql .q{ position:absolute; left:124px; top:62px; width:420px; height:36px; border:1px solid rgba(255,255,255,.55); border-radius:4px; font-size:14px; display:flex; align-items:center; justify-content:space-between; padding:0 12px; color:rgba(255,255,255,.8); } .rql .q svg{ width:17px; height:17px; color:#fff; }' +
  '.rql .c{ position:absolute; left:124px; top:110px; display:flex; gap:10px; font-size:13px; } .rql .c span{ border:1px solid rgba(255,255,255,.45); border-radius:4px; padding:5px 11px; } .rql .c span.on{ background:#fff; color:#312D2A; }' +
  '.rqt{ position:absolute; left:90px; top:240px; width:1260px; min-height:700px; background:#FBFAF9; box-shadow:0 2px 10px rgba(0,0,0,.14); padding:26px 30px; } .rqt .otab{ margin-top:18px; border-radius:0; border-width:1px 0; }';
  document.head.appendChild(st);
})();
window.reqCommon = function(){
  VIDEO.add(C.page('hiring', C.title('Hiring') + '<div class="lp" style="top:160px;width:520px"><div class="otab">' +
    ['Create Job Requisition', 'Job Offers', 'Job Requisitions', 'Manage Shared Interview Schedules', 'Recruiting Activity Center'].map(function(t){
      return '<div class="tr" style="grid-template-columns:28px 1fr"' + (t === 'Job Requisitions' ? ' id="h-reqs"' : '') + '>' + C.I('doc') + '<span>' + t + '</span></div>'; }).join('') + '</div></div>'));
  VIDEO.add(C.page('reqs', '<div class="rql"><b>' + C.I('back') + 'Job Requisitions</b><div class="q">Search by requisition title, number, or description' + C.I('search') + '</div>' +
    '<div class="c"><span>Phase</span><span>State</span><span>Hiring Manager</span><span>Recruiter</span><span class="on">Hiring Team Role <strong>Recruiter, Hiring Manager, Collaborator</strong></span><span>Location</span><span>Filters</span></div></div>' +
    '<div class="rqt"><span class="btn sec" id="b-create">Create</span>' +
    C.table({ cols:'1.4fr 1.1fr 1.1fr .9fr .8fr 1fr 1.1fr 1.2fr 1fr', head:['Requisition Title', 'Requisition Number', 'Requisition Status', 'Phase', 'State', 'Applications', 'Hiring Manager', 'Recruiter', 'Location'], rows:[
      { cells:['Lab Manager', '10002611', 'Open - Posted', 'Open', 'Posted', '14', 'Morgan Ellis', 'Vanderbilt Recruiter', 'Nashville'] },
      { cells:['Research Analyst', '10002598', 'Filled', 'Filled', 'Filled', '32', 'Morgan Ellis', 'Vanderbilt Recruiter', 'Nashville'] } ] }) + '</div>'));
};
window.reqPage = function(o){
  var p = o.id === 'req' ? '' : o.id, E = C.esc;
  var F = function(x, req){ x.ph = x.ph || ''; ['id', 'bind', 'ddIf'].forEach(function(k){ if (x[k]) x[k] = p + x[k]; }); (x.dd || []).forEach(function(d){ if (d.id) d.id = p + d.id; });
    var h = C.field(x); return req ? h.replace('<p class="flabel">', '<p class="flabel"><i>*</i>') : h; };
  var ro = function(l, v){ return '<div><p class="flabel">' + E(l) + '</p><div class="rov">' + E(v) + '</div></div>'; };
  var sel = function(l, v, req){ return F({ label:l, value:v, icon:'down' }, req); };
  var none = '<div></div>', g = function(){ return '<div class="g">' + [].join.call(arguments, '') + '</div>'; };
  var cont = function(n){ return '<div class="cw"><span id="' + p + 'c' + n + '">Continue</span></div>'; };
  var S = [
    ['How', g(F({ id:'f-rt', label:'Requisition Type', bind:'rt', ph:'Select a value', icon:'down', ddIf:'dd-rt', dd:[{ id:'o-rt', t:'Standard' }, { t:'Pipeline' }] }, 1),
      F({ id:'f-bu', label:'Business Unit', bind:'bu', ph:'Select a value', icon:'down', ddIf:'dd-bu', dd:[{ id:'o-bu', t:'Arts and Science' }] }, 1),
      F({ id:'f-use', label:'Create Requisition Using', bind:'use', ph:'Select a value', icon:'down', ddIf:'dd-use', dd:[{ id:'o-use', t:'Position' }, { t:'Existing Requisition' }] }, 1),
      F({ id:'f-pos', label:'Position', bind:'pos', ph:'Select a value', icon:'down', ddIf:'dd-pos', dd:[{ id:'o-pos', t:'Program Coordinator', s:'300051104 · Biological Sciences · Nashville Main Campus' }] }, 1))],
    ['Basic Info', g(ro('Requisition Status', 'Draft - In Progress'),
      '<div><p class="flabel"><i>*</i>Number of Openings</p><div style="display:flex;gap:12px"><div style="width:180px;position:relative">' + F({ id:'f-open', bind:'open', ph:'Select a value', icon:'down', ddIf:'dd-open', dd:[{ id:'o-lim', t:'Limited' }, { t:'Unlimited' }] }).replace('class="dd"', 'class="dd" style="top:38px"') + '</div><div style="width:148px">' + F({ id:'f-n', bind:'n' }) + '</div></div></div>',
      ro('Requisition Type', 'Standard'), ro('Position', 'Program Coordinator (300051104)'),
      F({ id:'f-title', label:'Requisition Title', bind:'title' }, 1),
      F({ id:'f-just', label:'Business Justification', bind:'just', ph:'Select a value', icon:'down', ddIf:'dd-just', dd:[{ id:'o-new', t:'New Position' }, { t:'Replacement' }] }, 1))],
    ['Hiring Team', g(F({ id:'f-hm', label:'Hiring Manager', bind:'hm', ph:'Select a value', icon:'down', ddIf:'dd-hm', dd:[{ id:'o-hm', t:'Morgan Ellis', s:'E3310482 · Biological Sciences · Director' }] }, 1),
      F({ id:'f-rec', label:'Recruiter', value:'Vanderbilt Recruiter', icon:'down' }),
      F({ id:'f-ctype', label:'Add Collaborator Type', bind:'ctype', icon:'down', ddIf:'dd-ctype', dd:[{ t:'Collaborator' }, { id:'o-hcm', t:'HCM Specialist' }, { t:'Hiring Panel Member' }] }), none,
      '<div data-if="' + p + 'colrow">' + F({ id:'f-col', label:'HCM Specialist', bind:'col', icon:'down', ddIf:'dd-col', dd:[{ id:'o-col', t:'Jordan Avery', s:'E3318827 · Biological Sciences · HCM' }] }) + '</div>')],
    ['Requisition Structure', g(F({ id:'f-type', label:'Recruiting Type', bind:'rtype', ph:'Select a value', icon:'down', ddIf:'dd-type', dd:[{ id:'o-std', t:'Standard' }, { t:'Abbreviated' }, { t:'Executive Search' }, { t:'Pipeline' }] }, 1),
      sel('Other Locations', 'Select a value'), F({ id:'f-org', label:'Organization', value:'Vanderbilt University', icon:'down' }, 1), F({ id:'f-fam', label:'Job Family', value:'Administrative Support', icon:'down' }, 1),
      F({ id:'f-loc', label:'Primary Location', bind:'loc', ph:'Select a value', icon:'down', ddIf:'dd-loc', dd:[{ t:'United States' }, { id:'o-loc', t:'Nashville, TN, United States' }, { t:'New York, NY, United States' }] }, 1), sel('Job Function', 'Program Coordination', 1))],
    ['Details', g(sel('Regular or Temporary', 'Regular', 1), sel('Job Shift', 'Select a value'), sel('Management Level', 'Individual Contributor', 1), sel('Education Level', 'Select a value'), sel('Full Time or Part Time', 'Full time', 1), none,
      F({ id:'f-sal', label:'Minimum Salary', bind:'sal' }), F({ id:'f-smax', label:'Maximum Salary', bind:'smax' }), F({ label:'Sourcing Budget', value:'' }), F({ label:'Relocation Budget', value:'' }),
      F({ id:'f-fund', label:'Funding Source', bind:'fund', icon:'down', ddIf:'dd-fund', dd:[{ id:'o-int', t:'Internally Funded' }, { t:'Externally Funded' }, { t:'Both' }] }, 1),
      F({ id:'f-fp', label:'Fingerprint Required?', bind:'fp', icon:'down', ddIf:'dd-fp', dd:[{ id:'o-fpn', t:'No' }, { t:'Yes' }] }, 1),
      F({ id:'f-drive', label:'Driving Required', bind:'drive', icon:'down' }, 1), F({ id:'f-tier', label:'Tier', bind:'tier', icon:'down' }), F({ id:'f-rif', label:"Replacing a recently RIF'd role?", bind:'rif', icon:'down' }, 1))],
    ['Work Requirements', g(sel('Travel Required', 'No'), sel('Workdays', ''), sel('International Travel Required', 'No'), F({ label:'Work Duration Months', value:'' }), sel('Willing to Relocate', 'No'), F({ label:'Work Duration Years', value:'' }))],
    ['Posting Description', '<p class="flabel">Posting Description for Internal Candidates</p><div class="rov">*Job Description Template</div><div class="ck">Enter Custom Internal Posting Description</div>' +
      '<p class="flabel"><i>*</i>Short Description for Internal Candidates</p><div class="tx" id="' + p + 'f-int" style="height:62px;margin-bottom:14px"><span data-bind="' + p + 'int"></span></div>' +
      '<p class="flabel">Description for Internal Candidates</p><div class="tb"><b>B</b><i>I</i><u>U</u><span>1.</span><span>&bull;</span></div><div class="tx" id="' + p + 'f-ext" style="height:150px"><span data-bind="' + p + 'ext"></span></div><div class="ck" id="' + p + 'f-same">Same Posting Description for Internal and External Candidates</div>'],
    ['Offer Info', g(sel('Legal Employer', 'The Vanderbilt University'), sel('Other Work Locations', 'Select a value'), ro('Business Unit', 'Arts and Science'),
      F({ id:'f-wp', label:'Workplace', bind:'wp', ph:'Select a value', icon:'down', ddIf:'dd-wp', dd:[{ t:'On-site' }, { id:'o-hyb', t:'Hybrid' }, { t:'Remote' }] }),
      F({ id:'f-pwl', label:'Primary Work Location', value:'Nashville Main Campus', icon:'down' }), ro('Job', 'Program Coordinator (104221)'), none, F({ id:'f-grade', label:'Grade', value:'Select a value', icon:'down' }))],
    ['Attachments', '<div class="dz" id="' + p + 'f-att">' + C.I('up') + 'Drag files here or click to add attachment</div><div class="fr" data-in="' + p + 'att1">' + C.I('clip') + 'Position Description - Program Coordinator.pdf</div><div class="fr" data-in="' + p + 'att2">' + C.I('clip') + 'Pre-search Memo - Program Coordinator.pdf</div>'],
    ['Configuration', g(F({ id:'f-csp', label:'Candidate Selection Process', bind:'csp', ph:'Select a value', icon:'down', ddIf:'dd-csp', dd:[{ id:'o-cstd', t:'Standard - Standard_CSP' }, { id:'o-cny', t:'New York - New_York_CSP' }] }, 1), sel('External Application Flow', 'Standard - Standard (Default)', 1))],
    ['Screening Services', '<div class="bh">Background Check<span data-if="!' + p + 'bc"><span class="sb2" id="' + p + 'b-add">+ Add</span></span></div><div data-if="' + p + 'bc">' +
      g(F({ id:'f-ven', label:'Partner Name', bind:'ven', icon:'down', ddIf:'dd-ven', dd:[{ id:'o-hr', t:'HireRight' }] }, 1), none,
        F({ id:'f-acct', label:'User Account', bind:'acct', icon:'down', ddIf:'dd-acct', dd:[{ id:'o-a0', t:'VAN000' }, { id:'o-a9', t:'VAN09' }] }, 1), ro('User Account Description', 'Vanderbilt University')) +
      '<div style="margin-top:18px"><span class="sb2 dk" id="' + p + 'b-sel">Select</span></div></div>']
  ];
  var html = '<div class="rqs">' + S.map(function(x, i){ var n = i + 1, s = p + 's' + n;
    return '<div class="rq" id="' + s + '" data-cls="' + s + '-open:op,!' + s + '-open !' + s + '-done:lt"><div class="h"><i>' + n + '</i><h3>' + x[0] + '</h3><span data-if="' + s + '-done !' + s + '-open"><span class="ed">' + C.I('pen') + 'Edit</span></span></div>' +
      '<div class="b" data-if="' + s + '-open">' + x[1] + (n < 11 ? cont(n) : '') + '</div></div>'; }).join('') + '</div>';
  VIDEO.add(C.page(o.id, '<div class="rqbg"></div><div class="rqbar"><b>Create Job Requisition</b><div class="bs"><span id="' + p + 'b-save">Save and Close</span><span id="' + p + 'b-submit" data-cls="' + p + 'can-submit:go">Submit</span><span>Cancel</span></div></div>' + html +
    '<div class="scrim" data-if="' + p + 'pkg"></div><div class="modal" data-if="' + p + 'pkg" id="' + p + 'pkg" style="top:' + (o.pkgTop || 700) + 'px;border-radius:2px"><h3>Background Check Packages</h3><p style="font-size:14.5px;color:rgba(22,21,19,.7);margin:0 0 18px">Select packages for this requisition.</p>' +
    '<div style="text-align:right"><span class="btn sec" id="' + p + 'b-pkg">Close</span></div></div>'));
};
/* sections before `upto` are done; section `upto` is open (12 = all done) */
window.reqAt = function(p, upto){ for (var i = 1; i <= 11; i++){ flag(p + 's' + i + '-done', i < upto); flag(p + 's' + i + '-open', i === upto); } };
