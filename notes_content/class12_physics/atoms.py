"""Class 12 Physics — Chapter 12: Atoms (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "atoms",
"class": "12", "subject": "Physics", "subject_slug": "physics", "number": 12,
"title": "Atoms",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit VIII · Atoms and Nuclei",
"description": "CBSE Class 12 Physics Chapter 12 notes: alpha-particle scattering, Rutherford's nuclear model, distance of closest approach, Bohr's postulates, radius, speed and energy of the nth orbit, the hydrogen spectrum and de Broglie's explanation — with diagrams, solved numericals and common mistakes.",
"glance": """
<p>How is an atom built, and why does hydrogen give out only certain colours? Rutherford's gold-foil experiment showed that the positive charge and almost all the mass sit in a tiny <b>nucleus</b>. Classical physics says such an atom should collapse, so Bohr added <b>quantum conditions</b>: fixed orbits, quantised angular momentum and photons emitted in jumps. From these you can derive the radius, speed and energy of the electron and explain the line spectrum. Units VII and VIII together carry 12 marks.</p>
<ul>
  <li><b>Alpha-particle scattering</b>: diagram, observations, conclusions and the N–θ graph.</li>
  <li><b>Distance of closest approach</b> and <b>impact parameter</b>.</li>
  <li><b>Bohr's postulates</b> and the derivations of r<sub>n</sub>, v<sub>n</sub> and E<sub>n</sub>.</li>
  <li><b>Energy level diagram</b> and the wavelength of the photon in a transition.</li>
  <li><b>de Broglie's explanation</b> of 2πr = nλ, and the limitations of Bohr's model.</li>
</ul>
""",
"concepts": [
("From Thomson's model to a nuclear atom", """
<p>An atom as a whole is electrically neutral. Since it contains negatively charged electrons, it must also contain an equal amount of positive charge. In 1898 <b>J.J. Thomson</b> suggested that this positive charge is spread uniformly through the whole volume of the atom, with the electrons embedded in it like seeds in a watermelon. This is the <b>plum pudding model</b>.</p>
<p>Two facts needed explaining. Condensed matter (solids and liquids) and dense gases emit a <b>continuous</b> range of wavelengths when hot, because neighbouring atoms interact. A <b>rarefied gas</b>, whose atoms are far apart, emits only certain sharp wavelengths, so these must come from the individual atoms. A model of the atom must account for them.</p>
"""),
("The alpha-particle scattering experiment", """
<p>At Rutherford's suggestion, <b>Geiger and Marsden</b> aimed α-particles (charge +2e) at a thin gold foil (Fig. 1) and counted how many were scattered at each angle.</p>
<ul>
  <li><b>Source:</b> radioactive <sup>214</sup><sub>83</sub>Bi, giving α-particles of energy 5.5 MeV, collimated into a narrow beam by lead bricks.</li>
  <li><b>Target:</b> gold foil only 2.1 × 10⁻⁷ m thick. It must be thin so that an α-particle suffers <b>not more than one scattering</b> as it passes through.</li>
  <li><b>Detector:</b> a rotatable zinc sulphide screen viewed through a microscope. Each α-particle striking it makes a tiny flash, a <b>scintillation</b>.</li>
</ul>
<p><b>Observations and conclusions</b></p>
<table>
<tr><th>Observation</th><th>Conclusion</th></tr>
<tr><td>Most α-particles pass through with little or no deflection.</td><td>Most of the atom is empty space.</td></tr>
<tr><td>Only about 0.14% are scattered by more than 1°.</td><td>The positive charge occupies a very small volume, so few α-particles pass close to it.</td></tr>
<tr><td>About 1 in 8000 is deflected by more than 90°.</td><td>A very large repulsive force acts, so the positive charge and nearly all the mass are concentrated at the centre: the <b>nucleus</b>.</td></tr>
</table>
<p>In Thomson's atom the charge is spread out, so its electric field is too weak to turn back a fast, heavy α-particle. Electrons cannot do it either, because an α-particle is about 7300 times as heavy as an electron.</p>
"""),
("Rutherford's nuclear model", """
<p>In Rutherford's model the <b>entire positive charge and most of the mass</b> of the atom are concentrated in the nucleus, and the electrons revolve around it some distance away, as planets do around the sun. The nucleus is about 10⁻¹⁵ m to 10⁻¹⁴ m in size and the atom about 10⁻¹⁰ m, so the atom is <b>10,000 to 100,000 times larger</b>.</p>
<p>Rutherford assumed that the force on an α-particle is the Coulomb repulsion between its charge 2e and the nuclear charge Ze:</p>
<p class="eq">F = (1/4πε₀) · (2e)(Ze)/r²</p>
<p>The gold nucleus is about 50 times heavier than the α-particle, so it can be taken as at rest. The number of α-particles predicted at each angle (Fig. 3) agreed with the measured numbers, which confirmed the nuclear model.</p>
"""),
("Impact parameter and distance of closest approach", """
<p>The <b>impact parameter b</b> is the <b>perpendicular distance of the initial velocity vector of the α-particle from the centre of the nucleus</b>. It decides the path (Fig. 2):</p>
<ul>
  <li><b>small b</b>: the particle passes close to the nucleus, feels a strong force and is scattered through a <b>large</b> angle;</li>
  <li><b>b = 0</b> (head-on collision): it stops and turns straight back, θ = 180°;</li>
  <li><b>large b</b>: it goes nearly undeviated, θ ≈ 0°.</li>
</ul>
<p>Since only a small fraction rebounds, the number of head-on collisions is small. This again shows that the mass and positive charge are confined to a small volume.</p>
<p>In a head-on collision the α-particle slows down until all its kinetic energy K has changed into electrostatic potential energy. Its distance from the centre of the nucleus at that moment is the <b>distance of closest approach</b>, d. By conservation of energy:</p>
<p class="eq">K = (1/4πε₀) · (2e)(Ze)/d</p>
<p class="eq">d = 2Ze²/(4πε₀K)</p>
<p>So d ∝ 1/K: a faster α-particle gets closer. For α-particles of a few MeV and gold, d is a few times 10⁻¹⁴ m. The particle turns back without touching the nucleus, so the nuclear radius must be <b>smaller than d</b>.</p>
"""),
("Electron orbits: the energy of the atom", """
<p>In a hydrogen atom the electrostatic attraction between the nucleus (+e) and the electron (−e) provides the centripetal force for a circular orbit of radius r:</p>
<p class="eq">mv²/r = (1/4πε₀) · e²/r²</p>
<p class="eq">mv² = e²/(4πε₀r)</p>
<p>The kinetic, potential and total energies follow at once:</p>
<p class="eq">K = ½mv² = e²/(8πε₀r),   U = −e²/(4πε₀r)</p>
<p class="eq">E = K + U = −e²/(8πε₀r)</p>
<p>Hence <b>E = −K = U/2</b>. The total energy is <b>negative</b>, which means the electron is <b>bound</b> to the nucleus. If E were positive, the electron would not follow a closed orbit.</p>
"""),
("Atomic spectra and the failure of Rutherford's model", """
<p>When a gas at low pressure is excited, usually by passing a current through it, its light contains only certain wavelengths. This is an <b>emission line spectrum</b>: bright lines on a dark background. When white light passes through the gas, the same atoms remove some wavelengths, giving dark lines on a bright background: the <b>absorption spectrum</b>. Every element has its own line spectrum, which serves as its fingerprint. In hydrogen's visible spectrum the lines crowd closer together and become fainter towards shorter wavelengths. In 1885 <b>Balmer</b> found a simple empirical formula for a group of these lines, but nobody could say why it worked.</p>
<p>Rutherford's model cannot explain this, for two reasons:</p>
<ol>
  <li><b>Stability.</b> A revolving electron is accelerated, and by classical electromagnetic theory an accelerated charge radiates energy. The electron should lose energy continuously, spiral inwards and fall into the nucleus. Real atoms are stable.</li>
  <li><b>Line spectrum.</b> The frequency radiated should equal the frequency of revolution. As the electron spirals in, this would change continuously, giving a <b>continuous</b> spectrum instead of lines.</li>
</ol>
"""),
("Bohr's three postulates", """
<p>In 1913 <b>Niels Bohr</b> combined the nuclear atom with the early quantum ideas of Planck and Einstein:</p>
<ol>
  <li><b>Stationary states.</b> An electron can revolve in certain stable orbits <b>without radiating energy</b>. Each stable state of the atom has a definite total energy.</li>
  <li><b>Quantisation of angular momentum.</b> The electron revolves only in those orbits for which its angular momentum is a whole-number multiple of h/2π:</li>
