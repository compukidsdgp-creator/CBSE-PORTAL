"""Class 12 Physics — Chapter 4: Moving Charges and Magnetism (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "moving-charges-and-magnetism",
"class": "12", "subject": "Physics", "subject_slug": "physics", "number": 4,
"title": "Moving Charges and Magnetism",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-09",
"unit": "Unit III · Magnetic Effects of Current and Magnetism",
"description": "CBSE Class 12 Physics Chapter 4 notes: magnetic field and Oersted's experiment, Lorentz force, circular and helical motion of a charge, Biot–Savart law, field on the axis of a circular loop, Ampère's circuital law, the solenoid, force between parallel currents, torque on a current loop, magnetic dipole moment and the moving coil galvanometer — with diagrams, derivations, solved numericals and common mistakes.",
"glance": """
<p>A current does more than heat a wire: it produces a <b>magnetic field</b>, and a magnetic field pushes on moving charges and on currents. This chapter gives both halves of that story. First, how a field acts on a moving charge (the <b>Lorentz force</b>) and on a current-carrying wire. Then, how currents create fields — the <b>Biot–Savart law</b> for a circular loop and <b>Ampère's law</b> for a long wire and a solenoid. It ends with the torque on a current loop, which is the working principle of the <b>moving coil galvanometer</b>. Expect a derivation and a numerical from here in almost every paper.</p>
<ul>
  <li>Derive the field on the axis of a circular loop using the Biot–Savart law; get the field at the centre from it.</li>
  <li>Use Ampère's law to find the field of a long straight wire; know B = μ₀nI for a long solenoid.</li>
  <li>Radius, period and frequency of a charge moving in a uniform field: r = mv/qB, T = 2πm/qB.</li>
  <li>Force between two parallel currents and the definition of the ampere.</li>
  <li>Torque τ = NIAB sin θ on a coil; the galvanometer, its sensitivities and conversion to an ammeter and a voltmeter.</li>
</ul>
""",
"concepts": [
("Magnetic field and Oersted's observation", """
<p>In 1820 Oersted noticed that a compass needle near a wire swung when a current was switched on. Iron filings round a long straight current-carrying wire form <b>concentric circles</b> centred on the wire; the needle's direction reverses when the current reverses, and the effect is stronger for larger currents and weaker further away. Conclusion: <b>moving charges (currents) produce a magnetic field B</b>. B is a vector field and obeys the <b>superposition principle</b>.</p>
<p><b>Convention:</b> ⊙ means a current or field <b>out of</b> the page; ⊗ means <b>into</b> the page.</p>
"""),
("Lorentz force and the definition of B", """
<p>A point charge q moving with velocity v in an electric field E and a magnetic field B experiences the <b>Lorentz force</b></p>
<p class="eq">F = q[E + (v × B)] = F<sub>electric</sub> + F<sub>magnetic</sub></p>
<p>The magnetic part, F = q(v × B), has magnitude <b>qvB sin θ</b> (θ = angle between v and B). Key features:</p>
<ul>
  <li>It is <b>perpendicular to both v and B</b>; a negative charge feels the opposite force.</li>
  <li>It is <b>zero</b> if the charge is at rest or moves along B (θ = 0° or 180°).</li>
  <li>Since F ⊥ v, the magnetic force does <b>no work</b>: it changes the direction of motion, never the speed or kinetic energy.</li>
</ul>
<p><b>Unit:</b> 1 tesla is the field in which 1 C moving at 1 m s⁻¹ perpendicular to B feels 1 N, so 1 T = 1 N A⁻¹ m⁻¹. A smaller unit is the gauss (1 G = 10⁻⁴ T). The Earth's field is about 3.6 × 10⁻⁵ T.</p>
"""),
("Force on a current-carrying conductor", """
<p>A straight rod of length l and cross-section A carries current I in a uniform field B. If n is the number density of free electrons and v<sub>d</sub> their drift velocity, the rod contains nAl electrons, each feeling −e(v<sub>d</sub> × B). The total force is −enAl(v<sub>d</sub> × B). Since the current is I = neAv<sub>d</sub> and its direction is opposite to the electron drift, this becomes</p>
<p class="eq">F = I (l × B), &nbsp;&nbsp; |F| = IlB sin θ</p>
<p>where l points along the current. For a wire of any shape, add dF = I dl × B over its elements. <b>Example:</b> a horizontal wire of mass 200 g and length 1.5 m carrying 2 A floats if IlB = mg, i.e. B = (0.2 × 9.8)/(2 × 1.5) ≈ 0.65 T, horizontal and perpendicular to the wire.</p>
"""),
("Motion of a charge in a uniform magnetic field", """
<p><b>v perpendicular to B.</b> The force qvB is constant in size and always at right angles to v, so it acts as a centripetal force and the charge moves in a <b>circle</b>:</p>
<p class="eq">mv²/r = qvB &nbsp;⇒&nbsp; r = mv / qB</p>
<p>The angular frequency is ω = v/r = qB/m, so</p>
<p class="eq">T = 2πm / qB, &nbsp;&nbsp; ν = qB / 2πm</p>
<p>T and ν do <b>not depend on the speed</b>: a faster particle covers a bigger circle in the same time.</p>
<p><b>v at an angle to B.</b> Resolve v into v<sub>∥</sub> (along B, unchanged) and v<sub>⊥</sub> (circular motion of radius mv<sub>⊥</sub>/qB). Together they give a <b>helix</b> with its axis along B; the distance moved along B per revolution is the <b>pitch</b>:</p>
<p class="eq">p = v<sub>∥</sub> T = 2πm v<sub>∥</sub> / qB</p>
<p><b>Combined electric and magnetic fields.</b> When both fields act, simply add the two parts of the Lorentz force, qE + q(v × B). The electric part can change the speed; the magnetic part only turns the velocity.</p>
"""),
("Biot–Savart law", """
<p>The Biot–Savart law gives the field dB at a point P due to a small element dl of a wire carrying current I. If r is the displacement from the element to P and θ the angle between dl and r:</p>
<p class="eq">dB = (μ₀/4π) · I (dl × r) / r³, &nbsp;&nbsp; |dB| = (μ₀/4π) · I dl sin θ / r²</p>
<p>μ₀ is the <b>permeability of free space</b>: μ₀/4π = 10⁻⁷ T m A⁻¹ (to a very good approximation). dB is perpendicular to the plane containing dl and r, and its direction follows the right-hand screw rule.</p>
<p><b>Compared with Coulomb's law:</b> both are inverse-square and obey superposition, but the source of E is a scalar (charge) and E lies along r, whereas the source of B is a vector (I dl) and dB is perpendicular to r. dB depends on θ and is <b>zero along the line of the element</b>. Also μ₀ε₀ = 1/c².</p>
<p><b>Example:</b> a 1 cm element carrying 10 A along x, P at 0.5 m on the y-axis: dB = 10⁻⁷ × 10 × 0.01/0.25 = 4 × 10⁻⁸ T, along +z.</p>
"""),
("Magnetic field on the axis of a circular current loop", """
<p>Take a loop of radius R carrying a steady current I, lying in the y–z plane with its centre O at the origin. Find B at a point P on the axis, a distance x from O (Fig. 1).</p>
<ol>
  <li>Every element dl of the loop is <b>perpendicular</b> to the line r joining it to P, so sin 90° = 1 and, with r² = x² + R²,<br>dB = (μ₀/4π) · I dl / (x² + R²).</li>
  <li>dB lies in the plane of r and the axis and is perpendicular to r. Resolve it into dBₓ along the axis and dB<sub>⊥</sub> perpendicular to the axis.</li>
  <li>For the element diametrically opposite, dB<sub>⊥</sub> is equal and opposite, so the perpendicular components <b>cancel in pairs</b>. Only the axial components add.</li>
  <li>dBₓ = dB cos θ, where cos θ = R/(x² + R²)<sup>½</sup> (θ is the angle between dB and the axis). So dBₓ = μ₀I R dl / [4π(x² + R²)<sup>3/2</sup>].</li>
  <li>Summing over the loop, ∮dl = 2πR:</li>
