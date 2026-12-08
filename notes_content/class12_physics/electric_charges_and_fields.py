"""Class 12 Physics — Chapter 1: Electric Charges and Fields (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "electric-charges-and-fields",
"class": "12", "subject": "Physics", "subject_slug": "physics", "number": 1,
"title": "Electric Charges and Fields",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-08",
"unit": "Unit I · Electrostatics",
"description": "CBSE Class 12 Physics Chapter 1 notes: properties of charge, Coulomb's law, superposition, electric field and field lines, electric dipole, torque on a dipole, electric flux and Gauss's law with its three applications — with diagrams, derivations, solved numericals and common mistakes.",
"glance": """
<p>Charges at rest push and pull on each other. This chapter measures that push with <b>Coulomb's law</b>, describes it with the idea of an <b>electric field</b>, and then uses <b>Gauss's law</b> to find fields of symmetric charge distributions in two lines of working. Units I and II together carry 16 marks, and derivations from this chapter are regular 3- and 5-mark questions.</p>
<ul>
  <li>Coulomb's law in vector form and the <b>superposition principle</b> for several charges.</li>
  <li>Field of a <b>dipole</b> on the axial and equatorial lines — derivation and the ratio 2 : 1.</li>
  <li><b>Torque on a dipole</b> in a uniform field, τ = p × E, and why the net force is zero.</li>
  <li>Properties of <b>field lines</b> and drawing them for given charge pairs.</li>
  <li><b>Gauss's law</b> and the fields of a long wire, an infinite sheet and a thin spherical shell.</li>
</ul>
""",
"concepts": [
("Electric charge and the two kinds of charge", """
<p>When a glass rod is rubbed with silk, or amber with wool, the rubbed bodies attract light objects such as bits of paper. Such bodies are said to be <b>electrified</b> or charged. Simple experiments with pith balls hung on threads show two things: two glass rods rubbed with silk <b>repel</b> each other, while a glass rod and a plastic rod rubbed with fur <b>attract</b>. So there are exactly two kinds of charge, named <b>positive</b> (glass rubbed with silk) and <b>negative</b> (plastic rubbed with fur) by Benjamin Franklin. <b>Like charges repel; unlike charges attract.</b></p>
<p>Rubbing does not create charge: it <b>transfers electrons</b>. The body that loses electrons becomes positive and the one that gains them becomes negative by the same amount. A <b>gold-leaf electroscope</b> detects charge: when a charged body touches the metal knob, charge flows to the two thin leaves, which then repel and diverge. The wider the divergence, the greater the charge.</p>
"""),
("Conductors and insulators", """
<p><b>Conductors</b> (metals, the human body, the earth, salt water) allow charge to move freely because they contain free electrons. Charge given to a conductor spreads over its whole surface at once. <b>Insulators</b> (glass, plastic, rubber, dry wood) do not allow charge to move, so charge placed on them stays where it is put. A metal rod held in the hand cannot be charged by rubbing, as the charge leaks through the body to the earth. Connecting a charged conductor to the earth so that it loses its excess charge is called <b>earthing</b> or grounding.</p>
"""),
("Basic properties of electric charge", """
<ul>
  <li><b>Additivity.</b> Charge is a scalar. The total charge of a system is the algebraic sum of the individual charges, signs included: +3 C, −5 C and +1 C together make −1 C.</li>
  <li><b>Conservation.</b> The total charge of an isolated system never changes. Charge can be transferred, and pairs of opposite charges can be created or destroyed together, but net charge cannot be made or lost. When a neutron decays into a proton and an electron, the total charge stays zero.</li>
  <li><b>Quantisation.</b> Every free charge is an integral multiple of the basic charge e:</li>
</ul>
<p class="eq">q = ne, &nbsp; n = 0, ±1, ±2, … &nbsp;&nbsp; e = 1.6 × 10⁻¹⁹ C</p>
<p>An electron carries −e and a proton +e. Since e is tiny (1 µC is about 10¹³ e), quantisation can be ignored for large-scale charges. The SI unit of charge is the <b>coulomb (C)</b>.</p>
"""),
("Coulomb's law", """
<p>The force between two stationary point charges q₁ and q₂ separated by a distance r in vacuum is directly proportional to the product of the charges and inversely proportional to the square of the distance, and acts along the line joining them:</p>
<p class="eq">F = k|q₁q₂| / r², &nbsp;&nbsp; k = 1/(4πε₀) = 9 × 10⁹ N m² C⁻²</p>
<p>Here ε₀ = 8.854 × 10⁻¹² C² N⁻¹ m⁻² is the <b>permittivity of free space</b>. <b>One coulomb</b> is the charge that, placed 1 m from an equal charge in vacuum, repels it with a force of 9 × 10⁹ N.</p>
<p><b>Vector form.</b> If r₂₁ is the vector from q₁ to q₂, the force on q₂ due to q₁ is</p>
<p class="eq">F₂₁ = (1/4πε₀) · (q₁q₂ / r₂₁²) · r̂₂₁</p>
<p>The same formula works for either sign: if q₁q₂ &gt; 0 the force points away from q₁ (repulsion); if q₁q₂ &lt; 0 it points towards q₁ (attraction). Swapping the labels gives F₁₂ = −F₂₁, so Coulomb forces obey Newton's third law.</p>
<p><b>Compared with gravity.</b> Both are inverse-square laws, but the electric force can attract or repel and is enormously stronger: between an electron and a proton it is about 10³⁹ times their gravitational attraction. In a medium of dielectric constant K the force is reduced to F/K.</p>
"""),
("Forces between multiple charges: superposition", """
<p>The force between two charges is not affected by the presence of other charges. So the <b>net force on any charge is the vector sum of the forces exerted on it by each of the other charges separately</b> — the superposition principle:</p>
<p class="eq">F₁ = F₁₂ + F₁₃ + … + F₁ₙ</p>
<p>In practice: find each force's magnitude with Coulomb's law, decide its direction (repulsion or attraction) on a sketch, then add the vectors using the parallelogram law or components. For two equal forces F at an angle θ, the resultant is 2F cos(θ/2).</p>
"""),
("Electric field", """
<p>A charge modifies the space around it so that any other charge placed there feels a force. This modified space is the <b>electric field</b>. The field at a point is the force per unit positive test charge placed there:</p>
<p class="eq">E = F / q₀ &nbsp;&nbsp; (unit N C⁻¹, or V m⁻¹)</p>
<p>The test charge q₀ is taken vanishingly small so that it does not disturb the charges producing the field. For a point charge Q, the field at distance r is</p>
<p class="eq">E = (1/4πε₀) · Q / r² · r̂</p>
<p>It points radially outward for positive Q and inward for negative Q, and has the same magnitude everywhere on a sphere centred on Q (spherical symmetry). A charge q placed in a field E feels F = qE, so a positive charge is pushed along E and a negative charge (such as an electron) against it.</p>
<p><b>Field of a system of charges.</b> By superposition, E = Σ (1/4πε₀) qᵢ/rᵢ² · r̂ᵢ. <b>Physical significance:</b> the field describes the effect of the source charges at every point, whatever charge is later placed there; for time-varying fields it carries energy and momentum, so it is a real physical entity.</p>
"""),
("Electric field lines", """
<p>A field line is a curve drawn so that the <b>tangent at any point gives the direction of E</b> at that point. Faraday used them to picture fields (see Fig. 1). Their properties are a common 2-mark question:</p>
<ul>
  <li>They start on positive charges and end on negative charges; for a single charge they start or end at infinity.</li>
  <li>In a charge-free region they are continuous curves with no breaks.</li>
  <li><b>Two field lines never cross</b> — at a crossing point the field would have two directions, which is impossible.</li>
  <li>Electrostatic field lines <b>do not form closed loops</b>, because the electrostatic field is conservative.</li>
  <li>Where lines are <b>closer together the field is stronger</b>; parallel, equally spaced lines mean a uniform field.</li>
