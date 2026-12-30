/* CBSEMock engagement (engage.py): progress, chapter-test scores and the daily-challenge streak, remembered in the
   student's own browser only (localStorage). Nothing personal leaves the device; GA gets anonymous events. */
(function () {
  var K = 'cbsm_progress', d;
  try { d = JSON.parse(localStorage.getItem(K)) || {}; } catch (e) { d = {}; }
  d.v = d.v || []; d.days = d.days || []; d.sc = d.sc || {}; d.dc = d.dc || {};
  function save() { try { localStorage.setItem(K, JSON.stringify(d)); } catch (e) {} }
  function ev(n, p) { try { gtag('event', n, p || {}); } catch (e) {} }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]; }); }
  var today = new Date(Date.now() + 19800000).toISOString().slice(0, 10);
  var returning = d.days.length > 0 && d.days[d.days.length - 1] !== today;
  if (d.days[d.days.length - 1] !== today) { d.days.push(today); d.days = d.days.slice(-90); }
  if (returning) ev('returning_student', {days_active: d.days.length});

  /* what this page is */
  var p = location.pathname, kind = null;
  if (/\/chapters\/[^/]+\.html$/.test(p)) kind = 'Chapter test';
  else if (/\/virtual-labs\/[^/]+\/[^/]+\.html$/.test(p) && !/_drafts/.test(p)) kind = 'Virtual lab';
  else if (/\/notes\/class-\d+\/[^/]+\/[^/]+\.html$/.test(p)) kind = 'Notes';
  else if (/\/blog\/[^/]+\.html$/.test(p) && !/index\.html$/.test(p)) kind = 'Article';
  else if (/\/test-centre\/.+/.test(p)) kind = 'Test Centre';
  else if (/mock|paper/i.test(p) && /\.html$/.test(p) && !/index\.html$/.test(p)) kind = 'Mock paper';
  if (kind) {
    var t = (document.title || '').split('|')[0].replace(/\s*MCQ\s*$/, '').trim();
    d.v = d.v.filter(function (x) { return x.p !== p; });
    d.v.unshift({p: p, t: t, k: kind, at: today});
    d.v = d.v.slice(0, 40);
  }
  save();

  /* chapter tests: remember the score when the student submits */
  var sd = document.getElementById('score-display');
  if (sd && kind === 'Chapter test') {
    new MutationObserver(function () {
      var m = sd.textContent.match(/(\d+)\s*\/\s*(\d+)/);
      if (!m) return;
      var s = +m[1], n = +m[2], old = d.sc[p];
      d.sc[p] = {t: t, s: s, n: n, best: Math.max(s, old ? old.best : 0), at: today};
      save();
      ev('chapter_test_score', {chapter: t, score: s, out_of: n});
      var up = document.querySelector('.upnext');
      if (up) { up.style.boxShadow = '0 0 0 4px rgba(232,204,106,.55)'; }
    }).observe(sd, {childList: true, characterData: true, subtree: true});
  }

  /* home page: continue, daily challenge, progress */
  var cont = document.getElementById('cbsm-continue');
  if (cont) {
    var last = d.v.filter(function (x) { return x.k !== 'Article'; })[0] || d.v[0];
    if (last) cont.innerHTML = '<a href="' + esc(last.p) + '">▶ Continue: ' + esc(last.k) + ' — ' + esc(last.t) + '</a>';
  }
  function streak() {
    var n = 0, day = new Date(today + 'T12:00:00Z');
    if (!(today in d.dc)) day.setUTCDate(day.getUTCDate() - 1);
    while (d.dc[day.toISOString().slice(0, 10)] !== undefined) { n++; day.setUTCDate(day.getUTCDate() - 1); }
    return n;
  }
  var dcb = document.getElementById('dc-body');
  if (dcb) {
    fetch('/daily/challenge.json').then(function (r) { return r.json(); }).then(function (C) {
      var start = new Date(C.start + 'T00:00:00Z'), now = new Date(today + 'T00:00:00Z');
      var i = Math.round((now - start) / 864e5);
      return fetch('/daily/q/' + (((i % C.count) + C.count) % C.count) + '.json').then(function (r) { return r.json(); });
    }).then(function (q) {
      var done = d.dc[today];
      dcb.innerHTML = '<div class="dc-meta"><span class="dc-tag">' + esc(q.k) + ' · ' + esc(q.c) + '</span><span class="dc-streak" id="dc-st"></span></div>' +
        '<p class="dc-q">' + esc(q.q) + '</p><div class="dc-o">' + q.o.map(function (o, j) {
          return '<button type="button" data-j="' + j + '">' + 'ABCD'[j] + '. ' + esc(o) + '</button>'; }).join('') + '</div>' +
        '<div class="dc-e" id="dc-e"><b id="dc-r"></b> ' + esc(q.e) + '<br><a class="eng-btn" href="' + esc(q.p) +
        '">Practise this chapter — 10-minute test →</a><p style="margin:8px 0 0;font-size:.82rem;color:#666">A new question here every day at midnight (India time). ' +
        'New tests and labs: <a href="https://t.me/cbsemockportal" target="_blank" rel="noopener">Telegram</a> · ' +
        '<a href="https://whatsapp.com/channel/0029Vb9ZtCe11ulGrCTN9t3i" target="_blank" rel="noopener">WhatsApp Channel</a></p></div>';
      var st = document.getElementById('dc-st');
      function showStreak() { var s = streak(); st.textContent = s ? '🔥 ' + s + '-day streak' : ''; }
      function reveal(j, fresh) {
        [].forEach.call(dcb.querySelectorAll('.dc-o button'), function (b, k) {
          b.disabled = true; if (k === q.a) b.classList.add('ok'); else if (k === j) b.classList.add('no'); });
        document.getElementById('dc-r').textContent = j === q.a ? '✅ Correct!' : '❌ The answer is ' + 'ABCD'[q.a] + '.';
        document.getElementById('dc-e').classList.add('on');
        if (fresh) { d.dc[today] = j; save(); ev('daily_challenge_answer', {correct: j === q.a, streak: streak()}); renderProgress(); }
        showStreak();
      }
      [].forEach.call(dcb.querySelectorAll('.dc-o button'), function (b) {
        b.addEventListener('click', function () { reveal(+b.getAttribute('data-j'), true); }); });
      if (done !== undefined) reveal(done, false); else showStreak();
    }).catch(function () { dcb.textContent = 'Today\'s question could not load — try the chapter tests below.'; });
  }
  function renderProgress() {
    var pg = document.getElementById('pg-body');
    if (!pg) return;
    var tests = Object.keys(d.sc).length, labs = d.v.filter(function (x) { return x.k === 'Virtual lab'; }).length;
    var s = streak();
    if (!d.v.length && !tests) {
      pg.innerHTML = '<p style="margin:0 0 6px">Nothing yet — take your first chapter test and your scores will appear here.</p>' +
        '<a class="eng-btn" href="#chapter-mcq">Start a chapter test →</a>';
      return;
    }
    var rows = d.v.slice(0, 5).map(function (x) {
      var sc = d.sc[x.p];
      return '<li><a href="' + esc(x.p) + '">' + esc(x.t) + '</a><span class="pg-k">' + (sc ? 'Best ' + sc.best + '/' + sc.n : esc(x.k)) + '</span></li>';
    }).join('');
    pg.innerHTML = '<div class="pg-stats"><div><b>' + tests + '</b><span>tests taken</span></div><div><b>' + labs +
      '</b><span>labs opened</span></div><div><b>' + s + '</b><span>day streak</span></div></div><ul class="pg-list">' + rows + '</ul>';
  }
  renderProgress();
})();
