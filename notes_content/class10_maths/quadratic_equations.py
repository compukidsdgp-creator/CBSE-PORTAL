"""Class 10 Mathematics — Chapter 4: Quadratic Equations (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "quadratic-equations",
"class": "10", "subject": "Mathematics", "subject_slug": "maths", "number": 4,
"title": "Quadratic Equations",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-09",
"unit": "Unit II · Algebra",
"description": "CBSE Class 10 Maths Chapter 4 notes: standard form of a quadratic equation, solving by factorisation and by the quadratic formula, the discriminant and nature of roots, and word problems on area, speed, age and time — with accurate graphs, solved board questions and common mistakes.",
"glance": """
<p>A quadratic equation is a polynomial equation of degree 2, written in standard form as <b>ax² + bx + c = 0 with a ≠ 0</b>. Its <b>roots</b> are the values of x that satisfy it — the same numbers as the zeros of the quadratic polynomial ax² + bx + c, and the points where the parabola y = ax² + bx + c meets the x-axis. You will solve quadratics by <b>splitting the middle term</b> and by the <b>quadratic formula</b>, use the <b>discriminant D = b² − 4ac</b> to find the nature of the roots without solving, and turn everyday situations into quadratic equations. The chapter is the same for Standard and Basic.</p>
<ul>
  <li>Checking whether an equation is quadratic (expand and simplify first).</li>
  <li>Solving by factorisation, including equations with surds such as √2 or √3.</li>
  <li>Using x = [−b ± √(b² − 4ac)] / 2a and stating the nature of roots from D.</li>
  <li>Finding k when the roots are equal (D = 0) or real (D ≥ 0).</li>
  <li>Word problems — area, speed–time, numbers, ages, pipes — with inadmissible roots rejected.</li>
</ul>
""",
"concepts": [
("What is a quadratic equation?", """
<p>A <b>quadratic equation</b> in the variable x is an equation that can be written as</p>
<p class="eq">ax² + bx + c = 0,   where a, b, c are real numbers and a ≠ 0</p>
<p>This is its <b>standard form</b>. In other words, a quadratic equation is p(x) = 0 where p(x) is a polynomial of degree 2. The condition a ≠ 0 is essential: if a = 0 the x² term disappears and the equation becomes linear. b or c may be zero — x² − 9 = 0 (b = 0) and 3x² − 5x = 0 (c = 0) are both quadratic.</p>
<p>Quadratics arise whenever unknowns are multiplied, as in length × breadth = area. A charitable trust plans a rectangular prayer hall whose length is one metre more than twice its breadth, with floor area 300 m². If the breadth is b m, the length is (2b + 1) m, so b(2b + 1) = 300, i.e. <b>2b² + b − 300 = 0</b> (Fig. 3). Such problems are ancient: the Babylonians solved them, and Brahmagupta and Sridharacharya in India gave rules for solving ax² + bx = c.</p>
"""),
("Checking whether an equation is quadratic", """
<p>An equation may not <i>look</i> quadratic until it is simplified. <b>Expand both sides, bring every term to the left, collect like terms</b>, then look at the highest power of x that survives.</p>
<ul>
  <li>(x − 2)² + 1 = 2x − 3 ⇒ x² − 4x + 5 = 2x − 3 ⇒ <b>x² − 6x + 8 = 0</b>: quadratic.</li>
  <li>x(x + 1) + 8 = (x + 2)(x − 2) ⇒ x² + x + 8 = x² − 4 ⇒ <b>x + 12 = 0</b>: the x² terms cancel, so it is <b>not</b> quadratic (it is linear).</li>
  <li>x(2x + 3) = x² + 1 ⇒ <b>x² + 3x − 1 = 0</b>: quadratic.</li>
  <li>(x + 2)³ = x³ − 4 ⇒ x³ + 6x² + 12x + 8 = x³ − 4 ⇒ <b>6x² + 12x + 12 = 0</b>: the x³ terms cancel, so it <b>is</b> quadratic even though cubes appear.</li>
</ul>
"""),
("Representing situations as quadratic equations", """
<p>To “represent the situation mathematically”, let one unknown be x, express the others through it, and write the condition in standard form.</p>
<p><b>Marbles.</b> John and Jivanti together have 45 marbles; each loses 5, and the product of the numbers left is 124. If John has x marbles, Jivanti has 45 − x. After losing 5 each: (x − 5)(40 − x) = 124 ⇒ −x² + 45x − 200 = 124 ⇒ <b>x² − 45x + 324 = 0</b>.</p>
<p><b>Toys.</b> A cottage industry finds that the cost of making each toy (in ₹) is 55 minus the number of toys made in a day. On a day when the total cost is ₹750, if x toys are made: x(55 − x) = 750 ⇒ <b>x² − 55x + 750 = 0</b>.</p>
"""),
("Roots of a quadratic equation", """
<p>A real number α is a <b>root</b> (solution) of ax² + bx + c = 0 if aα² + bα + c = 0 — that is, α satisfies the equation. So the roots of ax² + bx + c = 0 are exactly the <b>zeros</b> of the polynomial ax² + bx + c. For example, x = 3 is a root of x² − 2x − 3 = 0 since 9 − 6 − 3 = 0.</p>
<p>Geometrically, the roots are the x-coordinates of the points where the parabola y = ax² + bx + c meets the x-axis (Fig. 1). A quadratic polynomial has at most two zeros, so <b>a quadratic equation has at most two roots</b>.</p>
"""),
("Solution by factorisation (splitting the middle term)", """
<p>If ax² + bx + c can be written as a product of two linear factors, each factor set equal to zero gives a root, because a product is zero only when one of its factors is zero. To split the middle term, find two numbers whose <b>product is a × c</b> and whose <b>sum is b</b>.</p>
<p><b>Example 1.</b> 2x² − 5x + 3 = 0. Here ac = 6 and b = −5, so use −2 and −3:</p>
<p class="eq">2x² − 2x − 3x + 3 = 2x(x − 1) − 3(x − 1) = (2x − 3)(x − 1) = 0 ⇒ x = 3/2 or x = 1</p>
<p><b>Example 2.</b> 6x² − x − 2 = 0. ac = −12, b = −1: use −4 and 3. 6x² + 3x − 4x − 2 = 3x(2x + 1) − 2(2x + 1) = (3x − 2)(2x + 1) = 0 ⇒ x = 2/3 or x = −1/2.</p>
<p><b>Example 3 (surds).</b> 3x² − 2√6 x + 2 = 0. ac = 6, b = −2√6: use −√6 and −√6. 3x² − √6 x − √6 x + 2 = √3 x(√3 x − √2) − √2(√3 x − √2) = (√3 x − √2)² = 0, so x = √2/√3 = √(2/3) twice — the roots are <b>equal</b>.</p>
<p><b>Prayer hall.</b> 2b² + b − 300 = 0: ac = −600, b = 1, use 25 and −24. 2b² − 24b + 25b − 300 = 2b(b − 12) + 25(b − 12) = (b − 12)(2b + 25) = 0, so b = 12 or b = −25/2. A breadth cannot be negative, so <b>breadth = 12 m, length = 2(12) + 1 = 25 m</b>.</p>
"""),
("The quadratic formula", """
<p>Not every quadratic factorises neatly. For any quadratic equation ax² + bx + c = 0 with <b>b² − 4ac ≥ 0</b>, the roots are given by the <b>quadratic formula</b>:</p>
<p class="eq">x = [−b ± √(b² − 4ac)] / 2a</p>
<p>The ± gives two roots, [−b + √(b² − 4ac)]/2a and [−b − √(b² − 4ac)]/2a. Write a, b, c with their signs, work out b² − 4ac first, and divide the <b>whole</b> numerator by 2a.</p>
<p><b>Example.</b> x² + 7x − 60 = 0: a = 1, b = 7, c = −60, so b² − 4ac = 49 + 240 = 289 = 17². x = (−7 ± 17)/2, i.e. x = 5 or x = −12. If b² − 4ac &lt; 0, the square root of a negative number is not a real number, so the equation has <b>no real roots</b> and the formula cannot be used to find real solutions.</p>
"""),
("Discriminant and the nature of roots", """
<p>The expression under the square root decides what kind of roots the equation has, so it is called the <b>discriminant</b>:</p>
<p class="eq">D = b² − 4ac</p>
<ol>
  <li><b>D &gt; 0</b> — two <b>distinct real roots</b>, [−b + √D]/2a and [−b − √D]/2a. The parabola cuts the x-axis at two points.</li>
  <li><b>D = 0</b> — two <b>equal real roots</b>, each equal to <b>−b/2a</b> (the ±√D part vanishes). The parabola touches the x-axis at one point.</li>
  <li><b>D &lt; 0</b> — <b>no real roots</b>. The parabola does not meet the x-axis at all.</li>
