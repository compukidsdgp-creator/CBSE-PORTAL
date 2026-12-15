"""Class 12 Physics — Chapter 14: Semiconductor Electronics (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "semiconductor-electronics",
"class": "12", "subject": "Physics", "subject_slug": "physics", "number": 14,
"title": "Semiconductor Electronics",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit IX · Electronic Devices",
"description": "CBSE Class 12 Physics Chapter 14 notes: energy bands, intrinsic and extrinsic semiconductors, p-n junction, diode V-I characteristics, half-wave and full-wave rectifiers — with diagrams, solved numericals and common mistakes.",
"glance": """
<p>A semiconductor conducts better than an insulator but far less than a metal, and its conductivity can be <b>controlled</b> by adding a tiny amount of impurity. This chapter explains that control with energy bands, builds a <b>p-n junction</b> from p-type and n-type material, and uses the junction as a one-way valve for current: the <b>diode</b>. Its main application here is the <b>rectifier</b>, which turns ac into dc. The unit carries 7 marks.</p>
<ul>
  <li><b>Energy band diagrams</b> of metals, insulators and semiconductors, with a comparison.</li>
  <li><b>n-type against p-type</b>: dopant, majority carriers, donor and acceptor levels, n<sub>e</sub>n<sub>h</sub> = n<sub>i</sub>².</li>
  <li><b>p-n junction</b>: how the depletion region and barrier potential form.</li>
  <li><b>V-I characteristics</b> in forward and reverse bias, with circuit diagrams.</li>
  <li><b>Full-wave rectifier</b>: circuit, working, and input and output waveforms.</li>
</ul>
""",
"concepts": [
("Why semiconductors?", """
<p>Until the late 1940s the flow of electrons in circuits was controlled mostly by <b>vacuum tubes</b> (valves), in which electrons from a heated cathode crossed an evacuated space. They were bulky, used much power, worked at high voltages (about 100 V) and were not very reliable.</p>
<p>In a <b>semiconductor device</b> the charge carriers flow <b>within the solid itself</b>, so no heated cathode or vacuum is needed. The devices are small, use little power, work at low voltages, last long and are reliable.</p>
"""),
("Classification by conductivity", """
<p>Solids can be sorted by resistivity ρ or conductivity σ = 1/ρ. These ranges are only indicative.</p>
<table>
<tr><th>Class</th><th>ρ (Ω m)</th><th>σ (S m⁻¹)</th></tr>
<tr><td><b>Metals</b></td><td>10⁻² to 10⁻⁸</td><td>10² to 10⁸</td></tr>
<tr><td><b>Semiconductors</b></td><td>10⁻⁵ to 10⁶</td><td>10⁵ to 10⁻⁶</td></tr>
<tr><td><b>Insulators</b></td><td>10¹¹ to 10¹⁹</td><td>10⁻¹¹ to 10⁻¹⁹</td></tr>
</table>
<p>Semiconductors may be:</p>
<ul>
  <li><b>Elemental:</b> Si and Ge.</li>
  <li><b>Compound:</b> inorganic (CdS, GaAs, CdSe, InP), organic (anthracene, doped phthalocyanines) and organic polymers (polypyrrole, polyaniline, polythiophene).</li>
</ul>
"""),
("Energy bands", """
<p>In an isolated atom each electron has a definite energy. In a crystal the atoms are close together, and no two electrons see exactly the same pattern of surrounding charges. So the electrons have <b>different energies</b>. The separate levels spread into continuous ranges called <b>energy bands</b>.</p>
<ul>
  <li><b>Valence band:</b> the band that contains the energy levels of the valence electrons.</li>
  <li><b>Conduction band:</b> the band above it. Electrons here are free to move through the crystal.</li>
  <li><b>Energy gap E<sub>g</sub>:</b> the gap between the top of the valence band (E<sub>V</sub>) and the bottom of the conduction band (E<sub>C</sub>). No electron in the pure crystal can have an energy in this gap.</li>
</ul>
<p class="eq">E<sub>g</sub> = E<sub>C</sub> − E<sub>V</sub></p>
<p>A crystal of N silicon atoms has 4N valence electrons and 8N outer states. The states form two bands of <b>4N states each</b>. At absolute zero the 4N electrons exactly fill the valence band and the conduction band is empty.</p>
"""),
("Metals, insulators and semiconductors by bands", """
<p>Conduction needs electrons that have empty states close above them (Fig. 1).</p>
<ul>
  <li><b>Metals:</b> the conduction band is partly filled, or the conduction and valence bands <b>overlap</b>. A large number of electrons are free to conduct, so resistance is low.</li>
  <li><b>Insulators:</b> E<sub>g</sub> is large, <b>more than 3 eV</b>. Thermal energy cannot lift electrons across it, so the conduction band stays empty.</li>
  <li><b>Semiconductors:</b> E<sub>g</sub> is small, <b>less than 3 eV</b>. At room temperature some electrons cross the gap, so the resistance lies between that of a metal and an insulator.</li>
</ul>
<p><b>Standard example.</b> Carbon (diamond), silicon and germanium have the same lattice structure and four valence electrons each. Why is only diamond an insulator? The bonding electrons lie in the second orbit in C, the third in Si and the fourth in Ge, and an outer electron is easier to free. The gaps are <b>5.4 eV (C), 1.1 eV (Si) and 0.7 eV (Ge)</b>. So free electrons are significant in Ge and Si but negligible in diamond. Tin is also in group 14, but its gap is 0 eV, so it is a metal.</p>
"""),
("Intrinsic semiconductors", """
<p>A <b>pure</b> semiconductor is called <b>intrinsic</b>. In Si and Ge each atom shares its four valence electrons with four neighbours through <b>covalent bonds</b>. At low temperature every bond is intact and there are no free carriers.</p>
<p>As the temperature rises, some electrons gain enough thermal energy to break away from their bonds. Each leaves a vacancy with an effective charge +e, called a <b>hole</b>. Free electrons and holes are therefore always produced in <b>pairs</b>:</p>
<p class="eq">n<sub>e</sub> = n<sub>h</sub> = n<sub>i</sub></p>
<p>Here n<sub>i</sub> is the <b>intrinsic carrier concentration</b>. A hole moves when a bound electron from a neighbouring bond jumps into it, leaving a hole behind. The hole behaves as a moving positive charge. In an electric field, electrons and holes drift in opposite directions, but their currents <b>add</b>:</p>
<p class="eq">I = I<sub>e</sub> + I<sub>h</sub></p>
<p>The opposite process is <b>recombination</b>, in which an electron fills a hole. At equilibrium the rates of generation and recombination are equal.</p>
<p><b>In band language:</b> at T = 0 K the conduction band is empty and the crystal behaves like an <b>insulator</b>. At T &gt; 0 K some electrons are excited into the conduction band, leaving equal numbers of holes in the valence band. Heating creates more carriers, so the resistivity of a pure semiconductor <b>falls</b> as temperature rises, the opposite of a metal.</p>
"""),
("Extrinsic semiconductors and doping", """
<p>An intrinsic semiconductor conducts too poorly at room temperature for useful devices. Adding a small, controlled amount of a suitable impurity, a few <b>parts per million (ppm)</b>, raises the conductivity many times. This is <b>doping</b>; the impurity atoms are <b>dopants</b> and the product is an <b>extrinsic</b> semiconductor. The dopant atom must be nearly the same <b>size</b> as the host atom so that the lattice is not distorted. Two types are used:</p>
<ul>
  <li><b>Pentavalent</b> (valency 5): arsenic, antimony, phosphorus.</li>
  <li><b>Trivalent</b> (valency 3): indium, boron, aluminium.</li>
</ul>
"""),
("n-type semiconductor", """
<p>When a pentavalent atom takes the place of a Si atom, four of its electrons form bonds. The <b>fifth is very weakly bound</b> (Fig. 2). Only about <b>0.01 eV in germanium and 0.05 eV in silicon</b> is needed to free it, compared with about 0.72 eV and 1.1 eV to cross the gap. At room temperature practically every dopant atom has given its electron to the crystal, so it is called a <b>donor</b>. It is left as a fixed positive ion.</p>
<p>The donated electrons far outnumber the thermal ones. They also increase recombination, so the number of holes <b>falls below</b> n<sub>i</sub>:</p>
<p class="eq">n<sub>e</sub> ≫ n<sub>h</sub>,  n<sub>e</sub> ≈ N<sub>D</sub></p>
<p>Electrons are the <b>majority carriers</b> and holes the <b>minority carriers</b>. In the band diagram the <b>donor level E<sub>D</sub> lies just below E<sub>C</sub></b>.</p>
"""),
("p-type semiconductor", """
<p>A trivalent atom has only three valence electrons, so one of the four bonds has a vacancy: a <b>hole</b>. An electron from a neighbouring bond can easily jump into it, so the hole becomes free to move. The dopant atom has accepted an electron and is now a fixed negative ion; it is called an <b>acceptor</b>.</p>
<p class="eq">n<sub>h</sub> ≫ n<sub>e</sub>,  n<sub>h</sub> ≈ N<sub>A</sub></p>
<p>Holes are now the majority carriers and electrons the minority carriers. The <b>acceptor level E<sub>A</sub> lies just above E<sub>V</sub></b>.</p>
<table>
<tr><th>Point</th><th>n-type</th><th>p-type</th></tr>
<tr><td><b>Dopant</b></td><td>pentavalent (donor)</td><td>trivalent (acceptor)</td></tr>
<tr><td><b>Majority carriers</b></td><td>electrons</td><td>holes</td></tr>
<tr><td><b>Extra level</b></td><td>E<sub>D</sub>, just below E<sub>C</sub></td><td>E<sub>A</sub>, just above E<sub>V</sub></td></tr>
<tr><td><b>Fixed dopant ions</b></td><td>positive</td><td>negative</td></tr>
</table>
<p><b>Both types are electrically neutral.</b> The fixed ions exactly balance the charge of the extra mobile carriers.</p>
<p>In thermal equilibrium, for pure and doped material alike,</p>
<p class="eq">n<sub>e</sub>n<sub>h</sub> = n<sub>i</sub>²</p>
<p><b>Standard example.</b> Pure silicon has 5 × 10²⁸ atoms m⁻³ and n<sub>i</sub> = 1.5 × 10¹⁶ m⁻³. Doping with 1 ppm of arsenic gives N<sub>D</sub> = 5 × 10²² m⁻³. So n<sub>e</sub> ≈ 5 × 10²² m⁻³ and n<sub>h</sub> = (2.25 × 10³²)/(5 × 10²²) = <b>4.5 × 10⁹ m⁻³</b>.</p>
"""),
("How a p-n junction forms", """
<p>A p-n junction is made inside a <b>single crystal</b>, for example by adding pentavalent impurity to part of a p-type silicon wafer. Two processes, <b>diffusion</b> and <b>drift</b>, then occur (Fig. 3).</p>
<ol>
  <li><b>Diffusion.</b> Holes are more concentrated on the p-side and electrons on the n-side. So holes diffuse <b>p → n</b> and electrons diffuse <b>n → p</b>. This motion gives the <b>diffusion current</b>.</li>
  <li><b>Space charge forms.</b> An electron leaving the n-side leaves behind a fixed <b>positive donor ion</b>. A hole leaving the p-side leaves behind a fixed <b>negative acceptor ion</b>. Two layers of immobile charge build up, positive on the n-side and negative on the p-side. This <b>depletion region</b> has hardly any free carriers and is about one-tenth of a micrometre thick.</li>
  <li><b>Drift.</b> The space charge sets up an electric field directed from the <b>n-side to the p-side</b>. It sweeps electrons from the p-side to the n-side and holes from the n-side to the p-side. This gives a <b>drift current</b>, opposite to the diffusion current.</li>
  <li><b>Equilibrium.</b> As diffusion continues, the space charge and the field grow. Drift increases until the two currents are <b>equal and opposite</b>. The <b>net current is zero</b>.</li>
