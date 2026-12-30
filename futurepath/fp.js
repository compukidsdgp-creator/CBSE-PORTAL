/* CBSEMock FuturePath — guided career check, analyser and PDF report. Everything runs in the browser; answers stay on the device. */
(() => {
"use strict";
const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];
const H = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"}[c]));
const ev = (n, p) => { try { gtag("event", n, p || {}); } catch (e) {} };
let VIEW_ONLY = false;   // shared or sample report: never overwrite the visitor's own saved answers
const store = {get(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } },
               set(k, v) { if (VIEW_ONLY) return; try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }};
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
const sleep = ms => new Promise(r => setTimeout(r, reduce ? Math.min(ms, 60) : ms));
const toast = m => { const t = $("#toast"); t.textContent = m; t.classList.add("on"); clearTimeout(t._h); t._h = setTimeout(() => t.classList.remove("on"), 2600); };

let D = null;
const KEY = "cbsm_futurepath";
const fresh = () => ({v: 1, mode: "student", about: {name: "", cls: "", stream: "", marks: ""}, act: Array(20).fill(0), subj: {},
                      style: {hands: 50, people: 50, structure: 50}, values: [], plan: {zones: [], home: "", relocate: "yes", budget: "", type: "any"}, step: 0,
                      short: [], cmp: [], steps: {}, tab: "dash"});
let S = fresh();

async function load() {
  const names = ["taxonomy", "streams", "courses", "exams", "careers", "engine", "cities", "routes", "serve/index"];
  const got = await Promise.all(names.map(n => fetch(`data/${n}.json`, {cache: "no-cache"}).then(r => r.json())));
  D = Object.fromEntries(names.map((n, i) => [n.replace("serve/", ""), got[i]]));
  D.course = Object.fromEntries(D.courses.map(c => [c.id, c]));
  D.exam = Object.fromEntries(D.exams.map(e => [e.id, e]));
  D.stream = Object.fromEntries(D.streams.map(s => [s.id, s]));
  D.theme = Object.fromEntries(D.taxonomy.themes.map(t => [t.id, t]));
  D.zoneOf = {}; for (const [z, st] of Object.entries(D.taxonomy.zones)) st.forEach(s => D.zoneOf[s] = z);
  D.cityList = D.cities.cities.map(([n, s, lat, lon]) => ({n, s: D.cities.states[s], lat, lon, key: n.toLowerCase()}));
  const X = D.index, F = Object.fromEntries(X.f.map((k, i) => [k, i]));
  D.live = X.r.map(r => ({id: r[F.id], short: r[F.short], geo: {lat: r[F.lat], lon: r[F.lon]}, state: X.states[r[F.state]], zone: D.zoneOf[X.states[r[F.state]]],
    type: X.types[r[F.type]], courses: new Set(r[F.courses].map(i => X.courses[i])), nirfRank: r[F.nirf], programmes: [], nirf: [], fees: [], name: r[F.short]}));
  D.byId = Object.fromEntries(D.live.map(c => [c.id, c])); D.shard = {}; D.det = {};
  D.notices = await fetch("data/serve/notices.json", {cache: "no-cache"}).then(r => r.ok ? r.json() : {}).catch(() => ({}));
}

/* course shards: full college rows for one course family, fetched only when a result needs them */
async function ensureShards(courseIds) {
  const need = [...new Set(courseIds)].filter(id => !D.shard[id] && D.live.some(c => c.courses.has(id)));
  await Promise.all(need.map(id => fetch(`data/serve/course/${id}.json`, {cache: "no-cache"}).then(r => r.ok ? r.json() : null).catch(() => null).then(s => {
    D.shard[id] = true; if (!s) return;
    const F = Object.fromEntries(s.f.map((k, i) => [k, i]));
    for (const r of s.r) { const c = D.byId[r[F.id]]; if (!c) continue;
      Object.assign(c, {name: r[F.name], city: r[F.city], official_url: r[F.official_url], checked: r[F.checked]});
      if (r[F.nirf] && !c.nirf.length) c.nirf = [{category: r[F.nirf][0], rank: r[F.nirf][1]}];
      r[F.programmes].forEach(([name, url, exams]) => c.programmes.push({course: id, name, url, exams}));
      if (r[F.fee]) c.fees.push({course: id, annual_inr: r[F.fee][0], what: r[F.fee][1], confirmed: true}); }
  })));
}
async function showResults(animate) {
  const top = scoreCareers().slice(0, 6);
  await ensureShards(top.flatMap(r => r.k.courses));
  results(animate);
}

/* theme icons and colours */
const TICON = {tech: "M12 8.5a3.5 3.5 0 1 0 0 7 3.5 3.5 0 0 0 0-7zM12 2.5v3M12 18.5v3M2.5 12h3M18.5 12h3M5.3 5.3l2.1 2.1M16.6 16.6l2.1 2.1M5.3 18.7l2.1-2.1M16.6 7.4l2.1-2.1",
  digital: "M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16", science: "M9 3h6M10 3v6l-6 10a1.5 1.5 0 0 0 1.3 2h13.4a1.5 1.5 0 0 0 1.3-2l-6-10V3M6.5 15h11",
  health: "M20.8 6.6a5 5 0 0 0-8.8-2 5 5 0 0 0-8.8 2c-.9 4 3 7.6 8.8 12.4 5.8-4.8 9.7-8.4 8.8-12.4zM5 11.5h3.5l1.5-2.5 3 5 1.5-2.5H19", nature: "M5 21c0-9 6-15 16-16-1 10-7 16-16 16zM5 21l8-8",
  create: "M12 3a9 9 0 1 0 0 18c1.4 0 2-.9 2-2 0-1.4.9-2 2.3-2H19a2 2 0 0 0 2-2 9 9 0 0 0-9-12zM7.5 11.5h.01M10 7.5h.01M14.5 7.5h.01", words: "M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5zM4 20.5V5.5M8.5 7.5h7M8.5 11h7",
  business: "M3 21h18M6.5 17v-5M11.5 17V8M16.5 17v-3M20 17V5", lead: "M5 21V3.5M5 4h11l-2.2 4L16 12H5", people: "M9 11a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM3 20a6 6 0 0 1 12 0M16 5a3 3 0 0 1 0 6M21 20a6 6 0 0 0-4-5.6"};
const TCOL = {tech: "#22325a", digital: "#0f8b8d", science: "#6a4c93", health: "#d1495b", nature: "#4c8c4a", create: "#e07a1f", words: "#8a5a44", business: "#1d6fa5", lead: "#b08900", people: "#c0577d"};
const SS = {pcm: "PCM", pcm_cs: "PCM", pcb: "PCB", pcmb: "PCMB", com_m: "Commerce with Maths", com: "Commerce", hum: "Humanities", hum_m: "Humanities"};
const streamTxt = ids => ids.length >= 7 ? "Any stream" : [...new Set(ids.map(s => SS[s]))].filter((x, i, a) => !(x === "PCMB" && a.length > 1)).slice(0, 2).join(" or ") || "Any stream";
const topTheme = k => Object.entries(k.themes).sort((a, b) => b[1] - a[1])[0][0];
const icon = (t, size = 22) => `<svg viewBox="0 0 24 24" width="${size}" height="${size}" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="${TICON[t]}"/></svg>`;
const itile = (t, size = 44) => `<span class="itile" style="--tc:${TCOL[t]};width:${size}px;height:${size}px">${icon(t, Math.round(size * .5))}</span>`;
function careerChips(k) {
  const main = D.course[k.courses[0]], ss = bestStreamsFor(k), ex = (main.exams || []).map(e => D.exam[e]).filter(Boolean)[0];
  const n = D.live.filter(c => k.courses.some(x => c.courses.has(x))).length;
  const stream = streamTxt(ss);
  return `<span class="chips2"><span>${H(stream)}</span>${ex ? `<span>${H(ex.name)}</span>` : ""}<span>${n ? `${n} college${n === 1 ? "" : "s"} verified` : "Colleges being added"}</span></span>`;
}

/* ---------------- engine ---------------- */
const SUBJ_THEME = {maths: ["digital", "tech", "business"], physics: ["tech", "science"], chem: ["science", "health"], bio: ["health", "science", "nature"],
  cs: ["digital"], english: ["words"], social: ["words", "lead"], eco: ["business"], accounts: ["business"], art: ["create"], lang: ["words", "create"], pe: ["people", "health"]};
const hasCls12 = () => ["11", "12", "gap"].includes(S.about.cls);
const sv = id => S.subj[id] === undefined ? .5 : [0, .6, 1][S.subj[id]];

function themeScores() {
  const t = {}; D.taxonomy.themes.forEach(x => t[x.id] = []);
  D.taxonomy.activities.forEach((a, i) => S.act[i] && t[a.theme].push((S.act[i] - 1) / 4));
  const out = {};
  for (const k in t) out[k] = t[k].length ? t[k].reduce((a, b) => a + b, 0) / t[k].length : 0;
  for (const [s, ths] of Object.entries(SUBJ_THEME)) if (S.subj[s] === 2) ths.forEach(k => out[k] = Math.min(1, out[k] + .12));
  return out;
}
function courseOpen(c, streamId) {
  if (!streamId) return true;
  const have = new Set(D.stream[streamId].subjects);
  if (!c.needs.every(n => have.has(n) || n === "english")) return false;
  return !c.alt_needs.length || c.alt_needs.some(set => set.every(n => have.has(n)));
}
function bestStreamsFor(career) {
  const main = D.course[career.courses[0]];
  return D.streams.filter(s => courseOpen(main, s.id)).map(s => s.id);
}
function scoreCareers() {
  const W = D.engine.career_weights, th = themeScores();
  const stream = hasCls12() ? S.about.stream : "";
  return D.careers.map(k => {
    const tw = Object.entries(k.themes), wsum = tw.reduce((a, [, w]) => a + w, 0);
    const interest = tw.reduce((a, [t, w]) => a + w * th[t], 0) / wsum;
    const subj = k.subjects.reduce((a, s) => a + sv(s), 0) / k.subjects.length;
    const opens = k.courses.map(id => courseOpen(D.course[id], stream));
    const openShare = stream ? (opens[0] ? .6 : 0) + .4 * opens.filter(Boolean).length / opens.length : 1;
    const academic = stream ? (openShare === 0 ? .1 : .45 * subj + .55 * openShare) : subj;
    const style = 1 - ["hands", "people", "structure"].reduce((a, x) => a + Math.abs(k.style[x] - S.style[x] / 100), 0) / 3;
    const vals = S.values.length ? k.values.filter(v => S.values.includes(v)).length / Math.min(3, S.values.length) : .5;
    const sv2 = .5 * style + .5 * Math.min(1, vals);
    const total = W.interest * interest + W.academic * academic + W.style_values * sv2;
    return {k, total, interest, academic, subj, opens, openShare, style, vals, sv2, th};
  }).sort((a, b) => b.total - a.total);
}
const bandOf = x => D.engine.bands.find(b => x >= b.min).label;
function why(r) {
  const out = [], k = r.k, th = r.th;
  const tops = Object.entries(k.themes).sort((a, b) => b[1] - a[1]).map(([t]) => t).filter(t => th[t] >= .55);
  if (tops.length) out.push(`You rated ${tops.slice(0, 2).map(t => D.theme[t].name.toLowerCase()).join(" and ")} activities highly, and this career is built on them.`);
  else out.push(`It draws on ${Object.keys(k.themes).slice(0, 2).map(t => D.theme[t].name.toLowerCase()).join(" and ")}, which you rated in the middle. Worth a closer look before deciding.`);
  const loved = k.subjects.filter(s => S.subj[s] === 2).map(s => D.taxonomy.subjects.find(x => x.id === s).name);
  const avoid = k.subjects.filter(s => S.subj[s] === 0).map(s => D.taxonomy.subjects.find(x => x.id === s).name);
  if (loved.length) out.push(`You enjoy ${loved.join(", ")}, which this path uses a lot.`);
  if (avoid.length) out.push(`It leans on ${avoid.join(", ")}, which you said you avoid. Talk to a teacher about whether that could change.`);
  if (hasCls12() && S.about.stream) {
    if (r.opens[0]) out.push(`Your stream (${D.stream[S.about.stream].name}) meets the usual subject rule for ${D.course[k.courses[0]].name}.`);
    else if (r.opens.some(Boolean)) out.push(`Your stream does not meet the usual rule for ${D.course[k.courses[0]].name}, but other routes below are open to you.`);
    else out.push(`Your current stream does not meet the usual subject rules for these courses. Check bridge options with the institute.`);
  }
  const shared = k.values.filter(v => S.values.includes(v)).map(v => D.taxonomy.values.find(x => x.id === v).name.toLowerCase());
  if (shared.length) out.push(`It fits what matters to you: ${shared.join(", ")}.`);
  if (r.style > .78) out.push("The day-to-day work style is close to how you said you like to work.");
  return out;
}
function streamAdvice(ranked) {
  return D.streams.map(s => {
    const fits = ranked.filter(r => courseOpen(D.course[r.k.courses[0]], s.id)).slice(0, 3);
    const subj = s.subjects.filter(x => x !== "english").reduce((a, x) => a + sv(x), 0) / Math.max(1, s.subjects.length - 1);
    const score = fits.length ? .65 * fits.reduce((a, r) => a + r.total, 0) / fits.length + .35 * subj : 0;
    return {s, score, fits};
  }).sort((a, b) => b.score - a.score);
}
function budgetMax() { return {low: 100000, mid: 300000, high: 600000, any: Infinity}[S.plan.budget] ?? Infinity; }
function collegesFor(k) {
  const W = D.engine.college_weights, stream = hasCls12() ? S.about.stream : "";
  const zones = S.plan.zones, rows = [];
  for (const c of D.live) {
    const progs = (c.programmes || []).filter(p => k.courses.includes(p.course));
    if (!progs.length) continue;
    const p = progs.sort((a, b) => k.courses.indexOf(a.course) - k.courses.indexOf(b.course))[0];
    if (!courseOpen(D.course[p.course], stream)) continue;
    const course = p.course === k.courses[0] ? 1 : .8;
    const inZone = !zones.length || zones.includes("any") || zones.includes(c.zone) || (S.plan.home && c.state === S.plan.home);
    const city = S.plan.city, km = city && c.geo ? distKm(city, c.geo) : null, home = S.plan.home && c.state === S.plan.home;
    if (S.plan.relocate === "no" && (km !== null ? km > 150 && !home : !inZone)) continue;
    const loc = km !== null ? (km <= 50 ? 1 : km <= 150 ? .9 : km <= 400 ? .7 : inZone ? .55 : .3) : inZone ? 1 : .4;
    const fee = (c.fees || []).find(f => f.course === p.course && f.confirmed);
    const bmax = budgetMax();
    const bud = fee ? (fee.annual_inr <= bmax ? 1 : .25) : (c.type === "government" ? .7 : .5);
    const typ = S.plan.type === "any" || S.plan.type === c.type ? 1 : .4;
    const nirf = (c.nirf || [])[0];
    const other = .7 * typ + .3 * (nirf ? 1 : 0);
    const parts = {course: W.course * course, academic: W.academic, location: W.location * loc, budget: W.budget * bud, other: W.other * other};
    const score = Object.values(parts).reduce((a, b) => a + b, 0);
    rows.push({c, p, score, parts, fee, inZone, nirf, km, career: k});
  }
  return rows.sort((a, b) => b.score - a.score || (a.nirf?.rank ?? 999) - (b.nirf?.rank ?? 999));
}
function distKm(a, b) {
  const r = Math.PI / 180, dLat = (b.lat - a.lat) * r, dLon = (b.lon - a.lon) * r;
  const h = Math.sin(dLat / 2) ** 2 + Math.cos(a.lat * r) * Math.cos(b.lat * r) * Math.sin(dLon / 2) ** 2;
  return 2 * 6371 * Math.asin(Math.sqrt(h));
}
/* colleges across the top 3 matches, one row per college (its best programme) */
function collegeSearch(top) {
  const best = new Map();
  top.slice(0, 3).forEach(r => collegesFor(r.k).forEach(x => { const o = best.get(x.c.id); if (!o || x.score > o.score) best.set(x.c.id, x); }));
  return [...best.values()].sort((a, b) => b.score - a.score || (a.nirf?.rank ?? 999) - (b.nirf?.rank ?? 999));
}
function nearYou(rows) {
  const city = S.plan.city; if (!city) return null;
  const withKm = rows.filter(x => x.km !== null).sort((a, b) => a.km - b.km);
  return {city, g50: withKm.filter(x => x.km <= 50), g150: withKm.filter(x => x.km > 50 && x.km <= 150),
          state: withKm.filter(x => x.km > 150 && x.c.state === city.s), nearest: withKm[0] || null};
}
function examsFor(k) {
  const home = S.plan.home, SE = {wbjee: "West Bengal", "mht-cet": "Maharashtra", kcet: "Karnataka"};
  const ids = [...new Set(k.courses.flatMap(id => D.course[id].exams))].filter(id => !SE[id] || !home || SE[id] === home);
  return ids.map(id => D.exam[id]).filter(Boolean);
}

