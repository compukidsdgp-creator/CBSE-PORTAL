"""Class 12 Physics — Chapter 3: Current Electricity (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "current-electricity",
"class": "12", "subject": "Physics", "subject_slug": "physics", "number": 3,
"title": "Current Electricity",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-09",
"unit": "Unit II · Current Electricity",
"description": "CBSE Class 12 Physics Chapter 3 notes: electric current, Ohm's law, drift velocity, mobility and the origin of resistivity, limitations of Ohm's law, temperature dependence of resistivity, electrical power, emf and internal resistance, cells in series and parallel, Kirchhoff's rules and the Wheatstone bridge — with diagrams, derivations, solved numericals and common mistakes.",
"glance": """
<p>Chapters 1 and 2 dealt with charges at rest. This chapter sets them moving. It explains <b>why</b> a conductor obeys Ohm's law by following the free electrons as they drift through the metal, shows how resistivity depends on the material and on temperature, and then gives you the tools to solve any DC circuit: emf and internal resistance, combinations of cells, <b>Kirchhoff's rules</b> and the <b>Wheatstone bridge</b>. Units I and II together carry 16 marks, and this chapter supplies a derivation, a circuit numerical or both in almost every paper.</p>
<ul>
  <li>Derive <b>v<sub>d</sub> = eEτ/m</b>, <b>I = neAv<sub>d</sub></b> and <b>ρ = m/(ne²τ)</b>; define mobility.</li>
  <li>How resistivity changes with temperature for <b>metals, alloys and semiconductors</b>, with the reason.</li>
  <li><b>Terminal voltage</b> V = ε − Ir, and finding ε and r from two readings.</li>
  <li>Equivalent emf and internal resistance of cells in <b>series and parallel</b>.</li>
  <li><b>Kirchhoff's rules</b> on a two-loop network and the <b>balance condition</b> of the Wheatstone bridge.</li>
</ul>
""",
"concepts": [
("Electric current", """
<p>Electric current is the rate at which net charge flows across a cross-section. If a net charge Δq crosses an area in a small time Δt, the current at that instant is</p>
<p class="eq">I = lim<sub>Δt→0</sub> Δq/Δt &nbsp;&nbsp; (unit ampere; 1 A = 1 C s⁻¹)</p>
<p>The direction of current is the direction in which <b>positive</b> charge would flow; in a metal the electrons actually move the other way. If the current does not change with time it is called a <b>steady current</b>. Current is a scalar: it has a sense along the wire but does not add by the vector law.</p>
"""),
("Electric currents in conductors", """
<p>In a metal each atom gives up one or more outer electrons, which move freely among the fixed positive ions. Without a field these <b>free electrons</b> move in random directions at high thermal speeds, colliding with the ions; their velocities point equally in all directions, so as many cross a section one way as the other and the <b>net current is zero</b>.</p>
<p>When a potential difference is applied, an electric field E is set up inside the conductor. Each electron feels a force −eE and acquires a small extra velocity opposite to E between collisions. This small steady extra velocity carries charge along the wire and produces a current. To keep the current steady, the field must be maintained — that is the job of a cell or battery. (In electrolytes both positive and negative ions carry the current.)</p>
"""),
("Ohm's law, resistance and resistivity", """
<p><b>Ohm's law</b>: the current through a conductor is proportional to the potential difference across it, provided its physical conditions (such as temperature) stay the same:</p>
<p class="eq">V = IR</p>
<p>R is the <b>resistance</b> (unit ohm, Ω). Imagine a slab of length l and area A. Joining two such slabs end to end doubles the length: the same current needs twice the voltage, so R ∝ l. Placing two side by side doubles the area: the same voltage drives twice the current, so R ∝ 1/A. Hence</p>
<p class="eq">R = ρ l / A</p>
<p>The constant ρ is the <b>resistivity</b> (unit Ω m). It depends only on the material and its temperature, not on the shape or size of the sample. Its reciprocal σ = 1/ρ is the <b>conductivity</b> (S m⁻¹).</p>
<p><b>Ohm's law in vector form.</b> Define the <b>current density</b> j = I/A, the current per unit area normal to the flow. Writing V = El and R = ρl/A in V = IR gives El = (I/A)ρl, so E = jρ, or</p>
<p class="eq">j = σE</p>
<p>This form relates quantities at a point inside the conductor and is the one that comes out of the electron model below.</p>
"""),
("Drift of electrons and the origin of resistivity", """
<p>Consider an electron of mass m in a field E. Its acceleration is a = −eE/m. Just after a collision its velocity vᵢ points in a random direction; after a time tᵢ its velocity is</p>
<p class="eq">Vᵢ = vᵢ − eE tᵢ / m</p>
<p>Average this over all N electrons. The random velocities vᵢ average to zero, and the times tᵢ since the last collision average to τ, the <b>relaxation time</b> (mean time between collisions, about 10⁻¹⁴ s in metals). The average velocity is the <b>drift velocity</b>:</p>
<p class="eq">v<sub>d</sub> = −eEτ / m</p>
<p>It is opposite to E for electrons and very small — a fraction of a millimetre per second (Fig. 1).</p>
<p><b>Current in terms of drift velocity.</b> Let n be the number of free electrons per unit volume. In time Δt every electron moves a distance |v<sub>d</sub>|Δt, so all electrons within that length cross the area A. The volume swept is A|v<sub>d</sub>|Δt, so the magnitude of charge crossing is neA|v<sub>d</sub>|Δt, and the current (charge per unit time) is</p>
<p class="eq">I = neA v<sub>d</sub></p>
<p><b>Deducing Ohm's law.</b> Substituting v<sub>d</sub> = eEτ/m gives j = I/A = (ne²τ/m)E. This is j = σE with</p>
<p class="eq">σ = ne²τ / m, &nbsp;&nbsp; ρ = m / (ne²τ)</p>
<p>Because n and τ do not depend on E, the current is proportional to the field — Ohm's law is explained. The resistivity is large when there are few free electrons (small n) or when collisions are frequent (small τ).</p>
<p><b>Why does a bulb light at once if electrons drift so slowly?</b> The field is set up throughout the circuit almost at the speed of light, so electrons everywhere in the wire start drifting together; no electron has to travel from the switch to the bulb.</p>
"""),
("Mobility", """
<p><b>Mobility</b> μ is the magnitude of the drift velocity per unit electric field:</p>
<p class="eq">μ = |v<sub>d</sub>| / E = eτ / m &nbsp;&nbsp; (unit m² V⁻¹ s⁻¹)</p>
<p>It tells you how easily a charge carrier is set drifting. For copper μ is about 4 × 10⁻³ m² V⁻¹ s⁻¹. In terms of mobility, σ = neμ. In semiconductors, electrons and holes have different mobilities.</p>
"""),
("Limitations of Ohm's law", """
<p>Ohm's law holds for many materials but is <b>not a fundamental law</b>. Materials and devices for which V is not simply proportional to I are called <b>non-ohmic</b>. Three kinds of departure occur:</p>
<ol>
  <li><b>V stops being proportional to I</b> — the V–I graph is a curve, not a straight line through the origin (e.g. a filament lamp, whose resistance rises as it heats up).</li>
  <li><b>The relation depends on the sign of V</b> — reversing V with the same magnitude gives a different current (e.g. a p–n junction diode, which conducts easily one way only).</li>
  <li><b>The relation is not unique</b> — more than one value of V gives the same current (e.g. gallium arsenide, whose V–I graph has a region of negative slope).</li>