</ol>
<p>The n-side has lost electrons and the p-side has gained them, so the n-side is at a <b>higher potential</b>. This difference opposes further movement of majority carriers, so it is called the <b>barrier potential V₀</b>.</p>
<p><b>Can we simply join a p-type slab to an n-type slab?</b> No. The roughness of even a flat slab is much larger than the atomic spacing (about 2 to 3 Å). Continuous contact at the atomic level is impossible, so the carriers meet a discontinuity.</p>
"""),
("Semiconductor diode: forward bias", """
<p>A semiconductor diode is a p-n junction with <b>metallic contacts</b> at its ends. The arrow in its symbol points from p to n, the direction of forward current.</p>
<p><b>Forward bias:</b> the p-side is joined to the <b>positive</b> terminal and the n-side to the negative terminal. The applied voltage V drops mostly across the depletion region, because its resistance is very high. V acts <b>against</b> V₀, so</p>
<p class="eq">effective barrier = V₀ − V</p>
<p>The depletion region becomes <b>narrower</b>. As V increases, many more carriers have enough energy to cross. Electrons cross to the p-side and holes to the n-side, where they are minority carriers; this is <b>minority carrier injection</b>. The hole and electron currents add to give the forward current, usually in <b>mA</b>.</p>
"""),
("Semiconductor diode: reverse bias", """
<p><b>Reverse bias:</b> the <b>n-side</b> is joined to the <b>positive</b> terminal and the p-side to the negative terminal. The applied voltage is now in the same direction as the barrier potential:</p>
<p class="eq">effective barrier = V₀ + V</p>
<p>The depletion region <b>widens</b> and the diffusion of majority carriers is almost stopped. A small <b>drift current</b> remains. Minority carriers that wander to the junction are swept across by the field. This current is only a few <b>μA</b>. It hardly depends on the voltage, because it is limited by the <b>number of minority carriers</b> available.</p>
<p>At a critical reverse voltage, the <b>breakdown voltage V<sub>br</sub></b>, the current rises sharply for a tiny increase in voltage. If the external circuit does not limit the current, the diode overheats and is destroyed.</p>
"""),
("V-I characteristics of a diode", """
<p>The circuits are shown in Fig. 4. The rheostat varies the voltage across the diode. A <b>milliammeter</b> is used in forward bias and a <b>microammeter</b> in reverse bias, because the currents are so different.</p>
<ul>
  <li><b>Forward:</b> the current is negligible at first. Beyond the <b>threshold (cut-in) voltage</b>, about <b>0.2 V for germanium and 0.7 V for silicon</b>, it rises very steeply, almost exponentially.</li>
  <li><b>Reverse:</b> a very small, nearly constant current flows, the <b>reverse saturation current</b>. It increases sharply at V<sub>br</sub>.</li>
</ul>
<p>The graph is not a straight line, so a diode does not obey Ohm's law. We use its <b>dynamic resistance</b>, for small changes of voltage and current:</p>
<p class="eq">r<sub>d</sub> = ΔV/ΔI</p>
<p><b>Standard example.</b> On the silicon curve in Fig. 4, V = 0.7 V at 10 mA and 0.8 V at 20 mA. Near 15 mA the forward resistance is 0.1 V ÷ 10 mA = <b>10 Ω</b>. At −10 V the current is 1 μA, so the reverse resistance is 10 V ÷ 1 μA = <b>10⁷ Ω</b>. A diode thus conducts well in one direction only.</p>
"""),
("Half-wave rectifier", """
<p><b>Rectification</b> is the conversion of alternating voltage into a voltage of one direction. In the half-wave circuit (Fig. 5a) the secondary of a transformer feeds one diode in series with a load R<sub>L</sub>.</p>
<ul>
  <li>When A is <b>positive</b>, the diode is forward biased. Current flows and there is an output across R<sub>L</sub>.</li>
  <li>When A is <b>negative</b>, the diode is reverse biased. The reverse current is negligible, so there is no output.</li>
</ul>
<p>The output appears for only <b>half of each cycle</b>. The reverse breakdown voltage of the diode must be well above the <b>peak</b> ac voltage at the secondary, so that the diode is not damaged.</p>
"""),
("Full-wave rectifier and filter", """
<p>Two diodes can rectify <b>both</b> halves of the cycle (Fig. 5b). Their p-sides are joined to the ends A and B of the secondary. Their n-sides are joined together at X. The load is connected between X and the <b>centre tap</b> Y. At any instant the voltages at A and B, measured from Y, are <b>out of phase</b> by 180°.</p>
<ul>
  <li>When A is positive, B is negative. <b>D₁ conducts</b> and D₂ is off. Current flows through R<sub>L</sub> from X to Y.</li>
  <li>When B is positive, A is negative. <b>D₂ conducts</b> and D₁ is off. Current again flows from <b>X to Y</b>.</li>