/* ---------------- screens ---------------- */
const STEPS = ["About you", "What pulls you in", "What pulls you in", "Subjects", "How you work", "Your plans"];
const you = () => S.mode === "parent" ? "your child" : "you";
const You = () => S.mode === "parent" ? "Your child" : "You";
function shell(inner, step) {
  const app = $("#app");
  app.innerHTML = `<ol class="steps" aria-label="Progress">${STEPS.map((n, i) => `<li class="${i < step ? "done" : i === step ? "now" : ""}" aria-label="${H(n)}${i < step ? ", done" : ""}"></li>`).join("")}</ol>
   <div class="panel"><div class="stephead"><small>Step ${step + 1} of ${STEPS.length} · ${H(STEPS[step])}</small><button class="star" data-act="home">Save and exit</button></div>${inner}
   <p class="err" id="err" role="alert"></p>
   <div class="nav"><button class="btn btn-line" data-act="back"${step === 0 ? " hidden" : ""}>Back</button><span></span><button class="btn btn-ink" data-act="next">${step === STEPS.length - 1 ? "Analyse my answers" : "Next"}</button></div></div>`;
  scrollTo({top: app.offsetTop - 10, behavior: reduce ? "auto" : "smooth"});
}
const seg = (name, opts, cur) => `<div class="seg" data-name="${name}">${opts.map(([v, l]) => `<button type="button" data-v="${v}" aria-pressed="${cur === v}">${H(l)}</button>`).join("")}</div>`;

function stepAbout() {
  const a = S.about, P = S.mode === "parent";
  shell(`<h2>${P ? "About your child" : "About you"}</h2><p class="sub2">This decides which routes are already open and which ones need a stream choice.</p>
   <div class="q"><label for="nm">${P ? "Your child's first name" : "Your first name"} <span class="hint">(optional, only printed on the PDF)</span></label><input id="nm" type="text" maxlength="40" value="${H(a.name)}" autocomplete="off"></div>
   <div class="q"><span class="qt">Which class ${P ? "is your child" : "are you"} in?</span>${seg("cls", [["9", "Class 9"], ["10", "Class 10"], ["11", "Class 11"], ["12", "Class 12"], ["gap", "Finished Class 12"]], a.cls)}</div>
   <div class="q" id="stq"${hasCls12() ? "" : " hidden"}><span class="qt">Which stream?</span>${seg("stream", D.streams.map(s => [s.id, s.name]), a.stream)}</div>
   <div class="q"><span class="qt">How are the marks going overall?</span>${seg("marks", [["90", "90% and above"], ["75", "75 to 90%"], ["60", "60 to 75%"], ["0", "Below 60%"], ["ns", "Not sure"]], a.marks)}
    <p class="hint">Used only to word your report. FuturePath does not predict admission.</p></div>`, 0);
}
function earlyRead() {
  const th = themeScores(), n = S.act.filter(Boolean).length;
  if (n < 6) return "";
  const t = Object.entries(th).sort((a, b) => b[1] - a[1]).slice(0, 2);
  return `<div class="early"><span class="elab">Early read</span><span>${S.mode === "parent" ? "Your child leans" : "You lean"} towards ${t.map(([k]) => `<b style="color:${TCOL[k]}">${H(D.theme[k].name.toLowerCase())}</b>`).join(" and ")}.${n < 20 ? ` ${20 - n} more answers sharpen this.` : ""}</span></div>`;
}
function minsLeft() {
  const left = S.act.filter(v => !v).length * 5 + (S.step <= 3 ? 40 : 0) + (S.step <= 4 ? 35 : 0) + 40;
  return Math.max(1, Math.round(left / 60));
}
const ALAB = ["Not me", "Not really", "Maybe", "I like it", "Love it"];
function stepAct(half) {
  const from = half * 10, to = from + 10;
  let i = S.act.slice(from, to).findIndex(v => !v); i = i < 0 ? (S.cur != null && S.cur >= from && S.cur < to ? S.cur : to - 1) : from + i; S.cur = i;
  const a = D.taxonomy.activities[i], nm = S.about.name, P = S.mode === "parent";
  shell(`${half ? earlyRead() : ""}<h2>${nm && !P ? H(nm) + ", how" : "How"} much would ${you()} enjoy this?</h2><p class="sub2">Go with the first feeling. There are no right answers. <span class="kbd">Keys 1 to 5 work too.</span></p>
   <div class="acard" id="acard" style="--tc:${TCOL[a.theme]}"><div class="acount"><span>${i + 1} of 20</span><span>About ${minsLeft()} min left</span></div>
    <div class="adots" aria-hidden="true">${Array.from({length: 20}, (_, k) => `<i class="${S.act[k] ? "on" : ""}${k === i ? " now" : ""}"></i>`).join("")}</div>
    <div class="aico">${itile(a.theme, 56)}</div><p class="atext" id="a${i}">${H(a.text)}</p>
    <div class="scale big" data-act-i="${i}" role="group" aria-label="${H(a.text)}">${ALAB.map((l, v) => `<button type="button" data-v="${v + 1}" aria-pressed="${S.act[i] === v + 1}"><b>${v + 1}</b>${l}</button>`).join("")}</div>
    <div class="aprev">${i > from ? `<button class="star" data-aprev>← Previous statement</button>` : "<span></span>"}${S.act[i] && i < to - 1 ? `<button class="star" data-anext>Next statement →</button>` : ""}</div></div>`, 1 + half);
}
function stepSubj() {
  const lab = ["Avoid", "Okay", "Enjoy"];
  shell(`${earlyRead()}<h2>${S.about.name && S.mode !== "parent" ? H(S.about.name) + ", which" : "Which"} subjects ${S.mode === "parent" ? "does your child" : "do you"} enjoy?</h2><p class="sub2">Tap a subject to switch between Enjoy, Okay and Avoid. Leave the ones ${you()} ${S.mode === "parent" ? "hasn't" : "haven't"} studied.</p>
   <div class="subj">${D.taxonomy.subjects.map(s => { const v = S.subj[s.id]; return `<button type="button" data-subj="${s.id}" data-s="${v ?? ""}" aria-label="${H(s.name)}: ${v === undefined ? "not set" : lab[v]}"><span>${H(s.name)}</span><i>${v === undefined ? "Tap" : lab[v]}</i></button>`; }).join("")}</div>`, 3);
}
function stepStyle() {
  shell(`<h2>How ${you()} like${S.mode === "parent" ? "s" : ""} to work</h2><p class="sub2">Slide towards the side that sounds more like ${you()}.</p>
   ${D.taxonomy.style.map(s => `<div class="q"><div class="slider"><span>${H(s.left)}</span><input type="range" min="0" max="100" step="5" value="${S.style[s.id]}" data-style="${s.id}" aria-label="${H(s.left)} or ${H(s.right)}"><span>${H(s.right)}</span></div></div>`).join("")}
   <div class="q"><span class="qt">Pick up to 3 things that matter most in a future job</span><div class="chips" data-name="values">${D.taxonomy.values.map(v => `<button type="button" data-v="${v.id}" aria-pressed="${S.values.includes(v.id)}">${H(v.name)}</button>`).join("")}</div></div>`, 4);
}
function stepPlan() {
  const p = S.plan, Z = [["any", "Anywhere in India"], ["north", "North"], ["east", "East"], ["northeast", "North-east"], ["west", "West"], ["central", "Central"], ["south", "South"]];
  const states = Object.values(D.taxonomy.zones).flat().sort();
  shell(`<h2>Plans for college</h2><p class="sub2">These shape which colleges appear. Skip anything ${S.mode === "parent" ? "you haven't" : "you haven't"} decided.</p>
   <div class="q"><label for="cty">Home city or town</label><div class="ta"><input id="cty" type="text" autocomplete="off" placeholder="Start typing, e.g. Durgapur" value="${H(p.city ? p.city.n + ", " + p.city.s : "")}" role="combobox" aria-expanded="false" aria-controls="cty-l"><ul id="cty-l" role="listbox" hidden></ul></div>
    <p class="hint">Used to find the best colleges near home. Distances are straight-line, not travel time. Nothing is sent anywhere.</p></div>
   <div class="q"><label for="hs">Home state</label><select id="hs"><option value="">Choose a state</option>${states.map(s => `<option${p.home === s ? " selected" : ""}>${H(s)}</option>`).join("")}</select></div>
   <div class="q"><span class="qt">Where would ${you()} study?</span><div class="chips" data-name="zones">${Z.map(([v, l]) => `<button type="button" data-v="${v}" aria-pressed="${p.zones.includes(v)}">${l}</button>`).join("")}</div></div>
   <div class="q"><span class="qt">Happy to move away from home?</span>${seg("relocate", [["yes", "Yes"], ["maybe", "If the college is right"], ["no", "No, stay close"]], p.relocate)}</div>
   <div class="q"><span class="qt">Yearly budget for fees</span>${seg("budget", [["low", "Under ₹1 lakh"], ["mid", "₹1 to 3 lakh"], ["high", "₹3 to 6 lakh"], ["any", "Not a constraint"]], p.budget)}
    <p class="hint">Fees are matched only where the institute's published fee has been checked.</p></div>
   <div class="q"><span class="qt">College type</span>${seg("type", [["any", "Either"], ["government", "Government"], ["private", "Private"]], p.type)}</div>`, 5);
}
const RENDER = [stepAbout, () => stepAct(0), () => stepAct(1), stepSubj, stepStyle, stepPlan];
function go(step) { S.step = step; store.set(KEY, S); RENDER[step](); }

function validate() {
  const e = $("#err"); e.textContent = "";
  if (S.step === 0) {
    S.about.name = $("#nm").value.trim().slice(0, 40);
    if (!S.about.cls) return e.textContent = "Choose a class to go on.", false;
    if (hasCls12() && !S.about.stream) return e.textContent = "Choose a stream to go on.", false;
  }
  if (S.step === 1 || S.step === 2) {
    const from = (S.step - 1) * 10, miss = S.act.slice(from, from + 10).map((v, j) => v ? -1 : from + j).filter(x => x >= 0);
    if (miss.length) { e.textContent = `${miss.length} left to answer.`; S.cur = miss[0]; stepActAt(S.step - 1, miss[0]); return false; }
  }
  if (S.step === 3 && Object.keys(S.subj).length < 3) return e.textContent = "Mark at least 3 subjects.", false;
  if (S.step === 5) {
    const t = $("#cty").value.trim();
    if (t && !(S.plan.city && t === S.plan.city.n + ", " + S.plan.city.s)) { const m = cityMatches(t)[0]; if (m && m.key === t.split(",")[0].trim().toLowerCase()) pickCity(m); else return e.textContent = "Choose your city from the list, or the nearest bigger town.", false; }
    if (!t) S.plan.city = null;
    S.plan.home = $("#hs").value;
  }
  return true;
}