</ol>
"""),
("Resistivity of various materials", """
<p>Materials are grouped by resistivity:</p>
<ul>
  <li><b>Conductors (metals)</b>: low ρ, about 10⁻⁸ to 10⁻⁶ Ω m (silver, copper, aluminium are the best).</li>
  <li><b>Insulators</b> (glass, rubber, porcelain): very high ρ, up to 10¹⁸ times that of metals or more.</li>
  <li><b>Semiconductors</b> (silicon, germanium): in between, and their resistivity falls as temperature rises. It can also be changed greatly by adding small amounts of suitable impurities, which is what makes them useful in electronic devices.</li>
</ul>
<p>Alloys such as <b>nichrome, manganin and constantan</b> have resistivities much higher than pure metals.</p>
"""),
("Temperature dependence of resistivity", """
<p>Over a limited range of temperature, the resistivity of a metal rises almost linearly:</p>
<p class="eq">ρ<sub>T</sub> = ρ₀ [1 + α (T − T₀)]</p>
<p>ρ₀ is the resistivity at a reference temperature T₀ and α is the <b>temperature coefficient of resistivity</b> (unit K⁻¹ or °C⁻¹). The same relation holds for resistance, R<sub>T</sub> = R₀[1 + α(T − T₀)], since l/A hardly changes. Fig. 5 shows the three typical behaviours:</p>
<ul>
  <li><b>Metals (e.g. copper)</b>: α is positive. At low temperatures the curve bends and ρ approaches a small residual value at absolute zero.</li>
  <li><b>Alloys (nichrome, manganin, constantan)</b>: high ρ but a very small α, so resistance barely changes with temperature. That is why they are used for <b>standard resistors</b> and heating elements.</li>
  <li><b>Semiconductors</b>: α is negative — resistivity falls steeply as temperature rises.</li>
</ul>
<p><b>The reason</b> follows from ρ = m/(ne²τ). In a metal n is fixed, but hotter ions vibrate more, so electrons collide more often: τ falls and ρ rises. In a semiconductor heating frees more charge carriers: n rises so fast that it outweighs the fall in τ, and ρ decreases.</p>
"""),
("Electrical energy and power", """
<p>When a charge Δq moves through a conductor from A to B with potential difference V, its potential energy falls by Δq V. In a steady current the charges do not speed up, so this energy is handed to the ions in collisions and appears as <b>heat</b> (Joule heating). The energy given out per unit time is the <b>power</b>:</p>
<p class="eq">P = VI = I²R = V²/R</p>
<p>The source of this power is the external agent — the cell — that maintains the potential difference.</p>
<p><b>Power transmission.</b> A power station sends power P to a distant consumer through cables of total resistance R<sub>c</sub>. The current is I = P/V, so the power wasted in the cables is</p>
<p class="eq">P<sub>c</sub> = I²R<sub>c</sub> = P²R<sub>c</sub> / V²</p>
<p>For fixed P, the loss falls as 1/V², which is why power is transmitted at very high voltages and stepped down by transformers near homes.</p>
"""),
("Cells, emf and internal resistance", """
<p>A cell has two electrodes in an electrolyte. Chemical action keeps the positive electrode at a higher potential than the negative one. The <b>emf ε</b> is the potential difference between the electrodes when <b>no current</b> is drawn (open circuit). Despite its name it is a potential difference, not a force; it is the work done by the cell per unit charge taken round the circuit.</p>
<p>The electrolyte itself has some resistance, the <b>internal resistance r</b>. When the cell drives a current I through an external resistor R (Fig. 2), the current also flows through r, so</p>
<p class="eq">I = ε / (R + r), &nbsp;&nbsp; V = IR = ε − Ir</p>
<p>V is the <b>terminal voltage</b>. It is less than ε while the cell supplies current, equals ε when I = 0, and the largest current the cell can give (short circuit, R = 0) is I<sub>max</sub> = ε/r. A V–I graph for a cell is a straight line of slope −r with intercept ε. When a cell is being <b>charged</b> (current forced into its positive terminal), V = ε + Ir, which is more than ε.</p>
"""),
("Cells in series and in parallel", """
<p><b>Series.</b> Join two cells (ε₁, r₁) and (ε₂, r₂) with the negative of the first to the positive of the second, carrying current I. Going from the free + terminal A to the free − terminal C: V<sub>AB</sub> = ε₁ − Ir₁ and V<sub>BC</sub> = ε₂ − Ir₂, so V<sub>AC</sub> = (ε₁ + ε₂) − I(r₁ + r₂). Comparing with V = ε<sub>eq</sub> − Ir<sub>eq</sub>:</p>
<p class="eq">ε<sub>eq</sub> = ε₁ + ε₂, &nbsp;&nbsp; r<sub>eq</sub> = r₁ + r₂</p>
<p>If the second cell is connected the other way round (positive to positive), ε<sub>eq</sub> = ε₁ − ε₂ while r<sub>eq</sub> is still r₁ + r₂. For n identical cells in series: nε and nr.</p>
<p><b>Parallel.</b> Join the positive terminals together at B₁ and the negative terminals at B₂. The cells carry I₁ and I₂, with I = I₁ + I₂, and both have the same terminal voltage V = ε₁ − I₁r₁ = ε₂ − I₂r₂. So I₁ = (ε₁ − V)/r₁ and I₂ = (ε₂ − V)/r₂. Adding and rearranging:</p>
<p class="eq">V = (ε₁r₂ + ε₂r₁)/(r₁ + r₂) − I · r₁r₂/(r₁ + r₂)</p>
<p class="eq">ε<sub>eq</sub> = (ε₁r₂ + ε₂r₁)/(r₁ + r₂), &nbsp;&nbsp; 1/r<sub>eq</sub> = 1/r₁ + 1/r₂</p>
<p>A neat way to remember it: ε<sub>eq</sub>/r<sub>eq</sub> = ε₁/r₁ + ε₂/r₂. For n identical cells in parallel: emf ε and internal resistance r/n — the same emf, but a larger current can be drawn.</p>
"""),
("Kirchhoff's rules", """
<p>Circuits with several cells and branches cannot always be reduced to series and parallel pieces. Two rules solve any such network (Fig. 3). First choose a current, with a direction, for every branch; a negative answer simply means the current flows the other way.</p>
<ol>
  <li><b>Junction rule</b>: at any junction, the sum of currents entering equals the sum of currents leaving (ΣI = 0). It follows from <b>conservation of charge</b> — charge does not pile up at a junction in a steady state.</li>
  <li><b>Loop rule</b>: the algebraic sum of the changes in potential around any closed loop is zero (ΣΔV = 0). It follows from <b>conservation of energy</b> — potential is a single-valued function, so returning to the start brings you back to the same potential.</li>
