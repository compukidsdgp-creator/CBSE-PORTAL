"""Class 12 Mathematics — Chapter 11: Three Dimensional Geometry (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "three-dimensional-geometry",
"class": "12", "subject": "Mathematics", "subject_slug": "maths", "number": 11,
"title": "Three Dimensional Geometry",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit IV · Vectors and Three-dimensional Geometry",
"description": "CBSE Class 12 Maths Chapter 11 notes: direction cosines and ratios of a line, vector and Cartesian equations, angle between two lines, skew lines and shortest distance — with diagrams, solved board questions and common mistakes.",
"glance": """
<p>This chapter uses vectors to study <b>straight lines in space</b>. A line is fixed by one point on it and its direction, so every problem begins by reading off a point 𝐚 and a direction vector 𝐛. You then find angles with the dot product and distances with the cross product. Unit IV (with Vector Algebra) carries <b>14 marks</b>, and the CBSE 2026–27 sample paper tests lines in 2-mark, 3-mark and case-study questions.</p>
<ul>
  <li>Find direction cosines from direction ratios, from two points, or from angles.</li>
  <li>Change the equation of a line between vector and Cartesian form.</li>
  <li>Find the angle between two lines, or an unknown that makes them ∥ or ⊥.</li>
  <li>Find the foot of the perpendicular from a point to a line, and the image of the point.</li>
  <li>Find the shortest distance between two skew lines or two parallel lines.</li>
</ul>
""",
"concepts": [
("Direction angles and direction cosines of a line", """
<p><b>Notation.</b> As in the last chapter, vectors are printed in bold (𝐚, 𝐛, 𝐀𝐁) and carry an arrow in the figures. In your answer book, <b>draw the arrow</b>.</p>
<p>Let a directed line L′ through the origin make angles α, β, γ with the positive X, Y and Z axes (Fig. 1). These are its <b>direction angles</b>, and their cosines are its <b>direction cosines</b> (DCs):</p>
<p class="eq">l = cos α, &nbsp; m = cos β, &nbsp; n = cos γ</p>
<p>If the given line L does not pass through the origin, draw the parallel line L′ through O. Parallel lines have the same direction, so they have the same direction cosines.</p>
<p><b>Two sets for one line.</b> A line can be directed in two opposite ways. Reversing the direction changes α, β, γ to their supplements π − α, π − β, π − γ, so all three cosines change sign. An undirected line therefore has two sets of DCs: l, m, n and −l, −m, −n. To get one set, we choose a direction along the line.</p>
<p><b>DCs of the axes.</b> The X-axis makes 0°, 90°, 90° with the axes, so its DCs are 1, 0, 0. The Y-axis has 0, 1, 0 and the Z-axis 0, 0, 1.</p>
"""),
("The relation l² + m² + n² = 1", """
<p>Take a point P(x, y, z) on L′ with OP = r. Dropping perpendiculars to the axes gives x = lr, y = mr and z = nr. But x² + y² + z² = r², so (l² + m² + n²)r² = r², and hence</p>
<p class="eq">l² + m² + n² = 1, &nbsp; i.e. &nbsp; cos²α + cos²β + cos²γ = 1</p>
<p>So the three direction angles cannot be chosen freely: two of them fix cos²γ, and the third angle then has at most two values.</p>
<p><b>Example.</b> A line makes 60° with the X-axis and 45° with the Y-axis. Then cos²γ = 1 − 1/4 − 1/2 = 1/4, so cos γ = ±½ and γ = <b>60° or 120°</b>. Give both, unless the question says γ is acute.</p>
"""),
("Direction ratios", """
<p>Any three numbers a, b, c proportional to the direction cosines are <b>direction ratios</b> (DRs) of the line: a = λl, b = λm, c = λn for some non-zero λ. Put l = a/λ, m = b/λ, n = c/λ in l² + m² + n² = 1. This gives λ = ±√(a² + b² + c²), and so</p>
<p class="eq">l = ± a/√(a² + b² + c²), &nbsp; m = ± b/√(a² + b² + c²), &nbsp; n = ± c/√(a² + b² + c²)</p>
<p>Take the <b>same sign</b> in all three. A line has infinitely many sets of DRs, all proportional to each other: 1, 2, −2 and −3, −6, 6 describe the same direction.</p>
<p><b>Example.</b> DRs 6, −2, 3: √(36 + 4 + 9) = 7, so the DCs are 6/7, −2/7, 3/7 (or all three signs reversed).</p>
"""),
("Line through two points, and collinear points", """
<p>For P(x₁, y₁, z₁) and Q(x₂, y₂, z₂), the vector 𝐏𝐐 lies along the line. Its components are therefore direction ratios of PQ, and dividing by the length PQ gives the direction cosines:</p>
<p class="eq">DRs: x₂ − x₁, y₂ − y₁, z₂ − z₁</p>
<p class="eq">DCs: (x₂ − x₁)/PQ, (y₂ − y₁)/PQ, (z₂ − z₁)/PQ, &nbsp; PQ = √((x₂ − x₁)² + (y₂ − y₁)² + (z₂ − z₁)²)</p>
<p><b>Example.</b> P(−1, 2, 4), Q(1, 5, −2): the DRs are 2, 3, −6 and PQ = 7, so the DCs are 2/7, 3/7, −6/7.</p>
<p><b>Collinearity.</b> Points A, B, C are collinear if the DRs of AB and BC are proportional. For A(1, 4, −2), B(3, 1, 2), C(7, −5, 10), AB has DRs 2, −3, 4 and BC has 4, −6, 8. They are proportional, so AB ∥ BC. <b>Since B is common to both</b>, A, B, C lie on one line.</p>
"""),
("Equation of a line through a point, parallel to a vector", """
<p>Let the line l pass through A (position vector 𝐚) and be parallel to 𝐛 (Fig. 2). If P, with position vector 𝐫, is any point of l, then 𝐀𝐏 is parallel to 𝐛, so 𝐀𝐏 = λ𝐛 for some real λ. But 𝐀𝐏 = 𝐫 − 𝐚, so</p>
<p class="eq">𝐫 = 𝐚 + λ𝐛 &nbsp; (vector equation)</p>
<p>Each value of the <b>parameter</b> λ gives one point of the line; λ = 0 gives A itself. Now let A be (x₁, y₁, z₁) and 𝐛 = aî + bĵ + ck̂. Comparing the coefficients of î, ĵ, k̂ gives the <b>parametric equations</b> x = x₁ + λa, y = y₁ + λb, z = z₁ + λc. Eliminating λ gives</p>
<p class="eq">(x − x₁)/a = (y − y₁)/b = (z − z₁)/c &nbsp; (Cartesian equation)</p>
<p>The denominators are the <b>direction ratios</b>. If direction cosines are used, the equation is (x − x₁)/l = (y − y₁)/m = (z − z₁)/n.</p>
<p><b>Example.</b> The line through (4, −1, 3) parallel to 2î + 5ĵ − k̂ is 𝐫 = 4î − ĵ + 3k̂ + λ(2î + 5ĵ − k̂), or (x − 4)/2 = (y + 1)/5 = (z − 3)/(−1).</p>
<p><b>Through two points.</b> If A and B (position vectors 𝐚 and 𝐛) are given, the direction is 𝐀𝐁 = 𝐛 − 𝐚, so the line is 𝐫 = 𝐚 + λ(𝐛 − 𝐚). You may use either point as the starting point. Answers that look different can describe the same line, because the point and the length of the direction vector are not unique.</p>
"""),
("Reading a Cartesian equation correctly", """
<p>Before reading the point or the DRs, put the equation in <b>standard form</b>: each of x, y, z must have coefficient <b>+1</b>.</p>
<p class="eq">(3 − x)/2 = (2y − 1)/4 = z/5 &nbsp; ⇒ &nbsp; (x − 3)/(−2) = (y − ½)/2 = (z − 0)/5</p>
<p>So the line passes through (3, ½, 0) with DRs −2, 2, 5, not 2, 4, 5.</p>
<p><b>Zero direction ratio.</b> In (x − 1)/2 = (y + 3)/0 = (z − 4)/5, the 0 is not a division. It means that y does not change along the line: y = −3 always, and the line is perpendicular to the Y-axis.</p>
<p><b>General point.</b> Put each ratio equal to λ. For the first line, x = 3 − 2λ, y = ½ + 2λ, z = 5λ. This step starts most 3- and 5-mark solutions.</p>
"""),
("Angle between two lines", """
<p>The angle between two lines is the angle between the parallels to them through one point (Fig. 3), so it depends only on the directions. This is why we can speak of the angle even when the lines never meet. Two lines make angles θ and 180° − θ; by convention we give the <b>acute</b> one, using the modulus:</p>
<p class="eq">cos θ = |𝐛₁ · 𝐛₂| / (|𝐛₁||𝐛₂|)</p>
<p class="eq">cos θ = |a₁a₂ + b₁b₂ + c₁c₂| / (√(a₁² + b₁² + c₁²) √(a₂² + b₂² + c₂²))</p>
<p>With direction cosines the denominators are 1, so cos θ = |l₁l₂ + m₁m₂ + n₁n₂|, and sin θ = √((l₁m₂ − l₂m₁)² + (m₁n₂ − m₂n₁)² + (n₁l₂ − n₂l₁)²).</p>
<ul>
  <li><b>Perpendicular:</b> 𝐛₁ · 𝐛₂ = 0, i.e. a₁a₂ + b₁b₂ + c₁c₂ = 0.</li>
  <li><b>Parallel:</b> 𝐛₁ = k𝐛₂, i.e. a₁/a₂ = b₁/b₂ = c₁/c₂.</li>