document.addEventListener("click", e => {
  const b = e.target.closest("button"); if (!b) return;
  if (b.dataset.start) { S = fresh(); S.mode = b.dataset.start; start(); ev("fp_start", {mode: S.mode}); return; }
  if (b.dataset.resume) { start(true); return; }
  const act = b.dataset.act;
  if (act === "next") { if (!validate()) return; store.set(KEY, S); S.step < 5 ? go(S.step + 1) : analyse(); return; }
  if (act === "back") { if (S.step === 0) return; if (S.step === 5) S.plan.home = $("#hs").value; go(S.step - 1); return; }
  if (act === "home") { store.set(KEY, S); document.body.classList.remove("in-app"); history.replaceState(null, "", location.pathname); hero(); scrollTo(0, 0); return; }
  const scale = b.closest("[data-act-i]");
  if (scale) { const i = +scale.dataset.actI; S.act[i] = +b.dataset.v; $$("button", scale).forEach(x => x.setAttribute("aria-pressed", x === b)); store.set(KEY, S); answerNext(i); return; }
  if (b.dataset.aprev !== undefined) { S.cur = Math.max(S.step === 2 ? 10 : 0, S.cur - 1); renderCard(); return; }
  if (b.dataset.anext !== undefined) { S.cur = Math.min((S.step === 2 ? 20 : 10) - 1, S.cur + 1); renderCard(); return; }
  if (b.dataset.subj) { const id = b.dataset.subj, v = S.subj[id], nv = v === undefined ? 2 : v === 2 ? 1 : v === 1 ? 0 : undefined;
    if (nv === undefined) delete S.subj[id]; else S.subj[id] = nv; b.dataset.s = nv ?? ""; $("i", b).textContent = nv === undefined ? "Tap" : ["Avoid", "Okay", "Enjoy"][nv]; store.set(KEY, S); return; }
  const grp = b.closest("[data-name]");
  if (grp) {
    const n = grp.dataset.name, v = b.dataset.v;
    if (n === "values") { const on = S.values.includes(v); if (!on && S.values.length >= 3) { toast("Pick up to 3. Tap one to remove it."); return; }
      S.values = on ? S.values.filter(x => x !== v) : [...S.values, v]; b.setAttribute("aria-pressed", !on); }
    else if (n === "zones") { let z = S.plan.zones; const on = z.includes(v);
      z = v === "any" ? (on ? [] : ["any"]) : (on ? z.filter(x => x !== v) : [...z.filter(x => x !== "any"), v]); S.plan.zones = z;
      $$("button", grp).forEach(x => x.setAttribute("aria-pressed", z.includes(x.dataset.v))); }
    else { const tgt = ["cls", "stream", "marks"].includes(n) ? S.about : S.plan; tgt[n] = v; $$("button", grp).forEach(x => x.setAttribute("aria-pressed", x === b));
      if (n === "cls") { const q = $("#stq"); q.hidden = !hasCls12(); if (!hasCls12()) S.about.stream = ""; } }
    store.set(KEY, S); return;
  }
  if (b.dataset.open !== undefined) { const m = b.closest(".match"); m.classList.toggle("open"); b.setAttribute("aria-expanded", m.classList.contains("open")); return; }
  if (b.dataset.pdf !== undefined) { pdf(); return; }
  if (b.dataset.colsearch !== undefined) { if (S.tab !== "colleges") renderTab("colleges"); colAnalyse(); return; }
  if (b.dataset.tab) { renderTab(b.dataset.tab); return; }
  if (b.dataset.trkmore !== undefined) { $$(".trk tr.more").forEach(r => r.hidden = false); b.remove(); return; }
  if (b.dataset.gocareer) { renderTab("careers", b.dataset.gocareer); return; }
  if (b.dataset.prof) { openProfile(b.dataset.prof); return; }
  if (b.dataset.close !== undefined) { $("#cprof").close(); return; }
  if (b.dataset.save) { toggle("short", b.dataset.save); refreshPills(b.dataset.save); if (S.tab === "dash" && !b.closest("dialog")) renderTab("dash"); toast(S.short.includes(b.dataset.save) ? "Saved to your shortlist." : "Removed from your shortlist."); return; }
  if (b.dataset.cmp) { if (toggle("cmp", b.dataset.cmp, 4)) { refreshPills(b.dataset.cmp); if (S.tab === "compare") renderCompare(); else toast(S.cmp.includes(b.dataset.cmp) ? `Added to compare (${S.cmp.length} of 4).` : "Removed from compare."); } return; }
  if (b.dataset.gocity !== undefined) { go(5); setTimeout(() => $("#cty")?.focus(), 300); return; }
  if (b.dataset.share !== undefined) { share(); return; }
  if (b.dataset.retake !== undefined && VIEW_ONLY) { location.href = "./"; return; }
  if (b.dataset.retake !== undefined) { const m = S.mode; S = fresh(); S.mode = m; go(0); return; }
  if (b.dataset.more) { const box = $("#cl-" + b.dataset.more); box.querySelectorAll("[hidden]").forEach(x => x.hidden = false); b.remove(); return; }
});
function cityMatches(t) {
  const q = t.split(",")[0].trim().toLowerCase(); if (q.length < 2) return [];
  const starts = [], has = [];
  for (const c of D.cityList) { if (c.key.startsWith(q)) starts.push(c); else if (q.length > 3 && c.key.includes(q)) has.push(c); if (starts.length >= 8) break; }
  return [...starts, ...has].slice(0, 8);
}
function pickCity(c) {
  S.plan.city = {n: c.n, s: c.s, lat: c.lat, lon: c.lon}; S.plan.home = c.s;
  const i = $("#cty"); if (i) { i.value = c.n + ", " + c.s; $("#hs").value = c.s; closeCity(); }
  store.set(KEY, S);
}
function closeCity() { const l = $("#cty-l"); if (l) { l.hidden = true; $("#cty").setAttribute("aria-expanded", "false"); } }
document.addEventListener("input", e => {
  if (e.target.id === "cty") { const l = $("#cty-l"), m = cityMatches(e.target.value); S.plan.city = null;
    l.innerHTML = m.map((c, i) => `<li role="option" data-ci="${D.cityList.indexOf(c)}" id="co${i}">${H(c.n)}<small>${H(c.s)}</small></li>`).join("");
    l.hidden = !m.length; e.target.setAttribute("aria-expanded", String(!!m.length)); return; }
});
document.addEventListener("mousedown", e => { const li = e.target.closest("[data-ci]"); if (li) { e.preventDefault(); pickCity(D.cityList[+li.dataset.ci]); } else if (!e.target.closest(".ta")) closeCity(); });
document.addEventListener("keydown", e => {
  if (e.target.id !== "cty") return; const l = $("#cty-l"); if (l.hidden) return;
  const items = $$("li", l), cur = items.findIndex(x => x.classList.contains("on"));
  if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); const n = (cur + (e.key === "ArrowDown" ? 1 : -1) + items.length) % items.length; items.forEach((x, i) => x.classList.toggle("on", i === n)); e.target.setAttribute("aria-activedescendant", items[n].id); }
  else if (e.key === "Enter" && cur >= 0) { e.preventDefault(); pickCity(D.cityList[+items[cur].dataset.ci]); }
  else if (e.key === "Escape") closeCity();
});
document.addEventListener("change", e => {
  if (e.target.id === "cmp-add" && e.target.value) { toggle("cmp", e.target.value, 4); renderCompare(); }
  if (e.target.dataset.step) { S.steps[e.target.dataset.step] = e.target.checked; store.set(KEY, S); }
});
document.addEventListener("input", e => { if (e.target.dataset.style) { S.style[e.target.dataset.style] = +e.target.value; store.set(KEY, S); } });

function renderCard() {
  const half = S.step - 1, from = half * 10;
  const keep = S.act.slice(); const cur = S.cur;
  // render the chosen statement: temporarily treat it as the first unanswered one
  const card = $("#acard"); if (card) card.classList.add("out");
  setTimeout(() => { const saved = S.act.slice(from, from + 10);
    const firstGap = saved.findIndex(v => !v);
    if (firstGap >= 0 && from + firstGap < cur) { S.cur = from + firstGap; }
    const i = S.cur, a = D.taxonomy.activities[i];
    stepActAt(half, i); }, reduce ? 0 : 140);
}
function stepActAt(half, i) {
  const from = half * 10, to = from + 10, a = D.taxonomy.activities[i], nm = S.about.name, P = S.mode === "parent";
  const app = $("#acard"); if (!app) return stepAct(half);
  app.style.setProperty("--tc", TCOL[a.theme]);
  app.innerHTML = `<div class="acount"><span>${i + 1} of 20</span><span>About ${minsLeft()} min left</span></div>
    <div class="adots" aria-hidden="true">${Array.from({length: 20}, (_, k) => `<i class="${S.act[k] ? "on" : ""}${k === i ? " now" : ""}"></i>`).join("")}</div>
    <div class="aico">${itile(a.theme, 56)}</div><p class="atext" id="a${i}">${H(a.text)}</p>
    <div class="scale big" data-act-i="${i}" role="group" aria-label="${H(a.text)}">${ALAB.map((l, v) => `<button type="button" data-v="${v + 1}" aria-pressed="${S.act[i] === v + 1}"><b>${v + 1}</b>${l}</button>`).join("")}</div>
    <div class="aprev">${i > from ? `<button class="star" data-aprev>← Previous statement</button>` : "<span></span>"}${S.act[i] && i < to - 1 ? `<button class="star" data-anext>Next statement →</button>` : ""}</div>`;
  app.classList.remove("out"); app.classList.add("in"); setTimeout(() => app.classList.remove("in"), 260);
  $("#err").textContent = "";
}
function answerNext(i) {
  const to = (S.step === 2 ? 20 : 10);
  const next = S.act.findIndex((v, k) => !v && k > i && k < to);
  setTimeout(() => {
    if (next >= 0) { S.cur = next; stepActAt(S.step - 1, next); }
    else if (S.act.slice(to - 10, to).every(Boolean)) { store.set(KEY, S); go(S.step + 1); }
    else { const gap = S.act.findIndex((v, k) => !v && k >= to - 10 && k < to); S.cur = gap; stepActAt(S.step - 1, gap); }
  }, reduce ? 60 : 260);
}
document.addEventListener("keydown", e => {
  if (!["1", "2", "3", "4", "5"].includes(e.key) || !$("#acard") || /INPUT|SELECT|TEXTAREA/.test(document.activeElement?.tagName || "")) return;
  const btn = $(`#acard [data-v="${e.key}"]`); if (btn) { e.preventDefault(); btn.click(); }
});
function start(resume) {
  document.body.classList.add("in-app");
  if (resume && S.done) return showResults(false);
  go(resume ? S.step : 0);
}

/* ---------------- radar ---------------- */
function radarPts(vals, cx, cy, R) {
  const n = vals.length;
  return vals.map((v, i) => { const a = -Math.PI / 2 + i * 2 * Math.PI / n; return [cx + Math.cos(a) * R * (.08 + .92 * v), cy + Math.sin(a) * R * (.08 + .92 * v)]; });
}
function radarSVG(th, size = 360, labels = true) {
  const ids = D.taxonomy.themes.map(t => t.id), c = size / 2, R = size * .34, n = ids.length;
  let g = "";
  [.25, .5, .75, 1].forEach(f => g += `<polygon points="${radarPts(ids.map(() => f), c, c, R).map(p => p.join(",")).join(" ")}" fill="none" stroke="#dbe2ec"/>`);
  ids.forEach((id, i) => { const a = -Math.PI / 2 + i * 2 * Math.PI / n, x = c + Math.cos(a) * R, y = c + Math.sin(a) * R; g += `<line x1="${c}" y1="${c}" x2="${x}" y2="${y}" stroke="#dbe2ec"/>`;
    if (labels) { const lx = c + Math.cos(a) * (R + 16), ly = c + Math.sin(a) * (R + 16); const anchor = Math.abs(Math.cos(a)) < .3 ? "middle" : Math.cos(a) > 0 ? "start" : "end";
      g += `<text x="${lx.toFixed(1)}" y="${(ly + 4).toFixed(1)}" text-anchor="${anchor}" font-size="11" fill="#5c6b80">${H(D.theme[id].name)}</text>`; } });
  const pts = radarPts(ids.map(id => th[id]), c, c, R).map(p => p.map(v => v.toFixed(1)).join(",")).join(" ");
  return `<svg class="radar" viewBox="-90 0 ${size + 180} ${size}" role="img" aria-label="Interest profile">${g}<polygon points="${pts}" fill="rgba(15,139,141,.22)" stroke="#0f8b8d" stroke-width="2.5" stroke-linejoin="round"/></svg>`;
}

/* ---------------- analyser ---------------- */
async function analyse() {
  S.done = true; S.colDone = false; store.set(KEY, S); ev("fp_complete", {mode: S.mode, cls: S.about.cls});
  const ranked = scoreCareers(), th = ranked[0].th, ids = D.taxonomy.themes.map(t => t.id);
  const nCourses = D.courses.length, nCol = D.live.length;
  const lines = [`Reading ${S.act.filter(Boolean).length} activity answers`, `Weighing ${Object.keys(S.subj).length} subjects and ${S.values.length || "no"} priorities`,
    `Checking subject rules for ${nCourses} courses`, `Matching ${D.careers.length} career families`, nCol ? `Finding verified colleges among ${nCol} records` : "Looking for verified colleges"];
  document.body.classList.add("in-app");
  const c = 200, R = 120;
  $("#app").innerHTML = `<div class="analyse"><div><h2>The CBSEMock analyser is reading ${S.mode === "parent" ? "the answers" : "your answers"}</h2>
    <ul class="ticks">${lines.map(l => `<li>${H(l)}</li>`).join("")}</ul><div class="bar"><i id="pb"></i></div></div>
    <svg viewBox="0 0 400 400" aria-hidden="true"><g id="web"></g><polygon id="poly" fill="rgba(240,162,2,.25)" stroke="#f0a202" stroke-width="2.5" stroke-linejoin="round"/>
    <g id="orbit" style="transform-origin:200px 200px"></g><circle cx="200" cy="200" r="7" fill="#f0a202"/></svg></div>`;
  scrollTo({top: $("#app").offsetTop - 10, behavior: reduce ? "auto" : "smooth"});
  const web = $("#web"); let w = "";
  [.5, 1].forEach(f => w += `<polygon points="${radarPts(ids.map(() => f), c, c, R).map(p => p.join(",")).join(" ")}" fill="none" stroke="#2b3c66"/>`);
  web.innerHTML = w;
  const orbit = $("#orbit"), top = new Set(ranked.slice(0, 6).map(r => r.k.id));
  orbit.innerHTML = D.careers.map((k, i) => { const a = i / D.careers.length * Math.PI * 2; return `<circle data-k="${k.id}" cx="${(c + Math.cos(a) * 178).toFixed(1)}" cy="${(c + Math.sin(a) * 178).toFixed(1)}" r="4.5" fill="#46598a" style="transition:all .9s cubic-bezier(.2,.8,.2,1)"/>`; }).join("");
  let spin = 0, alive = true; const rot = () => { if (!alive) return; spin += .15; orbit.style.transform = `rotate(${spin}deg)`; requestAnimationFrame(rot); }; if (!reduce) rot();
  const poly = $("#poly"), lis = $$(".ticks li"), pb = $("#pb");
  const grow = (dur) => new Promise(res => { const t0 = performance.now(); const f = t => { const p = Math.min(1, (t - t0) / (reduce ? 1 : dur)), e = 1 - Math.pow(1 - p, 3);
      poly.setAttribute("points", radarPts(ids.map(id => th[id] * e), c, c, R).map(q => q.join(",")).join(" ")); p < 1 ? requestAnimationFrame(f) : res(); }; requestAnimationFrame(f); });
  for (let i = 0; i < lis.length; i++) {
    lis[i].className = "on"; pb.style.width = ((i + .5) / lis.length * 100) + "%";
    if (i === 0) await grow(1100); else await sleep(i === 3 ? 1100 : 750);
    if (i === 3) { $$("circle[data-k]", orbit).forEach((d, j) => { if (top.has(d.dataset.k)) { const r = [...top].indexOf(d.dataset.k), a = r / 6 * Math.PI * 2;
        d.setAttribute("cx", (c + Math.cos(a) * 58).toFixed(1)); d.setAttribute("cy", (c + Math.sin(a) * 58).toFixed(1)); d.setAttribute("r", 9); d.setAttribute("fill", "#f0a202"); }
      else d.setAttribute("opacity", .25); }); await sleep(900); }
    lis[i].className = "ok";
  }
  pb.style.width = "100%"; await sleep(450); alive = false;
  await showResults(true);
}

/* ---------------- results: tabbed dashboard ---------------- */
let LAST = null;
const TABS = [["dash", "Dashboard"], ["careers", "Careers"], ["colleges", "Colleges"], ["compare", "Compare"], ["plan", "Action plan"]];
function results(animate) {
  const ranked = scoreCareers(), th = ranked[0].th, top = ranked.slice(0, 6);
  LAST = {ranked, top, th};
  if (!VIEW_ONLY) try { localStorage.setItem("cbsm_fp_summary", JSON.stringify({top: top.slice(0, 3).map(r => ({id: r.k.id, name: r.k.name, fit: Math.round(r.total * 100)})), d: new Date().toISOString().slice(0, 10)})); } catch (e) {}
  const name = S.about.name, P = S.mode === "parent";
  if (!TABS.some(t => t[0] === S.tab)) S.tab = "dash";
  $("#app").innerHTML = `<div class="dhead"><div><h2>${name ? `Welcome, ${H(name)}` : P ? "Your child's FuturePath" : "Your FuturePath"}</h2>
      <p class="sub2" style="margin:0">${P ? "Here is where the answers point. Explore the careers and colleges together." : "Here is where your answers point. Explore, save colleges, compare and plan."}</p></div>
     <div class="actions"><button class="btn btn-gold" data-pdf>Download report</button><button class="btn btn-line" data-share>${P ? "Copy link" : "Share with a parent"}</button><button class="btn btn-line" data-retake>Retake</button></div></div>
   <nav class="tabs" role="tablist" aria-label="FuturePath sections">${TABS.map(([id, l]) => `<button role="tab" id="tab-${id}" data-tab="${id}" aria-selected="${S.tab === id}" aria-controls="tabbody">${l}</button>`).join("")}</nav>
   <div id="tabbody" role="tabpanel"></div>
   <p class="note">FuturePath is guidance, not an aptitude test, and never a prediction of admission. Subject rules shown are the usual ones; exact minimum marks, dates and fees change every year, so confirm on the official site linked beside each exam and college. Colleges appear only after their official website has been checked; more are added every day.</p>
   <dialog id="cprof" aria-labelledby="cprof-h"><div id="cprof-b"></div></dialog>`;
  renderTab(S.tab);
  if (animate) scrollTo({top: $("#app").offsetTop - 10, behavior: reduce ? "auto" : "smooth"});
}
function renderTab(t, focusCareer) {
  S.tab = t; store.set(KEY, S);
  $$(".tabs [role=tab]").forEach(b => b.setAttribute("aria-selected", b.dataset.tab === t));
  const body = $("#tabbody"); body.setAttribute("aria-labelledby", "tab-" + t);
  body.innerHTML = {dash: dashHTML, careers: careersHTML, colleges: collegesHTML, compare: () => `<div id="cmp">Loading…</div>`, plan: planHTML}[t]();
  requestAnimationFrame(() => { $$(".meter i, .sbar2 i").forEach(m => m.style.width = m.dataset.w + "%"); $$(".ringarc").forEach(r => r.style.strokeDashoffset = r.dataset.off); });
  if (t === "colleges" && S.colDone) drawFinalMap();
  if (t === "compare") renderCompare();
  if (t === "careers") { const m = focusCareer ? $(`.match[data-k="${focusCareer}"]`) : $(".match");
    if (m) { m.classList.add("open"); $("button", m).setAttribute("aria-expanded", "true"); if (focusCareer) m.scrollIntoView({behavior: reduce ? "auto" : "smooth", block: "start"}); } }
}