</ol>
<p>Fig. 2 shows the three cases side by side. You can therefore state the nature of the roots <b>without solving</b>:</p>
<ul>
  <li>2x² − 4x + 3 = 0: D = 16 − 24 = −8 &lt; 0 ⇒ no real roots.</li>
  <li>3x² − 2x + 1/3 = 0: D = 4 − 4(3)(1/3) = 0 ⇒ two equal real roots, each −b/2a = 2/6 = 1/3.</li>
</ul>
<p>“Real roots” (D ≥ 0) includes both the distinct and the equal cases.</p>
"""),
("Using the discriminant: finding k and testing situations", """
<p><b>Finding an unknown coefficient.</b> If a question says “equal roots”, put D = 0; for “real roots”, D ≥ 0; for “no real roots”, D &lt; 0. For kx(x − 2) + 6 = 0, i.e. kx² − 2kx + 6 = 0: D = 4k² − 24k = 4k(k − 6) = 0 gives k = 0 or k = 6. But k = 0 makes the x² coefficient zero, so <b>k = 6</b>. Always check that a ≠ 0 for the value you keep.</p>
<p><b>Is the situation possible?</b> A pole is to be fixed on the boundary of a circular park of diameter 13 m so that the difference of its distances from two gates A and B, at the ends of a diameter, is 7 m (Fig. 4). Let PB = x m, so PA = (x + 7) m. Since AB is a diameter, ∠APB = 90° (angle in a semicircle), and Pythagoras gives</p>
<p class="eq">x² + (x + 7)² = 13² ⇒ 2x² + 14x − 120 = 0 ⇒ x² + 7x − 60 = 0</p>
<p>D = 49 + 240 = 289 &gt; 0, so real roots exist and the pole <b>can</b> be placed. Solving, x = 5 or −12; distance cannot be negative, so the pole is <b>5 m from gate B and 12 m from gate A</b>.</p>
"""),
("Solving word problems: a board-answer routine", """
<ol>
  <li><b>Let</b> the unknown be x and state its unit (“Let the speed of the train be x km/h”).</li>
  <li><b>Express</b> every other quantity in terms of x, using the relations speed = distance ÷ time, area = length × breadth, work done in 1 hour = 1 ÷ (time to finish).</li>
  <li><b>Form</b> the equation from the condition and reduce it to ax² + bx + c = 0 (clear fractions by multiplying through by the LCM).</li>
  <li><b>Solve</b> by factorisation or by the formula.</li>
  <li><b>Reject</b> any root that is impossible in context — a negative length, speed, age or number of items, or a value that makes another quantity negative — and <b>say why</b>.</li>
  <li><b>Answer</b> in words with units, and check against the original condition.</li>
