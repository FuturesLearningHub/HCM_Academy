/* Sample data for the completion report: invented people, not real data. It builds rows in the layout of the
   HCM Academy Results detail view (one row per learner per course), so "Try it with sample data" goes through
   the same reader as a real export. Also runs in Node to write a sample file: node completion/sample.js > sample.csv */
(function (root) {
  'use strict';
  var DAY = 86400000;
  function make(now, CAT) {
    var seed = 11, rnd = function () { seed = (seed * 16807) % 2147483647; return (seed - 1) / 2147483646; };
    var pick = function (a) { return a[Math.floor(rnd() * a.length)]; };
    var ORG = {
      'College of Arts and Science': ['A&S Dean’s Office', 'Department of History', 'Department of Chemistry'],
      'School of Engineering': ['Engineering Dean’s Office', 'Civil and Environmental Engineering'],
      'Peabody College': ['Teaching and Learning', 'Human and Organizational Development'],
      'Finance': ['Procurement', 'Accounts Payable', 'Budget Office'],
      'Campus Operations': ['Facilities Services', 'Dining Services'],
      'Research Administration': ['Sponsored Programs', 'Research Compliance'],
      'Student Affairs': ['Residential Experience', 'Career Center'],
      'University Libraries': ['Access Services', 'Special Collections']
    };
    /* how quickly each business unit moves, and which sections people put off */
    var DRIVE = { 'Finance': 0.9, 'Peabody College': 0.85, 'Research Administration': 0.75, 'College of Arts and Science': 0.6, 'School of Engineering': 0.55, 'Student Affairs': 0.5, 'Campus Operations': 0.4, 'University Libraries': 0.65 };
    var HARD = { 7: 0.55, 3: 0.8, 4: 0.85 }, SLOW = { '03-06': 0.6, '07-01': 0.65, '07-07': 0.7 };
    var FIRST = ['Avery', 'Jordan', 'Riley', 'Casey', 'Morgan', 'Quinn', 'Rowan', 'Harper', 'Elliot', 'Sasha', 'Dana', 'Reese', 'Blake', 'Cameron', 'Drew', 'Emerson', 'Finley', 'Hayden', 'Jamie', 'Kendall', 'Logan', 'Parker', 'Remy', 'Skyler', 'Taylor', 'Alex', 'Marlowe', 'Noel', 'Peyton', 'Sage', 'Tatum', 'Lennox', 'Arden', 'Briar', 'Corin', 'Ellis'];
    var LAST = ['Abbott', 'Bellamy', 'Carver', 'Dalton', 'Ellison', 'Fairchild', 'Garrison', 'Hollis', 'Ingram', 'Jessup', 'Kimball', 'Langford', 'Merritt', 'Norwood', 'Oakley', 'Prescott', 'Quimby', 'Radcliffe', 'Sutton', 'Thorne', 'Underwood', 'Vance', 'Whitaker', 'Yardley', 'Ashby', 'Brennan', 'Calloway', 'Delacroix'];
    var used = {}, person = function () { for (var i = 0; i < 50; i++) { var n = pick(FIRST) + ' ' + pick(LAST); if (!used[n]) { used[n] = 1; return n; } } return 'Learner ' + Object.keys(used).length; };
    var d = function (x) { return x ? (x.getMonth() + 1) + '/' + x.getDate() + '/' + x.getFullYear() : ''; };
    var head = ['Learner Name', 'Person Number', 'Business Unit', 'Department', 'Line Manager', 'Keywords', 'Learning Item Title', 'Enrollment Status', 'Enrollment Date', 'Completion Date', 'Score', 'Result', 'Final %'];
    var rows = [head], pn = 4100100;
    var row = function (P, code, title, status, done, score, result) {
      rows.push([P.name, String(P.pid), P.bu, P.dept, P.mgr, 'HCMA-ORA-' + code, title, status, d(P.assigned), d(done), score === null ? '' : score, result, code === 'POST' && score !== null ? score : '']);
    };
    Object.keys(ORG).forEach(function (bu) {
      ORG[bu].forEach(function (dept) {
        var mgrs = [person(), person()], size = 4 + Math.floor(rnd() * 7);
        for (var i = 0; i < size; i++) {
          var P = { name: person(), pid: pn++, bu: bu, dept: dept, mgr: pick(mgrs) };
          var age = 3 + Math.floor(rnd() * 105);
          P.assigned = new Date(now.getTime() - age * DAY);
          var drive = (DRIVE[bu] || 0.6) * (0.55 + rnd() * 0.7), ability = 38 + rnd() * 40;
          var span = 14 + Math.floor(rnd() * 45) / Math.max(0.4, drive);
          var progress = Math.min(1, age / span) * (rnd() < 0.12 ? 0 : 1);
          /* pre-assessment: 21 questions */
          var preDone = progress > 0 || (age > 6 && rnd() < 0.5) ? new Date(P.assigned.getTime() + Math.floor(rnd() * Math.min(6, age)) * DAY) : null;
          var preK = Math.max(4, Math.min(21, Math.round(ability / 100 * 21 + (rnd() - 0.5) * 4)));
          row(P, 'PRE', CAT.pre.title, preDone ? 'Completed' : 'Active', preDone, preDone ? Math.round(preK / 21 * 100) : null, preDone ? 'Complete' : 'Not complete');
          var last = preDone || P.assigned, all = true, inProg = false;
          var finisher = progress >= 1 && rnd() < 0.85;
          CAT.courses.forEach(function (c) {
            var p = progress * (HARD[c.sec] || 1) * (SLOW[c.code] || 1) * (0.92 + rnd() * 0.16);
            var done = finisher || rnd() < p;
            var when = null;
            if (done) { when = new Date(P.assigned.getTime() + Math.max(1, Math.floor(rnd() * Math.min(age, span))) * DAY); if (when > now) when = new Date(now.getTime() - DAY); if (when > last) last = when; }
            else all = false;
            var st = done ? 'Completed' : (!inProg && progress > 0 && rnd() < 0.3 ? (inProg = true, 'In Progress') : 'Active');
            row(P, c.code, c.title, st, when, null, done ? 'Complete' : 'Not complete');
          });
          /* post-assessment: 35 questions, 80% (28) to pass, one retake */
          var postDate = null, postScore = null;
          if (all && rnd() < 0.92) {
            var gain = 6 + rnd() * 30, k = Math.max(10, Math.min(35, Math.round((ability + gain) / 100 * 35 + (rnd() - 0.5) * 3)));
            if (k < 28 && rnd() < 0.5) k = 28 + Math.floor(rnd() * 4); /* passed on the retake */
            postDate = new Date(last.getTime() + (1 + Math.floor(rnd() * 6)) * DAY); if (postDate > now) postDate = new Date(now.getTime());
            postScore = Math.round(k / 35 * 100);
          }
          row(P, 'POST', CAT.post.title, postDate ? 'Completed' : 'Active', postDate, postScore, postScore === null ? 'Not taken' : postScore >= CAT.pass ? 'Pass' : 'Fail');
        }
      });
    });
    /* one withdrawn learner, left out by the report */
    var W = { name: person(), pid: pn++, bu: 'Finance', dept: 'Budget Office', mgr: person(), assigned: new Date(now.getTime() - 40 * DAY) };
    row(W, 'PRE', CAT.pre.title, 'Withdrawn', null, null, 'Not complete');
    return rows;
  }
  root.HCMA_SAMPLE = make;
  if (typeof module !== 'undefined' && module.exports && typeof require === 'function' && require.main === module) {
    var vm = require('vm'), fs = require('fs'), path = require('path'), ctx = { window: {} };
    vm.runInNewContext(fs.readFileSync(path.join(__dirname, 'catalog.js'), 'utf8'), ctx);
    var now = new Date(); now.setHours(12, 0, 0, 0);
    process.stdout.write(make(now, ctx.window.HCMA_CATALOG).map(function (r) { return r.map(function (v) { v = String(v); return /[",\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v; }).join(','); }).join('\n') + '\n');
  }
})(typeof window !== 'undefined' ? window : this);
