"""Class 10 Science — Chapter 9: Light – Reflection and Refraction (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "light-reflection-and-refraction",
"class": "10", "subject": "Science", "subject_slug": "science", "number": 9,
"title": "Light – Reflection and Refraction",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-11-28",
"unit": "Unit III · Natural Phenomena",
"description": "CBSE Class 10 Science Chapter 9 notes: reflection by spherical mirrors, image tables, ray diagrams, sign convention, mirror and lens formulae, magnification, laws of refraction, refractive index, the glass slab and power of a lens — with ray diagrams, solved numericals and common mistakes.",
"glance": """
<p>Light travels in straight lines, bounces off shiny surfaces (<b>reflection</b>) and bends when it passes from one medium into another (<b>refraction</b>). This chapter applies those two ideas to curved mirrors and to lenses: where the image forms, how big it is, and whether it is real or virtual. Almost every board paper has one ray diagram and one numerical from here, so learn the image tables, the sign convention and the two formulae thoroughly.</p>
<ul>
  <li>Ray diagrams for a concave mirror and a convex lens for each object position, with the nature of the image.</li>
  <li>Numericals with the mirror formula 1/v + 1/u = 1/f and the lens formula 1/v − 1/u = 1/f, plus magnification.</li>
  <li>The New Cartesian sign convention — the source of most lost marks.</li>
  <li>Laws of refraction, refractive index (n = c/v) and refraction through a glass slab.</li>
  <li>Power of a lens in dioptres, and the uses of concave and convex mirrors.</li>
</ul>
""",
"concepts": [
("Reflection of light — the starting point", """
<p>Light travels in straight lines in a uniform medium, which is why an opaque object casts a sharp shadow. When light strikes a polished surface it is sent back; this is <b>reflection</b>. Every reflecting surface, flat or curved, obeys two laws:</p>
<ol>
  <li>The angle of incidence equals the angle of reflection (∠i = ∠r).</li>
  <li>The incident ray, the normal at the point of incidence and the reflected ray all lie in the same plane.</li>
</ol>
<p>A plane mirror gives an image that is virtual, erect, the same size as the object, as far behind the mirror as the object is in front, and laterally inverted.</p>
"""),
("Spherical mirrors and their terms", """
<p>A spherical mirror is a part of a hollow sphere. If the reflecting surface curves <b>inwards</b> (faces the centre of the sphere) it is a <b>concave</b> mirror; if it bulges <b>outwards</b> it is a <b>convex</b> mirror. Look into the two sides of a shiny steel spoon: the inner (concave) side can give an inverted image, while the outer (convex) side always gives an erect, smaller one.</p>
<ul>
  <li><b>Pole (P)</b> — the centre of the reflecting surface.</li>
  <li><b>Centre of curvature (C)</b> — the centre of the sphere the mirror is part of. It lies in front of a concave mirror and behind a convex mirror. Its distance from P is the <b>radius of curvature (R)</b>.</li>
  <li><b>Principal axis</b> — the straight line through P and C.</li>
  <li><b>Principal focus (F)</b> — for a concave mirror, the point on the axis where rays parallel to the axis actually <b>meet</b> after reflection; for a convex mirror, the point from which they <b>appear to diverge</b>. The distance PF is the <b>focal length (f)</b>.</li>
  <li><b>Aperture</b> — the diameter of the reflecting surface. We consider only mirrors of small aperture.</li>
</ul>
<p>Holding a concave mirror towards the Sun and focusing the bright spot on a sheet of paper makes the paper smoke and catch fire: sunlight is concentrated at the focus. For small-aperture mirrors F lies midway between P and C:</p>
<p class="eq">R = 2f</p>
"""),
("Drawing ray diagrams", """
<p>To locate an image, draw any <b>two</b> of these rays from the top of the object; the image is where they meet (real image) or appear to meet (virtual image):</p>
<ol>
  <li>A ray parallel to the principal axis passes through F after reflection (concave) or appears to come from F (convex).</li>
  <li>A ray through F (concave), or aimed at F (convex), becomes parallel to the axis after reflection.</li>
  <li>A ray through C (concave), or aimed at C (convex), strikes the mirror along the normal and returns along the same path.</li>
  <li>A ray striking the pole obliquely is reflected obliquely, making equal angles with the axis.</li>
</ol>
<p>Put arrows on every ray, and draw virtual images and rays that are traced back as <b>dashed</b> lines.</p>
"""),
("Images formed by a concave mirror", """
<p>Moving a lit candle towards a concave mirror and catching its image on a screen shows that the image changes with the object's position:</p>
<table>
<tr><th>Object at</th><th>Image at</th><th>Size</th><th>Nature</th></tr>
<tr><td>Infinity</td><td>F</td><td>Highly diminished, point-sized</td><td>Real, inverted</td></tr>
<tr><td>Beyond C</td><td>Between F and C</td><td>Diminished</td><td>Real, inverted</td></tr>
<tr><td>At C</td><td>At C</td><td>Same size</td><td>Real, inverted</td></tr>
<tr><td>Between C and F</td><td>Beyond C</td><td>Enlarged</td><td>Real, inverted</td></tr>
<tr><td>At F</td><td>Infinity</td><td>Highly enlarged</td><td>Real, inverted</td></tr>
<tr><td>Between P and F</td><td>Behind the mirror</td><td>Enlarged</td><td>Virtual, erect</td></tr>
</table>
<p><b>Uses:</b> torches, searchlights and vehicle headlights (a bulb at F gives a strong parallel beam); shaving and make-up mirrors (face within F gives an enlarged, erect image); dentists' mirrors; and solar furnaces, which concentrate sunlight.</p>
"""),
("Images formed by a convex mirror", """
<p>Whatever the object's distance, a convex mirror forms a <b>virtual, erect and diminished</b> image behind the mirror, between P and F. For an object at infinity the image is at F and point-sized. Comparing a plane, a concave and a convex mirror shows that the convex mirror lets you see the largest area behind it.</p>
<p><b>Use:</b> rear-view (wing) mirrors in vehicles, because they always give an erect image and, being curved outwards, have a <b>wider field of view</b>.</p>
"""),
("New Cartesian sign convention", """
<p>Numericals need a fixed rule for signs:</p>
<ul>
  <li>The object is placed to the <b>left</b> of the mirror, so light falls from left to right.</li>
  <li>All distances are measured from the <b>pole</b> (or the optical centre of a lens).</li>
  <li>Distances measured in the direction of incident light (to the right) are <b>positive</b>; those against it (to the left) are <b>negative</b>.</li>
  <li>Heights above the principal axis are positive; heights below are negative.</li>
