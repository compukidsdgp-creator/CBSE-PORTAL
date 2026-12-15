"""Class 12 Physics — Chapter 10: Wave Optics (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "wave-optics",
"class": "12", "subject": "Physics", "subject_slug": "physics", "number": 10,
"title": "Wave Optics",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit VI · Optics",
"description": "CBSE Class 12 Physics Chapter 10 notes: wavefronts and Huygens' principle, laws of reflection and refraction proved with wavefronts, coherent sources, Young's double-slit experiment and fringe width, single-slit diffraction and the width of the central maximum — with diagrams, solved numericals and common mistakes.",
"glance": """
<p>Ray optics tells us where light goes; wave optics tells us why. Light is treated as a wave that spreads out by Huygens' principle. This one idea gives the laws of reflection and refraction, and it correctly predicts that light travels slower in a denser medium. When two coherent waves overlap they interfere, giving the equally spaced fringes of Young's experiment. When light passes a narrow slit it spreads, giving a wide, bright central band with weak bands on either side.</p>
<ul>
  <li>Huygens' principle, and the proof of Snell's law or the law of reflection from it, with a wavefront diagram.</li>
  <li>The shape of the wavefront after a lens, prism or mirror, or from a very distant source.</li>
  <li>Fringe width β = λD/d: numericals, and how β changes with λ, D, d or the medium.</li>
  <li>Coherent sources, why they are needed, and the intensity at a given path difference.</li>
  <li>Single-slit diffraction: central maximum of angular width 2λ/a, the intensity graph, and how it differs from interference.</li>
</ul>
""",
"concepts": [
("From rays to waves", """
<p>Two pictures of light competed for over a century. In the <b>corpuscular model</b> of Descartes, later developed by Newton, light is a stream of tiny particles. It could explain refraction, but only if light travelled <b>faster</b> in the denser medium. In 1678 <b>Huygens</b> put forward the <b>wave theory</b>, which also explains refraction but needs light to travel <b>slower</b> in the denser medium.</p>
<p>Two experiments settled the matter. Young's interference experiment (1801) showed that light behaves as a wave, and Foucault's measurement (1850) showed that light is slower in water than in air. Maxwell later identified the wave as electromagnetic, so it needs no material medium. Ray optics still works well in daily life because the wavelength of light (about 400–700 nm) is tiny compared with lenses, mirrors and windows.</p>
"""),
("Wavefronts and rays", """
<p>A <b>wavefront</b> is a surface on which all points oscillate <b>in the same phase</b>. The speed with which it moves outwards from the source is the speed of the wave. Energy travels <b>perpendicular to the wavefront</b>, so a ray is simply a line drawn normal to the wavefronts.</p>
<ul>
  <li><b>Spherical wavefront:</b> from a point source sending waves uniformly in all directions (Fig. 1a).</li>
  <li><b>Plane wavefront:</b> a small part of a very large sphere is almost flat, so light from a very distant source, such as a star, reaches us as a plane wave (Fig. 1b).</li>
  <li><b>Cylindrical wavefront:</b> from a line source, such as a long narrow slit.</li>
</ul>
"""),
("Huygens' principle", """
<p>If we know the wavefront at one instant, Huygens' principle lets us find it at any later time:</p>
<ol>
  <li>Every point of a wavefront acts as a source of a secondary disturbance. The <b>secondary wavelets</b> from these points spread out in all directions with the speed of the wave in that medium.</li>
  <li>The common tangent to these wavelets in the forward direction, called the <b>forward envelope</b>, is the new position of the wavefront.</li>
</ol>
<p>To use it, draw a sphere of radius vτ from each point of the wavefront at t = 0, then draw the surface that touches all of them (Fig. 1c). The same drawing also gives a backward envelope, but no such <b>backwave</b> is seen. Huygens assumed that the wavelets have their greatest amplitude in the forward direction and zero amplitude backwards.</p>
"""),
("Refraction of a plane wave: proof of Snell's law", """
<p>Let a surface separate medium 1 (wave speed v₁) from medium 2 (wave speed v₂). A plane wavefront AB reaches it at angle of incidence i (Fig. 2). The end A touches the surface first. Let τ be the time the wave takes to travel from B to C, so <b>BC = v₁τ</b>.</p>
<p>In the same time the secondary wavelet from A spreads into medium 2 as a sphere of radius v₂τ. Draw the tangent CE from C to this sphere: it touches at E, so <b>AE = v₂τ</b>, and CE is the refracted wavefront. The angle between a wavefront and the surface equals the angle between the ray and the normal, so ∠BAC = i and ∠ECA = r. In the right-angled triangles ABC and AEC,</p>
<p class="eq">sin i = BC/AC = v₁τ/AC, &nbsp;&nbsp; sin r = AE/AC = v₂τ/AC</p>
<p class="eq">sin i / sin r = v₁/v₂</p>
<p>The ratio does not depend on i. With n₁ = c/v₁ and n₂ = c/v₂ (c is the speed of light in vacuum), v₁/v₂ = n₂/n₁ and we get Snell's law:</p>
<p class="eq">n₁ sin i = n₂ sin r</p>
<p>Also, the incident ray, the refracted ray and the normal all lie in the plane of the figure, which is the other law of refraction. If the ray bends <b>towards</b> the normal (r &lt; i), then v₂ &lt; v₁: the wave theory says light is <b>slower</b> in the denser medium, as experiment confirms.</p>
"""),
("What changes in refraction: speed and wavelength, not frequency", """
<p>If λ₁ and λ₂ are the wavelengths in the two media, then when a crest from B has reached C (BC = λ₁), the crest from A has reached E (AE = λ₂). So</p>
<p class="eq">λ₁/λ₂ = BC/AE = v₁/v₂ &nbsp;⇒&nbsp; v₁/λ₁ = v₂/λ₂ = ν</p>
<p>The <b>frequency ν is unchanged</b>; speed and wavelength are reduced in the same ratio in a denser medium: v = c/n and λ = λ₀/n, where λ₀ is the wavelength in vacuum. The reason is that light interacts with the atoms of the medium, which oscillate at the frequency of the incoming wave and re-emit light of that same frequency. So both the reflected and the refracted light have the incident frequency.</p>
<p>A lower speed does <b>not</b> mean that the wave carries less energy. The energy carried depends on the amplitude of the wave, not on its speed.</p>
<p><b>Going to a rarer medium (v₂ &gt; v₁).</b> The same construction gives r &gt; i, so the ray bends away from the normal. When sin i = n₂/n₁, r = 90°; this i is the critical angle i<sub>c</sub>. For i &gt; i<sub>c</sub> no refracted wavefront can be drawn and the wave is totally internally reflected.</p>
"""),
("Reflection of a plane wave", """
<p>Let a plane wavefront AB strike a plane reflecting surface at angle i (Fig. 3). If τ is the time taken from B to C, then BC = vτ. In that time the wavelet from A, which stays in the <b>same medium</b>, has radius AE = vτ. The tangent CE from C is the reflected wavefront.</p>
<p>In triangles ABC and CEA: AE = BC = vτ, side AC is common, and the angles at B and E are 90°. So the triangles are <b>congruent (RHS)</b>, and the angles they make with the surface are equal:</p>
<p class="eq">∠BAC = ∠ECA &nbsp;⇒&nbsp; i = r</p>
<p>This is the <b>law of reflection</b>.</p>
"""),
("Wavefronts through a prism, a lens and a mirror", """
<ul>
  <li><b>Thin prism:</b> light is slower in glass. The lower part of the wavefront passes through the greatest thickness and is delayed the most, so the plane wavefront comes out <b>tilted</b>, still plane (Fig. 1d).</li>
  <li><b>Convex lens:</b> the central part crosses the thickest glass and is delayed the most. The wavefront comes out <b>spherical and converging</b> to the focus F (Fig. 1e).</li>
  <li><b>Concave mirror:</b> a plane wave is reflected as a <b>spherical wavefront converging</b> to F (Fig. 1f).</li>
  <li><b>Point source at the focus of a convex lens:</b> the reverse of the second case, so a <b>plane</b> wavefront comes out.</li>
</ul>
<p>The total time from a point on the object to the corresponding point on the image is the <b>same along every ray</b>. Through a convex lens, the central ray has a shorter path but covers more of it in glass at lower speed.</p>
"""),
("Superposition and coherent sources", """
<p><b>Superposition principle:</b> at any point, the resultant displacement due to several waves is the vector sum of the displacements due to each wave. <b>Interference</b> is the redistribution of light energy that results when waves from coherent sources overlap. No energy is created or lost; it is moved from the dark regions to the bright ones.</p>
<p>Two sources are <b>coherent</b> if the phase difference between the waves they give out does <b>not change with time</b>. They must therefore have the same frequency.</p>
<p>Let two coherent sources vibrating in phase each give intensity I₀ at a point. If the path difference is Δ, the phase difference is φ = (2π/λ)Δ, and</p>
<p class="eq">I = 4I₀ cos²(φ/2)</p>
<ul>
  <li><b>Constructive interference</b> (bright): Δ = nλ, φ = 2nπ, I = 4I₀, with n = 0, 1, 2, …</li>
  <li><b>Destructive interference</b> (dark): Δ = (n + ½)λ, φ = (2n + 1)π, I = 0, with n = 0, 1, 2, …</li>
</ul>
<p>The average of 4I₀ cos²(φ/2) over the pattern is 2I₀, the same as without interference: energy is conserved.</p>
<p><b>Why two separate lamps do not give fringes.</b> Light from an ordinary source changes its phase abruptly in times of the order of 10⁻¹⁰ s. Two independent lamps, even sodium lamps of the same colour, have no fixed phase relation: they are <b>incoherent</b>. The bright and dark positions shift so fast that the eye sees only the average, and the intensities simply add: I = I₀ + I₀ = 2I₀ everywhere.</p>
"""),
("Conditions for sustained interference", """
<p>For a steady and clear pattern:</p>
<ul>
  <li>The two sources must be <b>coherent</b> (constant phase difference, same frequency). In practice both are obtained from <b>one</b> original source.</li>
  <li>The light should be <b>monochromatic</b>, otherwise fringes of different colours overlap.</li>
  <li>The two waves should have <b>equal or nearly equal amplitudes</b>, so that the minima are dark.</li>
  <li>The sources should be <b>narrow and close together</b>, with the screen far away, so that the fringes are sharp and wide enough to see.</li>
</ul>
"""),
("Young's double-slit experiment", """
<p>Thomas Young made two coherent sources from one. Light from a single narrow slit S falls on two narrow slits S₁ and S₂, a very small distance d apart and at equal distances from S (Fig. 4). Any sudden phase change in S reaches S₁ and S₂ together, so the two slits stay <b>locked in phase</b>.</p>
<p>On a screen at distance D (D ≫ d), consider a point P at distance x from the central point O. For small x, the path difference is S₂P − S₁P ≈ xd/D. Using the conditions for constructive and destructive interference:</p>
<p class="eq">bright fringes: x<sub>n</sub> = nλD/d, &nbsp; n = 0, ±1, ±2, …</p>
<p class="eq">dark fringes: x<sub>n</sub> = (n + ½)λD/d, &nbsp; n = 0, ±1, ±2, …</p>
<p>The distance between two neighbouring bright (or dark) fringes is the <b>fringe width</b>:</p>
<p class="eq">β = λD/d</p>
<p>The syllabus asks only for this final expression and its use, not for its derivation. β does not depend on n, so all fringes are <b>equally spaced</b>. At O the path difference is zero, so the central fringe is <b>bright</b>. The angular fringe width is θ = β/D = λ/d.</p>
"""),
("What changes the fringe pattern?", """
<ul>
  <li><b>Screen moved away</b> (D increases): β increases; the angular width λ/d stays the same.</li>
  <li><b>Slits moved closer together</b> (d decreases): β increases.</li>
  <li><b>Shorter wavelength</b>, e.g. blue in place of red: β decreases.</li>
  <li><b>Whole apparatus in a liquid of index n:</b> the wavelength becomes λ/n, so β becomes <b>β/n</b>.</li>
  <li><b>White light:</b> the central fringe is <b>white</b>, because every colour has zero path difference there. A few coloured fringes appear on either side, and farther out the colours overlap and no clear pattern is seen.</li>
  <li><b>One slit covered:</b> the interference fringes disappear and a broad single-slit diffraction pattern remains.</li>