</ul>
<p><b>Example.</b> For directions î + 2ĵ + 2k̂ and −4î − 3k̂, the dot product is −4 − 6 = −10 and the magnitudes are 3 and 5. So cos θ = |−10|/15 = 2/3 and θ = <b>cos⁻¹(2/3)</b>.</p>
"""),
("A line perpendicular to two given lines", """
<p>If a line is perpendicular to two lines with directions 𝐛₁ and 𝐛₂, its direction is <b>𝐛₁ × 𝐛₂</b>, because the cross product is perpendicular to both. For the line through (1, 1, 1) perpendicular to lines with directions î + 2ĵ + 3k̂ and 2î + ĵ − k̂:</p>
<p class="eq">𝐛₁ × 𝐛₂ = −5î + 7ĵ − 3k̂, &nbsp; so &nbsp; (x − 1)/(−5) = (y − 1)/7 = (z − 1)/(−3)</p>
<p>You can also let the DRs be a, b, c and solve a + 2b + 3c = 0 and 2a + b − c = 0; the DRs you get are proportional to the same −5, 7, −3.</p>
"""),
("Foot of the perpendicular and image of a point", """
<p>To find the foot F of the perpendicular from P to a line (Fig. 5, right):</p>
<ol>
  <li>Write the general point F of the line in terms of λ.</li>
  <li>Write the DRs of PF (coordinates of F minus those of P).</li>
  <li>PF ⊥ the line, so the dot product of these DRs with the DRs of the line is 0. Solve for λ.</li>
  <li>Put λ back to get F. The <b>perpendicular distance</b> of P from the line is PF.</li>
</ol>
<p>The <b>image</b> P′ of P in the line lies on PF produced with PF = FP′, so F is the mid-point of PP′:</p>
<p class="eq">P′ = 2F − P &nbsp; (coordinate by coordinate)</p>
<p>The same general point finds points at a given distance k from a point of the line: write the distance in terms of λ, put it equal to k, and expect <b>two</b> answers.</p>
"""),
("Intersecting, parallel and skew lines", """
<p>Two different lines in space may be:</p>
<ul>
  <li><b>Intersecting:</b> they meet in one point, so the shortest distance is 0.</li>
  <li><b>Parallel:</b> they lie in one plane and never meet; the distance between them is the same everywhere.</li>
  <li><b>Skew:</b> they neither intersect nor are parallel. Skew lines are <b>not coplanar</b>: no single plane contains both.</li>
