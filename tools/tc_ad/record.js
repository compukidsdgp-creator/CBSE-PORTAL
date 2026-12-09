// Records the Test Centre launch ad from the REAL simulator, driven live in a browser.
//   node tools/tc_ad/record.js <en|hi> <out.mp4>      (run from the repo root, with `python3 -m http.server 8765` running)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const ROOT = path.resolve(__dirname, '..', '..'), LANG = process.argv[2] || 'en', OUT = path.resolve(process.argv[3] || `tc-ad-${LANG}.mp4`);
const S = JSON.parse(fs.readFileSync(path.join(ROOT, 'ads/test-centre/script.json'), 'utf8'));
const PAPER = JSON.parse(fs.readFileSync(path.join(ROOT, 'test-centre/papers/jee-main-demo.json'), 'utf8'));
const TMP = fs.mkdtempSync('/tmp/tcad-');
const sleep = ms => new Promise(r => setTimeout(r, ms));
const T = { en: { hk: 'JEE MAIN 2027', c1: ['Solved twice', 'Every question, checked independently'], c2: ['New full papers', 'Every Wednesday & Sunday'], f: 'FREE · NO LOGIN', s: 'Take one test.<br><b>Feel the difference.</b>' },
            hi: { hk: 'JEE MAIN 2027', c1: ['दो बार हल', 'हर सवाल की अलग से जाँच'], c2: ['नया फ़ुल पेपर', 'हर बुधवार और रविवार'], f: 'बिल्कुल मुफ़्त · कोई लॉगिन नहीं', s: 'एक टेस्ट देकर देखिए।<br><b>फ़र्क़ ख़ुद महसूस होगा।</b>' } }[LANG];

function clipDur(b) {
  const src = path.join(ROOT, 'ads/test-centre/voice', LANG, b.k + '.opus');
  if (!fs.existsSync(src)) return { f: null, d: Math.max(3.2, b[LANG].split(/\s+/).length / 2.5) };       // estimate until the voice exists
  const f = path.join(TMP, b.k + '.wav'), cut = 'silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.05';
  execFileSync('ffmpeg', ['-y', '-v', 'error', '-i', src, '-af', `${cut},areverse,${cut},areverse,atempo=${LANG === 'hi' ? 1.17 : 1.06},loudnorm=I=-16:TP=-1.5:LRA=11`, '-ar', '48000', f]);
  return { f, d: parseFloat(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).toString()) };
}
function seed() {   // a test already 62 minutes in, so the scorecard looks like a real attempt
  const Q = []; PAPER.sections.forEach(s => s.questions.forEach(q => Q.push(q)));
  const open = [0, 1, 8, 9], wrong = [5, 13, 17, 21, 27], blank = [15, 23], nv = [28, 29], now = Date.now();
  const st = {}, ans = {}, spent = {}; let r = 7;
  const rnd = () => (r = (r * 16807) % 2147483647) / 2147483647;
  Q.forEach((q, i) => {
    if (open.includes(i) || nv.includes(i)) return;
    spent[q.id] = Math.round(45 + rnd() * 120);
    if (blank.includes(i)) { st[q.id] = 'na'; return; }
    if (i === 25) { st[q.id] = 'm'; return; }
    const ok = !wrong.includes(i);
    ans[q.id] = q.type === 'mcq' ? (ok ? q.answer : (q.answer + 1) % 4) : String(ok ? q.answer : q.answer + 2);
    st[q.id] = i === 12 ? 'am' : 'a';
  });
  return { startAt: now - 62 * 60000, endAt: now + 10 * 60000, cur: 0, ans, st, spent, submitted: false };
}

