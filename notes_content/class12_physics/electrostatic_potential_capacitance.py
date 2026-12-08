"""Class 12 Physics — Chapter 2: Electrostatic Potential and Capacitance (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "electrostatic-potential-and-capacitance",
"class": "12", "subject": "Physics", "subject_slug": "physics", "number": 2,
"title": "Electrostatic Potential and Capacitance",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-08",
"unit": "Unit I · Electrostatics",
"description": "CBSE Class 12 Physics Chapter 2 notes: electric potential and potential difference, potential of a point charge, a dipole and a system of charges, equipotential surfaces, potential energy, conductors, dielectrics, capacitors in series and parallel, the parallel plate capacitor with and without a dielectric, and energy stored — with diagrams, derivations, solved numericals and common mistakes.",
"glance": """
<p>Chapter 1 described charges with forces and fields, which are vectors. This chapter does the same job with <b>potential</b>, a scalar, so adding the effects of many charges becomes simple arithmetic. It then turns to the most useful device in electrostatics, the <b>capacitor</b>, which stores charge and energy. Units I and II together carry 16 marks, and this chapter supplies regular derivations (dipole potential, parallel plate capacitor, series and parallel combinations) and capacitor numericals.</p>
<ul>
  <li>Potential of a <b>point charge</b> (V = q/4πε₀r) and of a <b>dipole</b> (V = p cos θ/4πε₀r²) — derivations.</li>
  <li><b>Equipotential surfaces</b>: properties, why they are perpendicular to E, and drawing them.</li>
  <li><b>Potential energy</b> of a system of charges and of a dipole in a uniform field.</li>
  <li><b>Capacitance of a parallel plate capacitor</b>, with and without a dielectric slab.</li>
  <li><b>Series and parallel combinations</b> and <b>energy stored</b> (½CV²), including what happens when a dielectric is inserted with the battery connected or disconnected.</li>
</ul>
""",
"concepts": [
("Electrostatic potential and potential difference", """
<p>The electrostatic force is <b>conservative</b>: the work it does on a charge moving between two points depends only on the end points, not on the path. So we can define a potential energy. Suppose an external agent moves a test charge q from R to P so slowly that it gains no kinetic energy (the external force just balances the electric force). The work done by the agent is stored as a change in electrostatic potential energy: U<sub>P</sub> − U<sub>R</sub> = W<sub>RP</sub>.</p>
<p>Dividing by the charge removes the dependence on the test charge and gives a property of the field alone. The <b>electrostatic potential</b> at a point is the work done by an external force in bringing a <b>unit positive charge</b> from infinity to that point, without acceleration:</p>
<p class="eq">V = W / q &nbsp;&nbsp; (unit volt; 1 V = 1 J C⁻¹)</p>
<p>Only differences of potential have physical meaning, so the zero is chosen at infinity. The <b>potential difference</b> V<sub>P</sub> − V<sub>R</sub> is the work done in moving a unit positive charge from R to P. Potential is a <b>scalar</b>.</p>
"""),
("Potential due to a point charge", """
<p>Take a point charge Q at the origin and a point P at distance r. Bring a unit positive charge from infinity to P along the radial line. At a distance r′ the electric force on it is Q/(4πε₀r′²) outward, so the external force is equal and inward. The work done by the external force from r′ to r′ + Δr′ is −Q Δr′/(4πε₀r′²) (negative, since Δr′ is negative as we move in). Adding up from r′ = ∞ to r′ = r:</p>
<p class="eq">V(r) = −∫<sub>∞</sub><sup>r</sup> Q/(4πε₀r′²) dr′ = Q / (4πε₀r)</p>
<p>The result holds for either sign of Q: V is positive around a positive charge and negative around a negative one. V falls as <b>1/r</b>, more slowly than the field (1/r²). Outside a uniformly charged spherical shell the potential is the same as that of a point charge at its centre.</p>
"""),
("Potential due to an electric dipole", """
<p>A dipole has charges −q at A and +q at B, separated by 2a, with dipole moment p = q × 2a pointing from −q to +q. Let P be at distance r from the centre O, with OP at angle θ to p (Fig. 2). If r₁ and r₂ are the distances of P from +q and −q, superposition gives</p>
<p class="eq">V = (q/4πε₀) [1/r₁ − 1/r₂]</p>
<p>By geometry, r₁² = r² − 2ar cos θ + a² and r₂² = r² + 2ar cos θ + a². For r ≫ a, keep only the first-order term in a/r: 1/r₁ ≈ (1/r)(1 + a cos θ/r) and 1/r₂ ≈ (1/r)(1 − a cos θ/r). Then 1/r₁ − 1/r₂ = 2a cos θ/r², so</p>
<p class="eq">V = p cos θ / (4πε₀r²) = p · r̂ / (4πε₀r²)</p>
<ul>
  <li><b>Axial line</b> (θ = 0° or 180°): V = ± p/(4πε₀r²) — maximum in magnitude.</li>
  <li><b>Equatorial line</b> (θ = 90°): <b>V = 0</b> everywhere, though the field there is not zero.</li>
  <li>The dipole potential falls as <b>1/r²</b> (a single charge: 1/r), and depends on the angle θ as well as r.</li>
</ul>
"""),
("Potential due to a system of charges", """
<p>Because potential is a scalar, the potential at a point due to charges q₁, q₂, …, qₙ at distances r₁, r₂, …, rₙ is the plain algebraic sum — no directions to worry about:</p>
<p class="eq">V = (1/4πε₀) [q₁/r₁ + q₂/r₂ + … + qₙ/rₙ]</p>
<p>For a continuous distribution, divide it into small elements and add their potentials. For a <b>uniformly charged thin spherical shell</b> of charge q and radius R: outside, V = q/(4πε₀r); at the surface and everywhere <b>inside</b>, V = q/(4πε₀R), a constant — since E = 0 inside, no work is done in moving a charge within the shell.</p>
"""),
("Equipotential surfaces", """
<p>An <b>equipotential surface</b> is a surface on which the potential has the same value at every point. Their key properties:</p>
<ul>
  <li><b>No work</b> is done in moving a charge over an equipotential surface, since W = q(V<sub>B</sub> − V<sub>A</sub>) = 0.</li>
  <li>The electric field is <b>normal to the equipotential surface</b> at every point. If E had a component along the surface, moving a charge along it would need work — contradicting the first property.</li>
  <li>Two equipotential surfaces <b>never intersect</b>: the point of intersection would have two potentials.</li>
  <li>Equipotentials are <b>closer together where the field is stronger</b>.</li>
</ul>
<p>Shapes (Fig. 1): concentric spheres for a point charge; planes perpendicular to the field for a uniform field; for a dipole and two like charges, curved surfaces crossing every field line at right angles.</p>
<p><b>Relation between field and potential.</b> Take two close equipotentials V and V + δV separated by δl along the normal. Moving a unit positive charge from the higher to the lower one, the field does work |E| δl = δV, so</p>
<p class="eq">E = −dV/dl, &nbsp; i.e. |E| = |δV| / δl</p>
<p>Two conclusions follow: E points in the direction in which the potential <b>decreases most steeply</b>, and its magnitude is the potential change per unit displacement normal to the equipotential. Its unit can therefore also be written V m⁻¹.</p>
"""),
("Potential energy of a system of charges", """
<p>The potential energy of a system of point charges is the work done by an external agent in assembling them, bringing each from infinity to its position. For two charges, bringing q₁ needs no work (there is no field yet); bringing q₂ to a distance r₁₂ from q₁ needs q₂ × q₁/(4πε₀r₁₂):</p>
<p class="eq">U = q₁q₂ / (4πε₀r₁₂)</p>
<p>U is positive for like charges (work must be done to push them together) and negative for unlike charges (they attract, so work is needed to pull them apart). For three charges, add the energy of every pair:</p>
<p class="eq">U = (1/4πε₀) [q₁q₂/r₁₂ + q₁q₃/r₁₃ + q₂q₃/r₂₃]</p>
<p>The order of assembly does not matter, since the force is conservative.</p>
"""),
("Potential energy in an external field", """
<p>Now let the field come from outside sources, with potential V(r) at each point.</p>
<ul>
  <li><b>A single charge</b> q at r: U = qV(r). An electron accelerated through 1 V gains 1.6 × 10⁻¹⁹ J; this is the <b>electron volt</b>: 1 eV = 1.6 × 10⁻¹⁹ J.</li>
  <li><b>Two charges</b> q₁ at r₁ and q₂ at r₂: U = q₁V(r₁) + q₂V(r₂) + q₁q₂/(4πε₀r₁₂) — the work against the external field plus the work against each other.</li>
