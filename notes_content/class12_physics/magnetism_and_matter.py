"""Class 12 Physics — Chapter 5: Magnetism and Matter (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "magnetism-and-matter",
"class": "12", "subject": "Physics", "subject_slug": "physics", "number": 5,
"title": "Magnetism and Matter",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-09",
"unit": "Unit III · Magnetic Effects of Current and Magnetism",
"description": "CBSE Class 12 Physics Chapter 5 notes: bar magnet and field lines, bar magnet as an equivalent solenoid, axial and equatorial fields of a magnetic dipole, torque and energy of a dipole in a uniform field, Gauss's law for magnetism, magnetisation and magnetic intensity, and dia-, para- and ferromagnetic materials with the effect of temperature — with diagrams, solved numericals and common mistakes.",
"glance": """
<p>Chapter 4 showed that a current loop acts like a tiny magnet; this chapter shows that a <b>bar magnet acts like a solenoid</b>. So every magnetic-dipole result — its field, the torque on it, its energy — copies the electric-dipole result with p → m and 1/ε₀ → μ₀. The second half is about <b>matter</b>: magnetisation M, intensity H and susceptibility χ, the three classes of material (dia, para, ferro), and how temperature changes them. Bar-magnet results are qualitative in the syllabus, so learn the formulas and their meaning rather than derivations.</p>
<ul>
  <li>Properties of magnetic field lines; why they form closed loops (Gauss's law, ∮B·dS = 0).</li>
  <li>Axial field (μ₀/4π)·2m/r³ and equatorial field (μ₀/4π)·m/r³ (opposite to m) of a short magnet.</li>
  <li>Torque τ = m × B and energy U = −m·B; stable and unstable equilibrium; T = 2π√(I/mB).</li>
  <li>B = μ₀(H + M), χ = M/H, μᵣ = 1 + χ; numericals on a solenoid with a core.</li>
  <li>Compare dia-, para- and ferromagnetic substances (χ, μᵣ, behaviour in a field, field-line diagram, examples); Curie's law and Curie temperature.</li>
</ul>
""",
"concepts": [
("Basic facts about magnets", """
<p>Magnetism was known long before its link with electricity. The basic observations every answer builds on:</p>
<ul>
  <li>A freely suspended bar magnet settles roughly along the geographic north–south direction. The end pointing north is its <b>north pole</b>; the other is its <b>south pole</b>.</li>
  <li>Like poles repel and unlike poles attract.</li>
  <li><b>Isolated poles do not exist.</b> Cut a bar magnet in two and each piece becomes a complete, weaker magnet with its own N and S poles. There is no magnetic “charge” (monopole) corresponding to electric charge.</li>
  <li>Iron filings sprinkled round a magnet arrange themselves along definite curves — the pattern of its magnetic field.</li>
</ul>
"""),
("Magnetic field lines", """
<p>A magnetic field line is an imaginary curve drawn so that the tangent at any point gives the direction of B there (the direction a tiny compass needle's north end would point). Their properties (Fig. 1):</p>
<ul>
  <li>They form <b>continuous closed loops</b>. Outside a magnet they run from N to S; inside, from S to N. Electric field lines, by contrast, begin on positive and end on negative charges.</li>
  <li>The <b>number of lines crossing unit area</b> perpendicular to them shows the field strength: crowded near the poles, sparse far away.</li>
  <li>Two field lines <b>never intersect</b> — at a crossing point B would have two directions.</li>
  <li>They are <b>not lines of force</b>: a moving charge is pushed perpendicular to B, not along the line.</li>
</ul>
"""),
("The bar magnet as an equivalent solenoid (qualitative)", """
<p>The field-line pattern of a bar magnet is almost identical to that of a current-carrying solenoid of the same size (Fig. 1). This suggests that a bar magnet is equivalent to a solenoid: each turn of a solenoid is a current loop with magnetic moment IA, and the moments of all the turns add along the axis. Ampère suggested that a magnet behaves the same way because of tiny circulating currents inside its atoms.</p>
<p>For a solenoid of n turns per unit length, length 2l, radius a and current I, the field at a far axial point (r ≫ l) works out to</p>
<p class="eq">B = (μ₀/4π) · 2m / r³, &nbsp;&nbsp; where m = n(2l) I πa² = total magnetic moment</p>
<p>This is exactly the far axial field of a bar magnet of moment m. Further evidence of the equivalence:</p>
<ul>
  <li>Cutting either a magnet or a solenoid in half gives two weaker magnets, each with its own N and S end.</li>
  <li>A bar magnet and a solenoid both deflect a compass needle in the same way and align along a uniform field.</li>
</ul>
<p>The <b>magnetic moment</b> m of a bar magnet is a vector pointing <b>from its S pole to its N pole</b>; its SI unit is A m² (= J T⁻¹).</p>
"""),
("Field of a magnetic dipole: axial and equatorial points", """
<p>For a short bar magnet (or any magnetic dipole) of moment m, at a distance r from its centre that is large compared with its size (Fig. 2):</p>
<p class="eq">Axial point: &nbsp;B<sub>A</sub> = (μ₀/4π) · 2m / r³ &nbsp;(along m)</p>
<p class="eq">Equatorial point: &nbsp;B<sub>E</sub> = −(μ₀/4π) · m / r³ &nbsp;(opposite to m)</p>
<p>So at the same distance the axial field is <b>twice</b> the equatorial field, and both fall off as <b>1/r³</b>. These have exactly the form of the electric dipole fields, (1/4πε₀)·2p/r³ and −(1/4πε₀)·p/r³. The same pattern appeared in Chapter 4 for the far axial field of a current loop, μ₀IR²/2x³ = (μ₀/4π)·2m/x³ with m = IπR² — another sign that a current loop and a magnet are the same kind of dipole.</p>
<p><b>Example:</b> for a magnet of moment 0.40 A m², at 50 cm from its centre: B<sub>E</sub> = 10⁻⁷ × 0.40/(0.50)³ = 3.2 × 10⁻⁷ T and B<sub>A</sub> = 6.4 × 10⁻⁷ T.</p>
"""),
("A magnetic dipole in a uniform magnetic field (qualitative)", """
<p>Place a bar magnet (or a compass needle) of moment m in a uniform field B, with m at angle θ to B (Fig. 3). The forces on its two ends are equal and opposite, so the <b>net force is zero</b>, but they form a couple. The torque is</p>
<p class="eq">τ = m × B, &nbsp;&nbsp; |τ| = mB sin θ</p>
<p>It tends to turn m into line with B. Turning the magnet against this torque stores energy; taking U = 0 at θ = 90°, the <b>potential energy</b> is</p>
<p class="eq">U = −m · B = −mB cos θ</p>
<ul>
  <li><b>θ = 0°</b> (m along B): U = −mB, the minimum — <b>stable equilibrium</b>.</li>
  <li><b>θ = 180°</b> (m opposite to B): U = +mB, the maximum — <b>unstable equilibrium</b>.</li>
  <li>Work needed to turn the magnet from θ = 0° to 180° = 2mB.</li>
</ul>
<p><b>Oscillations of a needle.</b> If a needle of moment of inertia I is turned slightly and released, the restoring torque −mB sin θ ≈ −mBθ gives simple harmonic motion, I d²θ/dt² = −mBθ, so</p>
<p class="eq">ω² = mB / I, &nbsp;&nbsp; T = 2π √(I / mB)</p>
<p>Timing the oscillations therefore gives B (or m, if the other is known): B = 4π²I/(mT²).</p>
"""),
("The electrostatic analogue", """
<p>Every dipole result in this chapter can be obtained from the electric-dipole result by the replacements E → B, p → m and 1/ε₀ → μ₀:</p>
<table>
<tr><th>Quantity</th><th>Electric dipole</th><th>Magnetic dipole</th></tr>
<tr><td>Constant</td><td>1/ε₀</td><td>μ₀</td></tr>
<tr><td>Dipole moment</td><td>p</td><td>m</td></tr>
<tr><td>Axial field (far)</td><td>2p/4πε₀r³</td><td>μ₀2m/4πr³</td></tr>
<tr><td>Equatorial field (far)</td><td>−p/4πε₀r³</td><td>−μ₀m/4πr³</td></tr>
<tr><td>Torque in uniform field</td><td>p × E</td><td>m × B</td></tr>
<tr><td>Energy in uniform field</td><td>−p · E</td><td>−m · B</td></tr>
</table>
<p>The one big difference: an electric dipole can be split into separate charges, but a magnetic dipole can never be split into separate poles.</p>
"""),
("Gauss's law for magnetism", """
<p>Draw any closed surface. For an electric field the net flux through it is q/ε₀, which is non-zero if it encloses charge. For a magnetic field, because field lines are closed loops, every line that enters a closed surface also leaves it. The number of lines going out equals the number coming in, so the <b>net magnetic flux through any closed surface is zero</b>:</p>
<p class="eq">φ<sub>B</sub> = ∮ B · dS = 0</p>
<p>This is the precise statement that <b>magnetic monopoles do not exist</b>: the simplest magnetic element is a dipole (a current loop), and a closed surface around it always encloses equal “north” and “south” effects. It is one of the basic laws of electromagnetism.</p>
"""),
("Magnetisation and magnetic intensity", """
<p>Every atom contains electrons in orbital motion and spinning, so atoms can carry tiny magnetic moments. In most materials they point at random and cancel. A material placed in a field develops a net moment; the <b>magnetisation</b> M is the net magnetic moment per unit volume:</p>
<p class="eq">M = m<sub>net</sub> / V &nbsp;&nbsp; (vector; unit A m⁻¹)</p>
<p>Consider a long solenoid with n turns per unit length and current I. In vacuum the field inside is B₀ = μ₀nI. Fill it with a material and the field grows to B = B₀ + B<sub>m</sub>, where the material's contribution is B<sub>m</sub> = μ₀M. Define the <b>magnetic intensity</b> H = nI (the part of the field set up by the external current alone); then</p>
<p class="eq">H = B/μ₀ − M &nbsp;⇒&nbsp; B = μ₀(H + M)</p>
<p>H has the same unit as M, A m⁻¹. For most materials M is proportional to H; the constant is the <b>magnetic susceptibility</b> χ, a pure number that measures how the material responds:</p>
<p class="eq">M = χH &nbsp;⇒&nbsp; B = μ₀(1 + χ)H = μ₀μᵣH = μH</p>
<p>where <b>μᵣ = 1 + χ</b> is the <b>relative magnetic permeability</b> (dimensionless) and μ = μ₀μᵣ is the permeability of the material. Positive χ means M is along H (material strengthens the field); negative χ means M opposes H.</p>
<p><b>Example:</b> a solenoid with 1000 turns m⁻¹ carries 2.0 A round a core of μᵣ = 400. Then H = nI = 2.0 × 10³ A m⁻¹, M = (μᵣ − 1)H ≈ 8.0 × 10⁵ A m⁻¹ and B = μᵣμ₀H ≈ 1.0 T — four hundred times the field without the core.</p>
"""),
("Diamagnetism", """
<p><b>Diamagnetic</b> substances are magnetised weakly <b>opposite</b> to the applied field. In a non-uniform field they tend to move from the <b>stronger to the weaker</b> part of the field (they are weakly repelled by a magnet). A diamagnetic rod suspended in a uniform field sets itself perpendicular to the field.</p>
<p><b>Why:</b> their atoms have no net permanent magnetic moment, because the moments of their paired electrons cancel. When a field is switched on, the electron orbits adjust: electrons circulating one way speed up and those circulating the other way slow down. This induces a small net moment <b>opposite</b> to B (much like Lenz's law), so M opposes H.</p>
<ul>
  <li>χ is small and negative (e.g. bismuth ≈ −1.7 × 10⁻⁵); μᵣ is slightly <b>less than 1</b>. Fewer field lines pass through the sample than through the surrounding space (Fig. 4a).</li>
  <li>Examples: bismuth, copper, lead, silicon, water, sodium chloride, nitrogen (at STP).</li>
  <li>Diamagnetism is present in all substances, but is masked in the other classes.</li>
  <li><b>Superconductors</b> are perfect diamagnets: cooled below their transition temperature, they expel the field completely (χ = −1, μᵣ = 0). This is the <b>Meissner effect</b>, used in magnetically levitated trains.</li>
</ul>
"""),
("Paramagnetism", """
<p><b>Paramagnetic</b> substances are magnetised weakly <b>along</b> the applied field and move from the <b>weaker to the stronger</b> part of a non-uniform field (weakly attracted). A paramagnetic rod in a uniform field sets itself parallel to it.</p>
<p><b>Why:</b> their atoms have <b>permanent</b> magnetic moments, but thermal agitation keeps them pointing at random, so there is no net magnetisation. An external field tends to line the dipoles up, giving a small M along the field. Only at very low temperatures and very strong fields can nearly all the dipoles be aligned (saturation).</p>
<ul>
  <li>χ is small and positive (e.g. aluminium ≈ 2.3 × 10⁻⁵); μᵣ is slightly <b>greater than 1</b>. Field lines are slightly concentrated inside (Fig. 4b).</li>
  <li>Examples: aluminium, sodium, calcium, oxygen (at STP), copper chloride.</li>
</ul>
<p><b>Curie's law.</b> Raising the temperature increases the random thermal motion, which disturbs the alignment. Experimentally, the magnetisation is proportional to the applied field B₀ and inversely proportional to the absolute temperature T:</p>
<p class="eq">M = C · B₀ / T &nbsp;&nbsp; or &nbsp;&nbsp; χ = C μ₀ / T</p>
<p>where C is the <b>Curie constant</b> of the material.</p>
"""),
("Ferromagnetism", """
<p><b>Ferromagnetic</b> substances are magnetised <b>strongly</b> along the field and are strongly attracted towards the stronger part of a non-uniform field.</p>
<p><b>Why — domains:</b> the atomic moments in a ferromagnet interact so strongly that they line up spontaneously in a common direction over small regions called <b>domains</b>. A domain is typically about 1 mm across and contains around 10¹¹ atoms. In an unmagnetised sample the domains point in different directions and cancel (Fig. 5a). In an external field, domains aligned with the field grow at the expense of others and the moments of others rotate, giving a very large net magnetisation (Fig. 5b). Domain boundaries can be seen under a microscope with a fine magnetic powder.</p>
<ul>
  <li>χ is very large and positive (of the order of 10³); μᵣ ≫ 1. Field lines crowd strongly into the sample (Fig. 4c).</li>
  <li>Examples: iron, cobalt, nickel, gadolinium, and alloys such as Alnico.</li>
  <li><b>Hard ferromagnets</b> (e.g. Alnico) keep their magnetisation after the field is removed and are used for <b>permanent magnets</b>. <b>Soft ferromagnets</b> (e.g. soft iron) lose it when the field is removed and are used for <b>electromagnets</b>, transformer cores and the core of the galvanometer.</li>
</ul>
"""),
("Effect of temperature on magnetic properties", """
<ul>
  <li><b>Diamagnetism</b> is practically independent of temperature.</li>
  <li><b>Paramagnetism</b> weakens as temperature rises: χ ∝ 1/T (Curie's law).</li>
  <li><b>Ferromagnetism</b> weakens with rising temperature, and above a certain temperature, the <b>Curie temperature T<sub>c</sub></b>, the domain structure is destroyed by thermal agitation and the substance becomes <b>paramagnetic</b>. Above T<sub>c</sub>, the susceptibility follows</li>
</ul>
<p class="eq">χ = C / (T − T<sub>c</sub>) &nbsp;&nbsp; (T &gt; T<sub>c</sub>)</p>
<p>Curie temperatures: iron 1043 K, cobalt 1394 K, nickel 631 K, gadolinium 317 K. So heating a permanent magnet strongly (or hammering it) destroys its magnetism.</p>
<table>
<tr><th>Property</th><th>Diamagnetic</th><th>Paramagnetic</th><th>Ferromagnetic</th></tr>
<tr><td>χ</td><td>small, negative</td><td>small, positive</td><td>very large, positive</td></tr>
<tr><td>μᵣ</td><td>slightly &lt; 1</td><td>slightly &gt; 1</td><td>≫ 1</td></tr>
<tr><td>In non-uniform field</td><td>moves to weaker field</td><td>moves to stronger field</td><td>strongly to stronger field</td></tr>
<tr><td>Field lines in sample</td><td>fewer</td><td>slightly more</td><td>many more</td></tr>
<tr><td>Temperature</td><td>independent</td><td>χ ∝ 1/T</td><td>paramagnetic above T<sub>c</sub></td></tr>
</table>
"""),
],
"diagrams": [
("bar-magnet", "Field lines of (a) a bar magnet and (b) a current-carrying finite solenoid of the same size. The patterns match: outside, the lines run from N to S; inside, from S to N, so every line is a closed loop.", """
<svg viewBox="0 0 600 320" role="img" aria-labelledby="t-bm" xmlns="http://www.w3.org/2000/svg">
<title id="t-bm">Closed magnetic field lines around a bar magnet and around an equivalent solenoid</title>
<defs>
<marker id="ab-bm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker>
<marker id="aw-bm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#ffffff"/></marker>
</defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- (a) bar magnet: field lines -->
<g fill="none" stroke="#60a5fa" stroke-width="1.6">
<path d="M210 142 C250 120 240 96 150 96 C60 96 50 120 90 142"/>
<path d="M210 138 C270 100 260 62 150 62 C40 62 30 100 90 138"/>
<path d="M210 135 C290 80 280 30 150 30 C20 30 10 80 90 135"/>
<path d="M210 158 C250 180 240 204 150 204 C60 204 50 180 90 158"/>
<path d="M210 162 C270 200 260 238 150 238 C40 238 30 200 90 162"/>
<path d="M210 165 C290 220 280 270 150 270 C20 270 10 220 90 165"/>
</g>
<g fill="#2563eb"><path d="M144 96 L155 91 L155 101z"/><path d="M144 62 L155 57 L155 67z"/><path d="M144 30 L155 25 L155 35z"/><path d="M144 204 L155 199 L155 209z"/><path d="M144 238 L155 233 L155 243z"/><path d="M144 270 L155 265 L155 275z"/></g>
<line x1="211" y1="150" x2="282" y2="150" stroke="#2563eb" stroke-width="1.6" marker-end="url(#ab-bm)"/>
<line x1="18" y1="150" x2="88" y2="150" stroke="#2563eb" stroke-width="1.6" marker-end="url(#ab-bm)"/>
<!-- magnet -->
<rect x="90" y="132" width="60" height="36" fill="#1d4ed8"/><rect x="150" y="132" width="60" height="36" fill="#b91c1c"/>
<text x="120" y="148" text-anchor="middle" font-weight="800" font-size="14" fill="#fff">S</text>
<text x="180" y="148" text-anchor="middle" font-weight="800" font-size="14" fill="#fff">N</text>
<line x1="104" y1="159" x2="196" y2="159" stroke="#fff" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#aw-bm)"/>
<text x="150" y="306" text-anchor="middle" font-weight="700">(a) bar magnet</text>
<!-- (b) solenoid: field lines -->
<g fill="none" stroke="#60a5fa" stroke-width="1.6">
<path d="M510 142 C550 120 540 96 450 96 C360 96 350 120 390 142"/>
<path d="M510 138 C570 100 560 62 450 62 C340 62 330 100 390 138"/>
<path d="M510 135 C590 80 580 30 450 30 C320 30 310 80 390 135"/>
<path d="M510 158 C550 180 540 204 450 204 C360 204 350 180 390 158"/>
<path d="M510 162 C570 200 560 238 450 238 C340 238 330 200 390 162"/>
<path d="M510 165 C590 220 580 270 450 270 C320 270 310 220 390 165"/>
</g>
<g fill="#2563eb"><path d="M444 96 L455 91 L455 101z"/><path d="M444 62 L455 57 L455 67z"/><path d="M444 30 L455 25 L455 35z"/><path d="M444 204 L455 199 L455 209z"/><path d="M444 238 L455 233 L455 243z"/><path d="M444 270 L455 265 L455 275z"/></g>
<line x1="511" y1="150" x2="582" y2="150" stroke="#2563eb" stroke-width="1.6" marker-end="url(#ab-bm)"/>
<line x1="318" y1="150" x2="388" y2="150" stroke="#2563eb" stroke-width="1.6" marker-end="url(#ab-bm)"/>
<!-- inside lines -->
<g stroke="#2563eb" stroke-width="1.8"><line x1="390" y1="140" x2="510" y2="140"/><line x1="390" y1="150" x2="510" y2="150"/><line x1="390" y1="160" x2="510" y2="160"/></g>
<g fill="#2563eb"><path d="M452 135.5 L461 140 L452 144.5z"/><path d="M452 145.5 L461 150 L452 154.5z"/><path d="M452 155.5 L461 160 L452 164.5z"/></g>
<!-- turns -->
<g fill="none" stroke="#b45309" stroke-width="2.2">
<ellipse cx="396" cy="150" rx="5" ry="22"/><ellipse cx="410" cy="150" rx="5" ry="22"/><ellipse cx="424" cy="150" rx="5" ry="22"/><ellipse cx="438" cy="150" rx="5" ry="22"/><ellipse cx="466" cy="150" rx="5" ry="22"/><ellipse cx="480" cy="150" rx="5" ry="22"/><ellipse cx="494" cy="150" rx="5" ry="22"/><ellipse cx="508" cy="150" rx="5" ry="22"/>
</g>
<text x="450" y="306" text-anchor="middle" font-weight="700">(b) equivalent solenoid</text>
</g>
</svg>
"""),
("dipole-field", "Field of a short bar magnet at a distant point on its axis (P) and on its equatorial line (Q). At the same distance r, the axial field is twice the equatorial field; the axial field points along m, the equatorial field opposite to m.", """
<svg viewBox="0 0 600 300" role="img" aria-labelledby="t-df" xmlns="http://www.w3.org/2000/svg">
<title id="t-df">Bar magnet with an axial point P and an equatorial point Q, showing the direction of the magnetic field at each</title>
<defs>
<marker id="ab-df" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker>
<marker id="ag-df" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#16a34a"/></marker>
<marker id="ak-df" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#475569"/></marker>
</defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- axis lines -->
<line x1="250" y1="170" x2="470" y2="170" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="6 4"/>
<line x1="200" y1="158" x2="200" y2="58" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="6 4"/>
<!-- magnet -->
<rect x="150" y="158" width="50" height="24" fill="#1d4ed8"/><rect x="200" y="158" width="50" height="24" fill="#b91c1c"/>
<text x="175" y="175" text-anchor="middle" font-weight="800" fill="#fff">S</text>
<text x="225" y="175" text-anchor="middle" font-weight="800" fill="#fff">N</text>
<circle cx="200" cy="170" r="2.5" fill="#fff"/>
<text x="186" y="198" font-weight="700">O</text>
<!-- m -->
<line x1="165" y1="214" x2="238" y2="214" stroke="#16a34a" stroke-width="2.6" marker-end="url(#ag-df)"/>
<text x="246" y="219" font-weight="700" fill="#16a34a">m</text>
<!-- r along axis -->
<line x1="202" y1="248" x2="468" y2="248" stroke="#475569" stroke-width="1.2" marker-start="url(#ak-df)" marker-end="url(#ak-df)"/>
<text x="335" y="242" text-anchor="middle" font-weight="700" fill="#475569">r</text>
<!-- r along equator -->
<line x1="176" y1="64" x2="176" y2="154" stroke="#475569" stroke-width="1.2" marker-start="url(#ak-df)" marker-end="url(#ak-df)"/>
<text x="162" y="114" font-weight="700" fill="#475569">r</text>
<!-- P -->
<circle cx="470" cy="170" r="4" fill="#1f2937"/><text x="464" y="194" font-weight="700">P</text>
<line x1="476" y1="170" x2="556" y2="170" stroke="#2563eb" stroke-width="3" marker-end="url(#ab-df)"/>
<text x="490" y="160" font-weight="700" fill="#2563eb">B<tspan font-size="10" dy="3">A</tspan></text>
<text x="300" y="150" fill="#1f2937">B<tspan font-size="10" dy="3">A</tspan><tspan dy="-3"> = (μ₀/4π)·2m/r³</tspan></text>
<text x="300" y="132" font-size="12" fill="#475569">axial point — along m</text>
<!-- Q -->
<circle cx="200" cy="54" r="4" fill="#1f2937"/><text x="208" y="76" font-weight="700">Q</text>
<line x1="194" y1="54" x2="124" y2="54" stroke="#2563eb" stroke-width="3" marker-end="url(#ab-df)"/>
<text x="132" y="36" font-weight="700" fill="#2563eb">B<tspan font-size="10" dy="3">E</tspan></text>
<text x="232" y="50" fill="#1f2937">B<tspan font-size="10" dy="3">E</tspan><tspan dy="-3"> = (μ₀/4π)·m/r³</tspan></text>
<text x="232" y="68" font-size="12" fill="#475569">equatorial point — opposite to m</text>
<text x="300" y="286" text-anchor="middle" font-size="12" fill="#475569">valid for r much larger than the length of the magnet</text>
</g>
</svg>
"""),
("dipole-torque", "A bar magnet (magnetic dipole) in a uniform field. The forces on the poles cancel but form a couple, so the magnet feels a torque τ = mB sin θ that turns m towards B. Its energy U = −mB cos θ is least at θ = 0° (stable) and greatest at θ = 180° (unstable).", """
<svg viewBox="0 0 600 300" role="img" aria-labelledby="t-dt" xmlns="http://www.w3.org/2000/svg">
<title id="t-dt">Bar magnet at angle theta to a uniform magnetic field, with the torque turning it into line with the field</title>
<defs>
<marker id="ab-dt" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#93c5fd"/></marker>
<marker id="ag-dt" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#16a34a"/></marker>
<marker id="ar-dt" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker>
</defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- field -->
<g stroke="#93c5fd" stroke-width="1.5"><line x1="20" y1="40" x2="380" y2="40" marker-end="url(#ab-dt)"/><line x1="20" y1="260" x2="380" y2="260" marker-end="url(#ab-dt)"/></g>
<text x="364" y="30" font-weight="700" fill="#2563eb">B</text>
<text x="20" y="282" font-size="12" fill="#475569">uniform magnetic field</text>
<!-- reference -->
<line x1="200" y1="150" x2="340" y2="150" stroke="#94a3b8" stroke-width="1.3" stroke-dasharray="6 4"/>
<!-- magnet rotated: m at 35 deg above B -->
<g transform="rotate(-35 200 150)">
<rect x="145" y="139" width="55" height="22" fill="#1d4ed8"/><rect x="200" y="139" width="55" height="22" fill="#b91c1c"/>
<text x="172" y="155" text-anchor="middle" font-weight="800" fill="#fff">S</text>
<text x="228" y="155" text-anchor="middle" font-weight="800" fill="#fff">N</text>
<line x1="258" y1="150" x2="318" y2="150" stroke="#16a34a" stroke-width="2.6" marker-end="url(#ag-dt)"/>
</g>
<text x="300" y="72" font-weight="700" fill="#16a34a">m</text>
<!-- angle -->
<path d="M290 150 A90 90 0 0 0 273.7 98.4" fill="none" stroke="#1f2937" stroke-width="1.4"/>
<text x="296" y="130" font-weight="700">θ</text>
<!-- torque arrow: clockwise -->
<path d="M134.2 126.1 A70 70 0 0 1 170.4 86.6" fill="none" stroke="#dc2626" stroke-width="2.4" marker-end="url(#ar-dt)"/>
<text x="20" y="80" font-weight="700" fill="#dc2626">τ = m × B</text>
<text x="20" y="96" font-size="12" fill="#dc2626">(turns m towards B)</text>
<!-- divider -->
<line x1="400" y1="20" x2="400" y2="290" stroke="#e5e7eb" stroke-width="1.5"/>
<!-- facts -->
<text x="414" y="60" font-weight="700">τ = mB sin θ</text>
<text x="414" y="78" font-size="12" fill="#475569">net force = 0</text>
<text x="414" y="112" font-weight="700">U = −m·B = −mB cos θ</text>
<text x="414" y="146" font-size="12.5">θ = 0°: U = −mB</text>
<text x="414" y="162" font-size="12" fill="#16a34a">stable equilibrium</text>
<text x="414" y="190" font-size="12.5">θ = 180°: U = +mB</text>
<text x="414" y="206" font-size="12" fill="#dc2626">unstable equilibrium</text>
<text x="414" y="240" font-size="12.5">small oscillations:</text>
<text x="414" y="258" font-weight="700">T = 2π√(I/mB)</text>
</g>
</svg>
"""),
("materials", "Behaviour of field lines in a uniform field when a sample is placed in it: (a) a diamagnetic sample pushes lines out (fewer lines inside), (b) a paramagnetic sample draws them in slightly, (c) a ferromagnetic sample concentrates them strongly.", """
<svg viewBox="0 0 600 300" role="img" aria-labelledby="t-mt" xmlns="http://www.w3.org/2000/svg">
<title id="t-mt">Field lines around diamagnetic, paramagnetic and ferromagnetic samples in a uniform magnetic field</title>
<defs>
<marker id="ab-mt" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker>
</defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- samples -->
<circle cx="100" cy="150" r="40" fill="#f1f5f9" stroke="#64748b" stroke-width="1.6"/>
<circle cx="300" cy="150" r="40" fill="#fef3c7" stroke="#b45309" stroke-width="1.6"/>
<circle cx="500" cy="150" r="40" fill="#e5e7eb" stroke="#374151" stroke-width="1.8"/>
<g fill="none" stroke="#2563eb" stroke-width="1.5" marker-end="url(#ab-mt)">
<!-- (a) dia: lines pushed out -->
<path d="M12 74 L188 74"/>
<path d="M12 100 C50 100 60 96 100 96 C140 96 150 100 188 100"/>
<path d="M12 128 C45 128 62 104 100 104 C138 104 155 128 188 128"/>
<path d="M12 150 L188 150"/>
<path d="M12 172 C45 172 62 196 100 196 C138 196 155 172 188 172"/>
<path d="M12 200 C50 200 60 204 100 204 C140 204 150 200 188 200"/>
<path d="M12 226 L188 226"/>
<!-- (b) para: slightly drawn in -->
<path d="M212 80 C260 80 270 84 300 84 C330 84 340 80 388 80"/>
<path d="M212 108 C255 108 265 124 300 124 C335 124 345 108 388 108"/>
<path d="M212 136 C255 136 265 140 300 140 C335 140 345 136 388 136"/>
<path d="M212 164 C255 164 265 160 300 160 C335 160 345 164 388 164"/>
<path d="M212 192 C255 192 265 176 300 176 C335 176 345 192 388 192"/>
<path d="M212 220 C260 220 270 216 300 216 C330 216 340 220 388 220"/>
<!-- (c) ferro: strongly concentrated -->
<path d="M412 76 C455 76 462 126 500 126 C538 126 545 76 588 76"/>
<path d="M412 102 C452 102 462 134 500 134 C538 134 548 102 588 102"/>
<path d="M412 128 C452 128 462 142 500 142 C538 142 548 128 588 128"/>
<path d="M412 150 L588 150"/>
<path d="M412 172 C452 172 462 158 500 158 C538 158 548 172 588 172"/>
<path d="M412 198 C452 198 462 166 500 166 C538 166 548 198 588 198"/>
<path d="M412 224 C455 224 462 174 500 174 C538 174 545 224 588 224"/>
</g>
<g font-weight="700" text-anchor="middle">
<text x="100" y="40">(a) diamagnetic</text><text x="300" y="40">(b) paramagnetic</text><text x="500" y="40">(c) ferromagnetic</text>
</g>
<g font-size="12" text-anchor="middle" fill="#475569">
<text x="100" y="256">χ small, negative</text><text x="100" y="272">μᵣ slightly &lt; 1 · repelled</text>
<text x="300" y="256">χ small, positive</text><text x="300" y="272">μᵣ slightly &gt; 1 · attracted</text>
<text x="500" y="256">χ very large, positive</text><text x="500" y="272">μᵣ ≫ 1 · strongly attracted</text>
</g>
</g>
</svg>
"""),
("domains", "Magnetic domains in a ferromagnet. (a) Unmagnetised: each domain is magnetised, but the domains point in random directions and cancel. (b) In an external field, the domains line up (and favourably aligned ones grow), giving a large net magnetisation.", """
<svg viewBox="0 0 600 300" role="img" aria-labelledby="t-dm" xmlns="http://www.w3.org/2000/svg">
<title id="t-dm">Ferromagnetic sample divided into domains, randomly oriented without a field and aligned in an external field</title>
<defs>
<marker id="ar-dm" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#b91c1c"/></marker>
<marker id="ab-dm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker>
</defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- grids -->
<g fill="#f8fafc" stroke="#64748b" stroke-width="1.4">
<rect x="50" y="63" width="198" height="198"/><rect x="350" y="63" width="198" height="198"/>
</g>
<g stroke="#94a3b8" stroke-width="1.1">
<line x1="116" y1="63" x2="116" y2="261"/><line x1="182" y1="63" x2="182" y2="261"/><line x1="50" y1="129" x2="248" y2="129"/><line x1="50" y1="195" x2="248" y2="195"/>
<line x1="416" y1="63" x2="416" y2="261"/><line x1="482" y1="63" x2="482" y2="261"/><line x1="350" y1="129" x2="548" y2="129"/><line x1="350" y1="195" x2="548" y2="195"/>
</g>
<!-- domain moments -->
<g stroke="#b91c1c" stroke-width="2.6" marker-end="url(#ar-dm)">
<line x1="67.0" y1="101.8" x2="99.0" y2="90.2"/><line x1="162.9" y1="105.8" x2="135.1" y2="86.2"/><line x1="218.0" y1="79.3" x2="212.0" y2="112.7"/><line x1="80.0" y1="178.7" x2="86.0" y2="145.3"/><line x1="165.0" y1="156.2" x2="133.0" y2="167.8"/><line x1="200.3" y1="153.5" x2="229.7" y2="170.5"/><line x1="88.8" y1="244.0" x2="77.2" y2="212.0"/><line x1="140.5" y1="213.3" x2="157.5" y2="242.7"/><line x1="231.7" y1="231.0" x2="198.3" y2="225.0"/>
<line x1="366.0" y1="96.0" x2="400.0" y2="96.0"/><line x1="432.0" y1="96.0" x2="466.0" y2="96.0"/><line x1="498.0" y1="96.0" x2="532.0" y2="96.0"/><line x1="366.0" y1="162.0" x2="400.0" y2="162.0"/><line x1="432.6" y1="166.4" x2="465.4" y2="157.6"/><line x1="498.0" y1="162.0" x2="532.0" y2="162.0"/><line x1="366.0" y1="228.0" x2="400.0" y2="228.0"/><line x1="432.0" y1="228.0" x2="466.0" y2="228.0"/><line x1="498.0" y1="228.0" x2="532.0" y2="228.0"/>
</g>
<!-- external field -->
<line x1="370" y1="38" x2="530" y2="38" stroke="#2563eb" stroke-width="2.4" marker-end="url(#ab-dm)"/>
<text x="450" y="28" text-anchor="middle" font-weight="700" fill="#2563eb">external field B</text>
<text x="149" y="38" text-anchor="middle" fill="#475569">no external field</text>
<text x="149" y="288" text-anchor="middle" font-weight="700">(a) unmagnetised: net M = 0</text>
<text x="449" y="288" text-anchor="middle" font-weight="700">(b) magnetised: large net M</text>
</g>
</svg>
"""),
],
"formulas": [
("Magnetic moment of a solenoid / bar magnet", "m = NIA (solenoid); m points S → N", "800 turns, 2.5 cm², 3 A ⇒ m = 0.60 A m²"),
("Axial field of a short magnet", "B = (μ₀/4π) · 2m/r³ (along m)", "m = 0.40 A m², r = 0.5 m ⇒ 6.4 × 10⁻⁷ T"),
("Equatorial field of a short magnet", "B = (μ₀/4π) · m/r³ (opposite to m)", "same magnet ⇒ 3.2 × 10⁻⁷ T"),
("Torque on a dipole", "τ = m × B; τ = mB sin θ", "τ = 0.045 N m at 30° in 0.25 T ⇒ m = 0.36 A m²"),
("Potential energy of a dipole", "U = −m · B = −mB cos θ", "stable at 0° (−mB), unstable at 180° (+mB)"),
("Work to turn dipole 0° → 180°", "W = 2mB", "m = 0.36 A m², B = 0.25 T ⇒ 0.18 J"),
("Oscillating needle", "T = 2π√(I/mB) ⇒ B = 4π²I/(mT²)", "I = 7.5 × 10⁻⁶ kg m², m = 0.067 A m², T = 0.67 s ⇒ B ≈ 0.01 T"),
("Gauss's law for magnetism", "∮ B · dS = 0", "no magnetic monopoles"),
("Magnetisation", "M = m(net) / V (A m⁻¹)", "iron domain: 8.0 × 10⁻¹³ A m² in 10⁻¹⁸ m³ ⇒ 8.0 × 10⁵ A m⁻¹"),
("Magnetic intensity (solenoid)", "H = nI; H = B/μ₀ − M", "1000 m⁻¹, 2 A ⇒ H = 2000 A m⁻¹"),
("Field in a material", "B = μ₀(H + M) = μ₀μᵣH", "μᵣ = 400, H = 2000 A m⁻¹ ⇒ B ≈ 1.0 T"),
("Susceptibility and permeability", "M = χH; μᵣ = 1 + χ; μ = μ₀μᵣ", "χ = 5.5 × 10⁻⁵ ⇒ μᵣ = 1.000055 (paramagnetic)"),
("Curie's law (paramagnets)", "M = C B₀/T; χ = Cμ₀/T", "halve T ⇒ χ doubles"),
("Curie–Weiss law (ferro above Tc)", "χ = C/(T − Tc)", "Fe: Tc = 1043 K"),
],
"worked": [
("The susceptibility of a material is −4.2 × 10⁻⁶. Name the type of material and state its relative permeability. How will a rod of it set in a uniform magnetic field? (2 marks)", """
<p>χ is small and negative, so the material is <b>diamagnetic</b>. μᵣ = 1 + χ = 1 − 0.0000042 = <b>0.9999958</b> (slightly less than 1).</p>
<p>A diamagnetic rod sets itself <b>perpendicular</b> to a uniform field (and in a non-uniform field it moves towards the weaker region).</p>
"""),
("A short bar magnet placed with its axis at 30° to a uniform field of 0.25 T experiences a torque of 4.5 × 10⁻² N m. (a) Find its magnetic moment. (b) How much work is needed to turn it from its stable to its unstable position? (2 marks)", """
<ol>
<li>(a) τ = mB sin θ ⇒ m = τ/(B sin θ) = 4.5 × 10⁻²/(0.25 × 0.5) = <b>0.36 A m²</b> (J T⁻¹).</li>
<li>(b) Stable position θ = 0°: U = −mB. Unstable θ = 180°: U = +mB. Work W = 2mB = 2 × 0.36 × 0.25 = <b>0.18 J</b>.</li>
</ol>
"""),
("A bar magnet of magnetic moment 0.40 A m² is 5.0 cm long. Find the magnitude of the magnetic field at a distance of 50 cm from its centre (a) on its axis, (b) on its equatorial line. (2 marks)", """
<p>Since 50 cm ≫ 5 cm, use the short-dipole formulas with μ₀/4π = 10⁻⁷ T m A⁻¹.</p>
<ol>
<li>(a) B<sub>A</sub> = 10⁻⁷ × 2 × 0.40/(0.50)³ = 8 × 10⁻⁸/0.125 = <b>6.4 × 10⁻⁷ T</b>, along the magnetic moment.</li>
<li>(b) B<sub>E</sub> = 10⁻⁷ × 0.40/(0.50)³ = <b>3.2 × 10⁻⁷ T</b>, opposite to the magnetic moment.</li>
</ol>
"""),
("A magnetic needle of magnetic moment 6.7 × 10⁻² A m² and moment of inertia 7.5 × 10⁻⁶ kg m² makes 10 complete oscillations in 6.70 s in a uniform magnetic field. Find the magnitude of the field. (3 marks)", """
<ol>
<li>Time period T = 6.70/10 = 0.670 s.</li>
<li>For small oscillations the restoring torque is mBθ, so T = 2π√(I/mB) ⇒ B = 4π²I/(mT²).</li>
<li>B = (4 × 9.87 × 7.5 × 10⁻⁶)/(6.7 × 10⁻² × 0.670²) = (2.96 × 10⁻⁴)/(3.01 × 10⁻²) ≈ <b>0.98 × 10⁻² T ≈ 0.01 T</b>.</li>
</ol>
"""),
("A solenoid with 1000 turns per metre carries a current of 2.0 A. Its core has relative permeability 400. Find (a) H, (b) M, (c) B inside the core and (d) the magnetising current Iₘ (the extra current that would produce the same B without the core). (3 marks)", """
<ol>
<li>(a) H = nI = 1000 × 2.0 = <b>2.0 × 10³ A m⁻¹</b>.</li>
<li>(b) χ = μᵣ − 1 = 399, so M = χH = 399 × 2000 ≈ <b>8.0 × 10⁵ A m⁻¹</b>.</li>
<li>(c) B = μᵣμ₀H = 400 × 4π × 10⁻⁷ × 2000 ≈ <b>1.0 T</b>.</li>
<li>(d) B = μ₀n(I + I<sub>m</sub>) and B = μ₀μᵣnI ⇒ I<sub>m</sub> = (μᵣ − 1)I = 399 × 2.0 ≈ <b>798 A</b>.</li>
</ol>
<p class="ans">The core multiplies the field 400 times: this is why electromagnets use soft-iron cores.</p>
"""),
("A paramagnetic salt contains 2.0 × 10²⁴ atomic dipoles, each of moment 1.5 × 10⁻²³ J T⁻¹. In a field of 0.64 T at 4.2 K it reaches 15% of saturation magnetisation. Find its total magnetic moment in a field of 0.98 T at 2.8 K. (3 marks)", """
<ol>
<li>Saturation moment (all dipoles aligned) = 2.0 × 10²⁴ × 1.5 × 10⁻²³ = 30 J T⁻¹. At 15%: M₁ = 0.15 × 30 = 4.5 J T⁻¹.</li>
<li>Curie's law: M ∝ B/T, so M₂/M₁ = (B₂/B₁)(T₁/T₂) = (0.98/0.64)(4.2/2.8) = 1.531 × 1.5 = 2.30.</li>
<li>M₂ = 4.5 × 2.30 ≈ <b>10.3 J T⁻¹</b> (about 34% of saturation, so Curie's law still applies).</li>
</ol>
"""),
("A domain in ferromagnetic iron is a cube of side 1 μm. Estimate the number of iron atoms in it, its maximum magnetic moment and its magnetisation. (Molar mass of iron = 55 g mol⁻¹, density = 7.9 g cm⁻³, moment of each atom = 9.27 × 10⁻²⁴ A m².) (3 marks)", """
<ol>
<li>Volume V = (10⁻⁶ m)³ = 10⁻¹⁸ m³ = 10⁻¹² cm³; mass = 7.9 × 10⁻¹² g.</li>
<li>Number of atoms N = (7.9 × 10⁻¹²/55) × 6.02 × 10²³ ≈ <b>8.65 × 10¹⁰</b>.</li>
<li>Maximum moment (all aligned) m = N × 9.27 × 10⁻²⁴ ≈ <b>8.0 × 10⁻¹³ A m²</b>.</li>
<li>Magnetisation M = m/V = 8.0 × 10⁻¹³/10⁻¹⁸ = <b>8.0 × 10⁵ A m⁻¹</b>.</li>
</ol>
"""),
("Distinguish between diamagnetic, paramagnetic and ferromagnetic substances on the basis of (i) susceptibility and relative permeability, (ii) behaviour in a non-uniform field, (iii) field lines when placed in a uniform field, (iv) effect of temperature. Give one example of each and explain ferromagnetism using domains. (5 marks)", """
<ol>
<li><b>Susceptibility / permeability:</b> dia — χ small and negative, μᵣ slightly less than 1; para — χ small and positive, μᵣ slightly more than 1; ferro — χ very large and positive (~10³), μᵣ ≫ 1.</li>
<li><b>Non-uniform field:</b> dia moves from stronger to weaker field (weakly repelled); para moves from weaker to stronger field (weakly attracted); ferro is strongly attracted towards the stronger field.</li>
<li><b>Field lines</b> (draw Fig. 4): fewer lines pass through a diamagnetic sample; slightly more through a paramagnetic one; many more crowd into a ferromagnetic one.</li>
<li><b>Temperature:</b> diamagnetism is almost independent of temperature; paramagnetic χ ∝ 1/T (Curie's law); a ferromagnet becomes paramagnetic above its Curie temperature, χ = C/(T − T<sub>c</sub>).</li>
<li><b>Examples:</b> bismuth or copper (dia); aluminium or oxygen (para); iron, cobalt or nickel (ferro).</li>
<li><b>Domains:</b> in a ferromagnet, strong interactions make neighbouring atomic moments line up over regions ~1 mm across (~10¹¹ atoms). In an unmagnetised sample the domains point randomly and cancel; an applied field makes aligned domains grow and others rotate, giving a large net M along the field (draw Fig. 5).</li>
</ol>
"""),
],
"mistakes": [
("Field lines start and end on poles", "Magnetic field lines begin at the N pole and end at the S pole.", "They are closed loops: N → S outside and S → N inside the magnet (∮B·dS = 0)."),
("Equatorial field direction", "The field on the equatorial line points along m.", "On the equatorial line B is opposite to m; on the axis it is along m. B(axial) = 2 × B(equatorial)."),
("Negative permeability", "For a diamagnet, μᵣ is negative.", "χ is negative, but μᵣ = 1 + χ is slightly less than 1 (μᵣ = 0 only for a superconductor)."),
("Wrong stable position", "Energy is least when m is perpendicular to B.", "U = −mB cos θ is least at θ = 0° (stable) and greatest at 180° (unstable); U = 0 at 90°."),
("Ferromagnet above T_c", "Above the Curie temperature iron becomes diamagnetic / non-magnetic.", "Above Tc a ferromagnet becomes paramagnetic, with χ = C/(T − Tc)."),
("Curie's law for every material", "Applying χ ∝ 1/T to diamagnets.", "Curie's law is for paramagnets; diamagnetism hardly depends on temperature."),
("Cutting a magnet", "Cutting a bar magnet at its middle separates the N pole from the S pole.", "Each piece is a complete magnet with both poles; isolated poles do not exist."),
],
"revision": [
"Like poles repel, unlike attract; a cut magnet gives two complete magnets — no monopoles.",
"Field lines: closed loops (N → S outside, S → N inside), never cross, density ∝ |B|, tangent gives direction.",
"A bar magnet ≡ a solenoid; m points from S to N; unit A m² = J T⁻¹.",
"Axial: B = (μ₀/4π)·2m/r³ along m. Equatorial: B = (μ₀/4π)·m/r³ opposite to m. Both ∝ 1/r³.",
"Electric ↔ magnetic dipole: p → m, E → B, 1/ε₀ → μ₀.",
"Dipole in uniform B: net force 0, torque τ = m × B = mB sin θ.",
"U = −m·B: stable at 0° (−mB), unstable at 180° (+mB); work to flip = 2mB.",
"Oscillating needle: T = 2π√(I/mB).",
"Gauss's law for magnetism: ∮B·dS = 0 (no isolated poles).",
"M = moment per volume; H = nI = B/μ₀ − M (both A m⁻¹); B = μ₀(H + M).",
"M = χH; μᵣ = 1 + χ; μ = μ₀μᵣ; χ and μᵣ are dimensionless.",
"Dia: χ small negative, μᵣ < 1, move to weaker field (Bi, Cu, water); superconductor χ = −1 (Meissner effect).",
"Para: χ small positive, μᵣ > 1, move to stronger field (Al, Na, O₂); Curie's law χ = Cμ₀/T.",
"Ferro: χ ~ 10³, domains ~1 mm with ~10¹¹ atoms (Fe, Co, Ni, Gd).",
"Above Curie temperature a ferromagnet becomes paramagnetic: χ = C/(T − Tc); Fe 1043 K, Ni 631 K.",
"Hard ferromagnets (Alnico) → permanent magnets; soft iron → electromagnets and transformer cores.",
],
"practice": [
("cbse-class-12-physics-mock-papers.html", "Class 12 Physics mock papers"),
("virtual-labs/physics/09-electromagnet.html", "Electromagnet (ferromagnetic core) — virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
