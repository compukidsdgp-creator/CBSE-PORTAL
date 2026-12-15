"""Class 12 Mathematics — Chapter 10: Vector Algebra (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "vector-algebra",
"class": "12", "subject": "Mathematics", "subject_slug": "maths", "number": 10,
"title": "Vector Algebra",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit IV · Vectors and Three-dimensional Geometry",
"description": "CBSE Class 12 Maths Chapter 10 notes: types of vectors, direction cosines, addition, components, section formula, scalar (dot) product, projection and vector (cross) product with areas — with diagrams, solved board questions and common mistakes.",
"glance": """
<p>A vector has both magnitude and direction. This chapter teaches you to write vectors in components, add them, multiply them by numbers, and multiply two vectors in two ways: the <b>dot product</b>, which gives a number and measures angles, and the <b>cross product</b>, which gives a perpendicular vector and measures areas. Unit IV (with Three-dimensional Geometry) carries <b>14 marks</b>, and the line problems of the next chapter depend on both products.</p>
<ul>
  <li>Find magnitudes, unit vectors, direction cosines, and a vector of given length in a given direction.</li>
  <li>Use the section formula, and show that three points are collinear.</li>
  <li>Find the angle between two vectors, test ⊥ and ∥, and find a projection.</li>
  <li>Find a vector perpendicular to two given vectors with 𝐚 × 𝐛.</li>
  <li>Find the area of a triangle or a parallelogram using |𝐚 × 𝐛|.</li>
</ul>
""",
"concepts": [
("Scalars, vectors and notation", """
<p>A <b>scalar</b> is a quantity with magnitude only, given by one real number: time 5 s, mass 10 kg, density, work, speed, temperature. A <b>vector</b> has magnitude <b>and</b> direction: displacement 2 m north-west, velocity, acceleration, force, weight.</p>
<p>A vector is drawn as a <b>directed line segment</b>. In 𝐀𝐁, A is the <b>initial point</b>, B is the <b>terminal point</b>, the arrowhead shows the direction, and the length AB is the <b>magnitude</b> |𝐀𝐁|. Because it is a length, |𝐚| ≥ 0; a statement such as |𝐚| &lt; 0 has no meaning.</p>
<p><b>Notation.</b> In these notes a vector is printed in bold in the text (𝐚, 𝐛, 𝐀𝐁, and 𝟎 for the zero vector) and with an arrow in the figures. In your answer book you cannot write bold, so <b>draw the arrow</b> over the letter (over both letters of 𝐀𝐁), and a cap (^) over a unit vector. A vector written without its arrow reads as a number.</p>
<p><b>Representing a displacement.</b> For “40 km, 30° south of west”, choose a scale (say 1 cm = 10 km), start at O, face west, turn 30° towards south, and draw 𝐎𝐏 of length 4 cm.</p>
"""),
("Position vector, direction cosines and direction ratios", """
<p>With O as origin, the vector 𝐎𝐏 from O to the point P(x, y, z) is the <b>position vector</b> of P (Fig. 1). Using the distance formula,</p>
<p class="eq">𝐫 = 𝐎𝐏 = xî + yĵ + zk̂, &nbsp; |𝐫| = √(x² + y² + z²)</p>
<p>If 𝐫 makes angles α, β, γ with the positive X, Y and Z axes, these are its <b>direction angles</b>, and their cosines are the <b>direction cosines</b> l, m, n. In Fig. 1, triangle OAP is right-angled at A, so cos α = OA/OP = x/r. In the same way:</p>
<p class="eq">l = cos α = x/r, &nbsp; m = cos β = y/r, &nbsp; n = cos γ = z/r, &nbsp; l² + m² + n² = 1</p>
<p>The last result follows because x² + y² + z² = r². Any numbers a, b, c proportional to l, m, n are <b>direction ratios</b>; the components x, y, z are the simplest choice. Direction cosines of a vector are fixed, but direction ratios are not unique, and a² + b² + c² is not 1 in general.</p>
<p><b>Example.</b> For 𝐚 = î + ĵ + √2 k̂, |𝐚| = √(1 + 1 + 2) = 2, so the direction cosines are ½, ½, 1/√2. The vector makes 60°, 60° and 45° with the X, Y and Z axes.</p>
"""),
("Types of vectors", """
<ul>
  <li><b>Zero (null) vector 𝟎:</b> initial and terminal points coincide, e.g. 𝐀𝐀. Its magnitude is 0 and it has no definite direction.</li>
  <li><b>Unit vector:</b> magnitude 1. The unit vector in the direction of 𝐚 is written â.</li>
  <li><b>Co-initial vectors:</b> have the same initial point.</li>
  <li><b>Collinear vectors:</b> parallel to the same line, whatever their magnitudes and directions.</li>
  <li><b>Equal vectors:</b> same magnitude and same direction, wherever they start.</li>
  <li><b>Negative of a vector:</b> same magnitude, opposite direction: 𝐁𝐀 = −𝐀𝐁.</li>
</ul>
<p>Equal vectors are always collinear, but collinear vectors need not be equal: they may differ in length or point in opposite ways. Two vectors with equal magnitudes are also not necessarily equal. The vectors used here are <b>free vectors</b>: they may be moved parallel to themselves without changing.</p>
"""),
("Addition of vectors", """
<p><b>Triangle law.</b> Place the tail of 𝐛 at the head of 𝐚. The vector from the tail of 𝐚 to the head of 𝐛 is 𝐚 + 𝐛 (Fig. 2). In triangle ABC:</p>
<p class="eq">𝐀𝐁 + 𝐁𝐂 = 𝐀𝐂, &nbsp; so &nbsp; 𝐀𝐁 + 𝐁𝐂 + 𝐂𝐀 = 𝐀𝐀 = 𝟎</p>
<p>Sides of a triangle taken <b>in order</b> therefore add up to the zero vector.</p>
<p><b>Parallelogram law.</b> If 𝐚 and 𝐛 are drawn from the same point as adjacent sides of a parallelogram, their sum is the <b>diagonal through that point</b>. The two laws agree, because the opposite side of the parallelogram is also 𝐛.</p>
<p><b>Difference.</b> 𝐚 − 𝐛 means 𝐚 + (−𝐛). When both start from O, it is the other diagonal, drawn <b>from the head of 𝐛 to the head of 𝐚</b>.</p>
<p><b>Properties.</b> Commutative: 𝐚 + 𝐛 = 𝐛 + 𝐚. Associative: (𝐚 + 𝐛) + 𝐜 = 𝐚 + (𝐛 + 𝐜). Additive identity: 𝐚 + 𝟎 = 𝐚. Additive inverse: 𝐚 + (−𝐚) = 𝟎.</p>
<p><b>Example (2-mark type in the CBSE 2026–27 sample paper).</b> In a parallelogram ABCD with diagonals 𝐀𝐂 = 𝐮 and 𝐁𝐃 = 𝐯, we have 𝐮 = 𝐀𝐁 + 𝐀𝐃 and 𝐯 = 𝐀𝐃 − 𝐀𝐁. Adding and subtracting, 𝐀𝐃 = ½(𝐮 + 𝐯) and 𝐀𝐁 = ½(𝐮 − 𝐯).</p>
"""),
("Multiplication by a scalar and unit vectors", """
<p>λ𝐚 is a vector collinear with 𝐚, of magnitude <b>|λ| |𝐚|</b>. It has the same direction as 𝐚 if λ &gt; 0 and the opposite direction if λ &lt; 0. With λ = 1/|𝐚| the magnitude becomes 1, which gives the unit vector:</p>
<p class="eq">â = 𝐚/|𝐚| &nbsp; (𝐚 ≠ 𝟎)</p>
<p>So a vector of magnitude k in the direction of 𝐚 is kâ; if only “parallel to 𝐚” is asked, both kâ and −kâ are correct. Scalar multiplication obeys λ(𝐚 + 𝐛) = λ𝐚 + λ𝐛, (λ + μ)𝐚 = λ𝐚 + μ𝐚 and λ(μ𝐚) = (λμ)𝐚.</p>
"""),
("Components of a vector", """
<p>î, ĵ, k̂ are unit vectors along the positive X, Y and Z axes. In 𝐫 = xî + yĵ + zk̂, the numbers x, y, z are the <b>scalar components</b>, and xî, yĵ, zk̂ are the <b>vector components</b>. For 𝐚 = a₁î + a₂ĵ + a₃k̂ and 𝐛 = b₁î + b₂ĵ + b₃k̂:</p>
<ul>
  <li><b>Sum and difference:</b> 𝐚 ± 𝐛 = (a₁ ± b₁)î + (a₂ ± b₂)ĵ + (a₃ ± b₃)k̂.</li>
  <li><b>Scalar multiple:</b> λ𝐚 = λa₁î + λa₂ĵ + λa₃k̂.</li>
  <li><b>Equality:</b> 𝐚 = 𝐛 ⇔ a₁ = b₁, a₂ = b₂ and a₃ = b₃.</li>
  <li><b>Collinearity:</b> non-zero vectors 𝐚 and 𝐛 are collinear ⇔ 𝐛 = λ𝐚 for some non-zero λ ⇔ b₁/a₁ = b₂/a₂ = b₃/a₃ (when no aᵢ is zero).</li>