</ul>
<p>In the cuboid of Fig. 4, the edges AB and CG are skew. Edge BC meets both at right angles, so BC is the shortest distance between them. In a room, an edge of the floor and a vertical edge on the opposite wall that does not meet it give the same picture.</p>
<p><b>Testing for intersection.</b> Write the general points of the two lines with <b>different</b> parameters λ and μ and equate coordinates. Solve two of the three equations and test the third. If it is satisfied, the lines intersect; if not, they do not. Non-parallel lines that do not intersect are skew.</p>
"""),
("Shortest distance between two skew lines", """
<p>For skew lines 𝐫 = 𝐚₁ + λ𝐛₁ and 𝐫 = 𝐚₂ + μ𝐛₂, the shortest segment PQ is <b>perpendicular to both lines</b> (Fig. 4). Its direction is therefore that of 𝐛₁ × 𝐛₂, with unit vector n̂ = (𝐛₁ × 𝐛₂)/|𝐛₁ × 𝐛₂|. Let S and T be the points 𝐚₁ and 𝐚₂ on the lines, so 𝐒𝐓 = 𝐚₂ − 𝐚₁. PQ is the projection of 𝐒𝐓 on the direction n̂, so d = |𝐒𝐓 · n̂|:</p>
<p class="eq">d = |(𝐛₁ × 𝐛₂) · (𝐚₂ − 𝐚₁)| / |𝐛₁ × 𝐛₂|</p>
<p>The modulus is needed because a distance cannot be negative. For lines in Cartesian form, read (x₁, y₁, z₁), (x₂, y₂, z₂) and the two sets of DRs. Then use the same formula; its numerator is the modulus of the determinant with rows x₂ − x₁, y₂ − y₁, z₂ − z₁; a₁, b₁, c₁; a₂, b₂, c₂.</p>
<p><b>What d = 0 means.</b> If 𝐛₁ × 𝐛₂ ≠ 𝟎 and the numerator is 0, the lines <b>intersect</b>. If it is not 0, they are <b>skew</b>. This answers “show that the lines are skew” quickly.</p>
"""),
("Distance between two parallel lines", """
<p>If the lines are parallel, 𝐛₁ × 𝐛₂ = 𝟎 and the formula above becomes 0/0, so it cannot be used. Write both lines with the <b>same</b> vector 𝐛: 𝐫 = 𝐚₁ + λ𝐛 and 𝐫 = 𝐚₂ + μ𝐛. In Fig. 5 (left), TM is the perpendicular from T to the first line, so d = ST sin θ, where θ is the angle between 𝐒𝐓 and 𝐛. Since |𝐛 × 𝐒𝐓| = |𝐛| ST sin θ,</p>
<p class="eq">d = |𝐛 × (𝐚₂ − 𝐚₁)| / |𝐛|</p>
<p>If the direction vectors look different, first show that one is a multiple of the other. Taking S as any point of a line and T as a given point, the same formula gives the distance of a point from a line, a useful check on PF.</p>
<p><b>Order of work in every distance question:</b> compare 𝐛₁ and 𝐛₂ first. Proportional → parallel formula. Not proportional → cross-product formula for skew lines.</p>
<p><i>Syllabus note:</i> the 2026–27 syllabus for this chapter covers lines only. Equations of planes are not listed.</p>
"""),
],
"diagrams": [
("direction-angles", "The given line L and the parallel line L′ through the origin make the same angles α, β, γ with the axes.", """
<svg viewBox="0 0 560 360" role="img" aria-labelledby="t-da" xmlns="http://www.w3.org/2000/svg">
<title id="t-da">Direction angles of a line, shown on the parallel line through the origin</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<line x1="190" y1="245" x2="83" y2="326.5" stroke="#374151" stroke-width="1.5"/><path d="M76.6 331.4 L81.5 322.9 L86 329 Z" fill="#374151"/>
<line x1="190" y1="245" x2="491.9" y2="245" stroke="#374151" stroke-width="1.5"/><path d="M500 245 L491 248.8 L491 241.2 Z" fill="#374151"/>
<line x1="190" y1="245" x2="190" y2="38.1" stroke="#374151" stroke-width="1.5"/><path d="M190 30 L193.8 39 L186.2 39 Z" fill="#374151"/>
<text x="66" y="342" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">X</text>
<text x="513" y="250" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">Y</text>
<text x="190" y="20" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">Z</text>
<line x1="234.4" y1="194.6" x2="313.4" y2="104.7" stroke="#1d4ed8" stroke-width="2.4"/><path d="M318.8 98.7 L315.7 107.9 L310 102.9 Z" fill="#1d4ed8"/><line x1="234.4" y1="194.6" x2="155.3" y2="284.4" stroke="#1d4ed8" stroke-width="2.4"/><path d="M149.9 290.5 L153 281.3 L158.7 286.3 Z" fill="#1d4ed8"/>
<line x1="408.7" y1="134.7" x2="478.7" y2="55.2" stroke="#15803d" stroke-width="2.4"/><path d="M484 49.1 L480.9 58.3 L475.2 53.3 Z" fill="#15803d"/><line x1="408.7" y1="134.7" x2="338.6" y2="214.3" stroke="#15803d" stroke-width="2.4"/><path d="M333.3 220.4 L336.4 211.1 L342.1 216.1 Z" fill="#15803d"/>
<circle cx="285.4" cy="136.6" r="3.6" fill="#1d4ed8"/>
<circle cx="190" cy="245" r="3.6" fill="#1f2937"/>
<path d="M166.1 263.2 L163.2 258.5 L161.2 253.4 L160.1 248 L160.1 242.5 L161.1 237 L163 231.9 L165.9 227.2 L169.5 223.1 L173.9 219.7 L178.8 217.2 L184.1 215.6 L189.6 215 L195.1 215.4 L200.4 216.9 L205.4 219.2 L209.8 222.5" fill="none" stroke="#b45309" stroke-width="1.6"/>
<path d="M260 245 L259 243.2 L257.9 241.5 L256.7 239.7 L255.3 238 L253.7 236.3 L252.1 234.5 L250.3 232.9 L248.3 231.2 L246.3 229.6 L244.1 228 L241.8 226.4 L239.4 224.9 L236.9 223.4 L234.3 222 L231.6 220.6 L228.8 219.3 L225.9 218 L222.9 216.8 L219.9 215.6 L216.8 214.5" fill="none" stroke="#0f766e" stroke-width="1.8"/>
<path d="M190 193 L191.2 193.6 L192.3 194.2 L193.5 195 L194.6 195.9 L195.7 196.9 L196.8 198 L197.9 199.2 L199 200.4 L200.1 201.8 L201.1 203.3 L202.2 204.9 L203.2 206.5 L204.1 208.3 L205.1 210.1 L206 211.9 L206.8 213.9 L207.7 215.9 L208.5 218 L209.2 220.1 L209.9 222.3" fill="none" stroke="#b91c1c" stroke-width="1.8"/>
<text x="156" y="226" font-size="16" text-anchor="middle" fill="#b45309" font-weight="700">α</text>
<text x="264" y="224" font-size="16" text-anchor="middle" fill="#0f766e" font-weight="700">β</text>
<text x="207" y="182" font-size="16" text-anchor="middle" fill="#b91c1c" font-weight="700">γ</text>
<text x="276.4" y="128.6" font-size="14" text-anchor="middle" fill="#1d4ed8" font-weight="700">P</text>
<text x="330.8" y="102.7" font-size="15" text-anchor="middle" fill="#1d4ed8" font-weight="700" font-style="italic">L′</text><text x="333.8" y="106.7" font-size="10.5" text-anchor="start" fill="#1d4ed8" font-weight="700"></text>
<text x="497" y="53.1" font-size="15" text-anchor="middle" fill="#15803d" font-weight="700" font-style="italic">L</text><text x="500" y="57.1" font-size="10.5" text-anchor="start" fill="#15803d" font-weight="700"></text>
<text x="192" y="266" font-size="13" text-anchor="start" fill="#1f2937" font-weight="700">O</text>
<text x="250" y="312" font-size="12" text-anchor="start" fill="#1f2937">L is the given line; L′ is the parallel line through O.</text>
<text x="250" y="330" font-size="12" text-anchor="start" fill="#1f2937">Both have the same direction angles α, β, γ.</text>
</g>
</svg>
"""),
("line-equation", "Line through A (position vector 𝐚) parallel to 𝐛. Any point P on it has position vector 𝐫 = 𝐚 + λ𝐛.", """
<svg viewBox="0 0 540 292" role="img" aria-labelledby="t-le" xmlns="http://www.w3.org/2000/svg">
<title id="t-le">Line through a given point A parallel to a given vector b</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<line x1="278.9" y1="93.4" x2="444.8" y2="47.4" stroke="#374151" stroke-width="2.2"/><path d="M452.6 45.2 L444.9 51.2 L442.9 44 Z" fill="#374151"/><line x1="278.9" y1="93.4" x2="113" y2="139.4" stroke="#374151" stroke-width="2.2"/><path d="M105.2 141.5 L112.8 135.5 L114.8 142.8 Z" fill="#374151"/>
<line x1="120" y1="262" x2="185.7" y2="126.9" stroke="#1d4ed8" stroke-width="2.6"/><path d="M190 118 L189.3 129.9 L181 125.9 Z" fill="#1d4ed8"/>
<line x1="120" y1="262" x2="327.9" y2="84.1" stroke="#b91c1c" stroke-width="3"/><path d="M335.4 77.7 L330.1 88.3 L324.1 81.3 Z" fill="#b91c1c"/>
<line x1="190" y1="118" x2="325.9" y2="80.3" stroke="#15803d" stroke-width="3.2"/><path d="M335.4 77.7 L326.1 85.1 L323.6 76.2 Z" fill="#15803d"/>
<line x1="330" y1="204" x2="405.3" y2="183.1" stroke="#b45309" stroke-width="3"/><path d="M414.8 180.5 L405.5 187.9 L403 179 Z" fill="#b45309"/>
<text x="374.4" y="218" font-size="16" text-anchor="middle" fill="#b45309" font-weight="700">b</text><path d="M369.4 204.5 H379.4 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#b45309" stroke-width="1.3"/>
<text x="330" y="240" font-size="12" text-anchor="start" fill="#b45309">given direction</text>
<circle cx="190" cy="118" r="3.6" fill="#1f2937"/>
<circle cx="335.4" cy="77.7" r="3.6" fill="#b91c1c"/>
<circle cx="120" cy="262" r="3.6" fill="#1f2937"/>
<text x="186" y="107" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">A</text>
<text x="337.4" y="65.7" font-size="13" text-anchor="middle" fill="#b91c1c" font-weight="700">P(x, y, z)</text>
<text x="114" y="280" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">O</text>
<text x="142" y="194" font-size="16" text-anchor="middle" fill="#1d4ed8" font-weight="700">a</text><path d="M137 180.5 H147 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#1d4ed8" stroke-width="1.3"/>
<text x="254" y="196" font-size="16" text-anchor="middle" fill="#b91c1c" font-weight="700">r</text><path d="M249 182.5 H259 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#b91c1c" stroke-width="1.3"/>
<text x="266" y="84" font-size="15" text-anchor="end" fill="#15803d" font-weight="700">λ</text><text x="272" y="84" font-size="16" text-anchor="middle" fill="#15803d" font-weight="700">b</text><path d="M267 70.5 H277 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#15803d" stroke-width="1.3"/>
<text x="466.6" y="50.2" font-size="15" text-anchor="middle" fill="#374151" font-weight="700" font-style="italic">l</text><text x="469.6" y="54.2" font-size="10.5" text-anchor="start" fill="#374151" font-weight="700"></text>
<text x="330" y="270" font-size="13" text-anchor="middle" fill="#1f2937">𝐎𝐏 = 𝐎𝐀 + 𝐀𝐏 and 𝐀𝐏 = λ𝐛</text>
</g>
</svg>
"""),
("angle-between-lines", "Angle between two lines: draw parallels to them through one point O and take the acute angle θ.", """
<svg viewBox="0 0 560 276" role="img" aria-labelledby="t-an" xmlns="http://www.w3.org/2000/svg">
<title id="t-an">Angle between two lines in space</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="130" y="22" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">Two lines in space</text>
<text x="410" y="22" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">Parallels through O</text>
<line x1="130" y1="158" x2="221" y2="145.2" stroke="#1d4ed8" stroke-width="2.4"/><path d="M229 144.1 L220.6 149.1 L219.6 141.6 Z" fill="#1d4ed8"/><line x1="130" y1="158" x2="39" y2="170.8" stroke="#1d4ed8" stroke-width="2.4"/><path d="M31 171.9 L39.4 166.9 L40.4 174.4 Z" fill="#1d4ed8"/>
<line x1="124.4" y1="151.8" x2="184.6" y2="55.5" stroke="#15803d" stroke-width="2.4"/><path d="M188.9 48.6 L187.3 58.2 L180.9 54.2 Z" fill="#15803d"/>
<line x1="114.8" y1="167.1" x2="82.9" y2="218.1" stroke="#15803d" stroke-width="2.4"/><path d="M78.6 225 L80.2 215.3 L86.6 219.4 Z" fill="#15803d"/>
<text x="239" y="149.1" font-size="15" text-anchor="middle" fill="#1d4ed8" font-weight="700" font-style="italic">l</text><text x="242" y="153.1" font-size="10.5" text-anchor="start" fill="#1d4ed8" font-weight="700">1</text>
<text x="198.9" y="48.6" font-size="15" text-anchor="middle" fill="#15803d" font-weight="700" font-style="italic">l</text><text x="201.9" y="52.6" font-size="10.5" text-anchor="start" fill="#15803d" font-weight="700">2</text>
<text x="130" y="262" font-size="12" text-anchor="middle" fill="#1f2937">the gap shows that they do not meet</text>
<line x1="395" y1="160" x2="500.9" y2="145.1" stroke="#1d4ed8" stroke-width="2.4"/><path d="M508.9 144 L500.5 149 L499.4 141.5 Z" fill="#1d4ed8"/><line x1="395" y1="160" x2="289.1" y2="174.9" stroke="#1d4ed8" stroke-width="2.4"/><path d="M281.1 176 L289.5 171 L290.6 178.5 Z" fill="#1d4ed8"/>
<line x1="401.6" y1="149.4" x2="449" y2="73.6" stroke="#15803d" stroke-width="2.4"/><path d="M453.3 66.7 L451.7 76.4 L445.3 72.3 Z" fill="#15803d"/><line x1="401.6" y1="149.4" x2="354.2" y2="225.2" stroke="#15803d" stroke-width="2.4"/><path d="M350 232.1 L351.5 222.4 L357.9 226.5 Z" fill="#15803d"/>
<circle cx="395" cy="160" r="3.6" fill="#1f2937"/>
<path d="M430.6 155 L430.3 153.1 L429.9 151.1 L429.4 149.2 L428.7 147.4 L428 145.6 L427.1 143.8 L426.2 142.1 L425.2 140.4 L424.1 138.8 L422.9 137.2 L421.6 135.7 L420.2 134.3 L418.8 133 L417.3 131.7 L415.7 130.6 L414.1 129.5" fill="none" stroke="#b45309" stroke-width="1.6"/>
<path d="M408.2 138.8 L405.1 137.1 L401.8 135.9 L398.3 135.2 L394.8 135 L391.3 135.3 L387.8 136.1 L384.5 137.3 L381.4 139 L378.6 141.2 L376.1 143.7 L373.9 146.5 L372.3 149.6 L371 153 L370.3 156.4 L370 159.9 L370.2 163.5" fill="none" stroke="#94a3b8" stroke-width="1.6"/>
<text x="437" y="135" font-size="16" text-anchor="middle" fill="#b45309" font-weight="700">θ</text>
<text x="364" y="136" font-size="12.5" text-anchor="end" fill="#64748b" font-weight="700">180° − θ</text>
<text x="401" y="178" font-size="13" text-anchor="start" fill="#1f2937" font-weight="700">O</text>
<circle cx="480.2" cy="148" r="3.6" fill="#1d4ed8"/>
<circle cx="439.5" cy="88.8" r="3.6" fill="#15803d"/>
<text x="482.2" y="167" font-size="13" text-anchor="middle" fill="#1d4ed8" font-weight="700">P</text>
<text x="453.5" y="94.8" font-size="13" text-anchor="middle" fill="#15803d" font-weight="700">Q</text>
<text x="453" y="179" font-size="16" text-anchor="middle" fill="#1d4ed8" font-weight="700">b</text><text x="458.5" y="183" font-size="11" text-anchor="start" fill="#1d4ed8" font-weight="700">1</text><path d="M448 165.5 H458 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#1d4ed8" stroke-width="1.3"/>
<text x="413.5" y="102.8" font-size="16" text-anchor="middle" fill="#15803d" font-weight="700">b</text><text x="419" y="106.8" font-size="11" text-anchor="start" fill="#15803d" font-weight="700">2</text><path d="M408.5 89.3 H418.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#15803d" stroke-width="1.3"/>
<text x="410" y="262" font-size="12" text-anchor="middle" fill="#1f2937">the angle between the lines is the acute angle θ</text>
</g>
</svg>
"""),
("skew-lines", "Skew lines: edges AB and CG of a cuboid (left), and the shortest distance PQ, perpendicular to both lines (right).", """
<svg viewBox="0 0 560 280" role="img" aria-labelledby="t-sk" xmlns="http://www.w3.org/2000/svg">
<title id="t-sk">Skew lines in a cuboid and the shortest distance between two skew lines</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="130" y="22" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">Skew edges of a cuboid</text>
<text x="412" y="22" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">Shortest distance PQ</text>
<line x1="164" y1="212" x2="164" y2="112" stroke="#374151" stroke-width="1.5"/>
<line x1="34" y1="112" x2="164" y2="112" stroke="#374151" stroke-width="1.5"/>
<line x1="164" y1="112" x2="222" y2="66" stroke="#374151" stroke-width="1.5"/>
<line x1="222" y1="66" x2="92" y2="66" stroke="#374151" stroke-width="1.5"/>
<line x1="92" y1="66" x2="34" y2="112" stroke="#374151" stroke-width="1.5"/>
<line x1="34" y1="212" x2="34" y2="112" stroke="#374151" stroke-width="1.5"/>
<line x1="34" y1="212" x2="92" y2="166" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="4 4"/>
<line x1="92" y1="166" x2="222" y2="166" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="4 4"/>
<line x1="92" y1="166" x2="92" y2="66" stroke="#94a3b8" stroke-width="1.4" stroke-dasharray="4 4"/>
<line x1="34" y1="212" x2="164" y2="212" stroke="#1d4ed8" stroke-width="4"/>
<line x1="222" y1="166" x2="222" y2="66" stroke="#15803d" stroke-width="4"/>
<line x1="164" y1="212" x2="222" y2="166" stroke="#b91c1c" stroke-width="4"/>
<text x="24" y="226" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">A</text>
<text x="170" y="229" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">B</text>
<text x="235" y="174" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">C</text>
<text x="81" y="161" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">D</text>
<text x="23" y="114" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">E</text>
<text x="154" y="127" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">F</text>
<text x="235" y="65" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">G</text>
<text x="84" y="60" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">H</text>
<text x="130" y="248" font-size="12" text-anchor="middle" fill="#1f2937">AB and CG never meet and are not parallel.</text>
<text x="130" y="265" font-size="12" text-anchor="middle" fill="#b91c1c" font-weight="700">BC is perpendicular to both.</text>
<line x1="409" y1="187.2" x2="522.2" y2="158.4" stroke="#1d4ed8" stroke-width="2.4"/><path d="M530 156.4 L522.2 162.3 L520.3 155 Z" fill="#1d4ed8"/><line x1="409" y1="187.2" x2="295.8" y2="216" stroke="#1d4ed8" stroke-width="2.4"/><path d="M288 218 L295.8 212.1 L297.7 219.4 Z" fill="#1d4ed8"/>
<line x1="415.1" y1="89.6" x2="522.6" y2="124.7" stroke="#15803d" stroke-width="2.4"/><path d="M530.3 127.2 L520.6 128 L522.9 120.8 Z" fill="#15803d"/><line x1="415.1" y1="89.6" x2="307.7" y2="54.5" stroke="#15803d" stroke-width="2.4"/><path d="M300 52 L309.7 51.2 L307.4 58.4 Z" fill="#15803d"/>
<line x1="398" y1="190" x2="398" y2="84" stroke="#b91c1c" stroke-width="3.2"/>
<line x1="326.5" y1="208.2" x2="486.2" y2="112.8" stroke="#b45309" stroke-width="1.8" stroke-dasharray="6 4"/>
<circle cx="398" cy="190" r="3.6" fill="#b91c1c"/>
<circle cx="398" cy="84" r="3.6" fill="#b91c1c"/>
<circle cx="326.5" cy="208.2" r="3.6" fill="#1f2937"/>
<circle cx="486.2" cy="112.8" r="3.6" fill="#1f2937"/>
<path d="M398 179 l10.7 -2.7 L408.7 187.3" fill="none" stroke="#374151" stroke-width="1.3"/>
<path d="M398 95 l-10.5 -3.4 L387.5 80.6" fill="none" stroke="#374151" stroke-width="1.3"/>
<text x="402" y="210" font-size="13" text-anchor="middle" fill="#b91c1c" font-weight="700">P</text>
<text x="400" y="74" font-size="13" text-anchor="middle" fill="#b91c1c" font-weight="700">Q</text>
<text x="389" y="132" font-size="15" text-anchor="end" fill="#b91c1c" font-weight="700" font-style="italic">d</text>
<text x="324.5" y="228.2" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">S</text>
<text x="314.5" y="194.2" font-size="16" text-anchor="middle" fill="#1f2937" font-weight="700">a</text><text x="320" y="198.2" font-size="11" text-anchor="start" fill="#1f2937" font-weight="700">1</text><path d="M309.5 180.7 H319.5 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#1f2937" stroke-width="1.3"/>
<text x="482.2" y="132.8" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">T</text>
<text x="492.2" y="100.8" font-size="16" text-anchor="middle" fill="#1f2937" font-weight="700">a</text><text x="497.7" y="104.8" font-size="11" text-anchor="start" fill="#1f2937" font-weight="700">2</text><path d="M487.2 87.3 H497.2 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#1f2937" stroke-width="1.3"/>
<text x="539" y="161.4" font-size="15" text-anchor="middle" fill="#1d4ed8" font-weight="700" font-style="italic">l</text><text x="542" y="165.4" font-size="10.5" text-anchor="start" fill="#1d4ed8" font-weight="700">1</text>
<text x="539.3" y="132.2" font-size="15" text-anchor="middle" fill="#15803d" font-weight="700" font-style="italic">l</text><text x="542.3" y="136.2" font-size="10.5" text-anchor="start" fill="#15803d" font-weight="700">2</text>
<text x="412" y="248" font-size="12" text-anchor="middle" fill="#1f2937">d = length of the projection of 𝐒𝐓</text>
<text x="412" y="265" font-size="12" text-anchor="middle" fill="#1f2937">on the common perpendicular</text>
</g>
</svg>
"""),
("parallel-and-foot", "Left: distance d between parallel lines. Right: foot F of the perpendicular from P to a line, and the image P′ of P in it.", """
<svg viewBox="0 0 560 264" role="img" aria-labelledby="t-pf" xmlns="http://www.w3.org/2000/svg">
<title id="t-pf">Distance between two parallel lines; foot of the perpendicular and image of a point in a line</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="132" y="22" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">Distance between parallel lines</text>
<text x="415" y="22" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">Foot of perpendicular and image</text>
<line x1="131" y1="196" x2="231.9" y2="196" stroke="#1d4ed8" stroke-width="2.4"/><path d="M240 196 L231 199.8 L231 192.2 Z" fill="#1d4ed8"/><line x1="131" y1="196" x2="30.1" y2="196" stroke="#1d4ed8" stroke-width="2.4"/><path d="M22 196 L31 192.2 L31 199.8 Z" fill="#1d4ed8"/>
<line x1="131" y1="92" x2="231.9" y2="92" stroke="#15803d" stroke-width="2.4"/><path d="M240 92 L231 95.8 L231 88.2 Z" fill="#15803d"/><line x1="131" y1="92" x2="30.1" y2="92" stroke="#15803d" stroke-width="2.4"/><path d="M22 92 L31 88.2 L31 95.8 Z" fill="#15803d"/>
<line x1="176" y1="92" x2="176" y2="196" stroke="#b91c1c" stroke-width="3.2"/>
<line x1="64" y1="196" x2="176" y2="92" stroke="#b45309" stroke-width="2.2"/>
<circle cx="64" cy="196" r="3.6" fill="#1f2937"/>
<circle cx="176" cy="92" r="3.6" fill="#1f2937"/>
<circle cx="176" cy="196" r="3.6" fill="#b91c1c"/>
<path d="M176 185 l-11 0 L165 196" fill="none" stroke="#374151" stroke-width="1.3"/>
<path d="M94 196 L94 194.6 L93.9 193.2 L93.7 191.8 L93.5 190.4 L93.2 189 L92.8 187.7 L92.4 186.4 L91.9 185 L91.4 183.7 L90.8 182.5 L90.1 181.2 L89.4 180 L88.6 178.9 L87.8 177.7 L86.9 176.6 L86 175.6" fill="none" stroke="#b45309" stroke-width="1.6"/>
<text x="105" y="185" font-size="15" text-anchor="middle" fill="#b45309" font-weight="700">θ</text>
<text x="58" y="216" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">S</text>
<text x="176" y="81" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">T</text>
<text x="176" y="216" font-size="13" text-anchor="middle" fill="#b91c1c" font-weight="700">M</text>
<text x="186" y="150" font-size="15" text-anchor="start" fill="#b91c1c" font-weight="700" font-style="italic">d</text>
<text x="84" y="74" font-size="16" text-anchor="middle" fill="#15803d" font-weight="700">b</text><path d="M79 60.5 H89 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#15803d" stroke-width="1.3"/>
<text x="112" y="217" font-size="16" text-anchor="middle" fill="#1d4ed8" font-weight="700">b</text><path d="M107 203.5 H117 m-3.5 -2.5 l3.5 2.5 l-3.5 2.5" fill="none" stroke="#1d4ed8" stroke-width="1.3"/>
<text x="250" y="201" font-size="15" text-anchor="middle" fill="#1d4ed8" font-weight="700" font-style="italic">l</text><text x="253" y="205" font-size="10.5" text-anchor="start" fill="#1d4ed8" font-weight="700">1</text>
<text x="250" y="97" font-size="15" text-anchor="middle" fill="#15803d" font-weight="700" font-style="italic">l</text><text x="253" y="101" font-size="10.5" text-anchor="start" fill="#15803d" font-weight="700">2</text>
<text x="132" y="248" font-size="12.5" text-anchor="middle" fill="#1f2937" font-weight="700">d = TM = ST sin θ</text>
<line x1="418" y1="148" x2="522.1" y2="122" stroke="#1d4ed8" stroke-width="2.4"/><path d="M530 120 L522.2 125.8 L520.4 118.5 Z" fill="#1d4ed8"/><line x1="418" y1="148" x2="313.9" y2="174" stroke="#1d4ed8" stroke-width="2.4"/><path d="M306 176 L313.8 170.2 L315.6 177.5 Z" fill="#1d4ed8"/>
<line x1="422.5" y1="146.9" x2="405" y2="77" stroke="#b91c1c" stroke-width="3"/>
<line x1="422.5" y1="146.9" x2="439.9" y2="216.7" stroke="#b91c1c" stroke-width="1.8" stroke-dasharray="5 4"/>
<path d="M419.8 136.2 l10.7 -2.7 L433.2 144.2" fill="none" stroke="#374151" stroke-width="1.3"/>
<circle cx="405" cy="77" r="3.6" fill="#1f2937"/>
<circle cx="422.5" cy="146.9" r="3.6" fill="#b91c1c"/>
<circle cx="439.9" cy="216.7" r="3.6" fill="#1f2937"/>
<circle cx="341.8" cy="167" r="3.6" fill="#1f2937"/>
<text x="339.8" y="157" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">A</text>
<text x="539" y="123" font-size="15" text-anchor="middle" fill="#1d4ed8" font-weight="700" font-style="italic">l</text><text x="542" y="127" font-size="10.5" text-anchor="start" fill="#1d4ed8" font-weight="700"></text>
<text x="395" y="80" font-size="12.5" text-anchor="end" fill="#1f2937" font-weight="700">P (given point)</text>
<text x="431.5" y="166.9" font-size="12.5" text-anchor="start" fill="#b91c1c" font-weight="700">F (foot)</text>
<text x="448.9" y="222.7" font-size="12.5" text-anchor="start" fill="#1f2937" font-weight="700">P′ (image)</text>
<text x="415" y="248" font-size="12.5" text-anchor="middle" fill="#1f2937" font-weight="700">F is the mid-point of PP′</text>
</g>
</svg>
"""),
],
"formulas": [
("Direction cosines", "l = cos α, m = cos β, n = cos γ; l² + m² + n² = 1", "X-axis: 1, 0, 0"),
("DCs from direction ratios", "± a/√(a² + b² + c²), and the same for b, c", "6, −2, 3 → 6/7, −2/7, 3/7"),
("DRs of the line joining two points", "x₂ − x₁, y₂ − y₁, z₂ − z₁", "(−1, 2, 4), (1, 5, −2): 2, 3, −6"),
("Vector equation of a line", "𝐫 = 𝐚 + λ𝐛", "𝐫 = 4î − ĵ + 3k̂ + λ(2î + 5ĵ − k̂)"),
("Cartesian equation of a line", "(x − x₁)/a = (y − y₁)/b = (z − z₁)/c", "(x − 4)/2 = (y + 1)/5 = (z − 3)/(−1)"),
("Line through two points", "𝐫 = 𝐚 + λ(𝐛 − 𝐚)", "(0, 0, 0), (1, 2, 3): x/1 = y/2 = z/3"),
("General point of a line", "(x₁ + λa, y₁ + λb, z₁ + λc)", "(4 + 2λ, −1 + 5λ, 3 − λ)"),
("Angle between two lines", "cos θ = |𝐛₁·𝐛₂|/(|𝐛₁||𝐛₂|)", "1, 2, 2 and −4, 0, −3: cos θ = 2/3"),
("Perpendicular lines", "a₁a₂ + b₁b₂ + c₁c₂ = 0", "1, 2, 2 and 2, −2, 1"),
("Parallel lines", "a₁/a₂ = b₁/b₂ = c₁/c₂", "1, 2, −2 and −3, −6, 6"),
("Direction ⊥ to two lines", "𝐛₁ × 𝐛₂", "for î and ĵ: k̂"),
("Shortest distance: skew lines", "d = |(𝐛₁ × 𝐛₂)·(𝐚₂ − 𝐚₁)|/|𝐛₁ × 𝐛₂|", "X-axis and 𝐫 = 5k̂ + μĵ: d = 5"),
("Distance: parallel lines", "d = |𝐛 × (𝐚₂ − 𝐚₁)|/|𝐛|", "X-axis and 𝐫 = 3ĵ + 4k̂ + μî: d = 5"),
("Image of P in a line", "P′ = 2F − P (F = foot of ⊥)", "P(4, 2, 2), F(3, 0, 4): P′(2, −2, 6)"),
],
"worked": [
("If a line makes angles 90°, 135° and 45° with the positive X, Y and Z axes, write its direction cosines. (1 mark)", """
<ol>
<li>l = cos 90° = 0, m = cos 135° = −1/√2, n = cos 45° = 1/√2.</li>
</ol>
<p class="ans">Direction cosines: <b>0, −1/√2, 1/√2</b>. Check: 0 + ½ + ½ = 1.</p>
"""),
("The line through A(4, 1, 2) and B(6, p, 5) is parallel to the line through C(1, −2, 3) and D(5, 4, q). Find p and q. (2 marks)", """
<ol>
<li>DRs of AB: 2, p − 1, 3. DRs of CD: 4, 6, q − 3.</li>
<li>The lines are parallel, so the DRs are proportional: 2/4 = (p − 1)/6 = 3/(q − 3).</li>
<li>(p − 1)/6 = ½ gives p = 4; 3/(q − 3) = ½ gives q − 3 = 6, so q = 9.</li>
</ol>
<p class="ans"><b>p = 4, q = 9</b>. Check: the DRs are 2, 3, 3 and 4, 6, 6.</p>
"""),
("The Cartesian equation of a line is (4 − x)/2 = (2y − 6)/6 = (z + 1)/6. Find its direction cosines and write its vector equation. (2 marks)", """
<ol>
<li>Standard form: (x − 4)/(−2) = (y − 3)/3 = (z + 1)/6. (Note that (2y − 6)/6 = (y − 3)/3.)</li>
<li>So the line passes through (4, 3, −1) and its DRs are −2, 3, 6.</li>
<li>√(4 + 9 + 36) = 7, so the DCs are −2/7, 3/7, 6/7 (or 2/7, −3/7, −6/7 for the opposite direction).</li>
</ol>
<p class="ans">DCs: <b>−2/7, 3/7, 6/7</b>. Vector equation: <b>𝐫 = 4î + 3ĵ − k̂ + λ(−2î + 3ĵ + 6k̂)</b>.</p>
"""),
("Find k if the lines (x − 1)/2 = (3 − y)/6 = (z + 2)/3 and (x + 4)/k = (y − 5)/1 = (1 − z)/2 are perpendicular. (2 marks)", """
<ol>
<li>Standard forms: (x − 1)/2 = (y − 3)/(−6) = (z + 2)/3 and (x + 4)/k = (y − 5)/1 = (z − 1)/(−2).</li>
<li>DRs: 2, −6, 3 and k, 1, −2.</li>
<li>Perpendicular, so 2k + (−6)(1) + 3(−2) = 0, i.e. 2k = 12.</li>
</ol>
<p class="ans"><b>k = 6</b>.</p>
"""),
("Show that the lines 𝐫 = î + 2ĵ − k̂ + λ(î − k̂) and 𝐫 = 4î + 3ĵ + k̂ + μ(î + 4ĵ + k̂) are skew, and find the shortest distance between them. (3 marks)", """
<ol>
<li>𝐚₁ = î + 2ĵ − k̂, 𝐛₁ = î − k̂; 𝐚₂ = 4î + 3ĵ + k̂, 𝐛₂ = î + 4ĵ + k̂. So 𝐚₂ − 𝐚₁ = 3î + ĵ + 2k̂.</li>
<li>𝐛₁ × 𝐛₂ = (0·1 − (−1)·4)î − (1·1 − (−1)·1)ĵ + (1·4 − 0·1)k̂ = 4î − 2ĵ + 4k̂. This is not 𝟎, so the lines are not parallel.</li>
<li>|𝐛₁ × 𝐛₂| = √(16 + 4 + 16) = 6.</li>
<li>(𝐛₁ × 𝐛₂) · (𝐚₂ − 𝐚₁) = 12 − 2 + 8 = 18 ≠ 0, so the lines do not intersect. Being neither parallel nor intersecting, they are skew.</li>
<li>d = |18|/6 = 3.</li>
</ol>
<p class="ans">The lines are skew, and the shortest distance is <b>3 units</b>.</p>
"""),
("Find the distance between the lines (x − 2)/2 = y/(−1) = (z − 1)/2 and (5 − x)/4 = (y − 3)/2 = (4 − z)/4. (3 marks)", """
<ol>
<li>Second line in standard form: (x − 5)/(−4) = (y − 3)/2 = (z − 4)/(−4).</li>
<li>DRs −4, 2, −4 = −2(2, −1, 2), so the lines are parallel. Take 𝐛 = 2î − ĵ + 2k̂ for both.</li>
<li>𝐚₁ = 2î + k̂ and 𝐚₂ = 5î + 3ĵ + 4k̂, so 𝐚₂ − 𝐚₁ = 3î + 3ĵ + 3k̂.</li>
<li>𝐛 × (𝐚₂ − 𝐚₁) = (−3 − 6)î − (6 − 6)ĵ + (6 + 3)k̂ = −9î + 9k̂, with magnitude 9√2.</li>
<li>|𝐛| = √(4 + 1 + 4) = 3, so d = 9√2/3.</li>
</ol>
<p class="ans">Distance = <b>3√2 units</b>.</p>
"""),
("Find the foot of the perpendicular from P(4, 2, 2) to the line (x − 1)/2 = (y + 1)/1 = (z − 2)/2. Hence find the distance of P from the line and the image of P in the line. (5 marks)", """
<ol>
<li>Put each ratio equal to λ. A general point on the line is F(2λ + 1, λ − 1, 2λ + 2).</li>
<li>DRs of PF: 2λ + 1 − 4, λ − 1 − 2, 2λ + 2 − 2, i.e. 2λ − 3, λ − 3, 2λ.</li>
<li>PF ⊥ the line (DRs 2, 1, 2): 2(2λ − 3) + 1(λ − 3) + 2(2λ) = 0, so 9λ − 9 = 0 and λ = 1.</li>
<li>Foot of the perpendicular: F(3, 0, 4).</li>
<li>Distance PF = √((3 − 4)² + (0 − 2)² + (4 − 2)²) = √(1 + 4 + 4) = 3.</li>
<li>F is the mid-point of P and its image P′(x, y, z): (4 + x)/2 = 3, (2 + y)/2 = 0, (2 + z)/2 = 4, so x = 2, y = −2, z = 6.</li>
</ol>
<p class="ans">Foot <b>(3, 0, 4)</b>; distance <b>3 units</b>; image <b>(2, −2, 6)</b>.</p>
"""),
("Show that the lines (x − 1)/1 = (y + 1)/2 = z/3 and (x + 2)/2 = (y + 1)/1 = (5 − z)/1 intersect, and find their point of intersection. Also find the equation of the line through this point perpendicular to both lines. (5 marks)", """
<ol>
<li>General points: (λ + 1, 2λ − 1, 3λ) on the first line and (2μ − 2, μ − 1, 5 − μ) on the second.</li>
<li>If the lines meet, then λ + 1 = 2μ − 2, 2λ − 1 = μ − 1 and 3λ = 5 − μ for some λ, μ.</li>
<li>The second equation gives μ = 2λ. The first becomes λ + 1 = 4λ − 2, so λ = 1 and μ = 2.</li>
<li>Test the third: 3λ = 3 and 5 − μ = 3. It is satisfied, so the lines intersect, at (2, 1, 3).</li>
<li>Directions: 𝐛₁ = î + 2ĵ + 3k̂ and 𝐛₂ = 2î + ĵ − k̂. The required line is along 𝐛₁ × 𝐛₂ = (−2 − 3)î − (−1 − 6)ĵ + (1 − 4)k̂ = −5î + 7ĵ − 3k̂.</li>
<li>Check: −5 + 14 − 9 = 0 and −10 + 7 + 3 = 0.</li>
</ol>
<p class="ans">Point of intersection <b>(2, 1, 3)</b>; required line <b>(x − 2)/(−5) = (y − 1)/7 = (z − 3)/(−3)</b>.</p>
"""),
],
"mistakes": [
("Reading DRs before standard form", "(3 − x)/2 = (2y − 1)/4 = z/5 has DRs 2, 4, 5", "Make the coefficients of x, y, z equal to +1 first: DRs are −2, 2, 5."),
("Wrong signs for the point", "(x + 2)/3 = (y − 1)/4 = z/5 passes through (2, −1, 0)", "Compare with x − x₁: the point is (−2, 1, 0)."),
("Calling direction ratios direction cosines", "The DCs of the line with DRs 1, 2, 2 are 1, 2, 2", "Divide by √(1 + 4 + 4) = 3: DCs are 1/3, 2/3, 2/3. Their squares must add up to 1."),
("Same parameter for two lines", "Using λ for the general points of both lines", "Use λ for one line and μ for the other, then solve."),
("Skew formula for parallel lines", "d = 0/0, so the distance is 0", "Compare the directions first. For parallel lines use |𝐛 × (𝐚₂ − 𝐚₁)|/|𝐛|."),
("Leaving out the modulus", "Shortest distance = −18/6 = −3; or cos θ = −2/3 for the angle between lines", "A distance is never negative, and the angle between lines is taken as acute: use the modulus in both."),
("Claiming intersection too early", "Solving two equations for λ and μ and stopping", "Put λ and μ in the third equation. The lines meet only if it is also satisfied."),
],
"revision": [
"Direction cosines: l = cos α, m = cos β, n = cos γ, and l² + m² + n² = 1.",
"A line has two sets of direction cosines (opposite signs) but infinitely many sets of direction ratios.",
"DCs from DRs: divide each by √(a² + b² + c²).",
"DRs of PQ: x₂ − x₁, y₂ − y₁, z₂ − z₁.",
"Collinear points: DRs of AB and BC are proportional, and B is common.",
"Line: 𝐫 = 𝐚 + λ𝐛, where 𝐚 is a point on it and 𝐛 is its direction.",
"Cartesian form: (x − x₁)/a = (y − y₁)/b = (z − z₁)/c; the coefficients of x, y, z must be +1.",
"A zero denominator means that the coordinate stays constant along the line.",
"Angle between lines: cos θ = |𝐛₁·𝐛₂|/(|𝐛₁||𝐛₂|), taken acute.",
"Perpendicular: a₁a₂ + b₁b₂ + c₁c₂ = 0. Parallel: DRs are proportional.",
"A line perpendicular to two lines has the direction 𝐛₁ × 𝐛₂.",
"Foot of perpendicular: general point F, then 𝐏𝐅 · 𝐛 = 0, then λ.",
"Image: P′ = 2F − P, because F is the mid-point of PP′.",
"Skew lines: not parallel and not intersecting, so not coplanar.",
"Skew lines: d = |(𝐛₁ × 𝐛₂)·(𝐚₂ − 𝐚₁)|/|𝐛₁ × 𝐛₂|; if d = 0, non-parallel lines intersect.",
"Parallel lines: d = |𝐛 × (𝐚₂ − 𝐚₁)|/|𝐛|, with the same 𝐛 for both lines.",
],
"practice": [
("cbse-class-12-maths-mock-papers.html", "Class 12 Maths mock papers"),
("virtual-labs/mathematics/18-vector-coordinate-transformation-lab.html", "Vector & Coordinate Transformation virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