</ul>
<p>For a point charge, the same number of lines crosses every sphere around it, but the area grows as r², so the line density — and the field — falls as 1/r². Between two equal positive charges the lines bend away from each other, leaving a <b>neutral point</b> midway where E = 0.</p>
"""),
("Electric flux", """
<p>Electric flux measures how much field passes through a surface — proportional to the number of field lines crossing it. A small area is represented by a vector ΔS whose magnitude is the area and whose direction is along the normal (outward for a closed surface). Then</p>
<p class="eq">ΔΦ = E · ΔS = E ΔS cos θ</p>
<p>where θ is the angle between E and the normal. Flux is a scalar with unit <b>N m² C⁻¹</b> (or V m). It is maximum when the surface faces the field (θ = 0) and zero when the field runs along the surface (θ = 90°). Total flux through a surface is the sum (integral) Φ = ∮ E · dS.</p>
"""),
("Electric dipole and its field", """
<p>An <b>electric dipole</b> is a pair of equal and opposite charges +q and −q separated by a small distance 2a. Its <b>dipole moment</b> is</p>
<p class="eq">p = q × 2a, directed from −q to +q &nbsp;&nbsp; (unit C m)</p>
<p>Its total charge is zero, but the field is not, because the two charges are at different distances from any point. An <b>ideal (point) dipole</b> is the limit 2a → 0, q → ∞ with p fixed. Molecules such as H₂O and HCl have a <b>permanent dipole moment</b> because their centres of positive and negative charge do not coincide; non-polar molecules like CO₂ and CH₄ have none, but acquire an induced dipole moment in an external field.</p>
<p><b>Axial line</b> (point P at distance r from the centre, on the side of +q; Fig. 2). E₊ = kq/(r − a)² points away from +q and E₋ = kq/(r + a)² points towards −q, i.e. opposite. Net field, along p:</p>
<p class="eq">E = kq[1/(r − a)² − 1/(r + a)²] = (1/4πε₀) · 2pr / (r² − a²)² &nbsp;→&nbsp; (1/4πε₀) · 2p / r³ for r ≫ a</p>
<p><b>Equatorial line</b> (point Q at distance r on the perpendicular bisector). Both charges are √(r² + a²) away, so E₊ = E₋ = kq/(r² + a²). Their components perpendicular to the axis cancel; the components along the axis add, each being E₊ · a/√(r² + a²). Net field, <b>opposite to p</b>:</p>
<p class="eq">E = (1/4πε₀) · p / (r² + a²)^(3/2) &nbsp;→&nbsp; (1/4πε₀) · p / r³ for r ≫ a</p>
<p>So at the same large distance the axial field is <b>twice</b> the equatorial field, and a dipole field falls off as <b>1/r³</b>, faster than the 1/r² of a single charge.</p>
"""),
("Dipole in a uniform external field", """
<p>Place a dipole at angle θ to a uniform field E (Fig. 3). The force on +q is qE along the field and on −q is qE against it. They are equal and opposite, so the <b>net force is zero</b> — the dipole does not move as a whole. But the two forces act along different lines, forming a couple. The perpendicular distance between their lines of action is 2a sin θ, so</p>
<p class="eq">τ = qE × 2a sin θ = pE sin θ, &nbsp;&nbsp; in vector form τ = p × E</p>
<p>The torque turns the dipole to line p up with E. Torque is maximum, pE, at θ = 90° and zero at θ = 0° (<b>stable</b> equilibrium) and θ = 180° (<b>unstable</b> equilibrium). In a <b>non-uniform</b> field the forces on the two charges differ, so the dipole also feels a net force — towards stronger field when p is along E.</p>
"""),
("Continuous charge distribution", """
<p>When charge is spread over a wire, a surface or a volume, we use charge densities and treat each small element as a point charge:</p>
<ul>
  <li><b>Linear charge density</b> λ = Δq/Δl (C m⁻¹) — a charged wire or ring.</li>
  <li><b>Surface charge density</b> σ = Δq/ΔS (C m⁻²) — a charged sheet or the surface of a conductor.</li>
  <li><b>Volume charge density</b> ρ = Δq/ΔV (C m⁻³) — a charged solid.</li>
</ul>
<p>The field is then found by adding (integrating) the fields of all elements: E = (1/4πε₀) ∫ dq / r² · r̂, with dq = λ dl, σ dS or ρ dV.</p>
"""),
("Gauss's law", """
<p><b>Statement:</b> the total electric flux through any closed surface is 1/ε₀ times the net charge enclosed by it.</p>
<p class="eq">Φ = ∮ E · dS = q<sub>enclosed</sub> / ε₀</p>
<p><b>Check with a point charge.</b> For a sphere of radius r around q, E = q/(4πε₀r²) is normal to the surface everywhere, so Φ = E × 4πr² = q/ε₀ — independent of r, as the law says.</p>
<ul>
  <li>The closed surface chosen is called a <b>Gaussian surface</b>. It may have any shape, but must not pass through a discrete charge.</li>
  <li>The flux depends only on the charge <b>inside</b>. Charges outside contribute zero net flux (every line entering also leaves).</li>
  <li>The E in the integral, however, is the total field due to <b>all</b> charges, inside and outside.</li>
  <li>If a closed surface encloses no net charge, the total flux through it is zero.</li>
  <li>It is most useful when symmetry lets E be taken outside the integral.</li>
</ul>
"""),
("Applications of Gauss's law", """
<p><b>1. Infinitely long straight wire</b> with uniform linear charge density λ (Fig. 4). By symmetry E is radial and has the same magnitude at all points at distance r. Choose a coaxial cylinder of radius r and length l. On the flat ends E is parallel to the surface, so their flux is zero; on the curved surface E is normal and constant.</p>
<p class="eq">E × 2πrl = λl / ε₀ &nbsp;⇒&nbsp; E = λ / (2πε₀r) = 2kλ / r</p>
<p>The field is directed away from the wire if λ &gt; 0, and varies as 1/r.</p>
<p><b>2. Uniformly charged infinite plane sheet</b> with surface charge density σ (Fig. 5a). By symmetry E is normal to the sheet and of equal magnitude on both sides. Take a cylinder (pillbox) of cross-section A that crosses the sheet. Only the two flat faces contribute flux, EA each; the enclosed charge is σA.</p>
<p class="eq">2EA = σA / ε₀ &nbsp;⇒&nbsp; E = σ / (2ε₀)</p>
<p>The field is <b>independent of distance</b> from the sheet — strictly true only for an infinite sheet, and a good approximation near the middle of a large finite one.</p>
<p><b>3. Uniformly charged thin spherical shell</b> of radius R and total charge q (Fig. 5b). By symmetry E is radial and depends only on r. Take a concentric Gaussian sphere of radius r.</p>
<ul>
  <li><b>Outside (r &gt; R):</b> E × 4πr² = q/ε₀, so <b>E = q/(4πε₀r²)</b> — exactly as if all the charge were at the centre. Just outside the surface, E = σ/ε₀.</li>
  <li><b>Inside (r &lt; R):</b> the Gaussian sphere encloses no charge, so E × 4πr² = 0 and <b>E = 0</b> at every point inside the shell.</li>