</ul>
<p><b>Vector joining two points.</b> For P(x₁, y₁, z₁) and Q(x₂, y₂, z₂), the triangle law gives 𝐎𝐏 + 𝐏𝐐 = 𝐎𝐐, so subtract <b>terminal minus initial</b>:</p>
<p class="eq">𝐏𝐐 = 𝐎𝐐 − 𝐎𝐏 = (x₂ − x₁)î + (y₂ − y₁)ĵ + (z₂ − z₁)k̂</p>
<p><b>Collinear points.</b> A, B, C are collinear if 𝐀𝐁 = λ𝐁𝐂. The vectors are then parallel and share the point B, so they lie on one line. Both reasons are needed for full marks.</p>
"""),
("Section formula", """
<p>Let 𝐚 and 𝐛 be the position vectors of A and B, and let R (position vector 𝐫) divide AB in the ratio m : n (Fig. 3).</p>
<p><b>Internal division.</b> Here n 𝐀𝐑 = m 𝐑𝐁, so n(𝐫 − 𝐚) = m(𝐛 − 𝐫). Collecting 𝐫 gives</p>
<p class="eq">𝐫 = (m𝐛 + n𝐚)/(m + n)</p>
<p><b>External division.</b> R lies on AB produced, and AR : RB = m : n with m ≠ n:</p>
<p class="eq">𝐫 = (m𝐛 − n𝐚)/(m − n)</p>
<p><b>Mid-point.</b> Put m = n in the internal formula: 𝐫 = (𝐚 + 𝐛)/2. Note the cross-over: m, the part next to A, multiplies 𝐛.</p>
<p><b>Example.</b> If 𝐎𝐏 = 3𝐚 − 2𝐛 and 𝐎𝐐 = 𝐚 + 𝐛, the point dividing PQ in the ratio 2 : 1 is (2(𝐚 + 𝐛) + (3𝐚 − 2𝐛))/3 = <b>5𝐚/3</b> internally, and (2(𝐚 + 𝐛) − (3𝐚 − 2𝐛))/(2 − 1) = <b>4𝐛 − 𝐚</b> externally.</p>
"""),
("Scalar (dot) product", """
<p>For non-zero 𝐚 and 𝐛 with angle θ between them, 0 ≤ θ ≤ π,</p>
<p class="eq">𝐚 · 𝐛 = |𝐚| |𝐛| cos θ</p>
<p>The result is a <b>real number</b>. If either vector is 𝟎, θ is not defined and we define 𝐚 · 𝐛 = 0. The angle θ is measured with <b>both tails at the same point</b>. From the definition:</p>
<ul>
  <li>𝐚 · 𝐛 = 0 ⇔ 𝐚 ⊥ 𝐛, for non-zero vectors (cos 90° = 0). This is the standard test for perpendicularity.</li>
  <li>θ = 0 gives 𝐚 · 𝐛 = |𝐚||𝐛|; in particular <b>𝐚 · 𝐚 = |𝐚|²</b>. θ = π gives 𝐚 · 𝐛 = −|𝐚||𝐛|.</li>
  <li>î·î = ĵ·ĵ = k̂·k̂ = 1 and î·ĵ = ĵ·k̂ = k̂·î = 0.</li>
  <li>The product is commutative, 𝐚·𝐛 = 𝐛·𝐚; distributive, 𝐚·(𝐛 + 𝐜) = 𝐚·𝐛 + 𝐚·𝐜; and (λ𝐚)·𝐛 = λ(𝐚·𝐛).</li>
</ul>
<p>Expanding with these facts, only the î·î, ĵ·ĵ and k̂·k̂ terms survive:</p>
<p class="eq">𝐚 · 𝐛 = a₁b₁ + a₂b₂ + a₃b₃, &nbsp; cos θ = (𝐚 · 𝐛)/(|𝐚||𝐛|)</p>
<p><b>Expanding magnitudes.</b> To use a condition on |𝐚 + 𝐛|, square it first:</p>
<p class="eq">|𝐚 ± 𝐛|² = |𝐚|² ± 2 𝐚·𝐛 + |𝐛|²; &nbsp; (𝐚 + 𝐛)·(𝐚 − 𝐛) = |𝐚|² − |𝐛|²</p>
<p>So |𝐚 + 𝐛| = |𝐚 − 𝐛| exactly when 𝐚 · 𝐛 = 0. Geometrically, a parallelogram with equal diagonals is a rectangle.</p>
<p><b>Two inequalities.</b> Since |cos θ| ≤ 1, we get |𝐚 · 𝐛| ≤ |𝐚||𝐛| (<b>Cauchy–Schwarz inequality</b>). Then |𝐚 + 𝐛|² ≤ |𝐚|² + 2|𝐚||𝐛| + |𝐛|² = (|𝐚| + |𝐛|)², so |𝐚 + 𝐛| ≤ |𝐚| + |𝐛| (<b>triangle inequality</b>). If |𝐚 + 𝐛| = |𝐚| + |𝐛| for points with 𝐀𝐁 = 𝐚 and 𝐁𝐂 = 𝐛, then A, B, C are collinear.</p>
"""),
("Projection of a vector on a line", """
<p>Drop a perpendicular from the head of 𝐚 to the line along 𝐛 (Fig. 4). The signed length cut off is the <b>projection</b> of 𝐚 on 𝐛, equal to |𝐚| cos θ. Since 𝐚 · 𝐛 = |𝐛| (|𝐚| cos θ),</p>
<p class="eq">projection of 𝐚 on 𝐛 = (𝐚 · 𝐛)/|𝐛| = 𝐚 · b̂</p>
<p>Divide by the magnitude of the vector <b>on which</b> you project. The projection is a number: positive for acute θ, zero for θ = 90°, negative for obtuse θ. The <b>projection vector</b> is this number times b̂, i.e. ((𝐚 · 𝐛)/|𝐛|²) 𝐛. The projections of 𝐚 on the axes are just a₁, a₂, a₃.</p>
"""),
("Vector (cross) product", """
<p>For non-zero, non-parallel 𝐚 and 𝐛 with angle θ between them,</p>
<p class="eq">𝐚 × 𝐛 = |𝐚| |𝐛| sin θ n̂</p>
<p>where n̂ is the unit vector <b>perpendicular to both</b> 𝐚 and 𝐛, such that 𝐚, 𝐛, n̂ form a right-handed system (Fig. 5). If either vector is 𝟎, the product is defined to be 𝟎. Consequences:</p>
<ul>
  <li>𝐚 × 𝐛 is a <b>vector</b>, and its magnitude is |𝐚||𝐛| sin θ because sin θ ≥ 0 for 0 ≤ θ ≤ π.</li>
  <li>For non-zero vectors, 𝐚 × 𝐛 = 𝟎 ⇔ 𝐚 ∥ 𝐛. In particular 𝐚 × 𝐚 = 𝟎.</li>
  <li><b>Not commutative:</b> 𝐛 × 𝐚 = −(𝐚 × 𝐛), because curling the other way reverses n̂.</li>
  <li>î × ĵ = k̂, ĵ × k̂ = î, k̂ × î = ĵ (cyclic order); reversing the order changes the sign: ĵ × î = −k̂.</li>
  <li>Distributive: 𝐚 × (𝐛 + 𝐜) = 𝐚 × 𝐛 + 𝐚 × 𝐜; also λ(𝐚 × 𝐛) = (λ𝐚) × 𝐛 = 𝐚 × (λ𝐛).</li>