</ul>
<p>So the object distance u is always negative. For a concave mirror f is negative; for a convex mirror f is positive.</p>
"""),
("Mirror formula and magnification", """
<p>The object distance u, image distance v and focal length f are related by the mirror formula (derivation not required):</p>
<p class="eq">1/v + 1/u = 1/f</p>
<p><b>Magnification</b> tells how many times the image is larger than the object:</p>
<p class="eq">m = h′/h = −v/u</p>
<p>A negative m means a real, inverted image; a positive m means a virtual, erect image. |m| &gt; 1 means enlarged and |m| &lt; 1 diminished. A convex mirror always gives a positive m less than 1.</p>
"""),
("Refraction of light", """
<p>Light changes direction when it passes obliquely from one transparent medium into another, because its <b>speed changes</b>. Everyday signs: the bottom of a tank of water looks raised; a coin hidden behind the rim of an empty bowl becomes visible when water is poured in; letters seen through a thick glass slab appear raised; and a pencil dipped slantwise in water appears bent at the surface.</p>
<p><b>Glass slab activity.</b> Trace a rectangular slab, send a ray in at an angle with pins, and join the points. The ray bends <b>towards the normal</b> on entering glass (air → glass) and <b>away from the normal</b> on leaving it (glass → air). The emergent ray is <b>parallel</b> to the incident ray (∠e = ∠i) because the bending at the two opposite, parallel faces is equal and opposite, but it is shifted sideways — a <b>lateral displacement</b>. A ray falling along the normal goes straight through.</p>
<p><b>Laws of refraction:</b></p>
<ol>
  <li>The incident ray, the refracted ray and the normal at the point of incidence lie in the same plane.</li>
  <li><b>Snell's law</b>: for light of a given colour and a given pair of media, the ratio of the sine of the angle of incidence to the sine of the angle of refraction is constant.</li>