</ul>
"""),
("Diffraction at a single slit", """
<p><b>Diffraction</b> is the bending of waves round the edges of an obstacle or opening into the region of the geometrical shadow. All waves show it. It is noticeable only when the size of the opening is not very large compared with the wavelength. This is why we easily notice sound bending round a door, but not light.</p>
<p>Let a plane wave fall normally on a slit LN of width a (Fig. 5). Every point of the slit acts as a source of secondary wavelets, all in phase at the slit. The path difference between the two edges in a direction θ is a sin θ ≈ aθ for small angles.</p>
<ul>
  <li><b>Centre (θ = 0):</b> all wavelets arrive in phase, so the intensity is greatest: the <b>central maximum</b>.</li>
  <li><b>Minima at θ ≈ nλ/a</b> (n = ±1, ±2, …). For θ = λ/a, divide the slit into two halves. Each point in the upper half has a partner a distance a/2 away in the lower half, and their path difference is λ/2. They cancel in pairs, so the intensity is zero.</li>
  <li><b>Secondary maxima near θ ≈ ±(n + ½)λ/a</b> (n = 1, 2, …), i.e. ±3λ/2a, ±5λ/2a, …. For θ = 3λ/2a, divide the slit into three parts. Two of them cancel and only the third contributes, so this maximum is much weaker. Farther out the uncancelled part is 1/5, 1/7, … of the slit, and the maxima become weaker still.</li>