</ul>
<p>In components, expand this determinant along the first row:</p>
<table>
<tr><td>î</td><td>ĵ</td><td>k̂</td></tr>
<tr><td>a₁</td><td>a₂</td><td>a₃</td></tr>
<tr><td>b₁</td><td>b₂</td><td>b₃</td></tr>
</table>
<p class="eq">𝐚 × 𝐛 = (a₂b₃ − a₃b₂)î − (a₁b₃ − a₃b₁)ĵ + (a₁b₂ − a₂b₁)k̂</p>
<p>Do not lose the <b>minus sign</b> before ĵ. To check your answer, its dot product with 𝐚 and with 𝐛 must be 0.</p>
<p><b>Unit vectors perpendicular to both 𝐚 and 𝐛</b> are ±(𝐚 × 𝐛)/|𝐚 × 𝐛|. There are two, in opposite directions.</p>
"""),
("Area, and linking the two products", """
<p>In the parallelogram with adjacent sides 𝐚 and 𝐛, the base is |𝐚| and the height is |𝐛| sin θ (Fig. 5). Hence</p>
<p class="eq">area of parallelogram = |𝐚 × 𝐛|, &nbsp; area of triangle = ½ |𝐚 × 𝐛|</p>
<p>For triangle ABC use two sides <b>from the same vertex</b>: area = ½|𝐀𝐁 × 𝐀𝐂|. If the <b>diagonals</b> 𝐝₁, 𝐝₂ of a parallelogram are given, area = ½|𝐝₁ × 𝐝₂|, because (𝐚 + 𝐛) × (𝐛 − 𝐚) = 2(𝐚 × 𝐛).</p>
<p><b>Linking identity.</b> Since sin²θ + cos²θ = 1,</p>
<p class="eq">|𝐚 × 𝐛|² + (𝐚 · 𝐛)² = |𝐚|² |𝐛|²</p>
<p>For example, if |𝐚| = 2, 𝐚 · 𝐛 = 6 and |𝐚 × 𝐛| = 8, then 64 + 36 = 4|𝐛|², so |𝐛| = 5. Use the cross product for areas and perpendicular vectors, but the <b>dot product for angles</b>: sin θ is the same for θ and 180° − θ, so it cannot tell an acute angle from an obtuse one.</p>
<p><i>Syllabus note:</i> the scalar triple product is not listed in the 2026–27 syllabus for this chapter.</p>
"""),
],
"diagrams": [
("position-vector", "Position vector of P(x, y, z). A, B, C are the feet of the perpendiculars from P on the axes; α, β, γ are the direction angles.", """
<svg viewBox="0 0 540 428" role="img" aria-labelledby="t-pv" xmlns="http://www.w3.org/2000/svg">
<title id="t-pv">Position vector of a point P in space with its direction angles</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<line x1="215" y1="255" x2="78.6" y2="358.9" stroke="#374151" stroke-width="1.5"/><path d="M72.2 363.8 L81.6 361.4 L77.1 355.3 Z" fill="#374151"/>
<text x="62.2" y="377.8" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">X</text>
<line x1="215" y1="255" x2="492.1" y2="255" stroke="#374151" stroke-width="1.5"/><path d="M500.2 255 L491.2 251.2 L491.2 258.8 Z" fill="#374151"/>
<text x="512.2" y="260" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">Y</text>
<line x1="215" y1="255" x2="215" y2="33.7" stroke="#374151" stroke-width="1.5"/><path d="M215 25.6 L211.2 34.6 L218.8 34.6 Z" fill="#374151"/>
<text x="215" y="17.6" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">Z</text>
<line x1="131" y1="319" x2="341.8" y2="319" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="425.8" y1="255" x2="341.8" y2="319" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="341.8" y1="319" x2="341.8" y2="139.2" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="131" y1="319" x2="131" y2="139.2" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="215" y1="75.2" x2="131" y2="139.2" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="131" y1="139.2" x2="341.8" y2="139.2" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="425.8" y1="255" x2="425.8" y2="75.2" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="215" y1="75.2" x2="425.8" y2="75.2" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="425.8" y1="75.2" x2="341.8" y2="139.2" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="215" y1="255" x2="333.8" y2="146.5" stroke="#1d4ed8" stroke-width="3"/><path d="M341.8 139.2 L329.5 143.6 L336.3 151 Z" fill="#1d4ed8"/>
<circle cx="131" cy="319" r="3.5" fill="#1f2937"/>
<circle cx="425.8" cy="255" r="3.5" fill="#1f2937"/>
<circle cx="215" cy="75.2" r="3.5" fill="#1f2937"/>
<path d="M249 224 A46 46 0 0 0 215 209" fill="none" stroke="#b91c1c" stroke-width="1.5"/>
<path d="M277 255 A62 62 0 0 0 260.8 213.2" fill="none" stroke="#15803d" stroke-width="1.5"/>
<path d="M234.2 237.5 A26 26 0 0 0 194.3 270.8" fill="none" stroke="#b45309" stroke-width="1.5"/>
<text x="233" y="203" font-size="15" text-anchor="middle" fill="#b91c1c" font-weight="700">γ</text>
<text x="289" y="238" font-size="15" text-anchor="middle" fill="#15803d" font-weight="700">β</text>
<text x="182" y="241" font-size="15" text-anchor="middle" fill="#b45309" font-weight="700">α</text>
<text x="351.8" y="155.2" font-size="13.5" text-anchor="start" fill="#1d4ed8" font-weight="700">P(x, y, z)</text>
<text x="285.7" y="166.6" font-size="17" text-anchor="middle" fill="#1d4ed8" font-weight="700">r</text><path d="M280.6 150.9 H290.8 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#1d4ed8" stroke-width="1.3"/>
<text x="219" y="275" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">O</text>
<text x="123" y="311" font-size="13" text-anchor="end" fill="#1f2937">A (x)</text>
<text x="427.8" y="273" font-size="13" text-anchor="start" fill="#1f2937">B (y)</text>
<text x="206" y="80.2" font-size="13" text-anchor="end" fill="#1f2937">C (z)</text>
<text x="20" y="398" font-size="12.5" text-anchor="start" fill="#1f2937">α, β, γ: angles of OP with the positive X, Y, Z axes</text>
<text x="20" y="417" font-size="12.5" text-anchor="start" fill="#1f2937">cos α = x/r, cos β = y/r, cos γ = z/r, where r = √(x² + y² + z²)</text>
</g>
</svg>
"""),
("addition-laws", "Adding and subtracting vectors: triangle law, parallelogram law, and the difference 𝐚 − 𝐛 drawn from the head of 𝐛 to the head of 𝐚.", """
<svg viewBox="0 0 555 264" role="img" aria-labelledby="t-add" xmlns="http://www.w3.org/2000/svg">
<title id="t-add">Triangle law, parallelogram law and difference of two vectors</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="90" y="22" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">Triangle law</text>
<text x="275" y="22" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">Parallelogram law</text>
<text x="462" y="22" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">Difference</text>
<line x1="22" y1="190" x2="102.1" y2="190" stroke="#1d4ed8" stroke-width="2.6"/><path d="M112 190 L101 185.4 L101 194.6 Z" fill="#1d4ed8"/>
<line x1="112" y1="190" x2="154.1" y2="91.1" stroke="#15803d" stroke-width="2.6"/><path d="M158 82 L149.4 90.3 L157.9 93.9 Z" fill="#15803d"/>
<line x1="22" y1="190" x2="150.2" y2="88.2" stroke="#b91c1c" stroke-width="2.6"/><path d="M158 82 L146.5 85.2 L152.3 92.5 Z" fill="#b91c1c"/>
<text x="67" y="210" font-size="15" text-anchor="middle" fill="#1d4ed8" font-weight="700">a</text><path d="M62.5 196.2 H71.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#1d4ed8" stroke-width="1.3"/>
<text x="150" y="144" font-size="15" text-anchor="middle" fill="#15803d" font-weight="700">b</text><path d="M145.5 130.2 H154.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#15803d" stroke-width="1.3"/>
<text x="51.2" y="122" font-size="15" text-anchor="middle" fill="#b91c1c" font-weight="700">a</text><path d="M46.8 108.2 H55.8 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#b91c1c" stroke-width="1.3"/><text x="62" y="122" font-size="15" text-anchor="middle" fill="#b91c1c" font-weight="700">+</text><text x="72.8" y="122" font-size="15" text-anchor="middle" fill="#b91c1c" font-weight="700">b</text><path d="M68.3 108.2 H77.3 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#b91c1c" stroke-width="1.3"/>
<text x="14" y="206" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">A</text>
<text x="120" y="206" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">B</text>
<text x="166" y="78" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">C</text>
<path d="M205 190 L290 190 L333 82 L248 82 Z" fill="#1d4ed8" fill-opacity="0.06"/>
<line x1="290" y1="190" x2="333" y2="82" stroke="#15803d" stroke-width="1.8" stroke-dasharray="5 4"/>
<line x1="248" y1="82" x2="333" y2="82" stroke="#1d4ed8" stroke-width="1.8" stroke-dasharray="5 4"/>
<line x1="205" y1="190" x2="280.1" y2="190" stroke="#1d4ed8" stroke-width="2.6"/><path d="M290 190 L279 185.4 L279 194.6 Z" fill="#1d4ed8"/>
<line x1="205" y1="190" x2="244.3" y2="91.2" stroke="#15803d" stroke-width="2.6"/><path d="M248 82 L239.6 90.5 L248.2 93.9 Z" fill="#15803d"/>
<line x1="205" y1="190" x2="325.4" y2="88.4" stroke="#b91c1c" stroke-width="2.6"/><path d="M333 82 L321.6 85.6 L327.6 92.6 Z" fill="#b91c1c"/>
<text x="247" y="210" font-size="15" text-anchor="middle" fill="#1d4ed8" font-weight="700">a</text><path d="M242.5 196.2 H251.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#1d4ed8" stroke-width="1.3"/>
<text x="216" y="132" font-size="15" text-anchor="middle" fill="#15803d" font-weight="700">b</text><path d="M211.5 118.2 H220.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#15803d" stroke-width="1.3"/>