</ol>
<p><b>Sign convention for the loop rule</b> (going round the loop in your chosen sense):</p>
<ul>
  <li>Crossing a resistor <b>in the direction of its current</b>: potential falls, write −IR (against the current: +IR).</li>
  <li>Crossing a cell from its <b>− to + terminal</b>: potential rises, write +ε (from + to −: −ε).</li>
</ul>
<p>Use the junction rule at all but one junction, then write enough independent loop equations to find all the unknown currents.</p>
"""),
("Wheatstone bridge", """
<p>Four resistors R₁ (AB), R₂ (BC), R₃ (AD) and R₄ (DC) form a loop ABCDA (Fig. 4). A cell is connected across A and C, and a galvanometer — a sensitive current detector — across B and D. The bridge is <b>balanced</b> when the galvanometer shows no current, I<sub>g</sub> = 0.</p>
<p><b>Balance condition.</b> With I<sub>g</sub> = 0, the junction rule at B and D shows that R₁ and R₂ carry the same current I₁, and R₃ and R₄ carry the same current I₃. Apply the loop rule:</p>
<ul>
  <li>Loop ABDA: −I₁R₁ + 0 + I₃R₃ = 0 ⇒ I₁R₁ = I₃R₃.</li>
  <li>Loop BCDB: −I₁R₂ + I₃R₄ + 0 = 0 ⇒ I₁R₂ = I₃R₄.</li>
