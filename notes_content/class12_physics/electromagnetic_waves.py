"""Class 12 Physics — Chapter 8: Electromagnetic Waves (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "electromagnetic-waves",
"class": "12", "subject": "Physics", "subject_slug": "physics", "number": 8,
"title": "Electromagnetic Waves",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-12",
"unit": "Unit V · Electromagnetic Waves",
"description": "CBSE Class 12 Physics Chapter 8 notes: displacement current and the Ampere–Maxwell law, how accelerated charges produce electromagnetic waves, their transverse nature, speed c = 1/√(μ₀ε₀), energy and momentum, and the electromagnetic spectrum with production, detection and uses — with diagrams, solved numericals and common mistakes.",
"glance": """
<p>A changing magnetic field makes an electric field (Faraday). Maxwell added the missing half: a <b>changing electric field makes a magnetic field</b>, through a term he called the <b>displacement current</b>. The two changing fields keep regenerating each other and travel through empty space as an <b>electromagnetic wave</b> at the speed of light. The chapter is short, but Units V and VI together carry 18 marks, and it is a dependable source of 1-, 2- and 3-mark questions.</p>
<ul>
  <li><b>Displacement current</b> i<sub>d</sub> = ε₀ dΦ<sub>E</sub>/dt — why Ampere's law fails for a charging capacitor and how Maxwell fixed it.</li>
  <li><b>Transverse nature</b>: E ⊥ B ⊥ direction of travel, E and B in phase, E₀ = cB₀.</li>
  <li><b>Speed</b> c = 1/√(μ₀ε₀) in vacuum; v = 1/√(με) in a medium.</li>
  <li><b>Electromagnetic spectrum</b> in order of wavelength, with how each band is produced and detected.</li>
  <li>One or two <b>uses</b> of each band — radar, remote controls, LASIK, X-ray imaging, cancer therapy.</li>
</ul>
""",
"concepts": [
("Why Maxwell needed a new kind of current", """
<p>By the middle of the nineteenth century two links between electricity and magnetism were known: an electric current produces a magnetic field (Oersted, Ampere), and a changing magnetic field produces an emf (Faraday). Maxwell asked whether the reverse of Faraday's law is also true — does a <b>changing electric field</b> produce a magnetic field? He showed that it must, otherwise Ampere's circuital law gives contradictory answers.</p>
<p>Putting this new term into the equations led Maxwell to predict waves of electric and magnetic fields travelling at about 3 × 10⁸ m s⁻¹ — the measured speed of light. So light itself is an electromagnetic wave. <b>Hertz</b> produced and detected such waves in the laboratory in 1887. <b>Jagadish Chandra Bose</b> produced and observed waves of much shorter wavelength (about 25 mm down to 5 mm) in 1895, and <b>Marconi</b> sent electromagnetic waves over many kilometres, which led to radio communication.</p>
"""),
("Ampere's law fails for a charging capacitor", """
<p>Ampere's circuital law says that the line integral of B round a closed loop equals μ₀ times the current crossing <b>any</b> surface bounded by that loop:</p>
<p class="eq">∮ B · dl = μ₀ i</p>
<p>Take a parallel-plate capacitor being charged by a current i(t) (Fig. 1). Draw a circular loop of radius r round the wire, near the capacitor.</p>
<ul>
  <li>Choose a <b>flat disc</b> S₁ bounded by the loop. The wire passes through it, so ∮ B · dl = B(2πr) = μ₀ i, giving B = μ₀i/(2πr).</li>
  <li>Now choose a <b>pot-shaped surface</b> S₂ with the same rim, whose bottom lies in the gap between the plates. No charge crosses the gap, so the current through S₂ is zero and the law gives B = 0.</li>
</ul>
<p>The same loop gives two different values of B — a contradiction. Something must be crossing S₂. What does pass through it is a <b>changing electric field</b>: as charge builds up on the plates, the field between them grows.</p>
"""),
("Displacement current and the Ampere–Maxwell law", """
<p>Let the plates have area A and charge Q at some instant. The field in the gap is E = Q/(ε₀A), directed from the + plate to the − plate, and nearly all of it passes through the bottom of S₂. So the electric flux through S₂ is</p>
<p class="eq">Φ<sub>E</sub> = EA = Q/ε₀</p>
<p>Differentiating with time: dΦ<sub>E</sub>/dt = (1/ε₀)(dQ/dt) = i/ε₀, so</p>
<p class="eq">ε₀ (dΦ<sub>E</sub>/dt) = dQ/dt = i</p>
<p>The quantity ε₀ dΦ<sub>E</sub>/dt has the units of current and is exactly equal to the conduction current in the wire. Maxwell called it the <b>displacement current</b>:</p>
<p class="eq">i<sub>d</sub> = ε₀ dΦ<sub>E</sub>/dt</p>
<p>Adding it to the conduction current i<sub>c</sub> gives the <b>Ampere–Maxwell law</b>, which works for every surface:</p>
<p class="eq">∮ B · dl = μ₀ (i<sub>c</sub> + i<sub>d</sub>) = μ₀ i<sub>c</sub> + μ₀ε₀ dΦ<sub>E</sub>/dt</p>
<p>Points to remember for answers:</p>
<ul>
  <li>Through S₁ only i<sub>c</sub> flows; through S₂ only i<sub>d</sub>. Both equal i, so both surfaces now give the same B. The <b>total current (i<sub>c</sub> + i<sub>d</sub>) is continuous</b> round the whole circuit, including the gap.</li>
  <li>Displacement current is <b>not a flow of charge</b>. It is a changing electric flux that produces a magnetic field just as a real current does.</li>
  <li>Inside a conducting wire, i<sub>d</sub> is negligible; in the vacuum between the plates, i<sub>c</sub> = 0. In general both may be present.</li>
  <li>For a <b>steady</b> field (or a fully charged capacitor with DC), dΦ<sub>E</sub>/dt = 0, so i<sub>d</sub> = 0 and Ampere's original law is enough.</li>
  <li>Because a changing E produces B, and a changing B produces E (Faraday), the two fields can sustain each other with no charges or currents nearby. This is the basis of electromagnetic waves.</li>