</ol>
<p class="eq">sin i / sin r = constant = n₂₁</p>
"""),
("Refractive index", """
<p>The constant in Snell's law is the <b>refractive index</b> of medium 2 with respect to medium 1. It equals the ratio of the speeds of light in the two media:</p>
<p class="eq">n₂₁ = v₁ / v₂ = n₂ / n₁</p>
<p>When medium 1 is vacuum (or, practically, air), we get the <b>absolute refractive index</b> n = c/v, where c = 3 × 10⁸ m s⁻¹. Some values: air 1.0003, ice 1.31, water 1.33, kerosene 1.44, crown glass 1.52, diamond 2.42 — diamond has the highest, so light is slowest in it.</p>
<p>A medium with the larger refractive index is <b>optically denser</b>. Light going from rarer to denser slows down and bends towards the normal. Optical density is not the same as mass density: kerosene is optically denser than water yet floats on it.</p>
"""),
("Spherical lenses and their images", """
<p>A <b>convex lens</b> is thicker at the middle and converges parallel light; a <b>concave lens</b> is thinner at the middle and diverges it. A lens has two centres of curvature and two foci, F₁ (object side) and F₂. The central point is the <b>optical centre O</b>; a ray through it goes straight on. Focusing sunlight with a convex lens burns paper, which shows that the light really meets at F.</p>
<p><b>Ray rules:</b> a ray parallel to the axis passes through F₂ (convex) or appears to come from F₁ (concave); a ray through F₁ (convex), or aimed at F₂ (concave), emerges parallel; a ray through O is undeviated.</p>
<table>
<tr><th>Convex lens: object at</th><th>Image at</th><th>Size and nature</th></tr>
<tr><td>Infinity</td><td>F₂</td><td>Point-sized; real, inverted</td></tr>
<tr><td>Beyond 2F₁</td><td>Between F₂ and 2F₂</td><td>Diminished; real, inverted</td></tr>
<tr><td>At 2F₁</td><td>At 2F₂</td><td>Same size; real, inverted</td></tr>
<tr><td>Between F₁ and 2F₁</td><td>Beyond 2F₂</td><td>Enlarged; real, inverted</td></tr>
<tr><td>At F₁</td><td>Infinity</td><td>Highly enlarged; real, inverted</td></tr>
<tr><td>Between F₁ and O</td><td>Same side as object</td><td>Enlarged; virtual, erect</td></tr>
</table>
<p>A <b>concave lens</b> always gives a virtual, erect, diminished image between F₁ and O, on the object's side (point-sized at F₁ for an object at infinity).</p>
"""),
("Lens formula and magnification", """
<p>With the same sign convention measured from O (f positive for convex, negative for concave):</p>
<p class="eq">1/v − 1/u = 1/f &nbsp;&nbsp;&nbsp; m = h′/h = v/u</p>
<p>Note the minus sign in the lens formula and the absence of a minus sign in the lens magnification — the opposite of the mirror forms.</p>
"""),
("Power of a lens", """
<p>The <b>power</b> of a lens measures how strongly it converges or diverges light. It is the reciprocal of the focal length in metres:</p>
<p class="eq">P = 1/f &nbsp; (f in m; unit: dioptre, D)</p>
<p>1 D is the power of a lens of focal length 1 m. A convex lens has positive power and a concave lens negative power. For lenses placed in contact the powers simply add: P = P₁ + P₂ + P₃ + … — which is how optometrists build up the right correction.</p>
"""),
],
"diagrams": [
("concave-mirror", "Concave mirror with the object between F and C: the image forms beyond C and is real, inverted and enlarged.", """
<svg viewBox="0 0 600 300" role="img" aria-labelledby="t-cm" xmlns="http://www.w3.org/2000/svg">
<title id="t-cm">Ray diagram: concave mirror with object between F and C forming a real, inverted, enlarged image beyond C</title>
<rect width="600" height="300" fill="#ffffff"/>
<g font-family="Inter,Segoe UI,sans-serif">
<line x1="14" y1="140" x2="560" y2="140" stroke="#374151" stroke-width="1.4"/><path d="M472 30 Q488 140 472 250" fill="none" stroke="#111827" stroke-width="3"/><line x1="474.6" y1="38" x2="483.1" y2="30" stroke="#6b7280" stroke-width="1.3"/><line x1="476.4" y1="52" x2="484.9" y2="44" stroke="#6b7280" stroke-width="1.3"/><line x1="477.9" y1="66" x2="486.4" y2="58" stroke="#6b7280" stroke-width="1.3"/><line x1="479.1" y1="80" x2="487.6" y2="72" stroke="#6b7280" stroke-width="1.3"/><line x1="480.1" y1="94" x2="488.6" y2="86" stroke="#6b7280" stroke-width="1.3"/><line x1="480.8" y1="108" x2="489.3" y2="100" stroke="#6b7280" stroke-width="1.3"/><line x1="481.3" y1="122" x2="489.8" y2="114" stroke="#6b7280" stroke-width="1.3"/><line x1="481.5" y1="136" x2="490" y2="128" stroke="#6b7280" stroke-width="1.3"/><line x1="481.4" y1="150" x2="489.9" y2="142" stroke="#6b7280" stroke-width="1.3"/><line x1="481.1" y1="164" x2="489.6" y2="156" stroke="#6b7280" stroke-width="1.3"/><line x1="480.5" y1="178" x2="489" y2="170" stroke="#6b7280" stroke-width="1.3"/><line x1="479.7" y1="192" x2="488.2" y2="184" stroke="#6b7280" stroke-width="1.3"/><line x1="478.6" y1="206" x2="487.1" y2="198" stroke="#6b7280" stroke-width="1.3"/><line x1="477.3" y1="220" x2="485.8" y2="212" stroke="#6b7280" stroke-width="1.3"/><line x1="475.7" y1="234" x2="484.2" y2="226" stroke="#6b7280" stroke-width="1.3"/><line x1="375" y1="100" x2="478.9" y2="100" stroke="#c2410c" stroke-width="2"/><path d="M436.7 100 L427.7 103.8 L427.7 96.2 Z" fill="#c2410c"/><line x1="478.9" y1="100" x2="230" y2="243" stroke="#c2410c" stroke-width="2"/><path d="M412.4 138.2 L418.3 130.5 L422 137 Z" fill="#c2410c"/><line x1="375" y1="100" x2="475.8" y2="220" stroke="#c2410c" stroke-width="2"/><path d="M453.5 193.4 L444.8 189 L450.6 184.1 Z" fill="#c2410c"/><line x1="475.8" y1="220" x2="230" y2="220" stroke="#c2410c" stroke-width="2"/><path d="M378.7 220 L387.7 216.2 L387.7 223.8 Z" fill="#c2410c"/><line x1="375" y1="140" x2="375" y2="106" stroke="#1d4ed8" stroke-width="3"/><path d="M375 100 L370 110 L380 110 Z" fill="#1d4ed8"/><line x1="270" y1="140" x2="270" y2="214" stroke="#15803d" stroke-width="3"/><path d="M270 220 L265 210 L275 210 Z" fill="#15803d"/><circle cx="410" cy="140" r="3" fill="#374151"/><circle cx="340" cy="140" r="3" fill="#374151"/><circle cx="480" cy="140" r="3" fill="#374151"/><text x="340" y="158" font-size="13" text-anchor="middle" font-weight="700" fill="#1f2937">C</text><text x="410" y="158" font-size="13" text-anchor="middle" font-weight="700" fill="#1f2937">F</text><text x="498" y="158" font-size="13" font-weight="700" fill="#1f2937">P</text><text x="375" y="92" font-size="13" text-anchor="middle" font-weight="700" fill="#1d4ed8">A</text><text x="373" y="158" font-size="13" text-anchor="end" font-weight="700" fill="#1d4ed8">B</text><text x="270" y="240" font-size="13" text-anchor="middle" font-weight="700" fill="#15803d">A′</text><text x="270" y="132" font-size="13" text-anchor="middle" font-weight="700" fill="#15803d">B′</text><text x="14" y="24" font-size="13" font-weight="700" fill="#1f2937">Concave mirror · object AB between F and C</text><text x="14" y="42" font-size="13" fill="#1f2937">Image A′B′ beyond C: real, inverted, enlarged</text><text x="14" y="272" font-size="12" fill="#4b5563">Ray 1: parallel to axis → reflects through F</text><text x="14" y="290" font-size="12" fill="#4b5563">Ray 2: through F → reflects parallel to axis</text><text x="586" y="290" font-size="12" text-anchor="end" fill="#4b5563">principal axis</text>
</g>
</svg>
"""),
("convex-mirror", "Convex mirror: the reflected rays only appear to meet behind the mirror, giving a virtual, erect, diminished image between P and F.", """
<svg viewBox="0 0 680 280" role="img" aria-labelledby="t-vm" xmlns="http://www.w3.org/2000/svg">
<title id="t-vm">Ray diagram: convex mirror forming a virtual, erect, diminished image behind the mirror</title>
<rect width="680" height="280" fill="#ffffff"/>
<g font-family="Inter,Segoe UI,sans-serif">
<line x1="14" y1="150" x2="660" y2="150" stroke="#374151" stroke-width="1.4"/><path d="M308 40 Q292 150 308 260" fill="none" stroke="#111827" stroke-width="3"/><line x1="308.4" y1="48" x2="316.9" y2="40" stroke="#6b7280" stroke-width="1.3"/><line x1="306.6" y1="62" x2="315.1" y2="54" stroke="#6b7280" stroke-width="1.3"/><line x1="305.1" y1="76" x2="313.6" y2="68" stroke="#6b7280" stroke-width="1.3"/><line x1="303.9" y1="90" x2="312.4" y2="82" stroke="#6b7280" stroke-width="1.3"/><line x1="302.9" y1="104" x2="311.4" y2="96" stroke="#6b7280" stroke-width="1.3"/><line x1="302.2" y1="118" x2="310.7" y2="110" stroke="#6b7280" stroke-width="1.3"/><line x1="301.7" y1="132" x2="310.2" y2="124" stroke="#6b7280" stroke-width="1.3"/><line x1="301.5" y1="146" x2="310" y2="138" stroke="#6b7280" stroke-width="1.3"/><line x1="301.6" y1="160" x2="310.1" y2="152" stroke="#6b7280" stroke-width="1.3"/><line x1="301.9" y1="174" x2="310.4" y2="166" stroke="#6b7280" stroke-width="1.3"/><line x1="302.5" y1="188" x2="311" y2="180" stroke="#6b7280" stroke-width="1.3"/><line x1="303.3" y1="202" x2="311.8" y2="194" stroke="#6b7280" stroke-width="1.3"/><line x1="304.4" y1="216" x2="312.9" y2="208" stroke="#6b7280" stroke-width="1.3"/><line x1="305.7" y1="230" x2="314.2" y2="222" stroke="#6b7280" stroke-width="1.3"/><line x1="307.3" y1="244" x2="315.8" y2="236" stroke="#6b7280" stroke-width="1.3"/><line x1="140" y1="100" x2="301.7" y2="100" stroke="#c2410c" stroke-width="2"/><path d="M225.3 100 L216.3 103.8 L216.3 96.2 Z" fill="#c2410c"/><line x1="301.7" y1="100" x2="190" y2="28.7" stroke="#c2410c" stroke-width="2"/><path d="M236.5 58.4 L246.1 60 L242 66.4 Z" fill="#c2410c"/><line x1="301.7" y1="100" x2="380" y2="150" stroke="#c2410c" stroke-width="1.6" stroke-dasharray="6 4"/><line x1="140" y1="100" x2="300.4" y2="125" stroke="#c2410c" stroke-width="2"/><path d="M208.6 110.7 L199.1 113 L200.3 105.6 Z" fill="#c2410c"/><path d="M196.5 108.8 L206 106.5 L204.8 113.9 Z" fill="#c2410c"/><line x1="300.4" y1="125" x2="460" y2="150" stroke="#c2410c" stroke-width="1.6" stroke-dasharray="6 4"/><line x1="140" y1="150" x2="140" y2="106" stroke="#1d4ed8" stroke-width="3"/><path d="M140 100 L135 110 L145 110 Z" fill="#1d4ed8"/><line x1="353.3" y1="150" x2="353.3" y2="139.3" stroke="#15803d" stroke-width="2.5" stroke-dasharray="5 3"/><path d="M353.3 133.3 L348.3 143.3 L358.3 143.3 Z" fill="#15803d"/><circle cx="300" cy="150" r="3" fill="#374151"/><circle cx="380" cy="150" r="3" fill="#374151"/><circle cx="460" cy="150" r="3" fill="#374151"/><text x="290" y="168" font-size="13" text-anchor="end" font-weight="700" fill="#1f2937">P</text><text x="380" y="168" font-size="13" text-anchor="middle" font-weight="700" fill="#1f2937">F</text><text x="460" y="168" font-size="13" text-anchor="middle" font-weight="700" fill="#1f2937">C</text><text x="140" y="168" font-size="13" text-anchor="middle" font-weight="700" fill="#1d4ed8">Object</text><line x1="353.3" y1="154" x2="383.3" y2="194" stroke="#6b7280" stroke-width="1"/><text x="387.3" y="202" font-size="13" font-weight="700" fill="#15803d">Image (virtual, erect, diminished)</text><text x="387.3" y="220" font-size="13" fill="#15803d">between P and F, behind the mirror</text><text x="14" y="24" font-size="13" font-weight="700" fill="#1f2937">Convex mirror · object anywhere in front</text><text x="14" y="270" font-size="12" fill="#4b5563">Dashed lines: reflected rays traced back — they only appear to meet</text>
</g>
</svg>
"""),
("glass-slab", "Refraction through a rectangular glass slab: bending towards the normal on entry, away on exit; emergent ray parallel to the incident ray.", """
<svg viewBox="0 0 600 400" role="img" aria-labelledby="t-gs" xmlns="http://www.w3.org/2000/svg">
<title id="t-gs">Refraction through a rectangular glass slab: the emergent ray is parallel to the incident ray but laterally displaced</title>
<rect width="600" height="400" fill="#ffffff"/>
<g font-family="Inter,Segoe UI,sans-serif">
<rect x="150" y="130" width="300" height="120" fill="#dbeafe" fill-opacity=".7" stroke="#1e3a8a" stroke-width="2"/><line x1="250" y1="60" x2="250" y2="200" stroke="#6b7280" stroke-width="1.3" stroke-dasharray="6 4"/><line x1="314.1" y1="190" x2="314.1" y2="312" stroke="#6b7280" stroke-width="1.3" stroke-dasharray="6 4"/><line x1="250" y1="130" x2="415" y2="295" stroke="#9ca3af" stroke-width="1.5" stroke-dasharray="6 4"/><line x1="165" y1="45" x2="250" y2="130" stroke="#c2410c" stroke-width="2"/><path d="M214.9 94.9 L205.9 91.2 L211.2 85.9 Z" fill="#c2410c"/><line x1="250" y1="130" x2="314.1" y2="250" stroke="#c2410c" stroke-width="2"/><path d="M284.2 194 L276.6 187.8 L283.3 184.2 Z" fill="#c2410c"/><line x1="314.1" y1="250" x2="394.1" y2="330" stroke="#c2410c" stroke-width="2"/><path d="M361.3 297.2 L352.3 293.5 L357.6 288.1 Z" fill="#c2410c"/><line x1="314.1" y1="250" x2="342.1" y2="222.1" stroke="#7c3aed" stroke-width="2.2"/><path d="M250 100 A30 30 0 0 0 228.8 108.8" fill="none" stroke="#111827" stroke-width="1.4"/><text x="238" y="94" font-size="14" text-anchor="middle" font-weight="700" fill="#111827">i</text><path d="M250 164 A34 34 0 0 0 266 160" fill="none" stroke="#111827" stroke-width="1.4"/><text x="259" y="180" font-size="14" text-anchor="middle" font-weight="700" fill="#111827">r</text><path d="M314.1 220 A30 30 0 0 0 300 223.5" fill="none" stroke="#111827" stroke-width="1.4"/><text x="305.1" y="214" font-size="14" text-anchor="middle" font-weight="700" fill="#111827">r</text><path d="M314.1 280 A30 30 0 0 0 335.4 271.2" fill="none" stroke="#111827" stroke-width="1.4"/><text x="327.1" y="294" font-size="14" text-anchor="middle" font-weight="700" fill="#111827">e</text><text x="14" y="24" font-size="13" font-weight="700" fill="#1f2937">Refraction through a rectangular glass slab</text><text x="157" y="49" font-size="13" text-anchor="end" fill="#1f2937">Incident ray</text><line x1="270" y1="166" x2="470" y2="110" stroke="#6b7280" stroke-width="1"/><text x="474" y="106" font-size="13" fill="#1f2937">Refracted ray</text><text x="400.1" y="334" font-size="13" fill="#1f2937">Emergent ray</text><text x="254" y="56" font-size="12" text-anchor="middle" fill="#4b5563">Normal</text><text x="314.1" y="326" font-size="12" text-anchor="middle" fill="#4b5563">Normal</text><line x1="328.1" y1="236" x2="470" y2="220" stroke="#6b7280" stroke-width="1"/><text x="474" y="216" font-size="13" font-weight="700" fill="#7c3aed">Lateral</text><text x="474" y="232" font-size="13" font-weight="700" fill="#7c3aed">displacement</text><line x1="411" y1="291" x2="470" y2="282" stroke="#6b7280" stroke-width="1"/><text x="474" y="278" font-size="12" fill="#4b5563">Incident ray</text><text x="474" y="293" font-size="12" fill="#4b5563">produced</text><text x="158" y="152" font-size="13" font-weight="700" fill="#1e3a8a">Glass</text><text x="158" y="120" font-size="13" fill="#4b5563">Air</text><text x="158" y="272" font-size="13" fill="#4b5563">Air</text><text x="14" y="388" font-size="12" fill="#4b5563">∠i = ∠e: the emergent ray is parallel to the incident ray</text>
</g>
</svg>
"""),
("convex-lens", "Convex lens with the object between F₁ and 2F₁: real, inverted, enlarged image beyond 2F₂.", """
<svg viewBox="0 0 640 290" role="img" aria-labelledby="t-xl" xmlns="http://www.w3.org/2000/svg">
<title id="t-xl">Ray diagram: convex lens with object between F1 and 2F1 forming a real, inverted, enlarged image beyond 2F2</title>
<rect width="640" height="290" fill="#ffffff"/>
<g font-family="Inter,Segoe UI,sans-serif">
<line x1="14" y1="135" x2="626" y2="135" stroke="#374151" stroke-width="1.4"/><path d="M300 38 Q324 135 300 232 Q276 135 300 38 Z" fill="#dbeafe" fill-opacity=".75" stroke="#1e3a8a" stroke-width="2"/><line x1="195" y1="95" x2="300" y2="95" stroke="#c2410c" stroke-width="2"/><path d="M257.2 95 L248.2 98.8 L248.2 91.2 Z" fill="#c2410c"/><line x1="300" y1="95" x2="560" y2="243.6" stroke="#c2410c" stroke-width="2"/><path d="M377.4 139.2 L367.7 138 L371.5 131.5 Z" fill="#c2410c"/><line x1="195" y1="95" x2="560" y2="234" stroke="#c2410c" stroke-width="2"/><path d="M257 118.6 L247.2 118.9 L249.9 111.9 Z" fill="#c2410c"/><path d="M409.2 176.6 L399.4 176.9 L402.1 169.9 Z" fill="#c2410c"/><line x1="195" y1="135" x2="195" y2="101" stroke="#1d4ed8" stroke-width="3"/><path d="M195 95 L190 105 L200 105 Z" fill="#1d4ed8"/><line x1="510" y1="135" x2="510" y2="209" stroke="#15803d" stroke-width="3"/><path d="M510 215 L505 205 L515 205 Z" fill="#15803d"/><circle cx="160" cy="135" r="3" fill="#374151"/><text x="160" y="154" font-size="13" text-anchor="middle" font-weight="700" fill="#1f2937">2F₁</text><circle cx="230" cy="135" r="3" fill="#374151"/><text x="230" y="154" font-size="13" text-anchor="middle" font-weight="700" fill="#1f2937">F₁</text><circle cx="370" cy="135" r="3" fill="#374151"/><text x="370" y="154" font-size="13" text-anchor="middle" font-weight="700" fill="#1f2937">F₂</text><circle cx="440" cy="135" r="3" fill="#374151"/><text x="440" y="154" font-size="13" text-anchor="middle" font-weight="700" fill="#1f2937">2F₂</text><text x="282" y="154" font-size="13" text-anchor="end" font-weight="700" fill="#1f2937">O</text><text x="195" y="87" font-size="13" text-anchor="middle" font-weight="700" fill="#1d4ed8">A</text><text x="195" y="154" font-size="13" text-anchor="middle" font-weight="700" fill="#1d4ed8">B</text><text x="510" y="235" font-size="13" text-anchor="middle" font-weight="700" fill="#15803d">A′</text><text x="510" y="127" font-size="13" text-anchor="middle" font-weight="700" fill="#15803d">B′</text><text x="626" y="24" font-size="13" text-anchor="end" font-weight="700" fill="#1f2937">Convex lens · object AB between F₁ and 2F₁</text><text x="626" y="42" font-size="13" text-anchor="end" fill="#1f2937">Image A′B′ beyond 2F₂: real, inverted, enlarged</text><text x="14" y="262" font-size="12" fill="#4b5563">Ray 1: parallel to axis → passes through F₂</text><text x="14" y="280" font-size="12" fill="#4b5563">Ray 2: through optical centre O → goes straight on</text>
</g>
</svg>
"""),
("concave-lens", "Concave lens: virtual, erect, diminished image between F₁ and O, for any object position.", """
<svg viewBox="0 0 600 280" role="img" aria-labelledby="t-vl" xmlns="http://www.w3.org/2000/svg">
<title id="t-vl">Ray diagram: concave lens forming a virtual, erect, diminished image between F1 and the optical centre</title>
<rect width="600" height="280" fill="#ffffff"/>
<g font-family="Inter,Segoe UI,sans-serif">
<line x1="14" y1="155" x2="586" y2="155" stroke="#374151" stroke-width="1.4"/><path d="M300 62 L340 62 Q326 155 340 248 L300 248 Q314 155 300 62 Z" fill="#dbeafe" fill-opacity=".75" stroke="#1e3a8a" stroke-width="2"/><line x1="200" y1="115" x2="320" y2="115" stroke="#c2410c" stroke-width="2"/><path d="M270.5 115 L261.5 118.8 L261.5 111.2 Z" fill="#c2410c"/><line x1="320" y1="115" x2="490" y2="30" stroke="#c2410c" stroke-width="2"/><path d="M417.5 66.2 L411.2 73.6 L407.8 66.9 Z" fill="#c2410c"/><line x1="320" y1="115" x2="240" y2="155" stroke="#c2410c" stroke-width="1.6" stroke-dasharray="6 4"/><line x1="200" y1="115" x2="490" y2="211.7" stroke="#c2410c" stroke-width="2"/><path d="M252.3 132.4 L242.5 133.2 L244.9 126 Z" fill="#c2410c"/><path d="M417.8 187.6 L408 188.3 L410.4 181.2 Z" fill="#c2410c"/><line x1="200" y1="155" x2="200" y2="121" stroke="#1d4ed8" stroke-width="3"/><path d="M200 115 L195 125 L205 125 Z" fill="#1d4ed8"/><line x1="272" y1="155" x2="272" y2="145" stroke="#15803d" stroke-width="2.5" stroke-dasharray="5 3"/><path d="M272 139 L267 149 L277 149 Z" fill="#15803d"/><circle cx="160" cy="155" r="3" fill="#374151"/><text x="160" y="174" font-size="13" text-anchor="middle" font-weight="700" fill="#1f2937">2F₁</text><circle cx="240" cy="155" r="3" fill="#374151"/><text x="240" y="174" font-size="13" text-anchor="middle" font-weight="700" fill="#1f2937">F₁</text><circle cx="400" cy="155" r="3" fill="#374151"/><text x="400" y="174" font-size="13" text-anchor="middle" font-weight="700" fill="#1f2937">F₂</text><circle cx="480" cy="155" r="3" fill="#374151"/><text x="480" y="174" font-size="13" text-anchor="middle" font-weight="700" fill="#1f2937">2F₂</text><text x="346" y="147" font-size="13" font-weight="700" fill="#1f2937">O</text><text x="200" y="107" font-size="13" text-anchor="middle" font-weight="700" fill="#1d4ed8">Object</text><line x1="270" y1="158" x2="236" y2="191" stroke="#6b7280" stroke-width="1"/><text x="20" y="207" font-size="13" font-weight="700" fill="#15803d">Image: virtual, erect, diminished,</text><text x="20" y="224" font-size="13" fill="#15803d">between F₁ and O (same side as object)</text><text x="14" y="24" font-size="13" font-weight="700" fill="#1f2937">Concave lens · object anywhere in front</text><text x="14" y="270" font-size="12" fill="#4b5563">Dashed line: refracted ray traced back to F₁</text>
</g>
</svg>
"""),
],
"formulas": [
("Laws of reflection", "∠i = ∠r; incident ray, normal, reflected ray in one plane", "i = 35° → r = 35°"),
("Radius and focal length", "R = 2f", "R = 40 cm → f = 20 cm"),
("Mirror formula", "1/v + 1/u = 1/f", "u = −30 cm, f = −20 cm → v = −60 cm"),
("Magnification (mirror)", "m = h′/h = −v/u", "v = −60, u = −30 → m = −2 (real, inverted)"),
("Snell's law", "sin i / sin r = n₂₁ (constant)", "air → glass: n₂₁ ≈ 1.5"),
("Absolute refractive index", "n = c / v", "v = 2 × 10⁸ m/s → n = 1.5"),
("Relative refractive index", "n₂₁ = n₂/n₁ = v₁/v₂", "glass w.r.t. water = 1.50/1.33 ≈ 1.13"),
("Lens formula", "1/v − 1/u = 1/f", "u = −30 cm, f = +20 cm → v = +60 cm"),
("Magnification (lens)", "m = h′/h = v/u", "v = +60, u = −30 → m = −2"),
("Power of a lens", "P = 1/f (f in metres), unit D", "f = +25 cm = 0.25 m → P = +4 D"),
("Lenses in contact", "P = P₁ + P₂ + …", "+2.0 D and +0.25 D → +2.25 D"),
],
"worked": [
("The refractive index of diamond is 2.42. What does this mean? (1 mark)", """
<p class="ans">Light travels <b>2.42 times faster in vacuum</b> than in diamond: c/v = 2.42, so v = (3 × 10⁸)/2.42 ≈ <b>1.24 × 10⁸ m/s</b>.</p>
"""),
("Light enters glass of refractive index 1.50 from air. Find its speed in glass. Also find the refractive index of glass with respect to water (n of water = 1.33). (2 marks)", """
<ol>
<li>n = c/v → v = c/n = (3 × 10⁸)/1.50 = <b>2 × 10⁸ m/s</b>.</li>
<li>n(glass w.r.t. water) = n(glass)/n(water) = 1.50/1.33 ≈ <b>1.13</b>.</li>
</ol>
"""),
("An object 4 cm tall is placed 18 cm in front of a concave mirror of focal length 12 cm. Find the position, size and nature of the image. (3 marks)", """
<ol>
<li>Sign convention: u = −18 cm, f = −12 cm, h = +4 cm.</li>
<li>1/v = 1/f − 1/u = −1/12 + 1/18 = (−3 + 2)/36 = −1/36 → <b>v = −36 cm</b>.</li>
<li>m = −v/u = −(−36)/(−18) = <b>−2</b>, so h′ = m × h = −8 cm.</li>
</ol>
<p class="ans">The image is <b>36 cm in front of the mirror</b>, <b>8 cm tall</b>, <b>real, inverted and enlarged</b>. (Check: the object is between F (12 cm) and C (24 cm), so the image should lie beyond C — and 36 cm is beyond 24 cm.)</p>
"""),
("A concave mirror forms a real image three times the size of an object placed 10 cm in front of it. Find the image distance and the focal length. (3 marks)", """
<ol>
<li>A real image is inverted, so m = −3. With u = −10 cm: m = −v/u → −3 = −v/(−10) → <b>v = −30 cm</b>.</li>
<li>1/f = 1/v + 1/u = −1/30 − 1/10 = −4/30 → <b>f = −7.5 cm</b>.</li>
</ol>
<p class="ans">The image is 30 cm in front of the mirror and the focal length is 7.5 cm (concave, so f = −7.5 cm). Check: the object (10 cm) is between F (7.5 cm) and C (15 cm), so an enlarged real image beyond C is expected.</p>
"""),
("A convex mirror used as a rear-view mirror has a radius of curvature of 4.0 m. A car is 6.0 m behind it. Find the position and magnification of its image. (3 marks)", """
<ol>
<li>f = R/2 = +2.0 m (convex mirror: f positive); u = −6.0 m.</li>
<li>1/v = 1/f − 1/u = 1/2 + 1/6 = 4/6 → <b>v = +1.5 m</b>.</li>
<li>m = −v/u = −(1.5)/(−6.0) = <b>+0.25</b>.</li>
</ol>
<p class="ans">The image is 1.5 m behind the mirror, <b>virtual, erect</b> and one-quarter the size of the car.</p>
"""),
("A 5 cm tall object is placed 30 cm from a convex lens of focal length 20 cm. Find the position, size and nature of the image, and the power of the lens. (3 marks)", """
<ol>
<li>u = −30 cm, f = +20 cm, h = +5 cm.</li>
<li>1/v = 1/f + 1/u = 1/20 − 1/30 = (3 − 2)/60 = 1/60 → <b>v = +60 cm</b>.</li>
<li>m = v/u = 60/(−30) = <b>−2</b>, so h′ = −10 cm.</li>
<li>P = 1/f = 1/0.20 m = <b>+5 D</b>.</li>
</ol>
<p class="ans">The image is 60 cm on the other side of the lens, 10 cm tall, <b>real, inverted and enlarged</b>; the lens has a power of +5 D.</p>
"""),
("A lens has a power of −2.5 D. Find its focal length and name the lens. If it is placed in contact with a lens of power +4.0 D, what is the focal length of the combination? (2 marks)", """
<ol>
<li>f = 1/P = 1/(−2.5) = −0.4 m = <b>−40 cm</b>; negative focal length → <b>concave (diverging) lens</b>.</li>
<li>P = +4.0 + (−2.5) = +1.5 D → f = 1/1.5 m ≈ <b>+0.67 m (66.7 cm)</b>, a converging combination.</li>
</ol>
"""),
("(a) State the two laws of refraction. (b) An object is placed 10 cm from a convex lens of focal length 15 cm. Find the position, nature and magnification of the image. (c) Name a device that uses this arrangement. (5 marks)", """
<p><b>(a)</b> (i) The incident ray, the refracted ray and the normal at the point of incidence lie in one plane. (ii) For a given pair of media and light of a given colour, sin i / sin r is constant (Snell's law); the constant is the refractive index of the second medium with respect to the first.</p>
<p><b>(b)</b></p>
<ol>
<li>u = −10 cm, f = +15 cm.</li>
<li>1/v = 1/f + 1/u = 1/15 − 1/10 = (2 − 3)/30 = −1/30 → <b>v = −30 cm</b>.</li>
<li>m = v/u = (−30)/(−10) = <b>+3</b>.</li>
</ol>
<p class="ans">The image is 30 cm from the lens on the <b>same side as the object</b>; it is <b>virtual, erect</b> and three times enlarged (object between F₁ and O).</p>
<p><b>(c)</b> A <b>magnifying glass</b> (simple microscope) — the object is held within the focal length to see an enlarged, erect image.</p>
"""),
],
"mistakes": [
("Wrong sign for u", "u = +20 cm for an object 20 cm in front of a mirror or lens.", "Real objects are on the left: u is always negative, u = −20 cm."),
("Swapping the formulae", "1/v + 1/u = 1/f for a lens, or m = −v/u for a lens.", "Mirror: 1/v + 1/u = 1/f, m = −v/u. Lens: 1/v − 1/u = 1/f, m = v/u."),
("Focal length in cm in P = 1/f", "f = 25 cm, so P = 1/25 = 0.04 D.", "Convert to metres first: P = 1/0.25 m = +4 D."),
("Wrong sign of f", "Taking f positive for a concave mirror or a concave lens.", "Concave mirror and concave lens: f negative. Convex mirror and convex lens: f positive."),
("Careless ray diagrams", "Rays without arrows; virtual image drawn with solid lines.", "Arrow on every ray; virtual images and traced-back rays dashed; state the nature of the image."),
("Direction of bending", "Light leaving glass for air bends towards the normal.", "Rarer → denser: towards the normal. Denser → rarer: away from the normal."),
("Optical vs mass density", "Kerosene has a higher refractive index, so it is heavier than water.", "Optical density is about the speed of light, not mass per volume; kerosene is optically denser but floats on water."),
],
"revision": [
"Laws of reflection hold for every mirror: ∠i = ∠r, and all three lines in one plane.",
"Concave mirror: reflecting surface curves inwards, f negative. Convex mirror: bulges outwards, f positive.",
"R = 2f for mirrors of small aperture; F is midway between P and C.",
"Concave mirror gives a virtual, erect, enlarged image only when the object is between P and F.",
"Convex mirror always: virtual, erect, diminished, between P and F behind the mirror.",
"Concave mirror uses: torch, headlight, shaving mirror, dentist's mirror, solar furnace. Convex mirror: rear-view mirror (wider field of view).",
"Sign convention: distances from the pole/optical centre; along incident light +, against −; u always negative.",
"Mirror: 1/v + 1/u = 1/f, m = −v/u. Lens: 1/v − 1/u = 1/f, m = v/u.",
"Negative m → real and inverted; positive m → virtual and erect.",
"Refraction happens because light changes speed in a new medium.",
"Snell's law: sin i / sin r = constant = refractive index n₂₁.",
"n = c/v; n₂₁ = n₂/n₁ = v₁/v₂. Diamond 2.42 is highest; water 1.33; crown glass 1.52.",
"Glass slab: emergent ray parallel to incident ray (∠i = ∠e) but laterally displaced.",
"Convex lens: virtual, erect, enlarged image only for object between F₁ and O (magnifying glass).",
"Concave lens always: virtual, erect, diminished, between F₁ and O.",
"P = 1/f (f in metres); 1 D = 1 m⁻¹; convex +, concave −; powers in contact add.",
],
"practice": [
("chapters/light-optics-10.html", "Light – Reflection & Refraction quiz"),
("cbse-class-10-science-mock-tests.html", "Class 10 Science mock tests"),
("virtual-labs/physics/17-concave-mirror-image-formation.html", "Virtual lab: concave mirror images"),
("virtual-labs/physics/15-convex-lens-image-formation.html", "Virtual lab: convex lens images"),
("virtual-labs/physics/14-refraction-through-a-glass-slab.html", "Virtual lab: refraction through a glass slab"),
("formula-board/", "Formula Board revision cards"),
],
}
