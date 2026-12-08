// 3D stage for PYQ reels: lit studio, bloom, dust, slow camera; one "hero" object per question topic.
import * as THREE from 'three';
import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';
import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';
import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';
import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';

const W = 1080, H = 1920;
export function makeStage(canvas, heroName, accent) {
  const R = new THREE.WebGLRenderer({canvas, antialias: true, preserveDrawingBuffer: true});
  R.setSize(W, H, false); R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.05;
  R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap;
  const scene = new THREE.Scene(); scene.background = new THREE.Color('#050b1c'); scene.fog = new THREE.FogExp2('#050b1c', 0.035);
  scene.environment = new THREE.PMREMGenerator(R).fromScene(new RoomEnvironment(), 0.04).texture;
  const cam = new THREE.PerspectiveCamera(38, W / H, 0.1, 200);
  scene.add(new THREE.HemisphereLight('#6aa8ff', '#0a0f22', 0.6));
  const key = new THREE.DirectionalLight('#ffffff', 2.2); key.position.set(6, 10, 8); key.castShadow = true; key.shadow.mapSize.set(1024, 1024); scene.add(key);
  const rim = new THREE.PointLight(accent || '#3fb6ff', 60, 30); rim.position.set(-5, 2, -3); scene.add(rim);
  const warm = new THREE.PointLight('#ffb14a', 40, 30); warm.position.set(5, -3, 2); scene.add(warm);
  const floor = new THREE.Mesh(new THREE.PlaneGeometry(80, 80), new THREE.MeshStandardMaterial({color: '#0b1430', metalness: .6, roughness: .35}));
  floor.rotation.x = -Math.PI / 2; floor.position.y = -7.5; floor.receiveShadow = true; scene.add(floor);
  // dust
  const N = 900, g = new THREE.BufferGeometry(), P = new Float32Array(N * 3); let seed = 7;
  const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
  for (let i = 0; i < N; i++) { P[i * 3] = (rnd() - .5) * 40; P[i * 3 + 1] = (rnd() - .5) * 50; P[i * 3 + 2] = -rnd() * 40 + 6; }
  g.setAttribute('position', new THREE.BufferAttribute(P, 3));
  const dust = new THREE.Points(g, new THREE.PointsMaterial({color: '#7fb8ff', size: .07, transparent: true, opacity: .75, depthWrite: false})); scene.add(dust);
  const hero = (HEROES[heroName] || HEROES.crystal)(THREE); scene.add(hero.group);
  const comp = new EffectComposer(R); comp.addPass(new RenderPass(scene, cam));
  comp.addPass(new UnrealBloomPass(new THREE.Vector2(W, H), 0.55, 0.5, 0.7)); comp.addPass(new OutputPass());
  // pose: 0 = big & centred (hook / end card), 1 = small, high, behind the cards
  function render(t, pose, focus = 0) {
    const ang = .32 * Math.sin(t * .09 - .9);                       // gentle sway, never leaves the subject
    const hy = 1.2 + 4.0 * pose, hz = -2 - 3.5 * pose;
    cam.position.set(Math.sin(ang) * 15, 2.5 - .4 * Math.sin(t * .2), Math.cos(ang) * 15);
    cam.lookAt(0, 1.6, 0);
    hero.group.position.set(Math.sin(ang) * hz * .0, hy, hz);
    hero.group.scale.setScalar(1 - .42 * pose + .08 * focus);
    hero.update(t, focus);
    dust.rotation.y = t * .02; dust.position.y = -t * .25;
    comp.render();
  }
  return {render};
}

