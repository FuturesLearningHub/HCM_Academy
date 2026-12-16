/* HCM Academy pre-assessment and final assessment pages.
   Questions come from assets/assessments.js. Results are saved only in this browser:
   hcm-pre (pre-assessment taken), hcm-final (final passed), hcm-final-fails (failed final attempts: one retake is allowed,
   and a second failure closes the final and the LMS record flags it for the manager notification). The landing page writes
   hcm-total (number of courses) so the final can tell when every course is complete. */
(function(){
  'use strict';
  var BANK = window.HCM_ASSESS || { pass:0.8, pre:[], final:[] }, main = document.querySelector('main'), kind = main.dataset.kind;
  BANK.topics = BANK.topics || {};
  var list = kind === 'pre' ? BANK.pre : BANK.final, PASS = BANK.pass, TRIES = BANK.tries || 2, home = '../../index.html';
  /* in the SCORM package, scorm/bridge.js supplies HCM_STORE (results saved in the LMS) and HCM_REPORT */
  var store = window.HCM_STORE || {
    get: function(k, d){ try { var v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch(e){ return d; } },
    set: function(k, v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch(e){} }
  };
  var form = document.getElementById('aform'), qs = document.getElementById('qs'), err = document.getElementById('aerr'),
      qsec = document.getElementById('questions'), res = document.getElementById('results');

  function shuffle(a){ for (var i = a.length - 1; i > 0; i--){ var j = Math.floor(Math.random() * (i + 1)), t = a[i]; a[i] = a[j]; a[j] = t; } return a; }

  /* questions are grouped under a heading for each topic; answer order is shuffled each time */
  function build(){
    qs.innerHTML = ''; err.textContent = ''; var last = null;
    list.forEach(function(q, i){
      if (q.topic !== last){ var h = document.createElement('h3'); h.className = 'tg'; h.textContent = BANK.topics[q.topic] || q.topic; qs.appendChild(h); last = q.topic; }
      var fs = document.createElement('fieldset'), lg = document.createElement('legend');
      lg.innerHTML = '<span class="qn"></span>'; lg.firstChild.textContent = 'Q' + (i + 1);
      lg.appendChild(document.createTextNode(q.q));
      fs.appendChild(lg); fs.dataset.topic = q.topic;
      shuffle(q.o.map(function(o, j){ return j; })).forEach(function(j){
        var l = document.createElement('label'), r = document.createElement('input');
        r.type = 'radio'; r.name = 'q' + i; r.value = j === q.a ? '1' : '0'; r.dataset.j = j;
        l.appendChild(r); l.appendChild(document.createTextNode(q.o[j])); fs.appendChild(l);
      });
      qs.appendChild(fs);
    });
    if (!list.length) qs.innerHTML = '<p class="score">The questions didn\'t load. Reload the page, or contact pcb@vanderbilt.edu.</p>';
    qsec.hidden = false; res.hidden = true;
  }

  /* growth from the pre-assessment to the final: the LMS record first, then this browser (separate SCORM files do not share a record) */
  function preResult(){
    var r = store.get('hcm-pre-result', null);
    if (!r){ try { r = JSON.parse(localStorage.getItem('hcm-pre-result') || 'null'); } catch(e){ r = null; } }
    return r && typeof r.pct === 'number' ? r : null;
  }
  function growth(pre, pct, secPct){
    var g = document.getElementById('agrowth'); if (!g) return;
    g.innerHTML = ''; g.hidden = !pre; if (!pre) return;
    var d = pct - pre.pct, sign = function(n){ return (n > 0 ? '+' : '') + n; };
    var h = document.createElement('h3'); h.textContent = 'Your growth'; g.appendChild(h);
    var p = document.createElement('p'); p.className = 'score' + (d > 0 ? ' pass' : '');
    var when = ''; try { when = pre.at ? ' (' + new Date(pre.at + 'T12:00:00').toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' }) + ')' : ''; } catch(e){}
    p.textContent = 'Pre-assessment ' + pre.pct + '%' + when + ', final ' + pct + '%: ' + sign(d) + ' points.';
    g.appendChild(p);
    var tb = document.createElement('table'); tb.className = 'ref wide';
    tb.innerHTML = '<caption>By section</caption><thead><tr><th scope="col">Section</th><th scope="col">Pre</th><th scope="col">Final</th><th scope="col">Change</th></tr></thead>';
    var body = document.createElement('tbody');
    Object.keys(BANK.topics).forEach(function(k){
      if (!(k in secPct)) return;
      var a = pre.by && k in pre.by ? pre.by[k] : null, tr = document.createElement('tr');
      [['Section', BANK.topics[k]], ['Pre', a === null ? 'not taken' : a + '%'], ['Final', secPct[k] + '%'], ['Change', a === null ? '' : sign(secPct[k] - a) + ' points']].forEach(function(c){
        var td = document.createElement('td'); td.setAttribute('data-th', c[0]); td.textContent = c[1]; tr.appendChild(td);
      });
      body.appendChild(tr);
    });
    tb.appendChild(body); g.appendChild(tb);
  }

  form.addEventListener('submit', function(e){
    e.preventDefault();
    var sets = qs.querySelectorAll('fieldset'), right = 0, missed = [], left = 0;
    if (!sets.length || qsec.hidden) return;   /* nothing to score, or the final is closed */
    sets.forEach(function(fs){
      var c = fs.querySelector('input:checked');
      if (!c) left++; else if (c.value === '1') right++; else if (missed.indexOf(fs.dataset.topic) < 0) missed.push(fs.dataset.topic);
    });
    if (left){
      err.textContent = 'Answer all ' + sets.length + ' questions to submit (' + left + ' left).';
      var first = qs.querySelector('fieldset:not(:has(input:checked)) input'); if (first) first.focus();
      return;
    }
    var pct = Math.round(right / sets.length * 100), ok = right / sets.length >= PASS, msg;
    var pr = kind === 'final' ? preResult() : null;
    var fails = kind === 'final' ? +store.get('hcm-final-fails', 0) || 0 : 0, attempt = fails + 1;
    if (kind === 'final' && !ok){ fails++; store.set('hcm-final-fails', fails); }
    var closed = kind === 'final' && !ok && fails >= TRIES;
    if (window.HCM_REPORT) window.HCM_REPORT({ kind: kind, right: right, total: sets.length, pct: pct, passed: ok, pass: PASS, pre: pr ? pr.pct : null, attempt: attempt, tries: TRIES, closed: closed,
      items: Array.prototype.map.call(sets, function(fs, i){ var c = fs.querySelector('input:checked'); return { n: i + 1, topic: fs.dataset.topic, q: list[i].q, chose: +c.dataset.j, answer: list[i].a, options: list[i].o.length, correct: c.value === '1' }; }) });
    /* each section is scored against the same pass mark; sections below it are the ones to study */
    var by = {};
    sets.forEach(function(fs){ var k = fs.dataset.topic, c = fs.querySelector('input:checked'); by[k] = by[k] || { r: 0, n: 0 }; by[k].n++; if (c.value === '1') by[k].r++; });
    var weak = Object.keys(by).filter(function(k){ return by[k].r / by[k].n < PASS; }), bar = Math.round(PASS * 100) + '%';
    var secPct = {}; Object.keys(by).forEach(function(k){ secPct[k] = Math.round(by[k].r / by[k].n * 100); });
    if (kind === 'pre'){
      /* kept for the final's growth report: in the LMS record and, because each SCORM file keeps its own record, in this browser too */
      var result = { pct: pct, by: secPct, at: new Date().toISOString().slice(0, 10) };
      store.set('hcm-pre', true); store.set('hcm-pre-result', result);
      try { localStorage.setItem('hcm-pre-result', JSON.stringify(result)); } catch(e){}
      msg = pct + '%. ' + right + ' of ' + sets.length + ' correct. ' + (weak.length ? 'The final assessment needs ' + bar + '. Start with the sections where you scored below ' + bar + ':' : 'You scored ' + bar + ' or higher in every section. Take the courses in any order.');
    } else {
      if (ok) store.set('hcm-final', true);
      msg = pct + '%. ' + right + ' of ' + sets.length + ' correct. ' + (ok ? 'You passed. HCM Academy is complete.' :
        closed ? 'You needed ' + bar + ' and have used your one retake. Your manager will be notified, and the HCM Academy team will contact you about next steps. Review the sections below ' + bar + ':' :
        'You need ' + bar + ' to complete HCM Academy. You have one retake. Review the sections below ' + bar + ' first, then retake it:');
    }
    growth(kind === 'final' ? preResult() : null, pct, secPct);
    var score = document.getElementById('ascore'), tl = document.getElementById('atopics'), acts = document.getElementById('aacts');
    score.textContent = msg;
    score.className = 'score' + ((kind === 'pre' ? !weak.length : ok) ? ' pass' : '');
    tl.innerHTML = ''; acts.innerHTML = '';
    if (!(kind === 'final' && ok)) weak.forEach(function(m){
      var li = document.createElement('li'), a = document.createElement('a');
      a.href = home + '#' + m; a.textContent = BANK.topics[m] || m; li.appendChild(a);
      li.appendChild(document.createTextNode(' ' + by[m].r + ' of ' + by[m].n + ' correct')); tl.appendChild(li);
    });
    tl.hidden = !tl.children.length;
    /* the questions missed, with the answer given; the pre-assessment also shows the right answer (the final does not, so a retake still tests) */
    var mw = document.getElementById('amissed');
    if (mw){
      mw.innerHTML = '';
      var wrong = [];
      sets.forEach(function(fs, i){ var c = fs.querySelector('input:checked'); if (c.value !== '1') wrong.push({ i: i, j: +c.dataset.j }); });
      if (wrong.length){
        var h = document.createElement('h3'); h.textContent = 'Questions you missed (' + wrong.length + ')'; mw.appendChild(h);
        var ol = document.createElement('ol');
        wrong.forEach(function(w){
          var q = list[w.i], li = document.createElement('li');
          function line(cls, label, text){ var p = document.createElement('p'); p.className = cls; if (label){ var b = document.createElement('b'); b.textContent = label + ' '; p.appendChild(b); } p.appendChild(document.createTextNode(text)); li.appendChild(p); }
          line('mq', 'Q' + (w.i + 1) + '.', q.q);
          line('mine', 'Your answer:', q.o[w.j]);
          if (kind === 'pre') line('ans', 'Right answer:', q.o[q.a]);
          if (kind === 'pre' && q.why) line('why', '', q.why);
          ol.appendChild(li);
        });
        mw.appendChild(ol);
      }
      mw.hidden = !wrong.length;
    }
    var go = document.createElement('a'); go.className = 'btn'; go.href = home; go.textContent = kind === 'pre' ? 'Start learning' : 'Back to all courses';
    acts.appendChild(go);
    if (kind === 'final' && !ok && !closed){
      var again = document.createElement('button'); again.type = 'button'; again.className = 'btn ghost'; again.textContent = 'Retake the final assessment';
      again.addEventListener('click', function(){ build(); window.scrollTo(0, qsec.offsetTop); qs.querySelector('input').focus(); });
      acts.appendChild(again);
    }
    qsec.hidden = true; res.hidden = false; res.focus();
  });

  /* the final unlocks when every course is complete */
  if (kind === 'final'){
    var total = store.get('hcm-total', 0), done = store.get('hcm-done', []);
    if (!store.get('hcm-final', false) && (+store.get('hcm-final-fails', 0) || 0) >= TRIES){ qsec.hidden = true; document.getElementById('closed').hidden = false; return; }
    if (!store.get('hcm-standalone', false) && (!total || done.length < total)){ qsec.hidden = true; document.getElementById('locked').hidden = false; return; }
  }
  build();
})();