</ul>
<p>So E is zero inside, jumps to its largest value at the surface, and then falls as 1/r².</p>
"""),
],
"diagrams": [
("field-lines", "Electric field lines (traced from the actual fields): lines leave +q and enter −q; for two equal positive charges they bend apart, leaving a neutral point N midway where E = 0.", """
<svg viewBox="0 0 540 470" role="img" aria-labelledby="t-fl" xmlns="http://www.w3.org/2000/svg">
<title id="t-fl">Electric field lines of an isolated positive charge, an isolated negative charge, an electric dipole and two equal positive charges</title>
<line x1="270" y1="12" x2="270" y2="462" stroke="#e5e7eb"/><line x1="12" y1="234" x2="528" y2="234" stroke="#e5e7eb"/>
<g fill="none" stroke="#475569" stroke-width="1.3"><path d="M146.6 108.1 L152.4 109.7 L158.2 111.2 L164.0 112.8 L169.8 114.3 L175.6 115.9 L181.4 117.4 L187.2 119.0 L193.0 120.5 L198.8 122.1 L204.5 123.6 L210.3 125.2 L216.1 126.7 L221.9 128.3 L227.7 129.8 L233.5 131.4 L239.3 133.0 L245.1 134.5 L250.9 136.1 L256.7 137.6"/><path d="M143.5 113.5 L147.7 117.7 L152.0 122.0 L156.2 126.2 L160.5 130.5 L164.7 134.7 L168.9 138.9 L173.2 143.2 L177.4 147.4 L181.7 151.7 L185.9 155.9 L190.2 160.2 L194.4 164.4 L198.6 168.6 L202.9 172.9 L207.1 177.1 L211.4 181.4 L215.6 185.6 L219.9 189.9 L224.1 194.1 L228.3 198.3"/><path d="M138.1 116.6 L139.7 122.4 L141.2 128.2 L142.8 134.0 L144.3 139.8 L145.9 145.6 L147.4 151.4 L149.0 157.2 L150.5 163.0 L152.1 168.8 L153.6 174.5 L155.2 180.3 L156.7 186.1 L158.3 191.9 L159.8 197.7 L160.2 199.2"/><path d="M131.9 116.6 L130.3 122.4 L128.8 128.2 L127.2 134.0 L125.7 139.8 L124.1 145.6 L122.6 151.4 L121.0 157.2 L119.5 163.0 L117.9 168.8 L116.4 174.5 L114.8 180.3 L113.3 186.1 L111.7 191.9 L110.2 197.7 L109.8 199.2"/><path d="M126.5 113.5 L122.3 117.7 L118.0 122.0 L113.8 126.2 L109.5 130.5 L105.3 134.7 L101.1 138.9 L96.8 143.2 L92.6 147.4 L88.3 151.7 L84.1 155.9 L79.8 160.2 L75.6 164.4 L71.4 168.6 L67.1 172.9 L62.9 177.1 L58.6 181.4 L54.4 185.6 L50.1 189.9 L45.9 194.1 L41.7 198.3"/><path d="M123.4 108.1 L117.6 109.7 L111.8 111.2 L106.0 112.8 L100.2 114.3 L94.4 115.9 L88.6 117.4 L82.8 119.0 L77.0 120.5 L71.2 122.1 L65.5 123.6 L59.7 125.2 L53.9 126.7 L48.1 128.3 L42.3 129.8 L36.5 131.4 L30.7 133.0 L24.9 134.5 L19.1 136.1 L13.3 137.6"/><path d="M123.4 101.9 L117.6 100.3 L111.8 98.8 L106.0 97.2 L100.2 95.7 L94.4 94.1 L88.6 92.6 L82.8 91.0 L77.0 89.5 L71.2 87.9 L65.5 86.4 L59.7 84.8 L53.9 83.3 L48.1 81.7 L42.3 80.2 L36.5 78.6 L30.7 77.0 L24.9 75.5 L19.1 73.9 L13.3 72.4"/><path d="M126.5 96.5 L122.3 92.3 L118.0 88.0 L113.8 83.8 L109.5 79.5 L105.3 75.3 L101.1 71.1 L96.8 66.8 L92.6 62.6 L88.3 58.3 L84.1 54.1 L79.8 49.8 L75.6 45.6 L71.4 41.4 L67.1 37.1 L62.9 32.9 L58.6 28.6 L54.4 24.4 L50.1 20.1 L45.9 15.9 L41.7 11.7"/><path d="M131.9 93.4 L130.3 87.6 L128.8 81.8 L127.2 76.0 L125.7 70.2 L124.1 64.4 L122.6 58.6 L121.0 52.8 L119.5 47.0 L117.9 41.2 L116.4 35.5 L114.8 29.7 L113.3 23.9 L111.7 18.1 L110.2 12.3 L109.8 10.8"/><path d="M138.1 93.4 L139.7 87.6 L141.2 81.8 L142.8 76.0 L144.3 70.2 L145.9 64.4 L147.4 58.6 L149.0 52.8 L150.5 47.0 L152.1 41.2 L153.6 35.5 L155.2 29.7 L156.7 23.9 L158.3 18.1 L159.8 12.3 L160.2 10.8"/><path d="M143.5 96.5 L147.7 92.3 L152.0 88.0 L156.2 83.8 L160.5 79.5 L164.7 75.3 L168.9 71.1 L173.2 66.8 L177.4 62.6 L181.7 58.3 L185.9 54.1 L190.2 49.8 L194.4 45.6 L198.6 41.4 L202.9 37.1 L207.1 32.9 L211.4 28.6 L215.6 24.4 L219.9 20.1 L224.1 15.9 L228.3 11.7"/><path d="M146.6 101.9 L152.4 100.3 L158.2 98.8 L164.0 97.2 L169.8 95.7 L175.6 94.1 L181.4 92.6 L187.2 91.0 L193.0 89.5 L198.8 87.9 L204.5 86.4 L210.3 84.8 L216.1 83.3 L221.9 81.7 L227.7 80.2 L233.5 78.6 L239.3 77.0 L245.1 75.5 L250.9 73.9 L256.7 72.4"/></g><g fill="#475569"><path d="M202.6 123.1 L195.9 117.4 L193.9 124.7 Z"/><path d="M184.5 154.5 L181.5 146.2 L176.2 151.5 Z"/><path d="M150.4 162.5 L152.0 153.8 L144.7 155.7 Z"/><path d="M119.6 162.5 L125.3 155.7 L118.0 153.8 Z"/><path d="M85.5 154.5 L93.8 151.5 L88.5 146.2 Z"/><path d="M67.4 123.1 L76.1 124.7 L74.1 117.4 Z"/><path d="M67.4 86.9 L74.1 92.6 L76.1 85.3 Z"/><path d="M85.5 55.5 L88.5 63.8 L93.8 58.5 Z"/><path d="M119.6 47.5 L118.0 56.2 L125.3 54.3 Z"/><path d="M150.4 47.5 L144.7 54.3 L152.0 56.2 Z"/><path d="M184.5 55.5 L176.2 58.5 L181.5 63.8 Z"/><path d="M202.6 86.9 L193.9 85.3 L195.9 92.6 Z"/></g><circle cx="135" cy="105" r="11" fill="#dc2626"/><text x="135" y="110" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">+</text><g fill="none" stroke="#475569" stroke-width="1.3"><path d="M416.6 108.1 L422.4 109.7 L428.2 111.2 L434.0 112.8 L439.8 114.3 L445.6 115.9 L451.4 117.4 L457.2 119.0 L463.0 120.5 L468.8 122.1 L474.5 123.6 L480.3 125.2 L486.1 126.7 L491.9 128.3 L497.7 129.8 L503.5 131.4 L509.3 133.0 L515.1 134.5 L520.9 136.1 L526.7 137.6"/><path d="M413.5 113.5 L417.7 117.7 L422.0 122.0 L426.2 126.2 L430.5 130.5 L434.7 134.7 L438.9 138.9 L443.2 143.2 L447.4 147.4 L451.7 151.7 L455.9 155.9 L460.2 160.2 L464.4 164.4 L468.6 168.6 L472.9 172.9 L477.1 177.1 L481.4 181.4 L485.6 185.6 L489.9 189.9 L494.1 194.1 L498.3 198.3"/><path d="M408.1 116.6 L409.7 122.4 L411.2 128.2 L412.8 134.0 L414.3 139.8 L415.9 145.6 L417.4 151.4 L419.0 157.2 L420.5 163.0 L422.1 168.8 L423.6 174.5 L425.2 180.3 L426.7 186.1 L428.3 191.9 L429.8 197.7 L430.2 199.2"/><path d="M401.9 116.6 L400.3 122.4 L398.8 128.2 L397.2 134.0 L395.7 139.8 L394.1 145.6 L392.6 151.4 L391.0 157.2 L389.5 163.0 L387.9 168.8 L386.4 174.5 L384.8 180.3 L383.3 186.1 L381.7 191.9 L380.2 197.7 L379.8 199.2"/><path d="M396.5 113.5 L392.3 117.7 L388.0 122.0 L383.8 126.2 L379.5 130.5 L375.3 134.7 L371.1 138.9 L366.8 143.2 L362.6 147.4 L358.3 151.7 L354.1 155.9 L349.8 160.2 L345.6 164.4 L341.4 168.6 L337.1 172.9 L332.9 177.1 L328.6 181.4 L324.4 185.6 L320.1 189.9 L315.9 194.1 L311.7 198.3"/><path d="M393.4 108.1 L387.6 109.7 L381.8 111.2 L376.0 112.8 L370.2 114.3 L364.4 115.9 L358.6 117.4 L352.8 119.0 L347.0 120.5 L341.2 122.1 L335.5 123.6 L329.7 125.2 L323.9 126.7 L318.1 128.3 L312.3 129.8 L306.5 131.4 L300.7 133.0 L294.9 134.5 L289.1 136.1 L283.3 137.6"/><path d="M393.4 101.9 L387.6 100.3 L381.8 98.8 L376.0 97.2 L370.2 95.7 L364.4 94.1 L358.6 92.6 L352.8 91.0 L347.0 89.5 L341.2 87.9 L335.5 86.4 L329.7 84.8 L323.9 83.3 L318.1 81.7 L312.3 80.2 L306.5 78.6 L300.7 77.0 L294.9 75.5 L289.1 73.9 L283.3 72.4"/><path d="M396.5 96.5 L392.3 92.3 L388.0 88.0 L383.8 83.8 L379.5 79.5 L375.3 75.3 L371.1 71.1 L366.8 66.8 L362.6 62.6 L358.3 58.3 L354.1 54.1 L349.8 49.8 L345.6 45.6 L341.4 41.4 L337.1 37.1 L332.9 32.9 L328.6 28.6 L324.4 24.4 L320.1 20.1 L315.9 15.9 L311.7 11.7"/><path d="M401.9 93.4 L400.3 87.6 L398.8 81.8 L397.2 76.0 L395.7 70.2 L394.1 64.4 L392.6 58.6 L391.0 52.8 L389.5 47.0 L387.9 41.2 L386.4 35.5 L384.8 29.7 L383.3 23.9 L381.7 18.1 L380.2 12.3 L379.8 10.8"/><path d="M408.1 93.4 L409.7 87.6 L411.2 81.8 L412.8 76.0 L414.3 70.2 L415.9 64.4 L417.4 58.6 L419.0 52.8 L420.5 47.0 L422.1 41.2 L423.6 35.5 L425.2 29.7 L426.7 23.9 L428.3 18.1 L429.8 12.3 L430.2 10.8"/><path d="M413.5 96.5 L417.7 92.3 L422.0 88.0 L426.2 83.8 L430.5 79.5 L434.7 75.3 L438.9 71.1 L443.2 66.8 L447.4 62.6 L451.7 58.3 L455.9 54.1 L460.2 49.8 L464.4 45.6 L468.6 41.4 L472.9 37.1 L477.1 32.9 L481.4 28.6 L485.6 24.4 L489.9 20.1 L494.1 15.9 L498.3 11.7"/><path d="M416.6 101.9 L422.4 100.3 L428.2 98.8 L434.0 97.2 L439.8 95.7 L445.6 94.1 L451.4 92.6 L457.2 91.0 L463.0 89.5 L468.8 87.9 L474.5 86.4 L480.3 84.8 L486.1 83.3 L491.9 81.7 L497.7 80.2 L503.5 78.6 L509.3 77.0 L515.1 75.5 L520.9 73.9 L526.7 72.4"/></g><g fill="#475569"><path d="M464.9 121.0 L471.6 126.8 L473.6 119.4 Z"/><path d="M448.8 148.8 L451.8 157.2 L457.2 151.8 Z"/><path d="M418.3 154.7 L416.7 163.5 L424.1 161.5 Z"/><path d="M391.7 154.7 L385.9 161.5 L393.3 163.5 Z"/><path d="M361.2 148.8 L352.8 151.8 L358.2 157.2 Z"/><path d="M345.1 121.0 L336.4 119.4 L338.4 126.8 Z"/><path d="M345.1 89.0 L338.4 83.2 L336.4 90.6 Z"/><path d="M361.2 61.2 L358.2 52.8 L352.8 58.2 Z"/><path d="M391.7 55.3 L393.3 46.5 L385.9 48.5 Z"/><path d="M418.3 55.3 L424.1 48.5 L416.7 46.5 Z"/><path d="M448.8 61.2 L457.2 58.2 L451.8 52.8 Z"/><path d="M464.9 89.0 L473.6 90.6 L471.6 83.2 Z"/></g><circle cx="405" cy="105" r="11" fill="#2563eb"/><text x="405" y="110" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">−</text><g fill="none" stroke="#475569" stroke-width="1.3"><path d="M106.8 342.3 L112.7 343.4 L118.6 344.4 L124.5 345.1 L130.5 345.6 L136.5 345.7 L142.5 345.4 L148.5 344.8 L154.4 343.9 L160.3 342.9 L166.2 341.8"/><path d="M105.0 346.7 L110.1 349.8 L115.4 352.7 L120.8 355.1 L126.6 356.8 L132.5 357.7 L138.5 357.7 L144.4 356.6 L150.1 354.7 L155.5 352.2 L160.8 349.3 L165.9 346.1 L168.4 344.5"/><path d="M101.7 350.0 L105.2 354.8 L109.1 359.4 L113.3 363.6 L118.0 367.3 L123.3 370.2 L129.0 372.1 L134.9 372.8 L140.9 372.2 L146.6 370.3 L151.8 367.4 L156.6 363.8 L160.8 359.5 L164.7 354.9 L168.2 350.1 L170.8 346.4"/><path d="M97.3 351.8 L98.8 357.6 L100.5 363.3 L102.6 368.9 L105.3 374.3 L108.5 379.4 L112.3 384.0 L116.7 388.1 L121.8 391.3 L127.4 393.4 L133.3 394.4 L139.3 394.2 L145.1 392.6 L150.4 390.0 L155.2 386.4 L159.4 382.1 L163.0 377.3 L165.9 372.1 L168.3 366.6 L170.3 360.9 L171.9 355.1 L173.2 349.3 L173.5 347.8"/><path d="M92.7 351.8 L91.7 357.7 L91.0 363.6 L90.5 369.6 L90.4 375.6 L90.7 381.6 L91.5 387.6 L92.6 393.5 L94.3 399.2 L96.5 404.8 L99.3 410.1 L102.6 415.1 L106.5 419.7 L110.9 423.7 L115.9 427.1 L121.3 429.7 L122.7 430.3"/><path d="M88.3 350.0 L85.1 355.1 L82.1 360.2 L79.1 365.5 L76.4 370.8 L73.9 376.2 L71.6 381.8 L69.5 387.4 L67.6 393.1 L66.0 398.9 L64.6 404.7 L63.5 410.6 L62.7 416.6 L62.2 422.5 L62.0 428.5 L62.0 430.0"/><path d="M85.0 346.7 L80.1 350.1 L75.2 353.6 L70.4 357.1 L65.6 360.8 L60.9 364.5 L56.3 368.3 L51.7 372.3 L47.3 376.3 L42.9 380.4 L38.6 384.5 L34.4 388.8 L30.2 393.2 L26.2 397.6 L22.2 402.1 L18.4 406.7 L14.6 411.4 L10.9 416.1 L9.1 418.5"/><path d="M83.2 342.3 L77.4 343.5 L71.5 344.8 L65.6 346.0 L59.8 347.3 L53.9 348.6 L48.1 350.0 L42.2 351.4 L36.4 352.8 L30.6 354.3 L24.8 355.8 L19.0 357.3 L13.2 358.9 L8.8 360.1"/><path d="M83.2 337.7 L77.4 336.5 L71.5 335.2 L65.6 334.0 L59.8 332.7 L53.9 331.4 L48.1 330.0 L42.2 328.6 L36.4 327.2 L30.6 325.7 L24.8 324.2 L19.0 322.7 L13.2 321.1 L8.8 319.9"/><path d="M85.0 333.3 L80.1 329.9 L75.2 326.4 L70.4 322.9 L65.6 319.2 L60.9 315.5 L56.3 311.7 L51.7 307.7 L47.3 303.7 L42.9 299.6 L38.6 295.5 L34.4 291.2 L30.2 286.8 L26.2 282.4 L22.2 277.9 L18.4 273.3 L14.6 268.6 L10.9 263.9 L9.1 261.5"/><path d="M88.3 330.0 L85.1 324.9 L82.1 319.8 L79.1 314.5 L76.4 309.2 L73.9 303.8 L71.6 298.2 L69.5 292.6 L67.6 286.9 L66.0 281.1 L64.6 275.3 L63.5 269.4 L62.7 263.4 L62.2 257.5 L62.0 251.5 L62.1 245.5"/><path d="M92.7 328.2 L91.7 322.3 L91.0 316.4 L90.5 310.4 L90.4 304.4 L90.7 298.4 L91.5 292.4 L92.6 286.5 L94.3 280.8 L96.5 275.2 L99.3 269.9 L102.6 264.9 L106.5 260.3 L110.9 256.3 L115.9 252.9 L121.3 250.3 L127.0 248.5 L132.9 247.7 L138.9 247.8 L144.8 248.9 L150.4 251.0 L155.7 253.9 L160.5 257.5 L164.8 261.7 L168.5 266.4 L171.6 271.5 L174.2 276.9 L176.2 282.5 L177.8 288.3 L178.8 294.2 L179.4 300.2 L179.6 306.2 L179.4 312.2 L178.8 318.2 L178.0 324.1 L177.0 330.0 L176.7 331.5"/><path d="M97.3 328.2 L98.8 322.4 L100.5 316.7 L102.6 311.1 L105.3 305.7 L108.5 300.6 L112.3 296.0 L116.7 291.9 L121.8 288.7 L127.4 286.6 L133.3 285.6 L139.3 285.8 L145.1 287.4 L150.4 290.0 L155.2 293.6 L159.4 297.9 L163.0 302.7 L165.9 307.9 L168.3 313.4 L170.3 319.1 L171.9 324.9 L173.2 330.7 L173.5 332.2"/><path d="M101.7 330.0 L105.2 325.2 L109.1 320.6 L113.3 316.4 L118.0 312.7 L123.3 309.8 L129.0 307.9 L134.9 307.2 L140.9 307.8 L146.6 309.7 L151.8 312.6 L156.6 316.2 L160.8 320.5 L164.7 325.1 L168.2 329.9 L170.8 333.6"/><path d="M105.0 333.3 L110.1 330.2 L115.4 327.3 L120.8 324.9 L126.6 323.2 L132.5 322.3 L138.5 322.3 L144.4 323.4 L150.1 325.3 L155.5 327.8 L160.8 330.7 L165.9 333.9 L168.4 335.5"/><path d="M106.8 337.7 L112.7 336.6 L118.6 335.6 L124.5 334.9 L130.5 334.4 L136.5 334.3 L142.5 334.6 L148.5 335.2 L154.4 336.1 L160.3 337.1 L166.2 338.2"/></g><g fill="#475569"><path d="M140.5 345.6 L132.5 341.9 L132.6 349.5 Z"/><path d="M141.0 357.5 L132.8 354.2 L133.2 361.8 Z"/><path d="M141.9 372.2 L133.5 369.3 L134.3 376.9 Z"/><path d="M141.8 394.0 L133.4 391.0 L134.2 398.5 Z"/><path d="M95.1 401.6 L96.3 392.8 L89.0 395.1 Z"/><path d="M67.7 392.6 L73.9 386.2 L66.7 383.8 Z"/><path d="M41.1 382.1 L49.5 379.3 L44.3 373.8 Z"/><path d="M41.2 351.6 L49.9 353.5 L48.1 346.1 Z"/><path d="M41.2 328.4 L48.1 333.9 L49.9 326.5 Z"/><path d="M41.1 297.9 L44.3 306.2 L49.5 300.7 Z"/><path d="M67.3 286.0 L66.1 294.8 L73.4 292.4 Z"/><path d="M141.4 248.0 L133.7 243.6 L133.2 251.2 Z"/><path d="M141.8 286.0 L134.2 281.5 L133.4 289.0 Z"/><path d="M141.9 307.8 L134.3 303.1 L133.5 310.7 Z"/><path d="M141.0 322.5 L133.2 318.2 L132.8 325.8 Z"/><path d="M140.5 334.4 L132.6 330.5 L132.5 338.1 Z"/></g><circle cx="95" cy="340" r="11" fill="#dc2626"/><text x="95" y="345" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">+</text><circle cx="175" cy="340" r="11" fill="#2563eb"/><text x="175" y="345" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">−</text><g fill="none" stroke="#475569" stroke-width="1.3"><path d="M374.4 347.5 L378.9 351.4 L383.1 355.7 L386.8 360.4 L389.8 365.6 L391.7 371.3 L393.0 377.1 L393.6 383.1 L394.0 389.1 L394.1 395.1 L394.0 401.1 L393.8 407.1 L393.5 413.1 L393.2 419.1 L392.8 425.1 L392.4 431.1"/><path d="M370.2 350.8 L372.6 356.3 L374.6 362.0 L376.1 367.8 L377.2 373.7 L377.7 379.7 L377.9 385.7 L377.6 391.6 L377.2 397.6 L376.5 403.6 L375.6 409.5 L374.6 415.4 L373.5 421.3 L372.4 427.2 L371.8 430.2"/><path d="M365.0 352.0 L364.8 358.0 L364.3 364.0 L363.5 369.9 L362.4 375.8 L361.1 381.7 L359.5 387.5 L357.8 393.2 L355.8 398.9 L353.7 404.5 L351.5 410.1 L349.2 415.6 L346.9 421.1 L344.4 426.6 L342.6 430.7"/><path d="M359.8 350.8 L357.0 356.1 L354.1 361.4 L351.1 366.6 L347.9 371.6 L344.6 376.6 L341.2 381.6 L337.6 386.4 L334.0 391.2 L330.3 395.9 L326.6 400.6 L322.7 405.2 L318.9 409.8 L315.0 414.4 L311.1 418.9 L307.1 423.4 L303.1 427.9 L301.1 430.1"/><path d="M355.6 347.5 L350.9 351.1 L346.1 354.7 L341.2 358.3 L336.3 361.7 L331.3 365.1 L326.3 368.4 L321.3 371.7 L316.2 374.9 L311.2 378.1 L306.0 381.2 L300.9 384.3 L295.8 387.4 L290.6 390.4 L285.4 393.5 L280.2 396.5 L278.9 397.2"/><path d="M353.3 342.7 L347.4 344.0 L341.6 345.2 L335.7 346.5 L329.8 347.7 L324.0 348.9 L318.1 350.1 L312.2 351.2 L306.3 352.4 L300.4 353.5 L294.5 354.6 L288.6 355.7 L282.7 356.8 L279.8 357.3"/><path d="M353.3 337.3 L347.4 336.0 L341.6 334.8 L335.7 333.5 L329.8 332.3 L324.0 331.1 L318.1 329.9 L312.2 328.8 L306.3 327.6 L300.4 326.5 L294.5 325.4 L288.6 324.3 L282.7 323.2 L279.8 322.7"/><path d="M355.6 332.5 L350.9 328.9 L346.1 325.3 L341.2 321.7 L336.3 318.3 L331.3 314.9 L326.3 311.6 L321.3 308.3 L316.2 305.1 L311.2 301.9 L306.0 298.8 L300.9 295.7 L295.8 292.6 L290.6 289.6 L285.4 286.5 L280.2 283.5 L278.9 282.8"/><path d="M359.8 329.2 L357.0 323.9 L354.1 318.6 L351.1 313.4 L347.9 308.4 L344.6 303.4 L341.2 298.4 L337.6 293.6 L334.0 288.8 L330.3 284.1 L326.6 279.4 L322.7 274.8 L318.9 270.2 L315.0 265.6 L311.1 261.1 L307.1 256.6 L303.1 252.1 L299.1 247.6 L297.1 245.4"/><path d="M365.0 328.0 L364.8 322.0 L364.3 316.0 L363.5 310.1 L362.4 304.2 L361.1 298.3 L359.5 292.5 L357.8 286.8 L355.8 281.1 L353.7 275.5 L351.5 269.9 L349.2 264.4 L346.9 258.9 L344.4 253.4 L341.9 247.9 L340.7 245.2"/><path d="M370.2 329.2 L372.6 323.7 L374.6 318.0 L376.1 312.2 L377.2 306.3 L377.7 300.3 L377.9 294.3 L377.6 288.4 L377.2 282.4 L376.5 276.4 L375.6 270.5 L374.6 264.6 L373.5 258.7 L372.4 252.8 L371.1 246.9 L370.8 245.4"/><path d="M374.4 332.5 L378.9 328.6 L383.1 324.3 L386.8 319.6 L389.8 314.4 L391.7 308.7 L393.0 302.9 L393.6 296.9 L394.0 290.9 L394.1 284.9 L394.0 278.9 L393.8 272.9 L393.5 266.9 L393.2 260.9 L392.8 254.9 L392.4 248.9 L392.2 246.0"/><path d="M456.7 342.7 L462.6 344.0 L468.4 345.2 L474.3 346.5 L480.2 347.7 L486.0 348.9 L491.9 350.1 L497.8 351.2 L503.7 352.4 L509.6 353.5 L515.5 354.6 L521.4 355.7 L527.3 356.8 L530.2 357.3"/><path d="M454.4 347.5 L459.1 351.1 L463.9 354.7 L468.8 358.3 L473.7 361.7 L478.7 365.1 L483.7 368.4 L488.7 371.7 L493.8 374.9 L498.8 378.1 L504.0 381.2 L509.1 384.3 L514.2 387.4 L519.4 390.4 L524.6 393.5 L529.8 396.5 L531.1 397.2"/><path d="M450.2 350.8 L453.0 356.1 L455.9 361.4 L458.9 366.6 L462.1 371.6 L465.4 376.6 L468.8 381.6 L472.4 386.4 L476.0 391.2 L479.7 395.9 L483.4 400.6 L487.3 405.2 L491.1 409.8 L495.0 414.4 L498.9 418.9 L502.9 423.4 L506.9 427.9 L508.9 430.1"/><path d="M445.0 352.0 L445.2 358.0 L445.7 364.0 L446.5 369.9 L447.6 375.8 L448.9 381.7 L450.5 387.5 L452.2 393.2 L454.2 398.9 L456.3 404.5 L458.5 410.1 L460.8 415.6 L463.1 421.1 L465.6 426.6 L467.4 430.7"/><path d="M439.8 350.8 L437.4 356.3 L435.4 362.0 L433.9 367.8 L432.8 373.7 L432.3 379.7 L432.1 385.7 L432.4 391.6 L432.8 397.6 L433.5 403.6 L434.4 409.5 L435.4 415.4 L436.5 421.3 L437.6 427.2 L438.2 430.2"/><path d="M435.6 347.5 L431.1 351.4 L426.9 355.7 L423.2 360.4 L420.2 365.6 L418.3 371.3 L417.0 377.1 L416.4 383.1 L416.0 389.1 L415.9 395.1 L416.0 401.1 L416.2 407.1 L416.5 413.1 L416.8 419.1 L417.2 425.1 L417.6 431.1"/><path d="M435.6 332.5 L431.1 328.6 L426.9 324.3 L423.2 319.6 L420.2 314.4 L418.3 308.7 L417.0 302.9 L416.4 296.9 L416.0 290.9 L415.9 284.9 L416.0 278.9 L416.2 272.9 L416.5 266.9 L416.8 260.9 L417.2 254.9 L417.6 248.9 L417.8 246.0"/><path d="M439.8 329.2 L437.4 323.7 L435.4 318.0 L433.9 312.2 L432.8 306.3 L432.3 300.3 L432.1 294.3 L432.4 288.4 L432.8 282.4 L433.5 276.4 L434.4 270.5 L435.4 264.6 L436.5 258.7 L437.6 252.8 L438.9 246.9 L439.2 245.4"/><path d="M445.0 328.0 L445.2 322.0 L445.7 316.0 L446.5 310.1 L447.6 304.2 L448.9 298.3 L450.5 292.5 L452.2 286.8 L454.2 281.1 L456.3 275.5 L458.5 269.9 L460.8 264.4 L463.1 258.9 L465.6 253.4 L468.1 247.9 L469.3 245.2"/><path d="M450.2 329.2 L453.0 323.9 L455.9 318.6 L458.9 313.4 L462.1 308.4 L465.4 303.4 L468.8 298.4 L472.4 293.6 L476.0 288.8 L479.7 284.1 L483.4 279.4 L487.3 274.8 L491.1 270.2 L495.0 265.6 L498.9 261.1 L502.9 256.6 L506.9 252.1 L510.9 247.6 L512.9 245.4"/><path d="M454.4 332.5 L459.1 328.9 L463.9 325.3 L468.8 321.7 L473.7 318.3 L478.7 314.9 L483.7 311.6 L488.7 308.3 L493.8 305.1 L498.8 301.9 L504.0 298.8 L509.1 295.7 L514.2 292.6 L519.4 289.6 L524.6 286.5 L529.8 283.5 L531.1 282.8"/><path d="M456.7 337.3 L462.6 336.0 L468.4 334.8 L474.3 333.5 L480.2 332.3 L486.0 331.1 L491.9 329.9 L497.8 328.8 L503.7 327.6 L509.6 326.5 L515.5 325.4 L521.4 324.3 L527.3 323.2 L530.2 322.7"/></g><g fill="#475569"><path d="M394.1 390.1 L397.4 381.9 L389.8 382.3 Z"/><path d="M377.5 394.1 L381.7 386.3 L374.1 386.0 Z"/><path d="M356.5 397.0 L362.6 390.6 L355.4 388.2 Z"/><path d="M331.6 394.4 L339.5 390.3 L333.4 385.7 Z"/><path d="M314.1 376.2 L322.9 375.2 L318.9 368.7 Z"/><path d="M312.7 351.2 L321.3 353.3 L319.8 345.9 Z"/><path d="M312.7 328.8 L319.8 334.1 L321.3 326.7 Z"/><path d="M314.1 303.8 L318.9 311.3 L322.9 304.8 Z"/><path d="M331.6 285.6 L333.4 294.3 L339.5 289.7 Z"/><path d="M356.0 281.6 L354.9 290.4 L362.2 288.0 Z"/><path d="M377.3 282.9 L374.0 291.1 L381.6 290.6 Z"/><path d="M394.1 288.4 L389.9 296.2 L397.5 296.6 Z"/><path d="M497.3 351.2 L490.2 345.9 L488.7 353.3 Z"/><path d="M495.9 376.2 L491.1 368.7 L487.1 375.2 Z"/><path d="M478.4 394.4 L476.6 385.7 L470.5 390.3 Z"/><path d="M453.5 397.0 L454.6 388.2 L447.4 390.6 Z"/><path d="M432.5 394.1 L435.9 386.0 L428.3 386.3 Z"/><path d="M415.9 390.1 L420.2 382.3 L412.6 381.9 Z"/><path d="M415.9 288.4 L412.5 296.6 L420.1 296.2 Z"/><path d="M432.7 282.9 L428.4 290.6 L436.0 291.1 Z"/><path d="M454.0 281.6 L447.8 288.0 L455.1 290.4 Z"/><path d="M478.4 285.6 L470.5 289.7 L476.6 294.3 Z"/><path d="M495.9 303.8 L487.1 304.8 L491.1 311.3 Z"/><path d="M497.3 328.8 L488.7 326.7 L490.2 334.1 Z"/></g><circle cx="365" cy="340" r="11" fill="#dc2626"/><text x="365" y="345" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">+</text><circle cx="445" cy="340" r="11" fill="#dc2626"/><text x="445" y="345" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">+</text>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<text x="135" y="220" font-weight="700">(a) Isolated positive charge</text>
<text x="405" y="220" font-weight="700">(b) Isolated negative charge</text>
<text x="135" y="458" font-weight="700">(c) Electric dipole (+q and −q)</text>
<text x="405" y="458" font-weight="700">(d) Two equal positive charges</text>
<circle cx="405" cy="340" r="3" fill="#f59e0b"/><text x="414" y="336" font-size="12" font-weight="700" fill="#92400e" text-anchor="start">N</text>
</g>
</svg>
"""),
("dipole-field", "Field of an electric dipole: on the axial line the net field is along p (≈ 2kp/r³); on the equatorial line the vertical components cancel and the net field is opposite to p (≈ kp/r³).", """
<svg viewBox="0 0 560 320" role="img" aria-labelledby="t-dpf" xmlns="http://www.w3.org/2000/svg">
<title id="t-dpf">Electric field of a dipole at a point on the axial line and at a point on the equatorial line</title>
<defs>
<marker id="ah-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#15803d"/></marker>
<marker id="ah-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#dc2626"/></marker>
<marker id="ah-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#2563eb"/></marker>
<marker id="ah-k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#1f2937"/></marker>
</defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- axis line -->
<line x1="60" y1="200" x2="540" y2="200" stroke="#cbd5e1" stroke-dasharray="5 4"/>
<line x1="190" y1="40" x2="190" y2="290" stroke="#cbd5e1" stroke-dasharray="5 4"/>
<!-- lines from charges to Q -->
<line x1="140" y1="200" x2="190" y2="80" stroke="#94a3b8" stroke-dasharray="3 3"/>
<line x1="240" y1="200" x2="190" y2="80" stroke="#94a3b8" stroke-dasharray="3 3"/>
<!-- charges -->
<circle cx="140" cy="200" r="11" fill="#2563eb"/><text x="140" y="205" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">−</text>
<circle cx="240" cy="200" r="11" fill="#dc2626"/><text x="240" y="205" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">+</text>
<text x="132" y="230">−q</text><text x="234" y="230">+q</text>
<circle cx="190" cy="200" r="3" fill="#1f2937"/><text x="178" y="190">O</text>
<!-- p arrow -->
<line x1="145" y1="255" x2="235" y2="255" stroke="#1f2937" stroke-width="2" marker-end="url(#ah-k)"/>
<text x="190" y="276" text-anchor="middle" font-weight="700">p (from −q to +q)</text>
<line x1="140" y1="240" x2="240" y2="240" stroke="#64748b" stroke-width="1" marker-start="url(#ah-k)" marker-end="url(#ah-k)"/>
<rect x="179" y="233" width="22" height="13" fill="#fff"/><text x="190" y="244" text-anchor="middle" font-size="11">2a</text>
<!-- axial point P -->
<circle cx="420" cy="200" r="4" fill="#1f2937"/><text x="414" y="225" font-weight="700">P</text>
<line x1="420" y1="200" x2="500" y2="200" stroke="#dc2626" stroke-width="2.4" marker-end="url(#ah-r)"/>
<line x1="420" y1="200" x2="372" y2="200" stroke="#2563eb" stroke-width="2.4" marker-end="url(#ah-b)"/>
<text x="478" y="190" fill="#dc2626" font-weight="700">E₊</text><text x="374" y="190" fill="#2563eb" font-weight="700">E₋</text>
<line x1="190" y1="300" x2="420" y2="300" stroke="#64748b" stroke-width="1" marker-start="url(#ah-k)" marker-end="url(#ah-k)"/>
<rect x="296" y="292" width="18" height="15" fill="#fff"/><text x="305" y="304" text-anchor="middle" font-size="12">r</text>
<!-- equatorial point Q -->
<circle cx="190" cy="80" r="4" fill="#1f2937"/><text x="198" y="72" font-weight="700">Q</text>
<line x1="190" y1="80" x2="169" y2="29" stroke="#dc2626" stroke-width="2.4" marker-end="url(#ah-r)"/>
<line x1="190" y1="80" x2="169" y2="131" stroke="#2563eb" stroke-width="2.4" marker-end="url(#ah-b)"/>
<line x1="190" y1="80" x2="148" y2="80" stroke="#15803d" stroke-width="2.6" marker-end="url(#ah-g)"/>
<text x="140" y="34" fill="#dc2626" font-weight="700">E₊</text><text x="140" y="138" fill="#2563eb" font-weight="700">E₋</text>
<text x="60" y="84" fill="#15803d" font-weight="700">E (net)</text>
<line x1="272" y1="80" x2="272" y2="200" stroke="#64748b" stroke-width="1" marker-start="url(#ah-k)" marker-end="url(#ah-k)"/>
<line x1="194" y1="80" x2="278" y2="80" stroke="#cbd5e1" stroke-dasharray="3 3"/>
<text x="278" y="146" font-size="12">r</text>
<!-- results box -->
<rect x="300" y="28" width="244" height="92" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="312" y="50" font-weight="700">For r ≫ a:</text>
<text x="312" y="74">Axial (P): E = 2kp / r³, along p</text>
<text x="312" y="96">Equatorial (Q): E = kp / r³,</text>
<text x="312" y="113">opposite to p</text>
</g>
</svg>
"""),
("torque", "Dipole in a uniform field: forces +qE and −qE are equal and opposite (net force zero) but form a couple of arm 2a sin θ, giving torque τ = pE sin θ.", """
<svg viewBox="0 0 540 320" role="img" aria-labelledby="t-tq" xmlns="http://www.w3.org/2000/svg">
<title id="t-tq">Torque on an electric dipole placed at an angle theta to a uniform electric field</title>
<defs>
<marker id="tq-f" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#94a3b8"/></marker>
<marker id="tq-k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#1f2937"/></marker>
<marker id="tq-r" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#dc2626"/></marker>
<marker id="tq-b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#2563eb"/></marker>
</defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- uniform field lines -->
<g stroke="#94a3b8" stroke-width="1.4">
<line x1="30" y1="40" x2="500" y2="40" marker-end="url(#tq-f)"/>
<line x1="30" y1="280" x2="500" y2="280" marker-end="url(#tq-f)"/>
</g>
<text x="508" y="45" font-weight="700" fill="#64748b">E</text>
<text x="508" y="285" font-weight="700" fill="#64748b">E</text>
<!-- dashed reference through centre -->
<line x1="150" y1="160" x2="380" y2="160" stroke="#94a3b8" stroke-dasharray="5 4"/>
<!-- dipole axis: centre (260,160), half-length 80, theta 35deg -> (325.5,114.1) and (194.5,205.9) -->
<line x1="194.5" y1="205.9" x2="325.5" y2="114.1" stroke="#1f2937" stroke-width="2.5"/>
<!-- angle arc -->
<path d="M310 160 A50 50 0 0 0 301 131.3" fill="none" stroke="#7c3aed" stroke-width="1.6"/>
<text x="316" y="150" fill="#7c3aed" font-weight="700">θ</text>
<!-- forces -->
<line x1="337" y1="114.1" x2="420" y2="114.1" stroke="#dc2626" stroke-width="2.6" marker-end="url(#tq-r)"/>
<line x1="183" y1="205.9" x2="100" y2="205.9" stroke="#2563eb" stroke-width="2.6" marker-end="url(#tq-b)"/>
<text x="380" y="104" fill="#dc2626" font-weight="700">F = +qE</text>
<text x="70" y="228" fill="#2563eb" font-weight="700">F = −qE</text>
<!-- charges -->
<circle cx="325.5" cy="114.1" r="11" fill="#dc2626"/><text x="325.5" y="119.1" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">+</text>
<circle cx="194.5" cy="205.9" r="11" fill="#2563eb"/><text x="194.5" y="210.9" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">−</text>
<text x="300" y="98">+q</text><text x="200" y="232">−q</text>
<!-- p arrow alongside -->
<line x1="214" y1="173" x2="292" y2="118" stroke="#1f2937" stroke-width="1.6" marker-end="url(#tq-k)" transform="translate(-14,-20)"/>
<text x="216" y="118" font-weight="700">p</text>
<!-- lines of action and 2a sin theta -->
<line x1="420" y1="114.1" x2="470" y2="114.1" stroke="#cbd5e1" stroke-dasharray="4 3"/>
<line x1="206" y1="205.9" x2="470" y2="205.9" stroke="#cbd5e1" stroke-dasharray="4 3"/>
<line x1="460" y1="117" x2="460" y2="203" stroke="#475569" stroke-width="1.2" marker-start="url(#tq-k)" marker-end="url(#tq-k)"/>
<text x="468" y="158">2a sin θ</text>
<!-- result -->
<text x="30" y="306" font-weight="700">Net force = 0 &#160;·&#160; Torque τ = qE(2a sin θ) = pE sin θ &#160;·&#160; τ = p × E</text>
</g>
</svg>
"""),
("gauss-wire", "Gauss's law for an infinitely long charged wire: a coaxial Gaussian cylinder of radius r and length l. Flux passes only through the curved surface, giving E = λ/(2πε₀r).", """
<svg viewBox="0 0 540 320" role="img" aria-labelledby="t-gw" xmlns="http://www.w3.org/2000/svg">
<title id="t-gw">Cylindrical Gaussian surface around an infinitely long uniformly charged straight wire</title>
<defs>
<marker id="gw-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#15803d"/></marker>
<marker id="gw-k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#1f2937"/></marker>
</defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- cylinder body -->
<path d="M110 80 L110 240 A80 18 0 0 0 270 240 L270 80" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.8"/>
<ellipse cx="190" cy="80" rx="80" ry="18" fill="#dbeafe" stroke="#3b82f6" stroke-width="1.8"/>
<path d="M110 240 A80 18 0 0 1 270 240" fill="none" stroke="#3b82f6" stroke-width="1.2" stroke-dasharray="4 3"/>
<!-- wire -->
<line x1="190" y1="18" x2="190" y2="300" stroke="#dc2626" stroke-width="3"/>
<g fill="#dc2626" font-weight="700" font-size="12"><text x="196" y="40">+</text><text x="196" y="130">+</text><text x="196" y="190">+</text><text x="196" y="290">+</text></g>
<!-- radius -->
<line x1="190" y1="160" x2="268" y2="160" stroke="#1f2937" stroke-width="1.2" marker-end="url(#gw-k)"/>
<text x="224" y="153">r</text>
<!-- E arrows radial -->
<g stroke="#15803d" stroke-width="2.4">
<line x1="272" y1="115" x2="322" y2="115" marker-end="url(#gw-g)"/>
<line x1="272" y1="205" x2="322" y2="205" marker-end="url(#gw-g)"/>
<line x1="108" y1="115" x2="58" y2="115" marker-end="url(#gw-g)"/>
<line x1="108" y1="205" x2="58" y2="205" marker-end="url(#gw-g)"/>
</g>
<text x="300" y="106" fill="#15803d" font-weight="700">E</text><text x="60" y="106" fill="#15803d" font-weight="700">E</text>
<!-- length l -->
<line x1="88" y1="80" x2="88" y2="240" stroke="#64748b" stroke-width="1" marker-start="url(#gw-k)" marker-end="url(#gw-k)" transform="translate(-60,0)"/>
<text x="34" y="165">l</text>
<!-- labels -->
<line x1="196" y1="22" x2="250" y2="22" stroke="#6b7280"/><text x="254" y="26">wire, charge density λ</text>
<line x1="250" y1="72" x2="330" y2="56" stroke="#6b7280"/><text x="334" y="52">flat end: E ∥ surface,</text><text x="334" y="68">so no flux</text>
<line x1="270" y1="235" x2="330" y2="250" stroke="#6b7280"/><text x="334" y="246">curved surface:</text><text x="334" y="262">E ⟂ surface, same size</text>
<rect x="330" y="120" width="200" height="74" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="342" y="142">E × 2πrl = λl / ε₀</text>
<text x="342" y="166" font-weight="700">E = λ / (2πε₀r)</text>
<text x="342" y="185" font-size="12">(radially outward for λ &gt; 0)</text>
</g>
</svg>
"""),
("gauss-sheet-shell", "(a) Infinite plane sheet: a pillbox Gaussian surface gives E = σ/2ε₀ on both sides, independent of distance. (b) Thin spherical shell: E = 0 inside; outside, E = q/4πε₀r² as if the charge were at the centre.", """
<svg viewBox="0 0 560 320" role="img" aria-labelledby="t-gs" xmlns="http://www.w3.org/2000/svg">
<title id="t-gs">Gaussian surfaces for an infinite charged plane sheet and for a uniformly charged thin spherical shell</title>
<defs>
<marker id="gs-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#15803d"/></marker>
<marker id="gs-k" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#1f2937"/></marker>
</defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<line x1="280" y1="14" x2="280" y2="300" stroke="#e5e7eb"/>
<!-- (a) sheet in perspective -->
<path d="M118 60 L162 28 L162 236 L118 268 Z" fill="#fee2e2" stroke="#dc2626" stroke-width="1.6"/>
<g fill="#dc2626" font-weight="700" font-size="12"><text x="128" y="70">+</text><text x="146" y="96">+</text><text x="128" y="230">+</text><text x="146" y="214">+</text><text x="146" y="250" fill="#dc2626">+</text></g>
<!-- pillbox -->
<path d="M80 122 L200 122 M80 174 L200 174" stroke="#3b82f6" stroke-width="1.8"/>
<ellipse cx="80" cy="148" rx="11" ry="26" fill="#dbeafe" stroke="#3b82f6" stroke-width="1.8"/>
<ellipse cx="200" cy="148" rx="11" ry="26" fill="#dbeafe" stroke="#3b82f6" stroke-width="1.8"/>
<rect x="132" y="123" width="18" height="50" fill="#eff6ff" fill-opacity=".7"/>
<!-- E arrows -->
<line x1="212" y1="148" x2="262" y2="148" stroke="#15803d" stroke-width="2.4" marker-end="url(#gs-g)"/>
<line x1="68" y1="148" x2="18" y2="148" stroke="#15803d" stroke-width="2.4" marker-end="url(#gs-g)"/>
<text x="244" y="140" fill="#15803d" font-weight="700">E</text><text x="22" y="140" fill="#15803d" font-weight="700">E</text>
<line x1="200" y1="176" x2="226" y2="200" stroke="#6b7280"/><text x="196" y="214">area A</text>
<line x1="162" y1="40" x2="196" y2="40" stroke="#6b7280"/><text x="200" y="44">sheet, σ</text>
<text x="140" y="288" text-anchor="middle">2EA = σA/ε₀ &#8658; <tspan font-weight="700">E = σ/2ε₀</tspan></text>
<text x="140" y="310" text-anchor="middle" font-weight="700">(a) Infinite plane sheet</text>
<!-- (b) shell -->
<circle cx="420" cy="140" r="98" fill="none" stroke="#3b82f6" stroke-width="1.6" stroke-dasharray="6 4"/>
<circle cx="420" cy="140" r="56" fill="#fef2f2" stroke="#dc2626" stroke-width="2.4"/>
<circle cx="420" cy="140" r="28" fill="none" stroke="#7c3aed" stroke-width="1.6" stroke-dasharray="4 3"/>
<g fill="#dc2626" font-weight="700" font-size="12" text-anchor="middle">
<text x="420" y="80">+</text><text x="420" y="208">+</text><text x="480" y="144">+</text>
<text x="380" y="103">+</text><text x="460" y="103">+</text><text x="380" y="186">+</text><text x="460" y="186">+</text></g>
<circle cx="420" cy="140" r="2.5" fill="#1f2937"/>
<line x1="420" y1="140" x2="323" y2="140" stroke="#1f2937" stroke-width="1" marker-end="url(#gs-k)"/>
<text x="340" y="134" font-size="12">r</text>
<!-- E arrows outside -->
<g stroke="#15803d" stroke-width="2.2">
<line x1="460" y1="100" x2="482" y2="78" marker-end="url(#gs-g)"/>
<line x1="380" y1="100" x2="358" y2="78" marker-end="url(#gs-g)"/>
<line x1="460" y1="180" x2="482" y2="202" marker-end="url(#gs-g)"/>
</g>
<text x="422" y="132" text-anchor="middle" font-size="12" fill="#7c3aed" font-weight="700">E = 0</text>
<text x="422" y="158" text-anchor="middle" font-size="11" fill="#7c3aed">(r &lt; R)</text>
<line x1="351" y1="71" x2="332" y2="42" stroke="#6b7280"/><text x="290" y="34" font-size="12">Gaussian sphere (r)</text>
<line x1="444" y1="88" x2="470" y2="30" stroke="#6b7280"/><text x="474" y="30" font-size="12">shell R, q</text>
<text x="420" y="288" text-anchor="middle">r &gt; R: <tspan font-weight="700">E = q/4πε₀r²</tspan></text>
<text x="420" y="310" text-anchor="middle" font-weight="700">(b) Thin spherical shell</text>
</g>
</svg>
"""),
],
"formulas": [
("Quantisation of charge", "q = ne, e = 1.6 × 10⁻¹⁹ C", "3.2 × 10⁻⁷ C ⇒ n = 2 × 10¹² electrons"),
("Coulomb's law", "F = q₁q₂ / (4πε₀r²), k = 9 × 10⁹ N m² C⁻²", "2 µC, 3 µC at 0.3 m ⇒ F = 0.6 N"),
("Force in a medium", "F(medium) = F(vacuum) / K", "0.6 N in K = 4 ⇒ 0.15 N"),
("Electric field", "E = F/q₀; point charge E = kQ/r²", "unit N C⁻¹ = V m⁻¹"),
("Dipole moment", "p = q × 2a, from −q to +q", "±10 µC, 2 mm apart ⇒ p = 2 × 10⁻⁸ C m"),
("Dipole field — axial", "E = 2kpr/(r² − a²)² ≈ 2kp/r³, along p", "p = 2 × 10⁻⁸ C m, r = 0.15 m ⇒ 1.07 × 10⁵ N C⁻¹"),
("Dipole field — equatorial", "E = kp/(r² + a²)^(3/2) ≈ kp/r³, opposite p", "same dipole ⇒ 5.33 × 10⁴ N C⁻¹"),
("Torque on dipole", "τ = p × E, τ = pE sin θ", "p = 4 × 10⁻⁹, E = 5 × 10⁴, θ = 30° ⇒ 1 × 10⁻⁴ N m"),
("Electric flux", "Φ = E · S = ES cos θ", "unit N m² C⁻¹"),
("Gauss's law", "∮ E · dS = q(enclosed)/ε₀", "q at centre of cube: q/6ε₀ per face"),
("Charge densities", "λ = q/l, σ = q/A, ρ = q/V", "C m⁻¹, C m⁻², C m⁻³"),
("Long straight wire", "E = λ/(2πε₀r) = 2kλ/r", "λ = 2 × 10⁻⁷ C m⁻¹, r = 2 cm ⇒ 1.8 × 10⁵ N C⁻¹"),
("Infinite plane sheet", "E = σ/(2ε₀)", "independent of distance"),
("Thin spherical shell", "r > R: E = q/(4πε₀r²); r < R: E = 0", "just outside: E = σ/ε₀"),
],
"worked": [
("A metal sphere carries a charge of +3.2 × 10⁻⁷ C. How many electrons were removed from it? (1 mark)", """
<p class="ans">n = q/e = (3.2 × 10⁻⁷)/(1.6 × 10⁻¹⁹) = <b>2 × 10¹² electrons</b> were removed (the sphere is positive, so it lost electrons).</p>
"""),
("Two point charges of +2 µC and −3 µC are 30 cm apart in air. Find the force between them. What would the force be if they were placed in a medium of dielectric constant 4 at the same separation? (2 marks)", """
<ol>
<li>F = k|q₁q₂|/r² = (9 × 10⁹ × 2 × 10⁻⁶ × 3 × 10⁻⁶)/(0.3)² = (5.4 × 10⁻²)/0.09 = <b>0.6 N</b>, <b>attractive</b> (unlike charges).</li>
<li>In the medium: F′ = F/K = 0.6/4 = <b>0.15 N</b>, still attractive.</li>
</ol>
"""),
("Two point charges of +4 µC and +9 µC are placed 50 cm apart. Find the point on the line joining them where the electric field is zero. (3 marks)", """
<ol>
<li>Both charges are positive, so their fields point in opposite directions only <b>between</b> them. Let the null point be x from the 4 µC charge, i.e. (0.5 − x) from the 9 µC charge.</li>
<li>For E = 0: k(4 × 10⁻⁶)/x² = k(9 × 10⁻⁶)/(0.5 − x)² ⇒ (0.5 − x)/x = √(9/4) = 3/2.</li>
<li>1 − 2x = 3x ⇒ x = 0.2 m.</li>
</ol>
<p class="ans">E = 0 at <b>20 cm from the +4 µC charge</b> (30 cm from the +9 µC charge). Check: 4 × 10⁻⁶/0.2² = 1 × 10⁻⁴ and 9 × 10⁻⁶/0.3² = 1 × 10⁻⁴ — equal. The null point is nearer the smaller charge.</p>
"""),
("Why do two electric field lines never cross each other? Why can electrostatic field lines not form closed loops? (2 marks)", """
<ol>
<li>The tangent to a field line gives the direction of E. If two lines crossed, there would be two tangents — two directions of the field — at the same point, which is impossible because the field at a point has a single direction.</li>
<li>The electrostatic field is conservative: the work done in taking a charge round a closed path is zero. A closed field line would mean the field does net work round a loop, so field lines start on positive charges and end on negative charges instead.</li>
</ol>
"""),
("An electric dipole of moment 4 × 10⁻⁹ C m is placed at 30° to a uniform field of 5 × 10⁴ N C⁻¹. Find the torque on it, the net force on it and the maximum torque it can experience. (2 marks)", """
<ol>
<li>τ = pE sin θ = 4 × 10⁻⁹ × 5 × 10⁴ × sin 30° = 2 × 10⁻⁴ × 0.5 = <b>1 × 10⁻⁴ N m</b>.</li>
<li>Net force = qE − qE = <b>0</b>, because the field is uniform.</li>
<li>Maximum torque at θ = 90°: τₘₐₓ = pE = <b>2 × 10⁻⁴ N m</b>.</li>
</ol>
"""),
("A point charge of 8.854 µC is placed at the centre of a cube. Find the electric flux through the whole cube and through one face. Would the answer change if the charge were moved off-centre (still inside)? (2 marks)", """
<ol>
<li>By Gauss's law, Φ = q/ε₀ = (8.854 × 10⁻⁶)/(8.854 × 10⁻¹²) = <b>1.0 × 10⁶ N m² C⁻¹</b>.</li>
<li>By symmetry the six faces share it equally: Φ<sub>face</sub> = 10⁶/6 ≈ <b>1.67 × 10⁵ N m² C⁻¹</b>.</li>
<li>Off-centre, the <b>total</b> flux is unchanged (it depends only on the enclosed charge), but it is no longer shared equally between the faces.</li>
</ol>
"""),
("(a) Derive an expression for the electric field at a point on the axial line of an electric dipole, and show that for a short dipole it is twice the field at the same distance on the equatorial line. (b) A dipole consists of charges ±10 µC separated by 2 mm. Find the field at 15 cm from its centre on the axial line and on the equatorial line. (5 marks)", """
<ol>
<li>(a) Let −q be at A and +q at B, with AB = 2a and centre O. Take P on the axial line, beyond +q, with OP = r. Then BP = r − a and AP = r + a.</li>
<li>Field due to +q: E₊ = (1/4πε₀) q/(r − a)², along BP (away from +q, i.e. along p). Field due to −q: E₋ = (1/4πε₀) q/(r + a)², towards A (opposite to p).</li>
<li>Since E₊ &gt; E₋, the net field is along p: E = (q/4πε₀)[1/(r − a)² − 1/(r + a)²] = (q/4πε₀) · 4ar/(r² − a²)².</li>
<li>With p = q × 2a: <b>E<sub>axial</sub> = (1/4πε₀) · 2pr/(r² − a²)²</b>. For a short dipole (r ≫ a), a² is negligible: <b>E<sub>axial</sub> = (1/4πε₀) · 2p/r³</b>.</li>
<li>On the equatorial line the field of a short dipole is E<sub>eq</sub> = (1/4πε₀) · p/r³ (opposite to p). Hence E<sub>axial</sub> : E<sub>eq</sub> = <b>2 : 1</b>.</li>
<li>(b) p = q × 2a = 10 × 10⁻⁶ × 2 × 10⁻³ = 2 × 10⁻⁸ C m. Here r = 0.15 m ≫ a = 1 mm, so the short-dipole formulas apply; r³ = 3.375 × 10⁻³ m³.</li>
<li>E<sub>axial</sub> = 2kp/r³ = (2 × 9 × 10⁹ × 2 × 10⁻⁸)/(3.375 × 10⁻³) = 360/(3.375 × 10⁻³) ≈ <b>1.07 × 10⁵ N C⁻¹</b>, along p.</li>
<li>E<sub>eq</sub> = kp/r³ ≈ <b>5.33 × 10⁴ N C⁻¹</b>, opposite to p.</li>
</ol>
"""),
("(a) State Gauss's law in electrostatics. Use it to derive the electric field due to an infinitely long straight wire of uniform linear charge density λ. (b) Find the field 2 cm from such a wire with λ = 2 × 10⁻⁷ C m⁻¹. (c) How does the field change if the distance is doubled? (5 marks)", """
<ol>
<li>(a) <b>Gauss's law:</b> the total electric flux through a closed surface equals 1/ε₀ times the net charge enclosed: ∮ E · dS = q<sub>enc</sub>/ε₀.</li>
<li>By symmetry, the field of an infinitely long uniformly charged wire is radial (perpendicular to the wire) and has the same magnitude at all points at the same distance r.</li>
<li>Choose a Gaussian cylinder of radius r and length l, coaxial with the wire. Flux through the two flat ends is zero, since E lies along those surfaces (θ = 90°).</li>
<li>On the curved surface E is normal (θ = 0) and constant, so Φ = E × 2πrl. Charge enclosed = λl.</li>
<li>Gauss's law: E × 2πrl = λl/ε₀ ⇒ <b>E = λ/(2πε₀r)</b>, directed radially outward for λ &gt; 0 (inward for λ &lt; 0).</li>
<li>(b) E = 2kλ/r = (2 × 9 × 10⁹ × 2 × 10⁻⁷)/0.02 = 3600/0.02 = <b>1.8 × 10⁵ N C⁻¹</b>.</li>
<li>(c) E ∝ 1/r, so doubling r <b>halves</b> the field: 9 × 10⁴ N C⁻¹.</li>
</ol>
"""),
],
"mistakes": [
("Forgetting units in Coulomb's law", "Putting r = 30 (cm) and q = 2 (µC) straight into F = kq₁q₂/r².", "Convert first: r = 0.3 m, q = 2 × 10⁻⁶ C. Get the powers of ten right before multiplying."),
("Wrong direction of dipole moment", "“p points from +q to −q”, like the field lines.", "p points from −q to +q; field lines run from +q to −q."),
("Adding forces or fields as scalars", "Net force on a corner charge of a triangle = F + F = 2F.", "Add as vectors: two equal forces at 60° give 2F cos 30° = √3 F."),
("Equatorial field direction", "“The equatorial field is along p.”", "On the equatorial line E is opposite (antiparallel) to p; on the axial line it is along p."),
("Saying a dipole in a uniform field moves", "“The dipole is pushed along the field.”", "Net force is zero in a uniform field; it only rotates (τ = pE sin θ). A net force appears only in a non-uniform field."),
("Misusing Gauss's law", "“Charges outside the surface change the flux”, or “E on the surface depends only on charges inside.”", "Flux depends only on the enclosed charge; but E at the surface is due to all charges, inside and outside."),
("Sheet field formula", "Writing E = σ/ε₀ for a thin charged sheet, or making it depend on distance.", "Infinite sheet: E = σ/2ε₀, independent of distance. σ/ε₀ is the field just outside a charged conductor or shell surface."),
],
"revision": [
"Charge is additive (scalar), conserved, and quantised: q = ne, e = 1.6 × 10⁻¹⁹ C.",
"Charging by rubbing transfers electrons; the body losing electrons becomes positive.",
"Coulomb's law: F = q₁q₂/(4πε₀r²); k = 9 × 10⁹ N m² C⁻²; ε₀ = 8.854 × 10⁻¹² C² N⁻¹ m⁻².",
"In a medium of dielectric constant K the force becomes F/K.",
"Superposition: net force or field = vector sum of the individual ones.",
"E = F/q₀ (N C⁻¹); point charge E = kQ/r², radially out for +Q, in for −Q.",
"Field lines: + to −, never cross, no closed loops, crowded = strong field.",
"Flux Φ = E · S = ES cos θ, unit N m² C⁻¹.",
"Dipole moment p = q × 2a, from −q to +q (C m).",
"Short dipole: E(axial) = 2kp/r³ (along p), E(equatorial) = kp/r³ (opposite p); ratio 2 : 1; field ∝ 1/r³.",
"Uniform field: net force on dipole = 0; τ = pE sin θ = p × E; stable at 0°, unstable at 180°.",
"Gauss's law: ∮ E · dS = q(enclosed)/ε₀; outside charges give zero net flux.",
"Long wire: E = λ/(2πε₀r) ∝ 1/r.",
"Infinite sheet: E = σ/2ε₀, independent of distance.",
"Thin shell: E = 0 inside; E = q/(4πε₀r²) outside; σ/ε₀ just outside.",
],
"practice": [
("chapters/electrostatics-12.html", "Electrostatics chapter quiz"),
("cbse-class-12-physics-mock-papers.html", "Class 12 Physics mock papers"),
("virtual-labs/physics/index.html", "Physics virtual labs"),
("formula-board/", "Formula Board revision cards"),
],
}
