"""Class 12 Physics — Chapter 6: Electromagnetic Induction (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "electromagnetic-induction",
"class": "12", "subject": "Physics", "subject_slug": "physics", "number": 6,
"title": "Electromagnetic Induction",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-09",
"unit": "Unit IV · Electromagnetic Induction and Alternating Currents",
"description": "CBSE Class 12 Physics Chapter 6 notes: the experiments of Faraday and Henry, magnetic flux, Faraday's law, Lenz's law and energy conservation, motional emf, energy in a sliding rod, a rotating rod, mutual and self inductance, energy stored in an inductor and the AC generator — with diagrams, derivations, solved numericals and common mistakes.",
"glance": """
<p>Chapter 4 showed that a current makes a magnetic field. This chapter runs the idea the other way: a <b>changing magnetic flux</b> through a circuit produces an emf, and so a current, with no battery anywhere. Faraday's law tells you how big that emf is, and Lenz's law tells you which way it pushes — always against the change that caused it, which is what energy conservation demands. The same idea gives motional emf in a moving rod, the inductance of coils (mutual and self), and the AC generator that supplies our mains. Expect a derivation, a direction question and a numerical from here.</p>
<ul>
  <li>Faraday's law ε = −N dΦ/dt with numericals on changing B, area or orientation.</li>
  <li>Lenz's law: find the direction of the induced current and explain it with energy conservation.</li>
  <li>Motional emf ε = Blv: derivation, the force needed to keep the rod moving, and power.</li>
  <li>Mutual inductance of two long coaxial solenoids and self inductance of a solenoid; energy ½LI².</li>
  <li>AC generator: principle and ε = NBAω sin ωt.</li>