</ul>
"""),
("Width of the central maximum", """
<p>The central maximum lies between the first minima on the two sides, at θ = −λ/a and θ = +λ/a. So</p>
<p class="eq">angular width = 2λ/a, &nbsp;&nbsp; linear width on a screen at distance D = 2λD/a</p>
<p>This is <b>twice</b> the width of each secondary maximum (λ/a). A <b>narrower slit</b> or a <b>longer wavelength</b> gives a <b>wider</b> central band: squeeze the light more and it spreads more.</p>
<p><b>Seeing it yourself.</b> Hold two razor blades with their edges parallel so as to leave a very narrow slit, and look through it at the straight filament of a clear-glass bulb, keeping the slit parallel to the filament. A bright central band with fainter bands on both sides is seen. The bands are wider with a red filter than with a blue one, because red light has the longer wavelength. <b>Never look at the Sun</b> in this way.</p>
"""),
("Interference and diffraction compared", """
<table>
<tr><th>Double-slit interference</th><th>Single-slit diffraction</th></tr>
<tr><td>Superposition of waves from <b>two</b> narrow coherent slits.</td><td>Superposition of a <b>continuous</b> family of wavelets from every point of one slit.</td></tr>
<tr><td>Fringes equally spaced, each of width λD/d.</td><td>Central maximum twice as wide as the others.</td></tr>
<tr><td>All bright fringes (nearly) equally bright when the slits are very narrow.</td><td>Intensity falls quickly on either side of the centre.</td></tr>
<tr><td>At angle λ/d there is a <b>maximum</b>.</td><td>At angle λ/a there is a <b>minimum</b>.</td></tr>
</table>
<p>There is no basic physical difference between the two: both are superposition of waves. In a real double-slit experiment the pattern is the two-slit interference pattern with its brightness limited by the single-slit diffraction pattern of each slit.</p>
"""),
],
"diagrams": [
("wavefronts", "Wavefronts (blue) and rays (red arrows). In (c) the red curve is the new wavefront: the envelope of the secondary wavelets.", """<svg viewBox="0 0 682 504" role="img" aria-labelledby="t-wf" xmlns="http://www.w3.org/2000/svg">
<title id="t-wf">Wavefronts from a point source and a distant source, Huygens construction, and the effect of a prism, a convex lens and a concave mirror on a plane wavefront</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<rect x="4" y="4" width="220" height="244" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>
<circle cx="114" cy="104" r="24" fill="none" stroke="#2563eb" stroke-width="2"/>
<circle cx="114" cy="104" r="48" fill="none" stroke="#2563eb" stroke-width="2"/>
<circle cx="114" cy="104" r="72" fill="none" stroke="#2563eb" stroke-width="2"/>
<line x1="114.0" y1="104.0" x2="204.0" y2="104.0" stroke="#dc2626" stroke-width="1.5"/><path d="M201.3 104.0 L191.3 99.8 L191.3 108.2Z" fill="#dc2626"/>
<line x1="114.0" y1="104.0" x2="177.6" y2="167.6" stroke="#dc2626" stroke-width="1.5"/><path d="M175.7 165.7 L171.6 155.7 L165.7 161.6Z" fill="#dc2626"/>
<line x1="114.0" y1="104.0" x2="114.0" y2="194.0" stroke="#dc2626" stroke-width="1.5"/><path d="M114.0 191.3 L118.2 181.3 L109.8 181.3Z" fill="#dc2626"/>
<line x1="114.0" y1="104.0" x2="50.4" y2="167.6" stroke="#dc2626" stroke-width="1.5"/><path d="M52.3 165.7 L62.3 161.6 L56.4 155.7Z" fill="#dc2626"/>
<line x1="114.0" y1="104.0" x2="24.0" y2="104.0" stroke="#dc2626" stroke-width="1.5"/><path d="M26.7 104.0 L36.7 108.2 L36.7 99.8Z" fill="#dc2626"/>
<line x1="114.0" y1="104.0" x2="50.4" y2="40.4" stroke="#dc2626" stroke-width="1.5"/><path d="M52.3 42.3 L56.4 52.3 L62.3 46.4Z" fill="#dc2626"/>
<line x1="114.0" y1="104.0" x2="114.0" y2="14.0" stroke="#dc2626" stroke-width="1.5"/><path d="M114.0 16.7 L109.8 26.7 L118.2 26.7Z" fill="#dc2626"/>
<line x1="114.0" y1="104.0" x2="177.6" y2="40.4" stroke="#dc2626" stroke-width="1.5"/><path d="M175.7 42.3 L165.7 46.4 L171.6 52.3Z" fill="#dc2626"/>
<circle cx="114.0" cy="104.0" r="4" fill="#1f2937"/>
<text x="114.0" y="220.0" text-anchor="middle" font-weight="700" font-size="14">(a) Point source</text>
<text x="114.0" y="238.0" text-anchor="middle" font-size="13" fill="#334155">spherical wavefronts</text>
<rect x="230" y="4" width="220" height="244" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>
<line x1="280.0" y1="39.0" x2="280.0" y2="169.0" stroke="#2563eb" stroke-width="2"/>
<line x1="308.0" y1="39.0" x2="308.0" y2="169.0" stroke="#2563eb" stroke-width="2"/>
<line x1="336.0" y1="39.0" x2="336.0" y2="169.0" stroke="#2563eb" stroke-width="2"/>
<line x1="364.0" y1="39.0" x2="364.0" y2="169.0" stroke="#2563eb" stroke-width="2"/>
<line x1="392.0" y1="39.0" x2="392.0" y2="169.0" stroke="#2563eb" stroke-width="2"/>
<line x1="252.0" y1="56.0" x2="430.0" y2="56.0" stroke="#dc2626" stroke-width="1.5"/><path d="M426.4 56.0 L416.4 51.8 L416.4 60.2Z" fill="#dc2626"/>
<line x1="252.0" y1="88.0" x2="430.0" y2="88.0" stroke="#dc2626" stroke-width="1.5"/><path d="M426.4 88.0 L416.4 83.8 L416.4 92.2Z" fill="#dc2626"/>
<line x1="252.0" y1="120.0" x2="430.0" y2="120.0" stroke="#dc2626" stroke-width="1.5"/><path d="M426.4 120.0 L416.4 115.8 L416.4 124.2Z" fill="#dc2626"/>
<line x1="252.0" y1="152.0" x2="430.0" y2="152.0" stroke="#dc2626" stroke-width="1.5"/><path d="M426.4 152.0 L416.4 147.8 L416.4 156.2Z" fill="#dc2626"/>
<text x="340.0" y="220.0" text-anchor="middle" font-weight="700" font-size="14">(b) Very distant source</text>
<text x="340.0" y="238.0" text-anchor="middle" font-size="13" fill="#334155">plane wavefronts</text>
<rect x="456" y="4" width="220" height="244" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>
<path d="M552.9 48.6 A90.0 90.0 0 0 1 552.9 159.4" fill="none" stroke="#2563eb" stroke-width="2.2"/>
<path d="M569.1 16.0 A44.0 44.0 0 0 1 601.8 72.6" fill="none" stroke="#94a3b8" stroke-width="1.2"/>
<circle cx="559.9" cy="59.0" r="2.6" fill="#1f2937"/>
<path d="M588.9 41.5 A44.0 44.0 0 0 1 605.8 104.7" fill="none" stroke="#94a3b8" stroke-width="1.2"/>
<circle cx="568.9" cy="80.7" r="2.6" fill="#1f2937"/>
<path d="M601.4 71.3 A44.0 44.0 0 0 1 601.4 136.7" fill="none" stroke="#94a3b8" stroke-width="1.2"/>
<circle cx="572.0" cy="104.0" r="2.6" fill="#1f2937"/>
<path d="M605.8 103.3 A44.0 44.0 0 0 1 588.9 166.5" fill="none" stroke="#94a3b8" stroke-width="1.2"/>
<circle cx="568.9" cy="127.3" r="2.6" fill="#1f2937"/>
<path d="M601.8 135.4 A44.0 44.0 0 0 1 569.1 192.0" fill="none" stroke="#94a3b8" stroke-width="1.2"/>
<circle cx="559.9" cy="149.0" r="2.6" fill="#1f2937"/>
<path d="M587.6 21.5 A134.0 134.0 0 0 1 587.6 186.5" fill="none" stroke="#dc2626" stroke-width="2.2"/>
<circle cx="482.0" cy="104.0" r="4" fill="#1f2937"/>
<text x="478.0" y="124.0" text-anchor="middle" font-weight="700">O</text>
<text x="546.9" y="40.6" text-anchor="middle" font-size="13" fill="#2563eb">t = 0</text>
<text x="601.6" y="25.5" font-size="13" fill="#dc2626">t = τ</text>
<text x="566.0" y="220.0" text-anchor="middle" font-weight="700" font-size="14">(c) Huygens' construction</text>
<text x="566.0" y="238.0" text-anchor="middle" font-size="13" fill="#334155">envelope = new wavefront</text>
<rect x="4" y="254" width="220" height="244" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>
<path d="M88 276 L88 434 L158.3 434Z" fill="#dbeafe" stroke="#2563eb" stroke-width="1.8"/>
<line x1="66.0" y1="316.0" x2="66.0" y2="412.0" stroke="#2563eb" stroke-width="2"/>
<line x1="44.0" y1="316.0" x2="44.0" y2="412.0" stroke="#2563eb" stroke-width="2"/>
<line x1="22.0" y1="316.0" x2="22.0" y2="412.0" stroke="#2563eb" stroke-width="2"/>
<line x1="12.0" y1="324.0" x2="88.0" y2="324.0" stroke="#dc2626" stroke-width="1.5"/><path d="M55.3 324.0 L45.3 319.8 L45.3 328.2Z" fill="#dc2626"/>
<line x1="88.0" y1="324.0" x2="109.4" y2="324.0" stroke="#dc2626" stroke-width="1.5"/>
<line x1="109.4" y1="324.0" x2="216.0" y2="349.8" stroke="#dc2626" stroke-width="1.5"/><path d="M212.8 349.0 L204.1 342.6 L202.1 350.7Z" fill="#dc2626"/>
<line x1="12.0" y1="352.0" x2="88.0" y2="352.0" stroke="#dc2626" stroke-width="1.5"/><path d="M55.3 352.0 L45.3 347.8 L45.3 356.2Z" fill="#dc2626"/>
<line x1="88.0" y1="352.0" x2="121.8" y2="352.0" stroke="#dc2626" stroke-width="1.5"/>
<line x1="121.8" y1="352.0" x2="216.0" y2="374.8" stroke="#dc2626" stroke-width="1.5"/><path d="M213.2 374.1 L204.4 367.7 L202.5 375.8Z" fill="#dc2626"/>
<line x1="12.0" y1="380.0" x2="88.0" y2="380.0" stroke="#dc2626" stroke-width="1.5"/><path d="M55.3 380.0 L45.3 375.8 L45.3 384.2Z" fill="#dc2626"/>
<line x1="88.0" y1="380.0" x2="134.3" y2="380.0" stroke="#dc2626" stroke-width="1.5"/>
<line x1="134.3" y1="380.0" x2="216.0" y2="399.8" stroke="#dc2626" stroke-width="1.5"/><path d="M213.5 399.2 L204.8 392.7 L202.8 400.9Z" fill="#dc2626"/>
<line x1="12.0" y1="404.0" x2="88.0" y2="404.0" stroke="#dc2626" stroke-width="1.5"/><path d="M55.3 404.0 L45.3 399.8 L45.3 408.2Z" fill="#dc2626"/>
<line x1="88.0" y1="404.0" x2="145.0" y2="404.0" stroke="#dc2626" stroke-width="1.5"/>
<line x1="145.0" y1="404.0" x2="216.0" y2="421.2" stroke="#dc2626" stroke-width="1.5"/><path d="M213.9 420.7 L205.1 414.2 L203.2 422.4Z" fill="#dc2626"/>
<line x1="182.2" y1="323.8" x2="158.7" y2="421.0" stroke="#2563eb" stroke-width="2"/>
<line x1="202.2" y1="328.7" x2="178.7" y2="425.8" stroke="#2563eb" stroke-width="2"/>
<text x="114.0" y="470.0" text-anchor="middle" font-weight="700" font-size="14">(d) Thin prism</text>
<text x="114.0" y="488.0" text-anchor="middle" font-size="13" fill="#334155">plane wavefront, tilted</text>
<rect x="230" y="254" width="220" height="244" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>
<path d="M322 286 Q342 354 322 422 Q302 354 322 286Z" fill="#dbeafe" stroke="#2563eb" stroke-width="1.8"/>
<line x1="298.0" y1="292.0" x2="298.0" y2="416.0" stroke="#2563eb" stroke-width="2"/>
<line x1="276.0" y1="292.0" x2="276.0" y2="416.0" stroke="#2563eb" stroke-width="2"/>
<line x1="254.0" y1="292.0" x2="254.0" y2="416.0" stroke="#2563eb" stroke-width="2"/>
<line x1="238.0" y1="309.0" x2="322.0" y2="309.0" stroke="#dc2626" stroke-width="1.5"/><path d="M290.1 309.0 L280.1 304.8 L280.1 313.2Z" fill="#dc2626"/>
<line x1="322.0" y1="309.0" x2="426.0" y2="354.0" stroke="#dc2626" stroke-width="1.5"/><path d="M387.5 337.4 L380.0 329.5 L376.7 337.2Z" fill="#dc2626"/>
<line x1="238.0" y1="354.0" x2="322.0" y2="354.0" stroke="#dc2626" stroke-width="1.5"/><path d="M290.1 354.0 L280.1 349.8 L280.1 358.2Z" fill="#dc2626"/>
<line x1="322.0" y1="354.0" x2="426.0" y2="354.0" stroke="#dc2626" stroke-width="1.5"/><path d="M387.5 354.0 L377.5 349.8 L377.5 358.2Z" fill="#dc2626"/>
<line x1="238.0" y1="399.0" x2="322.0" y2="399.0" stroke="#dc2626" stroke-width="1.5"/><path d="M290.1 399.0 L280.1 394.8 L280.1 403.2Z" fill="#dc2626"/>
<line x1="322.0" y1="399.0" x2="426.0" y2="354.0" stroke="#dc2626" stroke-width="1.5"/><path d="M387.5 370.6 L376.7 370.8 L380.0 378.5Z" fill="#dc2626"/>
<path d="M395.8 369.7 A34.0 34.0 0 0 1 395.8 338.3" fill="none" stroke="#2563eb" stroke-width="2"/>
<path d="M376.3 379.8 A56.0 56.0 0 0 1 376.3 328.2" fill="none" stroke="#2563eb" stroke-width="2"/>
<path d="M356.8 389.9 A78.0 78.0 0 0 1 356.8 318.1" fill="none" stroke="#2563eb" stroke-width="2"/>
<circle cx="426.0" cy="354.0" r="3.4" fill="#1f2937"/>
<text x="428.0" y="374.0" text-anchor="middle" font-weight="700">F</text>
<text x="340.0" y="470.0" text-anchor="middle" font-weight="700" font-size="14">(e) Convex lens</text>
<text x="340.0" y="488.0" text-anchor="middle" font-size="13" fill="#334155">spherical, converging to F</text>
<rect x="456" y="254" width="220" height="244" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>
<polyline points="630.6,284.0 632.2,289.0 633.7,294.0 635.0,299.0 636.2,304.0 637.3,309.0 638.3,314.0 639.2,319.0 639.9,324.0 640.6,329.0 641.1,334.0 641.5,339.0 641.8,344.0 641.9,349.0 642.0,354.0 641.9,359.0 641.8,364.0 641.5,369.0 641.1,374.0 640.6,379.0 639.9,384.0 639.2,389.0 638.3,394.0 637.3,399.0 636.2,404.0 635.0,409.0 633.7,414.0 632.2,419.0 630.6,424.0" fill="none" stroke="#1f2937" stroke-width="3.5"/>
<line x1="633.9" y1="288.0" x2="640.9" y2="282.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="637.3" y1="300.0" x2="644.3" y2="294.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="640.0" y1="312.0" x2="647.0" y2="306.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="641.9" y1="324.0" x2="648.9" y2="318.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="643.3" y1="336.0" x2="650.3" y2="330.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="643.9" y1="348.0" x2="650.9" y2="342.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="643.9" y1="360.0" x2="650.9" y2="354.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="643.3" y1="372.0" x2="650.3" y2="366.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="641.9" y1="384.0" x2="648.9" y2="378.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="640.0" y1="396.0" x2="647.0" y2="390.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="637.3" y1="408.0" x2="644.3" y2="402.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="633.9" y1="420.0" x2="640.9" y2="414.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="480.0" y1="288.0" x2="480.0" y2="320.0" stroke="#2563eb" stroke-width="2"/>
<line x1="480.0" y1="388.0" x2="480.0" y2="420.0" stroke="#2563eb" stroke-width="2"/>
<line x1="498.0" y1="288.0" x2="498.0" y2="320.0" stroke="#2563eb" stroke-width="2"/>
<line x1="498.0" y1="388.0" x2="498.0" y2="420.0" stroke="#2563eb" stroke-width="2"/>
<line x1="516.0" y1="288.0" x2="516.0" y2="320.0" stroke="#2563eb" stroke-width="2"/>
<line x1="516.0" y1="388.0" x2="516.0" y2="420.0" stroke="#2563eb" stroke-width="2"/>
<line x1="464.0" y1="304.0" x2="636.2" y2="304.0" stroke="#dc2626" stroke-width="1.5"/><path d="M550.1 304.0 L540.1 299.8 L540.1 308.2Z" fill="#dc2626"/>
<line x1="636.2" y1="304.0" x2="532.0" y2="354.0" stroke="#dc2626" stroke-width="1.5"/><path d="M552.8 344.0 L563.7 343.5 L560.0 335.9Z" fill="#dc2626"/>
<line x1="464.0" y1="404.0" x2="636.2" y2="404.0" stroke="#dc2626" stroke-width="1.5"/><path d="M550.1 404.0 L540.1 399.8 L540.1 408.2Z" fill="#dc2626"/>
<line x1="636.2" y1="404.0" x2="532.0" y2="354.0" stroke="#dc2626" stroke-width="1.5"/><path d="M552.8 364.0 L560.0 372.1 L563.7 364.5Z" fill="#dc2626"/>
<path d="M568.5 337.7 A40.0 40.0 0 0 1 568.5 370.3" fill="none" stroke="#2563eb" stroke-width="2"/>
<path d="M586.8 329.6 A60.0 60.0 0 0 1 586.8 378.4" fill="none" stroke="#2563eb" stroke-width="2"/>
<path d="M605.1 321.5 A80.0 80.0 0 0 1 605.1 386.5" fill="none" stroke="#2563eb" stroke-width="2"/>
<circle cx="532.0" cy="354.0" r="3.4" fill="#1f2937"/>
<text x="520.0" y="359.0" text-anchor="middle" font-weight="700">F</text>
<text x="566.0" y="470.0" text-anchor="middle" font-weight="700" font-size="14">(f) Concave mirror</text>
<text x="566.0" y="488.0" text-anchor="middle" font-size="13" fill="#334155">spherical, converging to F</text>
</g></svg>"""),
("refraction", "Huygens' construction for refraction into a denser medium (v₂ < v₁): AB is the incident and CE the refracted wavefront.", """<svg viewBox="0 0 680 400" role="img" aria-labelledby="t-rf" xmlns="http://www.w3.org/2000/svg">
<title id="t-rf">Huygens' construction for refraction of a plane wavefront at a plane surface, entering a denser medium</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<rect x="20" y="205" width="640" height="195" fill="#dbeafe" fill-opacity=".7"/>
<line x1="20.0" y1="205.0" x2="660.0" y2="205.0" stroke="#2563eb" stroke-width="2.2"/>
<line x1="200.0" y1="70.0" x2="200.0" y2="370.0" stroke="#475569" stroke-width="1.3" stroke-dasharray="5 4"/>
<text x="200.0" y="62.0" text-anchor="middle" font-size="13" fill="#475569">normal</text>
<line x1="450.0" y1="70.0" x2="450.0" y2="370.0" stroke="#475569" stroke-width="1.3" stroke-dasharray="5 4"/>
<text x="454.0" y="386.0" text-anchor="middle" font-size="13" fill="#475569">normal</text>
<line x1="99.6" y1="93.5" x2="200.0" y2="205.0" stroke="#dc2626" stroke-width="1.8"/><path d="M149.8 149.3 L146.2 139.0 L140.0 144.6Z" fill="#dc2626"/>
<line x1="291.2" y1="28.7" x2="450.0" y2="205.0" stroke="#dc2626" stroke-width="1.8"/><path d="M389.7 138.0 L386.1 127.8 L379.9 133.4Z" fill="#dc2626"/>
<line x1="200.0" y1="205.0" x2="283.2" y2="371.9" stroke="#dc2626" stroke-width="1.8"/><path d="M279.9 365.3 L279.2 354.4 L271.7 358.2Z" fill="#dc2626"/>
<line x1="450.0" y1="205.0" x2="516.9" y2="339.2" stroke="#dc2626" stroke-width="1.8"/><path d="M510.2 325.8 L509.5 315.0 L502.0 318.7Z" fill="#dc2626"/>
<path d="M282.9 279.6 A111.5 111.5 0 0 1 180.6 314.8" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/>
<line x1="200.0" y1="205.0" x2="351.4" y2="68.6" stroke="#2563eb" stroke-width="3"/>
<line x1="450.0" y1="205.0" x2="233.6" y2="312.8" stroke="#15803d" stroke-width="3"/>
<circle cx="200.0" cy="205.0" r="3.4" fill="#1f2937"/>
<circle cx="338.1" cy="80.7" r="3.4" fill="#1f2937"/>
<circle cx="450.0" cy="205.0" r="3.4" fill="#1f2937"/>
<circle cx="249.7" cy="304.8" r="3.4" fill="#1f2937"/>
<path d="M229.7 178.2 A40.0 40.0 0 0 1 240.0 205.0" fill="none" stroke="#b45309" stroke-width="1.8"/>
<text x="250.0" y="193.0" font-weight="700" font-size="16" fill="#b45309" font-style="italic">i</text>
<path d="M394.5 232.7 A62.0 62.0 0 0 1 388.0 205.0" fill="none" stroke="#b45309" stroke-width="1.8"/>
<text x="368.0" y="225.0" font-weight="700" font-size="16" fill="#b45309" font-style="italic">r</text>
<path d="M170.6 172.3 A44.0 44.0 0 0 1 200.0 161.0" fill="none" stroke="#b45309" stroke-width="1.8"/>
<text x="176.0" y="151.0" font-weight="700" font-size="16" fill="#b45309" font-style="italic">i</text>
<path d="M223.2 251.5 A52.0 52.0 0 0 1 200.0 257.0" fill="none" stroke="#b45309" stroke-width="1.8"/>
<text x="211.0" y="275.0" font-weight="700" font-size="16" fill="#b45309" font-style="italic">r</text>
<text x="188.0" y="225.0" text-anchor="end" font-weight="700" font-size="16">A</text>
<text x="348.1" y="68.7" font-weight="700" font-size="16">B</text>
<text x="462.0" y="195.0" font-weight="700" font-size="16">C</text>
<text x="263.7" y="322.8" font-weight="700" font-size="16">E</text>
<text x="380.0" y="162.8" text-anchor="end" font-weight="700" font-size="14" fill="#dc2626">BC = v₁τ</text>
<text x="244.0" y="255.0" font-weight="700" font-size="14" fill="#dc2626">AE = v₂τ</text>
<text x="490.0" y="40.0" font-weight="700">Medium 1 (rarer)</text>
<text x="490.0" y="58.0">speed v₁, index n₁</text>
<text x="500.0" y="367.0" font-weight="700">Medium 2 (denser)</text>
<text x="500.0" y="385.0">speed v₂ &lt; v₁, index n₂</text>
<text transform="translate(271.3 128.7) rotate(-42.0)" text-anchor="middle" font-weight="700" fill="#2563eb">incident wavefront AB</text>
<text transform="translate(358.8 272.8) rotate(-26.5)" text-anchor="middle" font-weight="700" fill="#15803d">refracted wavefront CE</text>
</g></svg>"""),
("reflection", "Huygens' construction for reflection: triangles ABC and CEA are congruent, so i = r.", """<svg viewBox="0 0 680 324" role="img" aria-labelledby="t-rl" xmlns="http://www.w3.org/2000/svg">
<title id="t-rl">Huygens' construction for reflection of a plane wavefront at a plane surface</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<line x1="30.0" y1="250.0" x2="650.0" y2="250.0" stroke="#1f2937" stroke-width="3"/>
<line x1="40.0" y1="252.0" x2="32.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="54.0" y1="252.0" x2="46.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="68.0" y1="252.0" x2="60.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="82.0" y1="252.0" x2="74.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="96.0" y1="252.0" x2="88.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="110.0" y1="252.0" x2="102.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="124.0" y1="252.0" x2="116.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="138.0" y1="252.0" x2="130.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="152.0" y1="252.0" x2="144.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="166.0" y1="252.0" x2="158.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="180.0" y1="252.0" x2="172.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="194.0" y1="252.0" x2="186.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="208.0" y1="252.0" x2="200.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="222.0" y1="252.0" x2="214.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="236.0" y1="252.0" x2="228.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="250.0" y1="252.0" x2="242.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="264.0" y1="252.0" x2="256.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="278.0" y1="252.0" x2="270.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="292.0" y1="252.0" x2="284.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="306.0" y1="252.0" x2="298.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="320.0" y1="252.0" x2="312.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="334.0" y1="252.0" x2="326.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="348.0" y1="252.0" x2="340.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="362.0" y1="252.0" x2="354.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="376.0" y1="252.0" x2="368.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="390.0" y1="252.0" x2="382.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="404.0" y1="252.0" x2="396.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="418.0" y1="252.0" x2="410.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="432.0" y1="252.0" x2="424.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="446.0" y1="252.0" x2="438.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="460.0" y1="252.0" x2="452.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="474.0" y1="252.0" x2="466.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="488.0" y1="252.0" x2="480.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="502.0" y1="252.0" x2="494.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="516.0" y1="252.0" x2="508.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="530.0" y1="252.0" x2="522.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="544.0" y1="252.0" x2="536.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="558.0" y1="252.0" x2="550.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="572.0" y1="252.0" x2="564.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="586.0" y1="252.0" x2="578.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="600.0" y1="252.0" x2="592.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="614.0" y1="252.0" x2="606.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="628.0" y1="252.0" x2="620.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="642.0" y1="252.0" x2="634.0" y2="261.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="190.0" y1="250.0" x2="190.0" y2="50.0" stroke="#475569" stroke-width="1.3" stroke-dasharray="5 4"/>
<line x1="460.0" y1="250.0" x2="460.0" y2="50.0" stroke="#475569" stroke-width="1.3" stroke-dasharray="5 4"/>
<text x="190.0" y="42.0" text-anchor="middle" font-size="13" fill="#475569">normal</text>
<text x="460.0" y="42.0" text-anchor="middle" font-size="13" fill="#475569">normal</text>
<line x1="83.8" y1="92.5" x2="190.0" y2="250.0" stroke="#dc2626" stroke-width="1.8"/><path d="M136.9 171.2 L134.8 160.6 L127.8 165.3Z" fill="#dc2626"/>
<line x1="344.8" y1="79.2" x2="460.0" y2="250.0" stroke="#dc2626" stroke-width="1.8"/><path d="M408.2 173.2 L406.1 162.5 L399.1 167.2Z" fill="#dc2626"/>
<line x1="190.0" y1="250.0" x2="305.2" y2="79.2" stroke="#15803d" stroke-width="1.8"/><path d="M301.7 84.4 L292.7 90.3 L299.6 95.0Z" fill="#15803d"/>
<line x1="460.0" y1="250.0" x2="566.2" y2="92.5" stroke="#15803d" stroke-width="1.8"/><path d="M523.7 155.5 L514.7 161.4 L521.6 166.1Z" fill="#15803d"/>
<path d="M203.2 99.6 A151.0 151.0 0 0 1 326.8 186.2" fill="none" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/>
<line x1="190.0" y1="250.0" x2="388.8" y2="115.9" stroke="#2563eb" stroke-width="3"/>
<line x1="460.0" y1="250.0" x2="261.2" y2="115.9" stroke="#b45309" stroke-width="3"/>
<circle cx="190.0" cy="250.0" r="3.4" fill="#1f2937"/>
<circle cx="375.6" cy="124.8" r="3.4" fill="#1f2937"/>
<circle cx="460.0" cy="250.0" r="3.4" fill="#1f2937"/>
<circle cx="274.4" cy="124.8" r="3.4" fill="#1f2937"/>
<path d="M231.5 222.0 A50.0 50.0 0 0 1 240.0 250.0" fill="none" stroke="#475569" stroke-width="1.6"/>
<text x="250.0" y="238.0" font-weight="700" font-size="16" font-style="italic">i</text>
<path d="M410.0 250.0 A50.0 50.0 0 0 1 418.5 222.0" fill="none" stroke="#475569" stroke-width="1.6"/>
<text x="392.0" y="238.0" font-weight="700" font-size="16" font-style="italic">r</text>
<path d="M165.4 213.5 A44.0 44.0 0 0 1 190.0 206.0" fill="none" stroke="#475569" stroke-width="1.6"/>
<text x="168.0" y="194.0" font-weight="700" font-size="16" font-style="italic">i</text>
<path d="M460.0 206.0 A44.0 44.0 0 0 1 484.6 213.5" fill="none" stroke="#475569" stroke-width="1.6"/>
<text x="472.0" y="194.0" font-weight="700" font-size="16" font-style="italic">r</text>
<text x="190.0" y="280.0" text-anchor="middle" font-weight="700" font-size="16">A</text>
<text x="460.0" y="280.0" text-anchor="middle" font-weight="700" font-size="16">C</text>
<text x="381.6" y="112.8" font-weight="700" font-size="16">B</text>
<text x="270.4" y="110.8" text-anchor="end" font-weight="700" font-size="16">E</text>
<text x="30.0" y="280.0" font-size="13" fill="#475569">reflecting surface</text>
<text x="325.0" y="310.0" text-anchor="middle" font-weight="700" font-size="15">AE = BC = vτ</text>
<text x="590.0" y="78.0" text-anchor="middle" font-weight="700" font-size="14" fill="#15803d">reflected ray</text>
<text x="60.0" y="78.0" text-anchor="middle" font-weight="700" font-size="14" fill="#dc2626">incident ray</text>
<text x="500.0" y="310.0" font-weight="700" font-size="14" fill="#b45309">reflected wavefront CE</text>
<text x="24.0" y="310.0" font-weight="700" font-size="14" fill="#2563eb">incident wavefront AB</text>
</g></svg>"""),
("ydse", "Young's double-slit experiment (not to scale): geometry, fringes and intensity graph. Fringes are equally spaced, β = λD/d.", """<svg viewBox="0 0 680 366" role="img" aria-labelledby="t-yd" xmlns="http://www.w3.org/2000/svg">
<title id="t-yd">Young's double-slit experiment: geometry, fringes on the screen and intensity graph with equally bright fringes</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<line x1="190.0" y1="50.0" x2="190.0" y2="139.0" stroke="#1f2937" stroke-width="5"/>
<line x1="190.0" y1="149.0" x2="190.0" y2="211.0" stroke="#1f2937" stroke-width="5"/>
<line x1="190.0" y1="221.0" x2="190.0" y2="310.0" stroke="#1f2937" stroke-width="5"/>
<line x1="470.0" y1="40.0" x2="470.0" y2="320.0" stroke="#1f2937" stroke-width="3"/>
<line x1="50.0" y1="180.0" x2="470.0" y2="180.0" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="6 4"/>
<line x1="50.0" y1="180.0" x2="190.0" y2="144.0" stroke="#dc2626" stroke-width="1.5"/>
<line x1="50.0" y1="180.0" x2="190.0" y2="216.0" stroke="#dc2626" stroke-width="1.5"/>
<line x1="190.0" y1="144.0" x2="470.0" y2="92.0" stroke="#dc2626" stroke-width="1.8"/><path d="M358.0 112.8 L347.4 110.5 L348.9 118.8Z" fill="#dc2626"/>
<line x1="190.0" y1="216.0" x2="470.0" y2="92.0" stroke="#dc2626" stroke-width="1.8"/><path d="M358.0 141.6 L347.2 141.8 L350.6 149.5Z" fill="#dc2626"/>
<line x1="190.0" y1="144.0" x2="209.6" y2="207.3" stroke="#15803d" stroke-width="1.8" stroke-dasharray="4 3"/>
<line x1="209.6" y1="207.3" x2="190.0" y2="216.0" stroke="#15803d" stroke-width="4"/>
<circle cx="50.0" cy="180.0" r="4" fill="#1f2937"/>
<circle cx="470.0" cy="92.0" r="3.6" fill="#1f2937"/>
<circle cx="470.0" cy="180.0" r="3.6" fill="#1f2937"/>
<text x="50.0" y="168.0" text-anchor="middle" font-weight="700" font-size="16">S</text>
<text x="180.0" y="134.0" text-anchor="end" font-weight="700" font-size="16">S₁</text>
<text x="180.0" y="238.0" text-anchor="end" font-weight="700" font-size="16">S₂</text>
<text x="460.0" y="80.0" text-anchor="end" font-weight="700" font-size="16">P</text>
<text x="460.0" y="200.0" text-anchor="end" font-weight="700" font-size="16">O</text>
<text x="219.6" y="245.3" font-weight="700" font-size="14" fill="#15803d">path difference</text>
<text x="219.6" y="263.3" font-weight="700" font-size="14" fill="#15803d">S₂P − S₁P ≈ xd/D</text>
<line x1="150.0" y1="144.0" x2="150.0" y2="216.0" stroke="#475569" stroke-width="1.2"/><path d="M150.0 216.0 L153.4 208.0 L146.6 208.0Z" fill="#475569"/><path d="M150.0 144.0 L146.6 152.0 L153.4 152.0Z" fill="#475569"/>
<text x="142.0" y="198.0" text-anchor="end" font-weight="700" font-size="16" font-style="italic">d</text>
<line x1="484.0" y1="92.0" x2="484.0" y2="180.0" stroke="#475569" stroke-width="1.2"/><path d="M484.0 180.0 L487.4 172.0 L480.6 172.0Z" fill="#475569"/><path d="M484.0 92.0 L480.6 100.0 L487.4 100.0Z" fill="#475569"/>
<text x="492.0" y="141.0" font-weight="700" font-size="16" font-style="italic">x</text>
<line x1="190.0" y1="336.0" x2="470.0" y2="336.0" stroke="#475569" stroke-width="1.2"/><path d="M470.0 336.0 L462.0 332.6 L462.0 339.4Z" fill="#475569"/><path d="M190.0 336.0 L198.0 339.4 L198.0 332.6Z" fill="#475569"/>
<text x="330.0" y="354.0" text-anchor="middle" font-weight="700" font-size="15">D  (D ≫ d)</text>
<line x1="190.0" y1="314.0" x2="190.0" y2="340.0" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="470.0" y1="322.0" x2="470.0" y2="340.0" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="3 3"/>
<text x="190.0" y="38.0" text-anchor="middle" font-size="13" fill="#475569">double slit</text>
<text x="470.0" y="30.0" text-anchor="middle" font-size="13" fill="#475569">screen</text>
<text x="20.0" y="210.0" font-size="13" fill="#475569">single slit</text>
<text x="20.0" y="226.0" font-size="13" fill="#475569">or source</text>
<rect x="514" y="48" width="26" height="2" shape-rendering="crispEdges" fill="rgb(253,189,25)"/>
<rect x="514" y="50" width="26" height="2" shape-rendering="crispEdges" fill="rgb(243,182,24)"/>
<rect x="514" y="52" width="26" height="2" shape-rendering="crispEdges" fill="rgb(223,167,22)"/>
<rect x="514" y="54" width="26" height="2" shape-rendering="crispEdges" fill="rgb(196,147,19)"/>
<rect x="514" y="56" width="26" height="2" shape-rendering="crispEdges" fill="rgb(163,122,16)"/>
<rect x="514" y="58" width="26" height="2" shape-rendering="crispEdges" fill="rgb(127,95,12)"/>
<rect x="514" y="60" width="26" height="2" shape-rendering="crispEdges" fill="rgb(91,68,9)"/>
<rect x="514" y="62" width="26" height="2" shape-rendering="crispEdges" fill="rgb(58,43,5)"/>
<rect x="514" y="64" width="26" height="2" shape-rendering="crispEdges" fill="rgb(31,23,3)"/>
<rect x="514" y="66" width="26" height="2" shape-rendering="crispEdges" fill="rgb(11,8,1)"/>
<rect x="514" y="68" width="26" height="2" shape-rendering="crispEdges" fill="rgb(1,0,0)"/>
<rect x="514" y="70" width="26" height="2" shape-rendering="crispEdges" fill="rgb(1,0,0)"/>
<rect x="514" y="72" width="26" height="2" shape-rendering="crispEdges" fill="rgb(11,8,1)"/>
<rect x="514" y="74" width="26" height="2" shape-rendering="crispEdges" fill="rgb(31,23,3)"/>
<rect x="514" y="76" width="26" height="2" shape-rendering="crispEdges" fill="rgb(58,43,5)"/>
<rect x="514" y="78" width="26" height="2" shape-rendering="crispEdges" fill="rgb(91,68,9)"/>
<rect x="514" y="80" width="26" height="2" shape-rendering="crispEdges" fill="rgb(127,95,12)"/>
<rect x="514" y="82" width="26" height="2" shape-rendering="crispEdges" fill="rgb(163,122,16)"/>
<rect x="514" y="84" width="26" height="2" shape-rendering="crispEdges" fill="rgb(196,147,19)"/>
<rect x="514" y="86" width="26" height="2" shape-rendering="crispEdges" fill="rgb(223,167,22)"/>
<rect x="514" y="88" width="26" height="2" shape-rendering="crispEdges" fill="rgb(243,182,24)"/>
<rect x="514" y="90" width="26" height="2" shape-rendering="crispEdges" fill="rgb(253,189,25)"/>
<rect x="514" y="92" width="26" height="2" shape-rendering="crispEdges" fill="rgb(253,189,25)"/>
<rect x="514" y="94" width="26" height="2" shape-rendering="crispEdges" fill="rgb(243,182,24)"/>
<rect x="514" y="96" width="26" height="2" shape-rendering="crispEdges" fill="rgb(223,167,22)"/>
<rect x="514" y="98" width="26" height="2" shape-rendering="crispEdges" fill="rgb(196,147,19)"/>
<rect x="514" y="100" width="26" height="2" shape-rendering="crispEdges" fill="rgb(163,122,16)"/>
<rect x="514" y="102" width="26" height="2" shape-rendering="crispEdges" fill="rgb(127,95,12)"/>
<rect x="514" y="104" width="26" height="2" shape-rendering="crispEdges" fill="rgb(91,68,9)"/>
<rect x="514" y="106" width="26" height="2" shape-rendering="crispEdges" fill="rgb(58,43,5)"/>
<rect x="514" y="108" width="26" height="2" shape-rendering="crispEdges" fill="rgb(31,23,3)"/>
<rect x="514" y="110" width="26" height="2" shape-rendering="crispEdges" fill="rgb(11,8,1)"/>
<rect x="514" y="112" width="26" height="2" shape-rendering="crispEdges" fill="rgb(1,0,0)"/>
<rect x="514" y="114" width="26" height="2" shape-rendering="crispEdges" fill="rgb(1,0,0)"/>
<rect x="514" y="116" width="26" height="2" shape-rendering="crispEdges" fill="rgb(11,8,1)"/>
<rect x="514" y="118" width="26" height="2" shape-rendering="crispEdges" fill="rgb(31,23,3)"/>
<rect x="514" y="120" width="26" height="2" shape-rendering="crispEdges" fill="rgb(58,43,5)"/>
<rect x="514" y="122" width="26" height="2" shape-rendering="crispEdges" fill="rgb(91,68,9)"/>
<rect x="514" y="124" width="26" height="2" shape-rendering="crispEdges" fill="rgb(127,95,12)"/>
<rect x="514" y="126" width="26" height="2" shape-rendering="crispEdges" fill="rgb(163,122,16)"/>
<rect x="514" y="128" width="26" height="2" shape-rendering="crispEdges" fill="rgb(196,147,19)"/>
<rect x="514" y="130" width="26" height="2" shape-rendering="crispEdges" fill="rgb(223,167,22)"/>
<rect x="514" y="132" width="26" height="2" shape-rendering="crispEdges" fill="rgb(243,182,24)"/>
<rect x="514" y="134" width="26" height="2" shape-rendering="crispEdges" fill="rgb(253,189,25)"/>
<rect x="514" y="136" width="26" height="2" shape-rendering="crispEdges" fill="rgb(253,189,25)"/>
<rect x="514" y="138" width="26" height="2" shape-rendering="crispEdges" fill="rgb(243,182,24)"/>
<rect x="514" y="140" width="26" height="2" shape-rendering="crispEdges" fill="rgb(223,167,22)"/>
<rect x="514" y="142" width="26" height="2" shape-rendering="crispEdges" fill="rgb(196,147,19)"/>
<rect x="514" y="144" width="26" height="2" shape-rendering="crispEdges" fill="rgb(163,122,16)"/>
<rect x="514" y="146" width="26" height="2" shape-rendering="crispEdges" fill="rgb(127,95,12)"/>
<rect x="514" y="148" width="26" height="2" shape-rendering="crispEdges" fill="rgb(91,68,9)"/>
<rect x="514" y="150" width="26" height="2" shape-rendering="crispEdges" fill="rgb(58,43,5)"/>
<rect x="514" y="152" width="26" height="2" shape-rendering="crispEdges" fill="rgb(31,23,3)"/>
<rect x="514" y="154" width="26" height="2" shape-rendering="crispEdges" fill="rgb(11,8,1)"/>
<rect x="514" y="156" width="26" height="2" shape-rendering="crispEdges" fill="rgb(1,0,0)"/>
<rect x="514" y="158" width="26" height="2" shape-rendering="crispEdges" fill="rgb(1,0,0)"/>
<rect x="514" y="160" width="26" height="2" shape-rendering="crispEdges" fill="rgb(11,8,1)"/>
<rect x="514" y="162" width="26" height="2" shape-rendering="crispEdges" fill="rgb(31,23,3)"/>
<rect x="514" y="164" width="26" height="2" shape-rendering="crispEdges" fill="rgb(58,43,5)"/>
<rect x="514" y="166" width="26" height="2" shape-rendering="crispEdges" fill="rgb(91,68,9)"/>
<rect x="514" y="168" width="26" height="2" shape-rendering="crispEdges" fill="rgb(127,95,12)"/>
<rect x="514" y="170" width="26" height="2" shape-rendering="crispEdges" fill="rgb(163,122,16)"/>
<rect x="514" y="172" width="26" height="2" shape-rendering="crispEdges" fill="rgb(196,147,19)"/>
<rect x="514" y="174" width="26" height="2" shape-rendering="crispEdges" fill="rgb(223,167,22)"/>
<rect x="514" y="176" width="26" height="2" shape-rendering="crispEdges" fill="rgb(243,182,24)"/>
<rect x="514" y="178" width="26" height="2" shape-rendering="crispEdges" fill="rgb(253,189,25)"/>
<rect x="514" y="180" width="26" height="2" shape-rendering="crispEdges" fill="rgb(253,189,25)"/>
<rect x="514" y="182" width="26" height="2" shape-rendering="crispEdges" fill="rgb(243,182,24)"/>
<rect x="514" y="184" width="26" height="2" shape-rendering="crispEdges" fill="rgb(223,167,22)"/>
<rect x="514" y="186" width="26" height="2" shape-rendering="crispEdges" fill="rgb(196,147,19)"/>
<rect x="514" y="188" width="26" height="2" shape-rendering="crispEdges" fill="rgb(163,122,16)"/>
<rect x="514" y="190" width="26" height="2" shape-rendering="crispEdges" fill="rgb(127,95,12)"/>
<rect x="514" y="192" width="26" height="2" shape-rendering="crispEdges" fill="rgb(91,68,9)"/>
<rect x="514" y="194" width="26" height="2" shape-rendering="crispEdges" fill="rgb(58,43,5)"/>
<rect x="514" y="196" width="26" height="2" shape-rendering="crispEdges" fill="rgb(31,23,3)"/>
<rect x="514" y="198" width="26" height="2" shape-rendering="crispEdges" fill="rgb(11,8,1)"/>
<rect x="514" y="200" width="26" height="2" shape-rendering="crispEdges" fill="rgb(1,0,0)"/>
<rect x="514" y="202" width="26" height="2" shape-rendering="crispEdges" fill="rgb(1,0,0)"/>
<rect x="514" y="204" width="26" height="2" shape-rendering="crispEdges" fill="rgb(11,8,1)"/>
<rect x="514" y="206" width="26" height="2" shape-rendering="crispEdges" fill="rgb(31,23,3)"/>
<rect x="514" y="208" width="26" height="2" shape-rendering="crispEdges" fill="rgb(58,43,5)"/>
<rect x="514" y="210" width="26" height="2" shape-rendering="crispEdges" fill="rgb(91,68,9)"/>
<rect x="514" y="212" width="26" height="2" shape-rendering="crispEdges" fill="rgb(127,95,12)"/>
<rect x="514" y="214" width="26" height="2" shape-rendering="crispEdges" fill="rgb(163,122,16)"/>
<rect x="514" y="216" width="26" height="2" shape-rendering="crispEdges" fill="rgb(196,147,19)"/>
<rect x="514" y="218" width="26" height="2" shape-rendering="crispEdges" fill="rgb(223,167,22)"/>
<rect x="514" y="220" width="26" height="2" shape-rendering="crispEdges" fill="rgb(243,182,24)"/>
<rect x="514" y="222" width="26" height="2" shape-rendering="crispEdges" fill="rgb(253,189,25)"/>
<rect x="514" y="224" width="26" height="2" shape-rendering="crispEdges" fill="rgb(253,189,25)"/>
<rect x="514" y="226" width="26" height="2" shape-rendering="crispEdges" fill="rgb(243,182,24)"/>
<rect x="514" y="228" width="26" height="2" shape-rendering="crispEdges" fill="rgb(223,167,22)"/>
<rect x="514" y="230" width="26" height="2" shape-rendering="crispEdges" fill="rgb(196,147,19)"/>
<rect x="514" y="232" width="26" height="2" shape-rendering="crispEdges" fill="rgb(163,122,16)"/>
<rect x="514" y="234" width="26" height="2" shape-rendering="crispEdges" fill="rgb(127,95,12)"/>
<rect x="514" y="236" width="26" height="2" shape-rendering="crispEdges" fill="rgb(91,68,9)"/>
<rect x="514" y="238" width="26" height="2" shape-rendering="crispEdges" fill="rgb(58,43,5)"/>
<rect x="514" y="240" width="26" height="2" shape-rendering="crispEdges" fill="rgb(31,23,3)"/>
<rect x="514" y="242" width="26" height="2" shape-rendering="crispEdges" fill="rgb(11,8,1)"/>
<rect x="514" y="244" width="26" height="2" shape-rendering="crispEdges" fill="rgb(1,0,0)"/>
<rect x="514" y="246" width="26" height="2" shape-rendering="crispEdges" fill="rgb(1,0,0)"/>
<rect x="514" y="248" width="26" height="2" shape-rendering="crispEdges" fill="rgb(11,8,1)"/>
<rect x="514" y="250" width="26" height="2" shape-rendering="crispEdges" fill="rgb(31,23,3)"/>
<rect x="514" y="252" width="26" height="2" shape-rendering="crispEdges" fill="rgb(58,43,5)"/>
<rect x="514" y="254" width="26" height="2" shape-rendering="crispEdges" fill="rgb(91,68,9)"/>
<rect x="514" y="256" width="26" height="2" shape-rendering="crispEdges" fill="rgb(127,95,12)"/>
<rect x="514" y="258" width="26" height="2" shape-rendering="crispEdges" fill="rgb(163,122,16)"/>
<rect x="514" y="260" width="26" height="2" shape-rendering="crispEdges" fill="rgb(196,147,19)"/>
<rect x="514" y="262" width="26" height="2" shape-rendering="crispEdges" fill="rgb(223,167,22)"/>
<rect x="514" y="264" width="26" height="2" shape-rendering="crispEdges" fill="rgb(243,182,24)"/>
<rect x="514" y="266" width="26" height="2" shape-rendering="crispEdges" fill="rgb(253,189,25)"/>
<rect x="514" y="268" width="26" height="2" shape-rendering="crispEdges" fill="rgb(253,189,25)"/>
<rect x="514" y="270" width="26" height="2" shape-rendering="crispEdges" fill="rgb(243,182,24)"/>
<rect x="514" y="272" width="26" height="2" shape-rendering="crispEdges" fill="rgb(223,167,22)"/>
<rect x="514" y="274" width="26" height="2" shape-rendering="crispEdges" fill="rgb(196,147,19)"/>
<rect x="514" y="276" width="26" height="2" shape-rendering="crispEdges" fill="rgb(163,122,16)"/>
<rect x="514" y="278" width="26" height="2" shape-rendering="crispEdges" fill="rgb(127,95,12)"/>
<rect x="514" y="280" width="26" height="2" shape-rendering="crispEdges" fill="rgb(91,68,9)"/>
<rect x="514" y="282" width="26" height="2" shape-rendering="crispEdges" fill="rgb(58,43,5)"/>
<rect x="514" y="284" width="26" height="2" shape-rendering="crispEdges" fill="rgb(31,23,3)"/>
<rect x="514" y="286" width="26" height="2" shape-rendering="crispEdges" fill="rgb(11,8,1)"/>
<rect x="514" y="288" width="26" height="2" shape-rendering="crispEdges" fill="rgb(1,0,0)"/>
<rect x="514" y="290" width="26" height="2" shape-rendering="crispEdges" fill="rgb(1,0,0)"/>
<rect x="514" y="292" width="26" height="2" shape-rendering="crispEdges" fill="rgb(11,8,1)"/>
<rect x="514" y="294" width="26" height="2" shape-rendering="crispEdges" fill="rgb(31,23,3)"/>
<rect x="514" y="296" width="26" height="2" shape-rendering="crispEdges" fill="rgb(58,43,5)"/>
<rect x="514" y="298" width="26" height="2" shape-rendering="crispEdges" fill="rgb(91,68,9)"/>
<rect x="514" y="300" width="26" height="2" shape-rendering="crispEdges" fill="rgb(127,95,12)"/>
<rect x="514" y="302" width="26" height="2" shape-rendering="crispEdges" fill="rgb(163,122,16)"/>
<rect x="514" y="304" width="26" height="2" shape-rendering="crispEdges" fill="rgb(196,147,19)"/>
<rect x="514" y="306" width="26" height="2" shape-rendering="crispEdges" fill="rgb(223,167,22)"/>
<rect x="514" y="308" width="26" height="2" shape-rendering="crispEdges" fill="rgb(243,182,24)"/>
<rect x="514" y="310" width="26" height="2" shape-rendering="crispEdges" fill="rgb(253,189,25)"/>
<line x1="548.0" y1="44.0" x2="548.0" y2="316.0" stroke="#475569" stroke-width="1.2"/>
<polyline points="626.0,48.0 624.4,50.0 619.8,52.0 612.5,54.0 603.2,56.0 592.6,58.0 581.4,60.0 570.8,62.0 561.5,64.0 554.2,66.0 549.6,68.0 548.0,70.0 549.6,72.0 554.2,74.0 561.5,76.0 570.8,78.0 581.4,80.0 592.6,82.0 603.2,84.0 612.5,86.0 619.8,88.0 624.4,90.0 626.0,92.0 624.4,94.0 619.8,96.0 612.5,98.0 603.2,100.0 592.6,102.0 581.4,104.0 570.8,106.0 561.5,108.0 554.2,110.0 549.6,112.0 548.0,114.0 549.6,116.0 554.2,118.0 561.5,120.0 570.8,122.0 581.4,124.0 592.6,126.0 603.2,128.0 612.5,130.0 619.8,132.0 624.4,134.0 626.0,136.0 624.4,138.0 619.8,140.0 612.5,142.0 603.2,144.0 592.6,146.0 581.4,148.0 570.8,150.0 561.5,152.0 554.2,154.0 549.6,156.0 548.0,158.0 549.6,160.0 554.2,162.0 561.5,164.0 570.8,166.0 581.4,168.0 592.6,170.0 603.2,172.0 612.5,174.0 619.8,176.0 624.4,178.0 626.0,180.0 624.4,182.0 619.8,184.0 612.5,186.0 603.2,188.0 592.6,190.0 581.4,192.0 570.8,194.0 561.5,196.0 554.2,198.0 549.6,200.0 548.0,202.0 549.6,204.0 554.2,206.0 561.5,208.0 570.8,210.0 581.4,212.0 592.6,214.0 603.2,216.0 612.5,218.0 619.8,220.0 624.4,222.0 626.0,224.0 624.4,226.0 619.8,228.0 612.5,230.0 603.2,232.0 592.6,234.0 581.4,236.0 570.8,238.0 561.5,240.0 554.2,242.0 549.6,244.0 548.0,246.0 549.6,248.0 554.2,250.0 561.5,252.0 570.8,254.0 581.4,256.0 592.6,258.0 603.2,260.0 612.5,262.0 619.8,264.0 624.4,266.0 626.0,268.0 624.4,270.0 619.8,272.0 612.5,274.0 603.2,276.0 592.6,278.0 581.4,280.0 570.8,282.0 561.5,284.0 554.2,286.0 549.6,288.0 548.0,290.0 549.6,292.0 554.2,294.0 561.5,296.0 570.8,298.0 581.4,300.0 592.6,302.0 603.2,304.0 612.5,306.0 619.8,308.0 624.4,310.0 626.0,312.0" fill="none" stroke="#dc2626" stroke-width="2.2"/>
<text x="580.0" y="30.0" text-anchor="middle" font-size="13" fill="#475569">intensity</text>
<line x1="640.0" y1="224.0" x2="640.0" y2="268.0" stroke="#475569" stroke-width="1.2"/><path d="M640.0 268.0 L643.4 260.0 L636.6 260.0Z" fill="#475569"/><path d="M640.0 224.0 L636.6 232.0 L643.4 232.0Z" fill="#475569"/>
<text x="648.0" y="251.0" font-weight="700" font-size="16">β</text>
<line x1="626.0" y1="268.0" x2="644.0" y2="268.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="626.0" y1="224.0" x2="644.0" y2="224.0" stroke="#94a3b8" stroke-width="1"/>
<text x="634.0" y="97.0" font-size="13">n = 2</text>
<text x="634.0" y="141.0" font-size="13">n = 1</text>
<text x="634.0" y="185.0" font-size="13">n = 0</text>
</g></svg>"""),
("single-slit", "Single-slit diffraction: the path difference between the edges is a sin θ, and the intensity graph has a wide central maximum between −λ/a and +λ/a.", """<svg viewBox="0 0 684 332" role="img" aria-labelledby="t-ss" xmlns="http://www.w3.org/2000/svg">
<title id="t-ss">Single-slit diffraction: path difference between the edges of the slit, and the intensity graph with a wide central maximum</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<line x1="96.0" y1="40.0" x2="96.0" y2="96.0" stroke="#1f2937" stroke-width="5"/>
<line x1="96.0" y1="216.0" x2="96.0" y2="272.0" stroke="#1f2937" stroke-width="5"/>
<line x1="22.0" y1="86.0" x2="22.0" y2="226.0" stroke="#2563eb" stroke-width="2"/>
<line x1="40.0" y1="86.0" x2="40.0" y2="226.0" stroke="#2563eb" stroke-width="2"/>
<line x1="58.0" y1="86.0" x2="58.0" y2="226.0" stroke="#2563eb" stroke-width="2"/>
<line x1="8.0" y1="156.0" x2="90.0" y2="156.0" stroke="#dc2626" stroke-width="1.5"/><path d="M87.5 156.0 L77.5 151.8 L77.5 160.2Z" fill="#dc2626"/>
<line x1="96.0" y1="96.0" x2="237.0" y2="44.7" stroke="#dc2626" stroke-width="1.8"/><path d="M232.7 46.2 L221.9 45.7 L224.8 53.6Z" fill="#dc2626"/>
<circle cx="96.0" cy="96.0" r="3.2" fill="#1f2937"/>
<line x1="96.0" y1="156.0" x2="237.0" y2="104.7" stroke="#dc2626" stroke-width="1.8"/><path d="M232.7 106.2 L221.9 105.7 L224.8 113.6Z" fill="#dc2626"/>
<circle cx="96.0" cy="156.0" r="3.2" fill="#1f2937"/>
<line x1="96.0" y1="216.0" x2="237.0" y2="164.7" stroke="#dc2626" stroke-width="1.8"/><path d="M232.7 166.2 L221.9 165.7 L224.8 173.6Z" fill="#dc2626"/>
<circle cx="96.0" cy="216.0" r="3.2" fill="#1f2937"/>
<line x1="96.0" y1="156.0" x2="246.0" y2="156.0" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="5 4"/>
<path d="M165.5 130.7 A74.0 74.0 0 0 1 170.0 156.0" fill="none" stroke="#b45309" stroke-width="1.8"/>
<text x="178.0" y="146.0" font-weight="700" font-size="16" fill="#b45309">θ</text>
<line x1="96.0" y1="96.0" x2="134.6" y2="202.0" stroke="#15803d" stroke-width="1.8" stroke-dasharray="4 3"/>
<line x1="96.0" y1="216.0" x2="134.6" y2="202.0" stroke="#15803d" stroke-width="4.5"/>
<text x="126.0" y="250.0" font-weight="700" font-size="14" fill="#15803d">path difference</text>
<text x="126.0" y="268.0" font-weight="700" font-size="14" fill="#15803d">NQ = a sin θ ≈ aθ</text>
<line x1="130.0" y1="236.0" x2="116.5" y2="212.0" stroke="#6b7280" stroke-width="1"/>
<text x="88.0" y="88.0" text-anchor="end" font-weight="700" font-size="15">L</text>
<text x="105.0" y="176.0" font-weight="700" font-size="15">M</text>
<text x="88.0" y="236.0" text-anchor="end" font-weight="700" font-size="15">N</text>
<text x="140.6" y="220.0" font-weight="700" font-size="15">Q</text>
<line x1="80.0" y1="96.0" x2="80.0" y2="216.0" stroke="#475569" stroke-width="1.2"/><path d="M80.0 216.0 L83.4 208.0 L76.6 208.0Z" fill="#475569"/><path d="M80.0 96.0 L76.6 104.0 L83.4 104.0Z" fill="#475569"/>
<text x="72.0" y="182.0" text-anchor="end" font-weight="700" font-size="16" font-style="italic">a</text>
<text x="20.0" y="30.0" font-size="13" fill="#475569">plane wave on a slit of width a</text>
<line x1="280.0" y1="262.0" x2="668.0" y2="262.0" stroke="#1f2937" stroke-width="1.4"/>
<path d="M672.0 262.0 L662.0 257.8 L662.0 266.2Z" fill="#1f2937"/>
<line x1="470.0" y1="262.0" x2="470.0" y2="38.0" stroke="#1f2937" stroke-width="1.2"/>
<path d="M470.0 34.0 L465.8 44.0 L474.2 44.0Z" fill="#1f2937"/>
<polyline points="284.4,261.8 287.0,261.6 289.5,261.3 292.1,260.9 294.6,260.6 297.2,260.2 299.8,259.8 302.3,259.4 304.9,259.1 307.4,258.9 310.0,258.8 312.6,258.7 315.1,258.8 317.7,258.9 320.2,259.2 322.8,259.5 325.4,259.9 327.9,260.3 330.5,260.8 333.0,261.2 335.6,261.6 338.2,261.8 340.7,262.0 343.3,262.0 345.8,261.8 348.4,261.5 351.0,260.9 353.5,260.2 356.1,259.4 358.6,258.4 361.2,257.4 363.8,256.4 366.3,255.3 368.9,254.4 371.4,253.6 374.0,253.0 376.6,252.6 379.1,252.6 381.7,252.8 384.2,253.3 386.8,254.2 389.4,255.2 391.9,256.5 394.5,257.8 397.0,259.2 399.6,260.4 402.2,261.4 404.7,261.9 407.3,261.9 409.8,261.2 412.4,259.6 415.0,257.0 417.5,253.3 420.1,248.5 422.6,242.3 425.2,234.9 427.8,226.3 430.3,216.4 432.9,205.5 435.4,193.6 438.0,180.9 440.6,167.7 443.1,154.2 445.7,140.7 448.2,127.4 450.8,114.6 453.4,102.7 455.9,91.9 458.5,82.4 461.0,74.6 463.6,68.5 466.2,64.4 468.7,62.3 471.3,62.3 473.8,64.4 476.4,68.5 479.0,74.6 481.5,82.4 484.1,91.9 486.6,102.7 489.2,114.6 491.8,127.4 494.3,140.7 496.9,154.2 499.4,167.7 502.0,180.9 504.6,193.6 507.1,205.5 509.7,216.4 512.2,226.3 514.8,234.9 517.4,242.3 519.9,248.5 522.5,253.3 525.0,257.0 527.6,259.6 530.2,261.2 532.7,261.9 535.3,261.9 537.8,261.4 540.4,260.4 543.0,259.2 545.5,257.8 548.1,256.5 550.6,255.2 553.2,254.2 555.8,253.3 558.3,252.8 560.9,252.6 563.4,252.6 566.0,253.0 568.6,253.6 571.1,254.4 573.7,255.3 576.2,256.4 578.8,257.4 581.4,258.4 583.9,259.4 586.5,260.2 589.0,260.9 591.6,261.5 594.2,261.8 596.7,262.0 599.3,262.0 601.8,261.8 604.4,261.6 607.0,261.2 609.5,260.8 612.1,260.3 614.6,259.9 617.2,259.5 619.8,259.2 622.3,258.9 624.9,258.8 627.4,258.7 630.0,258.8 632.6,258.9 635.1,259.1 637.7,259.4 640.2,259.8 642.8,260.2 645.4,260.6 647.9,260.9 650.5,261.3 653.0,261.6 655.6,261.8" fill="none" stroke="#dc2626" stroke-width="2.4"/>
<line x1="342.0" y1="262.0" x2="342.0" y2="268.0" stroke="#1f2937" stroke-width="1.2"/>
<text x="342.0" y="284.0" text-anchor="middle" font-size="13">−2λ/a</text>
<line x1="406.0" y1="262.0" x2="406.0" y2="268.0" stroke="#1f2937" stroke-width="1.2"/>
<text x="406.0" y="284.0" text-anchor="middle" font-size="13">−λ/a</text>
<line x1="470.0" y1="262.0" x2="470.0" y2="268.0" stroke="#1f2937" stroke-width="1.2"/>
<text x="470.0" y="284.0" text-anchor="middle" font-size="13">0</text>
<line x1="534.0" y1="262.0" x2="534.0" y2="268.0" stroke="#1f2937" stroke-width="1.2"/>
<text x="534.0" y="284.0" text-anchor="middle" font-size="13">λ/a</text>
<line x1="598.0" y1="262.0" x2="598.0" y2="268.0" stroke="#1f2937" stroke-width="1.2"/>
<text x="598.0" y="284.0" text-anchor="middle" font-size="13">2λ/a</text>
<text x="660.0" y="252.0" text-anchor="middle" font-weight="700" font-size="16">θ</text>
<text x="480.0" y="44.0" font-size="13">intensity I</text>
<text x="504.0" y="90.0" font-weight="700" font-size="14">central maximum</text>
<text x="504.0" y="107.0" font-size="13">(bright and wide)</text>
<line x1="502.0" y1="94.0" x2="482.0" y2="91.0" stroke="#6b7280" stroke-width="1"/>
<text x="612.0" y="196.0" text-anchor="middle" font-size="13">weak secondary</text>
<text x="612.0" y="212.0" text-anchor="middle" font-size="13">maximum</text>
<line x1="600.0" y1="218.0" x2="564.7" y2="248.0" stroke="#6b7280" stroke-width="1"/>
<line x1="406.0" y1="304.0" x2="534.0" y2="304.0" stroke="#475569" stroke-width="1.2"/><path d="M534.0 304.0 L526.0 300.6 L526.0 307.4Z" fill="#475569"/><path d="M406.0 304.0 L414.0 307.4 L414.0 300.6Z" fill="#475569"/>
<text x="470.0" y="322.0" text-anchor="middle" font-weight="700" font-size="14">angular width 2λ/a</text>
<line x1="406.0" y1="288.0" x2="406.0" y2="308.0" stroke="#cbd5e1" stroke-width="1"/>
<line x1="534.0" y1="288.0" x2="534.0" y2="308.0" stroke="#cbd5e1" stroke-width="1"/>
</g></svg>"""),
],
"formulas": [
("Wavefront", "surface of constant phase; rays ⊥ wavefront", "point source: spherical; star: plane"),
("Refraction (Huygens)", "sin i / sin r = v₁/v₂ = n₂/n₁", "v₂ = 2 × 10⁸ m/s in glass ⇒ n = 1.5"),
("Light in a medium", "v = c/n; λ = λ₀/n; ν unchanged", "600 nm in water (n = 4/3) ⇒ 450 nm"),
("Phase and path difference", "φ = (2π/λ) × path difference", "λ/4 ⇒ φ = π/2"),
("Two-source intensity", "I = 4I₀ cos²(φ/2)", "path difference λ/4 ⇒ I = 2I₀"),
("Bright fringe", "path difference nλ; x = nλD/d", "n = 0 gives the central bright fringe"),
("Dark fringe", "path difference (n + ½)λ; x = (n + ½)λD/d", "first dark fringe at x = β/2"),
("Fringe width", "β = λD/d", "500 nm, 1 m, 0.5 mm ⇒ β = 1 mm"),
("Angular fringe width", "θ = λ/d (independent of D)", "500 nm, 0.5 mm ⇒ 10⁻³ rad"),
("Fringe width in a medium", "β′ = β/n", "1 mm in air ⇒ 0.75 mm in water"),
("Single-slit minima", "a sin θ = nλ (n = ±1, ±2, …)", "first minimum at θ ≈ λ/a"),
("Central maximum", "angular width 2λ/a; linear width 2λD/a", "600 nm, 0.2 mm, 1.5 m ⇒ 9 mm"),
],
"worked": [
("What is the shape of the wavefront in each case? (a) Light from a distant star reaching the Earth. (b) Light coming out of a convex lens when a point source is kept at its focus. (c) Light diverging from a point source. (d) A plane wave after reflection from a concave mirror. (2 marks)", """
<ol>
<li>(a) <b>Plane</b> — a small part of a very large sphere is almost flat.</li>
<li>(b) <b>Plane</b> — the lens makes the rays parallel, and wavefronts are perpendicular to rays.</li>
<li>(c) <b>Spherical</b> (diverging).</li>
<li>(d) <b>Spherical</b>, converging to the focus of the mirror.</li>
</ol>
<p class="ans">(a) plane, (b) plane, (c) spherical diverging, (d) spherical converging. (½ mark each)</p>
"""),
("Light of wavelength 600 nm in air enters water of refractive index 4/3. Find the frequency, speed and wavelength of (a) the reflected light, (b) the refracted light. Why is the frequency the same in both? (Take c = 3 × 10⁸ m/s.) (3 marks)", """
<ol>
<li>(a) Reflected light stays in air: λ = <b>600 nm</b>, v = <b>3 × 10⁸ m/s</b>, ν = c/λ = (3 × 10⁸)/(600 × 10⁻⁹) = <b>5 × 10¹⁴ Hz</b>.</li>
<li>(b) Refracted light: ν = <b>5 × 10¹⁴ Hz</b> (unchanged); v = c/n = (3 × 10⁸)/(4/3) = <b>2.25 × 10⁸ m/s</b>; λ = v/ν = 600/(4/3) = <b>450 nm</b>.</li>
<li>The atoms of the medium are set oscillating at the frequency of the incident light and give out light of that same frequency, so both the reflected and the refracted waves have the incident frequency.</li>
</ol>
<p class="ans">Only the speed and wavelength change on refraction; the frequency is fixed by the source.</p>
"""),
("(a) State Huygens' principle. (b) Use it to prove Snell's law for a plane wavefront passing from a rarer to a denser medium, with a labelled diagram. (c) Does the speed of light increase or decrease in the denser medium according to this result? (5 marks)", """
<ol>
<li>(a) Every point on a wavefront is a source of secondary wavelets, which spread out in all directions with the speed of the wave in that medium. The forward envelope (common tangent) of these wavelets gives the new wavefront. <i>(1 mark)</i></li>
<li>(b) Diagram as in Fig. 2, with AB, CE, i, r and the two media labelled. <i>(1 mark)</i></li>
<li>In time τ the disturbance goes from B to C in medium 1, so BC = v₁τ. In the same time the wavelet from A grows to radius AE = v₂τ in medium 2. The tangent CE is the refracted wavefront.</li>
<li>In triangle ABC, sin i = BC/AC = v₁τ/AC. In triangle AEC, sin r = AE/AC = v₂τ/AC. Dividing, <b>sin i/sin r = v₁/v₂</b>, a constant.</li>
<li>With v₁ = c/n₁ and v₂ = c/n₂: sin i/sin r = n₂/n₁, i.e. <b>n₁ sin i = n₂ sin r</b>. <i>(2 marks for the steps)</i></li>
<li>(c) In the denser medium the ray bends towards the normal, so r &lt; i and sin i/sin r &gt; 1. Hence v₂ &lt; v₁: the speed <b>decreases</b>. <i>(1 mark)</i></li>
</ol>
<p class="ans">n₁ sin i = n₂ sin r, and light is slower in the denser medium, as Foucault's experiment confirmed.</p>
"""),
("In a Young's double-slit experiment the slits are 0.30 mm apart and the screen is 1.5 m away. The fifth bright fringe is 1.25 cm from the central bright fringe. Find the wavelength of the light and the fringe width. (2 marks)", """
<ol>
<li>For the nth bright fringe x = nλD/d, so λ = xd/(nD).</li>
<li>λ = (1.25 × 10⁻² × 0.30 × 10⁻³)/(5 × 1.5) = 5.0 × 10⁻⁷ m = <b>500 nm</b>.</li>
<li>β = x/5 = 1.25 cm/5 = <b>2.5 mm</b>.</li>
</ol>
<p class="ans">λ = 500 nm (5000 Å); β = 2.5 mm.</p>
"""),
("A beam containing two wavelengths, 650 nm and 520 nm, is used in a double-slit experiment with d = 2 mm and D = 1.2 m. Find (a) the distance of the third bright fringe of 650 nm from the central maximum, (b) the least distance from the central maximum at which bright fringes of both wavelengths coincide. (3 marks)", """
<ol>
<li>(a) x₃ = 3λD/d = (3 × 650 × 10⁻⁹ × 1.2)/(2 × 10⁻³) = 1.17 × 10⁻³ m = <b>1.17 mm</b>.</li>
<li>(b) Let the nth bright fringe of 650 nm fall on the mth bright fringe of 520 nm: n × 650 = m × 520, so n/m = 520/650 = <b>4/5</b>.</li>
<li>The smallest whole numbers are n = 4 and m = 5.</li>
<li>x = 4λ₁D/d = (4 × 650 × 10⁻⁹ × 1.2)/(2 × 10⁻³) = 1.56 × 10⁻³ m = <b>1.56 mm</b>. Check: (5 × 520 × 10⁻⁹ × 1.2)/(2 × 10⁻³) = 1.56 mm ✓.</li>
</ol>
<p class="ans">(a) 1.17 mm; (b) 1.56 mm, where the 4th bright fringe of 650 nm meets the 5th of 520 nm.</p>
"""),
("In a double-slit experiment the intensity at a point where the path difference is λ is K. What is the intensity where the path difference is (a) λ/4, (b) λ/3? (2 marks)", """
<ol>
<li>I = 4I₀ cos²(φ/2) with φ = (2π/λ) × path difference. For path difference λ: φ = 2π, so K = 4I₀.</li>
<li>(a) φ = π/2: I = 4I₀ cos² 45° = 4I₀ × ½ = 2I₀ = <b>K/2</b>.</li>
<li>(b) φ = 2π/3: I = 4I₀ cos² 60° = 4I₀ × ¼ = I₀ = <b>K/4</b>.</li>
</ol>
<p class="ans">(a) K/2, (b) K/4.</p>
"""),
("Light of wavelength 600 nm falls normally on a slit 0.2 mm wide, and the diffraction pattern is seen on a screen 1.5 m away. Find (a) the angular width of the central maximum, (b) its linear width. (c) What happens to the width if the slit is made half as wide? (3 marks)", """
<ol>
<li>(a) The first minima are at θ = ±λ/a, with λ/a = (600 × 10⁻⁹)/(0.2 × 10⁻³) = 3 × 10⁻³ rad. Angular width = 2λ/a = <b>6 × 10⁻³ rad</b> (about 0.34°).</li>
<li>(b) Linear width = 2λD/a = 6 × 10⁻³ × 1.5 = 9 × 10⁻³ m = <b>9 mm</b>.</li>
<li>(c) Width ∝ 1/a, so halving the slit width <b>doubles</b> it to <b>18 mm</b>. The band also becomes less bright, because less light passes through the slit and it is spread over a larger area.</li>
</ol>
<p class="ans">(a) 6 × 10⁻³ rad, (b) 9 mm, (c) it becomes 18 mm.</p>
"""),
("(a) What are coherent sources? Why can two independent sodium lamps not produce an interference pattern? (b) Write the expression for fringe width in Young's experiment and state the effect on it of (i) increasing the slit separation, (ii) moving the screen away. (c) With d = 0.5 mm, D = 1.0 m and λ = 500 nm, find the fringe width in air, and when the whole apparatus is immersed in water (n = 4/3). (5 marks)", """
<ol>
<li>(a) Sources are coherent if the phase difference between their waves stays <b>constant with time</b>. <i>(1 mark)</i></li>
<li>Light from each lamp undergoes sudden, random phase changes in times of the order of 10⁻¹⁰ s. The phase difference between two lamps therefore changes rapidly, the maxima and minima keep shifting, and only a uniform average intensity (2I₀) is seen. <i>(1 mark)</i></li>
<li>(b) <b>β = λD/d</b>. (i) β decreases when d increases. (ii) β increases when D increases. <i>(1 mark)</i></li>
<li>(c) In air: β = (500 × 10⁻⁹ × 1.0)/(0.5 × 10⁻³) = 1.0 × 10⁻³ m = <b>1.0 mm</b>. <i>(1 mark)</i></li>
<li>In water λ′ = λ/n = 500/(4/3) = 375 nm, so β′ = β/n = 1.0 × ¾ = <b>0.75 mm</b>. <i>(1 mark)</i></li>
</ol>
<p class="ans">β = 1.0 mm in air and 0.75 mm in water: the fringes come closer together because the wavelength is shorter in water.</p>
"""),
],
"mistakes": [
("Changing the frequency in a medium", "“Light slows down in glass, so its frequency decreases.”", "Frequency stays the same. Speed and wavelength both decrease: v = c/n, λ = λ₀/n."),
("Mixing up the two slit conditions", "Writing a sin θ = λ as the condition for a bright band in single-slit diffraction.", "Single slit: a sin θ = nλ gives MINIMA. Double slit: d sin θ = nλ gives MAXIMA."),
("Wrong width of the central maximum", "Taking the angular width of the central maximum as λ/a.", "λ/a is the half-width (centre to first minimum). The full angular width is 2λ/a; the linear width is 2λD/a."),
("Unclear definition of coherence", "“Coherent sources have the same amplitude and colour.”", "Coherent sources have a constant phase difference in time (and hence the same frequency)."),
("Incomplete Huygens diagram", "Drawing only rays, with no wavefronts, wavelet or labels, or marking i between the wavefront and the normal.", "Draw wavefronts AB and CE, the wavelet from A of radius v₂τ, and mark i between AB and the surface (equal to the angle between ray and normal)."),
("Unit slips in β = λD/d", "Putting λ = 500, D = 1 and d = 0.5 directly into the formula.", "Convert everything to metres first: 500 × 10⁻⁹ m, 1 m, 0.5 × 10⁻³ m ⇒ β = 10⁻³ m."),
("Saying energy is lost at dark fringes", "“Light energy is destroyed at the minima.”", "Energy is only redistributed: what is missing at the dark fringes appears at the bright fringes."),
],
"revision": [
"Wavefront: surface of constant phase; rays are perpendicular to it.",
"Point source: spherical wavefront; line source: cylindrical; very distant source: plane.",
"Huygens: each point of a wavefront sends out secondary wavelets; their forward envelope is the new wavefront.",
"Refraction: sin i/sin r = v₁/v₂ = n₂/n₁; light is slower in the denser medium.",
"Reflection: AE = BC = vτ, congruent triangles, so i = r.",
"On refraction frequency is unchanged; v = c/n and λ = λ₀/n.",
"Plane wave through a convex lens or off a concave mirror: converging spherical wavefront; through a prism: tilted plane wavefront.",
"Coherent sources: phase difference constant in time; two independent lamps are never coherent.",
"φ = (2π/λ) × path difference; I = 4I₀ cos²(φ/2); incoherent sources give 2I₀.",
"Bright: path difference nλ. Dark: path difference (n + ½)λ.",
"Fringe width β = λD/d; all fringes equally spaced; angular width λ/d does not depend on D.",
"In a medium of index n, β becomes β/n; with white light the central fringe is white.",
"Single slit: minima at a sin θ = nλ; secondary maxima near ±(n + ½)λ/a (n = 1, 2, …), quickly getting weaker.",
"Central maximum: angular width 2λ/a, linear width 2λD/a — wider for a narrower slit or a longer wavelength.",
"At angle λ/d the double slit has a maximum; at angle λ/a the single slit has a minimum.",
"Interference and diffraction redistribute energy; they do not create or destroy it.",
],
"practice": [
("cbse-class-12-physics-mock-papers.html", "Class 12 Physics mock papers"),
("notes/class-12/physics/ray-optics-and-optical-instruments.html", "Previous chapter notes: Ray Optics"),
("virtual-labs/physics/39-wave-motion.html", "Virtual lab: wave motion (wavelength, frequency, speed)"),
("formula-board/", "Formula Board revision cards"),
],
}
