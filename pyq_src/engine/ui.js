// shared helpers for PYQ reel pages
export const $ = id => document.getElementById(id);
export const clamp = x => x < 0 ? 0 : x > 1 ? 1 : x;
export const ease = x => { x = clamp(x); return 1 - Math.pow(1 - x, 3); };
export const seg = (t, a, b) => clamp((t - a) / (b - a));
export function place(el, x, y, z, rx, ry, op, sc = 1) {
  el.style.opacity = op;
  el.style.transform = `translateX(-50%) translate3d(${x}px,${y}px,${z}px) rotateX(${rx}deg) rotateY(${ry}deg) scale(${sc})`;
}
export function math(root) {   // $…$ → KaTeX
  root.querySelectorAll('[data-m]').forEach(el => {
    el.innerHTML = el.innerHTML.replace(/\$([^$]+)\$/g, (_, tex) => katex.renderToString(tex.replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>'), {throwOnError: false}));
  });
}
export function timer(t, a, b, ring, num, secs) {   // countdown ring between a and b
  const left = clamp(1 - seg(t, a, b));
  ring.setAttribute('stroke-dashoffset', 377 * (1 - left)); num.textContent = Math.max(1, Math.ceil(left * secs));
}
// caption of the beat playing at t
export function capAt(t, TL, beats) { let c = ''; for (const b of beats) { const r = TL[b.k]; if (r && t >= r[0] - .05 && t < r[1] + .35) c = b.cap || ''; } return c; }