/* dashboard */
function ring(v, label, sub) {
  const R = 54, C = 2 * Math.PI * R, off = C * (1 - v / 100);
  return `<svg class="ring" viewBox="0 0 140 140" role="img" aria-label="${H(label)} ${v} out of 100"><circle cx="70" cy="70" r="${R}" fill="none" stroke="#e6ecf3" stroke-width="12"/>
    <circle cx="70" cy="70" r="${R}" fill="none" stroke="#0f8b8d" stroke-width="12" stroke-linecap="round" stroke-dasharray="${C.toFixed(1)}" stroke-dashoffset="${C.toFixed(1)}" transform="rotate(-90 70 70)" data-off="${off.toFixed(1)}" class="ringarc"/>
    <text x="70" y="76" text-anchor="middle" class="rv">${v}</text><text x="70" y="96" text-anchor="middle" class="rs">${H(sub)}</text></svg>`;
}
const THEME_COL = ["#0f8b8d", "#f0a202", "#22325a", "#d1495b", "#7fb7be", "#b9c4d6"];
function donut(th) {
  const ent = Object.entries(th).sort((a, b) => b[1] - a[1]), top = ent.slice(0, 5), rest = ent.slice(5).reduce((a, [, v]) => a + v, 0);
  const parts = [...top, ["other", rest]], sum = parts.reduce((a, [, v]) => a + v, 0) || 1;
  let a0 = -Math.PI / 2, segs = "";
  parts.forEach(([, v], i) => { const a1 = a0 + v / sum * Math.PI * 2, large = a1 - a0 > Math.PI ? 1 : 0, r = 52, ri = 32;
    const p = (a, rr) => `${(70 + Math.cos(a) * rr).toFixed(1)} ${(70 + Math.sin(a) * rr).toFixed(1)}`;
    segs += `<path d="M${p(a0, r)} A${r} ${r} 0 ${large} 1 ${p(a1, r)} L${p(a1, ri)} A${ri} ${ri} 0 ${large} 0 ${p(a0, ri)} Z" fill="${THEME_COL[i]}"/>`; a0 = a1; });
  return `<div class="donut"><svg viewBox="0 0 140 140" aria-hidden="true">${segs}</svg><ul>${parts.map(([t, v], i) => `<li><i style="background:${THEME_COL[i]}"></i>${t === "other" ? "Other interests" : H(D.theme[t].name)}<b>${Math.round(v / sum * 100)}%</b></li>`).join("")}</ul></div>`;
}
function dashHTML() {
  const {top, th, ranked} = LAST, best = top[0], P = S.mode === "parent";
  const strengths = Object.entries(th).sort((a, b) => b[1] - a[1]).slice(0, 6);
  const seenT = new Set(), steps = actionPlan().flatMap(m => m.items.map(it => ({...it, month: m.label}))).filter(s => !seenT.has(s.text) && seenT.add(s.text)).slice(0, 5);
  const shortCards = S.short.map(id => D.byId[id]).filter(Boolean);
  const streamCard = hasCls12()
    ? `<h3>${P ? "Current stream" : "Your stream"}</h3><p style="margin:0 0 6px"><b>${H(D.stream[S.about.stream].name)}</b></p><p class="hint">${H(D.stream[S.about.stream].blurb)}</p>`
    : `<h3>Streams to consider</h3><ul class="streams">${streamAdvice(ranked).slice(0, 3).map(x => `<li><div><b>${H(x.s.name)}</b><small>Opens ${x.fits.map(r => H(r.k.name)).join(", ") || "few of your top matches"}</small></div><div class="meter"><i data-w="${Math.round(x.score * 100)}"></i></div></li>`).join("")}</ul>`;
  return `<div class="dgrid">
   <div class="card dfit"><h3>Best fit</h3>${ring(Math.round(best.total * 100), "Fit", "out of 100")}<p class="fitname"><b>${H(best.k.name)}</b><span class="tag t">${bandOf(best.total)}</span></p>
     <p class="hint">How closely this career family fits ${P ? "the" : "your"} answers. Not a measure of ability or a chance of admission.</p></div>
   <div class="card"><h3>Interest strengths</h3><p class="hint" style="margin-top:-4px">How strongly ${P ? "the activities in each area were" : "you rated the activities in each area"}</p>
     <ul class="sbars">${strengths.map(([t, v]) => `<li><span>${H(D.theme[t].name)}</span><span class="sbar2"><i data-w="${Math.round(v * 100)}"></i></span><b>${Math.round(v * 100)}%</b></li>`).join("")}</ul></div>
   <div class="card"><h3>Interest mapping</h3>${donut(th)}</div>
   <div class="card"><h3>Recommended career paths</h3><ol class="cpaths">${top.slice(0, 5).map((r, i) => `<li><button data-gocareer="${r.k.id}">${itile(topTheme(r.k), 30)}<span>${H(r.k.name)}</span><b>${Math.round(r.total * 100)}</b><span class="chev" aria-hidden="true">›</span></button></li>`).join("")}</ol></div>
   <div class="card"><h3>Next steps</h3><ul class="checks">${steps.map(s => `<li><label><input type="checkbox" data-step="${s.id}"${S.steps[s.id] ? " checked" : ""}><span>${H(s.text)}<small>${H(s.month)}</small></span></label></li>`).join("")}</ul><button class="star" data-tab="plan">See the 12-month plan</button></div>
   <div class="card">${streamCard}</div>
   <div class="card dwide"><div class="colres-h"><h3>Your college shortlist</h3>${shortCards.length >= 2 ? `<button class="star" data-tab="compare">Compare</button>` : ""}</div>
     ${shortCards.length ? `<ul class="shl">${shortCards.map(c => `<li><button class="linkish" data-prof="${c.id}">${H(c.name || c.short)}</button><small>${H(c.city || "")}${c.city ? ", " : ""}${H(c.state)}</small><button class="star" data-save="${c.id}" aria-label="Remove ${H(c.short)} from shortlist">Remove</button></li>`).join("")}</ul>`
       : `<div class="empty">Save colleges with the ☆ button in the Colleges tab, then compare up to four side by side. <button class="star" data-tab="colleges">Find colleges</button></div>`}</div>
   <div class="card dwide"><h3>Exams and admissions tracker</h3>${trackerHTML()}</div>
  </div>`;
}
function relevantRoutes() {
  const cs = new Set(LAST.top.slice(0, 3).flatMap(r => r.k.courses));
  return (D.routes || []).filter(r => r.kind !== "own" && r.courses.some(c => cs.has(c)) && (r.kind !== "counselling" || !/^(wbjeeb|wbmcc|mht|kea|tnea|jac)/.test(r.id) || stateRoute(r)));
}
function stateRoute(r) { const st = {"wbjeeb-c": "West Bengal", wbmcc: "West Bengal", "mht-cap": "Maharashtra", "kea-c": "Karnataka", tnea: "Tamil Nadu", "jac-delhi": "Delhi"}[r.id]; return !st || st === S.plan.home; }
const STATUS = {unknown: "Check the official site", "not-open": "Not open yet", open: "Open now", closed: "Closed", results: "Results out"};
const fmtDate = d => new Date(d + "T00:00:00").toLocaleDateString("en-IN", {day: "numeric", month: "short"});
function trackerHTML() {
  const ex = [...new Map(LAST.top.slice(0, 3).flatMap(r => examsFor(r.k)).map(e => [e.id, e])).values()];
  const rows = [...ex.map(e => ({id: e.id, name: e.name, body: e.body, url: e.official_url, kind: "Entrance exam", st: e.status, dates: e.dates || []})),
                ...relevantRoutes().map(r => ({id: r.id, name: r.name, body: r.body, url: r.official_url, kind: "Admission route", st: r.verified ? r.status : "unknown", dates: r.dates}))];
  const N = D.notices || {};
  return `<table class="trk"><thead><tr><th>Exam or route</th><th>Status</th><th>Official site</th></tr></thead><tbody>${rows.map((x, i) => { const n = N[x.id], d = (x.dates || []).filter(d => d.date >= new Date().toISOString().slice(0, 10)).sort((a, b) => a.date < b.date ? -1 : 1)[0];
    return `<tr${i >= 8 ? ' hidden class="more"' : ""}><td><b>${H(x.name)}</b><small>${H(x.kind)} · ${H(x.body)}</small></td><td><span class="tag${x.st === "open" ? " t" : x.st === "closed" ? " c" : ""}">${STATUS[x.st || "unknown"]}</span>${d ? `<small>${H(d.what)}: ${fmtDate(d.date)}</small>` : ""}${n && n.changed ? `<small>Site updated ${fmtDate(n.changed)}</small>` : ""}</td>
      <td><a href="${H(x.url)}" target="_blank" rel="noopener">Open</a></td></tr>`; }).join("")}</tbody></table>${rows.length > 8 ? `<button class="star" data-trkmore>Show all ${rows.length}</button>` : ""}
    <p class="hint">Status and dates are filled from the official sites as soon as they are announced. Always confirm there before applying.</p>`;
}
function careersHTML() {
  return `${LAST.top.map((r, i) => matchCard(r, i)).join("")}`;
}
function collegesHTML() {
  return `<div id="colzone">${S.colDone ? colResultsHTML() : colCTA()}</div>`;
}
function matchCard(r, i) {
  const k = r.k, stream = hasCls12() ? S.about.stream : "";
  const routes = k.courses.map((id, j) => { const c = D.course[id], ok = r.opens[j];
    const fit = !stream ? `<span class="tag">${H(streamTxt(bestStreamsFor({courses: [id]})))}</span>`
      : ok ? `<span class="tag t">Open with your stream</span>` : `<span class="tag c">Needs a different stream</span>`;
    return `<div class="route"><b>${H(c.name)}</b><span class="rn">${H(c.duration)} · ${H(c.eligibility_note)}</span><div class="tags">${fit}</div></div>`; }).join("");
  const ex = examsFor(k);
  const cols = collegesFor(k);
  const colHTML = cols.length ? `<div class="cols" id="cl-${k.id}">${cols.map((x, j) => `<div class="col"${j >= 6 ? " hidden" : ""}><b>${H(x.c.short || x.c.name)}</b><small>${H(x.c.city)}, ${H(x.c.state)} · ${x.c.type === "government" ? "Government" : x.c.type === "deemed" ? "Deemed university" : "Private"}${x.nirf ? ` · NIRF ${H(x.nirf.category)} #${x.nirf.rank}` : ""}</small><br>
       <small>${H(x.p.name)}${x.fee ? ` · fee about ₹${(x.fee.annual_inr / 100000).toFixed(1)} lakh a year` : ""}</small><br><a href="${H(x.p.url || x.c.official_url)}" target="_blank" rel="noopener">Official page</a> <small>· checked ${H(x.c.checked)}</small></div>`).join("")}</div>${cols.length > 6 ? `<button class="star" data-more="${k.id}">Show all ${cols.length} colleges</button>` : ""}`
    : `<div class="empty">Insufficient verified information for colleges here yet. FuturePath shows a college only after its official page has been checked, and new records are added every week. Meanwhile, the entrance exam pages above list participating institutes.</div>`;
  return `<div class="match" data-k="${k.id}" style="--tc:${TCOL[topTheme(k)]}"><button data-open aria-expanded="false"><span class="mico">${itile(topTheme(k), 46)}<span class="rank sm">${i + 1}</span></span><span><h3>${H(k.name)}</h3><p class="b">${H(k.blurb)}</p>${careerChips(k)}</span>
    <span class="mtr"><span class="fitband">${bandOf(r.total)}</span><span class="meter"><i data-w="${Math.round(r.total * 100)}"></i></span></span><span class="chev" aria-hidden="true">⌄</span></button>
   <div class="detail"><h4>Why this appears</h4><ul class="why">${why(r).map(w => `<li>${H(w)}</li>`).join("")}</ul>
    <h4>What the work is like</h4><p style="margin:0">${H(k.day)}</p>
    <h4>Courses that lead here</h4><div class="routes">${routes}</div>
    ${ex.length ? `<h4>Entrance exams</h4><div class="tags">${ex.map(e => `<a class="tag g" href="${H(e.official_url)}" target="_blank" rel="noopener" title="${H(e.body)}: ${H(e.for)}">${H(e.name)}</a>`).join("")}</div>` : ""}
    <h4>Colleges${S.plan.zones.length && !S.plan.zones.includes("any") ? " in the regions chosen" : ""}</h4>${colHTML}
    <h4>First steps</h4><ul class="why">${k.first_steps.map(s => `<li>${H(s)}</li>`).join("")}</ul>
    ${k.practice.length ? `<h4>Practise on CBSEMock</h4><div class="tags">${k.practice.map(p => `<a class="tag" href="${H(p.href)}">${H(p.label)}</a>`).join("")}</div>` : ""}
    <p class="hint" style="margin-top:14px"><a href="careers/${k.id}.html">Read the full ${H(k.name.toLowerCase())} guide</a></p></div></div>`;
}