</ul>
<p>Output is obtained in both half-cycles, so this is more efficient than the half-wave rectifier.</p>
<p><b>Output frequency.</b> With 50 Hz input, the half-wave output repeats 50 times a second (<b>50 Hz</b>) and the full-wave output 100 times a second (<b>100 Hz</b>).</p>
<p><b>Capacitor filter.</b> The rectified output has one direction but comes in pulses; it contains an <b>ac ripple</b>. A large capacitor C connected <b>across R<sub>L</sub></b> smooths it. The capacitor charges to the peak voltage as the output rises. When the output falls, it discharges slowly through R<sub>L</sub> and holds the voltage up until the next pulse. The rate of fall depends on the time constant <b>CR<sub>L</sub></b>, so a large C is used. The output stays close to the <b>peak</b> of the rectified voltage.</p>
"""),
],
"diagrams": [
("energy-bands", "Energy bands in metals, insulators and semiconductors. In a metal the conduction band is partly filled or overlaps the valence band; in a semiconductor the gap is small enough for some electrons to cross at room temperature.", """
<svg viewBox="0 0 640 430" role="img" aria-labelledby="t-bd" xmlns="http://www.w3.org/2000/svg">
<title id="t-bd">Energy bands in metals, insulators and semiconductors</title>
<defs><marker id="k-bd" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="b-bd" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="r-bd" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker><marker id="g-bd" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker><marker id="y-bd" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#6b7280"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<line x1="26" y1="330" x2="26" y2="48" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-bd)"/>
<text transform="translate(16,190) rotate(-90)" text-anchor="middle">electron energy</text>
<text x="104.0" y="30" text-anchor="middle" font-weight="700">Metal</text>
<text x="104.0" y="356" text-anchor="middle" font-size="13">conduction band</text>
<text x="104.0" y="374" text-anchor="middle" font-size="13">partly filled</text>
<rect x="46" y="80" width="116" height="90" fill="#dbeafe" stroke="#2563eb" stroke-width="1.4"/>
<rect x="46" y="125" width="116" height="45" fill="#93c5fd" stroke="#2563eb" stroke-width="1.4"/>
<rect x="46" y="230" width="116" height="80" fill="#fde9c8" stroke="#b45309" stroke-width="1.4"/>
<text x="104.0" y="108" text-anchor="middle" font-size="13">empty part</text>
<text x="104.0" y="153" text-anchor="middle" font-size="13">electrons</text>
<text x="104.0" y="275" text-anchor="middle" font-size="13">valence band</text>
<text x="254.0" y="30" text-anchor="middle" font-weight="700">Metal</text>
<text x="254.0" y="356" text-anchor="middle" font-size="13">bands overlap</text>
<text x="254.0" y="374" text-anchor="middle" font-size="13">E<tspan dy="4" font-size="10">g</tspan><tspan dy="-4"> ≈ 0</tspan></text>
<rect x="196" y="120" width="116" height="100" fill="#dbeafe" stroke="#2563eb" stroke-width="1.4"/>
<rect x="196" y="190" width="116" height="120" fill="#fde9c8" stroke="#b45309" stroke-width="1.4" fill-opacity=".75"/>
<rect x="196" y="190" width="116" height="30" fill="#c4b5fd" fill-opacity=".75"/>
<text x="254.0" y="155" text-anchor="middle" font-size="13">conduction band</text>
<text x="254.0" y="210" text-anchor="middle" font-size="13">overlap</text>
<text x="254.0" y="270" text-anchor="middle" font-size="13">valence band</text>
<text x="404.0" y="30" text-anchor="middle" font-weight="700">Insulator</text>
<text x="404.0" y="356" text-anchor="middle" font-size="13">wide gap</text>
<text x="404.0" y="374" text-anchor="middle" font-size="13">E<tspan dy="4" font-size="10">g</tspan><tspan dy="-4"> &gt; 3 eV</tspan></text>
<rect x="346" y="60" width="116" height="50" fill="#dbeafe" stroke="#2563eb" stroke-width="1.4"/>
<rect x="346" y="260" width="116" height="50" fill="#fde9c8" stroke="#b45309" stroke-width="1.4"/>
<text x="404.0" y="90" text-anchor="middle" font-size="13">empty C.B.</text>
<text x="404.0" y="290" text-anchor="middle" font-size="13">filled V.B.</text>
<line x1="386" y1="185" x2="386" y2="113" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-bd)"/>
<line x1="386" y1="185" x2="386" y2="257" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-bd)"/>
<text x="398" y="190" font-weight="700">E<tspan dy="4" font-size="11">g</tspan></text>
<text x="554.0" y="30" text-anchor="middle" font-weight="700">Semiconductor</text>
<text x="554.0" y="356" text-anchor="middle" font-size="13">small gap</text>
<text x="554.0" y="374" text-anchor="middle" font-size="13">E<tspan dy="4" font-size="10">g</tspan><tspan dy="-4"> &lt; 3 eV</tspan></text>
<rect x="496" y="130" width="116" height="60" fill="#dbeafe" stroke="#2563eb" stroke-width="1.4"/>
<rect x="496" y="250" width="116" height="60" fill="#fde9c8" stroke="#b45309" stroke-width="1.4"/>
<text x="554.0" y="150" text-anchor="middle" font-size="13">C.B.</text>
<text x="554.0" y="302" text-anchor="middle" font-size="13">V.B.</text>
<circle cx="518" cy="178" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="518" cy="262" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="542" cy="178" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="542" cy="262" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="566" cy="178" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="566" cy="262" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="590" cy="178" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="590" cy="262" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<line x1="530" y1="220" x2="530" y2="193" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-bd)"/>
<line x1="530" y1="220" x2="530" y2="247" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-bd)"/>
<text x="542" y="225" font-weight="700">E<tspan dy="4" font-size="11">g</tspan></text>
<circle cx="220" cy="412" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<text x="232" y="417" font-size="13">electron</text>
<circle cx="330" cy="412" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<text x="342" y="417" font-size="13">hole</text>
</g>
</svg>
"""),
("doping", "n-type and p-type silicon: the dopant in the lattice (top) and the energy bands at room temperature (bottom). The donor level lies just below the conduction band, the acceptor level just above the valence band.", """
<svg viewBox="0 0 640 568" role="img" aria-labelledby="t-dp" xmlns="http://www.w3.org/2000/svg">
<title id="t-dp">n-type and p-type semiconductors: crystal lattice and energy bands</title>
<defs><marker id="k-dp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="b-dp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="r-dp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker><marker id="g-dp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker><marker id="y-dp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#6b7280"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<text x="160" y="24" text-anchor="middle" font-weight="700">n-type: pentavalent dopant</text>
<line x1="80" y1="65" x2="140" y2="65" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="80" y1="75" x2="140" y2="75" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="110" cy="65" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="110" cy="75" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="55" y1="90" x2="55" y2="130" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="65" y1="90" x2="65" y2="130" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="55" cy="110" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="65" cy="110" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="80" y1="145" x2="140" y2="145" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="80" y1="155" x2="140" y2="155" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="110" cy="145" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="110" cy="155" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="55" y1="170" x2="55" y2="210" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="65" y1="170" x2="65" y2="210" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="55" cy="190" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="65" cy="190" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="80" y1="225" x2="140" y2="225" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="80" y1="235" x2="140" y2="235" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="110" cy="225" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="110" cy="235" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="180" y1="65" x2="240" y2="65" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="180" y1="75" x2="240" y2="75" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="210" cy="65" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="210" cy="75" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="155" y1="90" x2="155" y2="130" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="165" y1="90" x2="165" y2="130" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="155" cy="110" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="165" cy="110" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="180" y1="145" x2="240" y2="145" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="180" y1="155" x2="240" y2="155" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="210" cy="145" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="210" cy="155" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="155" y1="170" x2="155" y2="210" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="165" y1="170" x2="165" y2="210" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="155" cy="190" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="165" cy="190" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="180" y1="225" x2="240" y2="225" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="180" y1="235" x2="240" y2="235" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="210" cy="225" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="210" cy="235" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="255" y1="90" x2="255" y2="130" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="265" y1="90" x2="265" y2="130" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="255" cy="110" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="265" cy="110" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="255" y1="170" x2="255" y2="210" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="265" y1="170" x2="265" y2="210" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="255" cy="190" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="265" cy="190" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="60" cy="70" r="20" fill="#f1f5f9" stroke="#1f2937" stroke-width="1.5"/>
<text x="60" y="75" text-anchor="middle" font-weight="700">+4</text>
<circle cx="60" cy="150" r="20" fill="#f1f5f9" stroke="#1f2937" stroke-width="1.5"/>
<text x="60" y="155" text-anchor="middle" font-weight="700">+4</text>
<circle cx="60" cy="230" r="20" fill="#f1f5f9" stroke="#1f2937" stroke-width="1.5"/>
<text x="60" y="235" text-anchor="middle" font-weight="700">+4</text>
<circle cx="160" cy="70" r="20" fill="#f1f5f9" stroke="#1f2937" stroke-width="1.5"/>
<text x="160" y="75" text-anchor="middle" font-weight="700">+4</text>
<circle cx="160" cy="150" r="20" fill="#fecaca" stroke="#1f2937" stroke-width="1.5"/>
<text x="160" y="155" text-anchor="middle" font-weight="700">+5</text>
<circle cx="160" cy="230" r="20" fill="#f1f5f9" stroke="#1f2937" stroke-width="1.5"/>
<text x="160" y="235" text-anchor="middle" font-weight="700">+4</text>
<circle cx="260" cy="70" r="20" fill="#f1f5f9" stroke="#1f2937" stroke-width="1.5"/>
<text x="260" y="75" text-anchor="middle" font-weight="700">+4</text>
<circle cx="260" cy="150" r="20" fill="#f1f5f9" stroke="#1f2937" stroke-width="1.5"/>
<text x="260" y="155" text-anchor="middle" font-weight="700">+4</text>
<circle cx="260" cy="230" r="20" fill="#f1f5f9" stroke="#1f2937" stroke-width="1.5"/>
<text x="260" y="235" text-anchor="middle" font-weight="700">+4</text>
<circle cx="190" cy="120" r="5.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="182" y1="268" x2="190" y2="129" stroke="#6b7280" stroke-width="1.2" marker-end="url(#y-dp)"/>
<text x="160" y="284" text-anchor="middle" font-size="13">fifth electron, loosely bound</text>
<text x="160" y="302" text-anchor="middle" fill="#4b5563" font-size="13">+4 = Si or Ge core</text>
<rect x="40" y="330" width="170" height="46" fill="#dbeafe" stroke="#2563eb" stroke-width="1.4"/>
<rect x="40" y="452" width="170" height="46" fill="#fde9c8" stroke="#b45309" stroke-width="1.4"/>
<text x="218" y="380" font-weight="700">E<tspan dy="4" font-size="11">C</tspan></text>
<text x="218" y="458" font-weight="700">E<tspan dy="4" font-size="11">V</tspan></text>
<circle cx="58" cy="366" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="85" cy="366" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="112" cy="366" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="139" cy="366" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="166" cy="366" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="193" cy="366" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="120" cy="462" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<line x1="40" y1="394" x2="210" y2="394" stroke="#dc2626" stroke-width="2" stroke-dasharray="9 5"/>
<text x="218" y="402" font-weight="700" fill="#dc2626">E<tspan dy="4" font-size="11">D</tspan></text>
<text x="125" y="416" text-anchor="middle" fill="#dc2626" font-size="13">donor level</text>
<text x="125" y="350" text-anchor="middle" font-size="13">conduction band</text>
<text x="125" y="489" text-anchor="middle" font-size="13">valence band</text>
<text x="160" y="524" text-anchor="middle" font-weight="700">majority: electrons</text>
<text x="480" y="24" text-anchor="middle" font-weight="700">p-type: trivalent dopant</text>
<line x1="400" y1="65" x2="460" y2="65" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="400" y1="75" x2="460" y2="75" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="430" cy="65" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="430" cy="75" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="375" y1="90" x2="375" y2="130" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="385" y1="90" x2="385" y2="130" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="375" cy="110" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="385" cy="110" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="400" y1="145" x2="460" y2="145" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="400" y1="155" x2="460" y2="155" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="430" cy="145" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="430" cy="155" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="375" y1="170" x2="375" y2="210" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="385" y1="170" x2="385" y2="210" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="375" cy="190" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="385" cy="190" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="400" y1="225" x2="460" y2="225" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="400" y1="235" x2="460" y2="235" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="430" cy="225" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="430" cy="235" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="500" y1="65" x2="560" y2="65" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="500" y1="75" x2="560" y2="75" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="530" cy="65" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="530" cy="75" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="475" y1="90" x2="475" y2="130" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="485" y1="90" x2="485" y2="130" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="475" cy="110" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="485" cy="110" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="500" y1="145" x2="560" y2="145" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="500" y1="155" x2="560" y2="155" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="530" cy="145" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="530" cy="155" r="5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<line x1="475" y1="170" x2="475" y2="210" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="485" y1="170" x2="485" y2="210" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="475" cy="190" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="485" cy="190" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="500" y1="225" x2="560" y2="225" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="500" y1="235" x2="560" y2="235" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="530" cy="225" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="530" cy="235" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="575" y1="90" x2="575" y2="130" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="585" y1="90" x2="585" y2="130" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="575" cy="110" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="585" cy="110" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="575" y1="170" x2="575" y2="210" stroke="#9ca3af" stroke-width="1.2"/>
<line x1="585" y1="170" x2="585" y2="210" stroke="#9ca3af" stroke-width="1.2"/>
<circle cx="575" cy="190" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="585" cy="190" r="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="380" cy="70" r="20" fill="#f1f5f9" stroke="#1f2937" stroke-width="1.5"/>
<text x="380" y="75" text-anchor="middle" font-weight="700">+4</text>
<circle cx="380" cy="150" r="20" fill="#f1f5f9" stroke="#1f2937" stroke-width="1.5"/>
<text x="380" y="155" text-anchor="middle" font-weight="700">+4</text>
<circle cx="380" cy="230" r="20" fill="#f1f5f9" stroke="#1f2937" stroke-width="1.5"/>
<text x="380" y="235" text-anchor="middle" font-weight="700">+4</text>
<circle cx="480" cy="70" r="20" fill="#f1f5f9" stroke="#1f2937" stroke-width="1.5"/>
<text x="480" y="75" text-anchor="middle" font-weight="700">+4</text>
<circle cx="480" cy="150" r="20" fill="#bbf7d0" stroke="#1f2937" stroke-width="1.5"/>
<text x="480" y="155" text-anchor="middle" font-weight="700">+3</text>
<circle cx="480" cy="230" r="20" fill="#f1f5f9" stroke="#1f2937" stroke-width="1.5"/>
<text x="480" y="235" text-anchor="middle" font-weight="700">+4</text>
<circle cx="580" cy="70" r="20" fill="#f1f5f9" stroke="#1f2937" stroke-width="1.5"/>
<text x="580" y="75" text-anchor="middle" font-weight="700">+4</text>
<circle cx="580" cy="150" r="20" fill="#f1f5f9" stroke="#1f2937" stroke-width="1.5"/>
<text x="580" y="155" text-anchor="middle" font-weight="700">+4</text>
<circle cx="580" cy="230" r="20" fill="#f1f5f9" stroke="#1f2937" stroke-width="1.5"/>
<text x="580" y="235" text-anchor="middle" font-weight="700">+4</text>
<line x1="506" y1="268" x2="526" y2="163" stroke="#6b7280" stroke-width="1.2" marker-end="url(#y-dp)"/>
<text x="480" y="284" text-anchor="middle" font-size="13">hole: one bond electron missing</text>
<text x="480" y="302" text-anchor="middle" fill="#4b5563" font-size="13">+4 = Si or Ge core</text>
<rect x="360" y="330" width="170" height="46" fill="#dbeafe" stroke="#2563eb" stroke-width="1.4"/>
<rect x="360" y="452" width="170" height="46" fill="#fde9c8" stroke="#b45309" stroke-width="1.4"/>
<text x="538" y="380" font-weight="700">E<tspan dy="4" font-size="11">C</tspan></text>
<text x="538" y="458" font-weight="700">E<tspan dy="4" font-size="11">V</tspan></text>
<circle cx="378" cy="462" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="405" cy="462" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="432" cy="462" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="459" cy="462" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="486" cy="462" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="513" cy="462" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="440" cy="366" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<line x1="360" y1="434" x2="530" y2="434" stroke="#dc2626" stroke-width="2" stroke-dasharray="9 5"/>
<text x="538" y="437" font-weight="700" fill="#dc2626">E<tspan dy="4" font-size="11">A</tspan></text>
<text x="445" y="424" text-anchor="middle" fill="#dc2626" font-size="13">acceptor level</text>
<text x="445" y="350" text-anchor="middle" font-size="13">conduction band</text>
<text x="445" y="489" text-anchor="middle" font-size="13">valence band</text>
<text x="480" y="524" text-anchor="middle" font-weight="700">majority: holes</text>
<line x1="320" y1="14" x2="320" y2="526" stroke="#d1d5db" stroke-width="1.2"/>
<circle cx="250" cy="550" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<text x="262" y="555" font-size="13">electron</text>
<circle cx="350" cy="550" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<text x="362" y="555" font-size="13">hole</text>
</g>
</svg>
"""),
("pn-junction", "The p-n junction. Top: fixed negative and positive ions (ringed signs) form the depletion region; the open circles are holes and the solid dots are electrons. Bottom: the barrier is V₀ without bias, lower in forward bias and higher in reverse bias.", """
<svg viewBox="0 0 640 492" role="img" aria-labelledby="t-pn" xmlns="http://www.w3.org/2000/svg">
<title id="t-pn">Depletion region and barrier potential of a p-n junction</title>
<defs><marker id="k-pn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="b-pn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="r-pn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker><marker id="g-pn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker><marker id="y-pn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#6b7280"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<text x="320" y="22" text-anchor="middle" font-weight="700">p-n junction, no bias</text>
<rect x="90" y="40" width="180" height="110" fill="#fee2e2"/>
<rect x="370" y="40" width="180" height="110" fill="#dbeafe"/>
<rect x="270" y="40" width="100" height="110" fill="#f9fafb"/>
<rect x="90" y="40" width="460" height="110" fill="none" stroke="#1f2937" stroke-width="1.8"/>
<line x1="320" y1="40" x2="320" y2="150" stroke="#1f2937" stroke-width="1.4"/>
<line x1="270" y1="40" x2="270" y2="150" stroke="#6b7280" stroke-width="1.3" stroke-dasharray="5 4"/>
<line x1="370" y1="40" x2="370" y2="150" stroke="#6b7280" stroke-width="1.3" stroke-dasharray="5 4"/>
<circle cx="112" cy="68" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="528" cy="68" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="112" cy="97" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="528" cy="97" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="112" cy="126" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="528" cy="126" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="144" cy="68" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="496" cy="68" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="144" cy="97" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="496" cy="97" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="144" cy="126" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="496" cy="126" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="176" cy="68" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="464" cy="68" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="176" cy="97" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="464" cy="97" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="176" cy="126" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="464" cy="126" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="208" cy="68" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="432" cy="68" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="208" cy="97" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="432" cy="97" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="208" cy="126" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="432" cy="126" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="240" cy="68" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="400" cy="68" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="240" cy="97" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="400" cy="97" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="240" cy="126" r="4.5" fill="#fff" stroke="#dc2626" stroke-width="1.7"/>
<circle cx="400" cy="126" r="4.5" fill="#2563eb" stroke="#1e3a8a" stroke-width="0.8"/>
<circle cx="283" cy="68" r="8" fill="#fff" stroke="#2563eb" stroke-width="1.2"/>
<text x="283" y="73" text-anchor="middle" font-weight="700" fill="#2563eb">−</text>
<circle cx="336" cy="68" r="8" fill="#fff" stroke="#dc2626" stroke-width="1.2"/>
<text x="336" y="73" text-anchor="middle" font-weight="700" fill="#dc2626">+</text>
<circle cx="305" cy="68" r="8" fill="#fff" stroke="#2563eb" stroke-width="1.2"/>
<text x="305" y="73" text-anchor="middle" font-weight="700" fill="#2563eb">−</text>
<circle cx="358" cy="68" r="8" fill="#fff" stroke="#dc2626" stroke-width="1.2"/>
<text x="358" y="73" text-anchor="middle" font-weight="700" fill="#dc2626">+</text>
<circle cx="283" cy="97" r="8" fill="#fff" stroke="#2563eb" stroke-width="1.2"/>
<text x="283" y="102" text-anchor="middle" font-weight="700" fill="#2563eb">−</text>
<circle cx="336" cy="97" r="8" fill="#fff" stroke="#dc2626" stroke-width="1.2"/>
<text x="336" y="102" text-anchor="middle" font-weight="700" fill="#dc2626">+</text>
<circle cx="305" cy="97" r="8" fill="#fff" stroke="#2563eb" stroke-width="1.2"/>
<text x="305" y="102" text-anchor="middle" font-weight="700" fill="#2563eb">−</text>
<circle cx="358" cy="97" r="8" fill="#fff" stroke="#dc2626" stroke-width="1.2"/>
<text x="358" y="102" text-anchor="middle" font-weight="700" fill="#dc2626">+</text>
<circle cx="283" cy="126" r="8" fill="#fff" stroke="#2563eb" stroke-width="1.2"/>
<text x="283" y="131" text-anchor="middle" font-weight="700" fill="#2563eb">−</text>
<circle cx="336" cy="126" r="8" fill="#fff" stroke="#dc2626" stroke-width="1.2"/>
<text x="336" y="131" text-anchor="middle" font-weight="700" fill="#dc2626">+</text>
<circle cx="305" cy="126" r="8" fill="#fff" stroke="#2563eb" stroke-width="1.2"/>
<text x="305" y="131" text-anchor="middle" font-weight="700" fill="#2563eb">−</text>
<circle cx="358" cy="126" r="8" fill="#fff" stroke="#dc2626" stroke-width="1.2"/>
<text x="358" y="131" text-anchor="middle" font-weight="700" fill="#dc2626">+</text>
<text x="175" y="32" text-anchor="middle" font-weight="700">p-side</text>
<text x="465" y="32" text-anchor="middle" font-weight="700">n-side</text>
<line x1="270" y1="163" x2="370" y2="163" stroke="#1f2937" stroke-width="1.4" marker-end="url(#k-pn)"/>
<line x1="370" y1="163" x2="270" y2="163" stroke="#1f2937" stroke-width="1.4" marker-end="url(#k-pn)"/>
<text x="320" y="182" text-anchor="middle" font-weight="700">depletion region</text>
<text x="175" y="171" text-anchor="middle" font-size="13">holes are majority</text>
<text x="465" y="171" text-anchor="middle" font-size="13">electrons are majority</text>
<line x1="365" y1="203" x2="278" y2="203" stroke="#15803d" stroke-width="2.2" marker-end="url(#g-pn)"/>
<text x="372" y="208" font-weight="700" fill="#15803d">built-in field E (n to p)</text>
<line x1="90" y1="226" x2="180" y2="226" stroke="#dc2626" stroke-width="2" marker-end="url(#r-pn)"/>
<text x="188" y="231" font-size="13">hole diffusion</text>
<line x1="550" y1="226" x2="460" y2="226" stroke="#2563eb" stroke-width="2" marker-end="url(#b-pn)"/>
<text x="452" y="231" text-anchor="end" font-size="13">electron diffusion</text>
<text x="320" y="268" text-anchor="middle" font-weight="700">Potential across the junction</text>
<line x1="90" y1="470" x2="90" y2="282" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-pn)"/>
<line x1="82" y1="460" x2="572" y2="460" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-pn)"/>
<text x="70" y="300" text-anchor="middle" font-weight="700">V</text>
<text x="560" y="480" text-anchor="end" font-size="13">position</text>
<path d="M96 460 L242.0 460.0 L245.9 459.8 L249.8 459.2 L253.7 458.3 L257.6 457.0 L261.5 455.3 L265.4 453.2 L269.3 450.8 L273.2 448.0 L277.1 444.8 L281.0 441.2 L284.9 437.3 L288.8 433.0 L292.7 428.3 L296.6 423.2 L300.5 417.8 L304.4 412.0 L308.3 405.8 L312.2 399.2 L316.1 392.3 L320.0 385.0 L323.9 377.7 L327.8 370.8 L331.7 364.2 L335.6 358.0 L339.5 352.2 L343.4 346.8 L347.3 341.7 L351.2 337.0 L355.1 332.7 L359.0 328.8 L362.9 325.2 L366.8 322.0 L370.7 319.2 L374.6 316.8 L378.5 314.7 L382.4 313.0 L386.3 311.7 L390.2 310.8 L394.1 310.2 L398.0 310.0 L470 310" fill="none" stroke="#dc2626" stroke-width="2.6" stroke-linejoin="round" stroke-dasharray="9 5"/>
<path d="M96 460 L270.0 460.0 L272.5 459.9 L275.0 459.5 L277.5 458.9 L280.0 458.0 L282.5 456.9 L285.0 455.5 L287.5 453.9 L290.0 452.0 L292.5 449.9 L295.0 447.5 L297.5 444.9 L300.0 442.0 L302.5 438.9 L305.0 435.5 L307.5 431.9 L310.0 428.0 L312.5 423.9 L315.0 419.5 L317.5 414.9 L320.0 410.0 L322.5 405.1 L325.0 400.5 L327.5 396.1 L330.0 392.0 L332.5 388.1 L335.0 384.5 L337.5 381.1 L340.0 378.0 L342.5 375.1 L345.0 372.5 L347.5 370.1 L350.0 368.0 L352.5 366.1 L355.0 364.5 L357.5 363.1 L360.0 362.0 L362.5 361.1 L365.0 360.5 L367.5 360.1 L370.0 360.0 L470 360" fill="none" stroke="#1f2937" stroke-width="2.6" stroke-linejoin="round"/>
<path d="M96 460 L294.0 460.0 L295.3 459.9 L296.6 459.8 L297.9 459.4 L299.2 459.0 L300.5 458.4 L301.8 457.8 L303.1 456.9 L304.4 456.0 L305.7 454.9 L307.0 453.8 L308.3 452.4 L309.6 451.0 L310.9 449.4 L312.2 447.8 L313.5 445.9 L314.8 444.0 L316.1 441.9 L317.4 439.8 L318.7 437.4 L320.0 435.0 L321.3 432.6 L322.6 430.2 L323.9 428.1 L325.2 426.0 L326.5 424.1 L327.8 422.2 L329.1 420.6 L330.4 419.0 L331.7 417.6 L333.0 416.2 L334.3 415.1 L335.6 414.0 L336.9 413.1 L338.2 412.2 L339.5 411.6 L340.8 411.0 L342.1 410.6 L343.4 410.2 L344.7 410.1 L346.0 410.0 L470 410" fill="none" stroke="#15803d" stroke-width="2.6" stroke-linejoin="round" stroke-dasharray="9 5"/>
<text x="478" y="315" font-weight="700" fill="#dc2626">reverse bias: V₀ + V</text>
<text x="478" y="365" font-weight="700">no bias: V₀</text>
<text x="478" y="415" font-weight="700" fill="#15803d">forward bias:</text>
<text x="478" y="431" font-weight="700" fill="#15803d">V₀ − V</text>
<text x="120" y="448" font-weight="700">p-side</text>
<text x="440" y="448" text-anchor="end" font-weight="700">n-side</text>
</g>
</svg>
"""),
("vi-characteristic", "Circuits for studying a diode in (a) forward and (b) reverse bias, and (c) the V-I characteristic of silicon. The scales change between the two halves of the graph: mA and volts forward, μA and tens of volts reverse.", """
<svg viewBox="0 0 640 670" role="img" aria-labelledby="t-iv" xmlns="http://www.w3.org/2000/svg">
<title id="t-iv">Circuits for the V-I characteristic of a p-n junction diode, and the characteristic curve</title>
<defs><marker id="k-iv" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="b-iv" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="r-iv" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker><marker id="g-iv" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker><marker id="y-iv" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#6b7280"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<text x="160" y="20" text-anchor="middle" font-weight="700">(a) Forward bias</text>
<line x1="40" y1="58" x2="130" y2="58" stroke="#1f2937" stroke-width="1.8"/>
<line x1="130" y1="58" x2="190" y2="58" stroke="#1f2937" stroke-width="1.8"/>
<line x1="190" y1="58" x2="249" y2="58" stroke="#1f2937" stroke-width="1.8"/>
<path d="M151 48 L151 68 L169 58Z" fill="#e5e7eb" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<line x1="169" y1="47" x2="169" y2="69" stroke="#1f2937" stroke-width="2.6"/>
<text x="138" y="46" text-anchor="middle" font-weight="700">p</text>
<text x="182" y="46" text-anchor="middle" font-weight="700">n</text>
<circle cx="234" cy="58" r="15" fill="#fff" stroke="#1f2937" stroke-width="1.8"/>
<text x="234" y="63" text-anchor="middle" font-weight="700" font-size="12">mA</text>
<line x1="249" y1="58" x2="280" y2="58" stroke="#1f2937" stroke-width="1.8"/>
<path d="M100 58 V100 H145" fill="none" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<path d="M175 100 H210 V58" fill="none" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<circle cx="160" cy="100" r="15" fill="#fff" stroke="#1f2937" stroke-width="1.8"/>
<text x="160" y="105" text-anchor="middle" font-weight="700">V</text>
<circle cx="100" cy="58" r="2.5" fill="#1f2937" stroke="#1f2937" stroke-width="1.2"/>
<circle cx="210" cy="58" r="2.5" fill="#1f2937" stroke="#1f2937" stroke-width="1.2"/>
<path d="M40 58 V228 H130" fill="none" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<line x1="40" y1="182" x2="90" y2="182" stroke="#1f2937" stroke-width="1.8"/>
<path d="M90 182 L101.7 175.0 L113.3 189.0 L125.0 175.0 L136.7 189.0 L148.3 175.0 L160.0 189.0 L171.7 175.0 L183.3 189.0 L195.0 175.0 L206.7 189.0 L218.3 175.0 L230 182" fill="none" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<path d="M230 182 H250 V228 H210" fill="none" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<circle cx="40" cy="182" r="2.5" fill="#1f2937" stroke="#1f2937" stroke-width="1.2"/>
<path d="M280 58 V148 H175 V173" fill="none" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round" marker-end="url(#k-iv)"/>
<text x="242" y="170" text-anchor="middle" font-size="13">rheostat</text>
<line x1="130" y1="228" x2="150" y2="228" stroke="#1f2937" stroke-width="1.8"/>
<line x1="150" y1="214" x2="150" y2="242" stroke="#1f2937" stroke-width="1.8"/>
<line x1="162" y1="220" x2="162" y2="236" stroke="#1f2937" stroke-width="4"/>
<text x="138" y="248" text-anchor="middle" font-weight="700" fill="#dc2626">+</text>
<text x="174" y="248" text-anchor="middle" font-weight="700" fill="#2563eb">−</text>
<line x1="162" y1="228" x2="186" y2="228" stroke="#1f2937" stroke-width="1.8"/>
<circle cx="189" cy="228" r="3" fill="#fff" stroke="#1f2937" stroke-width="1.2"/>
<line x1="191" y1="226" x2="209" y2="216" stroke="#1f2937" stroke-width="1.8"/>
<circle cx="213" cy="228" r="3" fill="#fff" stroke="#1f2937" stroke-width="1.2"/>
<line x1="216" y1="228" x2="220" y2="228" stroke="#1f2937" stroke-width="1.8"/>
<text x="201" y="248" text-anchor="middle" font-size="13">key</text>
<text x="480" y="20" text-anchor="middle" font-weight="700">(b) Reverse bias</text>
<line x1="360" y1="58" x2="450" y2="58" stroke="#1f2937" stroke-width="1.8"/>
<line x1="450" y1="58" x2="510" y2="58" stroke="#1f2937" stroke-width="1.8"/>
<line x1="510" y1="58" x2="569" y2="58" stroke="#1f2937" stroke-width="1.8"/>
<path d="M471 48 L471 68 L489 58Z" fill="#e5e7eb" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<line x1="489" y1="47" x2="489" y2="69" stroke="#1f2937" stroke-width="2.6"/>
<text x="458" y="46" text-anchor="middle" font-weight="700">p</text>
<text x="502" y="46" text-anchor="middle" font-weight="700">n</text>
<circle cx="554" cy="58" r="15" fill="#fff" stroke="#1f2937" stroke-width="1.8"/>
<text x="554" y="63" text-anchor="middle" font-weight="700" font-size="12">μA</text>
<line x1="569" y1="58" x2="600" y2="58" stroke="#1f2937" stroke-width="1.8"/>
<path d="M420 58 V100 H465" fill="none" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<path d="M495 100 H530 V58" fill="none" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<circle cx="480" cy="100" r="15" fill="#fff" stroke="#1f2937" stroke-width="1.8"/>
<text x="480" y="105" text-anchor="middle" font-weight="700">V</text>
<circle cx="420" cy="58" r="2.5" fill="#1f2937" stroke="#1f2937" stroke-width="1.2"/>
<circle cx="530" cy="58" r="2.5" fill="#1f2937" stroke="#1f2937" stroke-width="1.2"/>
<path d="M360 58 V228 H450" fill="none" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<line x1="360" y1="182" x2="410" y2="182" stroke="#1f2937" stroke-width="1.8"/>
<path d="M410 182 L421.7 175.0 L433.3 189.0 L445.0 175.0 L456.7 189.0 L468.3 175.0 L480.0 189.0 L491.7 175.0 L503.3 189.0 L515.0 175.0 L526.7 189.0 L538.3 175.0 L550 182" fill="none" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<path d="M550 182 H570 V228 H530" fill="none" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<circle cx="360" cy="182" r="2.5" fill="#1f2937" stroke="#1f2937" stroke-width="1.2"/>
<path d="M600 58 V148 H495 V173" fill="none" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round" marker-end="url(#k-iv)"/>
<text x="562" y="170" text-anchor="middle" font-size="13">rheostat</text>
<line x1="450" y1="228" x2="470" y2="228" stroke="#1f2937" stroke-width="1.8"/>
<line x1="470" y1="220" x2="470" y2="236" stroke="#1f2937" stroke-width="4"/>
<line x1="482" y1="214" x2="482" y2="242" stroke="#1f2937" stroke-width="1.8"/>
<text x="458" y="248" text-anchor="middle" font-weight="700" fill="#2563eb">−</text>
<text x="494" y="248" text-anchor="middle" font-weight="700" fill="#dc2626">+</text>
<line x1="482" y1="228" x2="506" y2="228" stroke="#1f2937" stroke-width="1.8"/>
<circle cx="509" cy="228" r="3" fill="#fff" stroke="#1f2937" stroke-width="1.2"/>
<line x1="511" y1="226" x2="529" y2="216" stroke="#1f2937" stroke-width="1.8"/>
<circle cx="533" cy="228" r="3" fill="#fff" stroke="#1f2937" stroke-width="1.2"/>
<line x1="536" y1="228" x2="540" y2="228" stroke="#1f2937" stroke-width="1.8"/>
<text x="521" y="248" text-anchor="middle" font-size="13">key</text>
<line x1="320" y1="10" x2="320" y2="262" stroke="#d1d5db" stroke-width="1.2"/>
<text x="320" y="292" text-anchor="middle" font-weight="700">(c) V-I characteristic of a silicon diode</text>
<line x1="40" y1="500" x2="610" y2="500" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-iv)"/>
<line x1="330" y1="660" x2="330" y2="308" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-iv)"/>
<text x="340" y="320" font-weight="700">I (mA)</text>
<text x="612" y="542" text-anchor="end" font-weight="700">V (volt)</text>
<text x="340" y="654" font-weight="700">I (μA)</text>
<line x1="374.0" y1="500" x2="374.0" y2="506" stroke="#1f2937" stroke-width="1.4"/>
<text x="374" y="521" text-anchor="middle" font-size="13">0.2</text>
<line x1="418.0" y1="500" x2="418.0" y2="506" stroke="#1f2937" stroke-width="1.4"/>
<text x="418" y="521" text-anchor="middle" font-size="13">0.4</text>
<line x1="462.0" y1="500" x2="462.0" y2="506" stroke="#1f2937" stroke-width="1.4"/>
<text x="462" y="521" text-anchor="middle" font-size="13">0.6</text>
<line x1="506.0" y1="500" x2="506.0" y2="506" stroke="#1f2937" stroke-width="1.4"/>
<text x="506" y="521" text-anchor="middle" font-size="13">0.8</text>
<line x1="550.0" y1="500" x2="550.0" y2="506" stroke="#1f2937" stroke-width="1.4"/>
<text x="550" y="521" text-anchor="middle" font-size="13">1.0</text>
<line x1="324" y1="459.0" x2="330" y2="459.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="320" y="464" text-anchor="end" font-size="13">5</text>
<line x1="324" y1="418.0" x2="330" y2="418.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="320" y="423" text-anchor="end" font-size="13">10</text>
<line x1="324" y1="377.0" x2="330" y2="377.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="320" y="382" text-anchor="end" font-size="13">15</text>
<line x1="324" y1="336.0" x2="330" y2="336.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="320" y="341" text-anchor="end" font-size="13">20</text>
<line x1="278.0" y1="494" x2="278.0" y2="500" stroke="#1f2937" stroke-width="1.4"/>
<text x="278" y="488" text-anchor="middle" font-size="13">−20</text>
<line x1="226.0" y1="494" x2="226.0" y2="500" stroke="#1f2937" stroke-width="1.4"/>
<text x="226" y="488" text-anchor="middle" font-size="13">−40</text>
<line x1="174.0" y1="494" x2="174.0" y2="500" stroke="#1f2937" stroke-width="1.4"/>
<text x="174" y="488" text-anchor="middle" font-size="13">−60</text>
<line x1="122.0" y1="494" x2="122.0" y2="500" stroke="#1f2937" stroke-width="1.4"/>
<text x="122" y="488" text-anchor="middle" font-size="13">−80</text>
<line x1="70.0" y1="494" x2="70.0" y2="500" stroke="#1f2937" stroke-width="1.4"/>
<text x="70" y="488" text-anchor="middle" font-size="13">−100</text>
<line x1="330" y1="542.0" x2="336" y2="542.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="340" y="547" font-size="13">10</text>
<line x1="330" y1="584.0" x2="336" y2="584.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="340" y="589" font-size="13">20</text>
<line x1="330" y1="626.0" x2="336" y2="626.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="340" y="631" font-size="13">30</text>
<path d="M330.0 500.0 L374.0 500.0 L396.0 499.6 L418.0 498.4 L429.0 496.7 L440.0 492.6 L451.0 484.4 L462.0 470.5 L473.0 447.5 L484.0 418.0 L495.0 377.0 L506.0 336.0 L510.4 319.6" fill="none" stroke="#dc2626" stroke-width="2.6" stroke-linejoin="round"/>
<path d="M330.0 500.0 L322.2 502.9 L309.2 504.2 L252.0 504.2 L174.0 504.2 L109.0 504.6 L90.8 506.7 L83.0 511.8 L77.8 525.2 L75.2 550.4 L73.1 592.4 L71.8 642.8" fill="none" stroke="#2563eb" stroke-width="2.6" stroke-linejoin="round"/>
<circle cx="484.0" cy="418.0" r="3.5" fill="#dc2626" stroke="#dc2626" stroke-width="1.2"/>
<circle cx="506.0" cy="336.0" r="3.5" fill="#dc2626" stroke="#dc2626" stroke-width="1.2"/>
<text x="520.0" y="354.0" font-weight="700" fill="#dc2626">forward bias</text>
<text x="370" y="420" font-size="13">knee: threshold</text>
<text x="370" y="436" font-size="13">voltage ≈ 0.7 V</text>
<line x1="420" y1="442" x2="467.5" y2="457.0" stroke="#6b7280" stroke-width="1.2" marker-end="url(#y-iv)"/>
<text x="200" y="534" text-anchor="middle" font-weight="700" fill="#2563eb">reverse saturation</text>
<text x="200" y="551" text-anchor="middle" fill="#2563eb" font-size="13">current (about 1 μA)</text>
<line x1="200" y1="521" x2="200" y2="507" stroke="#6b7280" stroke-width="1.2" marker-end="url(#y-iv)"/>
<text x="90" y="600" font-weight="700" fill="#2563eb">reverse breakdown</text>
<text x="90" y="617" fill="#2563eb" font-size="13">at V<tspan dy="4" font-size="11">br</tspan></text>
</g>
</svg>
"""),
("rectifiers", "(a) Half-wave and (b) centre-tap full-wave rectifiers with their waveforms. A capacitor C across the load (dashed) smooths the output.", """
<svg viewBox="0 0 640 566" role="img" aria-labelledby="t-rc" xmlns="http://www.w3.org/2000/svg">
<title id="t-rc">Half-wave and full-wave rectifier circuits with input and output waveforms</title>
<defs><marker id="k-rc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="b-rc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="r-rc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker><marker id="g-rc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker><marker id="y-rc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#6b7280"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<text x="170" y="22" text-anchor="middle" font-weight="700">(a) Half-wave rectifier</text>
<line x1="34" y1="66" x2="34" y2="103.0" stroke="#1f2937" stroke-width="1.8"/>
<line x1="34" y1="133.0" x2="34" y2="170" stroke="#1f2937" stroke-width="1.8"/>
<circle cx="34" cy="118.0" r="15" fill="#fff" stroke="#1f2937" stroke-width="1.8"/>
<path d="M26 118.0 q4 -8 8 0 t8 0" fill="none" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<line x1="34" y1="66" x2="78" y2="66" stroke="#1f2937" stroke-width="1.8"/>
<line x1="34" y1="170" x2="78" y2="170" stroke="#1f2937" stroke-width="1.8"/>
<path d="M78 66 a6.50 6.50 0 0 1 0 13.00 a6.50 6.50 0 0 1 0 13.00 a6.50 6.50 0 0 1 0 13.00 a6.50 6.50 0 0 1 0 13.00 a6.50 6.50 0 0 1 0 13.00 a6.50 6.50 0 0 1 0 13.00 a6.50 6.50 0 0 1 0 13.00 a6.50 6.50 0 0 1 0 13.00" fill="none" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<line x1="93" y1="66" x2="93" y2="170" stroke="#1f2937" stroke-width="2"/>
<line x1="98" y1="66" x2="98" y2="170" stroke="#1f2937" stroke-width="2"/>
<path d="M113 66 a6.50 6.50 0 0 0 0 13.00 a6.50 6.50 0 0 0 0 13.00 a6.50 6.50 0 0 0 0 13.00 a6.50 6.50 0 0 0 0 13.00 a6.50 6.50 0 0 0 0 13.00 a6.50 6.50 0 0 0 0 13.00 a6.50 6.50 0 0 0 0 13.00 a6.50 6.50 0 0 0 0 13.00" fill="none" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<line x1="113" y1="66" x2="290" y2="66" stroke="#1f2937" stroke-width="1.8"/>
<path d="M186 56 L186 76 L204 66Z" fill="#e5e7eb" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<line x1="204" y1="55" x2="204" y2="77" stroke="#1f2937" stroke-width="2.6"/>
<text x="195" y="48" text-anchor="middle" font-weight="700">D</text>
<line x1="290" y1="66" x2="290" y2="86" stroke="#1f2937" stroke-width="1.8"/>
<path d="M290 86 L283 91.3 L297 96.7 L283 102.0 L297 107.3 L283 112.7 L297 118.0 L283 123.3 L297 128.7 L283 134.0 L297 139.3 L283 144.7 L290 150" fill="none" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<line x1="290" y1="150" x2="290" y2="170" stroke="#1f2937" stroke-width="1.8"/>
<line x1="290" y1="170" x2="113" y2="170" stroke="#1f2937" stroke-width="1.8"/>
<text x="122" y="58" font-weight="700">A</text>
<text x="122" y="188" font-weight="700">B</text>
<text x="298" y="64" font-weight="700">X</text>
<text x="298" y="180" font-weight="700">Y</text>
<text x="276" y="123" text-anchor="end" font-weight="700">R<tspan dy="4" font-size="11">L</tspan></text>
<line x1="308" y1="90" x2="308" y2="146" stroke="#15803d" stroke-width="2" marker-end="url(#g-rc)"/>
<text x="316" y="123" font-weight="700" fill="#15803d">I</text>
<line x1="380" y1="116" x2="380" y2="40" stroke="#1f2937" stroke-width="1.5" marker-end="url(#k-rc)"/>
<line x1="376" y1="82" x2="624" y2="82" stroke="#1f2937" stroke-width="1.5" marker-end="url(#k-rc)"/>
<text x="622" y="100" text-anchor="end" font-size="13">t</text>
<text x="380" y="34" font-size="13">input: voltage at A</text>
<path d="M380.0 82.0 L382.0 78.2 L384.0 74.5 L386.0 71.0 L388.0 67.5 L390.0 64.4 L392.0 61.5 L394.0 58.9 L396.0 56.7 L398.0 54.9 L400.0 53.5 L402.0 52.5 L404.0 52.1 L406.0 52.1 L408.0 52.5 L410.0 53.5 L412.0 54.9 L414.0 56.7 L416.0 58.9 L418.0 61.5 L420.0 64.4 L422.0 67.5 L424.0 71.0 L426.0 74.5 L428.0 78.2 L430.0 82.0 L432.0 85.8 L434.0 89.5 L436.0 93.0 L438.0 96.5 L440.0 99.6 L442.0 102.5 L444.0 105.1 L446.0 107.3 L448.0 109.1 L450.0 110.5 L452.0 111.5 L454.0 111.9 L456.0 111.9 L458.0 111.5 L460.0 110.5 L462.0 109.1 L464.0 107.3 L466.0 105.1 L468.0 102.5 L470.0 99.6 L472.0 96.5 L474.0 93.0 L476.0 89.5 L478.0 85.8 L480.0 82.0 L482.0 78.2 L484.0 74.5 L486.0 71.0 L488.0 67.5 L490.0 64.4 L492.0 61.5 L494.0 58.9 L496.0 56.7 L498.0 54.9 L500.0 53.5 L502.0 52.5 L504.0 52.1 L506.0 52.1 L508.0 52.5 L510.0 53.5 L512.0 54.9 L514.0 56.7 L516.0 58.9 L518.0 61.5 L520.0 64.4 L522.0 67.5 L524.0 71.0 L526.0 74.5 L528.0 78.2 L530.0 82.0 L532.0 85.8 L534.0 89.5 L536.0 93.0 L538.0 96.5 L540.0 99.6 L542.0 102.5 L544.0 105.1 L546.0 107.3 L548.0 109.1 L550.0 110.5 L552.0 111.5 L554.0 111.9 L556.0 111.9 L558.0 111.5 L560.0 110.5 L562.0 109.1 L564.0 107.3 L566.0 105.1 L568.0 102.5 L570.0 99.6 L572.0 96.5 L574.0 93.0 L576.0 89.5 L578.0 85.8 L580.0 82.0" fill="none" stroke="#2563eb" stroke-width="2.2" stroke-linejoin="round"/>
<line x1="380" y1="188" x2="380" y2="146" stroke="#1f2937" stroke-width="1.5" marker-end="url(#k-rc)"/>
<line x1="376" y1="184" x2="624" y2="184" stroke="#1f2937" stroke-width="1.5" marker-end="url(#k-rc)"/>
<text x="622" y="202" text-anchor="end" font-size="13">t</text>
<text x="380" y="140" font-size="13">output across R<tspan dy="3" font-size="10">L</tspan></text>
<path d="M380.0 184.0 L382.0 180.2 L384.0 176.5 L386.0 173.0 L388.0 169.5 L390.0 166.4 L392.0 163.5 L394.0 160.9 L396.0 158.7 L398.0 156.9 L400.0 155.5 L402.0 154.5 L404.0 154.1 L406.0 154.1 L408.0 154.5 L410.0 155.5 L412.0 156.9 L414.0 158.7 L416.0 160.9 L418.0 163.5 L420.0 166.4 L422.0 169.5 L424.0 173.0 L426.0 176.5 L428.0 180.2 L430.0 184.0 L432.0 184.0 L434.0 184.0 L436.0 184.0 L438.0 184.0 L440.0 184.0 L442.0 184.0 L444.0 184.0 L446.0 184.0 L448.0 184.0 L450.0 184.0 L452.0 184.0 L454.0 184.0 L456.0 184.0 L458.0 184.0 L460.0 184.0 L462.0 184.0 L464.0 184.0 L466.0 184.0 L468.0 184.0 L470.0 184.0 L472.0 184.0 L474.0 184.0 L476.0 184.0 L478.0 184.0 L480.0 184.0 L482.0 180.2 L484.0 176.5 L486.0 173.0 L488.0 169.5 L490.0 166.4 L492.0 163.5 L494.0 160.9 L496.0 158.7 L498.0 156.9 L500.0 155.5 L502.0 154.5 L504.0 154.1 L506.0 154.1 L508.0 154.5 L510.0 155.5 L512.0 156.9 L514.0 158.7 L516.0 160.9 L518.0 163.5 L520.0 166.4 L522.0 169.5 L524.0 173.0 L526.0 176.5 L528.0 180.2 L530.0 184.0 L532.0 184.0 L534.0 184.0 L536.0 184.0 L538.0 184.0 L540.0 184.0 L542.0 184.0 L544.0 184.0 L546.0 184.0 L548.0 184.0 L550.0 184.0 L552.0 184.0 L554.0 184.0 L556.0 184.0 L558.0 184.0 L560.0 184.0 L562.0 184.0 L564.0 184.0 L566.0 184.0 L568.0 184.0 L570.0 184.0 L572.0 184.0 L574.0 184.0 L576.0 184.0 L578.0 184.0 L580.0 184.0" fill="none" stroke="#dc2626" stroke-width="2.2" stroke-linejoin="round"/>
<line x1="430" y1="50" x2="430" y2="114" stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="430" y1="156" x2="430" y2="186" stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="480" y1="50" x2="480" y2="114" stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="480" y1="156" x2="480" y2="186" stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="530" y1="50" x2="530" y2="114" stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="530" y1="156" x2="530" y2="186" stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="580" y1="50" x2="580" y2="114" stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="580" y1="156" x2="580" y2="186" stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="10" y1="214" x2="630" y2="214" stroke="#d1d5db" stroke-width="1.2"/>
<text x="170" y="242" text-anchor="middle" font-weight="700">(b) Full-wave rectifier</text>
<line x1="34" y1="286" x2="34" y2="356.0" stroke="#1f2937" stroke-width="1.8"/>
<line x1="34" y1="386.0" x2="34" y2="456" stroke="#1f2937" stroke-width="1.8"/>
<circle cx="34" cy="371.0" r="15" fill="#fff" stroke="#1f2937" stroke-width="1.8"/>
<path d="M26 371.0 q4 -8 8 0 t8 0" fill="none" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<line x1="34" y1="286" x2="78" y2="286" stroke="#1f2937" stroke-width="1.8"/>
<line x1="34" y1="456" x2="78" y2="456" stroke="#1f2937" stroke-width="1.8"/>
<path d="M78 286 a10.62 10.62 0 0 1 0 21.25 a10.62 10.62 0 0 1 0 21.25 a10.62 10.62 0 0 1 0 21.25 a10.62 10.62 0 0 1 0 21.25 a10.62 10.62 0 0 1 0 21.25 a10.62 10.62 0 0 1 0 21.25 a10.62 10.62 0 0 1 0 21.25 a10.62 10.62 0 0 1 0 21.25" fill="none" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<line x1="93" y1="286" x2="93" y2="456" stroke="#1f2937" stroke-width="2"/>
<line x1="98" y1="286" x2="98" y2="456" stroke="#1f2937" stroke-width="2"/>
<path d="M113 286 a10.62 10.62 0 0 0 0 21.25 a10.62 10.62 0 0 0 0 21.25 a10.62 10.62 0 0 0 0 21.25 a10.62 10.62 0 0 0 0 21.25 a10.62 10.62 0 0 0 0 21.25 a10.62 10.62 0 0 0 0 21.25 a10.62 10.62 0 0 0 0 21.25 a10.62 10.62 0 0 0 0 21.25" fill="none" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<line x1="113" y1="286" x2="310" y2="286" stroke="#1f2937" stroke-width="1.8"/>
<path d="M186 276 L186 296 L204 286Z" fill="#e5e7eb" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<line x1="204" y1="275" x2="204" y2="297" stroke="#1f2937" stroke-width="2.6"/>
<text x="195" y="268" text-anchor="middle" font-weight="700">D₁</text>
<line x1="113" y1="456" x2="310" y2="456" stroke="#1f2937" stroke-width="1.8"/>
<path d="M186 446 L186 466 L204 456Z" fill="#e5e7eb" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<line x1="204" y1="445" x2="204" y2="467" stroke="#1f2937" stroke-width="2.6"/>
<text x="195" y="484" text-anchor="middle" font-weight="700">D₂</text>
<line x1="310" y1="286" x2="310" y2="456" stroke="#1f2937" stroke-width="1.8"/>
<line x1="113" y1="371" x2="195" y2="371" stroke="#1f2937" stroke-width="1.8"/>
<path d="M195 371 L201.7 364.0 L208.3 378.0 L215.0 364.0 L221.7 378.0 L228.3 364.0 L235.0 378.0 L241.7 364.0 L248.3 378.0 L255.0 364.0 L261.7 378.0 L268.3 364.0 L275 371" fill="none" stroke="#1f2937" stroke-width="1.8" stroke-linejoin="round"/>
<line x1="275" y1="371" x2="310" y2="371" stroke="#1f2937" stroke-width="1.8"/>
<circle cx="310" cy="371" r="2.8" fill="#1f2937" stroke="#1f2937" stroke-width="1.2"/>
<text x="122" y="278" font-weight="700">A</text>
<text x="122" y="474" font-weight="700">B</text>
<text x="317" y="376" font-weight="700">X</text>
<text x="164" y="363" text-anchor="middle" font-weight="700">Y</text>
<circle cx="180" cy="371" r="2.8" fill="#1f2937" stroke="#1f2937" stroke-width="1.2"/>
<circle cx="292" cy="371" r="2.2" fill="#6b7280" stroke="#6b7280" stroke-width="1.2"/>
<text x="235" y="357" text-anchor="middle" font-weight="700">R<tspan dy="4" font-size="11">L</tspan></text>
<line x1="268" y1="387" x2="204" y2="387" stroke="#15803d" stroke-width="2" marker-end="url(#g-rc)"/>
<text x="236" y="403" text-anchor="middle" font-weight="700" fill="#15803d">I</text>
<path d="M180 371 V323 H230" fill="none" stroke="#6b7280" stroke-width="1.6" stroke-linejoin="round" stroke-dasharray="4 3"/>
<path d="M240 323 H292 V371" fill="none" stroke="#6b7280" stroke-width="1.6" stroke-linejoin="round" stroke-dasharray="4 3"/>
<line x1="230" y1="312" x2="230" y2="334" stroke="#6b7280" stroke-width="2.6"/>
<line x1="240" y1="312" x2="240" y2="334" stroke="#6b7280" stroke-width="2.6"/>
<text x="248" y="317" fill="#4b5563" font-size="13">C (filter)</text>
<line x1="113" y1="371" x2="113" y2="371" stroke="#1f2937" stroke-width="1.8"/>
<text x="119" y="389" font-size="13">centre</text>
<text x="119" y="404" font-size="13">tap</text>
<line x1="380" y1="328" x2="380" y2="268" stroke="#1f2937" stroke-width="1.5" marker-end="url(#k-rc)"/>
<line x1="376" y1="302" x2="624" y2="302" stroke="#1f2937" stroke-width="1.5" marker-end="url(#k-rc)"/>
<text x="622" y="320" text-anchor="end" font-size="13">t</text>
<text x="380" y="262" font-size="13">input at A</text>
<path d="M380.0 302.0 L382.0 299.0 L384.0 296.0 L386.0 293.2 L388.0 290.4 L390.0 287.9 L392.0 285.6 L394.0 283.5 L396.0 281.7 L398.0 280.3 L400.0 279.2 L402.0 278.4 L404.0 278.0 L406.0 278.0 L408.0 278.4 L410.0 279.2 L412.0 280.3 L414.0 281.7 L416.0 283.5 L418.0 285.6 L420.0 287.9 L422.0 290.4 L424.0 293.2 L426.0 296.0 L428.0 299.0 L430.0 302.0 L432.0 305.0 L434.0 308.0 L436.0 310.8 L438.0 313.6 L440.0 316.1 L442.0 318.4 L444.0 320.5 L446.0 322.3 L448.0 323.7 L450.0 324.8 L452.0 325.6 L454.0 326.0 L456.0 326.0 L458.0 325.6 L460.0 324.8 L462.0 323.7 L464.0 322.3 L466.0 320.5 L468.0 318.4 L470.0 316.1 L472.0 313.6 L474.0 310.8 L476.0 308.0 L478.0 305.0 L480.0 302.0 L482.0 299.0 L484.0 296.0 L486.0 293.2 L488.0 290.4 L490.0 287.9 L492.0 285.6 L494.0 283.5 L496.0 281.7 L498.0 280.3 L500.0 279.2 L502.0 278.4 L504.0 278.0 L506.0 278.0 L508.0 278.4 L510.0 279.2 L512.0 280.3 L514.0 281.7 L516.0 283.5 L518.0 285.6 L520.0 287.9 L522.0 290.4 L524.0 293.2 L526.0 296.0 L528.0 299.0 L530.0 302.0 L532.0 305.0 L534.0 308.0 L536.0 310.8 L538.0 313.6 L540.0 316.1 L542.0 318.4 L544.0 320.5 L546.0 322.3 L548.0 323.7 L550.0 324.8 L552.0 325.6 L554.0 326.0 L556.0 326.0 L558.0 325.6 L560.0 324.8 L562.0 323.7 L564.0 322.3 L566.0 320.5 L568.0 318.4 L570.0 316.1 L572.0 313.6 L574.0 310.8 L576.0 308.0 L578.0 305.0 L580.0 302.0" fill="none" stroke="#2563eb" stroke-width="2.2" stroke-linejoin="round"/>
<line x1="380" y1="414" x2="380" y2="354" stroke="#1f2937" stroke-width="1.5" marker-end="url(#k-rc)"/>
<line x1="376" y1="388" x2="624" y2="388" stroke="#1f2937" stroke-width="1.5" marker-end="url(#k-rc)"/>
<text x="622" y="406" text-anchor="end" font-size="13">t</text>
<text x="380" y="348" font-size="13">input at B</text>
<path d="M380.0 388.0 L382.0 391.0 L384.0 394.0 L386.0 396.8 L388.0 399.6 L390.0 402.1 L392.0 404.4 L394.0 406.5 L396.0 408.3 L398.0 409.7 L400.0 410.8 L402.0 411.6 L404.0 412.0 L406.0 412.0 L408.0 411.6 L410.0 410.8 L412.0 409.7 L414.0 408.3 L416.0 406.5 L418.0 404.4 L420.0 402.1 L422.0 399.6 L424.0 396.8 L426.0 394.0 L428.0 391.0 L430.0 388.0 L432.0 385.0 L434.0 382.0 L436.0 379.2 L438.0 376.4 L440.0 373.9 L442.0 371.6 L444.0 369.5 L446.0 367.7 L448.0 366.3 L450.0 365.2 L452.0 364.4 L454.0 364.0 L456.0 364.0 L458.0 364.4 L460.0 365.2 L462.0 366.3 L464.0 367.7 L466.0 369.5 L468.0 371.6 L470.0 373.9 L472.0 376.4 L474.0 379.2 L476.0 382.0 L478.0 385.0 L480.0 388.0 L482.0 391.0 L484.0 394.0 L486.0 396.8 L488.0 399.6 L490.0 402.1 L492.0 404.4 L494.0 406.5 L496.0 408.3 L498.0 409.7 L500.0 410.8 L502.0 411.6 L504.0 412.0 L506.0 412.0 L508.0 411.6 L510.0 410.8 L512.0 409.7 L514.0 408.3 L516.0 406.5 L518.0 404.4 L520.0 402.1 L522.0 399.6 L524.0 396.8 L526.0 394.0 L528.0 391.0 L530.0 388.0 L532.0 385.0 L534.0 382.0 L536.0 379.2 L538.0 376.4 L540.0 373.9 L542.0 371.6 L544.0 369.5 L546.0 367.7 L548.0 366.3 L550.0 365.2 L552.0 364.4 L554.0 364.0 L556.0 364.0 L558.0 364.4 L560.0 365.2 L562.0 366.3 L564.0 367.7 L566.0 369.5 L568.0 371.6 L570.0 373.9 L572.0 376.4 L574.0 379.2 L576.0 382.0 L578.0 385.0 L580.0 388.0" fill="none" stroke="#b45309" stroke-width="2.2" stroke-linejoin="round"/>
<line x1="380" y1="502" x2="380" y2="452" stroke="#1f2937" stroke-width="1.5" marker-end="url(#k-rc)"/>
<line x1="376" y1="498" x2="624" y2="498" stroke="#1f2937" stroke-width="1.5" marker-end="url(#k-rc)"/>
<text x="622" y="516" text-anchor="end" font-size="13">t</text>
<text x="380" y="446" font-size="13">output across R<tspan dy="3" font-size="10">L</tspan></text>
<path d="M380.0 498.0 L382.0 493.7 L384.0 489.5 L386.0 485.5 L388.0 481.6 L390.0 478.0 L392.0 474.7 L394.0 471.8 L396.0 469.3 L398.0 467.2 L400.0 465.7 L402.0 464.6 L404.0 464.1 L406.0 464.1 L408.0 464.6 L410.0 465.7 L412.0 467.2 L414.0 469.3 L416.0 471.8 L418.0 474.7 L420.0 478.0 L422.0 481.6 L424.0 485.5 L426.0 489.5 L428.0 493.7 L430.0 498.0 L432.0 493.7 L434.0 489.5 L436.0 485.5 L438.0 481.6 L440.0 478.0 L442.0 474.7 L444.0 471.8 L446.0 469.3 L448.0 467.2 L450.0 465.7 L452.0 464.6 L454.0 464.1 L456.0 464.1 L458.0 464.6 L460.0 465.7 L462.0 467.2 L464.0 469.3 L466.0 471.8 L468.0 474.7 L470.0 478.0 L472.0 481.6 L474.0 485.5 L476.0 489.5 L478.0 493.7 L480.0 498.0 L482.0 493.7 L484.0 489.5 L486.0 485.5 L488.0 481.6 L490.0 478.0 L492.0 474.7 L494.0 471.8 L496.0 469.3 L498.0 467.2 L500.0 465.7 L502.0 464.6 L504.0 464.1 L506.0 464.1 L508.0 464.6 L510.0 465.7 L512.0 467.2 L514.0 469.3 L516.0 471.8 L518.0 474.7 L520.0 478.0 L522.0 481.6 L524.0 485.5 L526.0 489.5 L528.0 493.7 L530.0 498.0 L532.0 493.7 L534.0 489.5 L536.0 485.5 L538.0 481.6 L540.0 478.0 L542.0 474.7 L544.0 471.8 L546.0 469.3 L548.0 467.2 L550.0 465.7 L552.0 464.6 L554.0 464.1 L556.0 464.1 L558.0 464.6 L560.0 465.7 L562.0 467.2 L564.0 469.3 L566.0 471.8 L568.0 474.7 L570.0 478.0 L572.0 481.6 L574.0 485.5 L576.0 489.5 L578.0 493.7 L580.0 498.0" fill="none" stroke="#dc2626" stroke-width="2.2" stroke-linejoin="round"/>
<path d="M380.0 498.0 L381.0 495.9 L382.0 493.7 L383.0 491.6 L384.0 489.5 L385.0 487.5 L386.0 485.5 L387.0 483.5 L388.0 481.6 L389.0 479.8 L390.0 478.0 L391.0 476.3 L392.0 474.7 L393.0 473.2 L394.0 471.8 L395.0 470.5 L396.0 469.3 L397.0 468.2 L398.0 467.2 L399.0 466.4 L400.0 465.7 L401.0 465.1 L402.0 464.6 L403.0 464.3 L404.0 464.1 L405.0 464.0 L406.0 464.1 L407.0 464.3 L408.0 464.6 L409.0 464.9 L410.0 465.2 L411.0 465.5 L412.0 465.8 L413.0 466.1 L414.0 466.3 L415.0 466.6 L416.0 466.9 L417.0 467.2 L418.0 467.5 L419.0 467.8 L420.0 468.0 L421.0 468.3 L422.0 468.6 L423.0 468.8 L424.0 469.1 L425.0 469.4 L426.0 469.6 L427.0 469.9 L428.0 470.1 L429.0 470.4 L430.0 470.6 L431.0 470.9 L432.0 471.1 L433.0 471.4 L434.0 471.6 L435.0 471.8 L436.0 472.1 L437.0 472.3 L438.0 472.6 L439.0 472.8 L440.0 473.0 L441.0 473.2 L442.0 473.5 L443.0 473.2 L444.0 471.8 L445.0 470.5 L446.0 469.3 L447.0 468.2 L448.0 467.2 L449.0 466.4 L450.0 465.7 L451.0 465.1 L452.0 464.6 L453.0 464.3 L454.0 464.1 L455.0 464.0 L456.0 464.1 L457.0 464.3 L458.0 464.6 L459.0 464.9 L460.0 465.2 L461.0 465.5 L462.0 465.8 L463.0 466.1 L464.0 466.3 L465.0 466.6 L466.0 466.9 L467.0 467.2 L468.0 467.5 L469.0 467.8 L470.0 468.0 L471.0 468.3 L472.0 468.6 L473.0 468.8 L474.0 469.1 L475.0 469.4 L476.0 469.6 L477.0 469.9 L478.0 470.1 L479.0 470.4 L480.0 470.6 L481.0 470.9 L482.0 471.1 L483.0 471.4 L484.0 471.6 L485.0 471.8 L486.0 472.1 L487.0 472.3 L488.0 472.6 L489.0 472.8 L490.0 473.0 L491.0 473.2 L492.0 473.5 L493.0 473.2 L494.0 471.8 L495.0 470.5 L496.0 469.3 L497.0 468.2 L498.0 467.2 L499.0 466.4 L500.0 465.7 L501.0 465.1 L502.0 464.6 L503.0 464.3 L504.0 464.1 L505.0 464.0 L506.0 464.1 L507.0 464.3 L508.0 464.6 L509.0 464.9 L510.0 465.2 L511.0 465.5 L512.0 465.8 L513.0 466.1 L514.0 466.3 L515.0 466.6 L516.0 466.9 L517.0 467.2 L518.0 467.5 L519.0 467.8 L520.0 468.0 L521.0 468.3 L522.0 468.6 L523.0 468.8 L524.0 469.1 L525.0 469.4 L526.0 469.6 L527.0 469.9 L528.0 470.1 L529.0 470.4 L530.0 470.6 L531.0 470.9 L532.0 471.1 L533.0 471.4 L534.0 471.6 L535.0 471.8 L536.0 472.1 L537.0 472.3 L538.0 472.6 L539.0 472.8 L540.0 473.0 L541.0 473.2 L542.0 473.5 L543.0 473.2 L544.0 471.8 L545.0 470.5 L546.0 469.3 L547.0 468.2 L548.0 467.2 L549.0 466.4 L550.0 465.7 L551.0 465.1 L552.0 464.6 L553.0 464.3 L554.0 464.1 L555.0 464.0 L556.0 464.1 L557.0 464.3 L558.0 464.6 L559.0 464.9 L560.0 465.2 L561.0 465.5 L562.0 465.8 L563.0 466.1 L564.0 466.3 L565.0 466.6 L566.0 466.9 L567.0 467.2 L568.0 467.5 L569.0 467.8 L570.0 468.0 L571.0 468.3 L572.0 468.6 L573.0 468.8 L574.0 469.1 L575.0 469.4 L576.0 469.6 L577.0 469.9 L578.0 470.1 L579.0 470.4 L580.0 470.6" fill="none" stroke="#1f2937" stroke-width="2" stroke-linejoin="round" stroke-dasharray="5 3"/>
<text x="405" y="516" text-anchor="middle" font-size="13">D₁</text>
<text x="455" y="516" text-anchor="middle" font-size="13">D₂</text>
<text x="505" y="516" text-anchor="middle" font-size="13">D₁</text>
<text x="555" y="516" text-anchor="middle" font-size="13">D₂</text>
<line x1="430" y1="278" x2="430" y2="328" stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="430" y1="364" x2="430" y2="414" stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="430" y1="462" x2="430" y2="502" stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="480" y1="278" x2="480" y2="328" stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="480" y1="364" x2="480" y2="414" stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="480" y1="462" x2="480" y2="502" stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="530" y1="278" x2="530" y2="328" stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="530" y1="364" x2="530" y2="414" stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="530" y1="462" x2="530" y2="502" stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="580" y1="278" x2="580" y2="328" stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="580" y1="364" x2="580" y2="414" stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="580" y1="462" x2="580" y2="502" stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 4"/>
<line x1="388" y1="546" x2="424" y2="546" stroke="#dc2626" stroke-width="2.4"/>
<text x="430" y="551" font-size="13">rectified</text>
<line x1="500" y1="546" x2="536" y2="546" stroke="#1f2937" stroke-width="2" stroke-dasharray="5 3"/>
<text x="542" y="551" font-size="13">with filter C</text>
</g>
</svg>
"""),
],
"formulas": [
("Energy gap", "E_g = E_C − E_V", "C 5.4 eV, Si 1.1 eV, Ge 0.7 eV, Sn 0 eV"),
("Conductivity", "σ = 1/ρ", "semiconductors: 10⁵ to 10⁻⁶ S m⁻¹"),
("Intrinsic semiconductor", "nₑ = nₕ = nᵢ", "Si at room temperature: nᵢ = 1.5 × 10¹⁶ m⁻³"),
("Total current", "I = Iₑ + Iₕ", "electron and hole currents add"),
("Doped, in equilibrium", "nₑnₕ = nᵢ²", "nₕ = 2.25 × 10³²/5 × 10²² = 4.5 × 10⁹ m⁻³"),
("n-type", "nₑ ≈ N_D ≫ nₕ", "dopants As, Sb, P; E_D just below E_C"),
("p-type", "nₕ ≈ N_A ≫ nₑ", "dopants In, B, Al; E_A just above E_V"),
("Forward bias", "barrier = V₀ − V", "depletion region narrows; current in mA"),
("Reverse bias", "barrier = V₀ + V", "depletion region widens; current in μA"),
("Threshold voltage", "voltage where current starts to rise fast", "Ge ≈ 0.2 V, Si ≈ 0.7 V"),
("Dynamic resistance", "r_d = ΔV/ΔI", "0.1 V/10 mA = 10 Ω"),
("Rectifier output frequency", "half-wave: f; full-wave: 2f", "50 Hz input ⇒ 50 Hz; 100 Hz"),
],
"worked": [
("Compare the energy band diagrams of metals, insulators and semiconductors. Why is diamond an insulator and tin a conductor, although both belong to group 14? (3 marks)", """
<ol>
<li>Draw the three band diagrams of Fig. 1 and label the valence band, conduction band and E<sub>g</sub>.</li>
<li><b>Metal:</b> conduction band partly filled, or overlapping the valence band; many free electrons. <b>Insulator:</b> E<sub>g</sub> &gt; 3 eV; conduction band empty. <b>Semiconductor:</b> E<sub>g</sub> &lt; 3 eV; a few electrons cross at room temperature.</li>
<li><b>Diamond:</b> E<sub>g</sub> = 5.4 eV. Thermal energy at room temperature cannot lift electrons across this gap, so there are practically no carriers.</li>
<li><b>Tin:</b> E<sub>g</sub> = 0. The bands overlap, so electrons are always available for conduction.</li>
</ol>
<p class="ans">The size of the gap decides how many carriers exist at room temperature, and so decides the conductivity.</p>
"""),
("Pure silicon has 5 × 10²⁸ atoms m⁻³ and nᵢ = 1.5 × 10¹⁶ m⁻³. It is doped with boron, one boron atom for every 10⁷ silicon atoms. (a) What type of semiconductor is formed? (b) Find the hole and electron concentrations. (c) Is the crystal charged? (3 marks)", """
<ol>
<li>(a) Boron is <b>trivalent</b>, so each atom creates a hole: <b>p-type</b>.</li>
<li>(b) N<sub>A</sub> = (5 × 10²⁸)/10⁷ = 5 × 10²¹ m⁻³. This is much larger than n<sub>i</sub>, so n<sub>h</sub> ≈ N<sub>A</sub> = <b>5 × 10²¹ m⁻³</b>.</li>
<li>n<sub>e</sub> = n<sub>i</sub>²/n<sub>h</sub> = (1.5 × 10¹⁶)²/(5 × 10²¹) = (2.25 × 10³²)/(5 × 10²¹) = <b>4.5 × 10¹⁰ m⁻³</b>.</li>
<li>(c) <b>No.</b> The silicon and boron atoms were neutral. The charge of the holes is balanced by the fixed negative boron ions.</li>
</ol>
<p class="ans">p-type; n<sub>h</sub> = 5 × 10²¹ m⁻³, n<sub>e</sub> = 4.5 × 10¹⁰ m⁻³; electrically neutral. Doping has pushed the electron concentration below n<sub>i</sub>.</p>
"""),
("Name the two processes that take place when a p-n junction forms. Explain how the depletion region and the barrier potential arise. (3 marks)", """
<ol>
<li><b>Diffusion and drift.</b> <i>(1 mark)</i></li>
<li>Because of the concentration difference, holes diffuse from p to n and electrons from n to p. They leave behind fixed negative acceptor ions on the p-side and fixed positive donor ions on the n-side. This thin layer, with hardly any free carriers, is the <b>depletion region</b>. <i>(1 mark)</i></li>
<li>The fixed charges set up a field from n to p, which causes a drift current opposite to the diffusion current. Diffusion goes on until the two are equal and the net current is zero. The n-side is then at a higher potential than the p-side by V₀, the <b>barrier potential</b>, which opposes further diffusion. <i>(1 mark)</i></li>
</ol>
<p class="ans">Draw the top part of Fig. 3 with the answer, showing the ions and the direction of the field.</p>
"""),
("(a) Draw the circuit diagrams used to study the V-I characteristics of a p-n junction diode in forward and reverse bias. (b) Draw the characteristic curve. (c) Explain why the reverse current is almost independent of the voltage, and state what happens at the breakdown voltage. (5 marks)", """
<ol>
<li>(a) Draw Fig. 4(a) and 4(b): diode with a voltmeter across it, a rheostat to vary the voltage, a <b>milliammeter</b> for forward bias and a <b>microammeter</b> with the battery reversed for reverse bias. <i>(2 marks)</i></li>
<li>(b) Draw Fig. 4(c): forward current in mA rising steeply beyond the threshold voltage (about 0.7 V for Si); reverse current in μA, nearly flat up to V<sub>br</sub>. Label both axes and note the different scales. <i>(1 mark)</i></li>
<li>(c) The reverse current is carried by <b>minority carriers</b> drifting across the junction. Even a small voltage sweeps across all that reach it. A larger voltage cannot increase their number, so the current stays constant. <i>(1 mark)</i></li>
<li>At the <b>breakdown voltage</b> V<sub>br</sub> the reverse current increases sharply for a very small increase in voltage. If it is not limited by the external circuit, the diode is destroyed by overheating. <i>(1 mark)</i></li>
</ol>
<p class="ans">The limit on reverse current is the number of minority carriers, not the applied voltage.</p>
"""),
("The forward current of a diode rises from 12 mA to 20 mA when the voltage across it rises from 0.72 V to 0.76 V. In reverse bias the current is 2 μA at 8 V. Find the dynamic resistance in forward bias and the resistance in reverse bias. What does the result show? (2 marks)", """
<ol>
<li>Forward: r = ΔV/ΔI = (0.76 − 0.72)/((20 − 12) × 10⁻³) = 0.04/(8 × 10⁻³) = <b>5 Ω</b>.</li>
<li>Reverse: R = V/I = 8/(2 × 10⁻⁶) = <b>4 × 10⁶ Ω</b>.</li>
</ol>
<p class="ans">5 Ω and 4 × 10⁶ Ω. The diode conducts easily in one direction and hardly at all in the other, so it can be used as a rectifier.</p>
"""),
("Two parallel branches are joined in series with a 10 Ω resistor and an 8 V battery. Branch 1 has diode D₁ in series with 30 Ω; branch 2 has diode D₂ in series with 60 Ω. The diodes are ideal and point in opposite directions, with D₁ forward biased. Find the current drawn from the battery (a) as connected, (b) when the battery is reversed. (3 marks)", """
<ol>
<li>An ideal diode has zero resistance in forward bias and infinite resistance in reverse bias.</li>
<li>(a) D₁ conducts and D₂ does not. Branch 2 carries no current. Total resistance = 10 + 30 = 40 Ω.</li>
<li>I = 8/40 = <b>0.2 A</b>.</li>
<li>(b) Now D₂ conducts and D₁ does not. Total resistance = 10 + 60 = 70 Ω.</li>
<li>I = 8/70 = <b>0.11 A</b>.</li>
</ol>
<p class="ans">(a) 0.2 A; (b) 0.11 A. First decide which diode conducts, then remove the other branch from the circuit.</p>
"""),
("(a) Draw the circuit of a full-wave rectifier using a centre-tap transformer and explain its working. (b) Draw the input and output waveforms. (c) How does a capacitor connected across the load change the output? (5 marks)", """
<ol>
<li>(a) Draw Fig. 5(b) with D₁, D₂, the centre tap Y and the load R<sub>L</sub> between X and Y. <i>(1 mark)</i></li>
<li>When A is positive with respect to Y, B is negative. D₁ is forward biased and conducts; D₂ is reverse biased. Current flows through R<sub>L</sub> from X to Y. <i>(1 mark)</i></li>
<li>In the next half-cycle B is positive. D₂ conducts and D₁ is off. The current through R<sub>L</sub> is again from X to Y, so the output always has the same direction. <i>(1 mark)</i></li>
<li>(b) Draw the sine waves at A and B in opposite phase. Below them draw the output as a hump in <b>every</b> half-cycle, marked D₁, D₂, D₁, D₂. <i>(1 mark)</i></li>
<li>(c) The capacitor charges to the peak voltage, then discharges slowly through R<sub>L</sub> while the rectified voltage falls. It fills the gaps between pulses, so the ripple is reduced and the output stays near the peak value. A large CR<sub>L</sub> gives a steadier output. <i>(1 mark)</i></li>
</ol>
<p class="ans">Both half-cycles of the input give current in the same direction through the load; the capacitor smooths it.</p>
"""),
("The input to a rectifier has a frequency of 50 Hz. What is the output frequency of (a) a half-wave and (b) a full-wave rectifier? Give the reason. (2 marks)", """
<ol>
<li>(a) One output pulse for each input cycle: <b>50 Hz</b>.</li>
<li>(b) Two output pulses for each input cycle, one from each half: <b>100 Hz</b>.</li>
</ol>
<p class="ans">50 Hz and 100 Hz. The frequency of the output is the number of times its pattern repeats in one second.</p>
"""),
],
"mistakes": [
("Calling n-type material negative", "“An n-type semiconductor has a negative charge.”", "It is electrically neutral. The n refers to the majority carriers; their charge is balanced by fixed positive donor ions."),
("Donor and acceptor levels misplaced", "Drawing E_D in the middle of the gap or near the valence band.", "E_D is just below E_C in n-type; E_A is just above E_V in p-type."),
("Adding to both carriers when doping", "“Doping with arsenic increases both electrons and holes.”", "Electrons increase and holes decrease below nᵢ, because nₑnₕ = nᵢ² stays fixed."),
("Field in the wrong direction", "“The field in the depletion region is from p to n.”", "It is from the positive ions on the n-side to the negative ions on the p-side: n to p."),
("Bias and barrier mixed up", "“Forward bias raises the barrier and widens the depletion region.”", "Forward bias: barrier V₀ − V, narrower. Reverse bias: barrier V₀ + V, wider."),
("Same scale on both halves of the V-I graph", "Marking both currents in mA.", "Forward current is in mA; reverse current is in μA. Write the units on both axes."),
("Full-wave output drawn with gaps or reversed humps", "Drawing the second half-cycle as zero or below the axis.", "Draw a positive hump in every half-cycle. Gaps belong to the half-wave rectifier."),
],
"revision": [
"Energy gap: metals ≈ 0, semiconductors < 3 eV, insulators > 3 eV.",
"Gaps to remember: diamond 5.4 eV, silicon 1.1 eV, germanium 0.7 eV, tin 0 eV.",
"Intrinsic semiconductor: nₑ = nₕ = nᵢ; it behaves as an insulator at 0 K.",
"Heating lowers the resistivity of a pure semiconductor because more electron–hole pairs form.",
"n-type: pentavalent dopant (As, Sb, P), electrons are majority carriers, donor level just below E_C.",
"p-type: trivalent dopant (In, B, Al), holes are majority carriers, acceptor level just above E_V.",
"In equilibrium nₑnₕ = nᵢ², and every doped crystal is electrically neutral.",
"Diffusion: holes p → n, electrons n → p. Drift is the opposite. At equilibrium the net current is zero.",
"Depletion region: fixed ions only, about 0.1 μm thick; its field points from n to p.",
"Forward bias: p to positive terminal, barrier V₀ − V, narrow depletion region, current in mA.",
"Reverse bias: n to positive terminal, barrier V₀ + V, wide depletion region, current in μA.",
"Threshold voltage: about 0.2 V for Ge and 0.7 V for Si.",
"Dynamic resistance r_d = ΔV/ΔI: a few ohms forward, millions of ohms reverse.",
"Half-wave rectifier: one diode, output in one half-cycle, output frequency f.",
"Full-wave rectifier: two diodes with a centre tap, output in both half-cycles, output frequency 2f.",
"A large capacitor across the load reduces ripple and keeps the output near the peak voltage.",
],
"practice": [
("cbse-class-12-physics-mock-papers.html", "Class 12 Physics mock papers"),
("virtual-labs/physics/index.html", "Physics virtual labs"),
("formula-board/", "Formula Board revision cards"),
],
}