</ol>
<p class="eq">B = μ₀ I R² / [2 (x² + R²)<sup>3/2</sup>] &nbsp;(along the axis)</p>
<p><b>At the centre</b> (x = 0): <b>B = μ₀I / 2R</b>. For a coil of N closely wound turns, multiply by N. <b>Far away</b> (x ≫ R): B ≈ μ₀IR²/2x³, falling as 1/x³ like the field of a bar magnet.</p>
<p><b>Direction</b> — right-hand thumb rule: fingers along the current, thumb gives B on the axis. The face from which the lines emerge acts as a north pole.</p>
"""),
("Ampère's circuital law", """
<p>Take any closed curve (an <b>Amperian loop</b>) and divide it into small elements dl. The line integral of B round the loop equals μ₀ times the total current threading the surface bounded by the loop:</p>
<p class="eq">∮ B · dl = μ₀ I<sub>e</sub></p>
<p>I<sub>e</sub> is the <b>enclosed</b> current, its sign fixed by the right-hand rule. Currents outside the loop add nothing to the integral (though they do contribute to B). Like Gauss's law, it is always true but useful only when <b>symmetry</b> gives a loop on which B is constant and along dl.</p>
<p><b>Field of an infinitely long straight wire.</b> By symmetry B has the same size at every point of a circle of radius r centred on the wire and is tangential to it. Taking that circle as the Amperian loop: B(2πr) = μ₀I, so</p>
<p class="eq">B = μ₀ I / 2πr</p>
<p>The lines are concentric circles and B ∝ 1/r. Direction: <b>right-hand rule</b> — thumb along the current, fingers curl along B. <b>Inside a thick wire</b> of radius a with uniform current, a circle of radius r &lt; a encloses Ir²/a², so B = μ₀Ir/2πa²: zero on the axis, rising linearly to the surface.</p>
"""),
("The solenoid (qualitative)", """
<p>A <b>solenoid</b> is a long insulated wire wound in a helix of closely spaced turns; its length is large compared with its radius. Each turn behaves like a circular loop, and the fields of neighbouring turns add up (Fig. 2):</p>
<ul>
  <li><b>Between</b> adjacent turns the fields of the two wires nearly cancel, because the turns are close.</li>
  <li><b>Inside</b>, near the middle, the fields add and the field is <b>strong, uniform and parallel to the axis</b>.</li>
  <li><b>Outside</b>, the field lines spread over a very large region, so the field is very weak and is taken as zero for a long solenoid.</li>