</ul>
"""),
("Maxwell's equations (for reference)", """
<p>All of electricity and magnetism is summarised by four equations. You are not asked to derive them, but recognising them helps:</p>
<ol>
  <li><b>Gauss's law for electricity:</b> ∮ E · dA = Q/ε₀ (charges are sources of E).</li>
  <li><b>Gauss's law for magnetism:</b> ∮ B · dA = 0 (no isolated magnetic poles).</li>
  <li><b>Faraday's law:</b> ∮ E · dl = −dΦ<sub>B</sub>/dt (a changing B makes E).</li>
  <li><b>Ampere–Maxwell law:</b> ∮ B · dl = μ₀i<sub>c</sub> + μ₀ε₀ dΦ<sub>E</sub>/dt (a current or a changing E makes B).</li>
</ol>
<p>Together with the Lorentz force F = q(E + v × B), these describe how fields act on charges.</p>
"""),
("Sources of electromagnetic waves", """
<p>A charge at rest produces only an electric field. A charge moving with constant velocity (a steady current) produces steady electric and magnetic fields that do not change in time, so it does not radiate. <b>Only an accelerated charge radiates electromagnetic waves.</b></p>
<p>Consider a charge oscillating to and fro with frequency ν. Its oscillating electric field produces an oscillating magnetic field, which in turn produces an oscillating electric field, and so on; the disturbance spreads outwards as a wave. The <b>frequency of the wave equals the frequency of oscillation of the charge</b>, and the energy carried away comes from the source.</p>
<p>Hertz's waves, made by oscillating charges in a spark circuit, were in the radio range, with frequencies far below those of light. Visible light has frequencies near 10¹⁵ Hz, far beyond what any electronic circuit can drive, so light is produced instead by electrons in atoms changing energy levels. This is why it was hard to confirm Maxwell's theory directly with light from a circuit.</p>
"""),
("Nature of electromagnetic waves", """
<p>For a wave travelling along the z-axis (Fig. 2), the electric field is along x and the magnetic field is along y:</p>
<p class="eq">E<sub>x</sub> = E₀ sin(kz − ωt),  B<sub>y</sub> = B₀ sin(kz − ωt)</p>
<p>where k = 2π/λ is the propagation constant and ω = 2πν is the angular frequency. From these we read off the key properties:</p>
<ul>
  <li><b>Transverse:</b> E and B are perpendicular to each other and to the direction of propagation. The wave travels along <b>E × B</b>.</li>
  <li><b>In phase:</b> E and B reach their maxima and zeros at the same places and times.</li>
  <li><b>Speed:</b> ω/k = νλ = c, and Maxwell's theory gives c = 1/√(μ₀ε₀) = 3 × 10⁸ m s⁻¹ in vacuum. All electromagnetic waves, from radio to gamma rays, travel at this same speed in vacuum.</li>
  <li><b>Ratio of amplitudes:</b> E₀/B₀ = c (and at every instant E/B = c).</li>
  <li><b>No medium needed:</b> the oscillating quantities are fields, not particles of matter, so the waves cross empty space — light reaches us from the Sun and distant stars.</li>
  <li><b>In a material medium</b> of permittivity ε and permeability μ, the speed is v = 1/√(με), which is less than c. The refractive index of the medium is n = c/v. The frequency stays the same; the wavelength gets shorter.</li>