/* ---------------- college search analyser ---------------- */
const MK = 17, MX = lon => 10 + (lon - 68) * MK * .92, MY = lat => 10 + (37.6 - lat) * MK, KMPX = km => km / 111 * MK;
const PART = [["course", "Course match", "#0f8b8d"], ["academic", "Subject rule", "#22325a"], ["location", "Location", "#f0a202"], ["budget", "Budget", "#7fb7be"], ["other", "Type and NIRF", "#b9c4d6"]];
const shortName = c => c.short || c.name.replace(/^Indian Institute of /, "II").replace(/^National Institute of /, "NI");
function mapBase(id) {
  const dust = D.cityList.map(c => `<circle cx="${MX(c.lon).toFixed(1)}" cy="${MY(c.lat).toFixed(1)}" r="1.1"/>`).join("");
  const cols = D.live.filter(c => c.geo).map(c => `<circle data-id="${H(c.id)}" cx="${MX(c.geo.lon).toFixed(1)}" cy="${MY(c.geo.lat).toFixed(1)}" r="4"/>`).join("");
  return `<svg class="imap" id="${id}" viewBox="0 0 484 560" aria-hidden="true"><defs><clipPath id="${id}-clip"><rect x="0" y="0" width="484" height="560" rx="16"/></clipPath><radialGradient id="${id}-sg"><stop offset="0" stop-color="#f0a202" stop-opacity=".35"/><stop offset="1" stop-color="#f0a202" stop-opacity="0"/></radialGradient></defs><g class="dust">${dust}</g><g clip-path="url(#${id}-clip)"><g class="sweep"></g></g><g class="rings"></g><g class="links"></g><g class="cols">${cols}</g><g class="me"></g><g class="labels"></g></svg>`;
}
function origin() { const c = S.plan.city; return c ? {lat: c.lat, lon: c.lon, n: c.n} : {lat: 21.15, lon: 79.09, n: ""}; }
function drawMe(svg, withRings) {
  const o = origin(), x = MX(o.lon), y = MY(o.lat);
  if (withRings && S.plan.city) $(".rings", svg).innerHTML = [50, 150, 300].map(km => `<circle cx="${x}" cy="${y}" r="${KMPX(km).toFixed(1)}"/><text x="${x}" y="${y - KMPX(km) - 4}" text-anchor="middle">${km} km</text>`).join("");
  $(".me", svg).innerHTML = S.plan.city ? `<circle class="pulse" cx="${x}" cy="${y}" r="7"/><circle cx="${x}" cy="${y}" r="6" fill="#fff" stroke="#f0a202" stroke-width="3"/><text x="${x + 10}" y="${y + 4}" class="mel">${H(o.n)}</text>` : "";
  return {x, y};
}
function finalist(svg, rows, top) {
  const keep = new Set(rows.map(r => r.c.id)), best = new Set(top.map(r => r.c.id));
  $$(".cols circle", svg).forEach(d => { const id = d.dataset.id; d.setAttribute("class", best.has(id) ? "top" : keep.has(id) ? "keep" : "out"); });
  const {x, y} = drawMe(svg, true);
  if (S.plan.city) $(".links", svg).innerHTML = top.map(r => `<line x1="${x}" y1="${y}" x2="${MX(r.c.geo.lon).toFixed(1)}" y2="${MY(r.c.geo.lat).toFixed(1)}"/>`).join("");
  const placed = [];
  $(".labels", svg).innerHTML = top.slice(0, 6).map((r, i) => { let lx = MX(r.c.geo.lon) + 8, ly = MY(r.c.geo.lat) + 4;
    while (placed.some(([px, py]) => Math.abs(px - lx) < 70 && Math.abs(py - ly) < 13)) ly += 14; placed.push([lx, ly]);
    return `<text x="${lx.toFixed(1)}" y="${ly.toFixed(1)}">${i + 1}. ${H(shortName(r.c))}</text>`; }).join("");
}
function colCTA() {
  const n = D.live.length;
  return `<div class="card colcta"><div><h3>Next: find your colleges</h3><p class="hint" style="margin:0">The analyser scans ${n} verified colleges across India for your top 3 matches, using your stream, budget, regions${S.plan.city ? " and distance from " + H(S.plan.city.n) : ""}.</p></div><button class="btn btn-gold" data-colsearch>Search colleges</button></div>`;
}
async function colAnalyse() {
  ev("fp_college_search", {city: S.plan.city ? "yes" : "no"});
  const {top} = LAST, rows = collegeSearch(top), best = rows.slice(0, 10);
  const courses = new Set(top.slice(0, 3).flatMap(r => r.k.courses)), stream = hasCls12() ? S.about.stream : "";
  const A = D.live.filter(c => c.geo), B = A.filter(c => [...c.courses].some(x => courses.has(x))),
        C = B.filter(c => [...c.courses].some(x => courses.has(x) && courseOpen(D.course[x], stream))), keep = new Set(rows.map(r => r.c.id));
  const steps = [[`Plotting ${A.length} verified colleges across India`, A.length], [S.plan.city ? `Scanning outwards from ${S.plan.city.n}` : "Scanning every region", A.length],
    [`Keeping colleges that teach your top 3 matches`, B.length], [stream ? "Checking your stream against each course rule" : "Checking subject rules for each course", C.length],
    ["Applying your regions and travel choice", rows.length], ["Weighing budget, college type and NIRF rank", rows.length], [`Ranking the top ${best.length}`, best.length]];
  const z = $("#colzone");
  z.innerHTML = `<div class="colan"><div class="colside"><h2>Searching colleges</h2><div class="counter"><b id="cnt">0</b><span>colleges in the running</span></div>
     <ul class="ticks">${steps.map(s => `<li>${H(s[0])}</li>`).join("")}</ul><div class="bar"><i id="cpb"></i></div></div>${mapBase("amap")}</div>`;
  z.scrollIntoView({behavior: reduce ? "auto" : "smooth", block: "start"});
  const svg = $("#amap"), lis = $$(".ticks li", z), cnt = $("#cnt"), pb = $("#cpb");
  let shown = 0; const count = to => new Promise(res => { const from = shown, t0 = performance.now(), dur = reduce ? 1 : 600;
    const f = t => { const p = Math.min(1, (t - t0) / dur); cnt.textContent = Math.round(from + (to - from) * p); p < 1 ? requestAnimationFrame(f) : (shown = to, res()); }; requestAnimationFrame(f); });
  const fade = set => $$(".cols circle", svg).forEach(d => { if (!set.has(d.dataset.id)) d.setAttribute("class", "out"); });
  for (let i = 0; i < steps.length; i++) {
    lis[i].className = "on"; pb.style.width = ((i + .5) / steps.length * 100) + "%";
    if (i === 0) { svg.classList.add("lit"); $$(".cols circle", svg).forEach((d, j) => d.style.animationDelay = (j * 40 % 900) + "ms"); svg.classList.add("pop"); await count(A.length); await sleep(700); }
    if (i === 1) { const {x, y} = drawMe(svg, true); const sw = $(".sweep", svg);
      const Rw = 330, sg = $("#amap-sg", svg); [["gradientUnits", "userSpaceOnUse"], ["cx", x], ["cy", y], ["r", Rw]].forEach(([k, v]) => sg.setAttribute(k, v)); sw.innerHTML = `<path d="M${x} ${y} L${x + Rw} ${y} A${Rw} ${Rw} 0 0 0 ${(x + Rw * Math.cos(-.6)).toFixed(1)} ${(y + Rw * Math.sin(-.6)).toFixed(1)} Z" fill="url(#amap-sg)"/>`; 
      if (!reduce) { const t0 = performance.now(); await new Promise(res => { const f = t => { const p = (t - t0) / 1500; sw.setAttribute("transform", `rotate(${(-p * 720).toFixed(1)} ${x} ${y})`); p < 1 ? requestAnimationFrame(f) : res(); }; requestAnimationFrame(f); }); }
      sw.innerHTML = ""; }
    if (i === 2) { fade(new Set(B.map(c => c.id))); await count(B.length); await sleep(500); }
    if (i === 3) { fade(new Set(C.map(c => c.id))); await count(C.length); await sleep(500); }
    if (i === 4) { fade(keep); await count(rows.length); await sleep(500); }
    if (i === 5) { $$(".cols circle:not(.out)", svg).forEach(d => d.setAttribute("class", "keep")); await sleep(800); }
    if (i === 6) { finalist(svg, rows, best); await count(best.length); await sleep(1100); }
    lis[i].className = "ok";
  }
  pb.style.width = "100%"; await sleep(400);
  S.colDone = true; store.set(KEY, S);
  z.innerHTML = colResultsHTML(); drawFinalMap();
}
function drawFinalMap() {
  const box = $("#fmap-box"); if (!box) return;
  box.innerHTML = mapBase("fmap"); const svg = $("#fmap"); svg.classList.add("lit", "static");
  const rows = collegeSearch(LAST.top); finalist(svg, rows, rows.slice(0, 10));
}
const kmTxt = x => x.km === null ? "" : x.km < 5 ? " · in your city" : ` · about ${Math.round(x.km / 5) * 5} km away`;
const TIER = {reach: ["Reach", "Among the most competitive in India for this course"], target: ["Target", "Well ranked; admission is competitive"], alt: ["Alternative", "Good options with wider access"]};
function tierOf(x) { const r = x.nirf?.rank; return r && r <= 25 ? "reach" : r && r <= 100 ? "target" : "alt"; }
function colRow(x, i) {
  const t = tierOf(x), saved = S.short.includes(x.c.id), cmp = S.cmp.includes(x.c.id);
  return `<li class="crow"><span class="rank">${i + 1}</span><div><span class="tier ${t}" title="${H(TIER[t][1])}">${TIER[t][0]}</span><b><button class="linkish" data-prof="${x.c.id}">${H(x.c.name)}</button></b>
    <small>${H(x.c.city)}, ${H(x.c.state)}${kmTxt(x)} · ${x.c.type === "government" ? "Government" : x.c.type === "deemed" ? "Deemed university" : "Private"}${x.nirf ? ` · NIRF ${H(x.nirf.category)} #${x.nirf.rank}` : ""}</small>
    <small>${H(x.p.name)} · for ${H(x.career.name.toLowerCase())}${x.fee ? ` · fee about ₹${(x.fee.annual_inr / 100000).toFixed(1)} lakh a year` : ""}</small>
    <span class="sbar" title="Fit ${Math.round(x.score * 100)} of 100">${PART.map(([k, , col]) => `<i style="width:${(x.parts[k] * 100).toFixed(1)}%;background:${col}"></i>`).join("")}</span>
    <span class="cl"><a href="${H(x.p.url || x.c.official_url)}" target="_blank" rel="noopener">Official page</a> · checked ${H(x.c.checked)}</span>
    <span class="cact"><button class="pill" data-save="${x.c.id}" aria-pressed="${saved}">${saved ? "★ Saved" : "☆ Save"}</button><button class="pill" data-cmp="${x.c.id}" aria-pressed="${cmp}">${cmp ? "✓ In compare" : "+ Compare"}</button><button class="pill" data-prof="${x.c.id}">Full profile</button></span></div></li>`;
}
function colResultsHTML() {
  const rows = collegeSearch(LAST.top), best = rows.slice(0, 10), near = nearYou(rows);
  const legend = `<div class="legend">${PART.map(([, l, c]) => `<span><i style="background:${c}"></i>${l}</span>`).join("")}</div>`;
  const list = best.length ? `<ol class="clist">${best.map(colRow).join("")}</ol>`
    : `<div class="empty">No verified colleges match all your choices yet. Try widening the regions, or check back: new colleges are verified every day.</div>`;
  const grp = (t, arr) => arr.length ? `<h4>${t}</h4><ol class="clist mini">${arr.slice(0, 6).map(colRow).join("")}</ol>` : "";
  let nearHTML;
  if (!near) nearHTML = `<div class="empty">Add your home city to see the best colleges near you. <button class="star" data-gocity>Add my city</button></div>`;
  else { const any = near.g50.length + near.g150.length + near.state.length;
    nearHTML = any ? grp("Within 50 km", near.g50) + grp("50 to 150 km away", near.g150) + grp(`Elsewhere in ${H(near.city.s)}`, near.state)
      : `<div class="empty">No verified colleges for your top matches in ${H(near.city.s)} or within 150 km of ${H(near.city.n)} yet.${near.nearest ? ` The nearest is ${H(near.nearest.c.name)}, ${H(near.nearest.c.city)}, about ${Math.round(near.nearest.km / 5) * 5} km away.` : ""} More colleges are added every day.</div>`; }
  return `<div class="card colres"><div class="colres-h"><h3>Top colleges for you</h3><button class="star" data-colsearch>Run the search again</button></div>
    <p class="hint" style="margin-top:0">From ${D.live.length} verified colleges, ranked for your top 3 matches. The bar shows how each part of the fit adds up; it is not a chance of admission.</p>${legend}
    <p class="hint tiers"><span class="tier reach">Reach</span> ${TIER.reach[1].toLowerCase()} · <span class="tier target">Target</span> ${TIER.target[1].toLowerCase()} · <span class="tier alt">Alternative</span> ${TIER.alt[1].toLowerCase()}. Based on NIRF rank for the course, not on ${S.mode === "parent" ? "your child's" : "your"} chances.</p>
    <div class="colgrid"><div id="fmap-box" class="fmap"></div><div>${list}</div></div></div>
   <div class="card colres"><h3>${near ? `Near ${H(near.city.n)}` : "Near you"}</h3><p class="hint" style="margin-top:0">Straight-line distance from home. Travel distance will be longer.</p>${nearHTML}</div>`;
}

/* ---------------- 12-month action plan and family considerations ---------------- */
const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
function actionPlan() {
  const now = new Date(), m0 = now.getMonth(), y0 = now.getFullYear();
  const top = LAST.top, k1 = top[0].k, k2 = top[1]?.k, ex = [...new Map(top.slice(0, 3).flatMap(r => examsFor(r.k)).map(e => [e.id, e])).values()];
  const exN = ex.slice(0, 3).map(e => e.name).join(", "), pr = top.slice(0, 3).flatMap(r => r.k.practice)[0];
  const routes = relevantRoutes().slice(0, 2).map(r => r.name).join(" and ");
  let cls = S.about.cls; const out = [];
  for (let i = 0; i < 12; i++) {
    const m = (m0 + i) % 12, y = y0 + Math.floor((m0 + i) / 12), items = [];
    // the school year moves on in April
    const c = i > 0 && m === 3 && ["9", "10", "11"].includes(cls) ? {"9": "10", "10": "11", "11": "12"}[cls] : i > 0 && m === 7 && ["12", "gap"].includes(cls) ? "college" : cls; cls = c;
    const add = t => items.push({id: `${y}-${m}-${items.length}-${t.length}`, text: t});
    if (c === "9") {
      if ([3, 4, 5].includes(m)) add("Try one club, project or online course linked to " + k1.name.toLowerCase());
      if ([6, 7, 8].includes(m)) add("Keep marks steady in the subjects " + k1.name.toLowerCase() + " uses most");
      if ([9, 10].includes(m)) add("Talk to someone who works in " + (k2 || k1).name.toLowerCase() + " about their day");
      if ([11, 0, 1].includes(m)) add("Revise for school exams with CBSEMock practice papers");
      if (m === 2) add("Retake FuturePath to see how your interests have moved");
    } else if (c === "10") {
      if ([10, 11, 0].includes(m)) add("Revise for the board exams with CBSEMock mock tests" + (pr ? "" : ""));
      if ([1, 2].includes(m)) add("Board exams: keep a steady routine and practise past papers");
      if (m === 3) add("Choose your Class 11 stream: compare the streams on your dashboard with a teacher");
      if ([4, 5].includes(m)) add("After results, retake FuturePath and confirm your stream choice");
      if ([5, 6].includes(m)) add("Start Class 11 basics in the subjects your top careers need");
      if ([6, 7, 8, 9].includes(m)) add("Join a club, project or competition linked to " + k1.name.toLowerCase());
    } else if (c === "11") {
      if ([3, 4, 5].includes(m)) add("Build strong Class 11 foundations; most entrance syllabi start here");
      if ([6, 7].includes(m) && exN) add("Read the official syllabus of " + exN + " and mark the overlap with school");
      if ([8, 9, 10].includes(m)) add("Practise topic tests every week; track weak chapters");
      if ([11, 0, 1].includes(m)) add("Prepare for school exams; keep a list of colleges you like in your shortlist");
      if (m === 2) add("Plan your Class 12 timetable: board syllabus plus entrance practice");
    } else if (c === "12" || c === "gap") {
      if ([10, 11].includes(m) && exN) add("Watch the official sites of " + exN + " for registration (see the tracker)");
      if ([11, 0].includes(m)) add("Keep documents ready: Class 10 certificate, ID, photos, category certificate if any");
      if ([0, 1, 2].includes(m) && c === "12") add("Board exams: past papers and timed mock tests on CBSEMock");
      if ([0, 3, 4].includes(m) && exN) add("Entrance exams usually fall in these months: confirm your dates on the official sites");
      if (m === 3) add("Keep entrance practice going; check the tracker for admit cards and exam notices");
      if (m === 4) add("Results month: retake FuturePath and refresh your college shortlist");
      if ([5, 6, 7].includes(m)) add(`Counselling usually runs now${routes ? " (" + routes + ")" : ""}: register on time and list choices from Reach, Target and Alternative`);
      if ([6, 7].includes(m)) add("Apply for scholarships on scholarships.gov.in and your state portal");
    } else if (c === "college") {
      if ([6, 7].includes(m)) add("Join your college: hostel, fee receipts and documents in one folder");
      if ([8, 9].includes(m)) add("Find a club, internship or project in your field in the first semester");
    }
    (D.routes || []).forEach(r => (r.dates || []).forEach(d => { const dd = new Date(d.date + "T00:00:00"); if (dd.getMonth() === m && dd.getFullYear() === y && relevantRoutes().includes(r)) add(`${r.name}: ${d.what} on ${fmtDate(d.date)} (official)`); }));
    if (!items.length) add(i % 3 === 0 ? "Review your shortlist and the tracker for new official notices" : "Practise a little every week in the subjects your top careers use");
    out.push({label: `${MONTHS[m]} ${y}`.replace(/ \d{4}$/, ""), month: m, year: y, items});
  }
  return out;
}
function considerations() {
  const {top} = LAST, out = [], P = S.mode === "parent", rows = collegeSearch(top), near = nearYou(rows);
  const stream = hasCls12() ? S.about.stream : "";
  if (stream && !top[0].opens[0]) out.push(`The top match, ${top[0].k.name.toLowerCase()}, usually needs a different stream from ${D.stream[stream].name}. Talk to the school about the routes still open.`);
  if (S.plan.relocate === "no" && near && near.nearest && near.nearest.km > 150) out.push(`Staying close to home limits the choice: the nearest verified college for these matches is about ${Math.round(near.nearest.km / 5) * 5} km away. Decide together how far is acceptable.`);
  if (S.plan.budget && S.plan.budget !== "any") out.push(`Budget: only some colleges publish fees, and FuturePath shows a fee only once it is checked. Compare the published fees in the Compare tab and ask each college about scholarships and fee waivers.`);
  const ex = [...new Set(top.slice(0, 3).flatMap(r => examsFor(r.k)).map(e => e.name))];
  if (ex.length) out.push(`Entrance preparation: the top matches lead to ${ex.slice(0, 4).join(", ")}. Agree on how much time goes to entrance practice alongside school work.`);
  if (S.values.length) out.push(`${P ? "Your child" : "You"} said ${S.values.map(v => D.taxonomy.values.find(x => x.id === v).name.toLowerCase()).join(", ")} matter${S.values.length === 1 ? "s" : ""} most. Talk about what each of you means by that.`);
  out.push(P ? "Ask your child which answers they would change, and why. The student's own interest matters most." : "Share this report with a parent. Ask what they would add or worry about, and listen to each other.");
  out.push("Keep two or three options open until results are in, and confirm every rule on the official websites.");
  return out;
}
function planHTML() {
  const plan = actionPlan();
  return `<div class="grid2 plan2"><div class="card"><h3>12-month action plan</h3><p class="hint" style="margin-top:-4px">Built from ${S.mode === "parent" ? "the" : "your"} class and top matches. Tick items as they are done; ticks stay on this device.</p>
     <ol class="plan">${plan.map(m => `<li><b>${H(m.label)}</b><ul class="checks">${m.items.map(it => `<li><label><input type="checkbox" data-step="${it.id}"${S.steps[it.id] ? " checked" : ""}><span>${H(it.text)}</span></label></li>`).join("")}</ul></li>`).join("")}</ol></div>
    <div class="card"><h3>To talk about at home</h3><ul class="why">${considerations().map(c => `<li>${H(c)}</li>`).join("")}</ul></div></div>`;
}

/* ---------------- college details, profile, compare ---------------- */
async function getDet(id) {
  if (D.det[id]) return D.det[id];
  const d = await fetch(`data/serve/college/${id}.json`, {cache: "no-cache"}).then(r => r.ok ? r.json() : null).catch(() => null);
  return D.det[id] = d;
}
const NIRF_FIT = {"btech-cse": "Engineering", "btech-ai": "Engineering", "btech-core": "Engineering", "btech-biotech": "Engineering", mbbs: "Medical", bds: "Dental", ballb: "Law", barch: "Architecture", bpharm: "Pharmacy", "bsc-agri": "Agriculture", bba: "Management", ipm: "Management", bcom: "College", "ba-hum": "College", "bsc-sci": "College"};
function nirfList(d, cid) { const fit = NIRF_FIT[cid]; return [...(d.nirf || [])].sort((a, b) => (b.category === fit) - (a.category === fit) || (b.category === "Overall") - (a.category === "Overall") || a.rank - b.rank); }
const courseYears = (p, cid) => p?.years || (() => { const m = (D.course[cid]?.duration || "").match(/^(\d+(?:\.\d)?) years?/); return m ? +m[1] : null; })();
function feeInfo(d, cid) {
  const p = d.programmes.find(x => x.course === cid) || d.programmes[0], f = (d.fees || []).find(x => x.course === (p && p.course));
  const yrs = p ? courseYears(p, p.course) : null;
  return f ? {annual: f.annual_inr, what: f.what, years: yrs, total: yrs ? Math.round(f.annual_inr * Math.ceil(yrs)) : null, source: f.source} : null;
}
const lakh = n => n >= 100000 ? `₹${(n / 100000).toFixed(n >= 1000000 ? 1 : 2).replace(/\.?0+$/, "")} lakh` : `₹${n.toLocaleString("en-IN")}`;
const ACC_TXT = a => `${a.body}${a.grade ? " " + a.grade : ""}${a.note ? ` (${a.note})` : ""}`;
function routeNames(p) { return (p.routes || []).map(id => (D.routes.find(r => r.id === id) || {}).name).filter(Boolean); }
function admissionTxt(d) {
  const ao = d.admission_own;
  if (ao) return `${STATUS[ao.status] || "Check the official site"}${ao.deadline ? `, apply by ${fmtDate(ao.deadline)}` : ao.opens ? `, opens ${fmtDate(ao.opens)}` : ""}`;
  const rs = [...new Set(d.programmes.flatMap(p => p.routes || []))].map(id => D.routes.find(r => r.id === id)).filter(Boolean);
  if (!rs.length) return "See the official admission page";
  return rs.map(r => `${r.name}: ${STATUS[r.verified ? r.status : "unknown"]}${(r.dates || []).length ? ` (${r.dates.map(x => `${x.what} ${fmtDate(x.date)}`).join(", ")})` : ""}`).join("; ");
}
function applyLink(d) { const p = d.programmes.find(x => x.apply_url); return d.admission_own?.apply_url || p?.apply_url || ""; }
function placementTxt(d) { const pl = (d.placement || [])[0];
  return pl ? `${pl.programme}: ${pl.placed ?? "?"} placed of ${pl.graduates ?? "?"} graduates${pl.median_inr ? `, median salary ${lakh(pl.median_inr)} a year` : ""} (${pl.year}, as published in the NIRF data)` : ""; }
async function openProfile(id) {
  const dlg = $("#cprof"), b = $("#cprof-b"); b.innerHTML = `<p>Loading…</p>`; dlg.showModal();
  const d = await getDet(id), x = D.byId[id];
  if (!d) { b.innerHTML = `<p>Could not load this college. Try again.</p><button class="btn btn-line" data-close>Close</button>`; return; }
  const km = S.plan.city && x?.geo ? distKm(S.plan.city, x.geo) : null, nirf = nirfList(d, (collegeSearch(LAST.top).find(r => r.c.id === id) || {}).p?.course || d.programmes[0]?.course).slice(0, 3).map(n => `${n.category} #${n.rank}`).join(", ");
  const row = (k, v, miss = "Not published yet") => `<tr><th>${k}</th><td>${v || `<span class="miss">${miss}</span>`}</td></tr>`;
  const prog = d.programmes.map(p => { const f = feeInfo({...d, programmes: [p]}, p.course);
    return `<div class="route"><b>${H(p.name)}</b><span class="rn">${H(D.course[p.course]?.name || "")}${courseYears(p, p.course) ? ` · ${courseYears(p, p.course)} years` : ""}</span>
      <table class="kv">${row("Eligibility", H(p.eligibility || D.course[p.course]?.eligibility_note))}${row("Entrance exams", (p.exams || []).map(e => D.exam[e]?.name || e).join(", ") || (D.course[p.course]?.exams || []).map(e => D.exam[e]?.name).join(", "))}
      ${row("Admission route", routeNames(p).join(", "), "See the official admission page")}${row("Fees", f ? `${lakh(f.annual)} a year${f.what ? ` (${H(f.what)})` : ""}${f.total ? `; about ${lakh(f.total)} for ${Math.ceil(f.years)} years (estimate)` : ""}` : "")}</table>
      ${p.url ? `<a href="${H(p.url)}" target="_blank" rel="noopener">Programme page</a>` : ""}${p.apply_url ? ` · <a href="${H(p.apply_url)}" target="_blank" rel="noopener">Apply</a>` : ""}</div>`; }).join("");
  const saved = S.short.includes(id), cmp = S.cmp.includes(id);
  b.innerHTML = `<div class="ph"><div><h2 id="cprof-h">${H(d.name)}</h2><p class="hint" style="margin:0">${H(d.city)}, ${H(d.state)}${km !== null ? ` · about ${Math.round(km / 5) * 5} km from ${H(S.plan.city.n)}` : ""} · ${d.type === "government" ? "Government" : d.type === "deemed" ? "Deemed university" : "Private"}</p></div><button class="x" data-close aria-label="Close">×</button></div>
    <div class="cact"><button class="pill" data-save="${id}" aria-pressed="${saved}">${saved ? "★ Saved" : "☆ Save"}</button><button class="pill" data-cmp="${id}" aria-pressed="${cmp}">${cmp ? "✓ In compare" : "+ Compare"}</button>
      <a class="pill" href="${H(d.official_url)}" target="_blank" rel="noopener">Official website</a>${applyLink(d) ? `<a class="pill gold" href="${H(applyLink(d))}" target="_blank" rel="noopener">Apply</a>` : ""}</div>
    <table class="kv">${row("NIRF", nirf, "Not ranked by NIRF")}${row("Accreditation", (d.accreditation || []).map(ACC_TXT).map(H).join(", "))}
      ${row("Hostel", d.hostel ? (d.hostel.available === true ? "Available" : d.hostel.available === false ? "Not available" : "Not stated") + (d.hostel.note ? `: ${H(d.hostel.note)}` : "") : "")}
      ${row("Placements", H(placementTxt(d)))}${row("Scholarships", (d.scholarships || []).map(s => H(s.name)).join(", ") + (d.scholarships ? (d.scholarships.length ? "; " : "") + `national schemes on <a href="https://scholarships.gov.in/" target="_blank" rel="noopener">scholarships.gov.in</a>` : ""))}
      ${row("Admission status", H(admissionTxt(d)))}</table>
    <h4>Programmes</h4><div class="routes">${prog}</div>
    <p class="hint">Checked on the official website on ${H(d.checked)}. Fees, dates and rules change every year: confirm on the official site before applying.</p>`;
}
function toggle(list, id, max) {
  const i = S[list].indexOf(id);
  if (i >= 0) S[list].splice(i, 1); else { if (max && S[list].length >= max) { toast(`Compare holds ${max} colleges. Remove one first.`); return false; } S[list].push(id); }
  store.set(KEY, S); return true;
}
function refreshPills(id) {
  $$(`[data-save="${id}"].pill`).forEach(b => { const on = S.short.includes(id); b.setAttribute("aria-pressed", on); b.textContent = on ? "★ Saved" : "☆ Save"; });
  $$(`[data-cmp="${id}"]`).forEach(b => { const on = S.cmp.includes(id); b.setAttribute("aria-pressed", on); b.textContent = on ? "✓ In compare" : "+ Compare"; });
}
async function renderCompare() {
  const box = $("#cmp"); if (!box) return;
  const ids = S.cmp.slice(0, 4), dets = await Promise.all(ids.map(getDet));
  const pool = [...new Set([...S.short, ...collegeSearch(LAST.top).slice(0, 25).map(x => x.c.id)])].filter(id => !ids.includes(id) && D.byId[id]);
  const cid = id => { const x = collegeSearch(LAST.top).find(r => r.c.id === id); return x ? x.p.course : null; };
  const info = dets.map((d, i) => { if (!d) return null; const id = ids[i], c = cid(id) || d.programmes[0]?.course, p = d.programmes.find(x => x.course === c) || d.programmes[0], x = D.byId[id];
    return {id, d, c, p, f: feeInfo(d, c), km: S.plan.city && x?.geo ? distKm(S.plan.city, x.geo) : null, yrs: courseYears(p, c)}; }).filter(Boolean);
  const max = Math.max(1, ...info.map(o => (o.f && o.f.total) || 0));
  const costCell = o => { const f = o.f;
    if (!(f && f.total)) return `<div class="nofee">Fee not published yet<br><a href="${H(o.d.official_url)}" target="_blank" rel="noopener">Check the official site</a></div>`;
    const R = 46, C = 2 * Math.PI * R, n = Math.ceil(f.years);
    return `<svg class="ring sm" viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="${R}" fill="none" stroke="#e6ecf3" stroke-width="10"/><circle cx="60" cy="60" r="${R}" fill="none" stroke="#0f8b8d" stroke-width="10" stroke-linecap="round" stroke-dasharray="${C.toFixed(1)}" stroke-dashoffset="${(C * (1 - f.total / max)).toFixed(1)}" transform="rotate(-90 60 60)"/><text x="60" y="65" text-anchor="middle" class="rv sm">${lakh(f.total).replace(" lakh", " L")}</text></svg>
      <p class="cost"><b>${lakh(f.total)}</b> estimated for ${n} years<br><small>${lakh(f.annual)} a year${f.what ? `, ${H(f.what)}` : ""}</small></p>
      <div class="ybars">${Array.from({length: n}, (_, y) => `<span><small>Year ${y + 1}</small><i style="width:${((y + 1) / n * 100).toFixed(0)}%"></i><small>${lakh(f.annual * (y + 1))}</small></span>`).join("")}</div>`; };
  const hostel = d => d.hostel ? (d.hostel.available === true ? "Available" : d.hostel.available === false ? "Not available" : "Not stated") : "";
  const ROWS = [["Course", o => H(o.p?.name)], ["Duration", o => o.yrs ? `${o.yrs} years` : ""], ["Eligibility", o => H(o.p?.eligibility || D.course[o.c]?.eligibility_note)],
    ["Entrance exam", o => ((o.p?.exams?.length ? o.p.exams : D.course[o.c]?.exams) || []).map(e => D.exam[e]?.name).filter(Boolean).join(", ")],
    ["Location", o => `${H(o.d.city)}, ${H(o.d.state)}${o.km !== null ? `<br><small>about ${Math.round(o.km / 5) * 5} km away</small>` : ""}`], ["Hostel", o => hostel(o.d)],
    ["Accreditation", o => (o.d.accreditation || []).map(ACC_TXT).map(H).join(", ")], ["NIRF", o => nirfList(o.d, o.c).slice(0, 2).map(n => `${n.category} #${n.rank}`).join(", ")],
    ["Placements", o => H(placementTxt(o.d))], ["Scholarships", o => o.d.scholarships ? (o.d.scholarships.map(s => H(s.name)).join(", ") || "National schemes only") : ""],
    ["Admission and deadline", o => H(admissionTxt(o.d))],
    ["Links", o => `<a class="pill" href="${H(o.d.official_url)}" target="_blank" rel="noopener">Official website</a>${applyLink(o.d) ? ` <a class="pill gold" href="${H(applyLink(o.d))}" target="_blank" rel="noopener">Apply</a>` : ""}`]];
  const addOpts = `<option value="">Choose…</option>${S.short.filter(id => !ids.includes(id) && D.byId[id]).length ? `<optgroup label="My shortlist">${S.short.filter(id => !ids.includes(id) && D.byId[id]).map(id => `<option value="${id}">${H(D.byId[id].name)}</option>`).join("")}</optgroup>` : ""}<optgroup label="Top colleges for you">${pool.filter(id => !S.short.includes(id)).map(id => `<option value="${id}">${H(D.byId[id].name)}</option>`).join("")}</optgroup>`;
  const addCol = ids.length < 4 ? `<th class="addc" rowspan="${ROWS.length + 2}"><label for="cmp-add"><b>Add college</b></label><select id="cmp-add">${addOpts}</select><span class="plus" aria-hidden="true">+</span></th>` : "";
  const table = `<div class="cmpwrap"><table class="cmpt"><thead><tr><td></td>${info.map(o => `<th scope="col"><div class="chead"><b>${H(o.d.name)}</b><button class="x" data-cmp="${o.id}" aria-label="Remove ${H(o.d.name)} from compare">×</button></div></th>`).join("")}</tr></thead>
    <tbody><tr><th scope="row">Estimated total fees</th>${info.map(o => `<td class="costc">${costCell(o)}</td>`).join("")}</tr>
    ${ROWS.map(([k, fn]) => `<tr><th scope="row">${k}</th>${info.map(o => { const v = fn(o); return `<td>${v || `<span class="miss">Not published yet</span>`}</td>`; }).join("")}</tr>`).join("")}</tbody></table></div>`;
  box.innerHTML = `<div class="colres-h"><h3 style="margin:0">Compare colleges <span class="hint">${ids.length} of 4</span></h3>${ids.length < 4 && info.length ? `<span class="addinl"><label for="cmp-add">Add college</label> <select id="cmp-add">${addOpts}</select></span>` : ""}</div>
    <p class="hint">Estimated total = published yearly fee × course length. Rows show "Not published yet" until the official site has been checked.</p>
    ${info.length ? table : `<div class="empty">Add colleges with the + Compare button in the Colleges tab, or choose one here.</div><div class="addsolo"><label for="cmp-add"><b>Add college</b></label> <select id="cmp-add">${addOpts}</select></div>`}`;
}
/* ---------------- share ---------------- */
function enc(o) { return btoa(unescape(encodeURIComponent(JSON.stringify(o)))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, ""); }
function dec(s) { return JSON.parse(decodeURIComponent(escape(atob(s.replace(/-/g, "+").replace(/_/g, "/"))))); }
async function share() {
  const o = {...S}; delete o.step;
  const url = location.origin + location.pathname + "#p=" + enc(o);
  ev("fp_share", {mode: S.mode});
  const text = `${S.about.name ? S.about.name + "'s" : "My"} FuturePath career suggestions from CBSEMock`;
  if (navigator.share) { try { await navigator.share({title: "FuturePath", text, url}); return; } catch (e) { if (e.name === "AbortError") return; } }
  try { await navigator.clipboard.writeText(url); toast("Link copied. Paste it in WhatsApp."); } catch (e) { prompt("Copy this link", url); }
}