</ul>
<p>Dividing the second equation by the first:</p>
<p class="eq">R₂ / R₁ = R₄ / R₃</p>
<p>In words, B and D are at the same potential, so no current passes through the galvanometer. If three resistances are known, the fourth can be found: an unknown R₄ = R₃ (R₂/R₁). Adjusting a known resistance until the galvanometer reads zero is the <b>null method</b>; it does not depend on the accuracy of the galvanometer's scale. At balance, the cell and the galvanometer can be interchanged without disturbing the balance. (The metre bridge used in the practical class works on this principle.)</p>
"""),
],
"diagrams": [
("drift", "Free electrons in a metal. (a) With no field the random paths give no net displacement. (b) In a field E every free path is pushed slightly opposite to E, so the electrons drift slowly against the field; conventional current is along E.", """
<svg viewBox="0 0 560 330" role="img" aria-labelledby="t-dr" xmlns="http://www.w3.org/2000/svg">
<title id="t-dr">Random motion of a free electron without a field, and drift opposite to the field when a field is applied</title>
<defs>
<marker id="ah-dr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker>
<marker id="ahr-dr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker>
<marker id="ahb-dr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker>
</defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- panel a -->
<rect x="30" y="22" width="500" height="96" rx="6" fill="#f1f5f9" stroke="#94a3b8"/>
<g fill="#cbd5e1"><circle cx="70" cy="45" r="5"/><circle cx="130" cy="45" r="5"/><circle cx="190" cy="45" r="5"/><circle cx="370" cy="45" r="5"/><circle cx="430" cy="45" r="5"/><circle cx="490" cy="45" r="5"/><circle cx="70" cy="95" r="5"/><circle cx="130" cy="95" r="5"/><circle cx="190" cy="95" r="5"/><circle cx="370" cy="95" r="5"/></g>
<polyline points="262,74 300,44 322,100 286,108 242,52 216,96 252,84" fill="none" stroke="#2563eb" stroke-width="2" stroke-linejoin="round"/>
<circle cx="262" cy="74" r="4.5" fill="#16a34a"/><circle cx="252" cy="84" r="4.5" fill="#dc2626"/>
<text x="30" y="138" font-weight="700">(a) No field: random motion, average velocity zero</text>
<text x="340" y="78" font-size="12" fill="#16a34a">● start</text><text x="340" y="94" font-size="12" fill="#dc2626">● end, after many collisions</text>
<!-- panel b -->
<line x1="380" y1="166" x2="500" y2="166" stroke="#1f2937" stroke-width="2.2" marker-end="url(#ah-dr)"/>
<text x="508" y="171" font-weight="700">E</text>
<rect x="30" y="178" width="500" height="96" rx="6" fill="#f1f5f9" stroke="#94a3b8"/>
<g fill="#cbd5e1"><circle cx="70" cy="201" r="5"/><circle cx="130" cy="201" r="5"/><circle cx="190" cy="201" r="5"/><circle cx="250" cy="201" r="5"/><circle cx="310" cy="201" r="5"/><circle cx="370" cy="201" r="5"/><circle cx="430" cy="201" r="5"/><circle cx="490" cy="201" r="5"/><circle cx="70" cy="251" r="5"/><circle cx="130" cy="251" r="5"/><circle cx="190" cy="251" r="5"/><circle cx="250" cy="251" r="5"/><circle cx="310" cy="251" r="5"/><circle cx="370" cy="251" r="5"/><circle cx="430" cy="251" r="5"/><circle cx="490" cy="251" r="5"/></g>
<polyline points="440,226 470,200 432,262 396,214 408,250 350,198 330,248 300,206 286,256 252,214 222,232" fill="none" stroke="#2563eb" stroke-width="2" stroke-linejoin="round"/>
<circle cx="440" cy="226" r="4.5" fill="#16a34a"/><circle cx="222" cy="222" r="4.5" fill="#dc2626"/>
<line x1="436" y1="292" x2="226" y2="292" stroke="#dc2626" stroke-width="2" stroke-dasharray="6 4" marker-end="url(#ahr-dr)"/>
<text x="62" y="297" font-size="12" fill="#dc2626">net drift, v<tspan font-size="9" dy="3">d</tspan><tspan dy="-3"> (opposite to E)</tspan></text>
<line x1="380" y1="314" x2="500" y2="314" stroke="#2563eb" stroke-width="2" marker-end="url(#ahb-dr)"/>
<text x="246" y="319" font-size="12" fill="#2563eb">conventional current I</text>
<text x="30" y="166" font-weight="700">(b) Field applied: slow drift</text>
</g>
</svg>
"""),
("cell-internal-resistance", "A cell of emf ε and internal resistance r driving current through an external resistor R. The terminal voltage V = ε − Ir falls linearly as the current increases; the graph's intercept is ε and its slope is −r.", """
<svg viewBox="0 0 560 290" role="img" aria-labelledby="t-ci" xmlns="http://www.w3.org/2000/svg">
<title id="t-ci">Cell with internal resistance connected to an external resistor, and the graph of terminal voltage against current</title>
<defs><marker id="ah-ci" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker>
<marker id="ax-ci" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- circuit wires -->
<path d="M40 80 L104 80 M114 80 L130 80 M176 80 L250 80 L250 220 L176 220 M114 220 L40 220 L40 80" fill="none" stroke="#1f2937" stroke-width="2"/>
<!-- cell -->
<line x1="104" y1="62" x2="104" y2="98" stroke="#1f2937" stroke-width="2.4"/>
<line x1="114" y1="71" x2="114" y2="89" stroke="#1f2937" stroke-width="5"/>
<!-- internal resistance r (zigzag) -->
<polyline points="130,80 134,72 141,88 148,72 155,88 162,72 169,88 176,80" fill="none" stroke="#1f2937" stroke-width="2"/>
<rect x="86" y="50" width="104" height="60" rx="6" fill="none" stroke="#64748b" stroke-dasharray="5 4"/>
<text x="98" y="58" font-size="12" fill="#dc2626" text-anchor="middle">+</text><text x="120" y="58" font-size="12" fill="#2563eb">−</text>
<text x="109" y="126" text-anchor="middle" font-weight="700">ε</text><text x="153" y="126" text-anchor="middle" font-weight="700">r</text>
<text x="138" y="40" text-anchor="middle" fill="#475569">cell</text>
<circle cx="86" cy="80" r="3.5" fill="#1f2937"/><circle cx="190" cy="80" r="3.5" fill="#1f2937"/>
<text x="62" y="72" font-weight="700">A</text><text x="200" y="72" font-weight="700">B</text>
<!-- external R -->
<polyline points="114,220 119,210 128,230 137,210 146,230 155,210 164,230 171,220 176,220" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="145" y="250" text-anchor="middle" font-weight="700">R</text>
<!-- current arrow -->
<line x1="60" y1="234" x2="96" y2="234" stroke="#dc2626" stroke-width="2" marker-end="url(#ah-ci)"/>
<text x="102" y="239" fill="#dc2626" font-weight="700">I</text>
<text x="40" y="282" font-size="12" fill="#475569">V (across AB) = IR = ε − Ir</text>
<!-- graph -->
<line x1="330" y1="230" x2="540" y2="230" stroke="#1f2937" stroke-width="1.6" marker-end="url(#ax-ci)"/>
<line x1="330" y1="230" x2="330" y2="30" stroke="#1f2937" stroke-width="1.6" marker-end="url(#ax-ci)"/>
<line x1="330" y1="60" x2="500" y2="230" stroke="#2563eb" stroke-width="2.6"/>
<text x="316" y="42" text-anchor="end" font-weight="700">V</text><text x="534" y="250" font-weight="700">I</text>
<text x="320" y="65" text-anchor="end" font-weight="700">ε</text>
<text x="500" y="250" text-anchor="middle">ε/r</text>
<text x="330" y="250" text-anchor="middle">0</text>
<text x="430" y="118" fill="#2563eb">slope = −r</text>
<line x1="330" y1="60" x2="336" y2="60" stroke="#1f2937"/>
<text x="388" y="196" font-size="12" fill="#475569">short circuit</text><text x="388" y="211" font-size="12" fill="#475569">(V = 0)</text>
<line x1="462" y1="207" x2="494" y2="226" stroke="#94a3b8"/>
</g>
</svg>
"""),
("kirchhoff", "Kirchhoff's rules. (a) Junction rule: current in = current out, from conservation of charge. (b) Loop rule: the potential changes round a closed loop add to zero, from conservation of energy.", """
<svg viewBox="0 0 560 290" role="img" aria-labelledby="t-kr" xmlns="http://www.w3.org/2000/svg">
<title id="t-kr">Kirchhoff's junction rule at a junction of four wires and the loop rule for a single loop with a cell and two resistors</title>
<defs><marker id="ah-kr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker>
<marker id="ag-kr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#16a34a"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- junction -->
<g stroke="#1f2937" stroke-width="2"><line x1="40" y1="60" x2="140" y2="130"/><line x1="40" y1="200" x2="140" y2="130"/><line x1="140" y1="130" x2="240" y2="60"/><line x1="140" y1="130" x2="240" y2="200"/></g>
<circle cx="140" cy="130" r="5" fill="#1f2937"/>
<g stroke="#dc2626" stroke-width="2.4"><line x1="66" y1="78" x2="98" y2="101" marker-end="url(#ah-kr)"/><line x1="66" y1="182" x2="98" y2="159" marker-end="url(#ah-kr)"/><line x1="182" y1="101" x2="214" y2="78" marker-end="url(#ah-kr)"/><line x1="182" y1="159" x2="214" y2="182" marker-end="url(#ah-kr)"/></g>
<g fill="#dc2626" font-weight="700"><text x="62" y="108">I₁</text><text x="62" y="164">I₂</text><text x="208" y="108">I₃</text><text x="208" y="164">I₄</text></g>
<text x="135" y="158">P</text>
<text x="140" y="236" text-anchor="middle" font-weight="700">(a) I₁ + I₂ = I₃ + I₄</text>
<text x="140" y="256" text-anchor="middle" font-size="12" fill="#475569">charge is conserved</text>
<!-- loop -->
<path d="M320 60 L392 60 M438 60 L520 60 L520 92 M520 138 L520 200 L428 200 M420 200 L320 200 L320 60" fill="none" stroke="#1f2937" stroke-width="2"/>
<polyline points="392,60 396,52 403,68 410,52 417,68 424,52 431,68 438,60" fill="none" stroke="#1f2937" stroke-width="2"/>
<polyline points="520,92 512,96 528,103 512,110 528,117 512,124 528,131 520,138" fill="none" stroke="#1f2937" stroke-width="2"/>
<line x1="420" y1="182" x2="420" y2="218" stroke="#1f2937" stroke-width="2.4"/><line x1="428" y1="191" x2="428" y2="209" stroke="#1f2937" stroke-width="5"/>
<text x="415" y="236" font-size="12" fill="#dc2626" text-anchor="middle">+</text><text x="433" y="236" font-size="12" fill="#2563eb" text-anchor="middle">−</text>
<text x="424" y="176" text-anchor="middle" font-weight="700">ε</text>
<text x="415" y="44" text-anchor="middle" font-weight="700">R₁</text><text x="538" y="120" font-weight="700">R₂</text>
<!-- current direction: out of + terminal (left) round clockwise -->
<line x1="330" y1="150" x2="330" y2="110" stroke="#dc2626" stroke-width="2.4" marker-end="url(#ah-kr)"/>
<text x="338" y="134" fill="#dc2626" font-weight="700">I</text>
<!-- traversal arrow -->
<path d="M380 140 A40 40 0 1 1 460 140" fill="none" stroke="#16a34a" stroke-width="1.8" marker-end="url(#ag-kr)"/>
<text x="420" y="134" text-anchor="middle" font-size="11" fill="#16a34a">go round</text>
<text x="420" y="256" text-anchor="middle" font-weight="700">(b) +ε − IR₁ − IR₂ = 0</text>
<text x="420" y="276" text-anchor="middle" font-size="12" fill="#475569">along I across R: −IR · cell − to +: +ε</text>
</g>
</svg>
"""),
("wheatstone", "Wheatstone bridge. The cell is across A and C and the galvanometer across B and D. At balance the galvanometer current is zero, B and D are at the same potential, and R₂/R₁ = R₄/R₃.", """
<svg viewBox="0 0 560 360" role="img" aria-labelledby="t-wb" xmlns="http://www.w3.org/2000/svg">
<title id="t-wb">Wheatstone bridge with four resistors, a galvanometer between B and D and a cell between A and C</title>
<defs><marker id="ah-wb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- diamond arms -->
<g stroke="#1f2937" stroke-width="2"><line x1="100" y1="160" x2="250" y2="50"/><line x1="250" y1="50" x2="400" y2="160"/><line x1="100" y1="160" x2="250" y2="270"/><line x1="250" y1="270" x2="400" y2="160"/></g>
<!-- resistor boxes on each arm -->
<g fill="#fff7ed" stroke="#9a3412" stroke-width="2">
<rect x="-22" y="-8" width="44" height="16" transform="translate(175 105) rotate(-36.25)"/>
<rect x="-22" y="-8" width="44" height="16" transform="translate(325 105) rotate(36.25)"/>
<rect x="-22" y="-8" width="44" height="16" transform="translate(175 215) rotate(36.25)"/>
<rect x="-22" y="-8" width="44" height="16" transform="translate(325 215) rotate(-36.25)"/>
</g>
<g font-weight="700"><text x="146" y="92">R₁</text><text x="340" y="92">R₂</text><text x="144" y="244">R₃</text><text x="340" y="244">R₄</text></g>
<!-- galvanometer -->
<line x1="250" y1="50" x2="250" y2="138" stroke="#1f2937" stroke-width="2"/><line x1="250" y1="182" x2="250" y2="270" stroke="#1f2937" stroke-width="2"/>
<circle cx="250" cy="160" r="22" fill="#f8fafc" stroke="#1f2937" stroke-width="2"/>
<text x="250" y="165" text-anchor="middle" font-weight="700">G</text>
<text x="280" y="190" fill="#475569" font-size="12">I<tspan font-size="9" dy="3">g</tspan></text>
<!-- nodes -->
<g fill="#1f2937"><circle cx="100" cy="160" r="4"/><circle cx="250" cy="50" r="4"/><circle cx="400" cy="160" r="4"/><circle cx="250" cy="270" r="4"/></g>
<g font-weight="700"><text x="80" y="156">A</text><text x="244" y="36">B</text><text x="410" y="156">C</text><text x="244" y="292">D</text></g>
<!-- cell branch -->
<path d="M100 160 L50 160 L50 330 L244 330 M254 330 L450 330 L450 160 L400 160" fill="none" stroke="#1f2937" stroke-width="2"/>
<line x1="244" y1="312" x2="244" y2="348" stroke="#1f2937" stroke-width="2.4"/><line x1="254" y1="321" x2="254" y2="339" stroke="#1f2937" stroke-width="5"/>
<text x="232" y="318" font-size="12" fill="#dc2626">+</text><text x="262" y="318" font-size="12" fill="#2563eb">−</text>
<text x="290" y="324" font-weight="700">ε</text>
<!-- current labels -->
<line x1="132" y1="122" x2="152" y2="107" stroke="#dc2626" stroke-width="2" marker-end="url(#ah-wb)"/>
<text x="110" y="122" fill="#dc2626" font-weight="700">I₁</text>
<line x1="132" y1="198" x2="152" y2="213" stroke="#dc2626" stroke-width="2" marker-end="url(#ah-wb)"/>
<text x="110" y="208" fill="#dc2626" font-weight="700">I₃</text>
<!-- balance condition -->
<text x="472" y="70" font-weight="700">Balance:</text>
<text x="472" y="90">I<tspan font-size="9" dy="3">g</tspan><tspan dy="-3"> = 0</tspan></text>
<text x="472" y="112">R₂/R₁ =</text>
<text x="472" y="130">R₄/R₃</text>
</g>
</svg>
"""),
("resistivity-temperature", "How resistivity changes with temperature (sketches, not to the same scale). Copper rises almost linearly; nichrome is high but nearly constant; a semiconductor's resistivity falls steeply.", """
<svg viewBox="0 0 600 250" role="img" aria-labelledby="t-rt" xmlns="http://www.w3.org/2000/svg">
<title id="t-rt">Graphs of resistivity against temperature for copper, nichrome and a typical semiconductor</title>
<defs><marker id="ax-rt" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<g stroke="#1f2937" stroke-width="1.6" marker-end="url(#ax-rt)">
<line x1="40" y1="190" x2="185" y2="190"/><line x1="40" y1="190" x2="40" y2="30"/>
<line x1="235" y1="190" x2="380" y2="190"/><line x1="235" y1="190" x2="235" y2="30"/>
<line x1="430" y1="190" x2="575" y2="190"/><line x1="430" y1="190" x2="430" y2="30"/>
</g>
<g font-weight="700"><text x="28" y="40" text-anchor="end">ρ</text><text x="223" y="40" text-anchor="end">ρ</text><text x="418" y="40" text-anchor="end">ρ</text>
<text x="176" y="208">T</text><text x="371" y="208">T</text><text x="566" y="208">T</text></g>
<!-- copper: residual then rising nearly linear -->
<path d="M42 182 C60 182 70 178 82 166 L170 66" fill="none" stroke="#b45309" stroke-width="2.6"/>
<!-- nichrome: high, slight rise -->
<path d="M237 82 L370 72" fill="none" stroke="#7c3aed" stroke-width="2.6"/>
<!-- semiconductor: falling -->
<path d="M444 42 C462 120 492 165 565 178" fill="none" stroke="#0f766e" stroke-width="2.6"/>
<text x="112" y="232" text-anchor="middle" font-weight="700">(a) Copper (metal)</text>
<text x="307" y="232" text-anchor="middle" font-weight="700">(b) Nichrome (alloy)</text>
<text x="502" y="232" text-anchor="middle" font-weight="700">(c) Semiconductor</text>
<text x="70" y="100" font-size="12" fill="#b45309">α &gt; 0</text>
<text x="265" y="120" font-size="12" fill="#7c3aed">high ρ, α very small</text>
<text x="490" y="110" font-size="12" fill="#0f766e">α &lt; 0</text>
</g>
</svg>
"""),
],
"formulas": [
("Current", "I = dq/dt; 1 A = 1 C s⁻¹", "3 C in 2 s ⇒ I = 1.5 A"),
("Ohm's law", "V = IR (physical conditions fixed)", "2 A through 6 Ω ⇒ V = 12 V"),
("Resistance", "R = ρl/A", "copper, l = 10 m, A = 1 mm² ⇒ R = 0.17 Ω"),
("Current density", "j = I/A; j = σE (vector form of Ohm's law)", "2 A over 1 mm² ⇒ j = 2 × 10⁶ A m⁻²"),
("Drift velocity", "v<sub>d</sub> = eEτ/m (opposite to E for electrons)", "typically ~10⁻⁴ m s⁻¹"),
("Current and drift", "I = neAv<sub>d</sub>", "2 A, 1 mm², n = 8.5 × 10²⁸ m⁻³ ⇒ v<sub>d</sub> = 1.47 × 10⁻⁴ m s⁻¹"),
("Resistivity (electron model)", "ρ = m/(ne²τ); σ = ne²τ/m = neμ", "copper ⇒ τ ≈ 2.5 × 10⁻¹⁴ s"),
("Mobility", "μ = v<sub>d</sub>/E = eτ/m (m² V⁻¹ s⁻¹)", "copper ⇒ μ ≈ 4.3 × 10⁻³ m² V⁻¹ s⁻¹"),
("Temperature dependence", "ρ<sub>T</sub> = ρ₀[1 + α(T − T₀)]; same for R", "20 Ω at 20 °C, α = 3.9 × 10⁻³ °C⁻¹ ⇒ 23.9 Ω at 70 °C"),
("Power", "P = VI = I²R = V²/R", "1000 W heater at 230 V ⇒ R = 52.9 Ω"),
("Transmission loss", "P<sub>c</sub> = P²R<sub>c</sub>/V²", "10 kW, R<sub>c</sub> = 2 Ω: 5000 W lost at 200 V, 50 W at 2000 V"),
("Cell in a circuit", "I = ε/(R + r); V = ε − Ir (discharging), ε + Ir (charging)", "ε = 2 V, r = 1 Ω, R = 4 Ω ⇒ I = 0.4 A, V = 1.6 V"),
("Cells in series", "ε<sub>eq</sub> = ε₁ + ε₂; r<sub>eq</sub> = r₁ + r₂", "two 1.5 V, 0.5 Ω cells ⇒ 3 V, 1 Ω"),
("Cells in parallel", "ε<sub>eq</sub> = (ε₁r₂ + ε₂r₁)/(r₁ + r₂); r<sub>eq</sub> = r₁r₂/(r₁ + r₂)", "6 V, 2 Ω with 3 V, 1 Ω ⇒ 4 V, ⅔ Ω"),
("Kirchhoff's rules", "ΣI = 0 at a junction; ΣΔV = 0 round a loop", "conservation of charge; of energy"),
("Wheatstone bridge", "balanced (I<sub>g</sub> = 0) when R₂/R₁ = R₄/R₃", "10, 15, 20 Ω ⇒ R₄ = 30 Ω"),
],
"worked": [
("Why are alloys such as manganin and constantan used to make standard resistance coils? (1 mark)", """
<p class="ans">They have a <b>high resistivity</b> and a <b>very small temperature coefficient of resistivity</b>, so their resistance hardly changes when the temperature changes.</p>
"""),
("A copper wire of cross-sectional area 1.0 mm² carries a current of 2.0 A. The number density of free electrons in copper is 8.5 × 10²⁸ m⁻³. (a) Find the drift speed of the electrons. (b) If the drift speed is so small, why does a lamp glow almost as soon as it is switched on? (2 marks)", """
<ol>
<li>(a) v<sub>d</sub> = I/(neA) = 2.0/(8.5 × 10²⁸ × 1.6 × 10⁻¹⁹ × 1.0 × 10⁻⁶) = 2.0/(1.36 × 10⁴) = <b>1.47 × 10⁻⁴ m s⁻¹</b> (about 0.15 mm s⁻¹).</li>
<li>(b) The electric field travels through the circuit at nearly the speed of light, so free electrons <b>all along the wire</b>, including those in the filament, start drifting at almost the same instant. No electron needs to travel from the switch to the lamp.</li>
</ol>
"""),
("A copper coil has a resistance of 20.0 Ω at 20 °C. The temperature coefficient of resistance of copper is 3.9 × 10⁻³ °C⁻¹. Find (a) its resistance at 70 °C, (b) the temperature at which its resistance is 25.0 Ω. (2 marks)", """
<ol>
<li>(a) R<sub>T</sub> = R₀[1 + α(T − T₀)] = 20.0[1 + 3.9 × 10⁻³ × 50] = 20.0 × 1.195 = <b>23.9 Ω</b>.</li>
<li>(b) 25.0 = 20.0[1 + 3.9 × 10⁻³ (T − 20)] ⇒ 1.25 − 1 = 3.9 × 10⁻³ (T − 20) ⇒ T − 20 = 0.25/0.0039 = 64.1 ⇒ <b>T ≈ 84 °C</b>.</li>
</ol>
"""),
("When a resistor of 4 Ω is connected across a cell, the terminal voltage is 1.6 V. When the 4 Ω resistor is replaced by a 9 Ω resistor, the terminal voltage becomes 1.8 V. Find the emf and the internal resistance of the cell, and the current it would give if short-circuited. (3 marks)", """
<ol>
<li>Currents: I₁ = V₁/R₁ = 1.6/4 = 0.4 A; I₂ = V₂/R₂ = 1.8/9 = 0.2 A.</li>
<li>V = ε − Ir for each case: ε = 1.6 + 0.4r and ε = 1.8 + 0.2r.</li>
<li>Subtracting: 0.2r = 0.2 ⇒ <b>r = 1 Ω</b>; then ε = 1.6 + 0.4 × 1 = <b>2.0 V</b>.</li>
<li>Short circuit (R = 0): I<sub>max</sub> = ε/r = 2.0/1 = <b>2.0 A</b>.</li>
</ol>
<p class="ans">Check: with 9 Ω, I = 2.0/(9 + 1) = 0.2 A and V = 0.2 × 9 = 1.8 V ✓.</p>
"""),
("Two cells of emf 6 V and 3 V, with internal resistances 2 Ω and 1 Ω, are connected in parallel (positive to positive) across an external resistor of 4/3 Ω. Find the equivalent emf and internal resistance of the combination, the current in the external resistor and the terminal voltage. (2 marks)", """
<ol>
<li>ε<sub>eq</sub> = (ε₁r₂ + ε₂r₁)/(r₁ + r₂) = (6 × 1 + 3 × 2)/(2 + 1) = 12/3 = <b>4 V</b>; r<sub>eq</sub> = r₁r₂/(r₁ + r₂) = 2/3 = <b>0.67 Ω</b>.</li>
<li>I = ε<sub>eq</sub>/(R + r<sub>eq</sub>) = 4/(4/3 + 2/3) = 4/2 = <b>2 A</b>.</li>
<li>Terminal voltage V = IR = 2 × 4/3 = <b>2.67 V</b> (= 4 − 2 × 2/3 ✓).</li>
</ol>
"""),
("Points A (top) and B (bottom) are joined by three branches. Left branch: a 10 V cell, positive terminal towards A, in series with 2 Ω. Middle branch: 2 Ω only. Right branch: a 4 V cell, positive terminal towards A, in series with 4 Ω. The cells have negligible internal resistance. Use Kirchhoff's rules to find the current in each branch. (3 marks)", """
<ol>
<li>Assume I₁ flows up the left branch to A, I₂ flows up the right branch to A, and I₃ flows down the middle branch from A to B.</li>
<li>Junction rule at A: <b>I₁ + I₂ = I₃</b>.</li>
<li>Left loop (up the left branch, down the middle): +10 − 2I₁ − 2I₃ = 0 ⇒ I₁ + I₃ = 5.</li>
<li>Right loop (up the right branch, down the middle): +4 − 4I₂ − 2I₃ = 0 ⇒ 2I₂ + I₃ = 2.</li>
<li>Substitute I₃ = I₁ + I₂: 2I₁ + I₂ = 5 and I₁ + 3I₂ = 2. From the first, I₂ = 5 − 2I₁; then I₁ + 15 − 6I₁ = 2 ⇒ I₁ = 2.6 A, so I₂ = −0.2 A and I₃ = 2.4 A.</li>
</ol>
<p class="ans">Left branch <b>2.6 A</b> (towards A); middle branch <b>2.4 A</b> (A to B); right branch <b>0.2 A</b> — the minus sign means it flows <b>down</b> through the 4 V cell, from its + to its − terminal, so that cell is being charged. Check left loop: 10 − 5.2 − 4.8 = 0 ✓; right loop: 4 + 0.8 − 4.8 = 0 ✓.</p>
"""),
("(a) Define relaxation time and drift velocity. Derive an expression for the drift velocity of free electrons in a conductor in terms of the relaxation time. (b) Hence show that the resistivity of a conductor is ρ = m/(ne²τ), and state how ρ of a metal changes with temperature and why. (c) For copper, ρ = 1.7 × 10⁻⁸ Ω m and n = 8.5 × 10²⁸ m⁻³. Estimate the relaxation time and the mobility of its free electrons. (m = 9.1 × 10⁻³¹ kg, e = 1.6 × 10⁻¹⁹ C) (5 marks)", """
<ol>
<li>(a) <b>Relaxation time τ</b>: the average time between successive collisions of a free electron with the ions. <b>Drift velocity</b>: the average velocity with which free electrons move through a conductor under an applied field.</li>
<li>In a field E an electron has acceleration a = −eE/m. If its velocity just after its last collision was vᵢ, then after time tᵢ it is Vᵢ = vᵢ − eEtᵢ/m.</li>
<li>Average over all electrons: the random velocities vᵢ average to zero and the average of tᵢ is τ. So <b>v<sub>d</sub> = −eEτ/m</b>, i.e. magnitude eEτ/m, opposite to E.</li>
<li>(b) In time Δt, electrons in a length v<sub>d</sub>Δt of a wire of area A cross a section: charge = neAv<sub>d</sub>Δt, so I = neAv<sub>d</sub>.</li>
<li>Substituting v<sub>d</sub>: j = I/A = ne(eEτ/m) = (ne²τ/m)E. Comparing with j = σE = E/ρ gives σ = ne²τ/m and <b>ρ = m/(ne²τ)</b>.</li>
<li>For a metal n is constant, but as temperature rises the ions vibrate with larger amplitude, collisions become more frequent and τ decreases, so <b>ρ increases</b> with temperature.</li>
<li>(c) τ = m/(ne²ρ) = 9.1 × 10⁻³¹/(8.5 × 10²⁸ × (1.6 × 10⁻¹⁹)² × 1.7 × 10⁻⁸) = 9.1 × 10⁻³¹/(3.70 × 10⁻¹⁷) ≈ <b>2.5 × 10⁻¹⁴ s</b>.</li>
<li>μ = eτ/m = 1.6 × 10⁻¹⁹ × 2.46 × 10⁻¹⁴/9.1 × 10⁻³¹ ≈ <b>4.3 × 10⁻³ m² V⁻¹ s⁻¹</b>.</li>
</ol>
"""),
("(a) State Kirchhoff's two rules and the conservation law on which each is based. (b) Using these rules, obtain the condition for balance of a Wheatstone bridge. (c) In a Wheatstone bridge, AB = 10 Ω, BC = 15 Ω and AD = 20 Ω. A 5 V cell of negligible internal resistance is connected across A and C. Find the resistance of arm DC for which the galvanometer shows no deflection, and the current drawn from the cell at balance. (5 marks)", """
<ol>
<li>(a) <b>Junction rule</b>: the sum of currents entering a junction equals the sum leaving it — conservation of <b>charge</b>. <b>Loop rule</b>: the algebraic sum of potential changes round any closed loop is zero — conservation of <b>energy</b>.</li>
<li>(b) Let R₁ = AB, R₂ = BC, R₃ = AD, R₄ = DC, with the cell across AC and the galvanometer across BD (Fig. 4). At balance I<sub>g</sub> = 0, so by the junction rule R₁ and R₂ carry the same current I₁, and R₃ and R₄ carry the same current I₃.</li>
<li>Loop ABDA: −I₁R₁ + I₃R₃ = 0 ⇒ I₁R₁ = I₃R₃ … (1)</li>
<li>Loop BCDB: −I₁R₂ + I₃R₄ = 0 ⇒ I₁R₂ = I₃R₄ … (2)</li>
<li>Dividing (2) by (1): <b>R₂/R₁ = R₄/R₃</b>, the balance condition.</li>
<li>(c) R₄ = R₃ × R₂/R₁ = 20 × 15/10 = <b>30 Ω</b>.</li>
<li>At balance no current passes through BD, so path ABC (10 + 15 = 25 Ω) and path ADC (20 + 30 = 50 Ω) are simply in parallel across 5 V: I<sub>ABC</sub> = 5/25 = 0.2 A, I<sub>ADC</sub> = 5/50 = 0.1 A.</li>
<li>Current from the cell = 0.2 + 0.1 = <b>0.3 A</b>. (Check: equivalent resistance 25 × 50/75 = 16.7 Ω; 5/16.7 = 0.3 A ✓.)</li>
</ol>
"""),
],
"mistakes": [
("Thinking drift speed is the speed of the signal", "“Electrons travel from the switch to the bulb at very high speed.”", "Electrons drift at ~10⁻⁴ m s⁻¹; it is the electric field that is set up almost instantly throughout the circuit."),
("Confusing resistance and resistivity", "“Stretching a wire increases its resistivity.”", "Stretching changes l and A, so R changes; ρ depends only on the material and temperature."),
("Wrong reason for temperature dependence", "“Resistance of a metal increases because more electrons are produced.”", "Metal: n is constant, τ falls (more collisions), so ρ rises. Semiconductor: n rises sharply, so ρ falls."),
("Treating emf as the terminal voltage", "Writing V = ε for a cell that is supplying current.", "V = ε − Ir while discharging (V = ε + Ir while charging); V = ε only when no current flows."),
("Sign errors in the loop rule", "Writing +IR when crossing a resistor in the direction of its current, or +ε when crossing a cell from + to −.", "Along the current through R: −IR. Through a cell from − to +: +ε. Fix the direction of travel first and keep it."),
("Panicking at a negative current", "Re-doing a Kirchhoff problem because one current came out negative.", "A negative value just means the current flows opposite to the direction you assumed; its magnitude is correct."),
("Mixing up parallel-cell formulas", "Writing ε<sub>eq</sub> = ε₁ + ε₂ for cells in parallel.", "Parallel: ε<sub>eq</sub> = (ε₁r₂ + ε₂r₁)/(r₁ + r₂), r<sub>eq</sub> = r₁r₂/(r₁ + r₂). Identical cells: emf stays ε."),
],
"revision": [
"I = dq/dt; direction of current = direction of flow of positive charge; 1 A = 1 C s⁻¹.",
"Ohm's law V = IR holds when physical conditions are constant; R = ρl/A; σ = 1/ρ.",
"Vector form: j = σE, with current density j = I/A.",
"Drift velocity v<sub>d</sub> = eEτ/m, opposite to E for electrons, ~10⁻⁴ m s⁻¹; relaxation time τ ~10⁻¹⁴ s.",
"I = neAv<sub>d</sub>; ρ = m/(ne²τ); σ = ne²τ/m.",
"Mobility μ = v<sub>d</sub>/E = eτ/m, unit m² V⁻¹ s⁻¹; σ = neμ.",
"Non-ohmic: non-linear V–I, depends on sign of V (diode), or non-unique (GaAs).",
"ρ<sub>T</sub> = ρ₀[1 + α(T − T₀)]: metals α &gt; 0 (τ falls); semiconductors α &lt; 0 (n rises).",
"Nichrome, manganin, constantan: high ρ, tiny α — standard resistors and heaters.",
"P = VI = I²R = V²/R; transmission loss P²R<sub>c</sub>/V², so transmit at high voltage.",
"emf = terminal p.d. on open circuit; V = ε − Ir discharging, ε + Ir charging; I<sub>max</sub> = ε/r.",
"V–I graph of a cell: straight line, intercept ε, slope −r.",
"Series cells: ε₁ + ε₂ and r₁ + r₂. Parallel: ε<sub>eq</sub>/r<sub>eq</sub> = ε₁/r₁ + ε₂/r₂, 1/r<sub>eq</sub> = 1/r₁ + 1/r₂.",
"Junction rule (charge conservation); loop rule (energy conservation); −IR along current, +ε from − to +.",
"Wheatstone bridge balanced (I<sub>g</sub> = 0) when R₂/R₁ = R₄/R₃; null method; cell and galvanometer can be interchanged.",
],
"practice": [
("chapters/current-electricity-12.html", "Current Electricity chapter quiz"),
("cbse-class-12-physics-mock-papers.html", "Class 12 Physics mock papers"),
("virtual-labs/physics/01-ohm-s-law.html", "Ohm's law virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