</ul>
<p><b>A dipole in a uniform field.</b> The net force is zero but the torque is τ = pE sin θ (Chapter 1). Rotating the dipole slowly from θ₀ to θ₁ against this torque needs work W = ∫ pE sin θ dθ = pE(cos θ₀ − cos θ₁), which is stored as potential energy. Choosing U = 0 at θ₀ = 90° (dipole perpendicular to E):</p>
<p class="eq">U(θ) = −pE cos θ = −p · E</p>
<p>U is <b>minimum (−pE) at θ = 0°</b> — stable equilibrium — and <b>maximum (+pE) at θ = 180°</b> — unstable equilibrium. Turning the dipole from 0° to 180° needs work 2pE.</p>
"""),
("Electrostatics of conductors", """
<p>A metal conductor has free electrons that move until no force acts on them. In electrostatic equilibrium this gives a set of results that are often asked as 1- and 2-mark reasons:</p>
<ol>
  <li><b>E = 0 inside</b> the conductor — otherwise the free electrons would keep drifting.</li>
  <li><b>E is normal to the surface</b> just outside — a tangential component would move charges along the surface.</li>
  <li><b>No net charge inside</b>; any excess charge resides on the <b>surface</b> (by Gauss's law, a surface just inside encloses zero charge since E = 0 there).</li>
  <li><b>The potential is constant</b> throughout the conductor and the same on its surface, since E = 0 inside and E has no tangential component on the surface. The surface is an equipotential.</li>
  <li><b>Field just outside</b> a charged conductor: E = (σ/ε₀) n̂, where σ is the local surface charge density.</li>
  <li><b>Electrostatic shielding</b>: the field inside a cavity in a conductor is zero, whatever the charges and fields outside. This is why a car is safe in a thunderstorm.</li>
</ol>
"""),
("Dielectrics and polarisation", """
<p><b>Dielectrics</b> are insulators: they have no free charges, but their molecules respond to a field. In a <b>non-polar</b> molecule (e.g. O₂, H₂) the centres of positive and negative charge coincide; an external field pulls them apart, creating an <b>induced dipole</b>. In a <b>polar</b> molecule (e.g. H₂O, HCl) a permanent dipole already exists, but the dipoles point randomly; the field partly lines them up. Either way the dielectric develops a net dipole moment.</p>
<p>The dipole moment per unit volume is the <b>polarisation</b> P. For linear isotropic dielectrics P = χₑ ε₀ E, where χₑ is the electric susceptibility. Inside the material the dipoles' charges cancel, but uncancelled <b>induced surface charges</b> (density σₚ) appear on the faces — negative on the face towards the positive plate, positive on the other (Fig. 3b). Their field opposes the external field, so the <b>net field inside a dielectric is reduced</b>.</p>
<p>The reduction factor is the <b>dielectric constant</b> (relative permittivity) K = ε/ε₀ = 1 + χₑ, so E = E₀/K. K is 1 for vacuum, about 1.0006 for air, and about 80 for water.</p>
"""),
("Capacitors and capacitance", """
<p>A <b>capacitor</b> is a system of two conductors separated by an insulator. When charges +Q and −Q are placed on them, a potential difference V appears, and V ∝ Q. The constant of proportionality defines the <b>capacitance</b>:</p>
<p class="eq">C = Q / V &nbsp;&nbsp; (unit farad, F; 1 F = 1 C V⁻¹)</p>
<p>C depends only on the shapes, sizes and separation of the conductors and on the medium between them — not on Q or V. The farad is very large; practical values are in µF, nF and pF (10⁻¹² F). Every insulating medium has a <b>dielectric strength</b>, the largest field it can bear without breaking down (about 3 × 10⁶ V m⁻¹ for air), which limits the charge a capacitor can safely hold.</p>
"""),
("The parallel plate capacitor", """
<p>Two large flat plates of area A are separated by a small distance d (d² ≪ A), carrying charges +Q and −Q, so σ = Q/A (Fig. 3a). Between the plates the fields of the two sheets add; outside they cancel:</p>
<p class="eq">E = σ/2ε₀ + σ/2ε₀ = σ/ε₀ = Q/(ε₀A)</p>
<p>The field is uniform (fringing at the edges is ignored), so the potential difference is V = Ed = Qd/(ε₀A), and</p>
<p class="eq">C₀ = Q/V = ε₀A / d</p>
<p>C increases with plate area and decreases with separation. A 1 F capacitor with d = 1 cm would need plates of about 1.1 × 10⁹ m².</p>
"""),
("Effect of a dielectric on capacitance", """
<p><b>Dielectric filling the gap.</b> Polarisation charges reduce the field between the plates from σ/ε₀ to σ/(Kε₀), so V falls to Qd/(Kε₀A) for the same charge, and</p>
<p class="eq">C = Kε₀A / d = K C₀</p>
<p>This also gives an operational definition of K: the ratio of the capacitance with the dielectric to that with vacuum, C/C₀.</p>
<p><b>Slab of thickness t (t &lt; d).</b> The field is E₀ = σ/ε₀ in the air gaps (total length d − t) and E₀/K in the slab (Fig. 3b). So V = E₀(d − t) + (E₀/K)t, and</p>
<p class="eq">C = ε₀A / (d − t + t/K)</p>
<p>Check the limits: t = 0 gives C₀; t = d gives KC₀. A <b>metal</b> slab behaves like K → ∞, giving C = ε₀A/(d − t).</p>
"""),
("Combination of capacitors", """
<p><b>Series</b> (Fig. 4a). The plates in between are isolated, so charge induced on them is equal and opposite: <b>every capacitor carries the same charge Q</b>. The total voltage is shared: V = V₁ + V₂ + V₃ = Q/C₁ + Q/C₂ + Q/C₃. With V = Q/C,</p>
<p class="eq">1/C = 1/C₁ + 1/C₂ + 1/C₃ + …</p>
<p>The equivalent capacitance is <b>smaller than the smallest</b> one; the smallest capacitor takes the largest share of the voltage.</p>
<p><b>Parallel</b> (Fig. 4b). <b>Every capacitor has the same voltage V</b>, and the total charge is shared: Q = Q₁ + Q₂ + Q₃ = (C₁ + C₂ + C₃)V. So</p>
<p class="eq">C = C₁ + C₂ + C₃ + …</p>
<p>The equivalent is <b>larger than the largest</b>.</p>
"""),
("Energy stored in a capacitor", """
<p>Charging a capacitor means moving charge from one plate to the other against the field already set up. When the capacitor holds charge Q′, its voltage is Q′/C, so moving a further δQ′ needs work δW = (Q′/C) δQ′. Adding these from 0 to Q (the area under the V–Q straight line):</p>
<p class="eq">U = Q² / (2C) = ½ CV² = ½ QV</p>
<p>The energy is stored in the electric field between the plates. For a parallel plate capacitor, U = ½ (ε₀A/d)(Ed)² = ½ ε₀E² × (Ad), and Ad is the volume between the plates, so the <b>energy density</b> is</p>
<p class="eq">u = ½ ε₀E²</p>
<p><b>Inserting a dielectric — two cases.</b> With the <b>battery connected</b>, V stays fixed: C → KC, Q → KQ and U = ½CV² → K times. With the <b>battery disconnected</b>, Q stays fixed: C → KC, V → V/K, E → E/K and U = Q²/2C → U/K (the slab is pulled in, and the field does work on it). <b>Sharing charge:</b> when a charged capacitor is connected to an uncharged one, charge flows until the voltages are equal; total charge is conserved, but some energy is always lost as heat and radiation in the connecting wires.</p>
"""),
],
"diagrams": [
("equipotentials", "Equipotential surfaces (dashed) always cross field lines (solid) at right angles. Field lines and surfaces in (c) and (d) are traced from the actual fields; in (d) the field is zero at the midpoint.", """
<svg viewBox="0 0 540 520" role="img" aria-labelledby="t-eq" xmlns="http://www.w3.org/2000/svg">
<title id="t-eq">Equipotential surfaces (dashed) and electric field lines (solid) for a point charge, a uniform field, an electric dipole and two equal positive charges</title>
<g transform="translate(0 0)"><g fill="none" stroke="#d97706" stroke-width="1.6" stroke-dasharray="5 3"><circle cx="135" cy="109" r="30"/><circle cx="135" cy="109" r="52"/><circle cx="135" cy="109" r="76"/><circle cx="135" cy="109" r="96"/></g><g fill="none" stroke="#475569" stroke-width="1.2"><path d="M147.0 114.0 L231.1 148.8"/><path d="M140.0 121.0 L174.8 205.1"/><path d="M130.0 121.0 L95.2 205.1"/><path d="M123.0 114.0 L38.9 148.8"/><path d="M123.0 104.0 L38.9 69.2"/><path d="M130.0 97.0 L95.2 12.9"/><path d="M140.0 97.0 L174.8 12.9"/><path d="M147.0 104.0 L231.1 69.2"/></g><path d="M194.1 133.5 L189.8 128.1 L187.3 134.2Z" fill="#475569"/><path d="M159.5 168.1 L160.2 161.3 L154.1 163.8Z" fill="#475569"/><path d="M110.5 168.1 L115.9 163.8 L109.8 161.3Z" fill="#475569"/><path d="M75.9 133.5 L82.7 134.2 L80.2 128.1Z" fill="#475569"/><path d="M75.9 84.5 L80.2 89.9 L82.7 83.8Z" fill="#475569"/><path d="M110.5 49.9 L109.8 56.7 L115.9 54.2Z" fill="#475569"/><path d="M159.5 49.9 L154.1 54.2 L160.2 56.7Z" fill="#475569"/><path d="M194.1 84.5 L187.3 83.8 L189.8 89.9Z" fill="#475569"/><circle cx="135" cy="109" r="10" fill="#dc2626"/><text x="135" y="114" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">+</text><text x="135" y="226" text-anchor="middle" font-family="Inter,Segoe UI,sans-serif" font-size="13" font-weight="700" fill="#1f2937">(a) Point charge: concentric spheres</text></g>
<g transform="translate(270 0)"><g fill="none" stroke="#d97706" stroke-width="1.6" stroke-dasharray="5 3"><line x1="70" y1="22" x2="70" y2="196"/><line x1="115" y1="22" x2="115" y2="196"/><line x1="160" y1="22" x2="160" y2="196"/><line x1="205" y1="22" x2="205" y2="196"/></g><g fill="none" stroke="#475569" stroke-width="1.2"><line x1="30" y1="40" x2="244" y2="40"/><line x1="30" y1="80" x2="244" y2="80"/><line x1="30" y1="120" x2="244" y2="120"/><line x1="30" y1="160" x2="244" y2="160"/></g><path d="M246.0 40.0 L239.0 36.1 L239.0 43.9Z" fill="#475569"/><path d="M94.0 40.0 L87.0 36.1 L87.0 43.9Z" fill="#475569"/><path d="M246.0 80.0 L239.0 76.2 L239.0 83.8Z" fill="#475569"/><path d="M94.0 80.0 L87.0 76.2 L87.0 83.8Z" fill="#475569"/><path d="M246.0 120.0 L239.0 116.2 L239.0 123.8Z" fill="#475569"/><path d="M94.0 120.0 L87.0 116.2 L87.0 123.8Z" fill="#475569"/><path d="M246.0 160.0 L239.0 156.2 L239.0 163.8Z" fill="#475569"/><path d="M94.0 160.0 L87.0 156.2 L87.0 163.8Z" fill="#475569"/><text x="236" y="29" font-size="13" font-weight="700" fill="#475569">E</text><text x="135" y="226" text-anchor="middle" font-family="Inter,Segoe UI,sans-serif" font-size="13" font-weight="700" fill="#1f2937">(b) Uniform field: parallel planes ⊥ E</text></g>
<g transform="translate(0 240)"><g fill="none" stroke="#d97706" stroke-width="1.6" stroke-dasharray="5 3"><path d="M173.7 80.0 L170.2 80.8 L166.8 82.1 L163.7 83.8 L160.5 86.1 L157.9 88.6 L155.6 91.6 L153.7 94.9 L152.3 98.1 L151.2 101.8 L150.5 105.5 L150.3 109.2 L150.6 112.9 L151.3 116.6 L152.4 120.3 L153.9 123.6 L155.9 126.8 L158.1 129.6 L160.9 132.2 L163.8 134.3 L167.2 136.1 L170.7 137.4 L174.2 138.1 L178.1 138.4 L182.1 138.1 L185.5 137.4 L189.0 136.2 L192.4 134.4 L195.4 132.4 L198.1 130.1 L200.5 127.3 L202.7 124.0 L204.4 120.8 L205.7 117.1 L206.5 113.4 L206.8 109.7 L206.7 106.0 L206.0 102.3 L204.9 98.6 L203.5 95.3 L201.6 92.1 L199.4 89.3 L196.9 86.8 L193.9 84.5 L190.5 82.5 L187.0 81.1 L183.6 80.2 L179.6 79.7 L175.7 79.7 L173.7 80.0"/><path d="M177.6 68.5 L174.2 69.0 L170.7 70.0 L167.5 71.3 L164.3 72.9 L161.4 74.8 L158.4 77.1 L155.9 79.6 L153.6 82.4 L151.5 85.5 L149.7 88.9 L148.3 92.1 L147.1 95.8 L146.2 99.5 L145.6 103.2 L145.3 106.9 L145.3 110.6 L145.6 114.3 L146.1 118.0 L146.9 121.7 L148.1 125.3 L149.5 128.7 L151.2 131.9 L153.3 135.2 L155.5 137.9 L158.3 140.7 L161.1 143.0 L164.3 145.1 L167.5 146.7 L170.7 148.0 L174.2 149.0 L177.6 149.5 L181.6 149.8 L185.5 149.6 L189.3 149.1 L192.9 148.1 L196.4 146.9 L199.6 145.3 L202.7 143.5 L205.7 141.3 L208.5 138.9 L211.2 136.1 L213.3 133.3 L215.4 130.1 L217.1 127.0 L218.5 123.6 L219.7 119.9 L220.5 116.2 L221.0 112.5 L221.1 108.8 L220.9 105.1 L220.4 101.4 L219.6 97.7 L218.3 94.0 L216.9 90.7 L215.2 87.5 L213.1 84.4 L210.8 81.5 L208.2 78.8 L205.3 76.4 L202.3 74.2 L198.8 72.3 L195.6 70.8 L191.9 69.6 L188.5 68.8 L184.5 68.3 L180.6 68.2 L177.6 68.5"/><path d="M187.5 52.3 L183.6 52.6 L179.7 53.2 L176.2 54.1 L172.7 55.2 L169.3 56.7 L165.8 58.6 L162.9 60.5 L159.9 62.7 L157.1 65.2 L154.5 68.0 L152.3 70.8 L150.1 74.0 L148.3 77.3 L146.7 80.5 L145.3 84.2 L144.1 87.8 L143.2 91.2 L142.5 94.9 L141.9 98.6 L141.5 102.3 L141.3 106.0 L141.2 109.7 L141.4 113.4 L141.6 117.1 L142.1 120.8 L142.7 124.5 L143.6 128.2 L144.6 131.8 L145.8 135.2 L147.2 138.4 L148.8 141.6 L150.7 144.9 L153.0 148.1 L155.4 150.9 L157.9 153.5 L160.8 156.0 L163.8 158.2 L167.1 160.2 L170.2 161.7 L173.7 163.1 L177.2 164.2 L180.6 165.0 L184.5 165.5 L188.5 165.7 L192.4 165.6 L196.1 165.3 L199.8 164.6 L203.3 163.7 L206.7 162.5 L210.2 161.1 L213.6 159.3 L216.9 157.4 L220.0 155.2 L223.0 152.8 L226.0 150.0 L228.4 147.4 L230.8 144.4 L233.1 141.2 L235.1 137.9 L236.8 134.7 L238.3 131.5 L239.6 127.8 L240.7 124.1 L241.6 120.3 L242.2 116.6 L242.6 112.9 L242.7 109.2 L242.6 105.5 L242.3 101.8 L241.7 98.3 L241.0 94.9 L240.0 91.2 L238.8 87.8 L237.3 84.3 L235.6 81.0 L233.8 77.9 L231.9 75.0 L229.7 72.2 L227.4 69.5 L225.0 67.0 L222.0 64.4 L219.1 62.1 L216.1 60.1 L213.0 58.3 L209.7 56.7 L206.2 55.3 L202.8 54.2 L199.3 53.3 L195.9 52.7 L191.9 52.3 L188.0 52.3 L187.5 52.3"/><path d="M79.0 52.3 L82.7 52.3 L86.4 52.6 L90.3 53.2 L93.8 54.1 L97.3 55.2 L100.7 56.7 L104.2 58.6 L107.1 60.5 L110.1 62.7 L112.9 65.2 L115.5 68.0 L117.7 70.8 L119.9 74.0 L121.7 77.3 L123.3 80.5 L124.7 84.2 L125.9 87.8 L126.8 91.2 L127.5 94.9 L128.1 98.6 L128.5 102.3 L128.7 106.0 L128.8 109.7 L128.6 113.4 L128.4 117.1 L127.9 120.8 L127.3 124.5 L126.4 128.2 L125.4 131.8 L124.2 135.2 L122.8 138.4 L121.2 141.6 L119.3 144.9 L117.0 148.1 L114.6 150.9 L112.1 153.5 L109.2 156.0 L106.2 158.2 L102.9 160.2 L99.8 161.7 L96.3 163.1 L92.8 164.2 L89.4 165.0 L85.5 165.5 L81.5 165.7 L77.6 165.6 L73.9 165.3 L70.2 164.6 L66.7 163.7 L63.3 162.5 L59.8 161.1 L56.4 159.3 L53.1 157.4 L50.0 155.2 L47.0 152.8 L44.0 150.0 L41.6 147.4 L39.2 144.4 L36.9 141.2 L34.9 137.9 L33.2 134.7 L31.7 131.5 L30.4 127.8 L29.3 124.1 L28.4 120.3 L27.8 116.6 L27.4 112.9 L27.3 109.2 L27.4 105.5 L27.7 101.8 L28.3 98.3 L29.0 94.9 L30.0 91.2 L31.2 87.8 L32.7 84.3 L34.4 81.0 L36.2 77.9 L38.1 75.0 L40.3 72.2 L42.6 69.5 L45.0 67.0 L48.0 64.4 L50.9 62.1 L53.9 60.1 L57.0 58.3 L60.3 56.7 L63.8 55.3 L67.2 54.2 L70.7 53.3 L74.1 52.7 L78.1 52.3 L79.0 52.3"/><path d="M83.5 68.5 L87.4 68.2 L91.4 68.4 L95.3 68.9 L98.8 69.8 L102.2 71.1 L105.7 72.9 L108.6 74.8 L111.6 77.1 L114.1 79.6 L116.4 82.4 L118.5 85.5 L120.3 88.9 L121.7 92.1 L122.9 95.8 L123.8 99.5 L124.4 103.2 L124.7 106.9 L124.7 110.6 L124.4 114.3 L123.9 118.0 L123.1 121.7 L121.9 125.3 L120.5 128.7 L118.8 131.9 L116.7 135.2 L114.5 137.9 L111.7 140.7 L108.9 143.0 L105.7 145.1 L102.5 146.7 L99.3 148.0 L95.8 149.0 L92.4 149.5 L88.4 149.8 L84.5 149.6 L80.7 149.1 L77.1 148.1 L73.6 146.9 L70.4 145.3 L67.3 143.5 L64.3 141.3 L61.5 138.9 L58.8 136.1 L56.7 133.3 L54.6 130.1 L52.9 127.0 L51.5 123.6 L50.3 119.9 L49.5 116.2 L49.0 112.5 L48.9 108.8 L49.1 105.1 L49.6 101.4 L50.4 97.7 L51.7 94.0 L53.1 90.7 L54.8 87.5 L56.9 84.4 L59.2 81.5 L61.8 78.8 L64.7 76.4 L67.7 74.2 L71.2 72.3 L74.4 70.8 L78.1 69.6 L81.5 68.8 L83.5 68.5"/><path d="M86.9 80.1 L90.9 79.6 L94.8 79.8 L98.3 80.4 L101.7 81.5 L105.2 83.1 L108.1 85.0 L111.0 87.5 L113.4 90.2 L115.5 93.4 L117.2 96.7 L118.5 100.4 L119.3 104.1 L119.6 107.8 L119.6 111.5 L119.0 115.3 L118.1 119.0 L116.6 122.7 L114.7 125.9 L112.6 128.8 L110.1 131.4 L107.1 133.7 L103.8 135.6 L100.4 137.0 L96.8 137.9 L92.8 138.4 L88.9 138.2 L85.5 137.6 L82.0 136.6 L78.6 135.0 L75.2 132.8 L72.4 130.5 L69.8 127.8 L67.7 124.8 L65.8 121.3 L64.4 117.6 L63.6 113.9 L63.2 110.2 L63.3 106.5 L63.9 102.7 L64.9 99.0 L66.3 95.8 L68.1 92.6 L70.6 89.3 L73.1 86.8 L76.1 84.5 L79.5 82.5 L83.0 81.1 L86.4 80.2 L86.9 80.1"/></g><g fill="none" stroke="#475569" stroke-width="1.2"><path d="M106.0 109.0 L110.5 109.0 L115.0 109.0 L119.5 109.0 L124.0 109.0 L128.5 109.0 L133.0 109.0 L137.5 109.0 L142.0 109.0 L146.5 109.0 L151.0 109.0 L155.5 109.0 L160.0 109.0 L164.5 109.0"/><path d="M104.9 113.8 L109.0 115.7 L113.1 117.4 L117.3 119.1 L121.6 120.5 L126.0 121.6 L130.4 122.3 L134.9 122.6 L139.4 122.5 L143.8 121.9 L148.2 120.9 L152.5 119.6 L156.7 117.9 L160.8 116.1 L164.9 114.2 L166.2 113.5"/><path d="M101.9 117.6 L104.8 121.0 L107.8 124.4 L111.0 127.6 L114.3 130.5 L118.0 133.2 L121.8 135.5 L126.0 137.3 L130.3 138.5 L134.8 139.0 L139.2 138.8 L143.6 137.9 L147.9 136.3 L151.8 134.2 L155.5 131.6 L158.9 128.7 L162.1 125.5 L165.1 122.2 L167.9 118.7 L168.8 117.5"/><path d="M97.4 119.7 L98.6 124.1 L99.8 128.4 L101.3 132.7 L102.9 136.8 L104.9 140.9 L107.1 144.8 L109.6 148.5 L112.5 152.0 L115.7 155.1 L119.3 157.8 L123.2 160.1 L127.4 161.7 L131.8 162.7 L136.3 163.0 L140.7 162.5 L145.1 161.4 L149.2 159.6 L153.0 157.2 L156.5 154.4 L159.6 151.1 L162.4 147.6 L164.8 143.8 L166.8 139.8 L168.6 135.6 L170.1 131.4 L171.4 127.1 L172.4 122.7 L173.1 119.8"/><path d="M92.6 119.7 L91.7 124.1 L90.9 128.6 L90.2 133.0 L89.7 137.5 L89.3 142.0 L89.2 146.5 L89.2 151.0 L89.5 155.5 L90.0 159.9 L90.8 164.4 L91.8 168.7 L93.2 173.0 L94.7 177.2 L96.6 181.3 L98.8 185.3 L101.3 189.0 L104.1 192.5 L107.2 195.8 L110.6 198.7 L114.3 201.3 L118.2 203.5 L122.4 205.3 L125.2 206.2"/><path d="M88.1 117.6 L85.4 121.2 L82.7 124.8 L80.1 128.4 L77.5 132.1 L75.0 135.9 L72.6 139.7 L70.3 143.5 L68.1 147.5 L66.0 151.4 L64.0 155.5 L62.1 159.6 L60.3 163.7 L58.7 167.9 L57.1 172.1 L55.7 176.4 L54.4 180.7 L53.2 185.0 L52.1 189.4 L51.2 193.8 L50.4 198.2 L49.7 202.7 L49.2 207.1"/><path d="M85.1 113.8 L81.1 115.8 L77.0 117.8 L73.0 119.8 L69.0 121.9 L65.1 124.0 L61.1 126.2 L57.2 128.4 L53.3 130.6 L49.4 132.9 L45.6 135.2 L41.7 137.6 L37.9 140.0 L34.1 142.4 L30.4 144.9 L26.7 147.4 L23.0 150.0 L19.3 152.6 L15.6 155.2 L12.0 157.9 L10.8 158.8"/><path d="M84.0 109.0 L79.5 109.0 L75.0 109.0 L70.5 109.0 L66.0 109.0 L61.5 109.0 L57.0 109.0 L52.5 109.0 L48.0 109.0 L43.5 109.0 L39.0 109.0 L34.5 109.0 L30.0 109.0 L25.5 109.0 L21.0 109.0 L16.5 109.0 L12.0 109.0 L10.5 109.0"/><path d="M85.1 104.2 L81.1 102.2 L77.0 100.2 L73.0 98.2 L69.0 96.1 L65.1 94.0 L61.1 91.8 L57.2 89.6 L53.3 87.4 L49.4 85.1 L45.6 82.8 L41.7 80.4 L37.9 78.0 L34.1 75.6 L30.4 73.1 L26.7 70.6 L23.0 68.0 L19.3 65.4 L15.6 62.8 L12.0 60.1 L10.8 59.2"/><path d="M88.1 100.4 L85.4 96.8 L82.7 93.2 L80.1 89.6 L77.5 85.9 L75.0 82.1 L72.6 78.3 L70.3 74.5 L68.1 70.5 L66.0 66.6 L64.0 62.5 L62.1 58.4 L60.3 54.3 L58.7 50.1 L57.1 45.9 L55.7 41.6 L54.4 37.3 L53.2 33.0 L52.1 28.6 L51.2 24.2 L50.4 19.8 L49.7 15.3 L49.2 10.9"/><path d="M92.6 98.3 L91.7 93.9 L90.9 89.4 L90.2 85.0 L89.7 80.5 L89.3 76.0 L89.2 71.5 L89.2 67.0 L89.5 62.5 L90.0 58.1 L90.8 53.6 L91.8 49.3 L93.2 45.0 L94.7 40.8 L96.6 36.7 L98.8 32.7 L101.3 29.0 L104.1 25.5 L107.2 22.2 L110.6 19.3 L114.3 16.7 L118.2 14.5 L122.4 12.7 L125.2 11.8"/><path d="M97.4 98.3 L98.6 93.9 L99.8 89.6 L101.3 85.3 L102.9 81.2 L104.9 77.1 L107.1 73.2 L109.6 69.5 L112.5 66.0 L115.7 62.9 L119.3 60.2 L123.2 57.9 L127.4 56.3 L131.8 55.3 L136.3 55.0 L140.7 55.5 L145.1 56.6 L149.2 58.4 L153.0 60.8 L156.5 63.6 L159.6 66.9 L162.4 70.4 L164.8 74.2 L166.8 78.2 L168.6 82.4 L170.1 86.6 L171.4 90.9 L172.4 95.3 L173.1 98.2"/><path d="M101.9 100.4 L104.8 97.0 L107.8 93.6 L111.0 90.4 L114.3 87.5 L118.0 84.8 L121.8 82.5 L126.0 80.7 L130.3 79.5 L134.8 79.0 L139.2 79.2 L143.6 80.1 L147.9 81.7 L151.8 83.8 L155.5 86.4 L158.9 89.3 L162.1 92.5 L165.1 95.8 L167.9 99.3 L168.8 100.5"/><path d="M104.9 104.2 L109.0 102.3 L113.1 100.6 L117.3 98.9 L121.6 97.5 L126.0 96.4 L130.4 95.7 L134.9 95.4 L139.4 95.5 L143.8 96.1 L148.2 97.1 L152.5 98.4 L156.7 100.1 L160.8 101.9 L164.9 103.8 L166.2 104.5"/></g><path d="M151.0 109.0 L145.0 105.7 L145.0 112.3Z" fill="#475569"/><path d="M152.5 119.6 L145.8 118.4 L147.9 124.6Z" fill="#475569"/><path d="M155.5 131.6 L148.7 132.6 L152.7 137.9Z" fill="#475569"/><path d="M150.5 158.9 L143.7 158.9 L146.9 164.7Z" fill="#475569"/><path d="M104.1 192.5 L102.8 185.8 L97.7 190.1Z" fill="#475569"/><path d="M53.6 183.5 L58.3 178.6 L52.0 176.9Z" fill="#475569"/><path d="M27.9 146.6 L34.7 146.0 L31.0 140.5Z" fill="#475569"/><path d="M28.5 109.0 L34.5 112.3 L34.5 105.7Z" fill="#475569"/><path d="M27.9 71.4 L31.0 77.5 L34.7 72.0Z" fill="#475569"/><path d="M53.6 34.5 L52.0 41.1 L58.3 39.4Z" fill="#475569"/><path d="M104.1 25.5 L97.7 27.9 L102.8 32.2Z" fill="#475569"/><path d="M150.5 59.1 L146.9 53.3 L143.7 59.1Z" fill="#475569"/><path d="M155.5 86.4 L152.7 80.1 L148.7 85.4Z" fill="#475569"/><path d="M152.5 98.4 L147.9 93.4 L145.8 99.6Z" fill="#475569"/><circle cx="95" cy="109" r="10" fill="#dc2626"/><text x="95" y="114" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">+</text><circle cx="175" cy="109" r="10" fill="#2563eb"/><text x="175" y="114" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">−</text><line x1="135" y1="14" x2="135" y2="204" stroke="#d97706" stroke-width="1.6" stroke-dasharray="5 3"/><text x="135" y="226" text-anchor="middle" font-family="Inter,Segoe UI,sans-serif" font-size="13" font-weight="700" fill="#1f2937">(c) Electric dipole</text></g>
<g transform="translate(270 240)"><g fill="none" stroke="#d97706" stroke-width="1.6" stroke-dasharray="5 3"><path d="M110.6 58.8 L114.5 58.7 L118.5 58.7 L122.4 58.8 L126.4 58.9 L130.3 59.0 L134.3 59.0 L138.2 59.0 L142.1 59.0 L146.1 58.9 L150.0 58.8 L154.0 58.7 L157.9 58.7 L161.9 58.8 L165.8 59.1 L169.8 59.5 L173.7 60.1 L177.2 60.8 L180.6 61.8 L184.1 62.9 L187.5 64.2 L191.0 65.9 L194.4 67.8 L197.4 69.7 L200.3 72.0 L203.2 74.5 L205.7 77.1 L208.2 80.0 L210.5 83.3 L212.5 86.5 L214.1 89.8 L215.6 93.5 L216.7 97.2 L217.5 100.9 L218.0 104.6 L218.2 108.3 L218.1 112.0 L217.7 115.7 L217.1 119.3 L216.2 122.7 L214.9 126.4 L213.4 129.6 L211.7 132.8 L209.7 136.0 L207.5 138.9 L205.1 141.6 L202.3 144.3 L199.4 146.7 L196.4 148.9 L193.2 150.9 L190.0 152.6 L186.6 154.1 L183.1 155.5 L179.6 156.5 L176.2 157.4 L172.7 158.0 L168.8 158.6 L164.8 159.0 L160.9 159.2 L156.9 159.3 L153.0 159.3 L149.1 159.2 L145.1 159.1 L141.2 159.0 L137.2 159.0 L133.3 159.0 L129.3 159.0 L125.4 159.1 L121.4 159.2 L117.5 159.3 L113.6 159.3 L109.6 159.2 L105.7 159.0 L101.7 158.7 L97.8 158.1 L94.3 157.5 L90.9 156.7 L87.4 155.6 L84.0 154.4 L80.5 152.9 L77.1 151.1 L73.8 149.1 L70.7 146.8 L67.8 144.4 L65.2 141.9 L62.9 139.3 L60.7 136.5 L58.6 133.3 L56.9 130.2 L55.4 127.0 L54.1 123.6 L53.1 119.9 L52.3 116.2 L51.9 112.5 L51.8 108.8 L51.9 105.2 L52.4 101.4 L53.2 97.7 L54.3 94.0 L55.7 90.2 L57.3 87.0 L59.2 83.8 L61.3 80.7 L63.7 77.7 L66.2 75.1 L68.9 72.7 L71.7 70.4 L74.6 68.4 L78.1 66.4 L81.3 64.8 L84.6 63.4 L87.9 62.2 L91.4 61.2 L94.8 60.4 L98.3 59.8 L102.2 59.3 L106.2 58.9 L110.1 58.8 L110.6 58.8"/><path d="M99.8 73.6 L103.7 73.6 L107.6 73.9 L111.4 74.5 L115.0 75.2 L118.5 76.0 L121.9 76.9 L125.3 77.7 L128.8 78.4 L132.8 78.9 L136.7 79.0 L140.7 78.5 L144.1 77.9 L147.6 77.0 L151.0 76.2 L154.5 75.3 L157.9 74.6 L161.5 74.0 L165.3 73.7 L169.3 73.6 L173.2 73.8 L177.2 74.3 L180.6 75.1 L184.1 76.3 L187.4 77.7 L190.5 79.5 L193.4 81.5 L196.1 83.8 L198.8 86.5 L200.9 89.3 L202.9 92.6 L204.5 95.8 L205.7 99.3 L206.6 102.7 L207.1 106.5 L207.2 110.2 L206.8 113.9 L206.1 117.6 L204.9 121.3 L203.4 124.5 L201.6 127.8 L199.3 130.8 L196.9 133.5 L193.9 136.1 L191.0 138.2 L187.5 140.2 L184.2 141.6 L180.6 142.9 L177.2 143.7 L173.2 144.2 L169.3 144.4 L165.3 144.3 L161.5 144.0 L157.9 143.4 L154.5 142.7 L151.0 141.8 L147.6 141.0 L144.1 140.1 L140.7 139.5 L136.7 139.0 L132.8 139.1 L128.8 139.6 L125.4 140.2 L121.9 141.1 L118.5 142.0 L115.0 142.8 L111.6 143.5 L107.6 144.1 L103.7 144.4 L99.8 144.4 L95.8 144.1 L92.0 143.5 L88.4 142.6 L85.0 141.3 L81.7 139.8 L78.6 137.9 L75.6 135.7 L72.9 133.3 L70.5 130.5 L68.2 127.4 L66.3 124.0 L64.9 120.8 L63.8 117.1 L63.1 113.4 L62.8 109.7 L63.0 106.0 L63.5 102.3 L64.5 98.6 L65.7 95.2 L67.3 92.1 L69.4 88.9 L71.6 86.1 L74.1 83.6 L77.1 81.1 L80.0 79.2 L83.5 77.3 L86.9 75.9 L90.4 74.9 L93.8 74.1 L97.8 73.7 L99.8 73.6"/><path d="M94.3 82.8 L98.3 82.7 L102.2 83.0 L105.7 83.7 L109.1 84.8 L112.6 86.4 L116.0 88.4 L119.0 90.5 L121.9 93.0 L124.4 95.5 L126.8 98.1 L129.1 100.9 L131.3 103.9 L133.5 106.9 L137.1 106.0 L139.5 102.7 L141.7 100.0 L144.0 97.2 L146.6 94.5 L149.5 91.8 L152.5 89.4 L155.5 87.5 L158.9 85.7 L162.4 84.3 L165.8 83.4 L169.8 82.8 L173.7 82.7 L177.6 83.1 L181.1 84.0 L184.5 85.3 L188.0 87.3 L191.0 89.6 L193.4 92.1 L195.8 95.3 L197.5 98.6 L198.8 102.3 L199.5 106.0 L199.7 109.7 L199.3 113.4 L198.4 117.1 L196.9 120.8 L194.9 124.0 L192.6 126.8 L190.0 129.3 L187.0 131.3 L183.6 133.1 L180.1 134.3 L176.7 135.0 L172.7 135.3 L169.0 135.2 L165.3 134.5 L161.9 133.5 L158.4 132.1 L155.0 130.2 L152.0 128.2 L149.1 125.9 L146.2 123.1 L143.6 120.3 L141.3 117.6 L139.2 114.8 L136.8 111.5 L133.3 111.4 L131.2 114.3 L128.8 117.4 L126.4 120.3 L123.9 123.0 L120.9 125.8 L118.0 128.2 L115.0 130.2 L111.9 131.9 L108.7 133.3 L105.2 134.4 L101.7 135.1 L97.8 135.4 L93.8 135.1 L90.4 134.4 L86.9 133.3 L83.5 131.6 L80.5 129.6 L77.8 127.3 L75.5 124.5 L73.4 121.3 L71.9 118.0 L70.8 114.3 L70.3 110.6 L70.4 106.9 L70.9 103.2 L72.1 99.5 L73.6 96.3 L75.6 93.3 L78.1 90.5 L81.0 88.0 L84.0 86.1 L87.4 84.5 L90.9 83.4 L94.3 82.8"/><path d="M93.3 90.2 L97.3 90.1 L101.1 90.7 L104.7 92.0 L107.9 94.0 L110.5 96.3 L112.8 99.0 L114.5 102.3 L115.5 106.0 L115.8 109.7 L115.2 113.4 L113.8 117.1 L111.7 120.3 L109.1 123.1 L106.2 125.2 L102.7 126.8 L99.3 127.7 L95.3 127.9 L91.4 127.4 L87.9 126.2 L84.5 124.2 L81.7 121.7 L79.5 118.8 L77.8 115.3 L76.9 111.5 L76.8 107.8 L77.4 104.1 L78.8 100.4 L80.9 97.2 L83.5 94.6 L86.4 92.6 L89.9 91.0 L93.3 90.2"/><path d="M171.2 90.2 L175.2 90.1 L179.1 90.7 L182.6 92.0 L185.7 94.0 L188.5 96.5 L190.7 99.5 L192.2 102.7 L193.1 106.5 L193.2 110.2 L192.6 113.9 L191.2 117.6 L189.1 120.8 L186.5 123.4 L183.6 125.4 L180.1 127.0 L176.7 127.8 L172.7 127.9 L168.9 127.3 L165.3 126.0 L162.1 124.0 L159.5 121.7 L157.2 119.0 L155.5 115.7 L154.5 112.0 L154.2 108.3 L154.8 104.6 L156.2 100.9 L158.3 97.7 L160.9 94.9 L163.8 92.8 L167.3 91.2 L170.7 90.3 L171.2 90.2"/></g><g fill="none" stroke="#475569" stroke-width="1.2"><path d="M104.9 113.8 L108.9 115.8 L112.9 117.9 L116.7 120.3 L120.3 123.0 L123.5 126.1 L126.1 129.8 L127.8 134.0 L129.0 138.3 L129.7 142.8 L130.1 147.3 L130.4 151.7 L130.5 156.2 L130.6 160.7 L130.6 165.2 L130.6 169.7 L130.6 174.2 L130.5 178.7 L130.4 183.2 L130.3 187.7 L130.2 192.2 L130.1 196.7 L130.0 201.2 L129.9 205.7 L129.8 207.2"/><path d="M101.9 117.6 L104.6 121.2 L107.1 124.9 L109.5 128.7 L111.6 132.7 L113.3 136.8 L114.7 141.1 L115.7 145.5 L116.4 150.0 L116.8 154.5 L116.9 159.0 L116.9 163.5 L116.8 167.9 L116.6 172.4 L116.3 176.9 L115.9 181.4 L115.5 185.9 L115.0 190.4 L114.5 194.8 L114.0 199.3 L113.4 203.8 L113.0 206.8"/><path d="M97.4 119.7 L98.3 124.1 L99.1 128.6 L99.6 133.0 L100.0 137.5 L100.1 142.0 L100.1 146.5 L99.8 151.0 L99.4 155.5 L98.8 159.9 L98.0 164.4 L97.2 168.8 L96.2 173.2 L95.1 177.6 L94.0 181.9 L92.9 186.3 L91.6 190.6 L90.4 194.9 L89.0 199.2 L87.7 203.5 L86.8 206.4"/><path d="M92.6 119.7 L91.5 124.1 L90.3 128.4 L88.9 132.7 L87.5 137.0 L86.0 141.2 L84.3 145.4 L82.6 149.6 L80.7 153.7 L78.8 157.7 L76.8 161.7 L74.7 165.7 L72.6 169.7 L70.4 173.6 L68.1 177.5 L65.8 181.4 L63.5 185.3 L61.2 189.1 L58.8 192.9 L56.4 196.7 L54.0 200.5 L51.6 204.3 L49.9 206.8"/><path d="M88.1 117.6 L85.3 121.1 L82.4 124.5 L79.4 127.9 L76.4 131.2 L73.3 134.5 L70.2 137.8 L67.1 141.0 L63.9 144.2 L60.7 147.3 L57.4 150.4 L54.1 153.5 L50.8 156.5 L47.4 159.5 L44.1 162.5 L40.7 165.5 L37.3 168.4 L33.9 171.3 L30.4 174.2 L27.0 177.1 L23.5 180.0 L20.0 182.9 L16.6 185.7 L13.1 188.6 L11.9 189.5"/><path d="M85.1 113.8 L81.0 115.7 L76.9 117.6 L72.8 119.5 L68.7 121.3 L64.6 123.1 L60.5 124.9 L56.3 126.6 L52.2 128.4 L48.0 130.1 L43.9 131.8 L39.7 133.4 L35.5 135.1 L31.3 136.7 L27.1 138.4 L22.9 140.0 L18.7 141.6 L14.5 143.2 L11.7 144.2"/><path d="M84.0 109.0 L79.5 109.0 L75.0 109.0 L70.5 109.0 L66.0 109.0 L61.5 109.0 L57.0 109.0 L52.5 109.0 L48.0 109.0 L43.5 109.0 L39.0 109.0 L34.5 109.0 L30.0 109.0 L25.5 109.0 L21.0 109.0 L16.5 109.0 L12.0 109.0 L10.5 109.0"/><path d="M85.1 104.2 L81.0 102.3 L76.9 100.4 L72.8 98.5 L68.7 96.7 L64.6 94.9 L60.5 93.1 L56.3 91.4 L52.2 89.6 L48.0 87.9 L43.9 86.2 L39.7 84.6 L35.5 82.9 L31.3 81.3 L27.1 79.6 L22.9 78.0 L18.7 76.4 L14.5 74.8 L11.7 73.8"/><path d="M88.1 100.4 L85.3 96.9 L82.4 93.5 L79.4 90.1 L76.4 86.8 L73.3 83.5 L70.2 80.2 L67.1 77.0 L63.9 73.8 L60.7 70.7 L57.4 67.6 L54.1 64.5 L50.8 61.5 L47.4 58.5 L44.1 55.5 L40.7 52.5 L37.3 49.6 L33.9 46.7 L30.4 43.8 L27.0 40.9 L23.5 38.0 L20.0 35.1 L16.6 32.3 L13.1 29.4 L11.9 28.5"/><path d="M92.6 98.3 L91.5 93.9 L90.3 89.6 L88.9 85.3 L87.5 81.0 L86.0 76.8 L84.3 72.6 L82.6 68.4 L80.7 64.3 L78.8 60.3 L76.8 56.3 L74.7 52.3 L72.6 48.3 L70.4 44.4 L68.1 40.5 L65.8 36.6 L63.5 32.7 L61.2 28.9 L58.8 25.1 L56.4 21.3 L54.0 17.5 L51.6 13.7 L49.9 11.2"/><path d="M97.4 98.3 L98.3 93.9 L99.1 89.4 L99.6 85.0 L100.0 80.5 L100.1 76.0 L100.1 71.5 L99.8 67.0 L99.4 62.5 L98.8 58.1 L98.0 53.6 L97.2 49.2 L96.2 44.8 L95.1 40.4 L94.0 36.1 L92.9 31.7 L91.6 27.4 L90.4 23.1 L89.0 18.8 L87.7 14.5 L86.8 11.6"/><path d="M101.9 100.4 L104.6 96.8 L107.1 93.1 L109.5 89.3 L111.6 85.3 L113.3 81.2 L114.7 76.9 L115.7 72.5 L116.4 68.0 L116.8 63.5 L116.9 59.0 L116.9 54.5 L116.8 50.1 L116.6 45.6 L116.3 41.1 L115.9 36.6 L115.5 32.1 L115.0 27.6 L114.5 23.2 L114.0 18.7 L113.4 14.2 L113.0 11.2"/><path d="M104.9 104.2 L108.9 102.2 L112.9 100.1 L116.7 97.7 L120.3 95.0 L123.5 91.9 L126.1 88.2 L127.8 84.0 L129.0 79.7 L129.7 75.2 L130.1 70.7 L130.4 66.3 L130.5 61.8 L130.6 57.3 L130.6 52.8 L130.6 48.3 L130.6 43.8 L130.5 39.3 L130.4 34.8 L130.3 30.3 L130.2 25.8 L130.1 21.3 L130.0 16.8 L129.9 12.3 L129.8 10.8"/><path d="M186.0 109.0 L190.5 109.0 L195.0 109.0 L199.5 109.0 L204.0 109.0 L208.5 109.0 L213.0 109.0 L217.5 109.0 L222.0 109.0 L226.5 109.0 L231.0 109.0 L235.5 109.0 L240.0 109.0 L244.5 109.0 L249.0 109.0 L253.5 109.0 L258.0 109.0 L259.5 109.0"/><path d="M184.9 113.8 L189.0 115.7 L193.1 117.6 L197.2 119.5 L201.3 121.3 L205.4 123.1 L209.5 124.9 L213.7 126.6 L217.8 128.4 L222.0 130.1 L226.1 131.8 L230.3 133.4 L234.5 135.1 L238.7 136.7 L242.9 138.4 L247.1 140.0 L251.3 141.6 L255.5 143.2 L258.3 144.2"/><path d="M181.9 117.6 L184.7 121.1 L187.6 124.5 L190.6 127.9 L193.6 131.2 L196.7 134.5 L199.8 137.8 L202.9 141.0 L206.1 144.2 L209.3 147.3 L212.6 150.4 L215.9 153.5 L219.2 156.5 L222.6 159.5 L225.9 162.5 L229.3 165.5 L232.7 168.4 L236.1 171.3 L239.6 174.2 L243.0 177.1 L246.5 180.0 L250.0 182.9 L253.4 185.7 L256.9 188.6 L258.1 189.5"/><path d="M177.4 119.7 L178.5 124.1 L179.7 128.4 L181.1 132.7 L182.5 137.0 L184.0 141.2 L185.7 145.4 L187.4 149.6 L189.3 153.7 L191.2 157.7 L193.2 161.7 L195.3 165.7 L197.4 169.7 L199.6 173.6 L201.9 177.5 L204.2 181.4 L206.5 185.3 L208.8 189.1 L211.2 192.9 L213.6 196.7 L216.0 200.5 L218.4 204.3 L220.1 206.8"/><path d="M172.6 119.7 L171.7 124.1 L170.9 128.6 L170.4 133.0 L170.0 137.5 L169.9 142.0 L169.9 146.5 L170.2 151.0 L170.6 155.5 L171.2 159.9 L172.0 164.4 L172.8 168.8 L173.8 173.2 L174.9 177.6 L176.0 181.9 L177.1 186.3 L178.4 190.6 L179.6 194.9 L181.0 199.2 L182.3 203.5 L183.2 206.4"/><path d="M168.1 117.6 L165.4 121.2 L162.9 124.9 L160.5 128.7 L158.4 132.7 L156.7 136.8 L155.3 141.1 L154.3 145.5 L153.6 150.0 L153.2 154.5 L153.1 159.0 L153.1 163.5 L153.2 167.9 L153.4 172.4 L153.7 176.9 L154.1 181.4 L154.5 185.9 L155.0 190.4 L155.5 194.8 L156.0 199.3 L156.6 203.8 L157.0 206.8"/><path d="M165.1 113.8 L161.1 115.8 L157.1 117.9 L153.3 120.3 L149.7 123.0 L146.5 126.1 L143.9 129.8 L142.2 134.0 L141.0 138.3 L140.3 142.8 L139.9 147.3 L139.6 151.7 L139.5 156.2 L139.4 160.7 L139.4 165.2 L139.4 169.7 L139.4 174.2 L139.5 178.7 L139.6 183.2 L139.7 187.7 L139.8 192.2 L139.9 196.7 L140.0 201.2 L140.1 205.7 L140.2 207.2"/><path d="M165.1 104.2 L161.1 102.2 L157.1 100.1 L153.3 97.7 L149.7 95.0 L146.5 91.9 L143.9 88.2 L142.2 84.0 L141.0 79.7 L140.3 75.2 L139.9 70.7 L139.6 66.3 L139.5 61.8 L139.4 57.3 L139.4 52.8 L139.4 48.3 L139.4 43.8 L139.5 39.3 L139.6 34.8 L139.7 30.3 L139.8 25.8 L139.9 21.3 L140.0 16.8 L140.1 12.3 L140.2 10.8"/><path d="M168.1 100.4 L165.4 96.8 L162.9 93.1 L160.5 89.3 L158.4 85.3 L156.7 81.2 L155.3 76.9 L154.3 72.5 L153.6 68.0 L153.2 63.5 L153.1 59.0 L153.1 54.5 L153.2 50.1 L153.4 45.6 L153.7 41.1 L154.1 36.6 L154.5 32.1 L155.0 27.6 L155.5 23.2 L156.0 18.7 L156.6 14.2 L157.0 11.2"/><path d="M172.6 98.3 L171.7 93.9 L170.9 89.4 L170.4 85.0 L170.0 80.5 L169.9 76.0 L169.9 71.5 L170.2 67.0 L170.6 62.5 L171.2 58.1 L172.0 53.6 L172.8 49.2 L173.8 44.8 L174.9 40.4 L176.0 36.1 L177.1 31.7 L178.4 27.4 L179.6 23.1 L181.0 18.8 L182.3 14.5 L183.2 11.6"/><path d="M177.4 98.3 L178.5 93.9 L179.7 89.6 L181.1 85.3 L182.5 81.0 L184.0 76.8 L185.7 72.6 L187.4 68.4 L189.3 64.3 L191.2 60.3 L193.2 56.3 L195.3 52.3 L197.4 48.3 L199.6 44.4 L201.9 40.5 L204.2 36.6 L206.5 32.7 L208.8 28.9 L211.2 25.1 L213.6 21.3 L216.0 17.5 L218.4 13.7 L220.1 11.2"/><path d="M181.9 100.4 L184.7 96.9 L187.6 93.5 L190.6 90.1 L193.6 86.8 L196.7 83.5 L199.8 80.2 L202.9 77.0 L206.1 73.8 L209.3 70.7 L212.6 67.6 L215.9 64.5 L219.2 61.5 L222.6 58.5 L225.9 55.5 L229.3 52.5 L232.7 49.6 L236.1 46.7 L239.6 43.8 L243.0 40.9 L246.5 38.0 L250.0 35.1 L253.4 32.3 L256.9 29.4 L258.1 28.5"/><path d="M184.9 104.2 L189.0 102.3 L193.1 100.4 L197.2 98.5 L201.3 96.7 L205.4 94.9 L209.5 93.1 L213.7 91.4 L217.8 89.6 L222.0 87.9 L226.1 86.2 L230.3 84.6 L234.5 82.9 L238.7 81.3 L242.9 79.6 L247.1 78.0 L251.3 76.4 L255.5 74.8 L258.3 73.8"/></g><path d="M130.5 180.2 L133.9 174.3 L127.3 174.2Z" fill="#475569"/><path d="M115.6 184.4 L119.5 178.7 L112.9 178.1Z" fill="#475569"/><path d="M92.9 186.3 L97.6 181.4 L91.3 179.6Z" fill="#475569"/><path d="M62.8 186.6 L68.7 183.1 L63.0 179.7Z" fill="#475569"/><path d="M32.7 172.3 L39.4 170.9 L35.1 165.9Z" fill="#475569"/><path d="M29.9 137.3 L36.7 138.2 L34.3 132.0Z" fill="#475569"/><path d="M28.5 109.0 L34.5 112.3 L34.5 105.7Z" fill="#475569"/><path d="M29.9 80.7 L34.3 86.0 L36.7 79.8Z" fill="#475569"/><path d="M32.7 45.7 L35.1 52.1 L39.4 47.1Z" fill="#475569"/><path d="M62.8 31.4 L63.0 38.3 L68.7 34.9Z" fill="#475569"/><path d="M92.9 31.7 L91.3 38.4 L97.6 36.6Z" fill="#475569"/><path d="M115.6 33.6 L112.9 39.9 L119.5 39.3Z" fill="#475569"/><path d="M130.5 37.8 L127.3 43.8 L133.9 43.7Z" fill="#475569"/><path d="M241.5 109.0 L235.5 105.7 L235.5 112.3Z" fill="#475569"/><path d="M240.1 137.3 L235.7 132.0 L233.3 138.2Z" fill="#475569"/><path d="M237.3 172.3 L234.9 165.9 L230.6 170.9Z" fill="#475569"/><path d="M207.2 186.6 L207.0 179.7 L201.3 183.1Z" fill="#475569"/><path d="M177.1 186.3 L178.7 179.6 L172.4 181.4Z" fill="#475569"/><path d="M154.4 184.4 L157.1 178.1 L150.5 178.7Z" fill="#475569"/><path d="M139.5 180.2 L142.7 174.2 L136.1 174.3Z" fill="#475569"/><path d="M139.5 37.8 L136.1 43.7 L142.7 43.8Z" fill="#475569"/><path d="M154.4 33.6 L150.5 39.3 L157.1 39.9Z" fill="#475569"/><path d="M177.1 31.7 L172.4 36.6 L178.7 38.4Z" fill="#475569"/><path d="M207.2 31.4 L201.3 34.9 L207.0 38.3Z" fill="#475569"/><path d="M237.3 45.7 L230.6 47.1 L234.9 52.1Z" fill="#475569"/><path d="M240.1 80.7 L233.3 79.8 L235.7 86.0Z" fill="#475569"/><circle cx="95" cy="109" r="10" fill="#dc2626"/><text x="95" y="114" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">+</text><circle cx="175" cy="109" r="10" fill="#dc2626"/><text x="175" y="114" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">+</text><circle cx="135" cy="109" r="3" fill="#92400e"/><text x="135" y="226" text-anchor="middle" font-family="Inter,Segoe UI,sans-serif" font-size="13" font-weight="700" fill="#1f2937">(d) Two equal positive charges</text></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="12.5" fill="#1f2937"><line x1="120" y1="500" x2="150" y2="500" stroke="#d97706" stroke-width="1.8" stroke-dasharray="5 3"/><text x="156" y="504">equipotential surface</text><line x1="320" y1="500" x2="350" y2="500" stroke="#475569" stroke-width="1.4"/><text x="356" y="504">electric field line</text></g>
</svg>
"""),
("dipole-potential", "Potential of a dipole at P: for r ≫ a, r₁ ≈ r − a cos θ and r₂ ≈ r + a cos θ, giving V = p cos θ/(4πε₀r²). V = 0 on the equatorial line (θ = 90°).", """
<svg viewBox="0 0 540 300" role="img" aria-labelledby="t-dv" xmlns="http://www.w3.org/2000/svg">
<title id="t-dv">Geometry for the potential of an electric dipole at a point P at distance r and angle θ from the dipole axis</title>
<defs><marker id="dv-k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#1f2937"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<line x1="60" y1="215" x2="400" y2="215" stroke="#cbd5e1" stroke-dasharray="5 4"/>
<text x="404" y="219" fill="#64748b" font-size="12">dipole axis</text>
<line x1="179.3" y1="239.6" x2="200" y2="215" stroke="#94a3b8" stroke-dasharray="3 3"/>
<line x1="200" y1="215" x2="338.2" y2="50.3" stroke="#1f2937" stroke-width="2"/>
<line x1="150" y1="215" x2="338.2" y2="50.3" stroke="#2563eb" stroke-width="1.6"/>
<line x1="250" y1="215" x2="338.2" y2="50.3" stroke="#dc2626" stroke-width="1.6"/>
<line x1="250" y1="215" x2="220.7" y2="190.4" stroke="#94a3b8" stroke-dasharray="3 3"/>
<line x1="150" y1="215" x2="179.3" y2="239.6" stroke="#94a3b8" stroke-dasharray="3 3"/>
<path d="M226 215 A26 26 0 0 0 216.7 195.1" fill="none" stroke="#1f2937" stroke-width="1.3"/>
<text x="214" y="211" font-size="12" font-weight="700">θ</text>
<circle cx="150" cy="215" r="11" fill="#2563eb"/><text x="150" y="220" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">−</text>
<circle cx="250" cy="215" r="11" fill="#dc2626"/><text x="250" y="220" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">+</text>
<text x="128" y="244">A (−q)</text><text x="252" y="244">B (+q)</text>
<circle cx="200" cy="215" r="3" fill="#1f2937"/><text x="194" y="262">O</text>
<line x1="150" y1="280" x2="250" y2="280" stroke="#64748b" marker-start="url(#dv-k)" marker-end="url(#dv-k)"/>
<rect x="189" y="272" width="22" height="14" fill="#fff"/><text x="200" y="284" text-anchor="middle" font-size="12">2a</text>
<circle cx="338.2" cy="50.3" r="4" fill="#1f2937"/><text x="346" y="46" font-weight="700">P</text>
<text x="252" y="118" font-weight="700">r</text>
<text x="300" y="150" fill="#dc2626" font-weight="700">r₁</text>
<text x="222" y="104" fill="#2563eb" font-weight="700">r₂</text>
<line x1="296" y1="212" x2="360" y2="212" stroke="#1f2937" stroke-width="2" marker-end="url(#dv-k)"/>
<text x="366" y="196" font-weight="700">p</text>
<rect x="16" y="14" width="190" height="104" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="28" y="36">For r ≫ a:</text>
<text x="28" y="58">r₁ ≈ r − a cos θ</text>
<text x="28" y="78">r₂ ≈ r + a cos θ</text>
<text x="28" y="104" font-weight="700">V = p cos θ / (4πε₀r²)</text>
</g>
</svg>
"""),
("parallel-plate", "Parallel plate capacitor. (a) Uniform field E₀ = σ/ε₀ between the plates. (b) A dielectric slab develops induced surface charges ∓σₚ, which reduce the field inside it to E₀/K and raise the capacitance.", """
<svg viewBox="0 0 560 330" role="img" aria-labelledby="t-cp" xmlns="http://www.w3.org/2000/svg">
<title id="t-cp">Parallel plate capacitor without and with a dielectric slab between the plates</title>
<defs>
<marker id="cp-k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#1f2937"/></marker>
<marker id="cp-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#15803d"/></marker>
</defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- (a) -->
<rect x="62" y="50" width="8" height="200" fill="#dc2626"/>
<rect x="190" y="50" width="8" height="200" fill="#2563eb"/>
<g fill="#dc2626" font-weight="700" font-size="14"><text x="74" y="72">+</text><text x="74" y="112">+</text><text x="74" y="152">+</text><text x="74" y="192">+</text><text x="74" y="232">+</text></g>
<g fill="#2563eb" font-weight="700" font-size="14"><text x="178" y="72">−</text><text x="178" y="112">−</text><text x="178" y="152">−</text><text x="178" y="192">−</text><text x="178" y="232">−</text></g>
<g stroke="#15803d" stroke-width="1.6" marker-end="url(#cp-g)"><line x1="90" y1="68" x2="172" y2="68"/><line x1="90" y1="108" x2="172" y2="108"/><line x1="90" y1="148" x2="172" y2="148"/><line x1="90" y1="188" x2="172" y2="188"/><line x1="90" y1="228" x2="172" y2="228"/></g>
<rect x="104" y="120" width="52" height="18" rx="4" fill="#fff"/><text x="130" y="134" text-anchor="middle" fill="#15803d" font-weight="700">E₀</text>
<text x="40" y="40" fill="#dc2626" font-weight="700">+Q</text><text x="194" y="40" fill="#2563eb" font-weight="700">−Q</text>
<line x1="66" y1="266" x2="194" y2="266" stroke="#64748b" marker-start="url(#cp-k)" marker-end="url(#cp-k)"/>
<rect x="122" y="258" width="16" height="15" fill="#fff"/><text x="130" y="270" text-anchor="middle">d</text>
<text x="130" y="296" text-anchor="middle" font-weight="700">(a) Air / vacuum</text>
<text x="130" y="318" text-anchor="middle">E₀ = σ/ε₀, &#160;C₀ = ε₀A/d</text>
<!-- (b) -->
<rect x="390" y="50" width="80" height="200" fill="#fde68a" fill-opacity=".75" stroke="#b45309" stroke-width="1.4"/>
<rect x="322" y="50" width="8" height="200" fill="#dc2626"/>
<rect x="530" y="50" width="8" height="200" fill="#2563eb"/>
<g fill="#2563eb" font-weight="700" font-size="13"><text x="393" y="80">−</text><text x="393" y="130">−</text><text x="393" y="180">−</text><text x="393" y="230">−</text></g>
<g fill="#dc2626" font-weight="700" font-size="13"><text x="459" y="80">+</text><text x="459" y="130">+</text><text x="459" y="180">+</text><text x="459" y="230">+</text></g>
<g stroke="#15803d" stroke-width="1.6" marker-end="url(#cp-g)">
<line x1="334" y1="68" x2="384" y2="68"/><line x1="334" y1="148" x2="384" y2="148"/><line x1="334" y1="228" x2="384" y2="228"/>
<line x1="476" y1="68" x2="524" y2="68"/><line x1="476" y1="148" x2="524" y2="148"/><line x1="476" y1="228" x2="524" y2="228"/>
<line x1="414" y1="108" x2="442" y2="108"/><line x1="414" y1="188" x2="442" y2="188"/>
</g>
<text x="359" y="104" text-anchor="middle" fill="#15803d" font-weight="700">E₀</text><text x="500" y="104" text-anchor="middle" fill="#15803d" font-weight="700">E₀</text>
<rect x="404" y="130" width="52" height="38" rx="4" fill="#fff" fill-opacity=".9"/>
<text x="430" y="146" text-anchor="middle" fill="#15803d" font-weight="700">E₀/K</text>
<text x="430" y="162" text-anchor="middle" font-size="12" fill="#92400e">slab, K</text>
<text x="300" y="40" fill="#dc2626" font-weight="700">+Q</text><text x="514" y="40" fill="#2563eb" font-weight="700">−Q</text>
<text x="352" y="40" font-size="12" fill="#2563eb">−σₚ</text><text x="476" y="40" font-size="12" fill="#dc2626">+σₚ</text>
<line x1="390" y1="44" x2="397" y2="54" stroke="#64748b"/><line x1="476" y1="44" x2="466" y2="54" stroke="#64748b"/>
<line x1="390" y1="262" x2="470" y2="262" stroke="#64748b" marker-start="url(#cp-k)" marker-end="url(#cp-k)"/>
<rect x="424" y="254" width="12" height="15" fill="#fff"/><text x="430" y="266" text-anchor="middle">t</text>
<line x1="326" y1="280" x2="534" y2="280" stroke="#64748b" marker-start="url(#cp-k)" marker-end="url(#cp-k)"/>
<rect x="422" y="272" width="16" height="15" fill="#fff"/><text x="430" y="284" text-anchor="middle">d</text>
<text x="430" y="302" text-anchor="middle" font-weight="700">(b) Dielectric slab of thickness t</text>
<text x="430" y="322" text-anchor="middle">C = ε₀A / (d − t + t/K)</text>
</g>
</svg>
"""),
("combinations", "Capacitors in series carry the same charge and share the voltage; capacitors in parallel have the same voltage and share the charge.", """
<svg viewBox="0 0 560 300" role="img" aria-labelledby="t-cb" xmlns="http://www.w3.org/2000/svg">
<title id="t-cb">Capacitors connected in series and in parallel across a battery of voltage V</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- series -->
<g stroke="#1f2937" stroke-width="2" fill="none">
<path d="M30 90 L66 90 M74 90 L126 90 M134 90 L186 90 M194 90 L240 90 L240 210 L145 210 M131 210 L30 210 L30 90"/>
</g>
<g stroke="#1f2937" stroke-width="3.2">
<line x1="66" y1="70" x2="66" y2="110"/><line x1="74" y1="70" x2="74" y2="110"/>
<line x1="126" y1="70" x2="126" y2="110"/><line x1="134" y1="70" x2="134" y2="110"/>
<line x1="186" y1="70" x2="186" y2="110"/><line x1="194" y1="70" x2="194" y2="110"/>
<line x1="131" y1="194" x2="131" y2="226"/><line x1="145" y1="202" x2="145" y2="218" stroke-width="4"/>
</g>
<g font-weight="700"><text x="70" y="62" text-anchor="middle">C₁</text><text x="130" y="62" text-anchor="middle">C₂</text><text x="190" y="62" text-anchor="middle">C₃</text></g>
<g font-size="12"><text x="52" y="128" fill="#dc2626">+Q</text><text x="76" y="128" fill="#2563eb">−Q</text><text x="112" y="128" fill="#dc2626">+Q</text><text x="136" y="128" fill="#2563eb">−Q</text><text x="172" y="128" fill="#dc2626">+Q</text><text x="196" y="128" fill="#2563eb">−Q</text></g>
<g fill="#475569"><text x="70" y="148" text-anchor="middle">V₁</text><text x="130" y="148" text-anchor="middle">V₂</text><text x="190" y="148" text-anchor="middle">V₃</text></g>
<text x="138" y="244" text-anchor="middle">V</text>
<text x="124" y="188" font-size="12" fill="#dc2626">+</text><text x="148" y="190" font-size="12" fill="#2563eb">−</text>
<text x="135" y="272" text-anchor="middle" font-weight="700">(a) Series: same Q, V = V₁ + V₂ + V₃</text>
<text x="135" y="292" text-anchor="middle">1/C = 1/C₁ + 1/C₂ + 1/C₃</text>
<!-- parallel -->
<g stroke="#1f2937" stroke-width="2" fill="none">
<path d="M330 50 L330 210 L411 210 M425 210 L510 210 L510 50"/>
<path d="M330 50 L416 50 M424 50 L510 50"/>
<path d="M330 100 L416 100 M424 100 L510 100"/>
<path d="M330 150 L416 150 M424 150 L510 150"/>
</g>
<g stroke="#1f2937" stroke-width="3.2">
<line x1="416" y1="34" x2="416" y2="66"/><line x1="424" y1="34" x2="424" y2="66"/>
<line x1="416" y1="84" x2="416" y2="116"/><line x1="424" y1="84" x2="424" y2="116"/>
<line x1="416" y1="134" x2="416" y2="166"/><line x1="424" y1="134" x2="424" y2="166"/>
<line x1="411" y1="194" x2="411" y2="226"/><line x1="425" y1="202" x2="425" y2="218" stroke-width="4"/>
</g>
<g font-weight="700"><text x="440" y="44">C₁</text><text x="440" y="94">C₂</text><text x="440" y="144">C₃</text></g>
<g font-size="12" fill="#475569"><text x="340" y="44">Q₁ = C₁V</text><text x="340" y="94">Q₂ = C₂V</text><text x="340" y="144">Q₃ = C₃V</text></g>
<text x="418" y="244" text-anchor="middle">V</text>
<text x="404" y="188" font-size="12" fill="#dc2626">+</text><text x="428" y="190" font-size="12" fill="#2563eb">−</text>
<text x="420" y="272" text-anchor="middle" font-weight="700">(b) Parallel: same V, Q = Q₁ + Q₂ + Q₃</text>
<text x="420" y="292" text-anchor="middle">C = C₁ + C₂ + C₃</text>
</g>
</svg>
"""),
],
"formulas": [
("Potential", "V = W/q; 1 V = 1 J C⁻¹", "W = 8 × 10⁻⁵ J for 2 nC ⇒ V = 4 × 10⁴ V"),
("Point charge", "V = q/(4πε₀r)", "4 × 10⁻⁷ C at 9 cm ⇒ V = 4 × 10⁴ V"),
("Dipole", "V = p cos θ/(4πε₀r²)", "p = 2 × 10⁻⁸ C m, r = 0.1 m: θ = 0° ⇒ 1.8 × 10⁴ V; θ = 90° ⇒ 0"),
("System of charges", "V = (1/4πε₀) Σ qᵢ/rᵢ (scalar sum)", "equal and opposite charges: V = 0 at the midpoint"),
("Field from potential", "E = −dV/dl; |E| = |δV|/δl", "10 V across 2 mm ⇒ E = 5000 V m⁻¹"),
("PE of two charges", "U = q₁q₂/(4πε₀r₁₂)", "7 µC, −2 µC, 18 cm ⇒ U = −0.7 J"),
("Charge in external field", "U = qV; 1 eV = 1.6 × 10⁻¹⁹ J", "electron through 100 V gains 100 eV"),
("Dipole in uniform field", "U = −pE cos θ = −p · E", "0° → 180°: W = 2pE"),
("Capacitance", "C = Q/V (farad)", "1 µF at 12 V ⇒ Q = 12 µC"),
("Parallel plate", "C₀ = ε₀A/d", "A = 6 × 10⁻³ m², d = 3 mm ⇒ 17.7 pF"),
("Full dielectric", "C = Kε₀A/d = KC₀", "K = 6 ⇒ 106 pF"),
("Dielectric slab", "C = ε₀A/(d − t + t/K)", "t = d/2, K = 4 ⇒ C = 1.6 C₀"),
("Series", "1/C = 1/C₁ + 1/C₂ + …; same Q", "3 µF and 6 µF ⇒ 2 µF"),
("Parallel", "C = C₁ + C₂ + …; same V", "2 µF and 4 µF ⇒ 6 µF"),
("Energy stored", "U = Q²/2C = ½CV² = ½QV", "6 µF at 12 V ⇒ 432 µJ"),
("Energy density", "u = ½ε₀E²", "E = 3 × 10⁶ V m⁻¹ ⇒ u ≈ 40 J m⁻³"),
],
"worked": [
("What is the work done in moving a charge of 2 µC from one point to another on an equipotential surface? Give a reason. (1 mark)", """
<p class="ans"><b>Zero.</b> W = q(V<sub>B</sub> − V<sub>A</sub>), and V<sub>B</sub> = V<sub>A</sub> on an equipotential surface, so W = 2 × 10⁻⁶ × 0 = 0.</p>
"""),
("Two point charges 5 × 10⁻⁸ C and −3 × 10⁻⁸ C are 16 cm apart. At what points on the line joining them is the electric potential zero? Take V = 0 at infinity. (3 marks)", """
<ol>
<li>Let the positive charge be at the origin and the negative charge at x = 16 cm. V = 0 where k(5 × 10⁻⁸)/r₁ = k(3 × 10⁻⁸)/r₂, i.e. 5/r₁ = 3/r₂ (r₁, r₂ from the positive and negative charge).</li>
<li><b>Between the charges</b> (r₁ = x, r₂ = 16 − x): 5(16 − x) = 3x ⇒ 80 = 8x ⇒ <b>x = 10 cm</b> from the positive charge.</li>
<li><b>Outside, beyond the negative charge</b> (r₁ = x, r₂ = x − 16): 5(x − 16) = 3x ⇒ 2x = 80 ⇒ <b>x = 40 cm</b> from the positive charge.</li>
</ol>
<p class="ans">V = 0 at <b>10 cm</b> and at <b>40 cm</b> from the positive charge, on the side of the negative charge. (Check: 5/10 − 3/6 = 0 and 5/40 − 3/24 = 0.) No such point exists beyond the positive charge, because there the larger charge is always nearer.</p>
"""),
("Two charges 7 µC and −2 µC are placed at (0, 0, 0) and (0, 0, 18 cm) in vacuum. Find the electrostatic potential energy of the system and the work needed to separate them to infinity. (2 marks)", """
<ol>
<li>U = kq₁q₂/r = (9 × 10⁹ × 7 × 10⁻⁶ × (−2 × 10⁻⁶))/0.18 = (−0.126)/0.18 = <b>−0.7 J</b>.</li>
<li>To separate them, the final energy is 0, so work needed = 0 − (−0.7) = <b>0.7 J</b>. The energy is negative because the charges attract.</li>
</ol>
"""),
("Capacitors of 3 µF and 6 µF are joined in series, and this pair is connected in parallel with a 4 µF capacitor. The combination is connected to a 12 V battery. Find (a) the equivalent capacitance, (b) the charge on each capacitor, (c) the voltage across the 3 µF and 6 µF capacitors, (d) the total energy stored. (3 marks)", """
<ol>
<li>(a) Series pair: 1/C<sub>s</sub> = 1/3 + 1/6 = 1/2 ⇒ C<sub>s</sub> = 2 µF. With 4 µF in parallel: <b>C = 2 + 4 = 6 µF</b>.</li>
<li>(b) Each branch has 12 V across it. 4 µF: Q = 4 × 12 = <b>48 µC</b>. Series branch: Q = C<sub>s</sub>V = 2 × 12 = <b>24 µC</b> on both the 3 µF and the 6 µF capacitor (series ⇒ same charge). Total = 72 µC = CV ✓.</li>
<li>(c) V₃ = 24/3 = <b>8 V</b>; V₆ = 24/6 = <b>4 V</b>; 8 + 4 = 12 V ✓. The smaller capacitor takes the larger voltage.</li>
<li>(d) U = ½CV² = ½ × 6 × 10⁻⁶ × 12² = <b>4.32 × 10⁻⁴ J</b> (432 µJ).</li>
</ol>
"""),
("A 600 pF capacitor is charged by a 200 V supply. It is then disconnected and connected to another uncharged 600 pF capacitor. How much electrostatic energy is lost in the process? (2 marks)", """
<ol>
<li>Initial energy: U₁ = ½CV² = ½ × 600 × 10⁻¹² × 200² = 1.2 × 10⁻⁵ J. Charge Q = CV = 1.2 × 10⁻⁷ C.</li>
<li>Charge is shared until the voltages are equal: common V = Q/(C + C) = 1.2 × 10⁻⁷/(1200 × 10⁻¹²) = 100 V.</li>
<li>Final energy: U₂ = ½ × 1200 × 10⁻¹² × 100² = 6 × 10⁻⁶ J.</li>
</ol>
<p class="ans">Energy lost = 1.2 × 10⁻⁵ − 6 × 10⁻⁶ = <b>6 × 10⁻⁶ J</b> — half the original energy, dissipated as heat and radiation in the connecting wires.</p>
"""),
("A parallel plate capacitor with air between the plates has plate area 6 × 10⁻³ m² and separation 3 mm. (a) Find its capacitance and the charge on each plate when it is connected to a 100 V supply. (b) A mica sheet (K = 6) of thickness 3 mm is now inserted. Find the new charge if the supply stays connected. (c) What happens to the voltage and the energy if the supply had been disconnected before inserting the mica? (3 marks)", """
<ol>
<li>(a) C₀ = ε₀A/d = (8.854 × 10⁻¹² × 6 × 10⁻³)/(3 × 10⁻³) = <b>1.77 × 10⁻¹¹ F (17.7 pF)</b>. Q₀ = C₀V = 17.7 × 10⁻¹² × 100 = <b>1.77 × 10⁻⁹ C</b>.</li>
<li>(b) The sheet fills the gap, so C = KC₀ = 6 × 17.7 = 106 pF. V stays 100 V, so Q = CV = <b>1.06 × 10⁻⁸ C</b> — six times larger; the battery supplies the extra charge.</li>
<li>(c) Disconnected: Q stays 1.77 × 10⁻⁹ C, so V = Q/C = 100/6 ≈ <b>16.7 V</b>. Energy U = Q²/2C falls from 8.85 × 10⁻⁸ J to 1.48 × 10⁻⁸ J, i.e. to <b>1/K = 1/6</b> of its value.</li>
</ol>
"""),
("(a) Derive an expression for the electric potential at a point at distance r from the centre of an electric dipole, along a line making an angle θ with the dipole moment, for r ≫ a. (b) Write the potential on the axial and equatorial lines. (c) A dipole of moment 5 × 10⁻⁹ C m lies in a uniform field of 4 × 10⁴ N C⁻¹. Find its potential energy when p makes 60° with E, and the work needed to turn it from the stable to the unstable position. (5 marks)", """
<ol>
<li>(a) Let −q be at A and +q at B, AB = 2a, centre O, and p = q × 2a along AB. P is at distance r from O with ∠POB = θ. Let r₁ = BP and r₂ = AP.</li>
<li>By superposition (potential is a scalar): V = (1/4πε₀)(q/r₁ − q/r₂).</li>
<li>From the triangles, r₁² = r² + a² − 2ar cos θ ≈ r²(1 − 2a cos θ/r) and r₂² ≈ r²(1 + 2a cos θ/r), neglecting a²/r² since r ≫ a.</li>
<li>Using the binomial approximation: 1/r₁ ≈ (1/r)(1 + a cos θ/r) and 1/r₂ ≈ (1/r)(1 − a cos θ/r). So 1/r₁ − 1/r₂ = 2a cos θ/r².</li>
<li>V = (q/4πε₀) · 2a cos θ/r² ⇒ <b>V = p cos θ/(4πε₀r²) = p · r̂/(4πε₀r²)</b>.</li>
<li>(b) Axial line, θ = 0°: <b>V = p/(4πε₀r²)</b> (−p/(4πε₀r²) on the −q side, θ = 180°). Equatorial line, θ = 90°: <b>V = 0</b>.</li>
<li>(c) U = −pE cos θ = −5 × 10⁻⁹ × 4 × 10⁴ × cos 60° = −2 × 10⁻⁴ × 0.5 = <b>−1 × 10⁻⁴ J</b>.</li>
<li>Stable (θ = 0°) to unstable (θ = 180°): W = pE(cos 0° − cos 180°) = 2pE = 2 × 2 × 10⁻⁴ = <b>4 × 10⁻⁴ J</b>.</li>
</ol>
"""),
("(a) Derive the expression for the capacitance of a parallel plate capacitor with air between the plates. (b) Show how the capacitance changes when a dielectric slab of thickness t and dielectric constant K (t &lt; d) is placed between the plates. (c) For A = 0.01 m², d = 5 mm, t = 3 mm and K = 3, find the capacitance with and without the slab. (5 marks)", """
<ol>
<li>(a) Plates of area A, separation d, charges ±Q; σ = Q/A. Each plate acts like a large sheet with field σ/2ε₀. Between the plates the two fields point the same way and add; outside they cancel.</li>
<li>So between the plates E₀ = σ/ε₀ = Q/(ε₀A), uniform. Potential difference V = E₀d = Qd/(ε₀A).</li>
<li><b>C₀ = Q/V = ε₀A/d</b>.</li>
<li>(b) With the slab in place, the field in the two air gaps (total thickness d − t) is still E₀. Inside the slab polarisation reduces it to E₀/K.</li>
<li>V = E₀(d − t) + (E₀/K)t = (Q/ε₀A)(d − t + t/K).</li>
<li><b>C = Q/V = ε₀A/(d − t + t/K)</b>. Since t/K &lt; t, the denominator is smaller than d, so C &gt; C₀: the capacitance increases.</li>
<li>(c) C₀ = 8.854 × 10⁻¹² × 0.01/(5 × 10⁻³) = <b>1.77 × 10⁻¹¹ F (17.7 pF)</b>.</li>
<li>With slab: d − t + t/K = 5 − 3 + 1 = 3 mm, so C = 8.854 × 10⁻¹⁴/(3 × 10⁻³) = <b>2.95 × 10⁻¹¹ F (29.5 pF)</b>, i.e. 5/3 times C₀.</li>
</ol>
"""),
],
"mistakes": [
("Treating potential as a vector", "Adding the potentials of charges with directions or cos θ factors, or cancelling a +q and −q potential “because they point opposite ways”.", "Potential is a scalar: add q/r terms with their signs. Directions belong to E, not V."),
("Zero potential means zero field (or vice versa)", "“On the equatorial line of a dipole V = 0, so E = 0.” / “Inside a charged shell E = 0, so V = 0.”", "E is the rate of change of V. Equatorial line: V = 0 but E = kp/r³. Inside a shell: E = 0 but V = q/(4πε₀R), constant."),
("Wrong sign of potential energy", "Writing U = +0.7 J for 7 µC and −2 µC, or dropping the sign.", "Put the signs of the charges into U = kq₁q₂/r. Unlike charges give negative U."),
("Mixing up series and parallel rules", "Using C = C₁ + C₂ for series, as for resistors in series.", "Capacitors are the reverse of resistors: series 1/C = Σ1/Cᵢ (same Q); parallel C = ΣCᵢ (same V)."),
("Ignoring whether the battery is connected", "“A dielectric always increases the stored energy.”", "Battery connected (V fixed): U becomes K times. Disconnected (Q fixed): U becomes 1/K times. State which quantity stays constant first."),
("Unit slips in capacitor numericals", "Using d in mm, A in cm² or C in pF without converting.", "Convert to m, m² and F before using C = ε₀A/d or U = ½CV²."),
("Charge inside a conductor", "“The charge given to a hollow conductor spreads through its volume.”", "In equilibrium E = 0 inside and the excess charge lies on the outer surface only."),
],
"revision": [
"Electrostatic force is conservative, so potential energy and potential can be defined.",
"V = work done per unit positive charge from infinity (no acceleration); 1 V = 1 J C⁻¹; scalar.",
"Point charge: V = q/(4πε₀r) ∝ 1/r; sign of V = sign of q.",
"Dipole: V = p cos θ/(4πε₀r²) ∝ 1/r²; V = 0 on the equatorial line.",
"System of charges: V = Σ kqᵢ/rᵢ — an algebraic sum.",
"Shell: V = q/(4πε₀R) everywhere inside (constant), q/(4πε₀r) outside.",
"Equipotentials: no work along them, ⊥ to E, never intersect, crowded where E is strong.",
"E = −dV/dl: E points towards decreasing potential.",
"Two charges: U = q₁q₂/(4πε₀r₁₂); three charges: sum over the three pairs.",
"Charge in external field: U = qV; 1 eV = 1.6 × 10⁻¹⁹ J.",
"Dipole in uniform field: U = −pE cos θ; min at 0° (stable), max at 180° (unstable); 0°→180° needs 2pE.",
"Conductor: E = 0 inside, charge on surface, surface equipotential, E = σ/ε₀ just outside; shielding.",
"Dielectric: polarisation reduces field to E₀/K; K = ε/ε₀ = 1 + χₑ.",
"C = Q/V (farad); parallel plate C₀ = ε₀A/d; with dielectric KC₀; slab ε₀A/(d − t + t/K).",
"Series: 1/C = Σ1/Cᵢ, same Q; parallel: C = ΣCᵢ, same V.",
"U = Q²/2C = ½CV² = ½QV; energy density u = ½ε₀E²; charge sharing always loses energy.",
],
"practice": [
("chapters/electrostatics-12.html", "Electrostatics chapter quiz"),
("cbse-class-12-physics-mock-papers.html", "Class 12 Physics mock papers"),
("virtual-labs/physics/index.html", "Physics virtual labs"),
("formula-board/", "Formula Board revision cards"),
],
}