/* ---------------- PDF ---------------- */
function loadJsPDF() {
  if (window.jspdf) return Promise.resolve();
  return new Promise((res, rej) => { const s = document.createElement("script"); s.src = "vendor/jspdf.umd.min.js"; s.onload = res; s.onerror = rej; document.head.appendChild(s); });
}
function radarPNG(th) {
  const ids = D.taxonomy.themes.map(t => t.id), W = 1100, cv = document.createElement("canvas"); cv.width = W; cv.height = 640;
  const g = cv.getContext("2d"), c = [W / 2, 320], R = 210; g.fillStyle = "#fff"; g.fillRect(0, 0, W, 640);
  const P = vals => radarPts(vals, c[0], c[1], R);
  g.strokeStyle = "#dbe2ec"; g.lineWidth = 2;
  [.25, .5, .75, 1].forEach(f => { g.beginPath(); P(ids.map(() => f)).forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.closePath(); g.stroke(); });
  g.font = "26px Helvetica, Arial, sans-serif"; g.fillStyle = "#5c6b80";
  ids.forEach((id, i) => { const a = -Math.PI / 2 + i * 2 * Math.PI / ids.length; g.beginPath(); g.moveTo(...c); g.lineTo(c[0] + Math.cos(a) * R, c[1] + Math.sin(a) * R); g.stroke();
    const lx = c[0] + Math.cos(a) * (R + 22), ly = c[1] + Math.sin(a) * (R + 22) + 9; g.textAlign = Math.abs(Math.cos(a)) < .3 ? "center" : Math.cos(a) > 0 ? "left" : "right"; g.fillText(D.theme[id].name, lx, ly); });
  g.beginPath(); P(ids.map(id => th[id])).forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.closePath();
  g.fillStyle = "rgba(15,139,141,.22)"; g.fill(); g.strokeStyle = "#0f8b8d"; g.lineWidth = 5; g.stroke();
  return cv.toDataURL("image/png");
}
async function pdf() {
  const btn = $("[data-pdf]"); const old = btn.textContent; btn.textContent = "Preparing report…"; btn.disabled = true;
  try { await loadJsPDF(); } catch (e) { toast("Could not load the PDF tool. Check your connection and try again."); btn.textContent = old; btn.disabled = false; return; }
  ev("fp_pdf", {mode: S.mode});
  const {ranked, top, th} = LAST, P = S.mode === "parent", name = S.about.name;
  const crows = collegeSearch(top);
  const feeIds = [...new Set([...S.short, ...S.cmp, ...crows.slice(0, 8).map(x => x.c.id)])].filter(id => D.byId[id]).slice(0, 12);
  const dets = Object.fromEntries((await Promise.all(feeIds.map(async id => [id, await getDet(id)]))).filter(([, d]) => d));
  const {jsPDF} = window.jspdf, doc = new jsPDF({unit: "mm", format: "a4"}), Wp = 210, M = 16, CW = Wp - 2 * M;
  const clean = s => String(s ?? "").replace(/₹/g, "Rs ").replace(/[–—]/g, "-").replace(/[’‘]/g, "'").replace(/[“”]/g, '"').replace(/…/g, "...").replace(/·/g, "-").replace(/[^\x00-\xFF]/g, "");
  let y = 0;
  const ink = [20, 33, 61], teal = [15, 139, 141], gold = [240, 162, 2], mute = [92, 107, 128], line = [219, 226, 236], chalk = [243, 246, 250];
  const footer = () => { doc.setFont("helvetica", "normal"); doc.setFontSize(7.5); doc.setTextColor(...mute);
    doc.text(clean("CBSEMock FuturePath - guidance, not a guarantee of admission. Confirm rules, dates and fees on the official sites linked."), M, 289);
    doc.text(String(doc.getNumberOfPages()), Wp - M, 289, {align: "right"}); };
  const need = h => { if (y + h > 280) { footer(); doc.addPage(); y = 18; } };
  const font = (size, style = "normal", color = ink) => { doc.setFont("helvetica", style); doc.setFontSize(size); doc.setTextColor(...color); };
  const para = (t, size = 10, color = ink, style = "normal", indent = 0, gap = 1.5) => { font(size, style, color);
    const lines = doc.splitTextToSize(clean(t), CW - indent), lh = size * .42; need(lines.length * lh + (style === "bold" ? 9 : 0)); font(size, style, color); doc.text(lines, M + indent, y + lh * .8); y += lines.length * lh + gap; };
  const bullet = (t, indent = 4, size = 9.5) => { font(size); const lines = doc.splitTextToSize(clean(t), CW - indent - 3), lh = size * .42;
    need(lines.length * lh); font(size); doc.setFillColor(...teal); doc.circle(M + indent - 1.6, y + 2.2, .7, "F"); doc.text(lines, M + indent + 1, y + 3.2); y += lines.length * lh + .8; };
  let secN = 0;
  const head = t => { need(18); y += 4; secN++; doc.setFillColor(...gold); doc.circle(M + 3.4, y + 3.6, 3.4, "F"); font(9, "bold"); doc.text(String(secN), M + 3.4, y + 4.9, {align: "center"});
    font(13.5, "bold"); doc.text(clean(t), M + 9.5, y + 5.2); y += 10; };
  const sub = t => { need(24); font(10.5, "bold"); doc.text(clean(t), M, y + 4); y += 6; };
  const link = (label, url, size = 8.5, indent = 4) => { need(4.6); font(size, "normal", teal); doc.textWithLink(clean(label).slice(0, 110), M + indent, y + 3.3, {url}); y += 4.4; };
  // table: widths in mm, cells are strings or {t, url}
  const table = (heads, widths, rows, size = 8.5) => {
    const lh = size * .4, pad = 1.8, drawHead = () => { need(8); doc.setFillColor(...chalk); doc.rect(M, y, CW, 6.6, "F"); font(size - .3, "bold", mute);
      let x = M; heads.forEach((h, i) => { doc.text(clean(h), x + pad, y + 4.4); x += widths[i]; }); y += 6.6; };
    drawHead();
    rows.forEach(r => { const cells = r.map((c, i) => doc.splitTextToSize(clean(typeof c === "object" && c ? c.t : c), widths[i] - 2 * pad));
      const h = Math.max(...cells.map(c => c.length)) * lh + 2 * pad + 1;
      if (y + h > 280) { footer(); doc.addPage(); y = 18; drawHead(); }
      let x = M; cells.forEach((c, i) => { const cell = r[i]; font(size, i === 0 ? "bold" : "normal", cell && cell.url ? teal : ink);
        if (cell && cell.url) doc.textWithLink(c[0] || "", x + pad, y + pad + lh * .9, {url: cell.url}); else doc.text(c, x + pad, y + pad + lh * .9); x += widths[i]; });
      y += h; doc.setDrawColor(...line); doc.setLineWidth(.2); doc.line(M, y, M + CW, y); });
    y += 3; };
  const yesno = v => v === true ? "Available" : v === false ? "Not available" : "Not stated";
  const cls = {"9": "Class 9", "10": "Class 10", "11": "Class 11", "12": "Class 12", gap: "Finished Class 12"}[S.about.cls];
  const dt = new Date().toLocaleDateString("en-IN", {day: "numeric", month: "long", year: "numeric"});

  /* cover */
  doc.setFillColor(...ink); doc.rect(0, 0, Wp, 62, "F"); doc.setFillColor(...gold); doc.rect(0, 62, Wp, 1.6, "F");
  doc.setDrawColor(...gold); doc.setLineWidth(1.2); doc.lines([[30, -2], [25, -14], [40, -10]], 120, 52, [1, 1], "S");
  font(10, "normal", [159, 176, 207]); doc.text("CBSEMock FuturePath", M, 16);
  font(22, "bold", [255, 255, 255]); doc.text("Personal counselling report", M, 30);
  font(11.5, "normal", [207, 216, 234]); doc.text(clean(`${name ? "Prepared for " + name : "Prepared for the student"} - ${cls}${hasCls12() ? ", " + D.stream[S.about.stream].name : ""}`), M, 40);
  doc.text(clean(`${dt}${S.plan.city ? " - " + S.plan.city.n + ", " + S.plan.city.s : ""}`), M, 47);
  y = 74; font(11, "bold"); doc.text("What is in this report", M, y); y += 6;
  const SECT = ["Student profile", "Interest and strength analysis", hasCls12() ? "Stream check" : "Recommended academic streams", "Top five career families", "Recommended courses", "Relevant entrance examinations",
    "Reach, target and alternative colleges", "College fee comparison", "Admission notifications", "Parent and student considerations", "12-month action plan", "Official sources and disclaimers"];
  SECT.forEach((s, i) => { font(9.5, "normal", i % 2 ? ink : ink); doc.text(`${i + 1}.  ${s}`, M + (i < 6 ? 0 : 90), y + (i % 6) * 6); }); y += 40;
  para("This report is built from the answers given in FuturePath and from published records: course rules, entrance exams, NIRF rankings and each college's official website. It is guidance to talk through with a parent and a teacher, not a test of ability and not a prediction of admission.", 9.5, mute);

  /* 1 profile */
  head("Student profile");
  const zones = S.plan.zones.includes("any") || !S.plan.zones.length ? "Anywhere in India" : S.plan.zones.map(z => ({north: "North", east: "East", northeast: "North-east", west: "West", central: "Central", south: "South"}[z])).join(", ");
  table(["Detail", ""], [52, CW - 52], [["Name", name || "Not given"], ["Class", cls], ["Stream", hasCls12() ? D.stream[S.about.stream].name : "Not chosen yet"],
    ["Marks so far", {"90": "90% and above", "75": "75 to 90%", "60": "60 to 75%", "0": "Below 60%", ns: "Not sure"}[S.about.marks] || "Not given"],
    ["Home", S.plan.city ? `${S.plan.city.n}, ${S.plan.city.s}` : S.plan.home || "Not given"], ["Would study in", zones],
    ["Moving away", {yes: "Happy to move", maybe: "If the college is right", no: "Prefers to stay close"}[S.plan.relocate] || "Not given"],
    ["Yearly fee budget", {low: "Under Rs 1 lakh", mid: "Rs 1 to 3 lakh", high: "Rs 3 to 6 lakh", any: "Not a constraint"}[S.plan.budget] || "Not given"],
    ["College type", {any: "Either", government: "Government", private: "Private"}[S.plan.type]], ["Answered by", P ? "A parent" : "The student"]]);

  /* 2 interests */
  need(84); head("Interest and strength analysis");
  const img = radarPNG(th), y0 = y; doc.addImage(img, "PNG", M + CW - 92, y - 2, 96, 56);
  const st = Object.entries(th).sort((a, b) => b[1] - a[1]).slice(0, 6);
  font(9, "normal", mute); doc.text(clean(P ? "How strongly the activities in each area were rated" : "How strongly you rated the activities in each area"), M, y + 3); y += 6;
  st.forEach(([t, v]) => { font(9.5); doc.text(clean(D.theme[t].name), M, y + 3.4); doc.setFillColor(...chalk); doc.rect(M + 42, y + .8, 34, 3.2, "F"); doc.setFillColor(...teal); doc.rect(M + 42, y + .8, 34 * v, 3.2, "F");
    font(9, "bold"); doc.text(`${Math.round(v * 100)}%`, M + 80, y + 3.4); y += 6.2; });
  y = Math.max(y, y0 + 58) + 2;
  const styleTxt = D.taxonomy.style.map(s => S.style[s.id] >= 60 ? s.right : S.style[s.id] <= 40 ? s.left : null).filter(Boolean);
  if (styleTxt.length) { sub("Work style"); styleTxt.forEach(s => bullet(s)); }
  if (S.values.length) { sub("What matters most"); bullet(S.values.map(v => D.taxonomy.values.find(x => x.id === v).name).join(", ")); }
  para("These are interests, not abilities: FuturePath does not test aptitude. Strong interest plus steady practice is what usually turns into strength.", 8.5, mute);

  /* 3 streams */
  head(SECT[2]);
  if (!hasCls12()) streamAdvice(ranked).slice(0, 4).forEach((x, i) => { sub(`${i + 1}. ${x.s.name}`); para(x.s.blurb, 9.2, mute, "normal", 0, .8); para(`Opens: ${x.fits.map(r => r.k.name).join(", ") || "few of the top matches"}`, 9.2, teal, "normal", 0, 3); });
  else { para(`Current stream: ${D.stream[S.about.stream].name}.`, 10, ink, "bold");
    top.slice(0, 5).forEach(r => bullet(`${r.k.name}: ${r.opens[0] ? "the main course is open with this stream" : r.opens.some(Boolean) ? "the main course needs a different stream, but other routes are open" : "the usual subject rules need a different stream; ask the institute about bridge options"}.`)); }

  /* 4 careers */
  head("Top five career families");
  top.slice(0, 5).forEach((r, i) => { const k = r.k; need(26);
    font(12, "bold"); doc.text(clean(`${i + 1}. ${k.name}`), M, y + 4.5); font(9, "bold", teal); doc.text(clean(`${bandOf(r.total)} - fit ${Math.round(r.total * 100)} of 100`), Wp - M, y + 4.5, {align: "right"}); y += 8;
    para(k.blurb, 9.3, mute, "normal", 0, 1.2); para("Why it appears", 9.5, ink, "bold", 0, .6); why(r).forEach(w => bullet(w));
    para("What the work is like", 9.5, ink, "bold", 0, .6); para(k.day, 9.2, ink, "normal", 4, 1);
    para("First steps", 9.5, ink, "bold", 0, .6); k.first_steps.forEach(s => bullet(s)); y += 3; });

  /* 5 courses */
  head("Recommended courses");
  const cmap = new Map(); top.slice(0, 5).forEach(r => r.k.courses.forEach((id, j) => { const o = cmap.get(id) || {c: D.course[id], for: [], open: r.opens[j]}; o.for.push(r.k.name); cmap.set(id, o); }));
  table(["Course", "Length", "Usual subject rule", "Leads to"], [48, 24, 66, CW - 138], [...cmap.values()].map(o => [o.c.name + (hasCls12() ? (o.open ? " (open with your stream)" : " (needs a different stream)") : ""), o.c.duration, o.c.eligibility_note.replace(/ Exact minimum.*$/, ""), [...new Set(o.for)].join(", ")]));
  para("Exact minimum marks and subject rules differ by institute and change each year. Check the official admission notice.", 8.5, mute);

  /* 6 exams */
  head("Relevant entrance examinations");
  const exs = [...new Map(top.slice(0, 5).flatMap(r => examsFor(r.k)).map(e => [e.id, e])).values()];
  table(["Exam", "Conducted by", "Used for", "Official site"], [30, 44, 58, CW - 132], exs.map(e => [e.name, e.body, e.for, {t: e.official_url.replace(/^https:\/\/(www\.)?/, ""), url: e.official_url}]));

  /* 7 tiers */
  head("Reach, target and alternative colleges");
  para(`Reach: among the most competitive in India for the course (NIRF rank 1 to 25 in its category). Target: well ranked, admission is competitive (26 to 100). Alternative: good options with wider access. These labels describe how competitive admission usually is, not ${P ? "your child's" : "your"} chances.`, 8.8, mute);
  if (!crows.length) para("No verified colleges match all the choices yet. New colleges are verified every day; check FuturePath again soon.", 9.5, mute);
  [["reach", "Reach"], ["target", "Target"], ["alt", "Alternative"]].forEach(([t, l]) => { const g = crows.filter(x => tierOf(x) === t).slice(0, 5); if (!g.length) return;
    sub(l); table(["College", "Where", "Programme", "NIRF", "Official site"], [50, 34, 46, 22, CW - 152], g.map(x => [x.c.name, `${x.c.city}, ${x.c.state}${x.km !== null ? `, ~${Math.round(x.km / 5) * 5} km` : ""}`, x.p.name, x.nirf ? `${x.nirf.category} #${x.nirf.rank}` : "-", {t: "Open", url: x.p.url || x.c.official_url}])); });
  const near = nearYou(crows);
  if (near) { const g = [...near.g50, ...near.g150, ...near.state].slice(0, 5);
    sub(`Near ${near.city.n}`); if (g.length) table(["College", "Distance", "Programme", "Official site"], [62, 26, 60, CW - 148], g.map(x => [x.c.name, `~${Math.round(x.km / 5) * 5} km`, x.p.name, {t: "Open", url: x.p.url || x.c.official_url}]));
    else para(`No verified colleges for these matches within 150 km or in ${near.city.s} yet.${near.nearest ? ` The nearest is ${near.nearest.c.name}, about ${Math.round(near.nearest.km / 5) * 5} km away.` : ""}`, 9.3, mute); }

  /* 8 fees */
  head("College fee comparison");
  const frows = feeIds.map(id => { const d = dets[id]; if (!d) return null; const x = crows.find(r => r.c.id === id), c = x ? x.p.course : d.programmes[0]?.course, f = feeInfo(d, c), p = d.programmes.find(q => q.course === c) || d.programmes[0];
    return [d.name, p?.name || "", f ? lakh(f.annual) + " a year" : "Not published yet", f && f.total ? `about ${lakh(f.total)} for ${Math.ceil(f.years)} years` : "-", yesno(d.hostel?.available), f ? {t: "Fee source", url: f.source} : {t: "Official site", url: d.official_url}]; }).filter(Boolean);
  if (frows.length) table(["College", "Programme", "Yearly fee", "Estimated total", "Hostel", "Source"], [46, 40, 26, 30, 18, CW - 160], frows);
  para("Estimated total = the published yearly fee multiplied by the course length; hostel, mess and other charges may be extra. A fee appears only after two independent checks of the college's own fee page. Ask each college about scholarships and fee waivers, and see the National Scholarship Portal (scholarships.gov.in).", 8.5, mute);

  /* 9 notices */
  head("Admission notifications");
  const N = D.notices || {};
  const nrows = [...exs.map(e => ({n: e.name, b: e.body, st: e.status, dates: e.dates || [], id: e.id, url: e.official_url})), ...relevantRoutes().map(r => ({n: r.name, b: r.body, st: r.verified ? r.status : "unknown", dates: r.dates, id: r.id, url: r.official_url}))];
  table(["Exam or route", "Status", "Dates announced", "Official site"], [52, 30, 58, CW - 140], nrows.map(x => [x.n, STATUS[x.st || "unknown"], (x.dates || []).map(d => `${d.what}: ${fmtDate(d.date)}`).join("; ") || (N[x.id]?.changed ? `Site updated ${fmtDate(N[x.id].changed)}` : "Not announced yet"), {t: x.url.replace(/^https:\/\/(www\.)?/, ""), url: x.url}]));
  para("Status and dates are read from the official sites and change quickly. Always confirm on the official site before applying.", 8.5, mute);

  /* 10 considerations */
  head("Parent and student considerations");
  considerations().forEach(c => bullet(c));

  /* 11 plan */
  head("12-month action plan");
  actionPlan().forEach(m => { need(10); font(10, "bold"); doc.text(clean(m.label), M, y + 4); y += 5.5; m.items.forEach(it => bullet(it.text, 6, 9.2)); y += 1.5; });

  /* 12 sources */
  head("Official sources and disclaimers");
  const urls = new Map();
  exs.forEach(e => urls.set(e.official_url, e.name)); relevantRoutes().forEach(r => urls.set(r.official_url, r.name));
  crows.slice(0, 12).forEach(x => urls.set(x.c.official_url, x.c.name));
  urls.set("https://www.nirfindia.org/", "NIRF rankings and institution data (Ministry of Education)"); urls.set("https://scholarships.gov.in/", "National Scholarship Portal");
  [...urls].forEach(([u, n]) => { font(8.5); need(4.4); doc.text(doc.splitTextToSize(clean(n), 66)[0], M, y + 3.3); font(8.5, "normal", teal); doc.textWithLink(clean(u.replace(/^https:\/\//, "")).slice(0, 70), M + 70, y + 3.3, {url: u}); y += 4.4; });
  y += 3;
  ["FuturePath gives guidance, not a guarantee of admission, placement or salary. It is not an aptitude test.",
   "Course rules, exam dates, fees and seats change every year. Every record in this report links to its official source; confirm there before acting.",
   "Placement figures are as published by each institution in its NIRF data, for the year shown. Past placements do not promise future ones.",
   "Colleges appear only after their official website has been checked. A college missing here may simply not be verified yet.",
   "CBSEMock is not affiliated with CBSE, NTA, NIRF or any institution named. Answers stay on the device they were entered on."].forEach(t => bullet(t, 4, 8.8));
  footer();
  doc.save(`FuturePath-report-${(name || "student").replace(/[^A-Za-z0-9]+/g, "-")}.pdf`);
  btn.textContent = old; btn.disabled = false; toast("Report downloaded.");
}

/* ---------------- landing ---------------- */
function hero() {
  const saved = store.get(KEY);
  const cta = $(".hero .cta");
  $("[data-resume]")?.remove();
  if (saved && (saved.done || saved.step > 0)) { S = Object.assign(fresh(), saved);
    cta.insertAdjacentHTML("beforeend", `<button class="btn btn-ghost" data-resume>${saved.done ? "See my last results" : "Continue where I left off"}</button>`); }
}
const SAMPLE = {v: 1, mode: "student", about: {name: "Riya (sample)", cls: "10", stream: "", marks: "75"}, act: [3, 2, 4, 3, 4, 5, 5, 4, 3, 2, 2, 3, 3, 4, 2, 2, 3, 2, 4, 5],
  subj: {bio: 2, chem: 2, physics: 1, maths: 1, english: 1, social: 0}, style: {hands: 70, people: 85, structure: 65}, values: ["service", "security"],
  plan: {zones: ["east"], home: "West Bengal", relocate: "maybe", budget: "mid", type: "any", city: {n: "Kolkata", s: "West Bengal", lat: 22.563, lon: 88.363}}, short: [], cmp: [], steps: {}, tab: "dash", done: true};
function preview() {
  const box = $("#preview"); if (!box) return;
  const dots = D.cityList.filter((_, i) => i % 3 === 0).map(c => `<circle cx="${MX(c.lon).toFixed(0)}" cy="${MY(c.lat).toFixed(0)}" r="1.6" fill="#2b3c66"/>`).join("");
  const cols = D.live.map(c => `<circle cx="${MX(c.geo.lon).toFixed(0)}" cy="${MY(c.geo.lat).toFixed(0)}" r="5" fill="#f0a202"/>`).join("");
  const th = {digital: .9, tech: .82, science: .64, business: .5, create: .4};
  box.innerHTML = `<div class="pv"><div class="pvart pvdash">${ring(84, "Fit", "out of 100").replace('stroke-dashoffset="', 'data-x="').replace("data-off", "stroke-dashoffset")}<ul class="sbars">${Object.entries(th).map(([t, v]) => `<li><span>${H(D.theme[t].name)}</span><span class="sbar2"><i style="width:${v * 100}%"></i></span></li>`).join("")}</ul></div>
      <h3>A dashboard of your own</h3><p>Your best-fit careers with the reasons, interest strengths, a shortlist and a tracker for exams and deadlines.</p></div>
    <div class="pv"><div class="pvart pvmap"><svg viewBox="0 0 484 560" aria-hidden="true">${dots}${cols}</svg></div>
      <h3>Colleges, near and far</h3><p>The analyser scans ${D.live.length} verified colleges, then shows the best ones for you and the ones near home, with fees, hostel, placements and official links.</p></div>
    <div class="pv"><div class="pvart pvpdf"><span class="pg p3"></span><span class="pg p2"></span><span class="pg p1"><b>Personal counselling report</b><i></i><i></i><i class="s"></i><i></i><i class="s"></i></span></div>
      <h3>A 12-part report</h3><p>Streams, careers, courses, exams, Reach, Target and Alternative colleges, a fee comparison and a 12-month plan, as a PDF to share at home.</p></div>`;
  fetch("data/meta.json", {cache: "no-cache"}).then(r => r.json()).then(m => {
    const pl = Object.values(m.by_course || {}).length;
    $("#trust").innerHTML = [[m.colleges, "colleges checked on their official websites"], [(m.queue || {}).queued || 0, "more ranked institutions being added"], [m.careers, "career families"], [m.exams, "entrance exams tracked"]]
      .map(([n, l]) => `<div><b>${Number(n).toLocaleString("en-IN")}</b><span>${l}</span></div>`).join("");
  }).catch(() => {});
}
function explore() {
  const fx = $("#fx"), cg = $("#cg");
  const draw = t => { cg.innerHTML = D.careers.filter(k => !t || k.themes[t]).sort((a, b) => (b.themes[t] || 0) - (a.themes[t] || 0))
      .map(k => `<a class="cg" href="careers/${k.id}.html" style="--tc:${TCOL[topTheme(k)]}">${itile(topTheme(k), 40)}<b>${H(k.name)}</b><span>${H(k.blurb)}</span>${careerChips(k)}</a>`).join(""); };
  fx.innerHTML = `<button type="button" data-f="" aria-pressed="true">All</button>` + D.taxonomy.themes.map(t => `<button type="button" data-f="${t.id}" aria-pressed="false">${H(t.name)}</button>`).join("");
  fx.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; $$("button", fx).forEach(x => x.setAttribute("aria-pressed", x === b)); draw(b.dataset.f); });
  draw("");
}

addEventListener("hashchange", () => { if (location.hash === "#sample" || location.hash.startsWith("#p=")) location.reload(); });
load().then(() => {
  explore(); hero(); preview();
  const m = location.hash.match(/^#p=(.+)/);
  if (location.hash === "#sample") { VIEW_ONLY = true; S = Object.assign(fresh(), JSON.parse(JSON.stringify(SAMPLE))); document.body.classList.add("in-app"); ev("fp_open_sample");
    showResults(false).then(() => $("#app").insertAdjacentHTML("afterbegin", `<div class="empty sample-note">This is a sample result for a made-up Class 10 student. <a class="btn btn-gold" href="./" data-start-own>Start your own</a></div>`)); return; }
  if (m) { try { VIEW_ONLY = true; S = Object.assign(fresh(), dec(m[1])); S.done = true; ev("fp_open_shared"); document.body.classList.add("in-app"); showResults(false).then(() =>
      $("#app").insertAdjacentHTML("afterbegin", `<div class="empty" style="margin-bottom:14px">This is a shared FuturePath report. <a href="./">Start your own</a></div>`)); } catch (e) {} }
}).catch(() => { $(".hero .cta").insertAdjacentHTML("afterend", `<p class="trust">FuturePath could not load. Refresh the page to try again.</p>`); });
})();