const mat = {
  gold: T => new T.MeshPhysicalMaterial({color: '#ffcf5a', metalness: 1, roughness: .18, clearcoat: 1}),
  blue: T => new T.MeshPhysicalMaterial({color: '#3fa9ff', metalness: .3, roughness: .12, clearcoat: 1, emissive: '#0b4a8a', emissiveIntensity: .6}),
  glass: T => new T.MeshPhysicalMaterial({color: '#9fd8ff', roughness: .05, transmission: .9, thickness: .6, ior: 1.45, clearcoat: 1, emissive: '#123a66', emissiveIntensity: .5}),
  glow: (T, c) => new T.MeshPhysicalMaterial({color: c, emissive: c, emissiveIntensity: 1, roughness: .2}),
};
function rings(T, group, n, r0, cols) {
  const out = [];
  for (let i = 0; i < n; i++) {
    const ring = new T.Mesh(new T.TorusGeometry(r0 + i * .55, .018, 8, 200), new T.MeshBasicMaterial({color: cols[i % cols.length]}));
    ring.rotation.set(1.1 + i * .35, .3 * i, 0); group.add(ring);
    const s = new T.Mesh(new T.SphereGeometry(.09, 16, 16), new T.MeshBasicMaterial({color: '#ffffff'})); ring.add(s);
    out.push({ring, s, r: r0 + i * .55, w: 1.6 + i * .2});
  }
  return t => out.forEach(o => { const a = t * o.w; o.s.position.set(Math.cos(a) * o.r, Math.sin(a) * o.r, 0); });
}
// ---- hero library (grows with the series) ----
const HEROES = {
  // relation between three quantities (E, pc, mc²), vectors, triangles
  triangle(T) {
    const group = new T.Group(), pts = [new T.Vector3(-2.2, -1.6, 0), new T.Vector3(2.2, -1.6, 0), new T.Vector3(-2.2, 1.9, 0)], rods = [];
    for (const [a, b, c] of [[0, 1, '#ffcf5a'], [0, 2, '#5fd0ff'], [1, 2, '#ffffff']]) {
      const A = pts[a], B = pts[b], m = new T.Mesh(new T.CylinderGeometry(.11, .11, A.distanceTo(B), 32), mat.glow(T, c));
      m.position.copy(A.clone().add(B).multiplyScalar(.5)); m.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), B.clone().sub(A).normalize());
      group.add(m); rods.push(m);
    }
    pts.forEach((p, i) => { const s = new T.Mesh(new T.SphereGeometry(.42, 64, 64), i == 2 ? mat.blue(T) : mat.gold(T)); s.position.copy(p); group.add(s); });
    const core = new T.Mesh(new T.IcosahedronGeometry(.9, 2), mat.glass(T)); core.position.set(-.7, -.4, 0); group.add(core);
    const spin = rings(T, group, 3, 3.4, ['#ffcf5a', '#5fd0ff']);
    return {group, update(t, f) { group.rotation.set(.15 * Math.sin(t * .8), t * .55, .05 * Math.sin(t)); core.rotation.set(t * .7, t * .9, 0);
      rods.forEach((m, i) => m.material.emissiveIntensity = .8 + .35 * Math.sin(t * 3 + i * 2) + f); spin(t); }};
  },
  // gravitation, orbits, satellites, escape velocity
  planet(T) {
    const group = new T.Group();
    const earth = new T.Mesh(new T.SphereGeometry(1.6, 96, 96), new T.MeshPhysicalMaterial({color: '#2f7bff', metalness: .1, roughness: .35, clearcoat: .8, emissive: '#0a2a66', emissiveIntensity: .5}));
    group.add(earth);
    const atmo = new T.Mesh(new T.SphereGeometry(1.78, 64, 64), new T.MeshBasicMaterial({color: '#5fd0ff', transparent: true, opacity: .12})); group.add(atmo);
    const band = new T.Mesh(new T.TorusGeometry(1.62, .05, 16, 160), mat.glow(T, '#ffcf5a')); band.rotation.x = Math.PI / 2; group.add(band);
    const moon = new T.Mesh(new T.SphereGeometry(.38, 48, 48), mat.gold(T)); group.add(moon);
    const orbit = new T.Mesh(new T.TorusGeometry(3.6, .02, 8, 240), new T.MeshBasicMaterial({color: '#ffcf5a'})); orbit.rotation.x = 1.25; group.add(orbit);
    const spin = rings(T, group, 2, 4.4, ['#5fd0ff', '#ffffff']);
    return {group, update(t, f) { earth.rotation.y = t * .5; group.rotation.z = .15 * Math.sin(t * .4);
      const a = t * 1.2; moon.position.set(Math.cos(a) * 3.6, Math.sin(a) * 3.6 * Math.cos(1.25), Math.sin(a) * 3.6 * Math.sin(1.25)); band.material.emissiveIntensity = .9 + f; spin(t); }};
  },
  // chemistry: nucleus + electron shells (atomic structure, bonding, periodic trends, d/f block)
  atom(T) {
    const group = new T.Group(), nuc = new T.Group(); group.add(nuc);
    const prot = mat.gold(T), neut = mat.blue(T);
    for (let i = 0; i < 14; i++) { const a = i * 2.399, r = .38 * Math.sqrt(i / 14 + .05), y = 1 - (i / 13) * 2;
      const b = new T.Mesh(new T.SphereGeometry(.26, 32, 32), i % 2 ? prot : neut); b.position.set(Math.cos(a) * r * 1.6, y * .45, Math.sin(a) * r * 1.6); nuc.add(b); }
    const shells = [];
    [[1.9, '#5fd0ff', 2], [2.9, '#ffcf5a', 3], [3.9, '#ffffff', 4]].forEach(([r, c, n], k) => {
      const ring = new T.Mesh(new T.TorusGeometry(r, .022, 8, 220), new T.MeshBasicMaterial({color: c, transparent: true, opacity: .8}));
      ring.rotation.set(1.2 + k * .5, k * .7, 0); group.add(ring);
      const es = []; for (let j = 0; j < n; j++) { const e = new T.Mesh(new T.SphereGeometry(.13, 20, 20), mat.glow(T, c)); ring.add(e); es.push(e); }
      shells.push({es, r, w: 1.4 - k * .25});
    });
    return {group, update(t, f) { nuc.rotation.set(t * .4, t * .7, 0); group.rotation.y = t * .25;
      shells.forEach(s => s.es.forEach((e, j) => { const a = t * s.w + j * 2 * Math.PI / s.es.length; e.position.set(Math.cos(a) * s.r, Math.sin(a) * s.r, 0); e.material.emissiveIntensity = 1 + f; })); }};
  },
  // biology: DNA double helix (genetics, molecular biology, biotechnology, cells)
  dna(T) {
    const group = new T.Group(), helix = new T.Group(); group.add(helix);
    const a1 = mat.glow(T, '#5fd0ff'), a2 = mat.glow(T, '#ffcf5a'), rung = new T.MeshPhysicalMaterial({color: '#e8eefc', roughness: .3, clearcoat: 1});
    const pairs = ['#ff6b8f', '#3ddc97', '#a98bff', '#ff9f43'].map(c => new T.MeshPhysicalMaterial({color: c, roughness: .25, clearcoat: 1}));
    for (let i = 0; i < 16; i++) { const y = (i - 7.5) * .3, a = i * .6, r = 1.4;
      const p = new T.Vector3(Math.cos(a) * r, y, Math.sin(a) * r), q = new T.Vector3(-Math.cos(a) * r, y, -Math.sin(a) * r);
      const s1 = new T.Mesh(new T.SphereGeometry(.22, 24, 24), a1); s1.position.copy(p); helix.add(s1);
      const s2 = new T.Mesh(new T.SphereGeometry(.22, 24, 24), a2); s2.position.copy(q); helix.add(s2);
      const half = (from, to, m) => { const L = from.distanceTo(to), c = new T.Mesh(new T.CylinderGeometry(.07, .07, L, 12), m);
        c.position.copy(from.clone().add(to).multiplyScalar(.5)); c.quaternion.setFromUnitVectors(new T.Vector3(0, 1, 0), to.clone().sub(from).normalize()); helix.add(c); };
      const mid = p.clone().add(q).multiplyScalar(.5); half(p, mid, pairs[i % 4]); half(mid, q, pairs[(i + 2) % 4]);
    }
    helix.rotation.z = .35;
    return {group, update(t, f) { helix.rotation.y = t * .6; a1.emissiveIntensity = .25 + .6 * f; a2.emissiveIntensity = .25 + .6 * f; group.rotation.x = .1 * Math.sin(t * .5); }};
  },
  // waves, SHM, optics, sound, EM waves: a glowing travelling wave ribbon + wavefronts
  wave(T) {
    const group = new T.Group(), N = 220, pos = new Float32Array(N * 3), g = new T.BufferGeometry();
    g.setAttribute('position', new T.BufferAttribute(pos, 3));
    const tube = new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3([new T.Vector3(-5, 0, 0), new T.Vector3(5, 0, 0)]), 200, .08, 10), mat.glow(T, '#5fd0ff'));
    group.add(tube);
    const dots = []; for (let i = 0; i < 9; i++) { const d = new T.Mesh(new T.SphereGeometry(.2, 24, 24), i % 2 ? mat.gold(T) : mat.blue(T)); group.add(d); dots.push(d); }
    const fronts = []; for (let i = 0; i < 4; i++) { const r = new T.Mesh(new T.TorusGeometry(1, .02, 8, 160), new T.MeshBasicMaterial({color: '#ffcf5a', transparent: true, opacity: .6})); r.rotation.y = Math.PI / 2; group.add(r); fronts.push(r); }
    return {group, update(t, f) {
      const pts = []; for (let i = 0; i <= 120; i++) { const x = -5 + i / 12; pts.push(new T.Vector3(x, 1.2 * Math.sin(1.6 * x - 3 * t), .5 * Math.cos(1.6 * x - 3 * t))); }
      tube.geometry.dispose(); tube.geometry = new T.TubeGeometry(new T.CatmullRomCurve3(pts), 240, .08, 10);
      tube.material.emissiveIntensity = 1 + f;
      dots.forEach((d, i) => { const x = -4 + i; d.position.set(x, 1.2 * Math.sin(1.6 * x - 3 * t), .5 * Math.cos(1.6 * x - 3 * t)); });
      fronts.forEach((r, i) => { const k = ((t * .5 + i / 4) % 1); r.position.x = -5 + 10 * k; r.scale.setScalar(.6 + 1.6 * k); r.material.opacity = .7 * (1 - k); });
      group.rotation.set(.25, -.5 + .2 * Math.sin(t * .3), 0); }};
  },
  // maths: glowing 3D surface z = f(x, y) with a gold point riding on it (calculus, functions, vectors, conics)
  surface(T) {
    const group = new T.Group(), S = 60, g = new T.PlaneGeometry(7, 7, S, S);
    const m = new T.MeshPhysicalMaterial({color: '#2f7bff', metalness: .2, roughness: .25, clearcoat: 1, side: T.DoubleSide, emissive: '#0a2a66', emissiveIntensity: .5, wireframe: false, transparent: true, opacity: .92});
    const mesh = new T.Mesh(g, m); mesh.rotation.x = -Math.PI / 2; group.add(mesh);
    const wire = new T.Mesh(g, new T.MeshBasicMaterial({color: '#5fd0ff', wireframe: true, transparent: true, opacity: .25})); wire.rotation.x = -Math.PI / 2; group.add(wire);
    const ball = new T.Mesh(new T.SphereGeometry(.22, 32, 32), mat.glow(T, '#ffcf5a')); group.add(ball);
    const P = g.attributes.position;
    const f = (x, y, t) => .9 * Math.sin(.9 * x + t * .6) * Math.cos(.9 * y - t * .4);
    return {group, update(t, fo) {
      for (let i = 0; i < P.count; i++) P.setZ(i, f(P.getX(i), P.getY(i), t));
      P.needsUpdate = true; g.computeVertexNormals();
      const bx = 2.2 * Math.cos(t * .5), by = 2.2 * Math.sin(t * .5); ball.position.set(bx, f(bx, -by, t) + .22, by);
      ball.material.emissiveIntensity = 1.2 + fo; group.rotation.y = t * .2; group.rotation.x = .35; }};
  },
  // default: glass crystal with orbiting electrons
  crystal(T) {
    const group = new T.Group(), core = new T.Mesh(new T.IcosahedronGeometry(1.6, 0), mat.glass(T)); group.add(core);
    const inner = new T.Mesh(new T.OctahedronGeometry(.8, 0), mat.gold(T)); group.add(inner);
    const spin = rings(T, group, 3, 2.8, ['#ffcf5a', '#5fd0ff']);
    return {group, update(t, f) { core.rotation.set(t * .4, t * .6, 0); inner.rotation.set(-t, t * .8, 0); group.rotation.y = t * .3; spin(t); }};
  },
};