</ol>
<p class="eq">L = mvr = nh/2π,  n = 1, 2, 3, …</p>
<ol start="3">
  <li><b>Frequency condition.</b> An electron may jump from a non-radiating orbit of higher energy to one of lower energy. It then emits a photon whose energy equals the energy difference:</li>
</ol>
<p class="eq">hν = E<sub>i</sub> − E<sub>f</sub>  (E<sub>i</sub> &gt; E<sub>f</sub>)</p>
<p>The integer n is the <b>principal quantum number</b>.</p>
"""),
("Radius and speed in the nth orbit", """
<p>Start with two equations:</p>
<p class="eq">(1) mv<sub>n</sub>²r<sub>n</sub> = e²/(4πε₀)</p>
<p class="eq">(2) mv<sub>n</sub>r<sub>n</sub> = nh/2π</p>
<p><b>Speed.</b> Divide (1) by (2):</p>
<p class="eq">v<sub>n</sub> = e²/(2ε₀nh),  so v<sub>n</sub> ∝ 1/n</p>
<p><b>Radius.</b> From (2), r<sub>n</sub> = nh/(2πmv<sub>n</sub>). Put in v<sub>n</sub>:</p>
<p class="eq">r<sub>n</sub> = n²h²ε₀/(πme²),  so r<sub>n</sub> ∝ n²</p>
<p>For n = 1 this gives the <b>Bohr radius</b>, a₀ = h²ε₀/(πme²) = 5.29 × 10⁻¹¹ m, so r<sub>n</sub> = n²a₀. The radii are in the ratio 1 : 4 : 9 : 16, and the spacing between successive orbits increases. In the first orbit v₁ ≈ 2.19 × 10⁶ m s⁻¹, about c/137. The period T = 2πr<sub>n</sub>/v<sub>n</sub> is proportional to n³.</p>
"""),
("Energy of the nth orbit and energy levels", """
<p>Put r<sub>n</sub> in E = −e²/(8πε₀r):</p>
<p class="eq">E<sub>n</sub> = −me⁴/(8n²ε₀²h²)</p>
<p class="eq">E<sub>n</sub> = −(2.18 × 10⁻¹⁸)/n² J = −13.6/n² eV</p>
<ul>
  <li><b>Ground state:</b> n = 1, the lowest energy, E₁ = −13.6 eV. The electron is closest to the nucleus.</li>
  <li><b>Excited states:</b> E₂ = −3.40 eV, E₃ = −1.51 eV, E₄ = −0.85 eV. The levels come closer together as n increases (Fig. 4).</li>
  <li><b>n = ∞:</b> E = 0. The electron is just free and at rest. Above this, the electron is unbound and its energy can take any value.</li>
  <li><b>Ionisation energy:</b> the minimum energy needed to free the electron from the ground state is 13.6 eV, in excellent agreement with experiment.</li>
  <li><b>Excitation energy:</b> the energy needed to lift the electron to a higher level: −3.40 − (−13.6) = 10.2 eV to reach n = 2, and 12.09 eV to reach n = 3.</li>
</ul>
<p>At room temperature most hydrogen atoms are in the ground state.</p>
"""),
("The line spectrum of hydrogen", """
<p>In a jump from a higher level n<sub>i</sub> to a lower level n<sub>f</sub> the photon carries away</p>
<p class="eq">hν = hc/λ = 13.6 (1/n<sub>f</sub>² − 1/n<sub>i</sub>²) eV</p>
<p>Since n<sub>i</sub> and n<sub>f</sub> are integers, only certain frequencies are possible: hence a <b>line</b> spectrum. These are <b>emission lines</b>. When a photon of exactly the right energy is absorbed and the electron moves up, the result is an <b>absorption line</b>.</p>
<p>Lines are grouped by the level on which the jump ends. NCERT does not derive the series, but questions often use their names: <b>Lyman</b> (ends on n = 1, ultraviolet), <b>Balmer</b> (n = 2, with lines in the visible region) and <b>Paschen</b> (n = 3, infrared). In each series the <b>longest</b> wavelength comes from the smallest jump, and the <b>shortest</b>, the series limit, from n<sub>i</sub> = ∞.</p>
<p>A large number of atoms all excited to level n can give up to <b>n(n − 1)/2</b> different lines as they return to the ground state.</p>
"""),
("de Broglie's explanation of the second postulate", """
<p>Why should angular momentum be quantised? <b>De Broglie</b> argued that the electron in its orbit must be seen as a matter wave. A wave on a string fixed at both ends survives only as a <b>standing wave</b>. In the same way, a wave travelling round a circular orbit persists only if it <b>joins itself smoothly</b> after one round (Fig. 5). Otherwise it interferes with itself and quickly dies out. So the circumference must hold a whole number of wavelengths:</p>
<p class="eq">2πr<sub>n</sub> = nλ,  with λ = h/(mv<sub>n</sub>)</p>
<p class="eq">2πr<sub>n</sub> = nh/(mv<sub>n</sub>)  ⇒  mv<sub>n</sub>r<sub>n</sub> = nh/2π</p>
<p>This is exactly Bohr's second postulate. The quantised orbits and energies are due to the <b>wave nature of the electron</b>.</p>
"""),
("Limitations of Bohr's model", """
<ul>
  <li>It applies only to <b>hydrogenic</b> (single-electron) atoms, such as H, He⁺ and Li²⁺. It fails even for helium, because it leaves out the electrical force <b>between electrons</b>.</li>
  <li>It gives the frequencies of hydrogen's lines correctly but cannot explain their <b>relative intensities</b>: why some transitions are more frequent than others.</li>