</ol>
<p>Common types: numbers, ages, speed–time, two taps filling a tank, and areas of rectangles and right triangles. Equations reducible to quadratic form are not in the 2026–27 syllabus.</p>
"""),
],
"diagrams": [
("roots-graph", "Graph of y = x² − 2x − 3: the parabola cuts the x-axis at A(−1, 0) and B(3, 0), so the roots of x² − 2x − 3 = 0 are −1 and 3.", """
<svg viewBox="0 0 500 400" role="img" aria-labelledby="t-qroot" xmlns="http://www.w3.org/2000/svg">
<title id="t-qroot">Graph of y = x squared minus 2x minus 3, cutting the x-axis at minus 1 and 3, the roots of x squared minus 2x minus 3 = 0</title>
<g stroke="#e5e7eb" stroke-width="1"><line x1="75.0" y1="30" x2="75.0" y2="360"/><line x1="133.3" y1="30" x2="133.3" y2="360"/><line x1="191.7" y1="30" x2="191.7" y2="360"/><line x1="250.0" y1="30" x2="250.0" y2="360"/><line x1="308.3" y1="30" x2="308.3" y2="360"/><line x1="366.7" y1="30" x2="366.7" y2="360"/><line x1="425.0" y1="30" x2="425.0" y2="360"/><line x1="40" y1="335.1" x2="460" y2="335.1"/><line x1="40" y1="304.0" x2="460" y2="304.0"/><line x1="40" y1="272.8" x2="460" y2="272.8"/><line x1="40" y1="241.7" x2="460" y2="241.7"/><line x1="40" y1="210.6" x2="460" y2="210.6"/><line x1="40" y1="179.4" x2="460" y2="179.4"/><line x1="40" y1="148.3" x2="460" y2="148.3"/><line x1="40" y1="117.2" x2="460" y2="117.2"/><line x1="40" y1="86.0" x2="460" y2="86.0"/><line x1="40" y1="54.9" x2="460" y2="54.9"/></g><g stroke="#374151" stroke-width="1.6"><line x1="36" y1="210.6" x2="464" y2="210.6"/><line x1="191.7" y1="364" x2="191.7" y2="26"/></g><path d="M468 210.6 l-8 -4 v8z" fill="#374151"/><path d="M191.7 22 l-4 8 h8z" fill="#374151"/><g font-family="Inter,Segoe UI,sans-serif" font-size="13" font-style="italic" fill="#374151"><text x="462" y="227.6">x</text><text x="198.7" y="32">y</text></g><g font-family="Inter,Segoe UI,sans-serif" font-size="11" fill="#6b7280" text-anchor="middle"><text x="75.0" y="224.6">−2</text><text x="250.0" y="224.6">1</text><text x="308.3" y="224.6">2</text><text x="425.0" y="224.6">4</text><text x="183.7" y="339.1" text-anchor="end">−4</text><text x="183.7" y="308.0" text-anchor="end">−3</text><text x="183.7" y="276.8" text-anchor="end">−2</text><text x="183.7" y="245.7" text-anchor="end">−1</text><text x="183.7" y="183.4" text-anchor="end">1</text><text x="183.7" y="152.3" text-anchor="end">2</text><text x="183.7" y="121.2" text-anchor="end">3</text><text x="183.7" y="90.0" text-anchor="end">4</text><text x="183.7" y="58.9" text-anchor="end">5</text><text x="184.7" y="224.6" text-anchor="end">O</text></g>
<path d="M68.6 33.9 L70.8 41.4 L73.1 48.8 L75.4 56.1 L77.6 63.3 L79.9 70.4 L82.2 77.4 L84.4 84.3 L86.7 91.1 L89.0 97.8 L91.2 104.5 L93.5 111.0 L95.8 117.5 L98.0 123.8 L100.3 130.1 L102.6 136.2 L104.8 142.3 L107.1 148.3 L109.4 154.2 L111.6 160.0 L113.9 165.7 L116.2 171.3 L118.5 176.8 L120.7 182.2 L123.0 187.5 L125.3 192.7 L127.5 197.9 L129.8 202.9 L132.1 207.8 L134.3 212.7 L136.6 217.4 L138.9 222.1 L141.1 226.7 L143.4 231.1 L145.7 235.5 L147.9 239.8 L150.2 244.0 L152.5 248.1 L154.7 252.1 L157.0 256.0 L159.3 259.8 L161.5 263.5 L163.8 267.1 L166.1 270.7 L168.3 274.1 L170.6 277.4 L172.9 280.7 L175.2 283.8 L177.4 286.9 L179.7 289.9 L182.0 292.7 L184.2 295.5 L186.5 298.2 L188.8 300.8 L191.0 303.3 L193.3 305.7 L195.6 308.0 L197.8 310.2 L200.1 312.3 L202.4 314.3 L204.6 316.3 L206.9 318.1 L209.2 319.8 L211.4 321.5 L213.7 323.0 L216.0 324.5 L218.2 325.9 L220.5 327.1 L222.8 328.3 L225.1 329.4 L227.3 330.4 L229.6 331.3 L231.9 332.1 L234.1 332.8 L236.4 333.4 L238.7 333.9 L240.9 334.3 L243.2 334.7 L245.5 334.9 L247.7 335.0 L250.0 335.1 L252.3 335.0 L254.5 334.9 L256.8 334.7 L259.1 334.3 L261.3 333.9 L263.6 333.4 L265.9 332.8 L268.1 332.1 L270.4 331.3 L272.7 330.4 L274.9 329.4 L277.2 328.3 L279.5 327.1 L281.8 325.9 L284.0 324.5 L286.3 323.0 L288.6 321.5 L290.8 319.8 L293.1 318.1 L295.4 316.3 L297.6 314.3 L299.9 312.3 L302.2 310.2 L304.4 308.0 L306.7 305.7 L309.0 303.3 L311.2 300.8 L313.5 298.2 L315.8 295.5 L318.0 292.7 L320.3 289.9 L322.6 286.9 L324.8 283.8 L327.1 280.7 L329.4 277.4 L331.7 274.1 L333.9 270.7 L336.2 267.1 L338.5 263.5 L340.7 259.8 L343.0 256.0 L345.3 252.1 L347.5 248.1 L349.8 244.0 L352.1 239.8 L354.3 235.5 L356.6 231.1 L358.9 226.7 L361.1 222.1 L363.4 217.4 L365.7 212.7 L367.9 207.8 L370.2 202.9 L372.5 197.9 L374.7 192.7 L377.0 187.5 L379.3 182.2 L381.5 176.8 L383.8 171.3 L386.1 165.7 L388.4 160.0 L390.6 154.2 L392.9 148.3 L395.2 142.3 L397.4 136.2 L399.7 130.1 L402.0 123.8 L404.2 117.5 L406.5 111.0 L408.8 104.5 L411.0 97.8 L413.3 91.1 L415.6 84.3 L417.8 77.4 L420.1 70.4 L422.4 63.3 L424.6 56.1 L426.9 48.8 L429.2 41.4 L431.4 33.9" fill="none" stroke="#1d4ed8" stroke-width="2.6" stroke-linejoin="round"/>
<line x1="250.0" y1="36.2" x2="250.0" y2="335.1" stroke="#6b7280" stroke-width="1.2" stroke-dasharray="5 4"/>
<circle cx="75.0" cy="54.9" r="3.5" fill="#fff7d6" stroke="#1d4ed8" stroke-width="2.2"/>
<circle cx="191.7" cy="304.0" r="3.5" fill="#fff7d6" stroke="#1d4ed8" stroke-width="2.2"/>
<circle cx="308.3" cy="304.0" r="3.5" fill="#fff7d6" stroke="#1d4ed8" stroke-width="2.2"/>
<circle cx="425.0" cy="54.9" r="3.5" fill="#fff7d6" stroke="#1d4ed8" stroke-width="2.2"/>
<circle cx="133.3" cy="210.6" r="5" fill="#fff7d6" stroke="#c9a227" stroke-width="2.2"/>
<circle cx="366.7" cy="210.6" r="5" fill="#fff7d6" stroke="#c9a227" stroke-width="2.2"/>
<circle cx="250.0" cy="335.1" r="4.5" fill="#fff7d6" stroke="#15803d" stroke-width="2.2"/>
<text x="125.3" y="200.6" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="end" fill="#7a5c00" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">A(−1, 0)</text>
<text x="382.7" y="200.6" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="start" fill="#7a5c00" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">B(3, 0)</text>
<text x="259.0" y="353.1" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="start" fill="#15803d" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">lowest point (1, −4)</text>
<text x="83.0" y="58.9" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="start" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">(−2, 5)</text>
<text x="417.0" y="58.9" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="end" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">(4, 5)</text>
<text x="163.7" y="308.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="end" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">(0, −3)</text>
<text x="316.3" y="308.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="start" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">(2, −3)</text>
<text x="256.0" y="47.1" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="start" fill="#6b7280" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">x = 1</text>
<rect x="171.3" y="68.9" width="157.5" height="113.6" rx="8" fill="#ffffff" stroke="#c7d2e5" stroke-width="1.2"/>
<text x="250.0" y="87.6" font-family="Inter,Segoe UI,sans-serif" font-size="15" text-anchor="middle" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700" font-style="italic">x² − 2x − 3 = 0</text>
<text x="250.0" y="115.6" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">(x + 1)(x − 3) = 0</text>
<text x="250.0" y="143.6" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="middle" fill="#7a5c00" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">roots: −1 and 3</text>
<text x="250.0" y="170.1" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#6b7280" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">= x-intercepts of the graph</text>
</svg>
"""),
("nature-of-roots", "The discriminant decides the picture: D > 0 — the parabola cuts the x-axis twice; D = 0 — it touches once (equal roots); D < 0 — it never meets the x-axis (no real roots).", """
<svg viewBox="0 0 540 330" role="img" aria-labelledby="t-qnat" xmlns="http://www.w3.org/2000/svg">
<title id="t-qnat">Nature of roots from the discriminant: D greater than 0 gives two distinct real roots, D equal to 0 gives two equal roots, D less than 0 gives no real roots</title>
<text x="95.0" y="24.0" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="middle" fill="#1a3a6b" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">D > 0</text>
<g stroke="#e5e7eb" stroke-width="1"><line x1="41.4" y1="46" x2="41.4" y2="216"/><line x1="68.2" y1="46" x2="68.2" y2="216"/><line x1="95.0" y1="46" x2="95.0" y2="216"/><line x1="121.8" y1="46" x2="121.8" y2="216"/><line x1="148.6" y1="46" x2="148.6" y2="216"/><line x1="20" y1="201.8" x2="170" y2="201.8"/><line x1="20" y1="178.2" x2="170" y2="178.2"/><line x1="20" y1="154.6" x2="170" y2="154.6"/><line x1="20" y1="131.0" x2="170" y2="131.0"/><line x1="20" y1="107.4" x2="170" y2="107.4"/><line x1="20" y1="83.8" x2="170" y2="83.8"/><line x1="20" y1="60.2" x2="170" y2="60.2"/></g><g stroke="#374151" stroke-width="1.6"><line x1="16" y1="178.2" x2="174" y2="178.2"/><line x1="41.4" y1="220" x2="41.4" y2="42"/></g><path d="M178 178.2 l-8 -4 v8z" fill="#374151"/><path d="M41.4 38 l-4 8 h8z" fill="#374151"/><g font-family="Inter,Segoe UI,sans-serif" font-size="13" font-style="italic" fill="#374151"><text x="172" y="195.2">x</text><text x="48.4" y="48">y</text></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="10" fill="#6b7280" text-anchor="middle"><text x="68.2" y="191.2">1</text><text x="95.0" y="191.2">2</text><text x="121.8" y="191.2">3</text><text x="148.6" y="191.2">4</text></g>
<path d="M26.5 47.2 L27.3 51.1 L28.2 54.8 L29.0 58.6 L29.9 62.3 L30.7 65.9 L31.6 69.5 L32.5 73.1 L33.3 76.6 L34.2 80.0 L35.0 83.5 L35.9 86.8 L36.7 90.1 L37.6 93.4 L38.4 96.6 L39.3 99.8 L40.2 102.9 L41.0 105.9 L41.9 109.0 L42.7 111.9 L43.6 114.9 L44.4 117.7 L45.3 120.6 L46.2 123.3 L47.0 126.1 L47.9 128.8 L48.7 131.4 L49.6 134.0 L50.4 136.5 L51.3 139.0 L52.2 141.4 L53.0 143.8 L53.9 146.2 L54.7 148.5 L55.6 150.7 L56.4 152.9 L57.3 155.1 L58.2 157.2 L59.0 159.2 L59.9 161.2 L60.7 163.2 L61.6 165.1 L62.4 166.9 L63.3 168.8 L64.2 170.5 L65.0 172.2 L65.9 173.9 L66.7 175.5 L67.6 177.1 L68.4 178.6 L69.3 180.1 L70.2 181.5 L71.0 182.9 L71.9 184.2 L72.7 185.5 L73.6 186.7 L74.4 187.9 L75.3 189.1 L76.1 190.1 L77.0 191.2 L77.9 192.2 L78.7 193.1 L79.6 194.0 L80.4 194.9 L81.3 195.6 L82.1 196.4 L83.0 197.1 L83.9 197.8 L84.7 198.4 L85.6 198.9 L86.4 199.4 L87.3 199.9 L88.1 200.3 L89.0 200.6 L89.9 201.0 L90.7 201.2 L91.6 201.4 L92.4 201.6 L93.3 201.7 L94.1 201.8 L95.0 201.8 L95.9 201.8 L96.7 201.7 L97.6 201.6 L98.4 201.4 L99.3 201.2 L100.1 201.0 L101.0 200.6 L101.9 200.3 L102.7 199.9 L103.6 199.4 L104.4 198.9 L105.3 198.4 L106.1 197.8 L107.0 197.1 L107.9 196.4 L108.7 195.6 L109.6 194.9 L110.4 194.0 L111.3 193.1 L112.1 192.2 L113.0 191.2 L113.9 190.1 L114.7 189.1 L115.6 187.9 L116.4 186.7 L117.3 185.5 L118.1 184.2 L119.0 182.9 L119.8 181.5 L120.7 180.1 L121.6 178.6 L122.4 177.1 L123.3 175.5 L124.1 173.9 L125.0 172.2 L125.8 170.5 L126.7 168.8 L127.6 166.9 L128.4 165.1 L129.3 163.2 L130.1 161.2 L131.0 159.2 L131.8 157.2 L132.7 155.1 L133.6 152.9 L134.4 150.7 L135.3 148.5 L136.1 146.2 L137.0 143.8 L137.8 141.4 L138.7 139.0 L139.6 136.5 L140.4 134.0 L141.3 131.4 L142.1 128.8 L143.0 126.1 L143.8 123.3 L144.7 120.6 L145.6 117.7 L146.4 114.9 L147.3 111.9 L148.1 109.0 L149.0 105.9 L149.8 102.9 L150.7 99.8 L151.6 96.6 L152.4 93.4 L153.3 90.1 L154.1 86.8 L155.0 83.5 L155.8 80.0 L156.7 76.6 L157.5 73.1 L158.4 69.5 L159.3 65.9 L160.1 62.3 L161.0 58.6 L161.8 54.8 L162.7 51.1 L163.5 47.2" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round"/>
<circle cx="68.2" cy="178.2" r="4.5" fill="#fff7d6" stroke="#c9a227" stroke-width="2.2"/>
<circle cx="121.8" cy="178.2" r="4.5" fill="#fff7d6" stroke="#c9a227" stroke-width="2.2"/>
<text x="95.0" y="240.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700" font-style="italic">x² − 4x + 3 = 0</text>
<text x="95.0" y="260.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">D = 16 − 12 = 4</text>
<text x="95.0" y="282.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#7a5c00" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">two distinct real roots</text>
<text x="95.0" y="300.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#6b7280" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">roots: 1 and 3</text>
<text x="271.0" y="24.0" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="middle" fill="#1a3a6b" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">D = 0</text>
<g stroke="#e5e7eb" stroke-width="1"><line x1="217.4" y1="46" x2="217.4" y2="216"/><line x1="244.2" y1="46" x2="244.2" y2="216"/><line x1="271.0" y1="46" x2="271.0" y2="216"/><line x1="297.8" y1="46" x2="297.8" y2="216"/><line x1="324.6" y1="46" x2="324.6" y2="216"/><line x1="196" y1="201.8" x2="346" y2="201.8"/><line x1="196" y1="178.2" x2="346" y2="178.2"/><line x1="196" y1="154.6" x2="346" y2="154.6"/><line x1="196" y1="131.0" x2="346" y2="131.0"/><line x1="196" y1="107.4" x2="346" y2="107.4"/><line x1="196" y1="83.8" x2="346" y2="83.8"/><line x1="196" y1="60.2" x2="346" y2="60.2"/></g><g stroke="#374151" stroke-width="1.6"><line x1="192" y1="178.2" x2="350" y2="178.2"/><line x1="217.4" y1="220" x2="217.4" y2="42"/></g><path d="M354 178.2 l-8 -4 v8z" fill="#374151"/><path d="M217.4 38 l-4 8 h8z" fill="#374151"/><g font-family="Inter,Segoe UI,sans-serif" font-size="13" font-style="italic" fill="#374151"><text x="348" y="195.2">x</text><text x="224.4" y="48">y</text></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="10" fill="#6b7280" text-anchor="middle"><text x="244.2" y="191.2">1</text><text x="271.0" y="191.2">2</text><text x="297.8" y="191.2">3</text><text x="324.6" y="191.2">4</text></g>
<path d="M207.9 47.1 L208.7 50.4 L209.5 53.6 L210.2 56.8 L211.0 59.9 L211.8 63.0 L212.6 66.0 L213.4 69.1 L214.2 72.0 L215.0 75.0 L215.8 77.8 L216.6 80.7 L217.3 83.5 L218.1 86.3 L218.9 89.0 L219.7 91.7 L220.5 94.3 L221.3 96.9 L222.1 99.5 L222.9 102.0 L223.7 104.5 L224.4 106.9 L225.2 109.3 L226.0 111.7 L226.8 114.0 L227.6 116.3 L228.4 118.5 L229.2 120.7 L230.0 122.8 L230.8 124.9 L231.6 127.0 L232.3 129.0 L233.1 131.0 L233.9 133.0 L234.7 134.9 L235.5 136.7 L236.3 138.6 L237.1 140.3 L237.9 142.1 L238.7 143.8 L239.4 145.4 L240.2 147.1 L241.0 148.6 L241.8 150.2 L242.6 151.7 L243.4 153.1 L244.2 154.5 L245.0 155.9 L245.8 157.2 L246.5 158.5 L247.3 159.8 L248.1 161.0 L248.9 162.2 L249.7 163.3 L250.5 164.4 L251.3 165.4 L252.1 166.4 L252.9 167.4 L253.6 168.3 L254.4 169.2 L255.2 170.0 L256.0 170.8 L256.8 171.6 L257.6 172.3 L258.4 173.0 L259.2 173.6 L260.0 174.2 L260.7 174.8 L261.5 175.3 L262.3 175.7 L263.1 176.2 L263.9 176.6 L264.7 176.9 L265.5 177.2 L266.3 177.5 L267.1 177.7 L267.8 177.9 L268.6 178.0 L269.4 178.1 L270.2 178.2 L271.0 178.2 L271.8 178.2 L272.6 178.1 L273.4 178.0 L274.2 177.9 L274.9 177.7 L275.7 177.5 L276.5 177.2 L277.3 176.9 L278.1 176.6 L278.9 176.2 L279.7 175.7 L280.5 175.3 L281.3 174.8 L282.0 174.2 L282.8 173.6 L283.6 173.0 L284.4 172.3 L285.2 171.6 L286.0 170.8 L286.8 170.0 L287.6 169.2 L288.4 168.3 L289.1 167.4 L289.9 166.4 L290.7 165.4 L291.5 164.4 L292.3 163.3 L293.1 162.2 L293.9 161.0 L294.7 159.8 L295.5 158.5 L296.2 157.2 L297.0 155.9 L297.8 154.5 L298.6 153.1 L299.4 151.7 L300.2 150.2 L301.0 148.6 L301.8 147.1 L302.6 145.4 L303.3 143.8 L304.1 142.1 L304.9 140.3 L305.7 138.6 L306.5 136.7 L307.3 134.9 L308.1 133.0 L308.9 131.0 L309.7 129.0 L310.4 127.0 L311.2 124.9 L312.0 122.8 L312.8 120.7 L313.6 118.5 L314.4 116.3 L315.2 114.0 L316.0 111.7 L316.8 109.3 L317.6 106.9 L318.3 104.5 L319.1 102.0 L319.9 99.5 L320.7 96.9 L321.5 94.3 L322.3 91.7 L323.1 89.0 L323.9 86.3 L324.7 83.5 L325.4 80.7 L326.2 77.8 L327.0 75.0 L327.8 72.0 L328.6 69.1 L329.4 66.0 L330.2 63.0 L331.0 59.9 L331.8 56.8 L332.5 53.6 L333.3 50.4 L334.1 47.1" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round"/>
<circle cx="271.0" cy="178.2" r="4.5" fill="#fff7d6" stroke="#c9a227" stroke-width="2.2"/>
<text x="271.0" y="240.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700" font-style="italic">x² − 4x + 4 = 0</text>
<text x="271.0" y="260.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">D = 16 − 16 = 0</text>
<text x="271.0" y="282.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#7a5c00" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">two equal real roots</text>
<text x="271.0" y="300.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#6b7280" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">roots: 2 and 2</text>
<text x="447.0" y="24.0" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="middle" fill="#1a3a6b" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">D < 0</text>
<g stroke="#e5e7eb" stroke-width="1"><line x1="393.4" y1="46" x2="393.4" y2="216"/><line x1="420.2" y1="46" x2="420.2" y2="216"/><line x1="447.0" y1="46" x2="447.0" y2="216"/><line x1="473.8" y1="46" x2="473.8" y2="216"/><line x1="500.6" y1="46" x2="500.6" y2="216"/><line x1="372" y1="201.8" x2="522" y2="201.8"/><line x1="372" y1="178.2" x2="522" y2="178.2"/><line x1="372" y1="154.6" x2="522" y2="154.6"/><line x1="372" y1="131.0" x2="522" y2="131.0"/><line x1="372" y1="107.4" x2="522" y2="107.4"/><line x1="372" y1="83.8" x2="522" y2="83.8"/><line x1="372" y1="60.2" x2="522" y2="60.2"/></g><g stroke="#374151" stroke-width="1.6"><line x1="368" y1="178.2" x2="526" y2="178.2"/><line x1="393.4" y1="220" x2="393.4" y2="42"/></g><path d="M530 178.2 l-8 -4 v8z" fill="#374151"/><path d="M393.4 38 l-4 8 h8z" fill="#374151"/><g font-family="Inter,Segoe UI,sans-serif" font-size="13" font-style="italic" fill="#374151"><text x="524" y="195.2">x</text><text x="400.4" y="48">y</text></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="10" fill="#6b7280" text-anchor="middle"><text x="420.2" y="191.2">1</text><text x="447.0" y="191.2">2</text><text x="473.8" y="191.2">3</text><text x="500.6" y="191.2">4</text></g>
<path d="M389.8 47.0 L390.5 49.7 L391.2 52.3 L392.0 54.9 L392.7 57.5 L393.4 60.0 L394.1 62.5 L394.8 65.0 L395.5 67.5 L396.3 69.9 L397.0 72.2 L397.7 74.6 L398.4 76.9 L399.1 79.1 L399.8 81.4 L400.5 83.6 L401.3 85.7 L402.0 87.9 L402.7 90.0 L403.4 92.1 L404.1 94.1 L404.8 96.1 L405.5 98.1 L406.3 100.0 L407.0 101.9 L407.7 103.8 L408.4 105.6 L409.1 107.4 L409.8 109.1 L410.5 110.9 L411.3 112.6 L412.0 114.2 L412.7 115.9 L413.4 117.5 L414.1 119.0 L414.8 120.6 L415.6 122.1 L416.3 123.5 L417.0 125.0 L417.7 126.3 L418.4 127.7 L419.1 129.0 L419.8 130.3 L420.6 131.6 L421.3 132.8 L422.0 134.0 L422.7 135.2 L423.4 136.3 L424.1 137.4 L424.8 138.5 L425.6 139.5 L426.3 140.5 L427.0 141.4 L427.7 142.4 L428.4 143.2 L429.1 144.1 L429.8 144.9 L430.6 145.7 L431.3 146.5 L432.0 147.2 L432.7 147.9 L433.4 148.5 L434.1 149.2 L434.8 149.8 L435.6 150.3 L436.3 150.8 L437.0 151.3 L437.7 151.8 L438.4 152.2 L439.1 152.6 L439.9 152.9 L440.6 153.2 L441.3 153.5 L442.0 153.8 L442.7 154.0 L443.4 154.2 L444.1 154.3 L444.9 154.5 L445.6 154.5 L446.3 154.6 L447.0 154.6 L447.7 154.6 L448.4 154.5 L449.1 154.5 L449.9 154.3 L450.6 154.2 L451.3 154.0 L452.0 153.8 L452.7 153.5 L453.4 153.2 L454.1 152.9 L454.9 152.6 L455.6 152.2 L456.3 151.8 L457.0 151.3 L457.7 150.8 L458.4 150.3 L459.2 149.8 L459.9 149.2 L460.6 148.5 L461.3 147.9 L462.0 147.2 L462.7 146.5 L463.4 145.7 L464.2 144.9 L464.9 144.1 L465.6 143.2 L466.3 142.4 L467.0 141.4 L467.7 140.5 L468.4 139.5 L469.2 138.5 L469.9 137.4 L470.6 136.3 L471.3 135.2 L472.0 134.0 L472.7 132.8 L473.4 131.6 L474.2 130.3 L474.9 129.0 L475.6 127.7 L476.3 126.3 L477.0 125.0 L477.7 123.5 L478.4 122.1 L479.2 120.6 L479.9 119.0 L480.6 117.5 L481.3 115.9 L482.0 114.2 L482.7 112.6 L483.5 110.9 L484.2 109.1 L484.9 107.4 L485.6 105.6 L486.3 103.8 L487.0 101.9 L487.7 100.0 L488.5 98.1 L489.2 96.1 L489.9 94.1 L490.6 92.1 L491.3 90.0 L492.0 87.9 L492.7 85.7 L493.5 83.6 L494.2 81.4 L494.9 79.1 L495.6 76.9 L496.3 74.6 L497.0 72.2 L497.7 69.9 L498.5 67.5 L499.2 65.0 L499.9 62.5 L500.6 60.0 L501.3 57.5 L502.0 54.9 L502.8 52.3 L503.5 49.7 L504.2 47.0" fill="none" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round"/>
<text x="447.0" y="240.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700" font-style="italic">x² − 4x + 5 = 0</text>
<text x="447.0" y="260.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">D = 16 − 20 = −4</text>
<text x="447.0" y="282.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#7a5c00" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">no real roots</text>
<text x="447.0" y="300.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#6b7280" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">graph misses x-axis</text>
<text x="270.0" y="324.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">D = b² − 4ac decides how many times the parabola meets the x-axis</text>
</svg>
"""),
("prayer-hall", "Prayer hall problem: breadth b m, length (2b + 1) m and area 300 m² give 2b² + b − 300 = 0, so the hall is 12 m × 25 m.", """
<svg viewBox="0 0 520 290" role="img" aria-labelledby="t-qhall" xmlns="http://www.w3.org/2000/svg">
<title id="t-qhall">Rectangular prayer hall of breadth b metres and length 2b plus 1 metres with area 300 square metres</title>
<rect x="120" y="60" width="325" height="156" fill="#eef5ff" stroke="#1d4ed8" stroke-width="2.4"/>
<g stroke="#6b7280" stroke-width="1.2"><line x1="120" y1="38" x2="445" y2="38"/><line x1="120" y1="32" x2="120" y2="44"/><line x1="445" y1="32" x2="445" y2="44"/><line x1="98" y1="60" x2="98" y2="216"/><line x1="92" y1="60" x2="104" y2="60"/><line x1="92" y1="216" x2="104" y2="216"/></g>
<rect x="200.5" y="26" width="164" height="22" fill="#ffffff"/>
<text x="282.5" y="43.0" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">length = (2b + 1) m</text>
<rect x="86" y="108.0" width="24" height="60" fill="#ffffff"/>
<text x="98.0" y="143.0" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">b m</text>
<text x="282.5" y="124.0" font-family="Inter,Segoe UI,sans-serif" font-size="17" text-anchor="middle" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">Area = 300 m²</text>
<text x="282.5" y="150.0" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-style="italic">b(2b + 1) = 300</text>
<text x="282.5" y="172.0" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-style="italic">2b² + b − 300 = 0</text>
<text x="260.0" y="246.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#7a5c00" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">(b − 12)(2b + 25) = 0 ⇒ b = 12 (b = −25/2 is rejected)</text>
<text x="260.0" y="268.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#6b7280" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">breadth 12 m, length 25 m (drawn to scale)</text>
</svg>
"""),
("circular-park", "Pole in a circular park: AB is a diameter, so ∠APB = 90°. With PB = x and PA = x + 7, x² + (x + 7)² = 13² gives PB = 5 m and PA = 12 m.", """
<svg viewBox="0 0 520 330" role="img" aria-labelledby="t-qpark" xmlns="http://www.w3.org/2000/svg">
<title id="t-qpark">Pole P on the boundary of a circular park of diameter 13 metres, with gates A and B at the ends of a diameter; PA is 12 metres and PB is 5 metres</title>
<circle cx="260" cy="175" r="110.5" fill="#f0fdf4" stroke="#15803d" stroke-width="2.4"/>
<line x1="149.5" y1="175.0" x2="370.5" y2="175.0" stroke="#374151" stroke-width="1.8"/>
<line x1="149.5" y1="175.0" x2="337.8" y2="96.5" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="370.5" y1="175.0" x2="337.8" y2="96.5" stroke="#1d4ed8" stroke-width="2.4"/>
<path d="M327.7 100.8 L331.9 110.9 L342.0 106.7" fill="none" stroke="#374151" stroke-width="1.4"/>
<circle cx="260" cy="175" r="3" fill="#374151"/>
<circle cx="149.5" cy="175.0" r="5" fill="#fff7d6" stroke="#c9a227" stroke-width="2.2"/>
<circle cx="370.5" cy="175.0" r="5" fill="#fff7d6" stroke="#c9a227" stroke-width="2.2"/>
<circle cx="337.8" cy="96.5" r="5" fill="#fff7d6" stroke="#1d4ed8" stroke-width="2.2"/>
<text x="139.5" y="180.0" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="end" fill="#7a5c00" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">A (gate)</text>
<text x="380.5" y="180.0" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="start" fill="#7a5c00" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">B (gate)</text>
<text x="345.8" y="84.5" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="start" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">P (pole)</text>
<text x="260.0" y="166.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#374151" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-style="italic">O</text>
<text x="260.0" y="197.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#374151" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">AB = 13 m (diameter)</text>
<text x="231.7" y="127.8" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="end" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">PA = x + 7 = 12 m</text>
<text x="368.2" y="131.8" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="start" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">PB = x = 5 m</text>
<text x="323.8" y="138.5" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#374151" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">90°</text>
<text x="260.0" y="312.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">∠APB = 90° (angle in a semicircle) ⇒ x² + (x + 7)² = 13²</text>
</svg>
"""),
],
"formulas": [
("Standard form", "ax² + bx + c = 0, a ≠ 0", "2b² + b − 300 = 0 (a = 2, b = 1, c = −300)"),
("Root of the equation", "α is a root if aα² + bα + c = 0", "x = 3 in x² − 2x − 3 = 0: 9 − 6 − 3 = 0"),
("Splitting the middle term", "find two numbers with product ac and sum b", "6x² − x − 2: ac = −12, use −4 and 3"),
("Quadratic formula", "x = [−b ± √(b² − 4ac)] / 2a  (when b² − 4ac ≥ 0)", "x² + 7x − 60 = 0 ⇒ x = (−7 ± 17)/2 = 5, −12"),
("Discriminant", "D = b² − 4ac", "2x² − 4x + 3: D = 16 − 24 = −8"),
("D > 0", "two distinct real roots", "x² − 4x + 3 = 0: D = 4, roots 1 and 3"),
("D = 0", "two equal real roots, each −b/2a", "3x² − 2x + 1/3 = 0: roots 1/3, 1/3"),
("D < 0", "no real roots", "x² − 4x + 5 = 0: D = −4"),
("Real roots", "D ≥ 0", "kx² − 2kx + 6 = 0 has equal roots ⇒ k = 6"),
("Speed–time", "time = distance ÷ speed", "360/x − 360/(x + 5) = 1"),
("Time and work", "work in 1 hour = 1 ÷ (hours to finish)", "1/x + 1/(x − 10) = 8/75"),
],
"worked": [
("Check whether (x + 1)² = 2(x − 3) is a quadratic equation. (1 mark)", """
<ol>
<li>Expand: x² + 2x + 1 = 2x − 6.</li>
<li>Bring all terms to the left: x² + 2x + 1 − 2x + 6 = 0 ⇒ x² + 7 = 0.</li>
</ol>
<p class="ans">It is of the form ax² + bx + c = 0 with a = 1 ≠ 0 (b = 0, c = 7), so it <b>is a quadratic equation</b>.</p>
"""),
("Find the roots of 4√3 x² + 5x − 2√3 = 0 by factorisation. (2 marks)", """
<ol>
<li>a × c = 4√3 × (−2√3) = −24 and b = 5, so split 5x as 8x − 3x (8 × (−3) = −24, 8 − 3 = 5).</li>
<li>4√3 x² + 8x − 3x − 2√3 = 4x(√3 x + 2) − √3(√3 x + 2) = (4x − √3)(√3 x + 2).</li>
<li>4x − √3 = 0 ⇒ x = √3/4;  √3 x + 2 = 0 ⇒ x = −2/√3 = −2√3/3.</li>
</ol>
<p class="ans">Roots: <b>√3/4 and −2√3/3</b>.</p>
"""),
("Find the nature of the roots of 2x² − 6x + 3 = 0. If real roots exist, find them. (2 marks)", """
<ol>
<li>a = 2, b = −6, c = 3, so D = b² − 4ac = 36 − 24 = 12 &gt; 0: two distinct real roots.</li>
<li>x = [−b ± √D]/2a = (6 ± √12)/4 = (6 ± 2√3)/4 = (3 ± √3)/2.</li>
</ol>
<p class="ans">Two distinct real roots: <b>(3 + √3)/2 and (3 − √3)/2</b>.</p>
"""),
("Find the value of k for which the quadratic equation kx(x − 2) + 6 = 0 has two equal roots. (2 marks)", """
<ol>
<li>Standard form: kx² − 2kx + 6 = 0, so a = k, b = −2k, c = 6.</li>
<li>Equal roots ⇒ D = 0: (−2k)² − 4(k)(6) = 0 ⇒ 4k² − 24k = 0 ⇒ 4k(k − 6) = 0.</li>
<li>k = 0 or k = 6. For k = 0 the equation is not quadratic (6 = 0 is false), so k ≠ 0.</li>
</ol>
<p class="ans"><b>k = 6</b>. (Check: 6x² − 12x + 6 = 6(x − 1)² = 0, equal roots 1 and 1.)</p>
"""),
("Find the values of k for which (k + 4)x² + (k + 1)x + 1 = 0 has equal roots. Also find the roots. (3 marks)", """
<ol>
<li>a = k + 4, b = k + 1, c = 1. Equal roots ⇒ D = (k + 1)² − 4(k + 4)(1) = 0.</li>
<li>k² + 2k + 1 − 4k − 16 = 0 ⇒ k² − 2k − 15 = 0 ⇒ (k − 5)(k + 3) = 0 ⇒ k = 5 or k = −3. In both cases k + 4 ≠ 0. ✓</li>
<li>Each root = −b/2a = −(k + 1)/[2(k + 4)].</li>
<li>k = 5: root = −6/18 = −1/3 (equation 9x² + 6x + 1 = (3x + 1)² = 0).</li>
<li>k = −3: root = −(−2)/2 = 1 (equation x² − 2x + 1 = (x − 1)² = 0).</li>
</ol>
<p class="ans"><b>k = 5</b> (roots −1/3, −1/3) or <b>k = −3</b> (roots 1, 1).</p>
"""),
("A train travels 360 km at a uniform speed. If the speed had been 5 km/h more, it would have taken 1 hour less for the same journey. Find the speed of the train. (3 marks)", """
<ol>
<li>Let the speed be x km/h. Time taken = 360/x h; at (x + 5) km/h, time = 360/(x + 5) h.</li>
<li>Condition: 360/x − 360/(x + 5) = 1 ⇒ 360(x + 5) − 360x = x(x + 5) ⇒ 1800 = x² + 5x.</li>
<li>x² + 5x − 1800 = 0. Split: 45 × (−40) = −1800 and 45 − 40 = 5 ⇒ (x + 45)(x − 40) = 0.</li>
<li>x = 40 or x = −45. Speed cannot be negative, so x = −45 is rejected.</li>
</ol>
<p class="ans">Speed of the train = <b>40 km/h</b>. (Check: 360/40 = 9 h, 360/45 = 8 h — one hour less ✓.)</p>
"""),
("Two water taps together can fill a tank in 9⅜ hours. The tap of larger diameter takes 10 hours less than the smaller one to fill the tank separately. Find the time in which each tap can separately fill the tank. (5 marks)", """
<ol>
<li>Let the smaller tap take x hours; then the larger tap takes (x − 10) hours. Together they take 9⅜ = 75/8 hours.</li>
<li>Part of the tank filled in 1 hour: by the smaller tap 1/x, by the larger 1/(x − 10), by both 8/75.</li>
<li>So 1/x + 1/(x − 10) = 8/75 ⇒ (2x − 10)/[x(x − 10)] = 8/75 ⇒ 75(2x − 10) = 8x(x − 10).</li>
<li>150x − 750 = 8x² − 80x ⇒ 8x² − 230x + 750 = 0 ⇒ 4x² − 115x + 375 = 0.</li>
<li>D = 115² − 4(4)(375) = 13225 − 6000 = 7225 = 85². x = (115 ± 85)/8 ⇒ x = 200/8 = 25 or x = 30/8 = 3.75.</li>
<li>If x = 3.75, the larger tap would take 3.75 − 10 = −6.25 hours, which is impossible. So x = 25.</li>
</ol>
<p class="ans">Smaller tap: <b>25 hours</b>; larger tap: <b>15 hours</b>. (Check: 1/25 + 1/15 = 3/75 + 5/75 = 8/75 ✓.)</p>
"""),
("Case study: A school is planning three projects. (i) A rectangular mango grove whose length is twice its breadth, with area 800 m². Is it possible? If so, find its length and breadth. (ii) A rectangular park of perimeter 80 m and area 400 m². Is it possible? If so, find its dimensions. (iii) Two friends whose ages add up to 20 years; four years ago the product of their ages (in years) was 48. Is this situation possible? (4 marks)", """
<p><b>(i)</b></p>
<ol>
<li>Breadth b m, length 2b m: 2b × b = 800 ⇒ b² = 400 ⇒ b = 20 (b = −20 rejected).</li>
<li>Possible: <b>breadth 20 m, length 40 m</b>.</li>
</ol>
<p><b>(ii)</b></p>
<ol>
<li>l + b = 40 and lb = 400. Taking length l, breadth = 40 − l: l(40 − l) = 400 ⇒ l² − 40l + 400 = 0.</li>
<li>D = 1600 − 1600 = 0: equal real roots, l = 40/2 = 20, so breadth = 20.</li>
<li>Possible: the park is a <b>square of side 20 m</b>.</li>
</ol>
<p><b>(iii)</b></p>
<ol>
<li>Let one friend's age be x years; the other's is (20 − x). Four years ago: (x − 4)(16 − x) = 48.</li>
<li>−x² + 20x − 64 = 48 ⇒ x² − 20x + 112 = 0.</li>
<li>D = 400 − 448 = −48 &lt; 0: no real roots.</li>
</ol>
<p class="ans">(i) and (ii) are possible; (iii) is <b>not possible</b>, because the equation has no real roots.</p>
"""),
],
"mistakes": [
("Reading a, b, c before writing standard form", "For x² = 7x − 10: a = 1, b = 7, c = −10.", "Rearrange first: x² − 7x + 10 = 0, so a = 1, b = −7, c = 10."),
("Cancelling x and losing a root", "x² = 5x ⇒ dividing by x ⇒ x = 5 only.", "x² − 5x = 0 ⇒ x(x − 5) = 0 ⇒ x = 0 or x = 5. Never divide by an expression that can be zero."),
("Dividing only part of the formula by 2a", "x = −b ± √(b² − 4ac)/2a, so for x² + 7x − 60: x = −7 ± 17/2.", "Divide the whole numerator: x = (−7 ± 17)/2 = 5 or −12."),
("Sign error with negative b or c in D", "For 2x² − 6x + 3: D = −6² − 24 = −60.", "Square the bracket: D = (−6)² − 4(2)(3) = 36 − 24 = 12."),
("Keeping a value of k that makes a = 0", "kx² − 2kx + 6 = 0 has equal roots for k = 0 and k = 6.", "k = 0 removes the x² term, so the equation is no longer quadratic; the answer is k = 6 only."),
("Not rejecting (or not explaining) an impossible root", "Speed = 40 km/h or −45 km/h.", "Write: “x = −45 is rejected as speed cannot be negative”, then give the single answer 40 km/h."),
("Judging “quadratic” by appearance", "(x + 2)³ = x³ − 4 is cubic, so it is not quadratic.", "Expand and simplify: the x³ terms cancel to give 6x² + 12x + 12 = 0, which is quadratic."),
],
"revision": [
"Standard form: ax² + bx + c = 0 with a ≠ 0; b or c may be zero.",
"Simplify both sides fully before deciding whether an equation is quadratic.",
"α is a root if aα² + bα + c = 0; roots of the equation = zeros of the polynomial.",
"A quadratic equation has at most two roots.",
"Splitting the middle term: two numbers with product ac and sum b.",
"Never divide both sides by x — factor it out (x = 0 may be a root).",
"Quadratic formula: x = [−b ± √(b² − 4ac)] / 2a, valid when b² − 4ac ≥ 0.",
"Discriminant D = b² − 4ac.",
"D > 0: two distinct real roots; parabola cuts the x-axis twice.",
"D = 0: two equal real roots, each −b/2a; parabola touches the x-axis.",
"D < 0: no real roots; parabola does not meet the x-axis.",
"Real roots means D ≥ 0.",
"Finding k: equal roots ⇒ D = 0; then reject any k that makes a = 0.",
"Word problems: reject negative lengths, speeds, ages, times — and say why.",
"Speed problems: time = distance ÷ speed; taps: 1/x + 1/y = 1/(time together).",
"Completing the square and equations reducible to quadratic form are not in the 2026–27 syllabus.",
],
"practice": [
("chapters/quadratic-equations-10.html", "Quadratic Equations chapter quiz"),
("cbse-class-10-maths-standard-mock-tests.html", "Class 10 Mathematics Standard mock tests"),
("cbse-class-10-maths-basic-mock-tests.html", "Class 10 Mathematics Basic mock tests"),
("virtual-labs/mathematics/02-quadratic-function-parabola-explorer.html", "Virtual lab: quadratic function and parabola explorer"),
("formula-board/", "Formula Board revision cards"),
],
}
