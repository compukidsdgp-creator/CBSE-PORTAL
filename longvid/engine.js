// Long-video engine: a deterministic timeline. window.seek(t) draws the frame for time t (seconds) and returns
// {anim, sig}: anim = something is moving; sig = a signature of the static state (frames with the same sig and no
// motion are identical, so the renderer reuses the last screenshot).
(function () {
  const TL = window.__TL;                         // {scenes:[{id,start,end,steps:[t0,t1,...]}], fade}
  const FADE = TL.fade || 0.45;
  const scenes = TL.scenes.map(s => Object.assign({}, s, {el: document.querySelector(`[data-scene="${s.id}"]`)}));
  scenes.forEach(s => {
    s.items = [...s.el.querySelectorAll("[data-s]")].map(el => ({
      el, s: +el.dataset.s, d: +(el.dataset.d || 0), dur: +(el.dataset.dur || (el.dataset.fx === "type" ? 1.4 : el.dataset.fx === "grow" ? 0.9 : 0.5)),
      fx: el.dataset.fx || "fade", until: el.dataset.until !== undefined ? +el.dataset.until : null,
      text: el.dataset.fx === "type" ? el.textContent : null
    }));
  });
  const clamp = (x) => Math.max(0, Math.min(1, x));
  const ease = (x) => 1 - Math.pow(1 - x, 3);
  window.seek = function (t) {
    let anim = false, sig = [];
    scenes.forEach((s, i) => {
      const fadeIn = i === 0 ? 1 : clamp((t - s.start) / FADE);
      const fadeOut = i === scenes.length - 1 ? 1 : 1 - clamp((t - s.end) / FADE);
      const vis = t >= s.start - 0.001 && t < s.end + FADE ? Math.min(fadeIn, fadeOut) : 0;
      s.el.style.opacity = vis;
      s.el.style.display = vis > 0 ? (s.el.dataset.display || "flex") : "none";
      if (vis > 0 && vis < 1) anim = true;
      if (vis <= 0) return;
      sig.push(s.id);
      s.items.forEach((it, j) => {
        const st = s.steps[Math.min(it.s, s.steps.length - 1)] + it.d;
        let p = clamp((t - st) / it.dur);
        let gone = 0;
        if (it.until !== null) {
          const ut = s.steps[Math.min(it.until, s.steps.length - 1)];
          gone = clamp((t - ut) / 0.35);
          if (gone > 0 && gone < 1) anim = true;
        }
        if (p > 0 && p < 1) anim = true;
        const e = ease(p);
        if (it.fx === "type") {
          const n = Math.round(it.text.length * p);
          it.el.textContent = it.text.slice(0, n);
          it.el.classList.toggle("caret", p > 0 && p < 1);
          it.el.style.opacity = p > 0 ? 1 - gone : 0;
        } else if (it.fx === "grow") {
          it.el.style.setProperty("--p", e);
          it.el.style.opacity = (p > 0 ? 1 : 0) * (1 - gone);
        } else if (it.fx === "draw") {
          it.el.style.strokeDashoffset = (1 - e) * (+it.el.dataset.len || 2000);
          it.el.style.opacity = p > 0 ? 1 - gone : 0;
        } else if (it.fx === "pop") {
          it.el.style.opacity = e * (1 - gone);
          it.el.style.transform = `scale(${0.85 + 0.15 * e})`;
        } else if (it.fx === "pulse") {          // a highlight that appears then stays
          it.el.style.opacity = e * (1 - gone);
          it.el.style.boxShadow = p < 1 ? `0 0 0 ${8 * Math.sin(Math.PI * p)}px rgba(242,181,68,.45)` : "none";
        } else {
          it.el.style.opacity = e * (1 - gone);
          it.el.style.transform = `translateY(${(1 - e) * 18}px)`;
        }
        sig.push(p >= 1 ? (gone >= 1 ? "x" : "1") : p <= 0 ? "0" : "~");
      });
    });
    return {anim, sig: sig.join("")};
  };
})();
