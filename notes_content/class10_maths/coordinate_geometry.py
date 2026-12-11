"""Class 10 Mathematics — Chapter 7: Coordinate Geometry (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "coordinate-geometry",
"class": "10", "subject": "Mathematics", "subject_slug": "maths", "number": 7,
"title": "Coordinate Geometry",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-11",
"unit": "Unit III · Coordinate Geometry",
"description": "CBSE Class 10 Maths Chapter 7 notes: review of the coordinate plane, the distance formula and its uses (collinearity, type of triangle or quadrilateral, equidistant points), and the section formula for internal division with the mid-point formula — with diagrams, solved board questions and common mistakes.",
"glance": """
<p>Coordinate geometry turns geometry into algebra. Once every point is written as an ordered pair (x, y), two formulas do almost all the work in this chapter: the <b>distance formula</b>, which gives the length of the segment joining two points, and the <b>section formula</b>, which gives the point that divides a segment in a given ratio. The <b>mid-point formula</b> is the section formula with ratio 1 : 1. The area-of-a-triangle formula has been removed from the rationalised syllabus. The chapter is common to Mathematics Standard and Basic and usually carries about 6 marks, often in 2- and 3-mark questions.</p>
<ul>
  <li>Finding the distance between two points, or an unknown coordinate when the distance is given.</li>
  <li>Finding a point on an axis that is equidistant from two given points.</li>
  <li>Proving that given points form a square, rhombus, rectangle, parallelogram, right or isosceles triangle — or that they are collinear.</li>
  <li>Finding the point dividing a segment in a ratio, or the ratio in which a point (or an axis) divides a segment.</li>
  <li>Mid-points, points of trisection, and the fourth vertex of a parallelogram.</li>
</ul>
""",
"concepts": [
("Review: the coordinate plane", """
<p>Two perpendicular number lines, the <b>x-axis</b> (horizontal) and the <b>y-axis</b> (vertical), meet at the <b>origin</b> O(0, 0) and divide the plane into four <b>quadrants</b> (Fig. 1). A point is located by an ordered pair (x, y):</p>
<ul>
  <li>The <b>x-coordinate</b> (abscissa) is the distance of the point from the y-axis, measured along the x-axis — positive to the right of the y-axis, negative to the left.</li>
  <li>The <b>y-coordinate</b> (ordinate) is the distance of the point from the x-axis, measured along the y-axis — positive above the x-axis, negative below it.</li>
  <li>Signs in the quadrants: I (+, +), II (−, +), III (−, −), IV (+, −).</li>
  <li>Every point on the x-axis has the form <b>(x, 0)</b>; every point on the y-axis has the form <b>(0, y)</b>. This fact is used in a large number of board questions.</li>
</ul>
<p>In Class 9 you also saw that the graph of a linear equation ax + by + c = 0 is a straight line. Coordinate geometry now asks: if we know the coordinates of points, how far apart are they, and where exactly does a point lie between them?</p>
"""),
("The distance formula", """
<p>Take two points P(x₁, y₁) and Q(x₂, y₂). Draw a line through P parallel to the x-axis and a line through Q parallel to the y-axis; they meet at T(x₂, y₁), and triangle PTQ is right-angled at T (Fig. 2). Its legs are</p>
<p class="eq">PT = x₂ − x₁   and   QT = y₂ − y₁</p>
<p>By the <b>Pythagoras theorem</b>, PQ² = PT² + QT², so</p>
<p class="eq">PQ = √[(x₂ − x₁)² + (y₂ − y₁)²]</p>
<p>Distance is never negative, so we take only the positive square root. Because each difference is squared, it does not matter whether we write (x₂ − x₁) or (x₁ − x₂), and the formula holds for points in any quadrant.</p>
<ul>
  <li><b>Distance from the origin:</b> OP = √(x² + y²). For (−6, 8) this is √(36 + 64) = 10.</li>
  <li><b>Same y-coordinate</b> (a horizontal segment): distance = |x₂ − x₁|. <b>Same x-coordinate</b> (vertical): distance = |y₂ − y₁|.</li>
  <li><b>Finding an unknown coordinate.</b> If the distance between P(2, −3) and Q(10, y) is 10, then (10 − 2)² + (y + 3)² = 100, so (y + 3)² = 36 and y + 3 = ±6. Hence <b>y = 3 or y = −9</b>: there are two such points, one above and one below P. Always keep both signs of the square root unless the question rules one out.</li>