</ul>
<p>Its picture of an electron with a definite orbit and speed also conflicts with the later <b>uncertainty principle</b>. Quantum mechanics replaces definite orbits by regions where the electron is likely to be found.</p>
"""),
],
"diagrams": [
("scattering", "Geiger–Marsden experiment (schematic; carried out in a vacuum chamber). α-particles from the source are scattered by a thin gold foil and detected as flashes on a rotatable zinc sulphide screen.", """
<svg viewBox="0 0 720 390" role="img" aria-labelledby="t-gm" xmlns="http://www.w3.org/2000/svg">
<title id="t-gm">Geiger–Marsden alpha-particle scattering experiment</title>
<defs><marker id="r-gm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<path d="M40 160 H120 V196 H76 V214 H120 V250 H40Z" fill="#9ca3af" stroke="#4b5563" stroke-width="1.6"/>
<circle cx="88" cy="205" r="5.5" fill="#dc2626"/>
<rect x="180" y="150" width="22" height="49" fill="#9ca3af" stroke="#4b5563" stroke-width="1.6"/><rect x="180" y="211" width="22" height="49" fill="#9ca3af" stroke="#4b5563" stroke-width="1.6"/>
<line x1="96.0" y1="205.0" x2="342.0" y2="205.0" stroke="#dc2626" stroke-width="2.2" marker-end="url(#r-gm)"/>
<rect x="346" y="145" width="8" height="120" fill="#e8b923" stroke="#92400e" stroke-width="1"/>
<path d="M242.8 295.0 L249.3 302.3 L256.3 309.0 L263.8 315.3 L271.7 321.1 L280.0 326.2 L288.6 330.8 L297.6 334.8 L306.7 338.1 L316.1 340.8 L325.7 342.9 L335.4 344.2 L345.1 344.9 L354.9 344.9 L364.6 344.2 L374.3 342.9 L383.9 340.8 L393.3 338.1 L402.4 334.8 L411.4 330.8 L420.0 326.2 L428.3 321.1 L436.2 315.3 L443.7 309.0 L450.7 302.3 L457.2 295.0 L463.3 287.3 L468.7 279.2 L473.6 270.7 L477.9 261.9 L481.6 252.9 L484.6 243.6 L486.9 234.1 L488.6 224.5 L489.7 214.8 L490.0 205.0 L489.7 195.2 L488.6 185.5 L486.9 175.9 L484.6 166.4 L481.6 157.1 L477.9 148.1 L473.6 139.3 L468.7 130.8 L463.3 122.7 L457.2 115.0 L450.7 107.7 L443.7 101.0 L436.2 94.7 L428.3 88.9 L420.0 83.8 L411.4 79.2 L402.4 75.2 L393.3 71.9 L383.9 69.2 L374.3 67.1 L364.6 65.8 L354.9 65.1 L345.1 65.1 L335.4 65.8 L325.7 67.1 L316.1 69.2 L306.7 71.9 L297.6 75.2 L288.6 79.2 L280.0 83.8 L271.7 88.9 L263.8 94.7 L256.3 101.0 L249.3 107.7 L242.8 115.0 L236.7 122.7" fill="none" stroke="#6b7280" stroke-width="1.3" stroke-dasharray="5 5"/>
<line x1="356.0" y1="205.0" x2="560.0" y2="205.0" stroke="#dc2626" stroke-width="2.6" marker-end="url(#r-gm)"/>
<line x1="354.6" y1="201.1" x2="449.6" y2="121.4" stroke="#dc2626" stroke-width="1.6" marker-end="url(#r-gm)"/>
<line x1="355.4" y1="207.5" x2="456.9" y2="254.9" stroke="#dc2626" stroke-width="1.6" marker-end="url(#r-gm)"/>
<line x1="344.9" y1="198.9" x2="278.0" y2="119.2" stroke="#dc2626" stroke-width="1.4" stroke-dasharray="5 4" marker-end="url(#r-gm)"/>
<g transform="translate(350,205) rotate(-40)"><rect x="134" y="-24" width="7" height="48" fill="#86efac" stroke="#15803d" stroke-width="1.4"/><rect x="143" y="-11" width="52" height="22" rx="3" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.6"/><rect x="195" y="-7" width="16" height="14" rx="2" fill="#93c5fd" stroke="#1d4ed8" stroke-width="1.4"/></g>
<path d="M402.0 205.0 L401.9 201.4 L401.5 197.8 L400.9 194.2 L400.0 190.7 L398.9 187.2 L397.5 183.8 L395.9 180.6 L394.1 177.4 L392.1 174.4 L389.8 171.6" fill="none" stroke="#1f2937" stroke-width="1.4"/>
<text x="404" y="192" font-weight="700">θ</text>
<text x="40" y="278" font-weight="700">source of α-particles</text>
<text x="40" y="295">in a lead cavity</text>
<line x1="88.0" y1="212.0" x2="88.0" y2="264.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="140" y="118" font-weight="700">lead bricks</text>
<text x="140" y="135">(collimator)</text>
<line x1="188.0" y1="139.0" x2="190.0" y2="149.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="350" y="372" text-anchor="middle" font-weight="700">thin gold foil</text>
<line x1="350.0" y1="358.0" x2="350.0" y2="267.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="566" y="200">most α-particles go</text>
<text x="566" y="217">almost straight on</text>
<text x="534" y="60" font-weight="700">microscope</text>
<line x1="530.0" y1="60.0" x2="509.0" y2="66.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="490" y="116" font-weight="700">ZnS screen (flashes)</text>
<line x1="487.0" y1="116.0" x2="470.0" y2="120.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="160" y="60">a few scatter</text>
<text x="160" y="77">backwards</text>
<line x1="236.0" y1="78.0" x2="272.0" y2="110.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="500" y="318">detector can be</text>
<text x="500" y="335">turned around the foil</text>
<line x1="497.0" y1="313.0" x2="454.0" y2="305.0" stroke="#6b7280" stroke-width="1.2"/>
</g>
</svg>
"""),
("trajectories", "Paths of α-particles near a nucleus. The smaller the impact parameter b, the larger the scattering angle θ. In a head-on collision the particle stops at distance d and turns back (incoming and returning paths are drawn slightly apart for clarity).", """
<svg viewBox="0 0 720 350" role="img" aria-labelledby="t-tr" xmlns="http://www.w3.org/2000/svg">
<title id="t-tr">Trajectories of alpha particles of different impact parameters near a target nucleus</title>
<defs><marker id="k-tr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="r-tr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker><marker id="b-tr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="g-tr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker><marker id="v-tr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#7c3aed"/></marker><marker id="o-tr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#b45309"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<line x1="30.0" y1="250.0" x2="690.0" y2="250.0" stroke="#9ca3af" stroke-width="1.2" stroke-dasharray="6 5"/>
<path d="M41.6 235.5 L48.0 235.5 L54.1 235.5 L61.9 235.5 L69.4 235.5 L76.5 235.5 L83.2 235.4 L89.7 235.4 L95.8 235.4 L103.2 235.4 L110.1 235.4 L116.7 235.4 L123.0 235.3 L130.1 235.3 L136.8 235.3 L143.1 235.3 L149.1 235.3 L155.8 235.2 L162.0 235.2 L168.7 235.2 L174.9 235.2 L181.5 235.1 L187.7 235.1 L194.1 235.1 L200.6 235.0 L206.6 235.0 L212.8 234.9 L218.9 234.9 L224.9 234.8 L231.3 234.8 L237.5 234.7 L243.7 234.6 L250.0 234.6 L256.1 234.5 L262.1 234.4 L268.3 234.3 L274.4 234.1 L280.5 234.0 L286.5 233.8 L292.6 233.6 L298.6 233.4 L304.6 233.0 L310.7 232.6 L316.7 232.1 L322.6 231.4 L328.6 230.2 L334.3 228.4 L339.1 224.7 L341.0 219.1 L340.6 213.1 L339.2 207.2 L337.4 201.5 L335.4 195.8 L333.2 190.1 L330.9 184.5 L328.6 179.0 L326.3 173.4 L323.8 167.8 L321.4 162.2 L318.9 156.6 L316.5 151.1 L314.0 145.5 L311.5 140.0 L309.0 134.5 L306.5 128.9 L304.0 123.5 L301.4 117.8 L298.8 112.1 L296.1 106.2 L293.4 100.3 L290.7 94.3 L288.0 88.5 L285.3 82.7 L282.8 77.2 L280.0 71.2 L277.4 65.6 L274.6 59.6 L272.0 53.9 L269.3 48.0 L266.3 41.7 L263.7 35.9 L261.3 30.9" fill="none" stroke="#dc2626" stroke-width="2.2" marker-end="url(#r-tr)"/>
<path d="M40.2 214.8 L46.4 214.8 L52.5 214.8 L59.7 214.7 L66.6 214.7 L73.2 214.7 L79.6 214.7 L85.6 214.6 L92.6 214.6 L99.2 214.6 L105.5 214.5 L111.6 214.5 L118.3 214.4 L124.6 214.4 L130.7 214.4 L137.3 214.3 L143.5 214.3 L150.1 214.2 L156.4 214.2 L162.9 214.1 L169.1 214.0 L175.4 214.0 L182.0 213.9 L188.1 213.8 L194.2 213.7 L200.5 213.6 L206.7 213.5 L212.8 213.4 L218.9 213.3 L225.1 213.2 L231.2 213.1 L237.3 212.9 L243.4 212.8 L249.5 212.6 L255.6 212.4 L261.7 212.2 L267.7 211.9 L273.7 211.7 L279.8 211.3 L285.9 211.0 L291.9 210.5 L297.9 210.0 L303.9 209.4 L309.9 208.7 L315.8 207.8 L321.8 206.7 L327.6 205.4 L333.4 203.6 L338.9 201.4 L344.3 198.6 L349.3 195.2 L353.9 191.4 L358.1 187.1 L361.9 182.4 L365.5 177.6 L368.9 172.6 L372.1 167.5 L375.1 162.4 L378.1 157.1 L381.0 151.7 L383.9 146.4 L386.7 141.0 L389.4 135.6 L392.2 130.2 L394.9 124.8 L397.6 119.3 L400.3 113.8 L403.0 108.1 L405.6 102.7 L408.2 97.2 L410.9 91.6 L413.5 86.1 L416.1 80.5 L418.8 74.7 L421.5 69.0 L424.2 63.1 L426.9 57.4 L429.6 51.6 L432.1 46.1 L434.9 40.1 L437.5 34.3 L439.5 30.1" fill="none" stroke="#b45309" stroke-width="2.2" marker-end="url(#o-tr)"/>
<path d="M40.5 167.3 L46.8 167.2 L53.0 167.2 L59.8 167.1 L66.3 167.0 L72.5 167.0 L78.5 166.9 L85.0 166.8 L91.3 166.8 L97.9 166.7 L104.3 166.6 L110.4 166.5 L116.8 166.4 L122.9 166.4 L129.3 166.3 L135.4 166.2 L141.6 166.1 L148.1 165.9 L154.2 165.8 L160.5 165.7 L166.8 165.6 L173.2 165.4 L179.2 165.3 L185.2 165.1 L191.3 165.0 L197.3 164.8 L203.5 164.6 L209.7 164.4 L215.7 164.2 L221.9 164.0 L227.9 163.7 L233.9 163.5 L240.0 163.2 L246.0 162.9 L252.1 162.6 L258.2 162.2 L264.3 161.8 L270.4 161.4 L276.5 160.9 L282.5 160.4 L288.5 159.8 L294.5 159.2 L300.5 158.5 L306.4 157.8 L312.4 157.0 L318.3 156.1 L324.3 155.0 L330.2 153.9 L336.2 152.7 L342.0 151.4 L347.9 149.9 L353.7 148.3 L359.5 146.7 L365.3 144.8 L371.0 142.9 L376.7 140.9 L382.4 138.7 L388.0 136.5 L393.6 134.2 L399.1 131.8 L404.6 129.4 L410.1 126.9 L415.5 124.3 L421.0 121.7 L426.4 119.0 L431.8 116.3 L437.2 113.6 L442.6 110.8 L448.0 108.0 L453.3 105.2 L458.7 102.4 L464.0 99.5 L469.3 96.6 L474.8 93.7 L480.1 90.7 L485.6 87.7 L490.9 84.8 L496.3 81.8 L501.7 78.7 L507.2 75.7 L512.6 72.6 L518.1 69.5 L523.5 66.5 L528.8 63.5 L534.0 60.5 L539.5 57.4 L544.8 54.3 L550.4 51.1 L555.8 48.0 L561.1 45.0 L566.5 41.9 L572.2 38.6 L577.6 35.5 L583.2 32.2 L586.7 30.2" fill="none" stroke="#2563eb" stroke-width="2.2" marker-end="url(#b-tr)"/>
<path d="M40.6 95.1 L46.7 95.0 L53.2 94.9 L59.5 94.8 L65.6 94.7 L72.1 94.6 L78.3 94.5 L84.3 94.4 L90.7 94.2 L96.8 94.1 L103.1 94.0 L109.2 93.9 L115.6 93.7 L121.7 93.6 L128.0 93.4 L134.0 93.3 L140.2 93.1 L146.6 93.0 L152.7 92.8 L158.9 92.6 L165.1 92.4 L171.2 92.2 L177.3 92.0 L183.5 91.8 L189.7 91.6 L195.9 91.4 L202.1 91.1 L208.3 90.8 L214.5 90.6 L220.7 90.3 L226.9 90.0 L233.0 89.7 L239.1 89.3 L245.1 89.0 L251.2 88.6 L257.2 88.2 L263.3 87.8 L269.4 87.4 L275.4 86.9 L281.4 86.5 L287.5 85.9 L293.6 85.4 L299.7 84.8 L305.7 84.3 L311.7 83.6 L317.8 83.0 L323.9 82.3 L329.8 81.6 L335.8 80.8 L341.8 80.1 L347.8 79.2 L353.8 78.4 L359.8 77.5 L365.8 76.6 L371.9 75.6 L377.8 74.6 L383.9 73.5 L389.8 72.5 L395.8 71.4 L401.7 70.3 L407.6 69.1 L413.5 67.9 L419.5 66.7 L425.4 65.5 L431.4 64.2 L437.4 62.9 L443.3 61.6 L449.2 60.2 L455.1 58.9 L461.1 57.5 L467.0 56.1 L472.8 54.7 L478.7 53.2 L484.6 51.8 L490.6 50.3 L496.5 48.8 L502.4 47.3 L509.8 45.4" fill="none" stroke="#15803d" stroke-width="2.2" marker-end="url(#g-tr)"/>
<path d="M40.0 253.0 L336.0 253.0" fill="none" stroke="#7c3aed" stroke-width="2.2"/>
<path d="M336.0 253.0 L336.0 260.0 L60.0 260.0" fill="none" stroke="#7c3aed" stroke-width="2.2" marker-end="url(#v-tr)"/>
<circle cx="380" cy="250" r="9" fill="#e8b923" stroke="#92400e" stroke-width="1.6"/><text x="380" y="255" text-anchor="middle" font-weight="700">+</text>
<line x1="358.0" y1="170.0" x2="548.0" y2="170.0" stroke="#2563eb" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="358.0" y1="170.0" x2="409.6" y2="139.3" stroke="#2563eb" stroke-width="1.2" stroke-dasharray="4 4"/>
<path d="M478.0 170.0 L477.8 163.6 L477.3 157.1 L476.4 150.8 L475.2 144.4 L473.7 138.2 L471.8 132.0 L469.6 126.0 L467.1 120.0 L464.3 114.3 L461.1 108.6" fill="none" stroke="#1f2937" stroke-width="1.4"/>
<text x="485" y="142" font-weight="700" font-size="16">θ</text>
<line x1="110.0" y1="247.0" x2="110.0" y2="173.0" stroke="#1f2937" stroke-width="1.4" marker-end="url(#k-tr)"/>
<line x1="110.0" y1="173.0" x2="110.0" y2="247.0" stroke="#1f2937" stroke-width="1.4" marker-end="url(#k-tr)"/>
<text x="118" y="202" font-weight="700" font-size="16">b</text>
<text x="396" y="272" font-weight="700">target nucleus (+Ze)</text>
<line x1="336.0" y1="266.0" x2="336.0" y2="312.0" stroke="#6b7280" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="380.0" y1="262.0" x2="380.0" y2="312.0" stroke="#6b7280" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="336.0" y1="306.0" x2="380.0" y2="306.0" stroke="#1f2937" stroke-width="1.4" marker-end="url(#k-tr)"/>
<line x1="380.0" y1="306.0" x2="336.0" y2="306.0" stroke="#1f2937" stroke-width="1.4" marker-end="url(#k-tr)"/>
<text x="358" y="330" text-anchor="middle" font-weight="700">d</text>
<text x="374" y="330">= distance of closest approach</text>
<text x="60" y="282" font-weight="600" fill="#7c3aed">head-on (b = 0): turns back, θ = 180°</text>
<text x="40" y="20">incident α-particles, same kinetic energy</text>
<text x="580" y="210" font-weight="700">smaller b:</text>
<text x="580" y="228" font-weight="700">larger θ</text>
</g>
</svg>
"""),
("angle-graph", "Number of scattered α-particles against scattering angle. The number falls steeply as θ increases but is not zero even near 180°. The measured values agree closely with this curve.", """
<svg viewBox="0 0 630 350" role="img" aria-labelledby="t-nt" xmlns="http://www.w3.org/2000/svg">
<title id="t-nt">Number of scattered alpha particles against scattering angle</title>
<defs><marker id="k-nt" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<line x1="110.0" y1="290.0" x2="600.0" y2="290.0" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-nt)"/>
<line x1="110.0" y1="290.0" x2="110.0" y2="28.0" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-nt)"/>
<line x1="110.0" y1="290.0" x2="110.0" y2="296.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="110" y="312" text-anchor="middle" font-size="13">0</text>
<line x1="186.7" y1="290.0" x2="186.7" y2="296.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="187" y="312" text-anchor="middle" font-size="13">30</text>
<line x1="263.3" y1="290.0" x2="263.3" y2="296.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="263" y="312" text-anchor="middle" font-size="13">60</text>
<line x1="340.0" y1="290.0" x2="340.0" y2="296.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="340" y="312" text-anchor="middle" font-size="13">90</text>
<line x1="416.7" y1="290.0" x2="416.7" y2="296.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="417" y="312" text-anchor="middle" font-size="13">120</text>
<line x1="493.3" y1="290.0" x2="493.3" y2="296.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="493" y="312" text-anchor="middle" font-size="13">150</text>
<line x1="570.0" y1="290.0" x2="570.0" y2="296.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="570" y="312" text-anchor="middle" font-size="13">180</text>
<line x1="104.0" y1="280.0" x2="110.0" y2="280.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="99" y="285" text-anchor="end" font-size="13">1</text>
<line x1="104.0" y1="222.5" x2="110.0" y2="222.5" stroke="#1f2937" stroke-width="1.4"/>
<text x="99" y="228" text-anchor="end" font-size="13">10</text>
<line x1="104.0" y1="165.0" x2="110.0" y2="165.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="99" y="170" text-anchor="end" font-size="13">10²</text>
<line x1="104.0" y1="107.5" x2="110.0" y2="107.5" stroke="#1f2937" stroke-width="1.4"/>
<text x="99" y="112" text-anchor="end" font-size="13">10³</text>
<line x1="104.0" y1="50.0" x2="110.0" y2="50.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="99" y="55" text-anchor="end" font-size="13">10⁴</text>
<path d="M139.4 50.2 L143.2 62.4 L147.1 73.2 L150.9 83.0 L154.7 91.9 L158.6 100.1 L162.4 107.6 L166.2 114.5 L170.1 121.0 L173.9 127.1 L177.7 132.8 L181.6 138.2 L185.4 143.3 L189.2 148.2 L193.1 152.8 L196.9 157.2 L200.7 161.3 L204.6 165.3 L208.4 169.2 L212.2 172.8 L216.1 176.4 L219.9 179.7 L223.7 183.0 L227.6 186.1 L231.4 189.2 L235.2 192.1 L239.1 194.9 L242.9 197.6 L246.7 200.3 L250.6 202.8 L254.4 205.3 L258.2 207.7 L262.1 210.0 L265.9 212.3 L269.7 214.4 L273.6 216.6 L277.4 218.6 L281.2 220.6 L285.1 222.6 L288.9 224.5 L292.7 226.3 L296.6 228.1 L300.4 229.9 L304.2 231.5 L308.1 233.2 L311.9 234.8 L315.7 236.4 L319.6 237.9 L323.4 239.4 L327.2 240.8 L331.1 242.2 L334.9 243.6 L338.7 244.9 L342.6 246.2 L346.4 247.5 L350.2 248.7 L354.1 250.0 L357.9 251.1 L361.7 252.3 L365.6 253.4 L369.4 254.5 L373.2 255.5 L377.1 256.5 L380.9 257.5 L384.7 258.5 L388.6 259.5 L392.4 260.4 L396.2 261.3 L400.1 262.1 L403.9 263.0 L407.7 263.8 L411.6 264.6 L415.4 265.4 L419.2 266.1 L423.1 266.9 L426.9 267.6 L430.7 268.2 L434.6 268.9 L438.4 269.6 L442.2 270.2 L446.1 270.8 L449.9 271.4 L453.7 271.9 L457.6 272.4 L461.4 273.0 L465.2 273.5 L469.1 273.9 L472.9 274.4 L476.7 274.8 L480.6 275.3 L484.4 275.7 L488.2 276.1 L492.1 276.4 L495.9 276.8 L499.7 277.1 L503.6 277.4 L507.4 277.7 L511.2 278.0 L515.1 278.2 L518.9 278.5 L522.7 278.7 L526.6 278.9 L530.4 279.1 L534.2 279.3 L538.1 279.4 L541.9 279.5 L545.7 279.7 L549.6 279.8 L553.4 279.8 L557.2 279.9 L561.1 280.0 L564.9 280.0 L568.7 280.0" fill="none" stroke="#dc2626" stroke-width="2.6"/>
<text x="340.0" y="338" text-anchor="middle">scattering angle θ (degrees)</text>
<text transform="translate(34,165) rotate(-90)" text-anchor="middle">number of scattered α-particles</text>
<text transform="translate(54,165) rotate(-90)" text-anchor="middle" font-size="13" fill="#6b7280">(relative, log scale)</text>
<text x="190" y="64" font-weight="700">most α-particles: very small θ</text>
<line x1="186.0" y1="64.0" x2="152.0" y2="76.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="330" y="196" font-weight="700">very few at large angles, but not zero</text>
<line x1="440.0" y1="204.0" x2="450.0" y2="262.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="300" y="120">curve: prediction of Rutherford’s</text>
<text x="300" y="138">nuclear model</text>
<line x1="296.0" y1="124.0" x2="203.0" y2="150.0" stroke="#6b7280" stroke-width="1.2"/>
</g>
</svg>
"""),
("energy-levels", "Energy level diagram of hydrogen, to scale. Downward arrows are emission transitions; the levels crowd together towards E = 0.", """
<svg viewBox="0 0 680 480" role="img" aria-labelledby="t-el" xmlns="http://www.w3.org/2000/svg">
<title id="t-el">Energy level diagram of the hydrogen atom</title>
<defs><marker id="r-el" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker><marker id="g-el" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker><marker id="v-el" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#7c3aed"/></marker><marker id="o-el" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#b45309"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<rect x="150" y="34" width="410" height="26" fill="#e5e7eb"/>
<text x="355" y="51" text-anchor="middle" font-size="13">free electron + proton (E &gt; 0)</text>
<line x1="150.0" y1="60.0" x2="560.0" y2="60.0" stroke="#1f2937" stroke-width="1.4" stroke-dasharray="5 4"/>
<line x1="150.0" y1="60.0" x2="136.0" y2="53.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="132" y="58" text-anchor="end" font-weight="700">n = ∞</text>
<line x1="560.0" y1="60.0" x2="574.0" y2="53.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="578" y="58" font-weight="700">0</text>
<line x1="150.0" y1="75.5" x2="560.0" y2="75.5" stroke="#1f2937" stroke-width="2"/>
<line x1="150.0" y1="75.5" x2="136.0" y2="70.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="132" y="75" text-anchor="end" font-weight="700">n = 5</text>
<line x1="560.0" y1="75.5" x2="574.0" y2="70.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="578" y="75" font-weight="700">−0.54</text>
<line x1="150.0" y1="84.2" x2="560.0" y2="84.2" stroke="#1f2937" stroke-width="2"/>
<line x1="150.0" y1="84.2" x2="136.0" y2="87.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="132" y="92" text-anchor="end" font-weight="700">n = 4</text>
<line x1="560.0" y1="84.2" x2="574.0" y2="87.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="578" y="92" font-weight="700">−0.85</text>
<line x1="150.0" y1="103.1" x2="560.0" y2="103.1" stroke="#1f2937" stroke-width="2"/>
<line x1="150.0" y1="103.1" x2="136.0" y2="105.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="132" y="110" text-anchor="end" font-weight="700">n = 3</text>
<line x1="560.0" y1="103.1" x2="574.0" y2="105.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="578" y="110" font-weight="700">−1.51</text>
<line x1="150.0" y1="156.9" x2="560.0" y2="156.9" stroke="#1f2937" stroke-width="2"/>
<line x1="150.0" y1="156.9" x2="136.0" y2="156.9" stroke="#6b7280" stroke-width="1.2"/>
<text x="132" y="162" text-anchor="end" font-weight="700">n = 2</text>
<line x1="560.0" y1="156.9" x2="574.0" y2="156.9" stroke="#6b7280" stroke-width="1.2"/>
<text x="578" y="162" font-weight="700">−3.40</text>
<line x1="150.0" y1="447.6" x2="560.0" y2="447.6" stroke="#1f2937" stroke-width="2"/>
<line x1="150.0" y1="447.6" x2="136.0" y2="447.6" stroke="#6b7280" stroke-width="1.2"/>
<text x="132" y="453" text-anchor="end" font-weight="700">n = 1</text>
<line x1="560.0" y1="447.6" x2="574.0" y2="447.6" stroke="#6b7280" stroke-width="1.2"/>
<text x="578" y="453" font-weight="700">−13.6</text>
<line x1="180.0" y1="157.9" x2="180.0" y2="446.6" stroke="#7c3aed" stroke-width="2" marker-end="url(#v-el)"/>
<line x1="206.0" y1="104.1" x2="206.0" y2="446.6" stroke="#7c3aed" stroke-width="2" marker-end="url(#v-el)"/>
<line x1="232.0" y1="85.2" x2="232.0" y2="446.6" stroke="#7c3aed" stroke-width="2" marker-end="url(#v-el)"/>
<line x1="258.0" y1="76.5" x2="258.0" y2="446.6" stroke="#7c3aed" stroke-width="2" marker-end="url(#v-el)"/>
<line x1="330.0" y1="104.1" x2="330.0" y2="155.9" stroke="#dc2626" stroke-width="2" marker-end="url(#r-el)"/>
<line x1="356.0" y1="85.2" x2="356.0" y2="155.9" stroke="#dc2626" stroke-width="2" marker-end="url(#r-el)"/>
<line x1="382.0" y1="76.5" x2="382.0" y2="155.9" stroke="#dc2626" stroke-width="2" marker-end="url(#r-el)"/>
<line x1="455.0" y1="85.2" x2="455.0" y2="102.1" stroke="#b45309" stroke-width="2" marker-end="url(#o-el)"/>
<line x1="481.0" y1="76.5" x2="481.0" y2="102.1" stroke="#b45309" stroke-width="2" marker-end="url(#o-el)"/>
<text x="268" y="300" font-weight="700" fill="#7c3aed">to n = 1:</text>
<text x="268" y="318" fill="#7c3aed">Lyman series</text>
<text x="268" y="336" fill="#7c3aed">(ultraviolet)</text>
<text x="356" y="179" text-anchor="middle" font-weight="700" fill="#dc2626">to n = 2: Balmer series</text>
<text x="356" y="197" text-anchor="middle" fill="#dc2626">(visible lines)</text>
<text x="468" y="123" text-anchor="middle" font-weight="700" fill="#b45309" font-size="13">to n = 3: Paschen</text>
<text x="468" y="139" text-anchor="middle" fill="#b45309" font-size="13">(infrared)</text>
<text x="355" y="472" text-anchor="middle" font-weight="700">ground state</text>
<text x="20" y="24">quantum number</text>
<text x="660" y="24" text-anchor="end">energy (eV)</text>
<line x1="544.0" y1="445.6" x2="544.0" y2="61.0" stroke="#15803d" stroke-width="2" marker-end="url(#g-el)"/>
<text x="534" y="330" text-anchor="end" font-weight="700" fill="#15803d">ionisation</text>
<text x="534" y="348" text-anchor="end" fill="#15803d">13.6 eV</text>
</g>
</svg>
"""),
("standing-wave", "de Broglie's picture: (a) an orbit whose circumference holds exactly four wavelengths; (b) a wave that does not close on itself dies out by interference.", """
<svg viewBox="0 0 764 365" role="img" aria-labelledby="t-db" xmlns="http://www.w3.org/2000/svg">
<title id="t-db">Standing de Broglie wave on a circular electron orbit</title>
<defs><marker id="k-db" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<circle cx="190" cy="180" r="115" fill="none" stroke="#6b7280" stroke-width="1.6" stroke-dasharray="6 5"/>
<path d="M305.0 180.0 L308.3 175.9 L311.3 171.5 L314.1 167.0 L316.5 162.2 L318.4 157.4 L319.9 152.4 L320.9 147.4 L321.3 142.4 L321.1 137.4 L320.3 132.6 L318.9 127.9 L316.9 123.5 L314.3 119.4 L311.2 115.6 L307.6 112.1 L303.6 109.0 L299.2 106.4 L294.4 104.1 L289.5 102.3 L284.4 100.8 L279.2 99.7 L273.9 99.0 L268.7 98.5 L263.6 98.2 L258.6 98.2 L253.9 98.3 L249.3 98.4 L245.0 98.5 L240.9 98.5 L237.1 98.4 L233.5 98.1 L230.2 97.6 L227.1 96.7 L224.1 95.6 L221.2 94.1 L218.5 92.3 L215.8 90.2 L213.0 87.7 L210.2 85.0 L207.3 81.9 L204.2 78.7 L201.0 75.3 L197.6 71.9 L193.9 68.4 L190.0 65.0 L185.9 61.7 L181.5 58.7 L177.0 55.9 L172.2 53.5 L167.4 51.6 L162.4 50.1 L157.4 49.1 L152.4 48.7 L147.4 48.9 L142.6 49.7 L137.9 51.1 L133.5 53.1 L129.4 55.7 L125.6 58.8 L122.1 62.4 L119.0 66.4 L116.4 70.8 L114.1 75.6 L112.3 80.5 L110.8 85.6 L109.7 90.8 L109.0 96.1 L108.5 101.3 L108.2 106.4 L108.2 111.4 L108.3 116.1 L108.4 120.7 L108.5 125.0 L108.5 129.1 L108.4 132.9 L108.1 136.5 L107.6 139.8 L106.7 142.9 L105.6 145.9 L104.1 148.8 L102.3 151.5 L100.2 154.2 L97.7 157.0 L95.0 159.8 L91.9 162.7 L88.7 165.8 L85.3 169.0 L81.9 172.4 L78.4 176.1 L75.0 180.0 L71.7 184.1 L68.7 188.5 L65.9 193.0 L63.5 197.8 L61.6 202.6 L60.1 207.6 L59.1 212.6 L58.7 217.6 L58.9 222.6 L59.7 227.4 L61.1 232.1 L63.1 236.5 L65.7 240.6 L68.8 244.4 L72.4 247.9 L76.4 251.0 L80.8 253.6 L85.6 255.9 L90.5 257.7 L95.6 259.2 L100.8 260.3 L106.1 261.0 L111.3 261.5 L116.4 261.8 L121.4 261.8 L126.1 261.7 L130.7 261.6 L135.0 261.5 L139.1 261.5 L142.9 261.6 L146.5 261.9 L149.8 262.4 L152.9 263.3 L155.9 264.4 L158.8 265.9 L161.5 267.7 L164.2 269.8 L167.0 272.3 L169.8 275.0 L172.7 278.1 L175.8 281.3 L179.0 284.7 L182.4 288.1 L186.1 291.6 L190.0 295.0 L194.1 298.3 L198.5 301.3 L203.0 304.1 L207.8 306.5 L212.6 308.4 L217.6 309.9 L222.6 310.9 L227.6 311.3 L232.6 311.1 L237.4 310.3 L242.1 308.9 L246.5 306.9 L250.6 304.3 L254.4 301.2 L257.9 297.6 L261.0 293.6 L263.6 289.2 L265.9 284.4 L267.7 279.5 L269.2 274.4 L270.3 269.2 L271.0 263.9 L271.5 258.7 L271.8 253.6 L271.8 248.6 L271.7 243.9 L271.6 239.3 L271.5 235.0 L271.5 230.9 L271.6 227.1 L271.9 223.5 L272.4 220.2 L273.3 217.1 L274.4 214.1 L275.9 211.2 L277.7 208.5 L279.8 205.8 L282.3 203.0 L285.0 200.2 L288.1 197.3 L291.3 194.2 L294.7 191.0 L298.1 187.6 L301.6 183.9 L305.0 180.0" fill="none" stroke="#2563eb" stroke-width="2.6"/>
<circle cx="190" cy="180" r="8" fill="#e8b923" stroke="#92400e" stroke-width="1.5"/><text x="190" y="185" text-anchor="middle" font-weight="700">+</text>
<line x1="198.0" y1="180.0" x2="304.0" y2="180.0" stroke="#1f2937" stroke-width="1.4" marker-end="url(#k-db)"/>
<text x="246" y="172" text-anchor="middle" font-weight="700">r</text>
<text x="190" y="208" text-anchor="middle" font-size="13">nucleus</text>
<text x="190" y="346" text-anchor="middle" font-weight="700">(a) n = 4: wave joins itself</text>
<circle cx="520" cy="180" r="115" fill="none" stroke="#6b7280" stroke-width="1.6" stroke-dasharray="6 5"/>
<path d="M635.0 180.0 L638.6 175.9 L642.0 171.5 L645.0 166.9 L647.6 162.1 L649.7 157.1 L651.2 152.1 L652.1 147.1 L652.3 142.1 L651.8 137.2 L650.6 132.5 L648.7 128.0 L646.2 123.8 L643.0 120.0 L639.3 116.6 L635.0 113.6 L630.4 111.0 L625.4 108.9 L620.2 107.2 L614.8 105.9 L609.4 105.0 L604.0 104.4 L598.7 104.0 L593.5 103.9 L588.6 103.8 L584.0 103.7 L579.7 103.6 L575.7 103.4 L572.0 102.9 L568.6 102.2 L565.6 101.1 L562.7 99.6 L560.1 97.8 L557.6 95.5 L555.2 92.8 L552.9 89.7 L550.5 86.3 L548.0 82.5 L545.3 78.5 L542.5 74.3 L539.4 70.0 L536.1 65.8 L532.4 61.6 L528.6 57.7 L524.4 54.1 L520.0 50.9 L515.4 48.2 L510.6 46.0 L505.8 44.5 L500.8 43.6 L495.9 43.5 L491.1 44.0 L486.4 45.3 L482.0 47.3 L477.8 50.0 L473.9 53.2 L470.3 57.0 L467.2 61.3 L464.4 66.0 L462.0 70.9 L460.0 76.1 L458.3 81.3 L457.0 86.6 L455.9 91.8 L455.0 96.8 L454.3 101.6 L453.5 106.2 L452.8 110.4 L452.0 114.3 L451.0 117.9 L449.7 121.0 L448.2 123.9 L446.3 126.5 L444.1 128.8 L441.5 130.9 L438.4 132.9 L435.0 134.8 L431.2 136.7 L427.1 138.6 L422.7 140.7 L418.2 142.9 L413.5 145.4 L408.8 148.1 L404.2 151.1 L399.8 154.4 L395.7 158.1 L391.9 162.0 L388.6 166.2 L385.8 170.6 L383.7 175.2 L382.2 180.0 L381.4 184.8 L381.3 189.7 L382.0 194.5 L383.4 199.2 L385.5 203.7 L388.2 208.0 L391.6 212.0 L395.4 215.7 L399.6 219.1 L404.2 222.1 L409.1 224.8 L414.0 227.2 L419.0 229.2 L424.0 231.0 L428.9 232.6 L433.5 234.1 L437.9 235.4 L441.9 236.7 L445.6 238.1 L449.0 239.6 L451.9 241.3 L454.5 243.3 L456.7 245.5 L458.7 248.1 L460.4 251.0 L461.9 254.4 L463.3 258.1 L464.6 262.1 L465.9 266.5 L467.4 271.1 L469.0 276.0 L470.8 281.0 L472.8 286.0 L475.2 290.9 L477.9 295.8 L480.9 300.4 L484.3 304.6 L488.0 308.4 L492.0 311.8 L496.3 314.5 L500.8 316.6 L505.5 318.0 L510.3 318.7 L515.2 318.6 L520.0 317.8 L524.8 316.3 L529.4 314.2 L533.8 311.4 L538.0 308.1 L541.9 304.3 L545.6 300.2 L548.9 295.8 L551.9 291.2 L554.6 286.5 L557.1 281.8 L559.3 277.3 L561.4 272.9 L563.3 268.8 L565.2 265.0 L567.1 261.6 L569.1 258.5 L571.2 255.9 L573.5 253.7 L576.1 251.8 L579.0 250.3 L582.1 249.0 L585.7 248.0 L589.6 247.2 L593.8 246.5 L598.4 245.7 L603.2 245.0 L608.2 244.1 L613.4 243.0 L618.7 241.7 L623.9 240.0 L629.1 238.0 L634.0 235.6 L638.7 232.8 L643.0 229.7 L646.8 226.1 L650.0 222.2 L652.7 218.0 L654.7 213.6 L656.0 208.9 L656.5 204.1 L656.4 199.2 L655.5 194.2 L654.0 189.4 L651.8 184.6 L649.1 180.0" fill="none" stroke="#dc2626" stroke-width="2.6"/>
<circle cx="635" cy="180" r="4" fill="#dc2626"/><circle cx="649.1" cy="180.0" r="4" fill="#dc2626"/>
<circle cx="520" cy="180" r="8" fill="#e8b923" stroke="#92400e" stroke-width="1.5"/><text x="520" y="185" text-anchor="middle" font-weight="700">+</text>
<text x="520" y="346" text-anchor="middle" font-weight="700">(b) not a whole number: not allowed</text>
<text x="672" y="176">ends do not</text>
<text x="672" y="193">meet</text>
<line x1="668.0" y1="177.0" x2="652.0" y2="179.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="355" y="24" text-anchor="middle" font-weight="700" font-size="17">2πr = nλ</text>
<text x="14" y="40">four complete</text>
<text x="14" y="57">wavelengths</text>
<line x1="66.0" y1="64.0" x2="106.0" y2="82.0" stroke="#6b7280" stroke-width="1.2"/>
</g>
</svg>
"""),
],
"formulas": [
("Coulomb force on an α-particle", "F = (1/4πε₀)·2Ze²/r²", "repulsive; Z = 79 for gold"),
("Distance of closest approach", "d = 2Ze²/(4πε₀K)", "6.4 MeV on gold ⇒ 3.6 × 10⁻¹⁴ m"),
("Energies in an orbit", "K = e²/(8πε₀r), U = −2K, E = −K", "E = −3.4 eV ⇒ K = 3.4 eV, U = −6.8 eV"),
("Bohr's quantum condition", "L = mvr = nh/2π", "n = 2 ⇒ L = h/π = 2.11 × 10⁻³⁴ J s"),
("Radius of nth orbit", "rₙ = n²h²ε₀/(πme²) = n²a₀", "n = 3 ⇒ 9 × 0.53 Å = 4.77 Å"),
("Speed in nth orbit", "vₙ = e²/(2ε₀nh) ≈ 2.19 × 10⁶/n m/s", "n = 2 ⇒ 1.1 × 10⁶ m/s"),
("Energy of nth orbit", "Eₙ = −me⁴/(8n²ε₀²h²) = −13.6/n² eV", "n = 3 ⇒ −1.51 eV"),
("Frequency condition", "hν = E(higher) − E(lower)", "3 → 2: 1.89 eV ⇒ λ ≈ 658 nm"),
("Number of spectral lines", "n(n − 1)/2", "n = 4 ⇒ 6 lines"),
("de Broglie standing wave", "2πrₙ = nλ", "n = 4 ⇒ four waves in the orbit"),
],
"worked": [
("In a Geiger–Marsden experiment an α-particle of kinetic energy 6.4 MeV approaches a gold nucleus (Z = 79) head-on. (a) Find the distance of closest approach. (b) What does this tell you about the size of the nucleus? (c) What will the distance be if the kinetic energy is doubled? (3 marks)", """
<ol>
<li>(a) At closest approach all the kinetic energy has become potential energy: K = (1/4πε₀)(2e)(Ze)/d.</li>
<li>K = 6.4 × 10⁶ × 1.6 × 10⁻¹⁹ = 1.024 × 10⁻¹² J.</li>
<li>d = (9 × 10⁹ × 2 × 79 × (1.6 × 10⁻¹⁹)²)/(1.024 × 10⁻¹²) = 3.555 × 10⁻¹⁴ m ≈ <b>3.6 × 10⁻¹⁴ m</b> (about 36 fm).</li>
<li>(b) The α-particle is turned back by Coulomb repulsion before it reaches the nucleus, so the nuclear radius is <b>less than 3.6 × 10⁻¹⁴ m</b>.</li>
<li>(c) d ∝ 1/K, so it becomes half: about <b>1.8 × 10⁻¹⁴ m</b>.</li>
</ol>
<p class="ans">d ≈ 3.6 × 10⁻¹⁴ m; this is an upper limit for the nuclear radius; 1.8 × 10⁻¹⁴ m.</p>
"""),
("In the α-particle scattering experiment, give a reason for each: (a) the gold foil is very thin; (b) most α-particles pass through undeflected; (c) α-particles are not scattered backwards if a thin sheet of solid hydrogen is used in place of gold. (3 marks)", """
<ol>
<li>(a) In a thin foil an α-particle meets <b>not more than one nucleus closely</b>, so the measured angle is due to a single scattering.</li>
<li>(b) Most of the atom is <b>empty space</b>. Only those few α-particles that pass very close to the tiny nucleus are strongly deflected.</li>
<li>(c) The nucleus of hydrogen is a proton, which is <b>lighter than the α-particle</b> (about one-fourth of its mass). The α-particle cannot bounce back from a lighter target at rest, just as a football does not bounce back from a tennis ball.</li>
</ol>
<p class="ans">Single scattering; empty space; target nucleus lighter than the projectile.</p>
"""),
("The total energy of the electron in an excited state of hydrogen is −3.4 eV. Find (a) its kinetic energy, (b) its potential energy, (c) the quantum number of the state, (d) its angular momentum. (3 marks)", """
<ol>
<li>(a) K = −E = <b>+3.4 eV</b>.</li>
<li>(b) U = 2E = <b>−6.8 eV</b>. Check: K + U = 3.4 − 6.8 = −3.4 eV.</li>
<li>(c) −13.6/n² = −3.4 ⇒ n² = 4 ⇒ <b>n = 2</b>.</li>
<li>(d) L = nh/2π = (2 × 6.63 × 10⁻³⁴)/(2 × 3.14) = <b>2.11 × 10⁻³⁴ J s</b>.</li>
</ol>
<p class="ans">K = 3.4 eV, U = −6.8 eV, n = 2, L = 2.11 × 10⁻³⁴ J s. Only U, and so E, depends on where the zero of potential energy is chosen; K does not.</p>
"""),
("The radius of the innermost orbit of hydrogen is 5.3 × 10⁻¹¹ m and the speed of the electron in it is 2.19 × 10⁶ m s⁻¹. For the n = 2 orbit find (a) the radius, (b) the speed, (c) the period of revolution. (3 marks)", """
<ol>
<li>(a) r<sub>n</sub> ∝ n²: r₂ = 4 × 5.3 × 10⁻¹¹ = <b>2.12 × 10⁻¹⁰ m</b>.</li>
<li>(b) v<sub>n</sub> ∝ 1/n: v₂ = (2.19 × 10⁶)/2 = <b>1.1 × 10⁶ m s⁻¹</b> (1.095 × 10⁶).</li>
<li>(c) T₂ = 2πr₂/v₂ = (2 × 3.14 × 2.12 × 10⁻¹⁰)/(1.095 × 10⁶) = <b>1.22 × 10⁻¹⁵ s</b>.</li>
</ol>
<p class="ans">2.12 × 10⁻¹⁰ m; 1.1 × 10⁶ m s⁻¹; 1.22 × 10⁻¹⁵ s. This is 2³ = 8 times the period in the first orbit, since T ∝ n³.</p>
"""),
("A hydrogen atom in its ground state absorbs a photon and is excited to the n = 4 level. (a) Find the wavelength and frequency of the photon. (b) How many different lines can a large number of such atoms emit as they return to the ground state? (c) Which of these lines has the longest wavelength? (3 marks)", """
<ol>
<li>(a) ΔE = E₄ − E₁ = −0.85 − (−13.6) = 12.75 eV = 2.04 × 10⁻¹⁸ J.</li>
<li>λ = hc/ΔE = (6.63 × 10⁻³⁴ × 3 × 10⁸)/(2.04 × 10⁻¹⁸) = 9.75 × 10⁻⁸ m = <b>97.5 nm</b>. ν = c/λ = <b>3.08 × 10¹⁵ Hz</b>.</li>
<li>(b) n(n − 1)/2 = (4 × 3)/2 = <b>6 lines</b>: 4→3, 4→2, 4→1, 3→2, 3→1, 2→1.</li>
<li>(c) λ = hc/ΔE, so the longest wavelength belongs to the smallest energy gap: <b>4 → 3</b> (0.66 eV, infrared).</li>
</ol>
<p class="ans">97.5 nm, 3.08 × 10¹⁵ Hz; 6 lines; 4 → 3.</p>
"""),
("Electrons of energy 12.3 eV bombard hydrogen gas at room temperature. Up to which level are the atoms excited? Find the wavelengths that can be emitted and name the series to which each belongs. (3 marks)", """
<ol>
<li>At room temperature the atoms are in the ground state, −13.6 eV. The energy can be raised at most to −13.6 + 12.3 = −1.3 eV. E₃ = −1.51 eV is within reach but E₄ = −0.85 eV is not, so atoms are excited <b>up to n = 3</b>.</li>
<li>3 → 1: ΔE = 12.09 eV, λ = hc/ΔE = 1.03 × 10⁻⁷ m = <b>103 nm</b> (Lyman).</li>
<li>2 → 1: ΔE = 10.2 eV, λ = 1.22 × 10⁻⁷ m = <b>122 nm</b> (Lyman).</li>
<li>3 → 2: ΔE = 1.89 eV, λ = 6.58 × 10⁻⁷ m = <b>658 nm</b> (Balmer, red).</li>
</ol>
<p class="ans">n = 3; about 103 nm and 122 nm (Lyman series, ultraviolet) and 658 nm (Balmer series, visible).</p>
"""),
("(a) State Bohr's postulates for the hydrogen atom. (b) Using them, derive expressions for the radius and the total energy of the electron in the nth orbit. (c) What does the negative sign of the energy mean? (5 marks)", """
<ol>
<li>(a) (i) An electron revolves in certain stable orbits without radiating energy. (ii) Only those orbits are allowed for which mvr = nh/2π. (iii) When an electron jumps from a higher level E<sub>i</sub> to a lower level E<sub>f</sub>, a photon of energy hν = E<sub>i</sub> − E<sub>f</sub> is emitted. <i>(1½ marks)</i></li>
<li>(b) Electrostatic attraction provides the centripetal force: mv²/r = e²/(4πε₀r²), so mv² = e²/(4πε₀r) … (1)</li>
<li>From postulate (ii), v = nh/(2πmr) … (2)</li>
<li>Put (2) in (1): m · n²h²/(4π²m²r²) = e²/(4πε₀r), which gives <b>r<sub>n</sub> = n²h²ε₀/(πme²)</b>. <i>(1½ marks)</i></li>
<li>K = ½mv² = e²/(8πε₀r) and U = −e²/(4πε₀r), so E = K + U = −e²/(8πε₀r).</li>
<li>Put in r<sub>n</sub>: <b>E<sub>n</sub> = −me⁴/(8n²ε₀²h²) = −13.6/n² eV</b>. <i>(1½ marks)</i></li>
<li>(c) The electron is <b>bound</b> to the nucleus. Energy equal to |E<sub>n</sub>| must be supplied to set it free. <i>(½ mark)</i></li>
</ol>
"""),
("(a) Use de Broglie's hypothesis to obtain Bohr's condition for the quantisation of angular momentum. (b) How many de Broglie waves fit in the third orbit of hydrogen, and what is the wavelength? (a₀ = 5.3 × 10⁻¹¹ m) (3 marks)", """
<ol>
<li>(a) For a standing wave on a circular orbit, the circumference is a whole number of wavelengths: 2πr = nλ.</li>
<li>With λ = h/(mv): 2πr = nh/(mv), so <b>mvr = nh/2π</b>.</li>
<li>(b) For n = 3 there are <b>three</b> complete waves. r₃ = 9 × 5.3 × 10⁻¹¹ = 4.77 × 10⁻¹⁰ m.</li>
<li>λ = 2πr₃/3 = (2 × 3.14 × 4.77 × 10⁻¹⁰)/3 = 9.99 × 10⁻¹⁰ m ≈ <b>1.0 nm</b>.</li>
</ol>
<p class="ans">mvr = nh/2π; three waves, each of about 1.0 nm.</p>
"""),
],
"mistakes": [
("Wrong sign or ratio of energies", "K = −13.6 eV and U = −13.6 eV in the ground state.", "K = +13.6 eV, U = −27.2 eV, E = −13.6 eV. Remember E = −K = U/2."),
("Impact parameter reversed", "“A larger impact parameter gives a larger scattering angle.”", "Large b means a weak force and a small angle. b = 0 gives θ = 180°."),
("Closest approach taken as nuclear radius", "“d is the radius of the gold nucleus.”", "d is only an upper limit. The α-particle turns back before touching the nucleus."),
("Confusing excitation and ionisation energy", "“Ionisation energy of hydrogen is 10.2 eV.”", "10.2 eV takes the electron from n = 1 to n = 2. Ionisation (n = 1 to ∞) needs 13.6 eV."),
("Longest wavelength from the largest jump", "“The longest Lyman wavelength is for ∞ → 1.”", "λ = hc/ΔE. The longest wavelength is for the smallest jump, 2 → 1; ∞ → 1 gives the shortest."),
("Incomplete second postulate", "“Electrons revolve in fixed orbits” given as the quantum condition.", "State that the angular momentum is a whole-number multiple of h/2π: mvr = nh/2π."),
("Not changing eV to joule", "λ = hc/12.75", "Change ΔE to joule first: 12.75 × 1.6 × 10⁻¹⁹ J. Or use λ(nm) ≈ 1240/ΔE(eV)."),
],
"revision": [
"Thomson (1898): positive charge spread through the atom with electrons embedded in it.",
"Geiger–Marsden: 5.5 MeV α-particles from Bi-214, gold foil 2.1 × 10⁻⁷ m thick, ZnS screen.",
"Results: most go straight; about 0.14% scatter by more than 1°; about 1 in 8000 by more than 90°.",
"Nucleus: 10⁻¹⁵ to 10⁻¹⁴ m; atom: about 10⁻¹⁰ m.",
"Small impact parameter ⇒ large scattering angle; b = 0 ⇒ θ = 180°.",
"Distance of closest approach: d = 2Ze²/(4πε₀K), so d ∝ 1/K.",
"In an orbit: K = e²/(8πε₀r), U = −2K, E = −K; negative E means a bound electron.",
"Rutherford's model fails on two counts: stability of the atom and the line spectrum.",
"Bohr (1913): stationary orbits; mvr = nh/2π; hν = E(higher) − E(lower).",
"rₙ ∝ n², vₙ ∝ 1/n, Eₙ ∝ 1/n², Tₙ ∝ n³; a₀ = 5.29 × 10⁻¹¹ m.",
"Eₙ = −13.6/n² eV: −13.6, −3.40, −1.51, −0.85 eV for n = 1 to 4.",
"Ionisation energy of hydrogen = 13.6 eV; first excitation energy = 10.2 eV.",
"Lyman ends on n = 1 (ultraviolet), Balmer on n = 2 (visible), Paschen on n = 3 (infrared).",
"Longest wavelength = smallest energy jump; series limit = jump from n = ∞.",
"de Broglie: 2πrₙ = nλ gives Bohr's second postulate.",
"Bohr's model works only for one-electron atoms and cannot explain the relative intensities of lines.",
],
"practice": [
("chapters/dual-nature-12.html", "Dual Nature & Atoms chapter quiz"),
("cbse-class-12-physics-mock-papers.html", "Class 12 Physics mock papers"),
("notes/class-12/physics/electrostatic-potential-and-capacitance.html", "Related notes: Electrostatic Potential and Capacitance"),
("virtual-labs/physics/index.html", "Physics virtual labs"),
("formula-board/", "Formula Board revision cards"),
],
}