<text x="197" y="206" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">O</text>
<text x="296" y="206" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">A</text>
<text x="340" y="78" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">C</text>
<text x="240" y="78" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">B</text>
<line x1="285" y1="120" x2="306" y2="60" stroke="#6b7280" stroke-width="1"/>
<text x="295.2" y="54" font-size="15" text-anchor="middle" fill="#b91c1c" font-weight="700">a</text><path d="M290.8 40.2 H299.8 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#b91c1c" stroke-width="1.3"/><text x="306" y="54" font-size="15" text-anchor="middle" fill="#b91c1c" font-weight="700">+</text><text x="316.8" y="54" font-size="15" text-anchor="middle" fill="#b91c1c" font-weight="700">b</text><path d="M312.2 40.2 H321.2 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#b91c1c" stroke-width="1.3"/>
<line x1="398" y1="190" x2="505.1" y2="190" stroke="#1d4ed8" stroke-width="2.6"/><path d="M515 190 L504 185.4 L504 194.6 Z" fill="#1d4ed8"/>
<line x1="398" y1="190" x2="436.4" y2="91.2" stroke="#15803d" stroke-width="2.6"/><path d="M440 82 L431.7 90.6 L440.3 93.9 Z" fill="#15803d"/>
<line x1="440" y1="82" x2="509.4" y2="181.9" stroke="#b91c1c" stroke-width="2.6"/><path d="M515 190 L512.5 178.3 L504.9 183.6 Z" fill="#b91c1c"/>
<text x="456" y="210" font-size="15" text-anchor="middle" fill="#1d4ed8" font-weight="700">a</text><path d="M451.5 196.2 H460.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#1d4ed8" stroke-width="1.3"/>
<text x="408" y="132" font-size="15" text-anchor="middle" fill="#15803d" font-weight="700">b</text><path d="M403.5 118.2 H412.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#15803d" stroke-width="1.3"/>
<text x="497.2" y="128" font-size="15" text-anchor="middle" fill="#b91c1c" font-weight="700">a</text><path d="M492.8 114.2 H501.8 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#b91c1c" stroke-width="1.3"/><text x="508" y="128" font-size="15" text-anchor="middle" fill="#b91c1c" font-weight="700">−</text><text x="518.8" y="128" font-size="15" text-anchor="middle" fill="#b91c1c" font-weight="700">b</text><path d="M514.2 114.2 H523.2 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#b91c1c" stroke-width="1.3"/>
<text x="390" y="206" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">O</text>
<text x="522" y="206" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">A</text>
<text x="440" y="74" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">B</text>
<text x="90" y="236" font-size="12" text-anchor="middle" fill="#4b5563">head of 𝐚 joined</text>
<text x="90" y="252" font-size="12" text-anchor="middle" fill="#4b5563">to tail of 𝐛</text>
<text x="275" y="236" font-size="12" text-anchor="middle" fill="#4b5563">same starting point;</text>
<text x="275" y="252" font-size="12" text-anchor="middle" fill="#4b5563">sum = diagonal OC</text>
<text x="462" y="236" font-size="12" text-anchor="middle" fill="#4b5563">same starting point;</text>
<text x="462" y="252" font-size="12" text-anchor="middle" fill="#4b5563">drawn from B to A</text>
</g>
</svg>
"""),
("section-formula", "R divides AB in the ratio m : n, internally (left) and externally (right). Join O to A, B and R and mark the position vectors.", """
<svg viewBox="0 0 560 290" role="img" aria-labelledby="t-sec" xmlns="http://www.w3.org/2000/svg">
<title id="t-sec">Section formula: internal and external division of AB</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="130" y="22" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">Internal division</text>
<text x="405" y="22" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">External division</text>
<line x1="30" y1="95" x2="240" y2="75" stroke="#374151" stroke-width="2"/>
<line x1="90" y1="235" x2="33.9" y2="104.1" stroke="#1d4ed8" stroke-width="2.6"/><path d="M30 95 L30.1 106.9 L38.6 103.3 Z" fill="#1d4ed8"/>
<line x1="90" y1="235" x2="233.2" y2="82.2" stroke="#15803d" stroke-width="2.6"/><path d="M240 75 L229.1 79.9 L235.8 86.2 Z" fill="#15803d"/>
<line x1="90" y1="235" x2="152.1" y2="92.1" stroke="#b91c1c" stroke-width="3"/><path d="M156 83 L147.4 91.2 L155.9 94.9 Z" fill="#b91c1c"/>
<circle cx="30" cy="95" r="3.5" fill="#1f2937"/>
<circle cx="240" cy="75" r="3.5" fill="#1f2937"/>
<circle cx="156" cy="83" r="3.5" fill="#b91c1c"/>
<text x="24" y="86" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">A</text>
<text x="248" y="70" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">B</text>
<text x="158" y="71" font-size="13" text-anchor="middle" fill="#b91c1c" font-weight="700">R</text>
<text x="90" y="252" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">O</text>
<text x="46" y="172" font-size="15" text-anchor="middle" fill="#1d4ed8" font-weight="700">a</text><path d="M41.5 158.2 H50.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#1d4ed8" stroke-width="1.3"/>
<text x="182" y="172" font-size="15" text-anchor="middle" fill="#15803d" font-weight="700">b</text><path d="M177.5 158.2 H186.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#15803d" stroke-width="1.3"/>
<text x="110" y="158" font-size="15" text-anchor="middle" fill="#b91c1c" font-weight="700">r</text><path d="M105.5 144.2 H114.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#b91c1c" stroke-width="1.3"/>
<text x="92" y="78" font-size="14" text-anchor="middle" fill="#b45309" font-weight="700" font-style="italic">m</text>
<text x="200" y="68" font-size="14" text-anchor="middle" fill="#b45309" font-weight="700" font-style="italic">n</text>
<text x="130" y="276" font-size="12" text-anchor="middle" fill="#1f2937">AR : RB = m : n, R between A and B</text>
<line x1="300" y1="130" x2="400" y2="100" stroke="#374151" stroke-width="2"/>
<line x1="400" y1="100" x2="510" y2="67" stroke="#374151" stroke-width="1.6" stroke-dasharray="5 4"/>
<line x1="365" y1="235" x2="305.2" y2="138.4" stroke="#1d4ed8" stroke-width="2.6"/><path d="M300 130 L301.9 141.8 L309.7 136.9 Z" fill="#1d4ed8"/>
<line x1="365" y1="235" x2="397.5" y2="109.6" stroke="#15803d" stroke-width="2.6"/><path d="M400 100 L392.8 109.5 L401.7 111.8 Z" fill="#15803d"/>
<line x1="365" y1="235" x2="503.5" y2="74.5" stroke="#b91c1c" stroke-width="3"/><path d="M510 67 L499.3 72.3 L506.3 78.3 Z" fill="#b91c1c"/>
<circle cx="300" cy="130" r="3.5" fill="#1f2937"/>
<circle cx="400" cy="100" r="3.5" fill="#1f2937"/>
<circle cx="510" cy="67" r="3.5" fill="#b91c1c"/>
<text x="290" y="128" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">A</text>
<text x="398" y="88" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">B</text>
<text x="522" y="69" font-size="13" text-anchor="middle" fill="#b91c1c" font-weight="700">R</text>
<text x="365" y="252" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">O</text>
<text x="318" y="190" font-size="15" text-anchor="middle" fill="#1d4ed8" font-weight="700">a</text><path d="M313.5 176.2 H322.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#1d4ed8" stroke-width="1.3"/>
<text x="372" y="168" font-size="15" text-anchor="middle" fill="#15803d" font-weight="700">b</text><path d="M367.5 154.2 H376.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#15803d" stroke-width="1.3"/>
<text x="466" y="164" font-size="15" text-anchor="middle" fill="#b91c1c" font-weight="700">r</text><path d="M461.5 150.2 H470.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#b91c1c" stroke-width="1.3"/>
<text x="405" y="276" font-size="12" text-anchor="middle" fill="#1f2937">AR : RB = m : n, R on AB produced (m &gt; n here)</text>
</g>
</svg>
"""),
("projection", "Projection of 𝐚 on 𝐛 (red): drop a perpendicular from the head of 𝐚 to the line of 𝐛. It is positive when θ is acute and negative when θ is obtuse.", """
<svg viewBox="0 0 560 264" role="img" aria-labelledby="t-proj" xmlns="http://www.w3.org/2000/svg">
<title id="t-proj">Projection of vector a on vector b for acute and obtuse angles</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="140" y="22" font-size="13.5" text-anchor="middle" fill="#1f2937" font-weight="700">θ acute: projection positive</text>
<text x="412" y="22" font-size="13.5" text-anchor="middle" fill="#1f2937" font-weight="700">θ obtuse: projection negative</text>
<line x1="26" y1="180" x2="262" y2="180" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/>
<line x1="40" y1="180" x2="236.1" y2="180" stroke="#15803d" stroke-width="2.6"/><path d="M246 180 L235 175.4 L235 184.6 Z" fill="#15803d"/>
<line x1="170" y1="62" x2="170" y2="180" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/>
<line x1="40" y1="180" x2="162.7" y2="68.7" stroke="#1d4ed8" stroke-width="2.6"/><path d="M170 62 L158.7 66 L165 72.8 Z" fill="#1d4ed8"/>
<line x1="40" y1="180" x2="170" y2="180" stroke="#b91c1c" stroke-width="5"/>
<path d="M160 180 L160 170 L170 170" fill="none" stroke="#374151" stroke-width="1.3"/>
<path d="M74 180 A34 34 0 0 0 65.2 157.1" fill="none" stroke="#b45309" stroke-width="1.5"/>
<text x="82" y="168" font-size="14" text-anchor="middle" fill="#b45309" font-weight="700">θ</text>
<text x="92" y="108" font-size="15" text-anchor="middle" fill="#1d4ed8" font-weight="700">a</text><path d="M87.5 94.2 H96.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#1d4ed8" stroke-width="1.3"/>
<text x="228" y="170" font-size="15" text-anchor="middle" fill="#15803d" font-weight="700">b</text><path d="M223.5 156.2 H232.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#15803d" stroke-width="1.3"/>
<text x="34" y="198" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">A</text>
<text x="176" y="56" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">B</text>
<text x="170" y="198" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">C</text>
<text x="105" y="216" font-size="12.5" text-anchor="middle" fill="#b91c1c" font-weight="700">projection AC = |𝐚| cos θ</text>
<line x1="300" y1="180" x2="545" y2="180" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/>
<line x1="410" y1="180" x2="520.1" y2="180" stroke="#15803d" stroke-width="2.6"/><path d="M530 180 L519 175.4 L519 184.6 Z" fill="#15803d"/>
<line x1="325" y1="62" x2="325" y2="180" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="5 4"/>
<line x1="410" y1="180" x2="330.8" y2="70" stroke="#1d4ed8" stroke-width="2.6"/><path d="M325 62 L327.7 73.6 L335.2 68.2 Z" fill="#1d4ed8"/>
<line x1="410" y1="180" x2="325" y2="180" stroke="#b91c1c" stroke-width="5"/>
<path d="M335 180 L335 170 L325 170" fill="none" stroke="#374151" stroke-width="1.3"/>
<path d="M440 180 A30 30 0 0 0 392.5 155.7" fill="none" stroke="#b45309" stroke-width="1.5"/>
<text x="432" y="148" font-size="14" text-anchor="middle" fill="#b45309" font-weight="700">θ</text>
<text x="384" y="110" font-size="15" text-anchor="middle" fill="#1d4ed8" font-weight="700">a</text><path d="M379.5 96.2 H388.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#1d4ed8" stroke-width="1.3"/>
<text x="508" y="170" font-size="15" text-anchor="middle" fill="#15803d" font-weight="700">b</text><path d="M503.5 156.2 H512.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#15803d" stroke-width="1.3"/>
<text x="412" y="198" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">A</text>
<text x="318" y="56" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">B</text>
<text x="325" y="198" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">C</text>
<text x="412" y="216" font-size="12.5" text-anchor="middle" fill="#b91c1c" font-weight="700">AC lies opposite to 𝐛, so cos θ &lt; 0</text>
<text x="280" y="250" font-size="13" text-anchor="middle" fill="#1f2937">In both cases: projection of 𝐚 on 𝐛 = (𝐚 · 𝐛)/|𝐛|</text>
</g>
</svg>
"""),
("cross-product", "The cross product 𝐚 × 𝐛: its direction is given by the right-hand rule and its magnitude is the area of the parallelogram with sides 𝐚 and 𝐛.", """
<svg viewBox="0 0 560 284" role="img" aria-labelledby="t-cross" xmlns="http://www.w3.org/2000/svg">
<title id="t-cross">Vector product: right-hand rule and area of a parallelogram</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="130" y="22" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">Direction: right-hand rule</text>
<text x="410" y="22" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">Magnitude: area</text>
<path d="M20 232 L70 150 L250 150 L200 232 Z" fill="#dbeafe" fill-opacity=".6" stroke="#93c5fd"/>
<line x1="105" y1="190" x2="178.4" y2="209.5" stroke="#1d4ed8" stroke-width="2.6"/><path d="M188 212 L178.6 204.7 L176.2 213.6 Z" fill="#1d4ed8"/>
<line x1="105" y1="190" x2="176.5" y2="168.8" stroke="#15803d" stroke-width="2.6"/><path d="M186 166 L174.1 164.7 L176.8 173.6 Z" fill="#15803d"/>
<line x1="105" y1="190" x2="105" y2="72.8" stroke="#b91c1c" stroke-width="3"/><path d="M105 62 L100 74 L110 74 Z" fill="#b91c1c"/>
<line x1="105" y1="190" x2="105" y2="139" stroke="#b45309" stroke-width="3"/><path d="M105 130 L100.8 140 L109.2 140 Z" fill="#b45309"/>
<path d="M139.8 199.2 A36 36 0 0 0 139.5 179.8" fill="none" stroke="#6b7280" stroke-width="1.5"/>
<text x="150" y="194" font-size="14" text-anchor="middle" fill="#6b7280" font-weight="700">θ</text>
<text x="196" y="224" font-size="15" text-anchor="middle" fill="#1d4ed8" font-weight="700">a</text><path d="M191.5 210.2 H200.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#1d4ed8" stroke-width="1.3"/>
<text x="200" y="172" font-size="15" text-anchor="middle" fill="#15803d" font-weight="700">b</text><path d="M195.5 158.2 H204.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#15803d" stroke-width="1.3"/>
<text x="132.2" y="66" font-size="15" text-anchor="middle" fill="#b91c1c" font-weight="700">a</text><path d="M127.8 52.2 H136.8 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#b91c1c" stroke-width="1.3"/><text x="143" y="66" font-size="15" text-anchor="middle" fill="#b91c1c" font-weight="700">×</text><text x="153.8" y="66" font-size="15" text-anchor="middle" fill="#b91c1c" font-weight="700">b</text><path d="M149.2 52.2 H158.2 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#b91c1c" stroke-width="1.3"/>
<text x="90" y="142" font-size="15" text-anchor="middle" fill="#b45309" font-weight="700">n</text>
<path d="M85.5 130 L90 126 L94.5 130" fill="none" stroke="#b45309" stroke-width="1.4"/>
<text x="97" y="204" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">O</text>
<text x="130" y="256" font-size="12" text-anchor="middle" fill="#1f2937">curl fingers from 𝐚 to 𝐛:</text>
<text x="130" y="272" font-size="12" text-anchor="middle" fill="#1f2937">the thumb gives 𝐚 × 𝐛, ⊥ to both</text>
<path d="M305 200 L450 200 L507 92 L362 92 Z" fill="#b91c1c" fill-opacity="0.1"/>
<line x1="450" y1="200" x2="507" y2="92" stroke="#94a3b8" stroke-width="1.6"/>
<line x1="362" y1="92" x2="507" y2="92" stroke="#94a3b8" stroke-width="1.6"/>
<line x1="362" y1="92" x2="362" y2="200" stroke="#b91c1c" stroke-width="1.8" stroke-dasharray="5 4"/>
<path d="M372 200 L372 190 L362 190" fill="none" stroke="#374151" stroke-width="1.3"/>
<line x1="305" y1="200" x2="440.1" y2="200" stroke="#1d4ed8" stroke-width="2.6"/><path d="M450 200 L439 195.4 L439 204.6 Z" fill="#1d4ed8"/>
<line x1="305" y1="200" x2="357.4" y2="100.8" stroke="#15803d" stroke-width="2.6"/><path d="M362 92 L352.8 99.6 L361 103.9 Z" fill="#15803d"/>
<path d="M333 200 A28 28 0 0 0 318.1 175.2" fill="none" stroke="#b45309" stroke-width="1.5"/>
<text x="341" y="188" font-size="14" text-anchor="middle" fill="#b45309" font-weight="700">θ</text>
<text x="400" y="221" font-size="15" text-anchor="middle" fill="#1d4ed8" font-weight="700">a</text><path d="M395.5 207.2 H404.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#1d4ed8" stroke-width="1.3"/>
<text x="320" y="140" font-size="15" text-anchor="middle" fill="#15803d" font-weight="700">b</text><path d="M315.5 126.2 H324.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#15803d" stroke-width="1.3"/>
<text x="370" y="150" font-size="12.5" text-anchor="start" fill="#b91c1c" font-weight="700">h = |𝐛| sin θ</text>
<text x="297" y="216" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">A</text>
<text x="458" y="216" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">B</text>
<text x="516" y="90" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">C</text>
<text x="354" y="84" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">D</text>
<text x="410" y="256" font-size="12" text-anchor="middle" fill="#1f2937">area ABCD = |𝐚| · h = |𝐚 × 𝐛|</text>
<text x="410" y="272" font-size="12" text-anchor="middle" fill="#1f2937">area of triangle ABD = ½ |𝐚 × 𝐛|</text>
</g>
</svg>
"""),
],
"formulas": [
("Magnitude", "|𝐚| = √(a₁² + a₂² + a₃²)", "|2î + 3ĵ + 6k̂| = 7"),
("Unit vector", "â = 𝐚/|𝐚|", "(2î + 3ĵ + 6k̂)/7"),
("Direction cosines", "l = a₁/|𝐚|, m = a₂/|𝐚|, n = a₃/|𝐚|; l² + m² + n² = 1", "î + ĵ + √2k̂: ½, ½, 1/√2"),
("Vector joining two points", "𝐏𝐐 = 𝐎𝐐 − 𝐎𝐏", "P(1, 2, 3), Q(4, 2, 1): 3î − 2k̂"),
("Section formula (internal)", "𝐫 = (m𝐛 + n𝐚)/(m + n)", "mid-point: (𝐚 + 𝐛)/2"),
("Section formula (external)", "𝐫 = (m𝐛 − n𝐚)/(m − n), m ≠ n", "ratio 2 : 1 → 2𝐛 − 𝐚"),
("Dot product", "𝐚·𝐛 = |𝐚||𝐛| cos θ = a₁b₁ + a₂b₂ + a₃b₃", "(î + 2ĵ)·(3î − ĵ) = 1"),
("Angle between vectors", "cos θ = (𝐚·𝐛)/(|𝐚||𝐛|)", "î and î + ĵ: cos θ = 1/√2, θ = 45°"),
("Perpendicular / parallel (non-zero vectors)", "⊥: 𝐚·𝐛 = 0;  ∥: 𝐛 = λ𝐚, i.e. 𝐚 × 𝐛 = 𝟎", "2î + ĵ ⊥ î − 2ĵ"),
("Projection of 𝐚 on 𝐛", "(𝐚·𝐛)/|𝐛|", "î + 2ĵ + 2k̂ on 3î + 4k̂: 11/5"),
("Cross product", "𝐚 × 𝐛 = |𝐚||𝐛| sin θ n̂", "î × ĵ = k̂, ĵ × î = −k̂"),
("Unit vector ⊥ to both", "±(𝐚 × 𝐛)/|𝐚 × 𝐛|", "for î + ĵ and î − ĵ: ±k̂"),
("Area of a parallelogram", "|𝐚 × 𝐛| (sides);  ½|𝐝₁ × 𝐝₂| (diagonals)", "sides 2î, 3ĵ: area 6"),
("Area of triangle ABC", "½|𝐀𝐁 × 𝐀𝐂|", "𝐀𝐁 = 2î, 𝐀𝐂 = 3ĵ: area 3"),
("Linking identity", "|𝐚 × 𝐛|² + (𝐚·𝐛)² = |𝐚|²|𝐛|²", "|𝐚| = 2, 𝐚·𝐛 = 6, |𝐚 × 𝐛| = 8 → |𝐛| = 5"),
],
"worked": [
("Write a vector of magnitude 14 units in the direction of 2î + 3ĵ + 6k̂. (1 mark)", """
<ol>
<li>Let 𝐚 = 2î + 3ĵ + 6k̂. Then |𝐚| = √(4 + 9 + 36) = √49 = 7, so â = (2î + 3ĵ + 6k̂)/7.</li>
<li>Required vector = 14â = 2(2î + 3ĵ + 6k̂).</li>
</ol>
<p class="ans"><b>4î + 6ĵ + 12k̂</b>. Check: √(16 + 36 + 144) = √196 = 14.</p>
"""),
("If 𝐚 · 𝐛 = 3√3 and 𝐚 × 𝐛 = 2î − ĵ + 2k̂, find the angle between 𝐚 and 𝐛. (2 marks)", """
<ol>
<li>|𝐚 × 𝐛| = √(4 + 1 + 4) = 3, so |𝐚||𝐛| sin θ = 3.</li>
<li>𝐚 · 𝐛 = |𝐚||𝐛| cos θ = 3√3.</li>
<li>Dividing, tan θ = 3/(3√3) = 1/√3. Since cos θ &gt; 0, θ is acute.</li>
</ol>
<p class="ans">θ = <b>30° (π/6)</b>.</p>
"""),
("The projection of 𝐚 = λî + 3ĵ + 4k̂ on 𝐛 = 2î − ĵ + 2k̂ is 5 units. Find λ. (2 marks)", """
<ol>
<li>𝐚 · 𝐛 = 2λ − 3 + 8 = 2λ + 5.</li>
<li>|𝐛| = √(4 + 1 + 4) = 3.</li>
<li>Projection of 𝐚 on 𝐛 = (𝐚 · 𝐛)/|𝐛|, so (2λ + 5)/3 = 5, i.e. 2λ = 10.</li>
</ol>
<p class="ans"><b>λ = 5</b>.</p>
"""),
("If 𝐚 + 𝐛 + 𝐜 = 𝟎 and |𝐚| = 3, |𝐛| = 5, |𝐜| = 7, find the angle between 𝐚 and 𝐛. (3 marks)", """
<ol>
<li>The angle is between 𝐚 and 𝐛, so keep them together: 𝐚 + 𝐛 = −𝐜.</li>
<li>Take the dot product of each side with itself: |𝐚|² + 2 𝐚·𝐛 + |𝐛|² = |𝐜|².</li>
<li>9 + 2 𝐚·𝐛 + 25 = 49, so 𝐚 · 𝐛 = 15/2.</li>
<li>cos θ = (𝐚 · 𝐛)/(|𝐚||𝐛|) = (15/2)/15 = ½.</li>
</ol>
<p class="ans">θ = <b>60° (π/3)</b>.</p>
"""),
("Using vectors, show that A(1, 2, 3), B(5, 0, 7) and C(11, −3, 13) are collinear, and find the ratio in which B divides AC. (3 marks)", """
<ol>
<li>𝐀𝐁 = (5 − 1)î + (0 − 2)ĵ + (7 − 3)k̂ = 4î − 2ĵ + 4k̂ = 2(2î − ĵ + 2k̂).</li>
<li>𝐁𝐂 = (11 − 5)î + (−3 − 0)ĵ + (13 − 7)k̂ = 6î − 3ĵ + 6k̂ = 3(2î − ĵ + 2k̂).</li>
<li>So 𝐀𝐁 = (2/3) 𝐁𝐂. The vectors are parallel and have the point B in common, hence A, B, C are collinear.</li>
<li>|𝐀𝐁| : |𝐁𝐂| = 2 : 3, and both vectors have the same direction, so B lies between A and C.</li>
</ol>
<p class="ans">A, B, C are collinear and B divides AC <b>internally in the ratio 2 : 3</b>.</p>
"""),
("Find the area of the triangle with vertices A(1, 0, 1), B(2, 2, 3) and C(4, 3, 1). (3 marks)", """
<ol>
<li>𝐀𝐁 = î + 2ĵ + 2k̂ and 𝐀𝐂 = 3î + 3ĵ + 0k̂ (both from A).</li>
<li>𝐀𝐁 × 𝐀𝐂 = (2·0 − 2·3)î − (1·0 − 2·3)ĵ + (1·3 − 2·3)k̂ = −6î + 6ĵ − 3k̂.</li>
<li>Check: 𝐀𝐁 · (−6î + 6ĵ − 3k̂) = −6 + 12 − 6 = 0 and 𝐀𝐂 · (−6î + 6ĵ − 3k̂) = −18 + 18 = 0.</li>
<li>|𝐀𝐁 × 𝐀𝐂| = √(36 + 36 + 9) = √81 = 9.</li>
</ol>
<p class="ans">Area = ½ × 9 = <b>9/2 square units</b>.</p>
"""),
("Let 𝐚 = î + 2ĵ − 2k̂ and 𝐛 = 4î + 3ĵ − 4k̂. Write 𝐛 as 𝐛₁ + 𝐛₂, where 𝐛₁ is parallel to 𝐚 and 𝐛₂ is perpendicular to 𝐚. (3 marks)", """
<ol>
<li>Since 𝐛₁ ∥ 𝐚, let 𝐛₁ = λ𝐚 = λî + 2λĵ − 2λk̂.</li>
<li>Then 𝐛₂ = 𝐛 − 𝐛₁ = (4 − λ)î + (3 − 2λ)ĵ + (−4 + 2λ)k̂.</li>
<li>𝐛₂ ⊥ 𝐚, so 𝐛₂ · 𝐚 = 0: (4 − λ) + 2(3 − 2λ) − 2(−4 + 2λ) = 0.</li>
<li>18 − 9λ = 0, so λ = 2.</li>
</ol>
<p class="ans">𝐛₁ = <b>2î + 4ĵ − 4k̂</b> and 𝐛₂ = <b>2î − ĵ</b>. Check: the sum is 4î + 3ĵ − 4k̂, and 𝐛₂ · 𝐚 = 2 − 2 = 0.</p>
"""),
("Let 𝐚 = 2î + ĵ − k̂, 𝐛 = î − ĵ + 2k̂ and 𝐜 = 3î + ĵ − 2k̂. (a) Find a vector 𝐝 which is perpendicular to both 𝐚 and 𝐛 and satisfies 𝐜 · 𝐝 = 12. (b) Find the area of the parallelogram with adjacent sides 𝐚 and 𝐛. (5 marks)", """
<ol>
<li><b>(a)</b> A vector perpendicular to both 𝐚 and 𝐛 is parallel to 𝐚 × 𝐛, so let 𝐝 = λ(𝐚 × 𝐛).</li>
<li>𝐚 × 𝐛 = (1·2 − (−1)(−1))î − (2·2 − (−1)·1)ĵ + (2(−1) − 1·1)k̂ = î − 5ĵ − 3k̂.</li>
<li>So 𝐝 = λ(î − 5ĵ − 3k̂), and 𝐜 · 𝐝 = λ(3 − 5 + 6) = 4λ.</li>
<li>4λ = 12 gives λ = 3, so 𝐝 = 3î − 15ĵ − 9k̂.</li>
<li>Check: 𝐝 · 𝐚 = 6 − 15 + 9 = 0; 𝐝 · 𝐛 = 3 + 15 − 18 = 0; 𝐝 · 𝐜 = 9 − 15 + 18 = 12.</li>
<li><b>(b)</b> Area = |𝐚 × 𝐛| = √(1 + 25 + 9) = √35.</li>
</ol>
<p class="ans">(a) <b>𝐝 = 3î − 15ĵ − 9k̂</b>; (b) area = <b>√35 square units</b>.</p>
"""),
],
"mistakes": [
("Subtracting the wrong way", "𝐀𝐁 = 𝐎𝐀 − 𝐎𝐁", "Terminal minus initial: 𝐀𝐁 = 𝐎𝐁 − 𝐎𝐀."),
("Dividing by the wrong magnitude", "Projection of 𝐚 on 𝐛 = (𝐚·𝐛)/|𝐚|", "Divide by the vector on which you project: (𝐚·𝐛)/|𝐛|."),
("Losing the minus sign before ĵ", "𝐚 × 𝐛 = (a₂b₃ − a₃b₂)î + (a₁b₃ − a₃b₁)ĵ + (a₁b₂ − a₂b₁)k̂", "The middle term is −(a₁b₃ − a₃b₁)ĵ. Check that the answer gives 0 when dotted with 𝐚 and 𝐛."),
("Treating the cross product as commutative", "𝐚 × 𝐛 = 𝐛 × 𝐚", "𝐛 × 𝐚 = −(𝐚 × 𝐛). Keep the order given in the question."),
("Adding magnitudes", "|𝐚 + 𝐛| = |𝐚| + |𝐛|", "Square first: |𝐚 + 𝐛|² = |𝐚|² + 2𝐚·𝐛 + |𝐛|². The magnitudes add only when the vectors have the same direction (or one is 𝟎)."),
("Cancelling a vector", "𝐚·𝐛 = 𝐚·𝐜, so 𝐛 = 𝐜", "It only gives 𝐚·(𝐛 − 𝐜) = 0: either 𝐛 = 𝐜, or 𝐚 ⊥ (𝐛 − 𝐜), or 𝐚 = 𝟎."),
("Leaving out half the collinearity argument", "𝐀𝐁 = 2𝐁𝐂, so they are parallel. (stops here)", "Add: “B is a common point, hence A, B, C are collinear.”"),
],
"revision": [
"Scalar: magnitude only. Vector: magnitude and direction; |𝐚| ≥ 0 always.",
"|xî + yĵ + zk̂| = √(x² + y² + z²); unit vector â = 𝐚/|𝐚|.",
"Direction cosines: x/r, y/r, z/r, with l² + m² + n² = 1. Direction ratios are any numbers proportional to them.",
"𝐀𝐁 = position vector of B − position vector of A.",
"Triangle law: 𝐀𝐁 + 𝐁𝐂 = 𝐀𝐂; sides taken in order add to 𝟎.",
"From a common point, 𝐚 + 𝐛 is one diagonal of the parallelogram and 𝐚 − 𝐛 is the other.",
"Internal division in the ratio m : n: (m𝐛 + n𝐚)/(m + n); external: (m𝐛 − n𝐚)/(m − n); mid-point: (𝐚 + 𝐛)/2.",
"Collinear points: 𝐀𝐁 = λ𝐁𝐂 and B is common.",
"𝐚·𝐛 = |𝐚||𝐛| cos θ = a₁b₁ + a₂b₂ + a₃b₃, a number; 𝐚·𝐚 = |𝐚|².",
"Non-zero vectors: 𝐚·𝐛 = 0 ⇔ perpendicular; 𝐚 × 𝐛 = 𝟎 ⇔ parallel.",
"|𝐚 + 𝐛|² = |𝐚|² + 2𝐚·𝐛 + |𝐛|²; |𝐚 + 𝐛| = |𝐚 − 𝐛| ⇔ 𝐚·𝐛 = 0.",
"Projection of 𝐚 on 𝐛 = (𝐚·𝐛)/|𝐛|; it is negative when the angle is obtuse.",
"|𝐚 × 𝐛| = |𝐚||𝐛| sin θ; direction by the right-hand rule; 𝐛 × 𝐚 = −(𝐚 × 𝐛).",
"î × ĵ = k̂, ĵ × k̂ = î, k̂ × î = ĵ; reversing the order gives a minus sign.",
"Area: parallelogram |𝐚 × 𝐛| (or ½|𝐝₁ × 𝐝₂| from diagonals); triangle ½|𝐚 × 𝐛|.",
"|𝐚 × 𝐛|² + (𝐚·𝐛)² = |𝐚|²|𝐛|². Use the dot product to find angles.",
],
"practice": [
("cbse-class-12-maths-mock-papers.html", "Class 12 Maths mock papers"),
("virtual-labs/mathematics/18-vector-coordinate-transformation-lab.html", "Vector & Coordinate Transformation virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