</ul>
<p>Applying Ampère's law to a rectangular loop with one side inside along the axis gives the field inside a long solenoid with n turns per unit length:</p>
<p class="eq">B = μ₀ n I</p>
<p>It is independent of the radius and of position inside (away from the ends); at the ends it is about half. The pattern resembles a bar magnet's, and a soft-iron core inside makes an <b>electromagnet</b>.</p>
"""),
("Force between two parallel currents — the ampere", """
<p>Two long parallel wires a and b, a distance d apart, carry currents I<sub>a</sub> and I<sub>b</sub> in the same direction (Fig. 3). Wire a produces a field B<sub>a</sub> = μ₀I<sub>a</sub>/2πd at every point of wire b, perpendicular to wire b. A length L of wire b therefore feels a force I<sub>b</sub>LB<sub>a</sub>, so the force per unit length is</p>
<p class="eq">f = F/L = μ₀ I<sub>a</sub> I<sub>b</sub> / 2πd</p>
<p>From F = I L × B the force is <b>towards wire a</b>, and wire a feels an equal and opposite force (Newton's third law). So <b>parallel currents attract; antiparallel currents repel</b>.</p>
<p><b>Definition of the ampere</b> (NCERT): the steady current which, in each of two very long, straight, parallel conductors of negligible cross-section placed 1 m apart in vacuum, produces a force of 2 × 10⁻⁷ N per metre of length between them. (Check: μ₀ × 1 × 1/(2π × 1) = 2 × 10⁻⁷ N m⁻¹.)</p>
"""),
("Torque on a current loop", """
<p>Place a rectangular loop ABCD (sides AB = CD = a, BC = DA = b) carrying current I in a uniform field B (Fig. 4).</p>
<p><b>Plane of the loop parallel to B.</b> Sides BC and DA lie along B, so they feel no force. Sides AB and CD are perpendicular to B and feel forces F₁ = F₂ = IaB, equal and opposite, one into and one out of the plane. The <b>net force is zero</b>, but the two forces act along different lines and form a couple. Torque = force × perpendicular distance = IaB × b:</p>
<p class="eq">τ = IabB = IAB &nbsp;(A = ab, the area of the loop)</p>
<p><b>Normal to the loop at angle θ to B.</b> The forces on BC and DA are now equal, opposite and along the same line, so they cancel completely. The forces on AB and CD are still IaB each, but the perpendicular distance between their lines of action is b sin θ. Hence τ = IaB · b sin θ = IAB sin θ. For a coil of N turns:</p>
<p class="eq">τ = NIAB sin θ &nbsp;⇔&nbsp; τ = m × B, &nbsp; with m = NIA</p>
<p>τ is maximum (NIAB) when the plane of the coil is parallel to B (θ = 90°) and zero when it is perpendicular to B. The torque turns m towards B: θ = 0° is <b>stable</b>, θ = 180° <b>unstable</b> equilibrium. The result holds for a plane loop of any shape, and the net force on a closed loop in a uniform field is zero.</p>
"""),
("Current loop as a magnetic dipole", """
<p>The <b>magnetic moment</b> of a plane current loop is a vector</p>
<p class="eq">m = N I A</p>
<p>along the normal by the right-hand thumb rule; unit A m² (= J T⁻¹). With m = IπR², the far-axis field of a loop is B ≈ (μ₀/4π) · 2m/x³ — the same form as an electric dipole's axial field (1/4πε₀) · 2p/x³, and τ = m × B matches τ = p × E. So a <b>current loop behaves as a magnetic dipole</b>, one face north and the other south. Unlike charges, no isolated magnetic pole (monopole) exists.</p>
"""),
("The moving coil galvanometer", """
<p><b>Construction:</b> a rectangular coil of many turns of fine insulated wire, free to turn about a fixed axis, sits between the concave pole pieces of a strong permanent magnet, with a <b>soft-iron cylinder</b> at its centre. A spring supplies the restoring torque and a pointer moves over a scale.</p>
<p><b>Radial field:</b> the concave poles and iron core make the field radial (Fig. 5a), so the coil's plane is always along B (θ = 90°), the deflecting torque is always NIAB and the scale is <b>linear</b>.</p>
<p><b>Theory.</b> At equilibrium the deflecting torque is balanced by the spring's restoring torque kφ (k = torsional constant, φ = deflection):</p>
<p class="eq">kφ = NIAB &nbsp;⇒&nbsp; φ = (NAB/k) I</p>
<p>So φ ∝ I. The <b>current sensitivity</b> is the deflection per unit current, and the <b>voltage sensitivity</b> the deflection per unit voltage (V = IG, G = coil resistance):</p>
<p class="eq">Iₛ = φ/I = NAB/k, &nbsp;&nbsp; Vₛ = φ/V = NAB/(kG)</p>
<p>Doubling N doubles Iₛ but also roughly doubles G, so Vₛ hardly changes. A galvanometer cannot be used directly as an ammeter: it reaches full scale for a tiny current (μA–mA), and its resistance in series would alter the current being measured.</p>
<p><b>Ammeter:</b> a <b>small shunt S in parallel</b> (Fig. 5b). With full-scale current I<sub>g</sub> and range I, the p.d. across G and S is equal: I<sub>g</sub>G = (I − I<sub>g</sub>)S, so</p>
<p class="eq">S = I<sub>g</sub>G / (I − I<sub>g</sub>)</p>
<p>Its resistance GS/(G + S) is very low (ideal ammeter: zero).</p>
<p><b>Voltmeter:</b> a <b>large resistance R in series</b>. For range V: V = I<sub>g</sub>(G + R), so</p>
<p class="eq">R = V/I<sub>g</sub> − G</p>
<p>Its resistance is very high, so it draws little current (ideal voltmeter: infinite).</p>
"""),
],
"diagrams": [
("circular-loop", "Field on the axis of a circular loop. Each element dl gives a field dB perpendicular to r. The components perpendicular to the axis cancel in diametrically opposite pairs; the axial components add, giving B = μ₀IR²/2(x² + R²)³ᐟ² along the axis.", """
<svg viewBox="0 0 580 330" role="img" aria-labelledby="t-cl" xmlns="http://www.w3.org/2000/svg">
<title id="t-cl">Circular current loop with an element at the top and bottom, the line r to an axial point P, and the components of the field at P</title>
<defs>
<marker id="ah-cl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker>
<marker id="ab-cl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker>
<marker id="ak-cl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker>
</defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- axis -->
<line x1="40" y1="165" x2="560" y2="165" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="6 4"/>
<text x="548" y="186" font-weight="700" fill="#475569">x</text>
<!-- loop -->
<ellipse cx="150" cy="165" rx="38" ry="110" fill="none" stroke="#b45309" stroke-width="3"/>
<path d="M112 150 L112 178" stroke="#b45309" stroke-width="3" marker-end="url(#ak-cl)"/>
<text x="84" y="170" font-weight="700" font-size="15" fill="#b45309">I</text>
<!-- radius -->
<line x1="150" y1="165" x2="150" y2="55" stroke="#475569" stroke-width="1.4"/>
<text x="157" y="114" font-weight="700" fill="#475569">R</text>
<circle cx="150" cy="165" r="3.5" fill="#1f2937"/><text x="138" y="186" font-weight="700">O</text>
<!-- elements -->
<circle cx="150" cy="55" r="8" fill="#fff" stroke="#1f2937" stroke-width="1.6"/><circle cx="150" cy="55" r="2.4" fill="#1f2937"/>
<circle cx="150" cy="275" r="8" fill="#fff" stroke="#1f2937" stroke-width="1.6"/><path d="M144.5 269.5 L155.5 280.5 M155.5 269.5 L144.5 280.5" stroke="#1f2937" stroke-width="1.6"/>
<text x="48" y="40">dl (out of page)</text>
<text x="48" y="306">opposite element (into page)</text>
<!-- r lines -->
<line x1="158" y1="58" x2="400" y2="165" stroke="#1f2937" stroke-width="1.4"/>
<line x1="158" y1="272" x2="400" y2="165" stroke="#1f2937" stroke-width="1.2" stroke-dasharray="4 4"/>
<text x="262" y="96" font-weight="700">r = √(x² + R²)</text>
<!-- x dimension -->
<line x1="152" y1="198" x2="398" y2="198" stroke="#475569" stroke-width="1.2" marker-start="url(#ak-cl)" marker-end="url(#ak-cl)"/>
<text x="275" y="216" text-anchor="middle" font-weight="700" fill="#475569">x</text>
<!-- P and dB -->
<circle cx="400" cy="165" r="4" fill="#1f2937"/><text x="384" y="186" font-weight="700">P</text>
<line x1="400" y1="165" x2="434" y2="88" stroke="#dc2626" stroke-width="2.4" marker-end="url(#ah-cl)"/>
<text x="440" y="84" font-weight="700" fill="#dc2626">dB</text>
<line x1="400" y1="165" x2="434" y2="242" stroke="#dc2626" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#ah-cl)"/>
<text x="442" y="258" fill="#dc2626">dB′ (opposite</text><text x="442" y="274" fill="#dc2626">element)</text>
<line x1="400" y1="165" x2="400" y2="96" stroke="#7c3aed" stroke-width="1.6" stroke-dasharray="3 3" marker-end="url(#ab-cl)"/>
<text x="394" y="104" text-anchor="end" fill="#7c3aed">dB⊥</text>
<text x="394" y="119" text-anchor="end" font-size="11" fill="#7c3aed">(cancels)</text>
<!-- net B -->
<line x1="440" y1="165" x2="520" y2="165" stroke="#2563eb" stroke-width="3" marker-end="url(#ab-cl)"/>
<text x="456" y="154" font-weight="700" fill="#2563eb">B (net, along axis)</text>
</g>
</svg>
"""),
("solenoid", "Magnetic field of a long solenoid. Inside, the field is strong, uniform and along the axis (B = μ₀nI); outside it is very weak. The pattern resembles that of a bar magnet, with N and S ends.", """
<svg viewBox="0 0 560 340" role="img" aria-labelledby="t-so" xmlns="http://www.w3.org/2000/svg">
<title id="t-so">Cross-section of a long solenoid showing parallel field lines inside and weak returning field lines outside</title>
<defs>
<marker id="ab-so" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker>
</defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- outer field lines -->
<g fill="none" stroke="#93c5fd" stroke-width="1.6">
<path d="M400 145 C480 140 500 90 280 90 C60 90 80 140 160 145"/>
<path d="M400 162 C500 160 540 50 280 50 C20 50 60 160 160 162"/>
<path d="M400 195 C480 200 500 250 280 250 C60 250 80 200 160 195"/>
<path d="M400 178 C500 180 540 290 280 290 C20 290 60 180 160 178"/>
</g>
<g fill="#93c5fd"><path d="M276 85 L266 90 L276 95z"/><path d="M276 45 L266 50 L276 55z"/><path d="M276 245 L266 250 L276 255z"/><path d="M276 285 L266 290 L276 295z"/></g>
<!-- inner field lines -->
<g stroke="#2563eb" stroke-width="2.2">
<line x1="160" y1="145" x2="400" y2="145"/><line x1="160" y1="162" x2="400" y2="162"/><line x1="160" y1="178" x2="400" y2="178"/><line x1="160" y1="195" x2="400" y2="195"/>
</g>
<g fill="#2563eb"><path d="M286 140 L298 145 L286 150z"/><path d="M286 157 L298 162 L286 167z"/><path d="M286 173 L298 178 L286 183z"/><path d="M286 190 L298 195 L286 200z"/></g>
<!-- turns: top out of page, bottom into page -->
<g stroke="#1f2937" stroke-width="1.5" fill="#fff">
<circle cx="172" cy="130" r="7"/><circle cx="198" cy="130" r="7"/><circle cx="224" cy="130" r="7"/><circle cx="250" cy="130" r="7"/><circle cx="276" cy="130" r="7"/><circle cx="302" cy="130" r="7"/><circle cx="328" cy="130" r="7"/><circle cx="354" cy="130" r="7"/><circle cx="380" cy="130" r="7"/>
<circle cx="172" cy="210" r="7"/><circle cx="198" cy="210" r="7"/><circle cx="224" cy="210" r="7"/><circle cx="250" cy="210" r="7"/><circle cx="276" cy="210" r="7"/><circle cx="302" cy="210" r="7"/><circle cx="328" cy="210" r="7"/><circle cx="354" cy="210" r="7"/><circle cx="380" cy="210" r="7"/>
</g>
<g fill="#1f2937"><circle cx="172" cy="130" r="2.2"/><circle cx="198" cy="130" r="2.2"/><circle cx="224" cy="130" r="2.2"/><circle cx="250" cy="130" r="2.2"/><circle cx="276" cy="130" r="2.2"/><circle cx="302" cy="130" r="2.2"/><circle cx="328" cy="130" r="2.2"/><circle cx="354" cy="130" r="2.2"/><circle cx="380" cy="130" r="2.2"/></g>
<g stroke="#1f2937" stroke-width="1.4">
<path d="M167 205 L177 215 M177 205 L167 215"/><path d="M193 205 L203 215 M203 205 L193 215"/><path d="M219 205 L229 215 M229 205 L219 215"/><path d="M245 205 L255 215 M255 205 L245 215"/><path d="M271 205 L281 215 M281 205 L271 215"/><path d="M297 205 L307 215 M307 205 L297 215"/><path d="M323 205 L333 215 M333 205 L323 215"/><path d="M349 205 L359 215 M359 205 L349 215"/><path d="M375 205 L385 215 M385 205 L375 215"/>
</g>
<!-- labels -->
<text x="506" y="176" font-weight="800" font-size="18" fill="#b91c1c">N</text>
<text x="40" y="176" font-weight="800" font-size="18" fill="#1d4ed8">S</text>
<text x="16" y="24" fill="#475569">weak field outside</text>
<text x="548" y="24" text-anchor="end" fill="#475569">strong uniform field inside</text>
<line x1="470" y1="30" x2="390" y2="150" stroke="#6b7280"/>
<text x="40" y="326">⊙ current out of the page (top)</text>
<text x="300" y="326">⊗ current into the page (bottom)</text>
</g>
</svg>
"""),
("parallel-currents", "Two long parallel wires carrying currents in the same direction. Each wire lies in the field of the other; the forces F = ILB are equal and opposite, so the wires attract with force per unit length μ₀I₁I₂/2πd.", """
<svg viewBox="0 0 560 300" role="img" aria-labelledby="t-pc" xmlns="http://www.w3.org/2000/svg">
<title id="t-pc">Two parallel wires with currents upward, the field of each at the other, and the attractive forces between them</title>
<defs>
<marker id="ak-pc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker>
<marker id="ar-pc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker>
<marker id="ao-pc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#b45309"/></marker>
</defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- wires -->
<line x1="200" y1="250" x2="200" y2="28" stroke="#b45309" stroke-width="4"/>
<line x1="360" y1="250" x2="360" y2="28" stroke="#b45309" stroke-width="4"/>
<line x1="200" y1="62" x2="200" y2="34" stroke="#b45309" stroke-width="2" marker-end="url(#ao-pc)"/>
<line x1="360" y1="62" x2="360" y2="34" stroke="#b45309" stroke-width="2" marker-end="url(#ao-pc)"/>
<text x="210" y="42" font-weight="700" fill="#b45309">I₁</text><text x="370" y="42" font-weight="700" fill="#b45309">I₂</text>
<!-- field of wire 2 at wire 1: out of page (dots) -->
<g stroke="#1f2937" stroke-width="1.4" fill="#fff"><circle cx="180" cy="90" r="7"/><circle cx="180" cy="215" r="7"/></g>
<g fill="#1f2937"><circle cx="180" cy="90" r="2.2"/><circle cx="180" cy="215" r="2.2"/></g>
<text x="20" y="86">B₂ at wire 1</text><text x="20" y="102" font-size="12" fill="#475569">(out of page)</text>
<!-- field of wire 1 at wire 2: into page (crosses) -->
<g stroke="#1f2937" stroke-width="1.4" fill="#fff"><circle cx="380" cy="90" r="7"/><circle cx="380" cy="215" r="7"/></g>
<g stroke="#1f2937" stroke-width="1.4"><path d="M375 85 L385 95 M385 85 L375 95"/><path d="M375 210 L385 220 M385 210 L375 220"/></g>
<text x="398" y="86">B₁ at wire 2</text><text x="398" y="102" font-size="12" fill="#475569">(into page)</text>
<!-- forces -->
<line x1="204" y1="152" x2="262" y2="152" stroke="#dc2626" stroke-width="2.6" marker-end="url(#ar-pc)"/>
<line x1="356" y1="152" x2="298" y2="152" stroke="#dc2626" stroke-width="2.6" marker-end="url(#ar-pc)"/>
<text x="214" y="142" font-weight="700" fill="#dc2626">F₁₂</text><text x="318" y="142" font-weight="700" fill="#dc2626">F₂₁</text>
<text x="20" y="160" font-size="12" fill="#475569">wire 1</text><text x="398" y="160" font-size="12" fill="#475569">wire 2</text>
<!-- separation -->
<line x1="203" y1="268" x2="357" y2="268" stroke="#1f2937" stroke-width="1.2" marker-start="url(#ak-pc)" marker-end="url(#ak-pc)"/>
<text x="280" y="262" text-anchor="middle" font-weight="700">d</text>
<text x="280" y="292" text-anchor="middle" fill="#475569">same direction → attract; opposite directions → repel</text>
</g>
</svg>
"""),
("torque-loop", "Torque on a rectangular current loop in a uniform field. (a) Plane of the loop along B: forces on AB and CD form a couple, τ = IAB. (b) Top view with the normal (m) at angle θ to B: the arm of the couple is b sin θ, so τ = IAB sin θ, turning m towards B.", """
<svg viewBox="0 0 600 330" role="img" aria-labelledby="t-tl" xmlns="http://www.w3.org/2000/svg">
<title id="t-tl">Rectangular loop ABCD in a uniform magnetic field, front view and top view showing the couple and the angle theta</title>
<defs>
<marker id="ab-tl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#93c5fd"/></marker>
<marker id="ar-tl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker>
<marker id="ao-tl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#b45309"/></marker>
<marker id="ag-tl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#16a34a"/></marker>
</defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- panel a: field lines -->
<g stroke="#93c5fd" stroke-width="1.5"><line x1="24" y1="56" x2="282" y2="56" marker-end="url(#ab-tl)"/><line x1="24" y1="270" x2="282" y2="270" marker-end="url(#ab-tl)"/></g>
<text x="266" y="46" font-weight="700" fill="#2563eb">B</text>
<!-- loop -->
<rect x="100" y="95" width="120" height="140" fill="#fef3c7" fill-opacity=".5" stroke="#b45309" stroke-width="3"/>
<line x1="100" y1="150" x2="100" y2="182" stroke="#b45309" stroke-width="2" marker-end="url(#ao-tl)"/>
<line x1="220" y1="182" x2="220" y2="150" stroke="#b45309" stroke-width="2" marker-end="url(#ao-tl)"/>
<line x1="146" y1="235" x2="176" y2="235" stroke="#b45309" stroke-width="2" marker-end="url(#ao-tl)"/>
<line x1="176" y1="95" x2="146" y2="95" stroke="#b45309" stroke-width="2" marker-end="url(#ao-tl)"/>
<text x="88" y="90" font-weight="700">A</text><text x="88" y="252" font-weight="700">B</text><text x="224" y="252" font-weight="700">C</text><text x="224" y="90" font-weight="700">D</text>
<text x="160" y="160" text-anchor="middle" font-weight="700" fill="#b45309">I</text>
<text x="112" y="172" fill="#475569">a</text><text x="156" y="226" fill="#475569">b</text>
<!-- forces on AB (out) and CD (in) -->
<g stroke="#dc2626" stroke-width="1.8" fill="#fff"><circle cx="70" cy="165" r="9"/><circle cx="250" cy="165" r="9"/></g>
<circle cx="70" cy="165" r="2.8" fill="#dc2626"/>
<path d="M243.5 158.5 L256.5 171.5 M256.5 158.5 L243.5 171.5" stroke="#dc2626" stroke-width="1.8"/>
<text x="24" y="146" font-weight="700" fill="#dc2626">F₁ (out)</text><text x="238" y="146" font-weight="700" fill="#dc2626">F₂ (in)</text>
<text x="160" y="120" text-anchor="middle" font-size="12" fill="#475569">F on DA = 0</text>
<text x="160" y="214" text-anchor="middle" font-size="12" fill="#475569">F on BC = 0</text>
<text x="20" y="306" font-weight="700">(a) plane of loop along B</text>
<!-- divider -->
<line x1="300" y1="20" x2="300" y2="300" stroke="#e5e7eb" stroke-width="1.5"/>
<!-- panel b -->
<g stroke="#93c5fd" stroke-width="1.5"><line x1="320" y1="40" x2="586" y2="40" marker-end="url(#ab-tl)"/><line x1="320" y1="285" x2="586" y2="285" marker-end="url(#ab-tl)"/></g>
<text x="572" y="30" font-weight="700" fill="#2563eb">B</text>
<line x1="455" y1="160" x2="560" y2="160" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/>
<!-- loop edge-on: AB (current into page) at left, CD (out of page) at right, matching panel (a) -->
<line x1="390" y1="197.5" x2="520" y2="122.5" stroke="#b45309" stroke-width="4"/>
<g stroke="#1f2937" stroke-width="1.6" fill="#fff"><circle cx="390" cy="197.5" r="8"/><circle cx="520" cy="122.5" r="8"/></g>
<path d="M384.5 192 L395.5 203 M395.5 192 L384.5 203" stroke="#1f2937" stroke-width="1.6"/>
<circle cx="520" cy="122.5" r="2.4" fill="#1f2937"/>
<text x="344" y="202" font-weight="700">AB</text><text x="536" y="127" font-weight="700">CD</text>
<!-- normal m at θ = 60° to B -->
<line x1="455" y1="160" x2="492" y2="224" stroke="#16a34a" stroke-width="2.6" marker-end="url(#ag-tl)"/>
<text x="500" y="240" font-weight="700" fill="#16a34a">m</text>
<path d="M490 160 A35 35 0 0 1 472.5 190.3" fill="none" stroke="#1f2937" stroke-width="1.4"/>
<text x="496" y="186" font-weight="700">θ</text>
<!-- forces: couple -->
<line x1="390" y1="208" x2="390" y2="262" stroke="#dc2626" stroke-width="2.6" marker-end="url(#ar-tl)"/>
<line x1="520" y1="112" x2="520" y2="58" stroke="#dc2626" stroke-width="2.6" marker-end="url(#ar-tl)"/>
<text x="398" y="258" font-weight="700" fill="#dc2626">F</text><text x="528" y="74" font-weight="700" fill="#dc2626">F</text>
<!-- arm between the lines of action -->
<line x1="390" y1="90" x2="390" y2="186" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="390" y1="90" x2="520" y2="90" stroke="#475569" stroke-width="1.2" stroke-dasharray="3 3"/>
<text x="398" y="84" font-size="12" fill="#475569">arm = b sin θ</text>
<text x="320" y="306" font-weight="700">(b) top view: τ = IAB sin θ</text>
</g>
</svg>
"""),
("galvanometer", "Moving coil galvanometer. (a) Concave pole pieces and a soft-iron core make the field radial, so the plane of the coil always lies along B and φ ∝ I. (b) A small shunt S in parallel converts it to an ammeter; a large resistance R in series converts it to a voltmeter.", """
<svg viewBox="0 0 600 330" role="img" aria-labelledby="t-gv" xmlns="http://www.w3.org/2000/svg">
<title id="t-gv">Radial magnetic field between concave pole pieces and a soft iron core, and circuits converting a galvanometer into an ammeter and a voltmeter</title>
<defs>
<marker id="ab-gv" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker>
</defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- poles -->
<path d="M30 100 L97 100 L96.4 115 A70 70 0 0 0 96.4 205 L97 220 L30 220 Z" fill="#b91c1c"/>
<path d="M270 100 L203 100 L203.6 115 A70 70 0 0 1 203.6 205 L203 220 L270 220 Z" fill="#1d4ed8"/>
<text x="50" y="166" font-weight="800" font-size="18" fill="#fff">N</text>
<text x="238" y="166" font-weight="800" font-size="18" fill="#fff">S</text>
<!-- core -->
<circle cx="150" cy="160" r="40" fill="#d1d5db" stroke="#6b7280" stroke-width="1.5"/>
<!-- radial lines left: from pole (r=69) to core (r=41) -->
<g stroke="#2563eb" stroke-width="1.5" marker-end="url(#ab-gv)">
<line x1="90.2" y1="125.5" x2="114.5" y2="139.5"/>
<line x1="83.4" y1="142.1" x2="110.4" y2="149.4"/>
<line x1="81" y1="160" x2="109" y2="160"/>
<line x1="83.4" y1="177.9" x2="110.4" y2="170.6"/>
<line x1="90.2" y1="194.5" x2="114.5" y2="180.5"/>
<!-- right: from core to pole -->
<line x1="185.5" y1="139.5" x2="209.8" y2="125.5"/>
<line x1="189.6" y1="149.4" x2="216.6" y2="142.1"/>
<line x1="191" y1="160" x2="219" y2="160"/>
<line x1="189.6" y1="170.6" x2="216.6" y2="177.9"/>
<line x1="185.5" y1="180.5" x2="209.8" y2="194.5"/>
</g>
<!-- coil sides -->
<g stroke="#1f2937" stroke-width="1.6" fill="#fef3c7"><circle cx="150" cy="105" r="8"/><circle cx="150" cy="215" r="8"/></g>
<circle cx="150" cy="105" r="2.4" fill="#1f2937"/>
<path d="M144.5 209.5 L155.5 220.5 M155.5 209.5 L144.5 220.5" stroke="#1f2937" stroke-width="1.6"/>
<line x1="150" y1="113" x2="150" y2="207" stroke="#b45309" stroke-width="1.4" stroke-dasharray="4 3"/>
<!-- labels a -->
<line x1="158" y1="100" x2="190" y2="66" stroke="#6b7280"/><text x="164" y="58">coil (side view)</text>
<line x1="132" y1="190" x2="96" y2="250" stroke="#6b7280"/><text x="30" y="266">soft-iron core</text>
<line x1="212" y1="190" x2="226" y2="250" stroke="#6b7280"/><text x="180" y="266">radial field</text>
<text x="40" y="84" font-size="12" fill="#475569">concave pole pieces</text>
<text x="20" y="306" font-weight="700">(a) radial magnetic field</text>
<!-- divider -->
<line x1="300" y1="20" x2="300" y2="300" stroke="#e5e7eb" stroke-width="1.5"/>
<!-- ammeter -->
<text x="460" y="30" text-anchor="middle" font-weight="700">Ammeter: small S in parallel</text>
<path d="M340 66 L442 66 M478 66 L580 66" stroke="#1f2937" stroke-width="2" fill="none"/>
<circle cx="460" cy="66" r="18" fill="#fff" stroke="#1f2937" stroke-width="2"/><text x="460" y="71" text-anchor="middle" font-weight="700">G</text>
<path d="M380 66 L380 104 L428 104 L432 96 L440 112 L448 96 L456 112 L464 96 L472 112 L480 96 L488 112 L492 104 L540 104 L540 66" fill="none" stroke="#1f2937" stroke-width="2"/>
<circle cx="340" cy="66" r="4" fill="#fff" stroke="#1f2937" stroke-width="2"/><circle cx="580" cy="66" r="4" fill="#fff" stroke="#1f2937" stroke-width="2"/>
<text x="460" y="132" text-anchor="middle" fill="#475569">shunt S</text>
<text x="460" y="154" text-anchor="middle" fill="#7c3aed">S = IgG / (I − Ig)</text>
<!-- voltmeter -->
<text x="460" y="194" text-anchor="middle" font-weight="700">Voltmeter: large R in series</text>
<path d="M340 228 L382 228 M418 228 L450 228 L454 220 L462 236 L470 220 L478 236 L486 220 L494 236 L502 220 L510 236 L514 228 L580 228" fill="none" stroke="#1f2937" stroke-width="2"/>
<circle cx="400" cy="228" r="18" fill="#fff" stroke="#1f2937" stroke-width="2"/><text x="400" y="233" text-anchor="middle" font-weight="700">G</text>
<circle cx="340" cy="228" r="4" fill="#fff" stroke="#1f2937" stroke-width="2"/><circle cx="580" cy="228" r="4" fill="#fff" stroke="#1f2937" stroke-width="2"/>
<text x="482" y="258" text-anchor="middle" fill="#475569">high resistance R</text>
<text x="460" y="280" text-anchor="middle" fill="#7c3aed">R = V/Ig − G</text>
<text x="320" y="306" font-weight="700">(b) conversions</text>
</g>
</svg>
"""),
],
"formulas": [
("Lorentz force", "F = q[E + (v × B)]", "magnetic part zero if v ∥ B"),
("Magnetic force on a charge", "F = qvB sin θ", "e at 3 × 10⁶ m/s ⊥ 10⁻³ T ⇒ F = 4.8 × 10⁻¹⁶ N"),
("Force on a conductor", "F = I(l × B); F = IlB sin θ", "200 g, 1.5 m, 2 A floats in B ≈ 0.65 T"),
("Circular motion in B", "r = mv/qB; T = 2πm/qB; ν = qB/2πm", "electron, 3 × 10⁶ m/s, 10⁻³ T ⇒ r ≈ 1.7 cm, ν ≈ 28 MHz"),
("Pitch of helix", "p = v∥T = 2πmv∥/qB", "proton, 2 × 10⁶ m/s at 60°, 0.2 T ⇒ p ≈ 0.33 m"),
("Biot–Savart law", "dB = (μ₀/4π) I dl sin θ / r²", "1 cm, 10 A, r = 0.5 m, θ = 90° ⇒ 4 × 10⁻⁸ T"),
("Permeability of free space", "μ₀ = 4π × 10⁻⁷ T m A⁻¹", "μ₀ε₀ = 1/c²"),
("Axis of circular loop", "B = μ₀NIR² / 2(x² + R²)³ᐟ²", "at x = R: B = B(centre)/2√2"),
("Centre of circular coil", "B = μ₀NI / 2R", "100 turns, 1 A, R = 10 cm ⇒ 6.28 × 10⁻⁴ T"),
("Ampère's circuital law", "∮B·dl = μ₀Ie", "only enclosed current counts"),
("Long straight wire", "B = μ₀I / 2πr", "10 A at 5 cm ⇒ 4 × 10⁻⁵ T"),
("Long solenoid (inside)", "B = μ₀nI (n = turns per metre)", "1000 m⁻¹, 2 A ⇒ 2.51 × 10⁻³ T"),
("Parallel currents", "F/L = μ₀I₁I₂ / 2πd", "5 A, 8 A, 10 cm ⇒ 8 × 10⁻⁵ N m⁻¹"),
("Torque on a coil", "τ = NIAB sin θ; τ = m × B", "50 turns, 2 A, 20 cm², 0.5 T, 30° ⇒ 0.05 N m"),
("Magnetic moment", "m = NIA (A m²)", "50 × 2 × 2 × 10⁻³ = 0.2 A m²"),
("Galvanometer", "kφ = NIAB; Iₛ = NAB/k; Vₛ = NAB/kG", "φ ∝ I (radial field)"),
("Ammeter / voltmeter", "S = IgG/(I − Ig); R = V/Ig − G", "G = 30 Ω, Ig = 2 mA ⇒ S ≈ 0.060 Ω (1 A), R = 4970 Ω (10 V)"),
],
"worked": [
("A proton and an electron enter the same uniform magnetic field perpendicular to it with the same speed. Which moves in the larger circle, and which completes a revolution faster? (2 marks)", """
<p>r = mv/qB. Both have the same |q|, v and B, so r ∝ m. The proton is about 1836 times heavier, so it moves in the <b>larger circle</b>.</p>
<p>T = 2πm/qB, so T ∝ m as well. The electron has the smaller period: it <b>completes a revolution faster</b>. (They also curve in opposite senses, since their charges are opposite.)</p>
"""),
("An electron (m = 9.1 × 10⁻³¹ kg, e = 1.6 × 10⁻¹⁹ C) moves at 3.0 × 10⁶ m s⁻¹ perpendicular to a uniform field of 1.0 × 10⁻³ T. Find the radius of its path and its frequency of revolution. Does the field change its kinetic energy? (2 marks)", """
<ol>
<li>r = mv/eB = (9.1 × 10⁻³¹ × 3.0 × 10⁶)/(1.6 × 10⁻¹⁹ × 1.0 × 10⁻³) = 1.7 × 10⁻² m ≈ <b>1.7 cm</b>.</li>
<li>ν = eB/2πm = (1.6 × 10⁻¹⁹ × 1.0 × 10⁻³)/(2π × 9.1 × 10⁻³¹) ≈ <b>2.8 × 10⁷ Hz</b> (28 MHz).</li>
</ol>
<p class="ans">r ≈ 1.7 cm, ν ≈ 28 MHz. The magnetic force is always perpendicular to the velocity, so it does no work: the <b>kinetic energy stays the same</b>.</p>
"""),
("A proton moving at 2.0 × 10⁶ m s⁻¹ enters a uniform field of 0.20 T with its velocity at 60° to the field. Describe its path and find the radius and the pitch. (mₚ = 1.67 × 10⁻²⁷ kg) (3 marks)", """
<ol>
<li>Components: v<sub>⊥</sub> = v sin 60° = 1.73 × 10⁶ m s⁻¹; v<sub>∥</sub> = v cos 60° = 1.0 × 10⁶ m s⁻¹.</li>
<li>v<sub>∥</sub> is unchanged (no force along B); v<sub>⊥</sub> gives circular motion. The path is a <b>helix</b> with its axis along B.</li>
<li>Radius r = mv<sub>⊥</sub>/qB = (1.67 × 10⁻²⁷ × 1.73 × 10⁶)/(1.6 × 10⁻¹⁹ × 0.20) ≈ <b>9.0 × 10⁻² m</b>.</li>
<li>Period T = 2πm/qB = 2π × 1.67 × 10⁻²⁷/(1.6 × 10⁻¹⁹ × 0.20) ≈ 3.28 × 10⁻⁷ s.</li>
<li>Pitch p = v<sub>∥</sub>T = 1.0 × 10⁶ × 3.28 × 10⁻⁷ ≈ <b>0.33 m</b>.</li>
</ol>
<p class="ans">Helical path; radius ≈ 9 cm, pitch ≈ 33 cm.</p>
"""),
("Using Ampère's circuital law, obtain the magnetic field due to an infinitely long straight wire carrying current I. Find the field 5 cm from a long wire carrying 10 A. (3 marks)", """
<ol>
<li>By symmetry, at every point of a circle of radius r centred on the wire (in a plane perpendicular to it), B has the same magnitude and is tangential to the circle.</li>
<li>Take this circle as the Amperian loop. B is parallel to dl everywhere, so ∮B·dl = B∮dl = B(2πr).</li>
<li>The current enclosed is I. Ampère's law: B(2πr) = μ₀I ⇒ <b>B = μ₀I/2πr</b>, directed by the right-hand rule (field lines are concentric circles).</li>
<li>Numerically: B = (4π × 10⁻⁷ × 10)/(2π × 0.05) = <b>4.0 × 10⁻⁵ T</b>.</li>
</ol>
"""),
("Two long parallel wires 10 cm apart carry currents of 5 A and 8 A in opposite directions. Find (a) the force per metre on each wire and its nature, (b) the magnetic field at the point midway between them. (3 marks)", """
<ol>
<li>(a) f = μ₀I₁I₂/2πd = (4π × 10⁻⁷ × 5 × 8)/(2π × 0.10) = <b>8.0 × 10⁻⁵ N m⁻¹</b>. The currents are antiparallel, so the force is <b>repulsive</b>.</li>
<li>(b) At the midpoint (r = 0.05 m from each wire), apply the right-hand rule: for opposite currents, both fields point the <b>same way</b> between the wires, so they add.</li>
<li>B₁ = μ₀ × 5/(2π × 0.05) = 2.0 × 10⁻⁵ T; B₂ = μ₀ × 8/(2π × 0.05) = 3.2 × 10⁻⁵ T.</li>
<li>B = B₁ + B₂ = <b>5.2 × 10⁻⁵ T</b>, perpendicular to the plane of the wires.</li>
</ol>
"""),
("Using the Biot–Savart law, derive the magnetic field at a point on the axis of a circular loop of radius R carrying current I. Hence write the field at its centre. A coil of 100 turns and radius 10 cm carries 1 A: find the field at its centre and at a point on its axis 10 cm from the centre. (5 marks)", """
<ol>
<li><b>Set-up:</b> loop in the y–z plane, centre O, P on the axis at distance x. An element dl is at distance r = √(x² + R²) from P, and dl ⊥ r.</li>
<li><b>Biot–Savart:</b> dB = (μ₀/4π) · I dl/(x² + R²), perpendicular to the plane of dl and r.</li>
<li><b>Resolve</b> dB into dBₓ (along the axis) and dB<sub>⊥</sub>. The element diametrically opposite gives an equal and opposite dB<sub>⊥</sub>, so these cancel in pairs.</li>
<li><b>Axial part:</b> dBₓ = dB cos θ with cos θ = R/√(x² + R²): dBₓ = μ₀IR dl/[4π(x² + R²)<sup>3/2</sup>].</li>
<li><b>Integrate:</b> ∮dl = 2πR ⇒ <b>B = μ₀IR²/[2(x² + R²)<sup>3/2</sup>]</b> along the axis (direction by the right-hand thumb rule). For N turns multiply by N.</li>
<li><b>Centre</b> (x = 0): <b>B = μ₀NI/2R</b>.</li>
<li><b>Numerical:</b> at the centre, B = (4π × 10⁻⁷ × 100 × 1)/(2 × 0.10) = <b>6.28 × 10⁻⁴ T</b>.</li>
<li>At x = 10 cm = R: B = μ₀NIR²/[2(2R²)<sup>3/2</sup>] = B<sub>centre</sub>/2√2 = 6.28 × 10⁻⁴/2.83 ≈ <b>2.22 × 10⁻⁴ T</b>.</li>
</ol>
"""),
("Derive the expression for the torque on a rectangular current loop in a uniform magnetic field. A 50-turn coil of area 20 cm² carries 2.0 A in a field of 0.50 T, with the normal to the coil at 30° to the field. Find its magnetic moment and the torque. When is the torque maximum? (5 marks)", """
<ol>
<li>Loop ABCD: AB = CD = a, BC = DA = b, current I, normal at angle θ to B.</li>
<li>Forces on BC and DA are equal, opposite and collinear: they cancel and produce no torque.</li>
<li>AB and CD are perpendicular to B: each feels F = IaB, equal and opposite but along different lines — a couple. The net force is zero.</li>
<li>Perpendicular distance between their lines of action = b sin θ. Torque τ = IaB × b sin θ = IAB sin θ; for N turns <b>τ = NIAB sin θ</b>, i.e. <b>τ = m × B</b> with m = NIA.</li>
<li>Magnetic moment m = NIA = 50 × 2.0 × 20 × 10⁻⁴ = <b>0.20 A m²</b>.</li>
<li>Torque τ = mB sin θ = 0.20 × 0.50 × sin 30° = <b>0.050 N m</b>.</li>
<li>τ is maximum (NIAB = 0.10 N m here) when θ = 90°, i.e. when the plane of the coil is <b>parallel</b> to B.</li>
</ol>
"""),
("A galvanometer of resistance 30 Ω gives full-scale deflection for 2.0 mA. How will you convert it into (a) an ammeter of range 0–1 A, (b) a voltmeter of range 0–10 V? (3 marks)", """
<ol>
<li>(a) Connect a shunt S in <b>parallel</b>: I<sub>g</sub>G = (I − I<sub>g</sub>)S ⇒ S = (2.0 × 10⁻³ × 30)/(1 − 0.002) = 0.060/0.998 ≈ <b>0.060 Ω</b>.</li>
<li>(b) Connect a resistance R in <b>series</b>: V = I<sub>g</sub>(G + R) ⇒ R = 10/(2.0 × 10⁻³) − 30 = 5000 − 30 = <b>4970 Ω</b>.</li>
</ol>
<p class="ans">Ammeter: 0.060 Ω in parallel (total resistance ≈ 0.060 Ω, very low). Voltmeter: 4970 Ω in series (total 5000 Ω, very high).</p>
"""),
],
"mistakes": [
("Magnetic force changes speed", "The magnetic field accelerates the charge, so its kinetic energy increases.", "F ⊥ v, so no work is done: speed and kinetic energy stay constant; only the direction changes."),
("Wrong angle in τ = NIAB sin θ", "Taking θ as the angle between the plane of the coil and B.", "θ is between the normal (m) and B. Torque is maximum when the plane is parallel to B."),
("Period depends on speed", "A faster particle takes longer to go round its bigger circle.", "T = 2πm/qB does not depend on v or r."),
("Mixing up loop and wire formulas", "Field at the centre of a loop = μ₀I/2πR.", "Loop centre: μ₀I/2R. Long straight wire: μ₀I/2πr."),
("Parallel currents repel", "Currents in the same direction repel, just as like charges do.", "Parallel (same direction) currents attract; antiparallel currents repel."),
("Shunt in series", "Converting to an ammeter by adding a large resistance in series.", "Ammeter: small shunt in parallel. Voltmeter: large resistance in series."),
("Raising sensitivity by more turns", "Doubling N doubles the voltage sensitivity.", "Doubling N doubles current sensitivity but also about doubles G, so voltage sensitivity hardly changes."),
],
"revision": [
"Oersted: a current produces a magnetic field; around a long wire the lines are concentric circles.",
"Lorentz force F = q[E + v × B]; magnetic part qvB sin θ, zero when v ∥ B, and does no work.",
"1 T = 1 N A⁻¹ m⁻¹; 1 G = 10⁻⁴ T; Earth's field ≈ 3.6 × 10⁻⁵ T.",
"Force on a wire: F = I l × B, magnitude IlB sin θ.",
"Charge ⊥ B: circle, r = mv/qB, T = 2πm/qB (independent of speed).",
"Charge at an angle to B: helix, pitch p = 2πm v∥/qB.",
"Biot–Savart: dB = (μ₀/4π) I dl sin θ / r²; μ₀/4π = 10⁻⁷ T m A⁻¹; zero along the element's own line.",
"Circular loop: B(axis) = μ₀IR²/2(x² + R²)³ᐟ²; B(centre) = μ₀NI/2R; far away ∝ 1/x³.",
"Ampère's law: ∮B·dl = μ₀Ie; long wire B = μ₀I/2πr.",
"Long solenoid: B = μ₀nI inside, uniform and axial; ≈ 0 outside; half at the ends.",
"Parallel wires: F/L = μ₀I₁I₂/2πd; same direction attract, opposite repel.",
"1 A: the current giving 2 × 10⁻⁷ N per metre between two long parallel wires 1 m apart in vacuum.",
"Torque on a coil τ = NIAB sin θ = m × B; net force in a uniform field is zero.",
"Magnetic moment m = NIA, along the normal by the right-hand thumb rule; unit A m².",
"Galvanometer: radial field ⇒ φ = (NAB/k)I; Iₛ = NAB/k, Vₛ = NAB/kG.",
"Ammeter: shunt S = IgG/(I − Ig) in parallel; voltmeter: R = V/Ig − G in series.",
],
"practice": [
("cbse-class-12-physics-mock-papers.html", "Class 12 Physics mock papers"),
("virtual-labs/physics/08-magnetic-field-around-a-circular-coil.html", "Magnetic field of a circular coil — virtual lab"),
("virtual-labs/physics/07-magnetic-field-around-a-straight-conductor.html", "Magnetic field of a straight wire — virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