</ul>
<p class="eq">c = 1/√(μ₀ε₀) = 1/√(4π × 10⁻⁷ × 8.854 × 10⁻¹²) ≈ 3.0 × 10⁸ m s⁻¹</p>
"""),
("Energy and momentum carried by the waves", """
<p>Electromagnetic waves carry <b>energy</b>: sunlight warms the ground, and a microwave oven heats food. The energy is shared equally between the electric and magnetic fields.</p>
<p>They also carry <b>momentum</b>. If a wave delivers energy U to a surface that absorbs it completely, the momentum delivered is</p>
<p class="eq">p = U/c  (total absorption);  p = 2U/c  (total reflection)</p>
<p>Because momentum is delivered at a rate, the wave exerts a force and therefore a <b>radiation pressure</b> on the surface. It is tiny for ordinary sources — which is why we do not feel pushed by sunlight — but it is measurable, and it pushes the dust in a comet's tail away from the Sun.</p>
"""),
("The electromagnetic spectrum", """
<p>Electromagnetic waves of all wavelengths form the <b>electromagnetic spectrum</b>. The bands are named mainly by how they are produced and detected; they have no sharp edges and overlap a little. All obey c = νλ in vacuum, so a shorter wavelength means a higher frequency (and more energetic photons).</p>
<table>
<tr><th>Band</th><th>Wavelength range</th><th>Produced by</th><th>Detected by</th></tr>
<tr><td>Radio</td><td>&gt; 0.1 m</td><td>rapid acceleration of electrons in aerials</td><td>receivers' aerials</td></tr>
<tr><td>Microwave</td><td>0.1 m to 1 mm</td><td>klystron, magnetron, Gunn diode</td><td>point-contact diodes</td></tr>
<tr><td>Infrared</td><td>1 mm to 700 nm</td><td>vibrating atoms and molecules (hot bodies)</td><td>thermopile, bolometer, infrared film</td></tr>
<tr><td>Visible light</td><td>700 nm to 400 nm</td><td>electrons in atoms dropping to lower energy levels</td><td>the eye, photocells, film</td></tr>
<tr><td>Ultraviolet</td><td>400 nm to 1 nm</td><td>inner-shell electrons changing levels; arcs; the Sun</td><td>photocells, film</td></tr>
<tr><td>X-rays</td><td>1 nm to 10⁻³ nm</td><td>X-ray tubes; inner-shell electrons</td><td>film, Geiger tube, ionisation chamber</td></tr>
<tr><td>Gamma rays</td><td>&lt; 10⁻³ nm</td><td>radioactive decay of nuclei</td><td>film, Geiger tube, ionisation chamber</td></tr>
</table>
<p>The order from long to short wavelength — <b>radio, microwave, infrared, visible, ultraviolet, X-rays, gamma rays</b> — is asked almost every year.</p>
"""),
("Radio waves and microwaves", """
<p><b>Radio waves</b> come from accelerated charges in conducting wires. They are used in radio and television broadcasting and in mobile communication. The AM band runs from about 530 kHz to 1710 kHz; short-wave bands go up to about 54 MHz; television uses roughly 54 MHz to 890 MHz; FM radio uses 88 MHz to 108 MHz; cellular phones use the ultra-high-frequency (UHF) band.</p>
<p><b>Microwaves</b> are short-wavelength radio waves produced by special vacuum tubes (klystrons, magnetrons and Gunn diodes). Their short wavelength makes them suitable for <b>radar</b> in aircraft navigation and for speed guns that measure the speed of balls and vehicles. In a <b>microwave oven</b> the frequency is chosen to match the resonant frequency of water molecules, so energy goes into the water in food, raising its temperature; the oven heats the food rather than the container.</p>
"""),
("Infrared waves and visible light", """
<p><b>Infrared</b> waves are given out by hot bodies and molecules and are often called <b>heat waves</b>, because water molecules present in most materials absorb them readily and warm up. Uses: infrared lamps in physiotherapy; keeping Earth warm through the <b>greenhouse effect</b> (incoming visible light is absorbed by the ground and re-emitted as infrared, which is trapped by gases such as carbon dioxide and water vapour); infrared detectors on Earth-observation satellites and in the military; and infrared LEDs in the <b>remote controls</b> of TVs and other household appliances.</p>
<p><b>Visible light</b> is the narrow band, about 4 × 10¹⁴ Hz to 7 × 10¹⁴ Hz (700 nm to 400 nm), that our eyes detect. Other animals see different ranges: snakes can detect infrared, and many insects can see well into the ultraviolet.</p>
"""),
("Ultraviolet, X-rays and gamma rays", """
<p><b>Ultraviolet</b> rays extend from about 400 nm down to about 1 nm. The Sun is a strong source; most of its ultraviolet is absorbed by the <b>ozone layer</b> in the stratosphere, which protects us, since large doses harm skin and eyes. Ordinary glass absorbs much of the UV, so welders wear goggles or face shields with special glass to protect their eyes from the intense UV of the welding arc. Because UV can be focused into very narrow beams, it is used for precise eye surgery (<b>LASIK</b>); UV lamps <b>kill germs</b> in water purifiers.</p>
<p><b>X-rays</b> lie roughly between 1 nm and 10⁻³ nm (the band overlaps the ultraviolet on one side and gamma rays on the other). They are produced by bombarding a metal target with high-energy electrons. They are used as a <b>diagnostic tool in medicine</b> and to treat certain kinds of cancer. Since X-rays damage living tissue, exposure must be kept as low as possible.</p>
<p><b>Gamma rays</b> have the shortest wavelengths, below about 10⁻³ nm (10⁻¹² m), and come from nuclear reactions and radioactive nuclei. They are the most penetrating radiation; in medicine they are used to <b>destroy cancer cells</b>.</p>
"""),
],
"diagrams": [
("displacement", "A capacitor being charged: the loop C bounds a flat disc S₁ (crossed by the conduction current i) and a pot-shaped surface S₂ (crossed only by the changing electric field in the gap). The displacement current through S₂, ε₀ dΦE/dt, equals i.", """
<svg viewBox="0 0 600 330" role="img" aria-labelledby="t-dc" xmlns="http://www.w3.org/2000/svg">
<title id="t-dc">Charging capacitor with an Amperian loop, a flat surface and a pot-shaped surface</title>
<defs><marker id="ah-dc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#b91c1c"/></marker>
<marker id="ae-dc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#7c3aed"/></marker></defs>
<!-- wires -->
<line x1="20" y1="170" x2="246" y2="170" stroke="#3a4a63" stroke-width="3"/>
<line x1="314" y1="170" x2="580" y2="170" stroke="#3a4a63" stroke-width="3"/>
<line x1="70" y1="170" x2="100" y2="170" stroke="#b91c1c" stroke-width="3" marker-end="url(#ah-dc)"/>
<line x1="470" y1="170" x2="500" y2="170" stroke="#b91c1c" stroke-width="3" marker-end="url(#ah-dc)"/>
<!-- flat surface S1 and loop -->
<ellipse cx="150" cy="170" rx="16" ry="55" fill="#fde68a" fill-opacity=".55"/>
<!-- pot-shaped surface S2 -->
<path d="M150 115 C 215 104, 272 100, 280 112 L280 228 C 272 240, 215 236, 150 225" fill="#bbf7d0" fill-opacity=".45" stroke="#15803d" stroke-width="2" stroke-dasharray="6 4"/>
<ellipse cx="150" cy="170" rx="16" ry="55" fill="none" stroke="#1f2937" stroke-width="2.4"/>
<!-- plates -->
<rect x="246" y="80" width="7" height="180" fill="#b91c1c"/>
<rect x="308" y="80" width="7" height="180" fill="#1d4ed8"/>
<!-- E field between plates -->
<g stroke="#7c3aed" stroke-width="1.8">
<line x1="257" y1="92" x2="303" y2="92" marker-end="url(#ae-dc)"/>
<line x1="257" y1="135" x2="303" y2="135" marker-end="url(#ae-dc)"/>
<line x1="257" y1="205" x2="303" y2="205" marker-end="url(#ae-dc)"/>
<line x1="257" y1="248" x2="303" y2="248" marker-end="url(#ae-dc)"/>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="249" y="70" text-anchor="middle" font-weight="700" fill="#b91c1c">+Q</text>
<text x="312" y="70" text-anchor="middle" font-weight="700" fill="#1d4ed8">−Q</text>
<text x="85" y="160" text-anchor="middle" font-weight="700" fill="#b91c1c">i</text>
<text x="485" y="160" text-anchor="middle" font-weight="700" fill="#b91c1c">i</text>
<line x1="80" y1="166" x2="60" y2="66" stroke="#6b7280"/><text x="20" y="40" font-weight="700">conduction current i</text><text x="20" y="56">(charges flow in the wire)</text>
<line x1="150" y1="115" x2="170" y2="66" stroke="#6b7280"/><text x="180" y="40" font-weight="700">Amperian loop C</text><text x="180" y="56">(radius r, round the wire)</text>
<line x1="152" y1="200" x2="100" y2="282" stroke="#6b7280"/><text x="20" y="298" font-weight="700">flat disc S₁</text><text x="20" y="314">(i passes through it)</text>
<line x1="230" y1="235" x2="250" y2="282" stroke="#6b7280"/><text x="200" y="298" font-weight="700" fill="#15803d">pot-shaped surface S₂</text><text x="200" y="314">(no charge crosses it)</text>
<line x1="300" y1="125" x2="380" y2="100" stroke="#6b7280"/><text x="384" y="84" font-weight="700" fill="#7c3aed">growing field E in the gap</text><text x="384" y="100">gives displacement current</text><text x="384" y="116">i<tspan font-size="10" dy="4">d</tspan><tspan dy="-4"> = ε₀ dΦ</tspan><tspan font-size="10" dy="4">E</tspan><tspan dy="-4">/dt = i</tspan></text>
<line x1="315" y1="252" x2="390" y2="262" stroke="#6b7280"/><text x="394" y="258" font-weight="700">capacitor plates</text><text x="394" y="274">(area A, charging)</text>
</g>
</svg>
"""),
("wave", "A plane electromagnetic wave travelling along z: E oscillates along x, B along y, in phase, each perpendicular to the other and to the direction of travel (E × B points along z).", """
<svg viewBox="0 0 640 330" role="img" aria-labelledby="t-wv" xmlns="http://www.w3.org/2000/svg">
<title id="t-wv">Electric and magnetic field vectors of a plane electromagnetic wave travelling along the z-axis</title>
<defs><marker id="ah-wv" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#1f2937"/></marker></defs>
<!-- axes -->
<line x1="70" y1="175" x2="590" y2="175" stroke="#1f2937" stroke-width="1.8" marker-end="url(#ah-wv)"/>
<line x1="70" y1="175" x2="70" y2="52" stroke="#1f2937" stroke-width="1.8" marker-end="url(#ah-wv)"/>
<line x1="70" y1="175" x2="18" y2="219" stroke="#1f2937" stroke-width="1.8" marker-end="url(#ah-wv)"/>
<!-- E field vectors (along x) -->
<g stroke="#dc2626" stroke-width="1.4" opacity=".75">
<line x1="85" y1="175" x2="85" y2="140.3"/><line x1="100" y1="175" x2="100" y2="112.5"/><line x1="115" y1="175" x2="115" y2="97"/><line x1="130" y1="175" x2="130" y2="97"/><line x1="145" y1="175" x2="145" y2="112.5"/><line x1="160" y1="175" x2="160" y2="140.3"/>
<line x1="190" y1="175" x2="190" y2="209.7"/><line x1="205" y1="175" x2="205" y2="237.5"/><line x1="220" y1="175" x2="220" y2="253"/><line x1="235" y1="175" x2="235" y2="253"/><line x1="250" y1="175" x2="250" y2="237.5"/><line x1="265" y1="175" x2="265" y2="209.7"/>
<line x1="295" y1="175" x2="295" y2="140.3"/><line x1="310" y1="175" x2="310" y2="112.5"/><line x1="325" y1="175" x2="325" y2="97"/><line x1="340" y1="175" x2="340" y2="97"/><line x1="355" y1="175" x2="355" y2="112.5"/><line x1="370" y1="175" x2="370" y2="140.3"/>
<line x1="400" y1="175" x2="400" y2="209.7"/><line x1="415" y1="175" x2="415" y2="237.5"/><line x1="430" y1="175" x2="430" y2="253"/><line x1="445" y1="175" x2="445" y2="253"/><line x1="460" y1="175" x2="460" y2="237.5"/><line x1="475" y1="175" x2="475" y2="209.7"/>
</g>
<!-- B field vectors (along y, drawn obliquely) -->
<g stroke="#2563eb" stroke-width="1.4" opacity=".75">
<line x1="85" y1="175" x2="70.2" y2="187.4"/><line x1="100" y1="175" x2="73.4" y2="197.3"/><line x1="115" y1="175" x2="81.9" y2="202.8"/><line x1="130" y1="175" x2="96.9" y2="202.8"/><line x1="145" y1="175" x2="118.4" y2="197.3"/><line x1="160" y1="175" x2="145.2" y2="187.4"/>
<line x1="190" y1="175" x2="204.8" y2="162.6"/><line x1="205" y1="175" x2="231.6" y2="152.7"/><line x1="220" y1="175" x2="253.1" y2="147.2"/><line x1="235" y1="175" x2="268.1" y2="147.2"/><line x1="250" y1="175" x2="276.6" y2="152.7"/><line x1="265" y1="175" x2="279.8" y2="162.6"/>
<line x1="295" y1="175" x2="280.2" y2="187.4"/><line x1="310" y1="175" x2="283.4" y2="197.3"/><line x1="325" y1="175" x2="291.9" y2="202.8"/><line x1="340" y1="175" x2="306.9" y2="202.8"/><line x1="355" y1="175" x2="328.4" y2="197.3"/><line x1="370" y1="175" x2="355.2" y2="187.4"/>
<line x1="400" y1="175" x2="414.8" y2="162.6"/><line x1="415" y1="175" x2="441.6" y2="152.7"/><line x1="430" y1="175" x2="463.1" y2="147.2"/><line x1="445" y1="175" x2="478.1" y2="147.2"/><line x1="460" y1="175" x2="486.6" y2="152.7"/><line x1="475" y1="175" x2="489.8" y2="162.6"/>
</g>
<!-- E curve -->
<path d="M70,175 L74,165.4 L78,156 L82,146.9 L86,138.1 L90,129.9 L94,122.4 L98,115.5 L102,109.6 L106,104.6 L110,100.5 L114,97.6 L118,95.7 L122,95 L126,95.4 L130,97 L134,99.7 L138,103.4 L142,108.2 L146,114 L150,120.6 L154,128 L158,136 L162,144.7 L166,153.7 L170,163.1 L174,172.6 L178,182.2 L182,191.6 L186,200.9 L190,209.7 L194,218.1 L198,225.8 L202,232.8 L206,239 L210,244.3 L214,248.6 L218,251.8 L222,253.9 L226,254.9 L230,254.8 L234,253.5 L238,251.1 L242,247.6 L246,243.1 L250,237.5 L254,231.1 L258,223.9 L262,216 L266,207.5 L270,198.6 L274,189.3 L278,179.8 L282,170.2 L286,160.7 L290,151.4 L294,142.5 L298,134 L302,126.1 L306,118.9 L310,112.5 L314,106.9 L318,102.4 L322,98.9 L326,96.5 L330,95.2 L334,95.1 L338,96.1 L342,98.2 L346,101.4 L350,105.7 L354,111 L358,117.2 L362,124.2 L366,131.9 L370,140.3 L374,149.1 L378,158.4 L382,167.8 L386,177.4 L390,186.9 L394,196.3 L398,205.3 L402,214 L406,222 L410,229.4 L414,236 L418,241.8 L422,246.6 L426,250.3 L430,253 L434,254.6 L438,255 L442,254.3 L446,252.4 L450,249.5 L454,245.4 L458,240.4 L462,234.5 L466,227.6 L470,220.1 L474,211.9 L478,203.1 L482,194 L486,184.6 L490,175" fill="none" stroke="#dc2626" stroke-width="2.6"/>
<!-- B curve -->
<path d="M70,175 L69.9,178.4 L69.9,181.8 L70.1,185 L70.3,188.2 L70.8,191.1 L71.6,193.8 L72.7,196.2 L74.2,198.4 L76.1,200.1 L78.4,201.6 L81.1,202.6 L84.3,203.3 L88,203.6 L92.2,203.4 L96.9,202.8 L102,201.9 L107.6,200.5 L113.6,198.8 L120.1,196.8 L126.9,194.4 L134,191.8 L141.4,188.9 L149.1,185.8 L157,182.6 L164.9,179.3 L173,175.9 L181,172.4 L189.1,169.1 L197,165.8 L204.8,162.6 L212.3,159.6 L219.6,156.9 L226.6,154.4 L233.2,152.1 L239.4,150.3 L245.3,148.7 L250.6,147.6 L255.5,146.8 L260,146.5 L263.9,146.5 L267.4,147 L270.3,147.8 L272.9,149.1 L274.9,150.7 L276.6,152.7 L277.9,155 L278.8,157.5 L279.4,160.4 L279.8,163.4 L280,166.6 L280.1,169.9 L280,173.3 L280,176.7 L279.9,180.1 L280,183.4 L280.2,186.6 L280.6,189.6 L281.2,192.5 L282.1,195 L283.4,197.3 L285.1,199.3 L287.1,200.9 L289.7,202.2 L292.6,203 L296.1,203.5 L300,203.5 L304.5,203.2 L309.4,202.4 L314.7,201.3 L320.6,199.7 L326.8,197.9 L333.4,195.6 L340.4,193.1 L347.7,190.4 L355.2,187.4 L363,184.2 L370.9,180.9 L379,177.6 L387,174.1 L395.1,170.7 L403,167.4 L410.9,164.2 L418.6,161.1 L426,158.2 L433.1,155.6 L439.9,153.2 L446.4,151.2 L452.4,149.5 L458,148.1 L463.1,147.2 L467.8,146.6 L472,146.4 L475.7,146.7 L478.9,147.4 L481.6,148.4 L483.9,149.9 L485.8,151.6 L487.3,153.8 L488.4,156.2 L489.2,158.9 L489.7,161.8 L489.9,165 L490.1,168.2 L490.1,171.6 L490,175" fill="none" stroke="#2563eb" stroke-width="2.6"/>
<!-- wavelength marker -->
<g stroke="#374151" stroke-width="1.2"><line x1="122" y1="70" x2="122" y2="88"/><line x1="332" y1="70" x2="332" y2="88"/><line x1="122" y1="79" x2="332" y2="79"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="227" y="71" text-anchor="middle" font-weight="700" font-style="italic">λ</text>
<text x="80" y="58" font-weight="700">x</text>
<text x="10" y="238" font-weight="700">y</text>
<text x="598" y="180" font-weight="700">z</text>
<line x1="434" y1="254" x2="470" y2="286" stroke="#6b7280"/><text x="400" y="302" font-weight="700" fill="#dc2626">Electric field E</text><text x="400" y="318">(oscillates along x)</text>
<line x1="96" y1="203" x2="120" y2="282" stroke="#6b7280"/><text x="60" y="298" font-weight="700" fill="#2563eb">Magnetic field B</text><text x="60" y="314">(oscillates along y)</text>
<text x="505" y="128" font-weight="700">direction of</text><text x="505" y="144" font-weight="700">propagation</text><text x="505" y="160">(speed c)</text>
<text x="200" y="302">E ⊥ B ⊥ z ;  E₀ = cB₀</text>
</g>
</svg>
"""),
("spectrum", "The electromagnetic spectrum in order of wavelength, with the approximate boundaries in vacuum and one common use of each band (band widths not to scale).", """
<svg viewBox="0 0 660 250" role="img" aria-labelledby="t-sp" xmlns="http://www.w3.org/2000/svg">
<title id="t-sp">Electromagnetic spectrum from radio waves to gamma rays with wavelength boundaries and uses</title>
<defs>
<linearGradient id="vis-sp" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ef4444"/><stop offset=".2" stop-color="#f97316"/><stop offset=".4" stop-color="#facc15"/><stop offset=".6" stop-color="#22c55e"/><stop offset=".8" stop-color="#3b82f6"/><stop offset="1" stop-color="#7c3aed"/></linearGradient>
<marker id="ah-sp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#374151"/></marker>
</defs>
<g stroke="#374151" stroke-width="1.6">
<line x1="40" y1="28" x2="620" y2="28" marker-end="url(#ah-sp)"/>
<line x1="620" y1="56" x2="40" y2="56" marker-end="url(#ah-sp)"/>
</g>
<g stroke="#ffffff" stroke-width="1.5">
<rect x="15" y="78" width="90" height="48" fill="#c7d2fe"/>
<rect x="105" y="78" width="90" height="48" fill="#a5b4fc"/>
<rect x="195" y="78" width="90" height="48" fill="#fca5a5"/>
<rect x="285" y="78" width="90" height="48" fill="url(#vis-sp)"/>
<rect x="375" y="78" width="90" height="48" fill="#c4b5fd"/>
<rect x="465" y="78" width="90" height="48" fill="#d1d5db"/>
<rect x="555" y="78" width="90" height="48" fill="#9ca3af"/>
</g>
<g stroke="#374151" stroke-width="1.2">
<line x1="105" y1="126" x2="105" y2="136"/><line x1="195" y1="126" x2="195" y2="136"/><line x1="285" y1="126" x2="285" y2="136"/><line x1="375" y1="126" x2="375" y2="136"/><line x1="465" y1="126" x2="465" y2="136"/><line x1="555" y1="126" x2="555" y2="136"/>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<text x="330" y="22" font-weight="700">frequency and photon energy increase</text>
<text x="330" y="72" font-weight="700">wavelength increases</text>
<g font-weight="700">
<text x="60" y="107">Radio</text><text x="150" y="107">Microwave</text><text x="240" y="107">Infrared</text><text x="330" y="107" fill="#ffffff">Visible</text><text x="420" y="107">Ultraviolet</text><text x="510" y="107">X-rays</text><text x="600" y="107">γ-rays</text>
</g>
<g font-size="12">
<text x="105" y="152">0.1 m</text><text x="195" y="152">1 mm</text><text x="285" y="152">700 nm</text><text x="375" y="152">400 nm</text><text x="465" y="152">1 nm</text><text x="555" y="152">10⁻³ nm</text>
</g>
<g font-size="12" fill="#374151">
<text x="60" y="182">radio, TV,</text><text x="60" y="198">mobile phones</text>
<text x="150" y="182">radar,</text><text x="150" y="198">ovens</text>
<text x="240" y="182">TV remotes,</text><text x="240" y="198">physiotherapy</text>
<text x="330" y="182">human</text><text x="330" y="198">vision</text>
<text x="420" y="182">kills germs,</text><text x="420" y="198">LASIK surgery</text>
<text x="510" y="182">medical</text><text x="510" y="198">imaging</text>
<text x="600" y="182">cancer</text><text x="600" y="198">treatment</text>
</g>
<text x="330" y="236" font-size="12" fill="#6b7280">Boundaries are approximate wavelengths in vacuum · band widths not to scale</text>
</g>
</svg>
"""),
],
"formulas": [
("Displacement current", "i(d) = ε₀ dΦ(E)/dt", "charging capacitor: i(d) = dQ/dt = i(c)"),
("Flux between capacitor plates", "Φ(E) = EA = Q/ε₀", "so ε₀ dΦ(E)/dt = dQ/dt"),
("Ampere–Maxwell law", "∮ B · dl = μ₀ i(c) + μ₀ε₀ dΦ(E)/dt", "steady fields: last term is zero"),
("B inside the gap (circular plates, radius R)", "B = μ₀ i(d) r / (2πR²) for r ≤ R", "i = 0.2 A, R = 6 cm, r = 3 cm ⇒ 3.3 × 10⁻⁷ T"),
("Plane wave along z", "Eₓ = E₀ sin(kz − ωt), Bᵧ = B₀ sin(kz − ωt)", "E, B in phase; travel along E × B"),
("Wave relations", "k = 2π/λ, ω = 2πν, c = νλ = ω/k", "ν = 98.3 MHz ⇒ λ = 3.05 m"),
("Speed in vacuum", "c = 1/√(μ₀ε₀) ≈ 3 × 10⁸ m s⁻¹", "same for all EM waves in vacuum"),
("Speed in a medium", "v = 1/√(με), n = c/v", "n = 1.5 ⇒ v = 2 × 10⁸ m s⁻¹"),
("Field amplitudes", "E₀ = cB₀ (E/B = c)", "B₀ = 510 nT ⇒ E₀ = 153 V m⁻¹"),
("Momentum delivered", "p = U/c (absorbed), p = 2U/c (reflected)", "U = 6.48 × 10⁵ J ⇒ p = 2.16 × 10⁻³ kg m s⁻¹"),
("Spectrum order (long → short λ)", "radio, microwave, IR, visible, UV, X-ray, γ", "visible: 700 nm (red) to 400 nm (violet)"),
],
"worked": [
("A plane electromagnetic wave of frequency 25 MHz travels in free space along the x-direction. At a particular point and instant the electric field is E = 6.3 ĵ V m⁻¹. Find B at that point and instant, and the wavelength. (2 marks)", """
<ol>
<li>Magnitude: B = E/c = 6.3/(3 × 10⁸) = <b>2.1 × 10⁻⁸ T</b>.</li>
<li>Direction: the wave travels along E × B, i.e. along +x. With E along ĵ, we need ĵ × B̂ = î, so B̂ = k̂ (since ĵ × k̂ = î). B is along <b>+z</b>.</li>
<li>λ = c/ν = (3 × 10⁸)/(25 × 10⁶) = <b>12 m</b>.</li>
</ol>
<p class="ans">B = 2.1 × 10⁻⁸ k̂ T; λ = 12 m.</p>
"""),
("The amplitude of the magnetic field of a harmonic electromagnetic wave in vacuum is 510 nT. What is the amplitude of its electric field? An FM station broadcasts at 98.3 MHz — what is the wavelength of its waves? (2 marks)", """
<ol>
<li>E₀ = cB₀ = 3 × 10⁸ × 510 × 10⁻⁹ = <b>153 V m⁻¹</b> (= 153 N C⁻¹).</li>
<li>λ = c/ν = (3 × 10⁸)/(98.3 × 10⁶) = <b>3.05 m</b> (radio band).</li>
</ol>
"""),
("The magnetic field of an electromagnetic wave in vacuum is B<sub>y</sub> = 2 × 10⁻⁷ sin(0.5 × 10³ x + 1.5 × 10¹¹ t) T. (a) Find its wavelength and frequency. (b) Write an expression for its electric field. (c) In which direction does it travel? (3 marks)", """
<ol>
<li>Compare with B₀ sin(kx + ωt): k = 0.5 × 10³ m⁻¹ and ω = 1.5 × 10¹¹ rad s⁻¹.</li>
<li>λ = 2π/k = 2π/500 = <b>1.26 × 10⁻² m ≈ 1.26 cm</b>; ν = ω/2π = 1.5 × 10¹¹/(2π) = <b>2.39 × 10¹⁰ Hz ≈ 23.9 GHz</b> (microwave). Check: νλ = ω/k = 3 × 10⁸ m s⁻¹ ✓.</li>
<li>E₀ = cB₀ = 3 × 10⁸ × 2 × 10⁻⁷ = 60 V m⁻¹. E must be perpendicular to both B (along y) and the line of travel (x), so it lies along z: <b>E<sub>z</sub> = 60 sin(0.5 × 10³ x + 1.5 × 10¹¹ t) V m⁻¹</b>.</li>
<li>The phase is (kx + ωt), so the wave travels along <b>−x</b>. Check: ẑ × ŷ = −x̂, which agrees with the direction of E × B.</li>
</ol>
"""),
("A capacitor is made of two circular plates, each of radius 12 cm, separated by 5.0 cm in air. It is being charged by an external source with a constant current of 0.15 A. (a) Find the capacitance and the rate at which the potential difference between the plates changes. (b) Find the displacement current across the plates. (c) Is Kirchhoff's first rule (junction rule) valid at each plate? (3 marks)", """
<ol>
<li>A = πr² = π(0.12)² = 4.52 × 10⁻² m². C = ε₀A/d = (8.854 × 10⁻¹² × 4.52 × 10⁻²)/0.05 = <b>8.0 × 10⁻¹² F = 8.0 pF</b>.</li>
<li>Q = CV ⇒ dQ/dt = C dV/dt ⇒ dV/dt = i/C = 0.15/(8.01 × 10⁻¹²) = <b>1.87 × 10¹⁰ V s⁻¹</b>.</li>
<li>i<sub>d</sub> = ε₀ dΦ<sub>E</sub>/dt = dQ/dt = <b>0.15 A</b>, equal to the conduction current.</li>
<li>Yes — provided the current “through” the gap is taken to be the displacement current. Then the current arriving at each plate equals the current leaving it, so the junction rule holds.</li>
</ol>
"""),
("Light with an energy flux of 18 W cm⁻² falls normally on a non-reflecting surface of area 20 cm². Find the energy delivered in 30 minutes and the average force on the surface. How would the force change if the surface were a perfect reflector? (3 marks)", """
<ol>
<li>Power received = 18 W cm⁻² × 20 cm² = 360 W. Energy in 30 min: U = 360 × 1800 = <b>6.48 × 10⁵ J</b>.</li>
<li>For complete absorption, momentum delivered p = U/c = 6.48 × 10⁵/(3 × 10⁸) = 2.16 × 10⁻³ kg m s⁻¹.</li>
<li>Average force F = p/t = 2.16 × 10⁻³/1800 = <b>1.2 × 10⁻⁶ N</b>.</li>
<li>A perfect reflector reverses the light's momentum, so p = 2U/c and the force <b>doubles</b> to 2.4 × 10⁻⁶ N.</li>
</ol>
"""),
("Name the part of the electromagnetic spectrum that (a) is used in radar systems for aircraft navigation, (b) is used in remote switches of household appliances, (c) is absorbed by the ozone layer, (d) is used to destroy cancer cells, (e) is produced by bombarding a metal target with high-speed electrons, (f) is used in LASIK eye surgery. Arrange (a), (b) and (c) in increasing order of frequency. (3 marks)", """
<ol>
<li>(a) <b>Microwaves</b> (b) <b>Infrared</b> (c) <b>Ultraviolet</b> (d) <b>Gamma rays</b> (e) <b>X-rays</b> (f) <b>Ultraviolet</b>.</li>
<li>Increasing frequency means decreasing wavelength: <b>microwaves &lt; infrared &lt; ultraviolet</b>.</li>
</ol>
"""),
("Why are infrared waves called heat waves? How does a microwave oven heat food but not the container? (2 marks)", """
<ol>
<li>Infrared waves are readily absorbed by water molecules present in most materials. The absorbed energy increases the thermal motion of the molecules, so the body warms up — hence “heat waves”.</li>
<li>The microwave frequency is chosen to match the resonant frequency of water molecules. The water in food absorbs the energy and heats up; dry containers (glass, porcelain) absorb little, so they are warmed only by contact with the hot food.</li>
</ol>
"""),
("(a) Using the example of a capacitor being charged, explain why Ampere's circuital law needs modification. Show that the displacement current ε₀ dΦ<sub>E</sub>/dt between the plates equals the conduction current in the wire, and write the Ampere–Maxwell law. (b) A parallel-plate capacitor with circular plates of radius 6 cm is being charged by a current of 0.2 A. Find the displacement current and the magnetic field between the plates at 3 cm from the axis. (5 marks)", """
<ol>
<li><b>(a) The contradiction.</b> Take a circular loop of radius r round the wire leading to the capacitor. With the flat disc bounded by the loop as the surface, the current i crosses it, so ∮ B · dl = μ₀i and B = μ₀i/(2πr). With a pot-shaped surface on the same rim passing through the gap, no current crosses it, so ∮ B · dl = 0. One loop gives two values of B, so the law is incomplete.</li>
<li><b>Displacement current.</b> If the plates (area A) carry charge Q, the field in the gap is E = Q/(ε₀A), and the flux through the pot-shaped surface is Φ<sub>E</sub> = EA = Q/ε₀. Then ε₀ dΦ<sub>E</sub>/dt = dQ/dt = i. So the quantity i<sub>d</sub> = ε₀ dΦ<sub>E</sub>/dt equals the conduction current.</li>
<li><b>Ampere–Maxwell law:</b> ∮ B · dl = μ₀(i<sub>c</sub> + i<sub>d</sub>) = μ₀i<sub>c</sub> + μ₀ε₀ dΦ<sub>E</sub>/dt. Now both surfaces give the same result, and the total current is continuous.</li>
<li><b>(b)</b> i<sub>d</sub> = i = <b>0.2 A</b>. The field in the gap is uniform, so a circle of radius r = 3 cm encloses the fraction r²/R² of the flux, i.e. a displacement current i<sub>d</sub>r²/R².</li>
<li>Ampere–Maxwell law round that circle: B(2πr) = μ₀ i<sub>d</sub> r²/R² ⇒ B = μ₀ i<sub>d</sub> r/(2πR²).</li>
<li>B = (4π × 10⁻⁷ × 0.2 × 0.03)/(2π × 0.06²) = (2 × 10⁻⁷ × 0.2 × 0.03)/0.0036 = <b>3.3 × 10⁻⁷ T</b>.</li>
</ol>
<p class="ans">i<sub>d</sub> = 0.2 A; B = 3.3 × 10⁻⁷ T at r = 3 cm. (At the rim, r = R, it would be μ₀i/(2πR) = 6.7 × 10⁻⁷ T — the same as near a wire carrying 0.2 A.)</p>
"""),
],
"mistakes": [
("Displacement current as moving charge", "“Displacement current is the flow of electrons across the gap of the capacitor.”", "No charge crosses the gap. Displacement current is ε₀ times the rate of change of electric flux; it produces a magnetic field like a real current."),
("Inverting the amplitude ratio", "B₀ = cE₀, so B₀ = 3 × 10⁸ × 6.3 T.", "E₀ = cB₀, so B₀ = E₀/c — the magnetic field in tesla is a very small number."),
("Saying EM waves need a medium", "“Like sound, electromagnetic waves need air to travel.”", "They are oscillating fields and travel through vacuum at c; a medium only slows them to v = 1/√(με)."),
("Wrong source of radiation", "“A steady current in a wire radiates electromagnetic waves.”", "Only accelerated (for example, oscillating) charges radiate; the wave frequency equals the oscillation frequency."),
("Mixing up E, B and propagation directions", "Drawing E and B parallel, or 90° out of phase.", "E ⊥ B ⊥ direction of travel, E and B in phase, and the wave moves along E × B."),
("Getting the spectrum order wrong", "Putting X-rays beyond gamma rays, or infrared on the violet side of visible.", "Long → short λ: radio, microwave, infrared, visible (red → violet), ultraviolet, X-rays, gamma rays."),
("Different speeds for different bands", "“Gamma rays travel faster than radio waves because they have more energy.”", "All electromagnetic waves travel at the same speed c in vacuum; they differ in frequency and wavelength."),
],
"revision": [
"A changing electric field produces a magnetic field — the idea Maxwell added to Ampere's law.",
"Displacement current: i(d) = ε₀ dΦ(E)/dt; for a charging capacitor it equals the conduction current dQ/dt.",
"Ampere–Maxwell law: ∮ B · dl = μ₀ i(c) + μ₀ε₀ dΦ(E)/dt; the total current (conduction + displacement) is continuous.",
"Displacement current is not a flow of charge; it is zero for steady (DC, fully charged) conditions.",
"Only accelerated charges radiate; wave frequency = frequency of the oscillating charge.",
"EM waves are transverse: E ⊥ B ⊥ direction of travel, and E × B gives the direction of travel.",
"E and B oscillate in phase: Eₓ = E₀ sin(kz − ωt), Bᵧ = B₀ sin(kz − ωt).",
"c = 1/√(μ₀ε₀) = 3 × 10⁸ m s⁻¹ in vacuum for every EM wave; in a medium v = 1/√(με).",
"E₀ = cB₀; c = νλ = ω/k; k = 2π/λ.",
"EM waves need no medium and carry energy and momentum; p = U/c (absorbed), 2U/c (reflected) — radiation pressure.",
"Hertz (1887) produced EM waves; J. C. Bose made waves of 25 mm to 5 mm; Marconi sent them over long distances.",
"Spectrum, long → short λ: radio > 0.1 m, microwave to 1 mm, IR to 700 nm, visible 700–400 nm, UV to 1 nm, X-rays to 10⁻³ nm, gamma below.",
"Microwaves: klystron/magnetron/Gunn diode; radar, speed guns, ovens tuned to water molecules.",
"Infrared: heat waves; remotes, physiotherapy, greenhouse effect, satellite sensing.",
"Ultraviolet: ozone layer absorbs it; LASIK, germ-killing lamps; welders use special glass goggles.",
"X-rays: metal target hit by fast electrons — medical diagnosis; gamma rays: nuclear decay — cancer treatment.",
],
"practice": [
("cbse-class-12-physics-mock-papers.html", "Class 12 Physics mock papers"),
("virtual-labs/physics/index.html", "Physics virtual labs"),
("formula-board/", "Formula Board revision cards"),
],
}
