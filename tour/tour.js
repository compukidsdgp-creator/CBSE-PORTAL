/* CBSEMock portal tour — floating "Watch the tour" button + popup player (English / हिंदी).
   Added at deploy time by tour_button.py to the home page and the main zone pages. Videos: /tour/tour-en.mp4, /tour/tour-hi.mp4 */
(function () {
  if (window.__cbsmTour) return; window.__cbsmTour = 1;
  var small = Math.min(screen.width, screen.height) < 700 || (navigator.connection && navigator.connection.saveData);
  var V = small ? {en: '/tour/tour-en-720.mp4', hi: '/tour/tour-hi-720.mp4'} : {en: '/tour/tour-en.mp4', hi: '/tour/tour-hi.mp4'}, P = {en: '/tour/tour-en.jpg', hi: '/tour/tour-hi.jpg'};
  var T = {en: {b: 'Portal tour', s: 'Tour', t: 'A 2-minute tour of CBSEMock', x: 'Close'}, hi: {b: 'पोर्टल टूर', s: 'टूर', t: 'CBSEMock का 2 मिनट का टूर', x: 'बंद करें'}};
  var store = function (k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) {} };
  var lang = store('cbsm_tour_lang') || ((navigator.language || '').toLowerCase().indexOf('hi') === 0 ? 'hi' : 'en');
  var css = '' +
    '.ct-fab{position:fixed;left:16px;bottom:84px;z-index:9998;display:flex;align-items:center;gap:10px;height:50px;padding:0 18px 0 6px;border:0;border-radius:26px;cursor:pointer;' +
    'background:linear-gradient(135deg,#13254a,#0b1730);color:#fff;font:600 15px/1 Poppins,"Noto Sans Devanagari",system-ui,sans-serif;box-shadow:0 10px 30px rgba(5,12,30,.35),0 0 0 1px rgba(255,255,255,.14);transition:transform .2s}' +
    '.ct-fab:hover{transform:translateY(-2px)}.ct-fab:focus-visible{outline:3px solid #f4c430;outline-offset:3px}' +
    '.ct-fab i{position:relative;width:38px;height:38px;border-radius:50%;background:#f4c430;display:grid;place-items:center;flex:none}' +
    '.ct-fab i:before{content:"";margin-left:3px;border-style:solid;border-width:8px 0 8px 13px;border-color:transparent transparent transparent #13213f}' +
    '.ct-fab i:after{content:"";position:absolute;inset:-5px;border-radius:50%;border:2px solid rgba(244,196,48,.6);animation:ctp 2.2s ease-out infinite}' +
    '@keyframes ctp{0%{transform:scale(.85);opacity:1}100%{transform:scale(1.35);opacity:0}}' +
    '@media (prefers-reduced-motion:reduce){.ct-fab i:after{animation:none}}' +
    '.ct-fab em{font-style:normal;display:none}' +
    '@media (max-width:640px){.ct-fab{bottom:76px;left:12px;height:44px;font-size:14px;padding:0 14px 0 5px;gap:8px}.ct-fab i{width:34px;height:34px}.ct-fab b{display:none}.ct-fab em{display:inline}}' +
    '.ct-ov{position:fixed;inset:0;z-index:2147483600;background:rgba(3,8,20,.82);backdrop-filter:blur(6px);-webkit-backdrop-filter:blur(6px);display:flex;align-items:center;justify-content:center;padding:16px;opacity:0;transition:opacity .25s}' +
    '.ct-ov.on{opacity:1}' +
    '.ct-box{position:relative;width:min(1100px,100%);background:#0b1730;border-radius:18px;overflow:hidden;box-shadow:0 40px 120px rgba(0,0,0,.6),0 0 0 1px rgba(255,255,255,.12);transform:translateY(14px) scale(.98);transition:transform .3s}' +
    '.ct-ov.on .ct-box{transform:none}' +
    '.ct-hd{display:flex;align-items:center;gap:12px;padding:10px 10px 10px 18px;color:#fff;font:600 16px Poppins,"Noto Sans Devanagari",system-ui,sans-serif}' +
    '.ct-hd span{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}' +
    '@media (max-width:420px){.ct-hd span{font-size:13px}}' +
    '.ct-lg{display:flex;background:rgba(255,255,255,.08);border-radius:20px;padding:3px}' +
    '.ct-lg button{border:0;background:none;color:#c8d6f5;font:600 14px Poppins,"Noto Sans Devanagari",system-ui,sans-serif;padding:7px 14px;border-radius:16px;cursor:pointer}' +
    '.ct-lg button[aria-pressed=true]{background:#f4c430;color:#13213f}' +
    '.ct-x{width:40px;height:40px;border:0;border-radius:50%;background:rgba(255,255,255,.1);color:#fff;font-size:24px;line-height:40px;cursor:pointer;flex:none}' +
    '.ct-x:hover{background:rgba(255,255,255,.2)}.ct-x:focus-visible,.ct-lg button:focus-visible{outline:3px solid #f4c430;outline-offset:2px}' +
    '.ct-box video{display:block;width:100%;aspect-ratio:16/9;background:#000;max-height:calc(100vh - 110px)}' +
    '@media (max-width:640px){.ct-hd{font-size:14px;padding-left:12px}.ct-lg button{padding:6px 10px}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  var fab = document.createElement('button'); fab.type = 'button'; fab.className = 'ct-fab';
  fab.innerHTML = '<i aria-hidden="true"></i><b></b><em></em>'; fab.querySelector('b').textContent = T[lang].b; fab.querySelector('em').textContent = T[lang].s;
  fab.setAttribute('aria-label', T[lang].t);
  var ov, vid, last;
  function setLang(l, keepTime) {
    lang = l; store('cbsm_tour_lang', l);
    fab.querySelector('b').textContent = T[l].b; fab.querySelector('em').textContent = T[l].s; fab.setAttribute('aria-label', T[l].t);
    if (!ov) return;
    ov.querySelector('.ct-hd span').textContent = T[l].t;
    ov.querySelector('.ct-x').setAttribute('aria-label', T[l].x);
    [].forEach.call(ov.querySelectorAll('.ct-lg button'), function (b) { b.setAttribute('aria-pressed', b.dataset.l === l); });
    var playing = vid && !vid.paused;
    vid.poster = P[l]; vid.src = V[l]; vid.load();
    if (playing || keepTime) vid.play().catch(function () {});
  }
  function close() {
    if (!ov) return; vid.pause(); ov.classList.remove('on');
    setTimeout(function () { ov.style.display = 'none'; }, 250);
    document.removeEventListener('keydown', key); if (last) last.focus();
  }
  function key(e) {
    if (e.key === 'Escape') close();
    if (e.key === 'Tab') { var f = ov.querySelectorAll('button,video'); var a = f[0], z = f[f.length - 1];
      if (e.shiftKey && document.activeElement === a) { z.focus(); e.preventDefault(); } else if (!e.shiftKey && document.activeElement === z) { a.focus(); e.preventDefault(); } }
  }
  function open() {
    last = document.activeElement;
    if (!ov) {
      ov = document.createElement('div'); ov.className = 'ct-ov'; ov.setAttribute('role', 'dialog'); ov.setAttribute('aria-modal', 'true');
      ov.innerHTML = '<div class="ct-box"><div class="ct-hd"><span></span><div class="ct-lg" role="group" aria-label="Language">' +
        '<button type="button" data-l="en">English</button><button type="button" data-l="hi">हिंदी</button></div>' +
        '<button type="button" class="ct-x">&times;</button></div><video controls playsinline preload="metadata"></video></div>';
      document.body.appendChild(ov); vid = ov.querySelector('video');
      ov.addEventListener('click', function (e) { if (e.target === ov) close(); });
      ov.querySelector('.ct-x').onclick = close;
      [].forEach.call(ov.querySelectorAll('.ct-lg button'), function (b) { b.onclick = function () { if (b.dataset.l !== lang) setLang(b.dataset.l, true); }; });
      setLang(lang);
    }
    ov.style.display = 'flex'; requestAnimationFrame(function () { ov.classList.add('on'); });
    document.addEventListener('keydown', key);
    vid.currentTime = 0; vid.play().catch(function () {});
    ov.querySelector('.ct-x').focus();
    try { if (window.gtag) gtag('event', 'tour_open', {lang: lang, page: location.pathname}); } catch (e) {}
  }
  fab.onclick = open;
  if (/[?&]tour=1/.test(location.search)) setTimeout(open, 400);
  (document.body ? Promise.resolve() : new Promise(function (r) { document.addEventListener('DOMContentLoaded', r); })).then(function () { document.body.appendChild(fab); });
})();
