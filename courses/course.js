/* HCM Academy micro-course behavior: step checklist, knowledge check, completion, print.
   Completion is saved only in this browser (localStorage hcm-done), shared with the landing page. */
(function(){
  'use strict';
  var root = document.querySelector('main'), slug = root.dataset.slug, id = 'c-' + slug;
  /* in the SCORM package, scorm/bridge.js supplies HCM_STORE (progress saved in the LMS) */
  var store = window.HCM_STORE || {
    get: function(k, d){ try { var v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch(e){ return d; } },
    set: function(k, v){ try { localStorage.setItem(k, JSON.stringify(v)); } catch(e){} }
  };
  /* reviewer notes (draft and screen-check boxes) show only in review mode: add ?review to the address */
  if (!/[?&]review\b/.test(location.search)){
    document.querySelectorAll('main .draft').forEach(function(el){ el.hidden = true; });
  }
  /* the video, steps and job aid are always open; the knowledge check (and credit) unlocks after the pre-assessment */
  var pre = store.get('hcm-pre', false);
  if (!pre){
    var chk = document.getElementById('check'), lock = document.getElementById('locked');
    chk.hidden = true; chk.parentNode.insertBefore(lock, chk); lock.hidden = false;
    var cl = document.querySelector('nav.parts a[href="#check"]'); if (cl) cl.setAttribute('href', '#locked');
  }
  var live = document.getElementById('live');
  function say(t){ live.textContent = ''; setTimeout(function(){ live.textContent = t; }, 30); }

  /* step checklist */
  var boxes = document.querySelectorAll('ol.steps input'), sc = document.getElementById('stepcount');
  function steps(){
    var n = 0; boxes.forEach(function(b){ if (b.checked) n++; });
    sc.textContent = n + ' of ' + boxes.length + ' steps checked off.';
    document.querySelector('a[href="#steps"]').classList.toggle('ok', n === boxes.length);
  }
  /* checked-off steps are kept in this browser, per course */
  var sk = 'hcm-steps-' + slug, saved = store.get(sk, []);
  boxes.forEach(function(b, i){ if (saved.indexOf(i) > -1) b.checked = true; });
  boxes.forEach(function(b){ b.addEventListener('change', function(){
    var on = []; boxes.forEach(function(x, i){ if (x.checked) on.push(i); }); store.set(sk, on); steps();
  }); }); steps();

  /* Watch this step: jump the course video to where the step starts */
  var frame = document.querySelector('#intro figure.video iframe'), vid = document.querySelector('#intro figure.video video');
  function vimeo(m, v){ frame.contentWindow.postMessage(JSON.stringify(v === undefined ? { method:m } : { method:m, value:v }), 'https://player.vimeo.com'); }
  document.querySelectorAll('button.wst').forEach(function(b){ b.addEventListener('click', function(){
    var t = parseFloat(b.getAttribute('data-t')) || 0;
    var fig = document.querySelector('#intro figure.video'); if (fig) fig.scrollIntoView({ behavior:'smooth', block:'center' });
    if (vid){ vid.currentTime = t; vid.play(); }
    else if (frame && /player\.vimeo\.com/.test(frame.src)){ vimeo('setCurrentTime', t); vimeo('play'); }
    say('Video moved to step ' + (Array.prototype.indexOf.call(b.closest('ol').children, b.closest('li')) + 1) + '.');
  }); });

  /* show only the steps that differ from a standard transaction */
  var dt = document.querySelector('.dtog button');
  if (dt){ var dlabel = dt.textContent; dt.addEventListener('click', function(){
    var on = dt.getAttribute('aria-pressed') !== 'true';
    dt.setAttribute('aria-pressed', on ? 'true' : 'false');
    document.querySelector('ol.steps').classList.toggle('only-diff', on);
    dt.textContent = on ? 'Show all steps' : dlabel;
    say(on ? 'Showing only the ' + dt.getAttribute('data-n') + ' steps that are different.' : 'Showing all steps.');
  }); }

  /* knowledge check: instant feedback, every answer right marks the course complete */
  var sets = document.querySelectorAll('.quiz fieldset'), score = document.getElementById('score');
  function grade(){
    var right = 0, answered = 0;
    sets.forEach(function(fs){
      var c = fs.querySelector('input:checked'); if (!c) return; answered++;
      if (c.value === fs.dataset.a) right++;
    });
    if (answered < sets.length){ score.hidden = true; return; }
    score.hidden = false;
    var done = store.get('hcm-done', []);
    if (right === sets.length){
      if (done.indexOf(id) < 0){ done.push(id); store.set('hcm-done', done); }
      score.className = 'score pass';
      score.textContent = sets.length + ' of ' + sets.length + '. Course complete. It is checked off on your HCM Academy page.';
      document.querySelector('a[href="#check"]').classList.add('ok');
    } else {
      score.className = 'score';
      score.textContent = right + ' of ' + sets.length + '. Review the explanation and pick again. Every answer right completes the course.';
    }
    say(score.textContent);
  }
  sets.forEach(function(fs){
    fs.querySelectorAll('input').forEach(function(inp){
      inp.addEventListener('change', function(){
        var ok = inp.value === fs.dataset.a, fb = fs.querySelector('.fb');
        fs.querySelectorAll('label').forEach(function(l){ l.classList.remove('right','wrong'); });
        inp.closest('label').classList.add(ok ? 'right' : 'wrong');
        fb.className = 'fb ' + (ok ? 'ok' : 'no');
        fb.innerHTML = '<b>' + (ok ? 'Correct.' : 'Not quite.') + '</b>';
        fb.appendChild(document.createTextNode(ok ? fs.dataset.why : 'Try again. ' + fs.dataset.hint));
        grade();
      });
    });
  });
  if (store.get('hcm-done', []).indexOf(id) > -1){ var ca = document.querySelector('nav.parts a[href="#check"]'); if (ca) ca.classList.add('ok'); }

  /* print the job aid */
  document.querySelectorAll('[data-print]').forEach(function(b){ b.addEventListener('click', function(){
    var quick = b.getAttribute('data-print') === 'quick';
    document.documentElement.classList.toggle('print-quick', quick);
    window.print();
  }); });
  /* the job aid is collapsed on the page; open it for printing, then put it back */
  var ja = document.querySelector('details.ja-preview'), jaWas = false;
  window.addEventListener('beforeprint', function(){ if (ja){ jaWas = ja.open; ja.open = true; } });
  window.addEventListener('afterprint', function(){ document.documentElement.classList.remove('print-quick'); if (ja) ja.open = jaWas; });

  /* links like #check: land on the section once the page (and the video frame) has laid out */
  if (location.hash === '#check' && !pre && history.replaceState) history.replaceState(null, '', location.pathname + location.search + '#locked');
  function toHash(){
    var h = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (h && !h.hidden) window.scrollTo({ top: h.getBoundingClientRect().top + window.pageYOffset - 70, behavior: 'instant' });
  }
  if (location.hash){
    var go = function(){ toHash(); setTimeout(toHash, 400); };
    if (document.readyState === 'complete') go(); else window.addEventListener('load', go);
  }

  /* highlight the part in view */
  var links = document.querySelectorAll('nav.parts a');
  if ('IntersectionObserver' in window){
    var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting){ links.forEach(function(a){ a.setAttribute('aria-current', a.getAttribute('href') === '#' + e.target.id ? 'true' : 'false'); }); } }); }, { rootMargin:'-40% 0px -55% 0px' });
    document.querySelectorAll('.part').forEach(function(p){ io.observe(p); });
  }
})();
