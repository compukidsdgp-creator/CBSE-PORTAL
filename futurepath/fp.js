/* CBSEMock FuturePath — guided career check, analyser and PDF report. Everything runs in the browser; answers stay on the device. */
(() => {
"use strict";
const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];
const H = s => String(s ?? "").replace(/[&<>"']/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"}[c]));
const ev = (n, p) => { try { gtag("event", n, p || {}); } catch (e) {} };
const store = {get(k) { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } },
               set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }};
const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
const sleep = ms => new Promise(r => setTimeout(r, reduce ? Math.min(ms, 60) : ms));
const toast = m => { const t = $("#toast"); t.textContent = m; t.classList.add("on"); clearTimeout(t._h); t._h = setTimeout(() => t.classList.remove("on"), 2600); };

let D = null;
const KEY = "cbsm_futurepath";
const fresh = () => ({v: 1, mode: "student", about: {name: "", cls: "", stream: "", marks: ""}, act: Array(20).fill(0), subj: {},
                      style: {hands: 50, people: 50, structure: 50}, values: [], plan: {zones: [], home: "", relocate: "yes", budget: "", type: "any"}, step: 0});
let S = fresh();

async function load() {
  const names = ["taxonomy", "streams", "courses", "exams", "careers", "engine", "cities", "serve/index"];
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
  D.byId = Object.fromEntries(D.live.map(c => [c.id, c])); D.shard = {};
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
  const ids = [...new Set(k.courses.flatMap(id => D.course[id].exams))];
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
function stepAct(half) {
  const from = half * 10, list = D.taxonomy.activities.slice(from, from + 10);
  const lab = ["Not me", "Not really", "Maybe", "I like it", "Love it"];
  shell(`<h2>How much would ${you()} enjoy this?</h2><p class="sub2">Go with the first feeling. There are no right answers.</p>
   ${list.map((a, j) => { const i = from + j; return `<div class="q" id="a${i}"><span class="qt">${H(a.text)}</span><div class="scale" data-act-i="${i}" role="group" aria-label="${H(a.text)}">${lab.map((l, v) => `<button type="button" data-v="${v + 1}" aria-pressed="${S.act[i] === v + 1}">${l}</button>`).join("")}</div></div>`; }).join("")}`, 1 + half);
}
function stepSubj() {
  const lab = ["Avoid", "Okay", "Enjoy"];
  shell(`<h2>Which subjects ${S.mode === "parent" ? "does your child" : "do you"} enjoy?</h2><p class="sub2">Tap a subject to switch between Enjoy, Okay and Avoid. Leave the ones ${you()} ${S.mode === "parent" ? "hasn't" : "haven't"} studied.</p>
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
    if (miss.length) { e.textContent = `${miss.length} left to answer.`; $("#a" + miss[0]).scrollIntoView({behavior: reduce ? "auto" : "smooth", block: "center"}); return false; }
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
  if (scale) { const i = +scale.dataset.actI; S.act[i] = +b.dataset.v; $$("button", scale).forEach(x => x.setAttribute("aria-pressed", x === b)); store.set(KEY, S);
    const nx = $("#a" + (i + 1)); if (nx && !S.act[i + 1] && !reduce) setTimeout(() => nx.scrollIntoView({behavior: "smooth", block: "center"}), 120); return; }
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
  if (b.dataset.colsearch !== undefined) { colAnalyse(); return; }
  if (b.dataset.gocity !== undefined) { go(5); setTimeout(() => $("#cty")?.focus(), 300); return; }
  if (b.dataset.share !== undefined) { share(); return; }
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
document.addEventListener("input", e => { if (e.target.dataset.style) { S.style[e.target.dataset.style] = +e.target.value; store.set(KEY, S); } });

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

/* ---------------- results ---------------- */
let LAST = null;
function results(animate) {
  const ranked = scoreCareers(), th = ranked[0].th, top = ranked.slice(0, 6);
  LAST = {ranked, top, th};
  const name = S.about.name, P = S.mode === "parent";
  const ths = Object.entries(th).sort((a, b) => b[1] - a[1]);
  const styleTxt = D.taxonomy.style.map(s => S.style[s.id] >= 60 ? s.right : S.style[s.id] <= 40 ? s.left : null).filter(Boolean);
  const streamCard = hasCls12()
    ? `<h3>${P ? "Current stream" : "Your stream"}</h3><p><b>${H(D.stream[S.about.stream].name)}</b></p><p class="hint">${H(D.stream[S.about.stream].blurb)}</p><p class="hint">Matches below check each course's usual subject rule against this stream.</p>`
    : `<h3>Streams to consider after Class 10</h3><ul class="streams">${streamAdvice(ranked).slice(0, 4).map((x, i) => `<li><div><b>${H(x.s.name)}</b><small>Opens ${x.fits.map(r => H(r.k.name)).join(", ") || "few of your top matches"}</small></div><div class="meter"><i data-w="${Math.round(x.score * 100)}"></i></div></li>`).join("")}</ul>`;
  $("#app").innerHTML = `<div class="res-head"><div><h2>${name ? H(name) + "'s" : P ? "Your child's" : "Your"} FuturePath</h2><p class="sub2" style="margin:0">Ranked by how well each career family fits the answers. Open any match to see why it appears and what to do next.</p></div>
    <div class="actions"><button class="btn btn-gold" data-pdf>Download PDF report</button><button class="btn btn-line" data-share>${P ? "Copy link" : "Share with a parent"}</button><button class="btn btn-line" data-retake>Retake</button></div></div>
   <div class="grid2"><div class="card"><h3>Interest profile</h3>${radarSVG(th)}<div class="tags">${ths.slice(0, 3).map(([t]) => `<span class="tag t">${H(D.theme[t].name)}</span>`).join("")}</div>
     ${styleTxt.length ? `<p class="hint">Likes: ${styleTxt.map(s => H(s.replace(/^I like /, ""))).join("; ")}.</p>` : ""}</div>
    <div class="card">${streamCard}</div></div>
   <div id="colzone">${S.colDone ? colResultsHTML() : colCTA()}</div>
   <h2 style="margin-top:8px">Top matches</h2>
   ${top.map((r, i) => matchCard(r, i)).join("")}
   <p class="note">FuturePath is guidance, not an aptitude test, and never a prediction of admission. Subject rules shown are the usual ones; exact minimum marks, dates and fees change every year, so confirm on the official site linked beside each exam and college. Colleges appear only after their official website has been checked; more are added every week.</p>`;
  if (animate) scrollTo({top: $("#app").offsetTop - 10, behavior: reduce ? "auto" : "smooth"});
  requestAnimationFrame(() => $$(".meter i").forEach(m => m.style.width = m.dataset.w + "%"));
  if (S.colDone) drawFinalMap();
  $(".match")?.classList.add("open"); $(".match>button")?.setAttribute("aria-expanded", "true");
}
function matchCard(r, i) {
  const k = r.k, stream = hasCls12() ? S.about.stream : "";
  const routes = k.courses.map((id, j) => { const c = D.course[id], ok = r.opens[j];
    const fit = !stream ? (() => { const ss = bestStreamsFor({courses: [id]}); return `<span class="tag">${ss.length >= 7 ? "Any stream" : H(ss.map(s => D.stream[s].name.replace(/ \(.*\)/, "")).slice(0, 2).join(" or "))}</span>`; })()
      : ok ? `<span class="tag t">Open with your stream</span>` : `<span class="tag c">Needs a different stream</span>`;
    return `<div class="route"><b>${H(c.name)}</b><span class="rn">${H(c.duration)} · ${H(c.eligibility_note)}</span><div class="tags">${fit}</div></div>`; }).join("");
  const ex = examsFor(k);
  const cols = collegesFor(k);
  const colHTML = cols.length ? `<div class="cols" id="cl-${k.id}">${cols.map((x, j) => `<div class="col"${j >= 6 ? " hidden" : ""}><b>${H(x.c.short || x.c.name)}</b><small>${H(x.c.city)}, ${H(x.c.state)} · ${x.c.type === "government" ? "Government" : x.c.type === "deemed" ? "Deemed university" : "Private"}${x.nirf ? ` · NIRF ${H(x.nirf.category)} #${x.nirf.rank}` : ""}</small><br>
       <small>${H(x.p.name)}${x.fee ? ` · fee about ₹${(x.fee.annual_inr / 100000).toFixed(1)} lakh a year` : ""}</small><br><a href="${H(x.p.url || x.c.official_url)}" target="_blank" rel="noopener">Official page</a> <small>· checked ${H(x.c.checked)}</small></div>`).join("")}</div>${cols.length > 6 ? `<button class="star" data-more="${k.id}">Show all ${cols.length} colleges</button>` : ""}`
    : `<div class="empty">Insufficient verified information for colleges here yet. FuturePath shows a college only after its official page has been checked, and new records are added every week. Meanwhile, the entrance exam pages above list participating institutes.</div>`;
  return `<div class="match"><button data-open aria-expanded="false"><span class="rank">${i + 1}</span><span><h3>${H(k.name)}</h3><p class="b">${H(k.blurb)}</p></span>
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
function colRow(x, i) {
  return `<li class="crow"><span class="rank">${i + 1}</span><div><b>${H(x.c.name)}</b>
    <small>${H(x.c.city)}, ${H(x.c.state)}${kmTxt(x)} · ${x.c.type === "government" ? "Government" : x.c.type === "deemed" ? "Deemed university" : "Private"}${x.nirf ? ` · NIRF ${H(x.nirf.category)} #${x.nirf.rank}` : ""}</small>
    <small>${H(x.p.name)} · for ${H(x.career.name.toLowerCase())}${x.fee ? ` · fee about ₹${(x.fee.annual_inr / 100000).toFixed(1)} lakh a year` : ""}</small>
    <span class="sbar" title="Fit ${Math.round(x.score * 100)} of 100">${PART.map(([k, , col]) => `<i style="width:${(x.parts[k] * 100).toFixed(1)}%;background:${col}"></i>`).join("")}</span>
    <span class="cl"><a href="${H(x.p.url || x.c.official_url)}" target="_blank" rel="noopener">Official page</a> · checked ${H(x.c.checked)}</span></div></li>`;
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
    <div class="colgrid"><div id="fmap-box" class="fmap"></div><div>${list}</div></div></div>
   <div class="card colres"><h3>${near ? `Near ${H(near.city.n)}` : "Near you"}</h3><p class="hint" style="margin-top:0">Straight-line distance from home. Travel distance will be longer.</p>${nearHTML}</div>`;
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
  const btn = $("[data-pdf]"); const old = btn.textContent; btn.textContent = "Preparing PDF…"; btn.disabled = true;
  try { await loadJsPDF(); } catch (e) { toast("Could not load the PDF tool. Check your connection and try again."); btn.textContent = old; btn.disabled = false; return; }
  ev("fp_pdf", {mode: S.mode});
  const {jsPDF} = window.jspdf, doc = new jsPDF({unit: "mm", format: "a4"}), Wp = 210, M = 16, CW = Wp - 2 * M;
  const {ranked, top, th} = LAST, P = S.mode === "parent", name = S.about.name;
  const clean = s => String(s).replace(/₹/g, "Rs ").replace(/[–—]/g, "-").replace(/[’‘]/g, "'").replace(/[“”]/g, '"').replace(/…/g, "...").replace(/[^\x00-\xFF]/g, "");
  let y = 0;
  const ink = [20, 33, 61], teal = [15, 139, 141], gold = [240, 162, 2], mute = [92, 107, 128];
  const footer = () => { doc.setFont("helvetica", "normal"); doc.setFontSize(7.5); doc.setTextColor(...mute);
    doc.text(clean("Guidance, not a guarantee of admission. Rules, dates and fees change each year: confirm on the official sites linked. cbsemock.org.in/futurepath"), M, 289);
    doc.text(String(doc.getNumberOfPages()), Wp - M, 289, {align: "right"}); };
  const need = h => { if (y + h > 280) { footer(); doc.addPage(); y = 18; } };
  const para = (t, size = 10, color = ink, style = "normal", indent = 0, gap = 1.5) => { doc.setFont("helvetica", style); doc.setFontSize(size);
    const lines = doc.splitTextToSize(clean(t), CW - indent); const lh = size * .42; need(lines.length * lh + (style === "bold" ? 9 : 0));
    doc.setFont("helvetica", style); doc.setFontSize(size); doc.setTextColor(...color); doc.text(lines, M + indent, y + lh * .8); y += lines.length * lh + gap; };
  const bullet = (t, indent = 4) => { doc.setFont("helvetica", "normal"); doc.setFontSize(9.5); const lines = doc.splitTextToSize(clean(t), CW - indent - 3), lh = 4;
    need(lines.length * lh); doc.setFont("helvetica", "normal"); doc.setFontSize(9.5); doc.setFillColor(...teal); doc.circle(M + indent - 1.6, y + 2.2, .7, "F"); doc.setTextColor(...ink); doc.text(lines, M + indent + 1, y + 3.2); y += lines.length * lh + .8; };
  const head = (t) => { need(14); y += 3; doc.setFont("helvetica", "bold"); doc.setFontSize(13); doc.setTextColor(...ink); doc.text(clean(t), M, y + 5); y += 7; doc.setDrawColor(...gold); doc.setLineWidth(.8); doc.line(M, y, M + 18, y); y += 4; };
  const link = (label, url, size = 9) => { doc.setFont("helvetica", "normal"); doc.setFontSize(size); need(5); doc.setFont("helvetica", "normal"); doc.setFontSize(size); doc.setTextColor(...teal); doc.textWithLink(clean(label), M + 4, y + 3.4, {url}); y += 4.6; };

  doc.setFillColor(...ink); doc.rect(0, 0, Wp, 42, "F"); doc.setFillColor(...gold); doc.rect(0, 42, Wp, 1.6, "F");
  doc.setTextColor(255, 255, 255); doc.setFont("helvetica", "bold"); doc.setFontSize(20); doc.text("CBSEMock FuturePath", M, 18);
  doc.setFont("helvetica", "normal"); doc.setFontSize(11); doc.setTextColor(207, 216, 234);
  doc.text(clean(`Career guidance report${name ? " for " + name : ""}`), M, 27);
  const dt = new Date().toLocaleDateString("en-IN", {day: "numeric", month: "long", year: "numeric"});
  const cls = {"9": "Class 9", "10": "Class 10", "11": "Class 11", "12": "Class 12", gap: "Finished Class 12"}[S.about.cls];
  doc.text(clean(`${cls}${hasCls12() ? " · " + D.stream[S.about.stream].name : ""}${S.plan.city ? " · " + S.plan.city.n : ""} · ${dt}`), M, 34);
  y = 52;
  head("Interest profile");
  const img = radarPNG(th), top3 = Object.entries(th).sort((a, b) => b[1] - a[1]).slice(0, 3).map(([t]) => D.theme[t]);
  const y0 = y; doc.addImage(img, "PNG", M + CW - 92, y - 2, 96, 56);
  const sw = CW - 92; const sp = (t, s = 10, st = "normal", col = ink) => { doc.setFont("helvetica", st); doc.setFontSize(s); doc.setTextColor(...col); const l = doc.splitTextToSize(clean(t), sw); doc.text(l, M, y + s * .34); y += l.length * s * .42 + 1.6; };
  sp(`${P ? "Strongest interests" : "Your strongest interests"}:`, 10, "bold");
  top3.forEach(t => sp(`${t.name}: ${t.blurb}`, 9.5));
  const styleTxt = D.taxonomy.style.map(s => S.style[s.id] >= 60 ? s.right : S.style[s.id] <= 40 ? s.left : null).filter(Boolean);
  if (styleTxt.length) { y += 1; sp("Work style:", 10, "bold"); styleTxt.forEach(s => sp(s, 9.5)); }
  if (S.values.length) { y += 1; sp("What matters most:", 10, "bold"); sp(S.values.map(v => D.taxonomy.values.find(x => x.id === v).name).join(", "), 9.5); }
  y = Math.max(y, y0 + 62);
  if (!hasCls12()) {
    head("Streams to consider after Class 10");
    streamAdvice(ranked).slice(0, 4).forEach((x, i) => { para(`${i + 1}. ${x.s.name}`, 10.5, ink, "bold", 0, .6); para(x.s.blurb, 9.2, mute, "normal", 4, .6); para(`Opens: ${x.fits.map(r => r.k.name).join(", ")}`, 9.2, teal, "normal", 4, 2.5); });
  }
  const crow = rows => rows.forEach((x, i) => { para(`${i + 1}. ${x.c.name}`, 10, ink, "bold", 0, .4);
    para(`${x.c.city}, ${x.c.state}${kmTxt(x).replace(" · ", ", ")}; ${x.c.type}${x.nirf ? `; NIRF ${x.nirf.category} rank ${x.nirf.rank}` : ""}. ${x.p.name}, for ${x.career.name.toLowerCase()}. Fit ${Math.round(x.score * 100)} of 100. Checked ${x.c.checked}.`, 9, mute, "normal", 4, .4);
    link(x.p.url || x.c.official_url, x.p.url || x.c.official_url, 8.5); y += 1; });
  const crows = collegeSearch(top);
  head("Top colleges for you");
  if (crows.length) { para("Ranked for your top 3 matches by course, subject rule, location, budget, college type and NIRF rank. A fit score, not a chance of admission.", 9, mute); crow(crows.slice(0, 8)); }
  else para("No verified colleges match all your choices yet. New colleges are verified every day; check FuturePath again soon.", 9.5, mute);
  const nr = nearYou(crows);
  if (nr) { head(`Near ${nr.city.n}`); const g = [...nr.g50, ...nr.g150, ...nr.state].slice(0, 6);
    if (g.length) { para("Straight-line distance from home; travel distance will be longer.", 9, mute); crow(g); }
    else para(`No verified colleges for these matches within 150 km or in ${nr.city.s} yet.${nr.nearest ? ` The nearest is ${nr.nearest.c.name}, ${nr.nearest.c.city}, about ${Math.round(nr.nearest.km / 5) * 5} km away.` : ""}`, 9.5, mute); }
  head("Top career matches");
  top.forEach((r, i) => {
    const k = r.k; need(30);
    doc.setFillColor(...(i === 0 ? gold : [255, 242, 207])); doc.circle(M + 3.5, y + 3.2, 3.5, "F"); doc.setFont("helvetica", "bold"); doc.setFontSize(10); doc.setTextColor(...ink); doc.text(String(i + 1), M + 3.5, y + 4.6, {align: "center"});
    doc.setFontSize(12.5); doc.text(clean(k.name), M + 10, y + 4.6); doc.setFontSize(9); doc.setTextColor(...teal); doc.text(bandOf(r.total), Wp - M, y + 4.6, {align: "right"}); y += 9;
    para(k.blurb, 9.5, mute, "normal", 0, 1.5);
    para("Why this appears", 10, ink, "bold", 0, .8); why(r).forEach(w => bullet(w));
    para("Courses that lead here", 10, ink, "bold", 0, .8);
    k.courses.forEach((id, j) => { const c = D.course[id]; const st = hasCls12() ? (r.opens[j] ? " (open with your stream)" : " (needs a different stream)") : "";
      bullet(`${c.name}, ${c.duration}${st}. ${c.eligibility_note}`); });
    const ex = examsFor(k); if (ex.length) { para("Entrance exams (official websites)", 10, ink, "bold", 0, .8); ex.forEach(e => link(`${e.name} - ${e.body} - ${e.official_url}`, e.official_url)); }
    const cols = collegesFor(k).slice(0, 5);
    para("Colleges", 10, ink, "bold", 0, .8);
    if (cols.length) cols.forEach(x => { bullet(`${x.c.name}, ${x.c.city} (${x.c.type})${x.nirf ? `, NIRF ${x.nirf.category} rank ${x.nirf.rank}` : ""}. ${x.p.name}. Checked ${x.c.checked}.`); link(x.p.url || x.c.official_url, x.p.url || x.c.official_url, 8.5); });
    else bullet("Insufficient verified information yet. Colleges are added only after their official page is checked; see the exam websites above for participating institutes.");
    para("First steps", 10, ink, "bold", 0, .8); k.first_steps.forEach(s => bullet(s));
    y += 4; doc.setDrawColor(219, 226, 236); doc.setLineWidth(.3); need(4); doc.line(M, y, Wp - M, y); y += 5;
  });
  head("Before you decide");
  ["Talk this report through with a parent and a teacher who knows your work.", "Read the official notice of each exam you plan to take. Rules change every year.",
   "Keep two or three options open until your Class 12 results are in.", "Retake FuturePath any time at cbsemock.org.in/futurepath; your answers stay on your device."].forEach(b => bullet(b));
  footer();
  doc.save(`FuturePath-${(name || "report").replace(/[^A-Za-z0-9]+/g, "-")}.pdf`);
  btn.textContent = old; btn.disabled = false; toast("PDF downloaded.");
}

/* ---------------- landing ---------------- */
function hero() {
  const saved = store.get(KEY);
  const cta = $(".hero .cta");
  $("[data-resume]")?.remove();
  if (saved && (saved.done || saved.step > 0)) { S = Object.assign(fresh(), saved);
    cta.insertAdjacentHTML("beforeend", `<button class="btn btn-ghost" data-resume>${saved.done ? "See my last results" : "Continue where I left off"}</button>`); }
}
function explore() {
  const fx = $("#fx"), cg = $("#cg");
  const draw = t => { cg.innerHTML = D.careers.filter(k => !t || k.themes[t]).sort((a, b) => (b.themes[t] || 0) - (a.themes[t] || 0))
      .map(k => `<a class="cg" href="careers/${k.id}.html"><b>${H(k.name)}</b><span>${H(k.blurb)}</span></a>`).join(""); };
  fx.innerHTML = `<button type="button" data-f="" aria-pressed="true">All</button>` + D.taxonomy.themes.map(t => `<button type="button" data-f="${t.id}" aria-pressed="false">${H(t.name)}</button>`).join("");
  fx.addEventListener("click", e => { const b = e.target.closest("button"); if (!b) return; $$("button", fx).forEach(x => x.setAttribute("aria-pressed", x === b)); draw(b.dataset.f); });
  draw("");
}

load().then(() => {
  explore(); hero();
  const m = location.hash.match(/^#p=(.+)/);
  if (m) { try { S = Object.assign(fresh(), dec(m[1])); S.done = true; ev("fp_open_shared"); document.body.classList.add("in-app"); showResults(false).then(() =>
      $("#app").insertAdjacentHTML("afterbegin", `<div class="empty" style="margin-bottom:14px">This is a shared FuturePath report. <a href="./">Start your own</a></div>`)); } catch (e) {} }
}).catch(() => { $(".hero .cta").insertAdjacentHTML("afterend", `<p class="trust">FuturePath could not load. Refresh the page to try again.</p>`); });
})();