</ul>
""",
"concepts": [
("The experiments of Faraday and Henry", """
<p>Three simple experiments show that a current can be produced without a cell:</p>
<ol>
<li><b>Magnet and coil.</b> A coil is joined to a galvanometer. Pushing the north pole of a bar magnet towards the coil deflects the galvanometer; pulling it away deflects it the <b>opposite</b> way. Holding the magnet still gives <b>no</b> deflection. Moving the magnet faster gives a larger deflection, and moving the coil towards a stationary magnet works just as well. Only the <b>relative motion</b> matters.</li>
<li><b>Coil and coil.</b> Replace the magnet by a second coil carrying a steady current. Moving either coil relative to the other again deflects the galvanometer.</li>
<li><b>Switching.</b> Keep both coils still. The galvanometer kicks for an instant when the key in the second coil's circuit is <b>pressed</b>, and kicks the other way when it is <b>released</b>; while a steady current flows there is no deflection. An iron rod placed inside the coils makes the kick much larger.</li>
</ol>
<p>The common feature: an emf appears in a circuit only while the <b>magnetic field linked with it is changing</b>. The emf is the <b>induced emf</b> and the current it drives is the <b>induced current</b>.</p>
"""),
("Magnetic flux", """
<p>The magnetic flux through a plane area A in a uniform field B is</p>
<p class="eq">Φ<sub>B</sub> = B · A = BA cos θ</p>
<p>where θ is the angle between B and the <b>normal</b> to the area. If B varies over the surface, Φ<sub>B</sub> = Σ B · dA. Flux is a <b>scalar</b>; its SI unit is the <b>weber</b> (1 Wb = 1 T m²). For a coil of N turns, the <b>flux linkage</b> is NΦ<sub>B</sub>.</p>
<p>Flux is largest (BA) when the plane of the loop is perpendicular to B (θ = 0°) and zero when the plane is parallel to B (θ = 90°). So flux can be changed in three ways: change <b>B</b>, change the <b>area</b> A, or change the <b>angle</b> θ (rotate the coil).</p>
"""),
("Faraday's law of induction", """
<p>Faraday's experiments are summed up in one law: <b>the magnitude of the emf induced in a circuit equals the time rate of change of magnetic flux through it.</b></p>
<p class="eq">ε = −dΦ<sub>B</sub>/dt &nbsp;&nbsp;&nbsp; and for N turns &nbsp; ε = −N dΦ<sub>B</sub>/dt</p>
<p>The negative sign gives the direction (Lenz's law, below). For average values, |ε| = N ΔΦ/Δt. If the circuit has resistance R, the induced current is I = ε/R and the <b>charge</b> that flows is</p>
<p class="eq">Δq = I Δt = N ΔΦ/R</p>
<p>which depends only on the total change of flux, not on how fast it happens. A faster change gives a larger current for a shorter time.</p>
"""),
("Lenz's law and conservation of energy", """
<p><b>Lenz's law:</b> the induced emf has a polarity such that the current it drives produces a magnetic flux that <b>opposes the change</b> in flux that produced it.</p>
<p><b>Using it.</b> When the N pole of a magnet approaches a coil, flux into the coil increases. The induced current flows so that the coil's near face becomes a <b>north</b> pole and repels the magnet; seen from the magnet's side, the current is <b>anticlockwise</b>. When the N pole is withdrawn, the near face becomes a <b>south</b> pole and attracts it back; the current is <b>clockwise</b>. In each case the coil resists what is being done to it.</p>
<p><b>Why it must be so.</b> Suppose the induced current helped the change instead. Then a small push on the magnet would increase the current, which would pull the magnet in faster, which would increase the current further — kinetic energy and electrical energy would grow out of nothing. That would break the law of conservation of energy. Because the current opposes the motion, the person moving the magnet must do <b>work</b> against the magnetic force, and that mechanical work is what appears as electrical energy (finally as heat in the coil). Lenz's law is the law of conservation of energy applied to induction.</p>
<p>If the loop is <b>open</b>, an emf is still induced across its ends, but no current flows.</p>
"""),
("Motional emf", """
<p>Consider a straight conductor PQ of length l sliding with velocity v on two parallel rails in a uniform magnetic field B perpendicular to the plane of the rails; the left ends of the rails are joined, so PQ closes a rectangle of width l. Let PQ be at distance x from the closed end.</p>
<p><b>From flux.</b> The flux through the rectangle is Φ = Blx. As the rod moves, x changes at the rate dx/dt = v, so</p>
<p class="eq">ε = −dΦ/dt = −Bl dx/dt &nbsp;⇒&nbsp; |ε| = Blv</p>
<p><b>From the Lorentz force.</b> Each free charge q in the rod moves with velocity v, so it feels a force qvB along the rod. The work done in carrying it from one end to the other is qvBl, and work per unit charge is the emf: ε = Blv. Both routes agree, which shows motional emf is simply the magnetic force on moving charges.</p>
<p>More generally, for a rod of length l moving with v at angle θ to B (rod, v and B mutually perpendicular gives the maximum), ε = Blv sin θ.</p>
<p><b>Rotating rod.</b> A rod of length l rotating with angular speed ω about one end, in a field B perpendicular to the plane of rotation: a small element dr at distance r moves with speed ωr, so dε = Bωr dr. Adding from 0 to l,</p>
<p class="eq">ε = ½ Bωl²</p>
"""),
("Motional emf: energy consideration", """
<p>Let the sliding rod have resistance r and the rest of the circuit negligible resistance (or total resistance R). The induced current is</p>
<p class="eq">I = Blv/R</p>
<p>Because current flows in the rod in a magnetic field, the rod feels a force F = IlB = B²l²v/R directed <b>opposite to v</b> (Lenz again). To keep the rod moving at constant speed, an external agent must push with an equal force. The mechanical power supplied is</p>
<p class="eq">P = Fv = B²l²v²/R</p>
<p>The electrical power dissipated as Joule heat is I²R = (Blv/R)²R = B²l²v²/R — exactly the same. Mechanical energy is converted into electrical energy and then into heat, with nothing gained or lost.</p>
<p>The charge that flows while the flux changes by ΔΦ is Δq = ΔΦ/R, as found from Faraday's law.</p>
"""),
("Inductance", """
<p>The flux through a coil is proportional to the current that produces it, whether that current is in a neighbouring coil or in the coil itself. The constant of proportionality is called the <b>inductance</b>. It depends only on the geometry of the coils and the medium (permeability) around them. SI unit: the <b>henry</b> (1 H = 1 Wb A⁻¹ = 1 V s A⁻¹). Inductance is a scalar.</p>
"""),
("Mutual inductance", """
<p>When the current in one coil changes, the flux it sends through a nearby coil changes and an emf is induced there. For two coils, N₁Φ₁ = M₁₂I₂ and the emf in coil 1 is</p>
<p class="eq">ε₁ = −M₁₂ dI₂/dt</p>
<p><b>Two long coaxial solenoids.</b> Let the inner solenoid S₁ have radius r₁, n₁ turns per unit length and current I₁; the outer solenoid S₂ has radius r₂ and n₂ turns per unit length; both have length l (much larger than r₂). The field of S₁ is B₁ = μ₀n₁I₁ inside S₁ and essentially zero outside it. The flux through each turn of S₂ is therefore B₁ × πr₁² (only the area of the inner solenoid carries field). The total flux linkage with S₂ is</p>
<p class="eq">N₂Φ₂ = (n₂l)(μ₀n₁I₁)(πr₁²) = M₂₁I₁ &nbsp;⇒&nbsp; M₂₁ = μ₀n₁n₂πr₁²l</p>
<p>Repeating the calculation with current in S₂ gives M₁₂ = μ₀n₁n₂πr₁²l as well. So <b>M₁₂ = M₂₁ = M</b>: mutual inductance is the same whichever coil carries the current. If the solenoids are filled with a material of relative permeability μ<sub>r</sub>, M = μ<sub>r</sub>μ₀n₁n₂πr₁²l. M also depends on the separation and relative orientation of the coils.</p>
"""),
("Self inductance", """
<p>A changing current in a coil changes the flux through the coil itself, so an emf is induced in the same coil. For a coil of N turns, NΦ<sub>B</sub> = LI, where L is the <b>self inductance</b>, and</p>
<p class="eq">ε = −L dI/dt</p>
<p>This emf opposes the change in current: it opposes a rising current and tries to keep a falling current going. It is called the <b>back emf</b>. Self inductance plays the role of inertia in electricity — just as mass resists a change in velocity, inductance resists a change in current.</p>
<p><b>Long solenoid.</b> Length l, cross-section area A, n turns per unit length: B = μ₀nI, so NΦ<sub>B</sub> = (nl)(μ₀nI)(A) and</p>
<p class="eq">L = μ₀n²Al &nbsp;(= μ<sub>r</sub>μ₀n²Al with a core)</p>
<p><b>Energy stored.</b> To raise the current from 0 to I, work must be done against the back emf. The power needed is |ε|I = LI dI/dt, so</p>
<p class="eq">W = ∫₀<sup>I</sup> LI dI = ½ LI²</p>
<p>This energy is stored in the magnetic field of the inductor, just as ½CV² is stored in the electric field of a capacitor (and ½mv² in a moving body).</p>
"""),
("AC generator", """
<p>An AC generator turns mechanical energy into electrical energy by rotating a coil in a magnetic field. It has a coil (armature) mounted on a rotor shaft, placed between the poles of a strong magnet; the ends of the coil connect to the external circuit through <b>slip rings</b> and <b>brushes</b>. As the coil turns, the angle between B and its normal changes, so the flux changes and an emf is induced.</p>
<p>If the coil (N turns, area A) turns with constant angular speed ω and its normal is along B at t = 0, then θ = ωt and</p>
<p class="eq">Φ<sub>B</sub> = BA cos ωt &nbsp;⇒&nbsp; ε = −N dΦ<sub>B</sub>/dt = NBAω sin ωt = ε₀ sin ωt</p>
<p>with peak emf <b>ε₀ = NBAω</b>, where ω = 2πν. The emf is zero when the plane of the coil is perpendicular to B (flux maximum) and maximum (ε₀) when the plane is parallel to B (flux zero but changing fastest). Its direction reverses every half rotation, so the output is <b>alternating</b>. Indian mains is 50 Hz. In commercial generators the mechanical energy comes from falling water (hydro-electric), steam from burning coal or other fuels (thermal) or nuclear fuel (nuclear).</p>
"""),
],
"diagrams": [
("magnet-coil", "Faraday's magnet-and-coil experiment with Lenz's law. As the N pole approaches, the coil's near face becomes an N pole and repels it, so the galvanometer deflects; reversing the motion reverses the deflection, and a stationary magnet gives none.", """
<svg viewBox="0 0 600 300" role="img" aria-labelledby="t-mc" xmlns="http://www.w3.org/2000/svg">
<title id="t-mc">Bar magnet moving towards a coil connected to a galvanometer; the coil face nearest the magnet becomes a north pole</title>
<defs>
<marker id="ak-mc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker>
<marker id="ar-mc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker>
</defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- magnet -->
<rect x="50" y="112" width="70" height="40" fill="#2563eb"/>
<rect x="120" y="112" width="70" height="40" fill="#dc2626"/>
<text x="85" y="138" text-anchor="middle" font-weight="700" font-size="16" fill="#fff">S</text>
<text x="155" y="138" text-anchor="middle" font-weight="700" font-size="16" fill="#fff">N</text>
<line x1="80" y1="92" x2="180" y2="92" stroke="#1f2937" stroke-width="2" marker-end="url(#ak-mc)"/>
<text x="130" y="82" text-anchor="middle" font-weight="700">v (towards coil)</text>
<text x="120" y="176" text-anchor="middle">bar magnet</text>
<!-- coil -->
<g fill="none" stroke="#b45309" stroke-width="2.6">
<ellipse cx="300" cy="132" rx="11" ry="48"/><ellipse cx="322" cy="132" rx="11" ry="48"/>
<ellipse cx="344" cy="132" rx="11" ry="48"/><ellipse cx="366" cy="132" rx="11" ry="48"/>
<ellipse cx="388" cy="132" rx="11" ry="48"/><ellipse cx="410" cy="132" rx="11" ry="48"/>
</g>
<text x="262" y="40" text-anchor="end" font-weight="700" fill="#dc2626">near face becomes N</text>
<text x="262" y="56" text-anchor="end" fill="#dc2626">(repels the magnet)</text>
<line x1="266" y1="50" x2="290" y2="90" stroke="#dc2626" stroke-width="1.2"/>
<text x="440" y="110">coil</text>
<line x1="436" y1="106" x2="422" y2="114" stroke="#1f2937" stroke-width="1.2"/>
<!-- wires -->
<polyline points="300,180 300,250 337,250" fill="none" stroke="#1f2937" stroke-width="2"/>
<polyline points="410,180 410,250 383,250" fill="none" stroke="#1f2937" stroke-width="2"/>
<line x1="300" y1="232" x2="300" y2="204" stroke="#dc2626" stroke-width="2" marker-end="url(#ar-mc)"/>
<text x="292" y="224" text-anchor="end" fill="#dc2626">induced current I</text>
<!-- galvanometer -->
<circle cx="360" cy="250" r="23" fill="#fff" stroke="#1f2937" stroke-width="2"/>
<line x1="360" y1="262" x2="372" y2="238" stroke="#dc2626" stroke-width="2"/>
<text x="360" y="290" text-anchor="middle" font-weight="700">G</text>
<text x="396" y="270">galvanometer deflects</text>
<text x="396" y="286">(only while magnet moves)</text>
</g>
</svg>
"""),
("sliding-rod", "Motional emf. Rod PQ of length l slides with velocity v on rails in a uniform field B into the page. The flux Blx increases, so ε = Blv; the induced current flows from Q to P in the rod, making P the positive end, and the force IlB on the rod opposes v.", """
<svg viewBox="0 0 600 290" role="img" aria-labelledby="t-sr" xmlns="http://www.w3.org/2000/svg">
<title id="t-sr">Conducting rod sliding on parallel rails connected by a resistor in a field into the page, showing length l, distance x, velocity v and induced current</title>
<defs>
<marker id="ak-sr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker>
<marker id="ar-sr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker>
<marker id="ab-sr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker>
</defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- field crosses -->
<g stroke="#94a3b8" stroke-width="1.5">
<path d="M124 114 L134 124 M134 114 L124 124"/><path d="M184 114 L194 124 M194 114 L184 124"/><path d="M244 114 L254 124 M254 114 L244 124"/>
<path d="M124 174 L134 184 M134 174 L124 184"/><path d="M184 174 L194 184 M194 174 L184 184"/><path d="M244 174 L254 184 M254 174 L244 184"/>
<path d="M434 114 L444 124 M444 114 L434 124"/><path d="M494 114 L504 124 M504 114 L494 124"/>
<path d="M434 174 L444 184 M444 174 L434 184"/><path d="M494 174 L504 184 M504 174 L494 184"/>
</g>
<text x="560" y="40" text-anchor="end" font-weight="700" fill="#475569">B ⊗ (into page, uniform)</text>
<!-- rails -->
<line x1="60" y1="80" x2="550" y2="80" stroke="#1f2937" stroke-width="3"/>
<line x1="60" y1="220" x2="550" y2="220" stroke="#1f2937" stroke-width="3"/>
<!-- resistor -->
<polyline points="60,80 60,118 48,124 72,134 48,144 72,154 48,164 72,174 60,180 60,220" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="38" y="155" text-anchor="end" font-weight="700">R</text>
<!-- rod -->
<line x1="360" y1="68" x2="360" y2="232" stroke="#b45309" stroke-width="7"/>
<text x="360" y="60" text-anchor="middle" font-weight="700">P (+)</text>
<text x="372" y="246" font-weight="700">Q</text>
<!-- velocity -->
<line x1="368" y1="150" x2="432" y2="150" stroke="#2563eb" stroke-width="2.4" marker-end="url(#ab-sr)"/>
<text x="440" y="155" font-weight="700" fill="#2563eb">v</text>
<!-- l dimension -->
<line x1="330" y1="84" x2="330" y2="216" stroke="#475569" stroke-width="1.2" marker-start="url(#ak-sr)" marker-end="url(#ak-sr)"/>
<text x="318" y="155" text-anchor="end" font-weight="700" fill="#475569">l</text>
<!-- x dimension -->
<line x1="62" y1="262" x2="358" y2="262" stroke="#475569" stroke-width="1.2" marker-start="url(#ak-sr)" marker-end="url(#ak-sr)"/>
<text x="210" y="280" text-anchor="middle" font-weight="700" fill="#475569">x</text>
<!-- current -->
<line x1="240" y1="70" x2="170" y2="70" stroke="#dc2626" stroke-width="2.2" marker-end="url(#ar-sr)"/>
<text x="205" y="62" text-anchor="middle" font-weight="700" fill="#dc2626">I</text>
<line x1="170" y1="232" x2="240" y2="232" stroke="#dc2626" stroke-width="2.2" marker-end="url(#ar-sr)"/>
<text x="205" y="249" text-anchor="middle" font-weight="700" fill="#dc2626">I</text>
<line x1="376" y1="206" x2="376" y2="176" stroke="#dc2626" stroke-width="2.2" marker-end="url(#ar-sr)"/>
<text x="384" y="200" fill="#dc2626">I (Q → P)</text>
</g>
</svg>
"""),
("coaxial-solenoids", "Two long coaxial solenoids of common length l. The field B₁ = μ₀n₁I₁ of the inner solenoid exists only inside radius r₁, so the flux through each turn of the outer solenoid is B₁πr₁², giving M = μ₀n₁n₂πr₁²l.", """
<svg viewBox="0 0 640 300" role="img" aria-labelledby="t-cs" xmlns="http://www.w3.org/2000/svg">
<title id="t-cs">Side section of an inner solenoid S1 inside an outer solenoid S2, showing the axial field of S1, the radii and the common length</title>
<defs>
<marker id="ak-cs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker>
<marker id="ab-cs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker>
</defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<line x1="110" y1="150" x2="500" y2="150" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="6 4"/>
<text x="505" y="154" fill="#475569">axis</text>
<!-- outer S2 turns -->
<g fill="#fff" stroke="#7c3aed" stroke-width="1.6">
<circle cx="160" cy="70" r="7"/><circle cx="190" cy="70" r="7"/><circle cx="220" cy="70" r="7"/><circle cx="250" cy="70" r="7"/><circle cx="280" cy="70" r="7"/><circle cx="310" cy="70" r="7"/><circle cx="340" cy="70" r="7"/><circle cx="370" cy="70" r="7"/><circle cx="400" cy="70" r="7"/><circle cx="430" cy="70" r="7"/>
<circle cx="160" cy="230" r="7"/><circle cx="190" cy="230" r="7"/><circle cx="220" cy="230" r="7"/><circle cx="250" cy="230" r="7"/><circle cx="280" cy="230" r="7"/><circle cx="310" cy="230" r="7"/><circle cx="340" cy="230" r="7"/><circle cx="370" cy="230" r="7"/><circle cx="400" cy="230" r="7"/><circle cx="430" cy="230" r="7"/>
</g>
<!-- inner S1 turns -->
<g fill="#fff" stroke="#b45309" stroke-width="1.6">
<circle cx="160" cy="110" r="6"/><circle cx="180" cy="110" r="6"/><circle cx="200" cy="110" r="6"/><circle cx="220" cy="110" r="6"/><circle cx="240" cy="110" r="6"/><circle cx="260" cy="110" r="6"/><circle cx="280" cy="110" r="6"/><circle cx="300" cy="110" r="6"/><circle cx="320" cy="110" r="6"/><circle cx="340" cy="110" r="6"/><circle cx="360" cy="110" r="6"/><circle cx="380" cy="110" r="6"/><circle cx="400" cy="110" r="6"/><circle cx="420" cy="110" r="6"/><circle cx="440" cy="110" r="6"/>
<circle cx="160" cy="190" r="6"/><circle cx="180" cy="190" r="6"/><circle cx="200" cy="190" r="6"/><circle cx="220" cy="190" r="6"/><circle cx="240" cy="190" r="6"/><circle cx="260" cy="190" r="6"/><circle cx="280" cy="190" r="6"/><circle cx="300" cy="190" r="6"/><circle cx="320" cy="190" r="6"/><circle cx="340" cy="190" r="6"/><circle cx="360" cy="190" r="6"/><circle cx="380" cy="190" r="6"/><circle cx="400" cy="190" r="6"/><circle cx="420" cy="190" r="6"/><circle cx="440" cy="190" r="6"/>
</g>
<!-- dots and crosses inside turns -->
<g fill="#b45309"><circle cx="160" cy="110" r="1.8"/><circle cx="440" cy="110" r="1.8"/></g>
<g stroke="#b45309" stroke-width="1.4"><path d="M156 186 L164 194 M164 186 L156 194"/><path d="M436 186 L444 194 M444 186 L436 194"/></g>
<!-- field -->
<line x1="220" y1="164" x2="380" y2="164" stroke="#2563eb" stroke-width="2.6" marker-end="url(#ab-cs)"/>
<text x="300" y="140" text-anchor="middle" font-weight="700" fill="#2563eb">B₁ = μ₀n₁I₁</text>
<!-- radii -->
<line x1="470" y1="150" x2="470" y2="114" stroke="#b45309" stroke-width="1.3" marker-end="url(#ak-cs)"/>
<text x="476" y="134" fill="#b45309" font-weight="700">r₁</text>
<line x1="540" y1="150" x2="540" y2="75" stroke="#7c3aed" stroke-width="1.3" marker-end="url(#ak-cs)"/>
<text x="546" y="116" fill="#7c3aed" font-weight="700">r₂</text>
<!-- labels -->
<text x="140" y="66" text-anchor="end" font-weight="700" fill="#7c3aed">S₂ (outer)</text>
<text x="140" y="82" text-anchor="end" fill="#7c3aed">n₂ turns/m</text>
<text x="140" y="106" text-anchor="end" font-weight="700" fill="#b45309">S₁ (inner)</text>
<text x="140" y="122" text-anchor="end" fill="#b45309">n₁ turns/m, I₁</text>
<!-- length -->
<line x1="153" y1="262" x2="447" y2="262" stroke="#475569" stroke-width="1.2" marker-start="url(#ak-cs)" marker-end="url(#ak-cs)"/>
<text x="300" y="282" text-anchor="middle" font-weight="700" fill="#475569">common length l (≫ r₂)</text>
</g>
</svg>
"""),
],
"formulas": [
("Magnetic flux", "Φ<sub>B</sub> = BA cos θ (θ between B and normal); unit Wb = T m²", "B = 0.5 T, A = 0.02 m², θ = 60° ⇒ Φ = 5 × 10⁻³ Wb"),
("Faraday's law", "ε = −N dΦ<sub>B</sub>/dt; average |ε| = NΔΦ/Δt", "200 turns, 50 cm², B: 0.4 T → 0 in 0.05 s ⇒ ε = 8 V"),
("Induced current and charge", "I = ε/R; Δq = NΔΦ/R", "same coil, R = 4 Ω ⇒ I = 2 A, Δq = 0.1 C"),
("Motional emf", "ε = Blv (l, v, B mutually ⊥)", "l = 0.5 m, v = 4 m/s, B = 0.3 T ⇒ ε = 0.6 V"),
("Force and power on sliding rod", "F = B²l²v/R; P = B²l²v²/R = I²R", "above with R = 2 Ω ⇒ F = 0.045 N, P = 0.18 W"),
("Rotating rod", "ε = ½Bωl²", "l = 0.8 m, ω = 50 rad/s, B = 0.5 T ⇒ ε = 8 V"),
("Mutual inductance", "N₂Φ₂ = MI₁; ε₂ = −M dI₁/dt", "M = 0.5 H, ΔI = 4 A in 0.02 s ⇒ ε = 100 V"),
("Coaxial solenoids", "M = μ₀n₁n₂πr₁²l (r₁ = inner radius)", "M₁₂ = M₂₁"),
("Self inductance", "NΦ = LI; ε = −L dI/dt", "unit henry: 1 H = 1 V s A⁻¹"),
("Solenoid inductance", "L = μ₀n²Al = μ₀N²A/l", "500 turns, 0.5 m, r = 2 cm ⇒ L ≈ 0.79 mH"),
("Energy in inductor", "U = ½LI²", "L = 0.79 mH, I = 2 A ⇒ U ≈ 1.6 mJ"),
("AC generator", "ε = NBAω sin ωt; ε₀ = NBAω, ω = 2πν", "100 turns, 0.02 m², 0.5 T, 50 Hz ⇒ ε₀ ≈ 314 V"),
],
"worked": [
("A coil of 200 turns and area 50 cm² is placed with its plane perpendicular to a uniform field of 0.40 T. The field is reduced steadily to zero in 0.050 s. Find (a) the induced emf, (b) the induced current if the coil's resistance is 4.0 Ω, and (c) the charge that flows. (3 marks)", """
<ol>
<li>Initial flux per turn Φ = BA = 0.40 × 50 × 10⁻⁴ = 2.0 × 10⁻³ Wb; final flux = 0, so ΔΦ = 2.0 × 10⁻³ Wb.</li>
<li>(a) |ε| = NΔΦ/Δt = 200 × 2.0 × 10⁻³/0.050 = <b>8.0 V</b>.</li>
<li>(b) I = ε/R = 8.0/4.0 = <b>2.0 A</b>.</li>
<li>(c) Δq = IΔt = 2.0 × 0.050 = <b>0.10 C</b> (check: NΔΦ/R = 200 × 2.0 × 10⁻³/4.0 = 0.10 C).</li>
</ol>
<p class="ans">ε = 8.0 V, I = 2.0 A, Δq = 0.10 C. The charge would be the same even if the field were switched off in a different time.</p>
"""),
("The north pole of a bar magnet is moved towards a closed circular loop lying flat on a table. (a) What is the direction of the induced current as seen from above? (b) What happens if the magnet is held stationary inside the loop? Give reasons. (2 marks)", """
<p>(a) Downward flux through the loop increases. By Lenz's law the induced current must make the upper face a <b>north pole</b> to oppose the approach, i.e. produce an upward field inside the loop. Seen from above, the current is <b>anticlockwise</b>.</p>
<p>(b) With the magnet at rest the flux does not change, so dΦ/dt = 0 and <b>no current</b> is induced, however strong the magnet is.</p>
"""),
("A metal rod of length 0.50 m and negligible resistance slides at a constant 4.0 m s⁻¹ along two parallel rails joined by a 2.0 Ω resistor, in a uniform field of 0.30 T perpendicular to the plane of the rails. Find the induced emf, the current, the force needed to keep the rod moving and the power supplied. Show that it equals the power dissipated. (3 marks)", """
<ol>
<li>ε = Blv = 0.30 × 0.50 × 4.0 = <b>0.60 V</b>.</li>
<li>I = ε/R = 0.60/2.0 = <b>0.30 A</b>.</li>
<li>Magnetic force on rod = IlB = 0.30 × 0.50 × 0.30 = 0.045 N, opposite to v. External force needed = <b>0.045 N</b> along v.</li>
<li>Power supplied P = Fv = 0.045 × 4.0 = <b>0.18 W</b>; power dissipated I²R = (0.30)² × 2.0 = 0.18 W.</li>
</ol>
<p class="ans">ε = 0.60 V, I = 0.30 A, F = 0.045 N, P = 0.18 W = I²R: mechanical work becomes heat, as energy conservation requires.</p>
"""),
("A metal rod 0.80 m long rotates about one end with angular speed 50 rad s⁻¹ in a plane perpendicular to a uniform field of 0.50 T. Find the emf between the centre and the free end. (2 marks)", """
<ol>
<li>An element dr at distance r moves at speed ωr, so its emf is dε = Bωr dr. Integrating from 0 to l: ε = ½Bωl².</li>
<li>ε = ½ × 0.50 × 50 × (0.80)² = <b>8.0 V</b>.</li>
</ol>
"""),
("(a) Define self inductance and derive an expression for the self inductance of a long air-cored solenoid. (b) Show that the energy stored in an inductor carrying current I is ½LI². (c) A solenoid 0.50 m long has 500 turns and radius 2.0 cm. Find its inductance, the energy stored when it carries 2.0 A, and the average emf induced if this current falls to zero in 0.010 s. (5 marks)", """
<p>(a) <b>Self inductance</b> is the flux linkage of a coil per unit current through it (NΦ = LI), or the emf induced per unit rate of change of current in it (ε = −L dI/dt). For a solenoid of length l, area A and n turns per unit length: B = μ₀nI inside; total turns N = nl; NΦ = (nl)(μ₀nI)A, so <b>L = μ₀n²Al</b>.</p>
<p>(b) While the current grows, the back emf |ε| = L dI/dt opposes it. Work done by the source in time dt is dW = |ε|I dt = LI dI. Total work W = ∫₀<sup>I</sup> LI dI = <b>½LI²</b>, stored in the magnetic field.</p>
<p>(c)</p>
<ol>
<li>n = 500/0.50 = 1000 m⁻¹; A = π(0.020)² = 1.257 × 10⁻³ m².</li>
<li>L = μ₀n²Al = 4π × 10⁻⁷ × (1000)² × 1.257 × 10⁻³ × 0.50 = <b>7.9 × 10⁻⁴ H</b> (≈ 0.79 mH).</li>
<li>U = ½LI² = ½ × 7.9 × 10⁻⁴ × (2.0)² = <b>1.6 × 10⁻³ J</b>.</li>
<li>|ε| = L ΔI/Δt = 7.9 × 10⁻⁴ × 2.0/0.010 = <b>0.16 V</b>.</li>
</ol>
<p class="ans">L ≈ 0.79 mH, U ≈ 1.6 mJ, ε ≈ 0.16 V.</p>
"""),
("Two coils have a mutual inductance of 0.50 H. The current in the first coil rises steadily from 0 to 4.0 A in 0.020 s. Find the emf induced in the second coil and the change in flux linkage with it. (2 marks)", """
<ol>
<li>|ε₂| = M ΔI₁/Δt = 0.50 × 4.0/0.020 = <b>100 V</b>.</li>
<li>Change in flux linkage Δ(N₂Φ₂) = MΔI₁ = 0.50 × 4.0 = <b>2.0 Wb</b>.</li>
</ol>
"""),
("Derive an expression for the mutual inductance of two long coaxial solenoids of the same length. Show that M₁₂ = M₂₁. (3 marks)", """
<ol>
<li>Inner solenoid S₁: radius r₁, n₁ turns/m; outer S₂: radius r₂, n₂ turns/m; common length l ≫ r₂.</li>
<li>Current I₁ in S₁ gives B₁ = μ₀n₁I₁ inside S₁ and ≈ 0 outside it. Flux through one turn of S₂ = B₁πr₁².</li>
<li>N₂Φ₂ = (n₂l)(μ₀n₁I₁)(πr₁²) = M₂₁I₁ ⇒ M₂₁ = μ₀n₁n₂πr₁²l.</li>
<li>Current I₂ in S₂ gives B₂ = μ₀n₂I₂, uniform over the cross-section of S₁. N₁Φ₁ = (n₁l)(μ₀n₂I₂)(πr₁²) = M₁₂I₂ ⇒ M₁₂ = μ₀n₁n₂πr₁²l.</li>
</ol>
<p class="ans">M₁₂ = M₂₁ = μ₀n₁n₂πr₁²l.</p>
"""),
("A rectangular coil of 100 turns, each of area 0.020 m², rotates at 50 revolutions per second about an axis perpendicular to a uniform field of 0.50 T. Find the peak emf. At what position of the coil is the emf (i) maximum, (ii) zero? (2 marks)", """
<ol>
<li>ω = 2πν = 2π × 50 = 314 rad s⁻¹.</li>
<li>ε₀ = NBAω = 100 × 0.50 × 0.020 × 314 = <b>≈ 314 V</b>.</li>
</ol>
<p class="ans">(i) Maximum when the plane of the coil is <b>parallel</b> to B (flux zero, changing fastest). (ii) Zero when the plane is <b>perpendicular</b> to B (flux maximum, momentarily not changing).</p>
"""),
],
"mistakes": [
("Angle in flux", "Φ = BA cos θ with θ measured between B and the plane of the coil.", "θ is between B and the normal to the coil. Plane ⊥ B gives the maximum flux BA."),
("Large flux means large emf", "A strong magnet held inside a coil induces a large current.", "Only a change of flux induces an emf; a steady flux, however large, gives ε = 0."),
("Lenz's law stated loosely", "The induced current opposes the flux.", "It opposes the change in flux: when flux decreases, the induced current tries to maintain it."),
("Forgetting N", "ε = ΔΦ/Δt for a coil of many turns.", "For N turns use ε = NΔΦ/Δt (flux linkage)."),
("Area in mutual inductance", "M = μ₀n₁n₂πr₂²l using the outer radius.", "Use the inner radius r₁: the field of S₁ exists only inside S₁."),
("Generator emf position", "The emf is maximum when the flux is maximum.", "The emf is maximum when the flux is zero (plane ∥ B), because the flux changes fastest there."),
("Unit slips", "Leaving area in cm² or turns per unit length as total turns.", "Convert cm² to m² (× 10⁻⁴) and use n = N/l in L = μ₀n²Al."),
],
"revision": [
"An emf is induced only while the magnetic flux linked with a circuit changes; relative motion is what matters.",
"Φ<sub>B</sub> = BA cos θ, θ between B and the normal; unit weber (1 Wb = 1 T m²); flux is a scalar.",
"Faraday: ε = −N dΦ/dt; average |ε| = NΔΦ/Δt.",
"Charge through the circuit Δq = NΔΦ/R — independent of how fast the flux changes.",
"Lenz: the induced current opposes the change in flux that causes it — a consequence of energy conservation.",
"N pole approaching a loop → near face becomes N → current anticlockwise as seen from the magnet.",
"Motional emf ε = Blv; derive from flux (Φ = Blx) or from the Lorentz force qvB.",
"Sliding rod: I = Blv/R, opposing force B²l²v/R, power B²l²v²/R = I²R.",
"Rod rotating about one end: ε = ½Bωl².",
"Unit of inductance: henry, 1 H = 1 Wb A⁻¹ = 1 V s A⁻¹; inductance depends only on geometry and the medium.",
"Coaxial solenoids: M = μ₀n₁n₂πr₁²l, and M₁₂ = M₂₁.",
"Self inductance of a solenoid L = μ₀n²Al; an iron core multiplies it by μ<sub>r</sub>.",
"Back emf ε = −L dI/dt; inductance is electrical inertia.",
"Energy stored in an inductor U = ½LI², held in its magnetic field.",
"AC generator: ε = NBAω sin ωt, peak ε₀ = NBAω; emf is maximum when the coil's plane is parallel to B.",
],
"practice": [
("chapters/em-induction-12.html", "Electromagnetic Induction chapter quiz"),
("cbse-class-12-physics-mock-papers.html", "Class 12 Physics mock papers"),
("virtual-labs/physics/10-electromagnetic-induction.html", "Electromagnetic induction — virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