</ul>
"""),
("Using the distance formula: shapes and collinear points", """
<p>Many questions give three or four points and ask you to identify the figure. Compute every side (and the diagonals for a quadrilateral), then compare. Working with <b>squared</b> lengths avoids surds until the end.</p>
<ul>
  <li><b>Right triangle.</b> For P(3, 2), Q(−2, −3), R(2, 3): PQ² = 50, QR² = 52, PR² = 2. Since PQ² + PR² = 52 = QR², the converse of Pythagoras shows the triangle is <b>right-angled at P</b>.</li>
  <li><b>Square.</b> For A(1, 7), B(4, 2), C(−1, −1), D(−4, 4): each side is √34 and each diagonal is √68. Four equal sides <b>and</b> equal diagonals ⇒ ABCD is a square.</li>
  <li><b>Collinear points.</b> Three points are collinear when the sum of the two smaller distances equals the largest. For A(3, 1), B(6, 4), C(8, 6): AB = 3√2, BC = 2√2, AC = 5√2, and AB + BC = AC, so the points lie on one line. For (1, 5), (2, 3), (−2, −11): √5 + √212 ≈ 16.80 ≠ √265 ≈ 16.28, so they are <b>not</b> collinear — they form a triangle.</li>
</ul>
<p>Tests for quadrilaterals (give the reason in words in your answer):</p>
<ul>
  <li><b>Square:</b> all four sides equal and both diagonals equal.</li>
  <li><b>Rhombus:</b> all four sides equal, diagonals unequal.</li>
  <li><b>Rectangle:</b> opposite sides equal and diagonals equal.</li>
  <li><b>Parallelogram:</b> both pairs of opposite sides equal (or the diagonals bisect each other — same mid-point).</li>