(async () => {
  const beats = S.beats.map(b => ({ ...b, ...clipDur(b) }));
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await ctx.addInitScript(st => { if (location.pathname.endsWith('engine.html')) { try { localStorage.setItem('tc:jee-main-demo', st); } catch (e) {} } }, JSON.stringify(seed()));
  const page = await ctx.newPage();
  await page.goto('http://127.0.0.1:8765/tools/tc_ad/stage.html');
  await page.evaluate(l => AD.lang(l), LANG);
  await page.evaluate(() => { document.getElementById('sim').src = '/test-centre/engine.html?paper=jee-main-demo'; });
  let fr; for (let i = 0; i < 50 && !(fr = page.frames().find(f => /engine\.html/.test(f.url()))); i++) await sleep(100);
  await fr.waitForSelector('#begin');
  await fr.addStyleTag({ content: '#resumeNote{display:none!important}html{scroll-behavior:smooth}' });
  await page.evaluate(() => document.fonts.ready); await sleep(500);

  const cdp = await ctx.newCDPSession(page), frames = [];
  cdp.on('Page.screencastFrame', ev => { frames.push({ t: ev.metadata.timestamp, n: frames.length }); fs.writeFile(path.join(TMP, `f${String(frames.length - 1).padStart(5, '0')}.jpg`), Buffer.from(ev.data, 'base64'), () => {}); cdp.send('Page.screencastFrameAck', { sessionId: ev.sessionId }).catch(() => {}); });
  await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 93, maxWidth: 1080, maxHeight: 1920, everyNthFrame: 1 });
  await sleep(300);
  const t0 = Date.now(); let cursor = 0.35; const starts = [];
  const until = async sec => { const w = t0 + sec * 1000 - Date.now(); if (w > 0) await sleep(w); };
  const tap = async sel => { const loc = typeof sel === 'string' ? fr.locator(sel).first() : sel; const bb = await loc.boundingBox(); if (bb) await page.evaluate(([x, y]) => AD.tap(x, y), [bb.x + bb.width / 2, bb.y + bb.height / 2]); await sleep(240); await loc.click({ force: true }); };
  const scrollTo = sel => fr.evaluate(s => { const e = document.querySelector(s); if (e) window.scrollTo({ top: e.getBoundingClientRect().top + window.scrollY - 70, behavior: 'smooth' }); }, sel);
  const numView = () => fr.evaluate(() => { const b = document.querySelector('#qBody'), n = document.querySelector('.numbox'); if (b && n) b.scrollTo({ top: n.offsetTop - b.offsetTop - 8, behavior: 'smooth' }); });
  const cap = b => page.evaluate(([a, c]) => AD.cap(a, c), LANG === 'hi' ? b.hcap : b.cap);

  for (const b of beats) {
    const st = cursor, D = b.d + 0.32, at = f => until(st + f); starts.push({ k: b.k, st, f: b.f }); cursor = st + D;
    await until(st);
    const c = LANG === 'hi' ? b.hcap : b.cap;
    if (b.k === 'hook') {
      await page.evaluate(([k, a, c2]) => AD.hook(k, a, c2), [T.hk, c[0], c[1]]);
      await at(0.05); await page.evaluate(() => AD.hookStep(1));
      await at(D * 0.28); await page.evaluate(() => AD.hookStep(2));
      await at(D * 0.52); await page.evaluate(() => AD.hookStep(3));
    } else if (b.k === 'reveal') {
      await page.evaluate(() => AD.hookOut()); await cap(b);
      await at(0.25); await page.evaluate(() => AD.phone(true));
      await at(D * 0.42); await fr.evaluate(() => window.scrollTo({ top: 520, behavior: 'smooth' }));
      await at(D * 0.62); await fr.evaluate(() => window.scrollTo({ top: document.body.scrollHeight, behavior: 'smooth' }));
      await at(D * 0.76); await tap('#agree');
      await at(D * 0.9); await tap('#begin'); await fr.waitForSelector('.qtext');
    } else if (b.k === 'buttons') {
      await cap(b);
      await at(D * 0.12); await tap(fr.locator('.opt').nth(2));
      await at(D * 0.36); await tap('#bSave');
      await at(D * 0.58); await tap(fr.locator('.opt').nth(3));
      await at(D * 0.8); await tap('#bSaveMark');
    } else if (b.k === 'keypad') {
      await cap(b);
      await at(D * 0.06); await tap(fr.locator('#tabs button').nth(1));
      await at(D * 0.16); await numView();
      await at(D * 0.26); await tap('#pad button[data-k="5"]');
      await at(D * 0.42); await tap('#bSave');
      await at(D * 0.5); await numView();
      await at(D * 0.58); await tap('#pad button[data-k="4"]');
      await at(D * 0.66); await tap('#pad button[data-k="8"]');
      await at(D * 0.76); await tap('#pad button[data-k="4"]');
      await at(D * 0.9); await tap('#bSave');
    } else if (b.k === 'palette') {
      await cap(b);
      await at(D * 0.1); await tap('#palOpen');
    } else if (b.k === 'score') {
      await cap(b);
      await at(D * 0.05); if (!(await fr.locator('#side.open').count())) await tap('#palOpen');
      await at(D * 0.14); await tap('#bSubmit');
      await at(D * 0.36); await tap('#cYes'); await fr.waitForSelector('.score');
      await at(D * 0.62); await scrollTo('#result h2');
    } else if (b.k === 'percentile') {
      await cap(b);
      await at(0.1); await scrollTo('.pct');
      await at(D * 0.5); await scrollTo('#rvs .rv');
      await at(D * 0.78); await scrollTo('#rvs .rv:nth-child(2)');
    } else if (b.k === 'trust') {
      await cap(b); await at(0.15);
      await page.evaluate(x => AD.chips(x.c1[0], x.c1[1], x.c2[0], x.c2[1]), T);
    } else if (b.k === 'cta') {
      await page.evaluate(() => { AD.chipsOut(); AD.phoneOut(); });
      await at(0.35); await page.evaluate(x => AD.end(x.f, x.s), T);
    }
  }
  await until(cursor + 1.2);
  const total = (Date.now() - t0) / 1000;
  await cdp.send('Page.stopScreencast'); await sleep(400); await browser.close();

  // frames (variable timing) → 30 fps video
  frames.sort((a, b) => a.n - b.n);
  let list = ''; const first = frames[0].t;
  frames.forEach((f, i) => { const d = (i + 1 < frames.length ? frames[i + 1].t : first + total) - f.t; list += `file '${path.join(TMP, `f${String(f.n).padStart(5, '0')}.jpg`)}'\nduration ${Math.max(0.001, d).toFixed(4)}\n`; });
  list += `file '${path.join(TMP, `f${String(frames[frames.length - 1].n).padStart(5, '0')}.jpg`)}'\n`;
  fs.writeFileSync(path.join(TMP, 'list.txt'), list);
  const lead = first - t0 / 1000;                               // screencast clock vs our clock (first frame ≈ start)
  const args = ['-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(TMP, 'list.txt')];
  const voiced = starts.filter(s => s.f); let fc = '', mix = '';
  voiced.forEach((s, i) => { args.push('-i', s.f); fc += `[${i + 1}:a]aresample=48000,adelay=${Math.round(s.st * 1000)}:all=1,volume=1.0[v${i}];`; mix += `[v${i}]`; });
  args.push('-stream_loop', '-1', '-i', path.join(ROOT, 'formula-posts/bg_music.mp3'));
  const mi = voiced.length + 1;
  fc += `[${mi}:a]aresample=48000,volume=${voiced.length ? 0.07 : 0.25},afade=t=in:d=0.6,afade=t=out:st=${(total - 1.2).toFixed(2)}:d=1.2[m];${mix}[m]amix=inputs=${voiced.length + 1}:normalize=0:duration=longest,alimiter=limit=0.95[a]`;
  args.push('-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-vf', 'fps=30,scale=1080:1920,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19',
            '-c:a', 'aac', '-b:a', '160k', '-t', total.toFixed(2), '-movflags', '+faststart', OUT);
  execFileSync('ffmpeg', args, { stdio: 'inherit' });
  console.log(JSON.stringify({ out: OUT, seconds: +total.toFixed(1), frames: frames.length, fps: +(frames.length / total).toFixed(1), voiced: voiced.length, lead: +lead.toFixed(2), beats: starts.map(s => [s.k, +s.st.toFixed(2)]) }));
  fs.rmSync(TMP, { recursive: true, force: true });
})().catch(e => { console.error(e); process.exit(1); });