</ul>
<p><b>Equidistant points.</b> If P(x, y) is equidistant from A(7, 1) and B(3, 5), set PA² = PB²: (x − 7)² + (y − 1)² = (x − 3)² + (y − 5)². The x² and y² terms cancel, leaving −14x − 2y + 50 = −6x − 10y + 34, i.e. <b>x − y = 2</b>. Every point on this line (the perpendicular bisector of AB) is equidistant from A and B. If the point must lie on the y-axis, put x = 0 first: for A(6, 5) and B(−4, 3), 36 + (y − 5)² = 16 + (y − 3)² gives 4y = 36, so the point is <b>(0, 9)</b>.</p>
"""),
("The section formula (internal division)", """
<p>A point P on segment AB divides it <b>internally in the ratio m₁ : m₂</b> if AP : PB = m₁ : m₂. Let A(x₁, y₁), B(x₂, y₂) and P(x, y). Draw AR, PS and BT perpendicular to the x-axis, and draw AQ and PC parallel to the x-axis, meeting PS at Q and BT at C (Fig. 3).</p>
<p>Triangles AQP and PCB are similar by the <b>AA criterion</b>: ∠AQP = ∠PCB = 90°, and ∠PAQ = ∠BPC because AQ ∥ PC (corresponding angles). So</p>
<p class="eq">m₁/m₂ = AP/PB = AQ/PC = QP/CB</p>
<p>Now AQ = x − x₁, PC = x₂ − x, QP = y − y₁ and CB = y₂ − y. From m₁/m₂ = (x − x₁)/(x₂ − x) we get m₁x₂ − m₁x = m₂x − m₂x₁, and solving for x (and similarly for y):</p>
<p class="eq">P(x, y) = ( (m₁x₂ + m₂x₁)/(m₁ + m₂) ,  (m₁y₂ + m₂y₁)/(m₁ + m₂) )</p>
<p>Memory aid: each ratio number multiplies the coordinate of the <b>far</b> end — m₁ goes with B, m₂ goes with A (“cross-multiply”). Example: the point dividing (4, −3) and (8, 5) in the ratio 3 : 1 is ((24 + 4)/4, (15 − 3)/4) = <b>(7, 3)</b>.</p>
"""),
("Mid-point, the k : 1 method and other applications", """
<p><b>Mid-point.</b> With m₁ = m₂, the section formula becomes</p>
<p class="eq">Mid-point of AB = ( (x₁ + x₂)/2 ,  (y₁ + y₂)/2 )</p>
<p><b>Unknown ratio — take it as k : 1.</b> Then P = ((kx₂ + x₁)/(k + 1), (ky₂ + y₁)/(k + 1)), and one equation in k is enough. In what ratio does (−4, 6) divide the join of A(−6, 10) and B(3, −8)? From the x-coordinates, −4 = (3k − 6)/(k + 1), so −4k − 4 = 3k − 6 and k = 2/7. The ratio is <b>2 : 7</b>; check with y: (2(−8) + 7(10))/9 = 54/9 = 6 ✓.</p>
<p><b>Division by an axis.</b> A point on the y-axis has x = 0; a point on the x-axis has y = 0. The y-axis divides the join of (5, −6) and (−1, −4) where (−k + 5)/(k + 1) = 0, i.e. k = 5: ratio <b>5 : 1</b>, and the point is (0, −13/3).</p>
<p><b>Points of trisection</b> divide a segment into three equal parts (Fig. 4). For A(2, −2) and B(−7, 4), P divides AB in 1 : 2 and Q in 2 : 1:</p>
<p class="eq">P = ((−7 + 4)/3, (4 − 4)/3) = (−1, 0)    Q = ((−14 + 2)/3, (8 − 2)/3) = (−4, 2)</p>
<p>Notice that Q is also the mid-point of PB. Dividing into four equal parts works the same way, using the ratios 1 : 3, 1 : 1 and 3 : 1.</p>
<p><b>Parallelogram.</b> The diagonals of a parallelogram bisect each other, so the mid-points of the two diagonals are the <b>same point</b>. If A(1, 2), B(4, y), C(x, 6), D(3, 5) are vertices in order, the mid-point of AC equals that of BD: (1 + x)/2 = 7/2 and (2 + 6)/2 = (y + 5)/2, giving <b>x = 6, y = 3</b>. This is the quickest way to find a missing vertex.</p>
"""),
],
"diagrams": [
("coordinate-plane", "The coordinate plane: the axes meet at the origin and divide the plane into four quadrants with the sign pattern shown. Points on the x-axis are (x, 0); points on the y-axis are (0, y).", """
<svg viewBox="0 0 520 360" role="img" aria-labelledby="t-cp" xmlns="http://www.w3.org/2000/svg">
<title id="t-cp">Coordinate plane with four quadrants, their signs, and sample points on the axes and in quadrant one</title>
<defs><marker id="ar-cp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#374151"/></marker></defs>
<g stroke="#e5e7eb" stroke-width="1">
<line x1="60" y1="20" x2="60" y2="340"/><line x1="100" y1="20" x2="100" y2="340"/><line x1="140" y1="20" x2="140" y2="340"/><line x1="180" y1="20" x2="180" y2="340"/><line x1="220" y1="20" x2="220" y2="340"/><line x1="300" y1="20" x2="300" y2="340"/><line x1="340" y1="20" x2="340" y2="340"/><line x1="380" y1="20" x2="380" y2="340"/><line x1="420" y1="20" x2="420" y2="340"/><line x1="460" y1="20" x2="460" y2="340"/>
<line x1="30" y1="60" x2="490" y2="60"/><line x1="30" y1="100" x2="490" y2="100"/><line x1="30" y1="140" x2="490" y2="140"/><line x1="30" y1="220" x2="490" y2="220"/><line x1="30" y1="260" x2="490" y2="260"/><line x1="30" y1="300" x2="490" y2="300"/>
</g>
<g stroke="#374151" stroke-width="1.6">
<line x1="260" y1="180" x2="494" y2="180" marker-end="url(#ar-cp)"/><line x1="260" y1="180" x2="26" y2="180" marker-end="url(#ar-cp)"/>
<line x1="260" y1="180" x2="260" y2="16" marker-end="url(#ar-cp)"/><line x1="260" y1="180" x2="260" y2="344" marker-end="url(#ar-cp)"/>
</g>
<g stroke="#1d4ed8" stroke-width="1.3" stroke-dasharray="4 3"><line x1="380" y1="100" x2="380" y2="180"/><line x1="380" y1="100" x2="260" y2="100"/></g>
<g fill="#1d4ed8"><circle cx="380" cy="100" r="5"/></g>
<g fill="#b45309"><circle cx="100" cy="180" r="5"/><circle cx="260" cy="300" r="5"/></g>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<g font-size="13" font-weight="700" fill="#374151"><text x="482" y="172">X</text><text x="34" y="172">X′</text><text x="270" y="28">Y</text><text x="270" y="344">Y′</text></g>
<text x="252" y="198" font-size="13" text-anchor="end" font-weight="700">O(0, 0)</text>
<g font-size="13" font-weight="700" text-anchor="middle" fill="#0f766e">
<text x="400" y="44">Quadrant I  (+, +)</text><text x="130" y="44">Quadrant II  (−, +)</text>
<text x="130" y="330">Quadrant III  (−, −)</text><text x="400" y="330">Quadrant IV  (+, −)</text>
</g>
<text x="390" y="96" font-size="13" font-weight="700" fill="#1d4ed8">P(3, 2)</text>
<text x="390" y="114" font-size="12" fill="#1d4ed8">abscissa 3, ordinate 2</text>
<text x="100" y="168" font-size="13" text-anchor="middle" font-weight="700" fill="#b45309">(−4, 0)</text>
<text x="100" y="202" font-size="12" text-anchor="middle" fill="#b45309">on the x-axis</text>
<text x="270" y="296" font-size="13" font-weight="700" fill="#b45309">(0, −3)</text>
<text x="270" y="312" font-size="12" fill="#b45309">on the y-axis</text>
<g font-size="11" fill="#6b7280" text-anchor="middle"><text x="380" y="194">3</text><text x="250" y="104" text-anchor="end">2</text></g>
</g>
</svg>
"""),
("distance-formula", "Deriving the distance formula: PT and QT are the legs of a right triangle with hypotenuse PQ, so PQ² = (x₂ − x₁)² + (y₂ − y₁)².", """
<svg viewBox="0 0 520 370" role="img" aria-labelledby="t-df" xmlns="http://www.w3.org/2000/svg">
<title id="t-df">Points P and Q on coordinate axes with the right triangle PTQ used to derive the distance formula</title>
<defs><marker id="ar-df" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#374151"/></marker></defs>
<g stroke="#374151" stroke-width="1.6">
<line x1="40" y1="300" x2="500" y2="300" marker-end="url(#ar-df)"/>
<line x1="60" y1="320" x2="60" y2="20" marker-end="url(#ar-df)"/>
</g>
<g stroke="#9ca3af" stroke-width="1.2" stroke-dasharray="4 3">
<line x1="140" y1="230" x2="140" y2="300"/><line x1="400" y1="230" x2="400" y2="300"/>
<line x1="60" y1="230" x2="140" y2="230"/><line x1="60" y1="70" x2="400" y2="70"/>
</g>
<path d="M140 230 L400 230 L400 70 Z" fill="#dbe7fb" fill-opacity=".55"/>
<g stroke="#1f2937" stroke-width="2"><line x1="140" y1="230" x2="400" y2="230"/><line x1="400" y1="230" x2="400" y2="70"/></g>
<line x1="140" y1="230" x2="400" y2="70" stroke="#1d4ed8" stroke-width="3"/>
<path d="M388 230 L388 218 L400 218" fill="none" stroke="#1f2937" stroke-width="1.4"/>
<g fill="#1f2937"><circle cx="140" cy="230" r="4.5"/><circle cx="400" cy="70" r="4.5"/><circle cx="400" cy="230" r="4"/></g>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<g font-size="13" font-weight="700" fill="#374151"><text x="486" y="318">X</text><text x="70" y="30">Y</text><text x="52" y="316" text-anchor="end">O</text></g>
<text x="132" y="220" font-size="14" font-weight="700" text-anchor="end">P(x₁, y₁)</text>
<text x="410" y="66" font-size="14" font-weight="700">Q(x₂, y₂)</text>
<text x="410" y="248" font-size="14" font-weight="700">T(x₂, y₁)</text>
<text x="270" y="252" font-size="13" text-anchor="middle" fill="#0f766e" font-weight="700">PT = x₂ − x₁</text>
<text x="410" y="152" font-size="13" fill="#0f766e" font-weight="700">QT = y₂ − y₁</text>
<text x="252" y="136" font-size="15" font-weight="700" fill="#1d4ed8" text-anchor="end">d = PQ</text>
<g font-size="13" text-anchor="middle"><text x="140" y="318">x₁</text><text x="400" y="318">x₂</text></g>
<g font-size="13" text-anchor="end"><text x="52" y="234">y₁</text><text x="52" y="74">y₂</text></g>
<text x="260" y="354" font-size="14" font-weight="700" text-anchor="middle">PQ² = PT² + QT²  ⇒  d = √[(x₂ − x₁)² + (y₂ − y₁)²]</text>
</g>
</svg>
"""),
("section-formula", "Deriving the section formula: P divides AB in the ratio m₁ : m₂. The shaded triangles AQP and PCB are similar, so m₁ : m₂ = (x − x₁) : (x₂ − x) = (y − y₁) : (y₂ − y).", """
<svg viewBox="0 0 560 384" role="img" aria-labelledby="t-sf" xmlns="http://www.w3.org/2000/svg">
<title id="t-sf">Segment AB divided internally at P in the ratio m1 to m2, with similar right triangles AQP and PCB</title>
<defs><marker id="ar-sf" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#374151"/></marker></defs>
<g stroke="#374151" stroke-width="1.6">
<line x1="40" y1="300" x2="540" y2="300" marker-end="url(#ar-sf)"/>
<line x1="60" y1="320" x2="60" y2="22" marker-end="url(#ar-sf)"/>
</g>
<g stroke="#9ca3af" stroke-width="1.2" stroke-dasharray="4 3">
<line x1="120" y1="240" x2="120" y2="300"/><line x1="312" y1="132" x2="312" y2="300"/><line x1="440" y1="60" x2="440" y2="300"/>
<line x1="60" y1="240" x2="120" y2="240"/><line x1="60" y1="132" x2="312" y2="132"/><line x1="60" y1="60" x2="440" y2="60"/>
</g>
<path d="M120 240 L312 240 L312 132 Z" fill="#dbe7fb" fill-opacity=".7"/>
<path d="M312 132 L440 132 L440 60 Z" fill="#fde7c4" fill-opacity=".8"/>
<g stroke="#1f2937" stroke-width="1.6">
<line x1="120" y1="240" x2="312" y2="240"/><line x1="312" y1="240" x2="312" y2="132"/>
<line x1="312" y1="132" x2="440" y2="132"/><line x1="440" y1="132" x2="440" y2="60"/>
</g>
<line x1="120" y1="240" x2="312" y2="132" stroke="#1d4ed8" stroke-width="3"/>
<line x1="312" y1="132" x2="440" y2="60" stroke="#c2410c" stroke-width="3"/>
<g fill="none" stroke="#1f2937" stroke-width="1.3"><path d="M300 240 L300 228 L312 228"/><path d="M428 132 L428 120 L440 120"/></g>
<g fill="#1f2937"><circle cx="120" cy="240" r="4.5"/><circle cx="312" cy="132" r="4.5"/><circle cx="440" cy="60" r="4.5"/><circle cx="312" cy="240" r="3.5"/><circle cx="440" cy="132" r="3.5"/></g>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<g font-size="13" font-weight="700" fill="#374151"><text x="526" y="318">X</text><text x="70" y="32">Y</text><text x="52" y="316" text-anchor="end">O</text></g>
<text x="112" y="230" font-size="14" font-weight="700" text-anchor="end">A(x₁, y₁)</text>
<text x="300" y="120" font-size="14" font-weight="700" text-anchor="end">P(x, y)</text>
<text x="450" y="54" font-size="14" font-weight="700">B(x₂, y₂)</text>
<text x="318" y="256" font-size="13" font-weight="700">Q</text>
<text x="448" y="138" font-size="13" font-weight="700">C</text>
<text x="196" y="180" font-size="15" font-weight="700" fill="#1d4ed8" text-anchor="end">m₁</text>
<text x="364" y="84" font-size="15" font-weight="700" fill="#c2410c" text-anchor="end">m₂</text>
<g font-size="12.5" fill="#0f766e" font-weight="700">
<text x="216" y="258" text-anchor="middle">x − x₁</text>
<text x="318" y="194">y − y₁</text>
<text x="376" y="150" text-anchor="middle">x₂ − x</text>
<text x="448" y="100">y₂ − y</text>
</g>
<g font-size="13" text-anchor="middle"><text x="120" y="318">x₁</text><text x="312" y="318">x</text><text x="440" y="318">x₂</text></g>
<g font-size="13" text-anchor="end"><text x="52" y="244">y₁</text><text x="52" y="136">y</text><text x="52" y="64">y₂</text></g>
<text x="280" y="346" font-size="13.5" font-weight="700" text-anchor="middle">△AQP ~ △PCB (AA)  ⇒  m₁/m₂ = (x − x₁)/(x₂ − x) = (y − y₁)/(y₂ − y)</text>
<text x="280" y="372" font-size="13.5" font-weight="700" text-anchor="middle" fill="#1d4ed8">x = (m₁x₂ + m₂x₁)/(m₁ + m₂),   y = (m₁y₂ + m₂y₁)/(m₁ + m₂)</text>
</g>
</svg>
"""),
("trisection", "Points of trisection of A(2, −2) and B(−7, 4): P(−1, 0) divides AB in 1 : 2 and Q(−4, 2) divides it in 2 : 1, so AP = PQ = QB.", """
<svg viewBox="0 0 520 380" role="img" aria-labelledby="t-tr" xmlns="http://www.w3.org/2000/svg">
<title id="t-tr">Grid showing the segment from A(2, −2) to B(−7, 4) cut into three equal parts at P(−1, 0) and Q(−4, 2)</title>
<g stroke="#e5e7eb" stroke-width="1">
<line x1="60" y1="40" x2="60" y2="328"/><line x1="96" y1="40" x2="96" y2="328"/><line x1="132" y1="40" x2="132" y2="328"/><line x1="168" y1="40" x2="168" y2="328"/><line x1="204" y1="40" x2="204" y2="328"/><line x1="240" y1="40" x2="240" y2="328"/><line x1="276" y1="40" x2="276" y2="328"/><line x1="312" y1="40" x2="312" y2="328"/><line x1="384" y1="40" x2="384" y2="328"/><line x1="420" y1="40" x2="420" y2="328"/><line x1="456" y1="40" x2="456" y2="328"/>
<line x1="60" y1="40" x2="456" y2="40"/><line x1="60" y1="76" x2="456" y2="76"/><line x1="60" y1="112" x2="456" y2="112"/><line x1="60" y1="148" x2="456" y2="148"/><line x1="60" y1="184" x2="456" y2="184"/><line x1="60" y1="256" x2="456" y2="256"/><line x1="60" y1="292" x2="456" y2="292"/><line x1="60" y1="328" x2="456" y2="328"/>
</g>
<g stroke="#374151" stroke-width="1.6"><line x1="60" y1="220" x2="456" y2="220"/><line x1="348" y1="40" x2="348" y2="328"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="11" fill="#6b7280" text-anchor="middle">
<text x="60" y="346">−8</text><text x="96" y="346">−7</text><text x="132" y="346">−6</text><text x="168" y="346">−5</text><text x="204" y="346">−4</text><text x="240" y="346">−3</text><text x="276" y="346">−2</text><text x="312" y="346">−1</text><text x="348" y="346">0</text><text x="384" y="346">1</text><text x="420" y="346">2</text><text x="456" y="346">3</text>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="11" fill="#6b7280" text-anchor="end">
<text x="50" y="44">5</text><text x="50" y="80">4</text><text x="50" y="116">3</text><text x="50" y="152">2</text><text x="50" y="188">1</text><text x="50" y="224">0</text><text x="50" y="260">−1</text><text x="50" y="296">−2</text><text x="50" y="332">−3</text>
</g>
<text x="258" y="368" font-family="Inter,Segoe UI,sans-serif" font-size="12" fill="#374151" text-anchor="middle">x</text>
<text x="20" y="188" font-family="Inter,Segoe UI,sans-serif" font-size="12" fill="#374151">y</text>
<line x1="420" y1="292" x2="312" y2="220" stroke="#1d4ed8" stroke-width="3.2"/>
<line x1="312" y1="220" x2="204" y2="148" stroke="#0f766e" stroke-width="3.2"/>
<line x1="204" y1="148" x2="96" y2="76" stroke="#c2410c" stroke-width="3.2"/>
<g fill="#1f2937"><circle cx="420" cy="292" r="5.5"/><circle cx="96" cy="76" r="5.5"/></g>
<g fill="#ffffff" stroke="#1f2937" stroke-width="2.2"><circle cx="312" cy="220" r="5.5"/><circle cx="204" cy="148" r="5.5"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" font-weight="700" fill="#1f2937" stroke="#ffffff" stroke-width="4" paint-order="stroke">
<text x="430" y="312">A(2, −2)</text>
<text x="88" y="66" text-anchor="end">B(−7, 4)</text>
<text x="304" y="244" text-anchor="end">P(−1, 0)</text>
<text x="196" y="172" text-anchor="end">Q(−4, 2)</text>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" stroke="#ffffff" stroke-width="4" paint-order="stroke">
<text x="72" y="272" font-weight="700">AP = PQ = QB</text>
<text x="72" y="294">P divides AB in 1 : 2</text>
<text x="72" y="314">Q divides AB in 2 : 1</text>
</g>
</svg>
"""),
],
"formulas": [
("Point on the x-axis / y-axis", "(x, 0) / (0, y)", "Point on y-axis equidistant from (6, 5) and (−4, 3): (0, 9)"),
("Distance formula", "PQ = √[(x₂ − x₁)² + (y₂ − y₁)²]", "(2, −3) to (10, 3): √(64 + 36) = 10"),
("Distance from the origin", "OP = √(x² + y²)", "(−6, 8): √(36 + 64) = 10"),
("Horizontal / vertical segment", "|x₂ − x₁| / |y₂ − y₁|", "(−2, 5) to (4, 5): 6"),
("Collinearity test", "sum of two smaller distances = largest", "(3, 1), (6, 4), (8, 6): 3√2 + 2√2 = 5√2"),
("Equidistant point", "PA² = PB² (x², y² cancel → linear equation)", "From (7, 1) and (3, 5): x − y = 2"),
("Section formula (internal, m₁ : m₂)", "((m₁x₂ + m₂x₁)/(m₁ + m₂), (m₁y₂ + m₂y₁)/(m₁ + m₂))", "(4, −3), (8, 5) in 3 : 1 → (7, 3)"),
("Ratio unknown", "take k : 1 → ((kx₂ + x₁)/(k + 1), (ky₂ + y₁)/(k + 1))", "(−4, 6) on (−6, 10)–(3, −8): k = 2/7 → 2 : 7"),
("Mid-point formula", "((x₁ + x₂)/2, (y₁ + y₂)/2)", "(−2, −1) and (4, 3) → (1, 1)"),
("Points of trisection", "ratios 1 : 2 and 2 : 1", "(2, −2), (−7, 4) → (−1, 0), (−4, 2)"),
("Parallelogram ABCD", "mid-point of AC = mid-point of BD", "A(1, 2), B(4, y), C(x, 6), D(3, 5) → x = 6, y = 3"),
],
"worked": [
("Find the distance of the point P(−6, 8) from the origin. (1 mark)", """
<p class="ans">OP = √[(−6)² + 8²] = √(36 + 64) = √100 = <b>10 units</b>.</p>
"""),
("Find the point on the x-axis which is equidistant from A(2, −5) and B(−2, 9). (2 marks)", """
<ol>
<li>A point on the x-axis is P(x, 0). PA = PB ⇒ PA² = PB².</li>
<li>(x − 2)² + (0 + 5)² = (x + 2)² + (0 − 9)² ⇒ x² − 4x + 4 + 25 = x² + 4x + 4 + 81.</li>
<li>−4x + 29 = 4x + 85 ⇒ −8x = 56 ⇒ x = −7.</li>
</ol>
<p class="ans">The point is <b>(−7, 0)</b>. (Check: PA² = 81 + 25 = 106; PB² = 25 + 81 = 106.)</p>
"""),
("Find the coordinates of the point which divides the join of (−1, 7) and (4, −3) in the ratio 2 : 3. (2 marks)", """
<ol>
<li>x₁ = −1, y₁ = 7, x₂ = 4, y₂ = −3, m₁ = 2, m₂ = 3.</li>
<li>x = (2 × 4 + 3 × (−1))/(2 + 3) = (8 − 3)/5 = 1.</li>
<li>y = (2 × (−3) + 3 × 7)/(2 + 3) = (−6 + 21)/5 = 3.</li>
</ol>
<p class="ans">The required point is <b>(1, 3)</b>.</p>
"""),
("Find the ratio in which the point P(4, m) divides the line segment joining A(2, 3) and B(6, −3). Hence find m. (2 marks)", """
<ol>
<li>Let the ratio be k : 1. Using x-coordinates: 4 = (6k + 2)/(k + 1).</li>
<li>4k + 4 = 6k + 2 ⇒ 2k = 2 ⇒ k = 1, so the ratio is 1 : 1 (P is the mid-point).</li>
<li>m = (3 + (−3))/2 = 0.</li>
</ol>
<p class="ans">Ratio <b>1 : 1</b>; <b>m = 0</b>.</p>
"""),
("Name the type of quadrilateral formed by the points (−1, −2), (1, 0), (−1, 2), (−3, 0), giving reasons. (3 marks)", """
<ol>
<li>Let A(−1, −2), B(1, 0), C(−1, 2), D(−3, 0).</li>
<li>AB² = (1 + 1)² + (0 + 2)² = 8; BC² = (−1 − 1)² + (2 − 0)² = 8; CD² = (−3 + 1)² + (0 − 2)² = 8; DA² = (−1 + 3)² + (−2 − 0)² = 8. So AB = BC = CD = DA = 2√2.</li>
<li>Diagonals: AC² = 0² + 4² = 16 ⇒ AC = 4; BD² = (−3 − 1)² + 0² = 16 ⇒ BD = 4.</li>
<li>All four sides are equal and the diagonals are equal.</li>
</ol>
<p class="ans">ABCD is a <b>square</b>.</p>
"""),
("Find the coordinates of the points which divide the line segment joining A(−2, 2) and B(2, 8) into four equal parts. (3 marks)", """
<ol>
<li>The three points P, Q, R divide AB in the ratios 1 : 3, 1 : 1 and 3 : 1.</li>
<li>P (1 : 3): ((1 × 2 + 3 × (−2))/4, (1 × 8 + 3 × 2)/4) = (−4/4, 14/4) = (−1, 7/2).</li>
<li>Q (mid-point): ((−2 + 2)/2, (2 + 8)/2) = (0, 5).</li>
<li>R (3 : 1): ((3 × 2 + 1 × (−2))/4, (3 × 8 + 1 × 2)/4) = (4/4, 26/4) = (1, 13/2).</li>
</ol>
<p class="ans">The points are <b>(−1, 7/2), (0, 5) and (1, 13/2)</b>.</p>
"""),
("If A(−2, −1), B(a, 0), C(4, b) and D(1, 2) are the vertices of a parallelogram ABCD, find the values of a and b. (3 marks)", """
<ol>
<li>The diagonals AC and BD of a parallelogram bisect each other, so they have the same mid-point.</li>
<li>Mid-point of AC = ((−2 + 4)/2, (−1 + b)/2) = (1, (b − 1)/2).</li>
<li>Mid-point of BD = ((a + 1)/2, (0 + 2)/2) = ((a + 1)/2, 1).</li>
<li>Equating: (a + 1)/2 = 1 ⇒ a = 1; (b − 1)/2 = 1 ⇒ b = 3.</li>
</ol>
<p class="ans"><b>a = 1, b = 3</b>.</p>
"""),
("In a school garden laid out on a grid (1 unit = 1 m), three saplings are planted at A(1, 1), B(4, 5) and C(7, 1). (a) Show that triangle ABC is isosceles and find its perimeter. (b) A tap is fixed at M, the mid-point of AC. Find M and the length of the pipe BM. (c) A lamp L is placed on AB so that AL : LB = 2 : 1. Find the coordinates of L. (d) Using (b), find the area of the triangular bed ABC. (5 marks)", """
<p><b>(a)</b></p>
<ol>
<li>AB = √[(4 − 1)² + (5 − 1)²] = √(9 + 16) = 5 m.</li>
<li>BC = √[(7 − 4)² + (1 − 5)²] = √(9 + 16) = 5 m.</li>
<li>AC = √[(7 − 1)² + (1 − 1)²] = 6 m.</li>
<li>AB = BC, so △ABC is isosceles. Perimeter = 5 + 5 + 6 = 16 m.</li>
</ol>
<p><b>(b)</b> M = ((1 + 7)/2, (1 + 1)/2) = (4, 1). BM = √[(4 − 4)² + (5 − 1)²] = 4 m.</p>
<p><b>(c)</b> L = ((2 × 4 + 1 × 1)/3, (2 × 5 + 1 × 1)/3) = (9/3, 11/3) = (3, 11/3).</p>
<p><b>(d)</b> In an isosceles triangle the median to the base is perpendicular to it (here B and M both have x = 4 while AC is horizontal), so BM is the height on base AC. Area = ½ × AC × BM = ½ × 6 × 4 = 12 m².</p>
<p class="ans">(a) isosceles, perimeter <b>16 m</b>; (b) M(4, 1), BM = <b>4 m</b>; (c) L<b>(3, 11/3)</b>; (d) area <b>12 m²</b>.</p>
"""),
],
"mistakes": [
("Mixing up the order inside the section formula", "Point dividing (4, −3), (8, 5) in 3 : 1 = ((3 × 4 + 1 × 8)/4, …) = (5, …).", "m₁ goes with the far end B: ((3 × 8 + 1 × 4)/4, (3 × 5 + 1 × (−3))/4) = (7, 3)."),
("Dropping a negative sign while squaring", "Distance (2, −3) to (10, y): (y − 3)² instead of (y + 3)².", "y − (−3) = y + 3; write every difference with brackets before squaring."),
("Keeping only one square root", "(y + 3)² = 36 ⇒ y + 3 = 6 ⇒ y = 3 only.", "y + 3 = ±6 ⇒ y = 3 or y = −9; give both unless one is ruled out."),
("Calling a rhombus a square", "“All four sides are equal, so ABCD is a square.”", "Also check the diagonals: equal diagonals ⇒ square; unequal ⇒ rhombus."),
("Wrong form of a point on an axis", "Taking a point on the x-axis as (0, y).", "On the x-axis y = 0, so (x, 0); on the y-axis x = 0, so (0, y)."),
("Not stating the ratio in its final form", "Answering k = 2/7 when the ratio is asked.", "Write the ratio as k : 1 = 2/7 : 1 = 2 : 7."),
("Pairing the wrong diagonals of a parallelogram", "Equating mid-points of AB and CD.", "The diagonals are AC and BD (vertices taken in order): mid-point of AC = mid-point of BD."),
],
"revision": [
"Quadrant signs: I (+, +), II (−, +), III (−, −), IV (+, −).",
"Point on the x-axis: (x, 0); point on the y-axis: (0, y).",
"Distance: PQ = √[(x₂ − x₁)² + (y₂ − y₁)²] — comes from the Pythagoras theorem.",
"Distance from origin: √(x² + y²).",
"Distance is never negative; but an unknown coordinate from a distance usually has two values (±).",
"Collinear: sum of the two smaller distances = the largest distance.",
"Square: 4 equal sides + equal diagonals. Rhombus: 4 equal sides, unequal diagonals.",
"Rectangle: opposite sides equal + equal diagonals. Parallelogram: opposite sides equal, or diagonals share a mid-point.",
"Right triangle: check the converse of Pythagoras with squared sides.",
"Equidistant point: set PA² = PB²; the squares cancel and a linear equation remains.",
"Section formula: ((m₁x₂ + m₂x₁)/(m₁ + m₂), (m₁y₂ + m₂y₁)/(m₁ + m₂)).",
"Section formula is proved using similar triangles (AA).",
"Mid-point: ((x₁ + x₂)/2, (y₁ + y₂)/2).",
"Unknown ratio → take k : 1; axis division → put y = 0 (x-axis) or x = 0 (y-axis).",
"Trisection: ratios 1 : 2 and 2 : 1; four equal parts: 1 : 3, 1 : 1, 3 : 1.",
"Area of triangle by coordinates is deleted from the 2026–27 syllabus.",
],
"practice": [
("cbse-class-10-maths-standard-mock-tests.html", "Class 10 Mathematics Standard mock tests"),
("cbse-class-10-maths-basic-mock-tests.html", "Class 10 Mathematics Basic mock tests"),
("virtual-labs/mathematics/04-coordinate-geometry-distance-explorer.html", "Virtual lab: distance formula on graph paper"),
("virtual-labs/mathematics/05-section-formula-midpoint-lab.html", "Virtual lab: section formula and mid-point"),
("formula-board/", "Formula Board revision cards"),
],
}
