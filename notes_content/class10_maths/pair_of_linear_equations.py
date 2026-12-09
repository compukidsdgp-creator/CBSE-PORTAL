"""Class 10 Mathematics — Chapter 3: Pair of Linear Equations in Two Variables (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "pair-of-linear-equations-in-two-variables",
"class": "10", "subject": "Mathematics", "subject_slug": "maths", "number": 3,
"title": "Pair of Linear Equations in Two Variables",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-09",
"unit": "Unit II · Algebra",
"description": "CBSE Class 10 Maths Chapter 3 notes: solving a pair of linear equations by the graphical method, consistency and the ratio conditions a₁/a₂, b₁/b₂, c₁/c₂, the substitution and elimination methods, and word problems — with accurate graphs, solved board questions and common mistakes.",
"glance": """
<p>Two linear equations in the same two variables, x and y, form a <b>pair</b>. Each equation is a straight line, so the pair has a common solution exactly where the two lines meet. Two lines in a plane can <b>intersect</b> (one solution), <b>coincide</b> (infinitely many) or be <b>parallel</b> (none) — and you can tell which by comparing the ratios of the coefficients, without drawing. The chapter then solves pairs algebraically by <b>substitution</b> and <b>elimination</b> and applies them to word problems. It is the same for Standard and Basic; cross-multiplication and equations reducible to linear form are not in the 2026–27 syllabus.</p>
<ul>
  <li>Using a₁/a₂, b₁/b₂, c₁/c₂ to decide unique / infinitely many / no solution, and to find k.</li>
  <li>Solving a pair graphically and reading the vertices of the triangle the lines make with an axis.</li>
  <li>Solving by substitution or elimination (often the method is named in the question).</li>
  <li>Word problems: ages, costs, two-digit numbers, fractions, fixed charge + rate.</li>
  <li>Writing “consistent / inconsistent / dependent” correctly with a reason.</li>
</ul>
""",
"concepts": [
("Linear equations in two variables", """
<p>An equation that can be written as <b>ax + by + c = 0</b>, where a, b, c are real numbers and a and b are not both zero (a² + b² ≠ 0), is a <b>linear equation in two variables</b>. Examples: 2x + 3y = 5, x − 2y = 0, y = 3x − 1 (rewrite as 3x − y − 1 = 0).</p>
<p>A <b>solution</b> is an ordered pair (x, y) that makes the equation true. For 2x + 3y = 12, the pairs (0, 4), (3, 2) and (6, 0) all work, and so do infinitely many more: choose any x and work out y. Plotting all the solutions gives a <b>straight line</b>, and every point on that line is a solution. This one fact drives the whole chapter.</p>
"""),
("A pair of linear equations", """
<p>Two linear equations in the same two variables form a <b>pair of linear equations</b>. The general form is</p>
<p class="eq">a₁x + b₁y + c₁ = 0  and  a₂x + b₂y + c₂ = 0</p>
<p>where a₁, b₁, c₁, a₂, b₂, c₂ are real numbers, a₁² + b₁² ≠ 0 and a₂² + b₂² ≠ 0. A <b>solution of the pair</b> is a pair of values (x, y) that satisfies <b>both</b> equations at once.</p>
<p><b>A situation.</b> At a fair, a ride on the Giant wheel costs ₹3 and a game of Hoopla costs ₹4. A girl plays Hoopla half as many times as she rides the Giant wheel and spends ₹20. If she takes x rides and plays y games, then</p>
<p class="eq">y = x/2, i.e. x − 2y = 0   and   3x + 4y = 20</p>
<p>Two unknowns need two conditions — one equation alone has infinitely many solutions.</p>
"""),
("Graphical method of solution", """
<p>Draw both lines on the same axes. Since each line is the set of solutions of its own equation, the point common to both lines is the solution of the pair.</p>
<p><b>Steps.</b> (1) For each equation, make a table of at least <b>three</b> points (two fix a line; the third checks your arithmetic). (2) Choose a sensible scale and plot. (3) Read the point where the lines meet and verify it in both equations.</p>
<p>For the fair problem (Fig. 1): x − 2y = 0 passes through (0, 0), (2, 1), (8, 4); 3x + 4y = 20 passes through (0, 5), (4, 2), (8, −1). The lines meet at <b>(4, 2)</b>: 4 rides on the Giant wheel and 2 games of Hoopla. Check: 4 − 2(2) = 0 ✓ and 3(4) + 4(2) = 20 ✓.</p>
<p>Choose easy points — x = 0 and y = 0 give the intercepts, and pick x so that y comes out a whole number.</p>
"""),
("Three possibilities: intersecting, coincident, parallel", """
<p>Two lines in a plane can lie in only three ways (Fig. 2):</p>
<ol>
  <li><b>Intersecting lines</b> — they meet at exactly one point, so the pair has a <b>unique solution</b>. The pair is called <b>consistent</b>.</li>
  <li><b>Coincident lines</b> — one lies on top of the other, so every point of the line is common: <b>infinitely many solutions</b>. The pair is <b>dependent</b> (and still consistent). Example: 2 pencils and 3 erasers cost ₹9 and 4 pencils and 6 erasers cost ₹18 give 2x + 3y = 9 and 4x + 6y = 18. The second is just twice the first — it gives no new information.</li>
  <li><b>Parallel lines</b> — they never meet: <b>no solution</b>. The pair is <b>inconsistent</b>. Example: two rails of a track modelled by x + 2y = 4 and 2x + 4y = 12 — the left sides are in the ratio 1 : 2 but the constants are not, so the lines have the same slope but different intercepts.</li>
</ol>
<p>Learn the vocabulary exactly: <b>consistent</b> = at least one solution (unique or infinitely many); <b>inconsistent</b> = no solution; <b>dependent</b> = infinitely many (coincident lines).</p>
"""),
("Algebraic conditions: comparing the ratios", """
<p>You can tell which case you have without drawing, by comparing the ratios of the coefficients. Write both equations in the <b>same form</b> (both as ax + by + c = 0, or both as ax + by = c), then compare:</p>
<p class="eq">a₁/a₂ ≠ b₁/b₂   ⇒  intersecting · unique solution · consistent</p>
<p class="eq">a₁/a₂ = b₁/b₂ = c₁/c₂   ⇒  coincident · infinitely many · dependent, consistent</p>
<p class="eq">a₁/a₂ = b₁/b₂ ≠ c₁/c₂   ⇒  parallel · no solution · inconsistent</p>
<p><b>Why it works.</b> If a₁/a₂ = b₁/b₂, the left sides are multiples of each other, so the lines have the same direction (parallel or coincident). Then, if c₁/c₂ is the same ratio, one equation is an exact multiple of the other — the same line. If it is different, the lines are distinct and parallel.</p>
<p><b>Example.</b> 5x − 4y + 8 = 0 and 7x + 6y − 9 = 0: a₁/a₂ = 5/7 and b₁/b₂ = −4/6 = −2/3. These are unequal, so the lines intersect at one point — consistent.</p>
<p><b>Finding k.</b> For which k does kx + 3y = k − 3, 12x + ky = k have no solution? Take k/12 = 3/k ⇒ k² = 36 ⇒ k = ±6, then test c₁/c₂ for each value: k = 6 makes all three ratios 1/2 (coincident), so reject it; k = −6 gives −1/2, −1/2 but 3/2, so <b>k = −6</b>. Always test every value of k.</p>
"""),
("Substitution method", """
<p>Graphs are slow and give only approximate answers when the solution is not a whole number (a point such as (49/29, 19/29) cannot be read accurately off a graph). The algebraic methods give exact answers.</p>
<p><b>Steps.</b> (1) From one equation, express one variable in terms of the other — choose the variable with coefficient 1 or −1 if possible. (2) Substitute this into the <b>other</b> equation to get an equation in one variable, and solve it. (3) Put the value back into the expression from step 1 to find the second variable. (4) Verify in both original equations.</p>
<p><b>Example.</b> Solve 2x + y = 7 and 3x − 2y = 7.</p>
<p class="eq">y = 7 − 2x  ⇒  3x − 2(7 − 2x) = 7  ⇒  7x − 14 = 7  ⇒  x = 3,  y = 7 − 6 = 1</p>
<p>Check: 2(3) + 1 = 7 ✓, 3(3) − 2(1) = 7 ✓.</p>
<p><b>Special results.</b> If the variable disappears and you get a <b>true statement</b> such as 18 = 18, the pair has <b>infinitely many solutions</b> (coincident lines). If you get a <b>false statement</b> such as 8 = 12, it has <b>no solution</b> (parallel lines). Try it with x + 2y = 4 and 2x + 4y = 12: x = 4 − 2y gives 2(4 − 2y) + 4y = 12, i.e. 8 = 12 — false, so no solution.</p>
"""),
("Elimination method", """
<p><b>Steps.</b> (1) Multiply one or both equations by non-zero numbers so that the coefficients of one variable become numerically equal. (2) Add or subtract the equations to <b>eliminate</b> that variable (subtract if the signs are the same, add if they are opposite). (3) Solve for the remaining variable. (4) Substitute back to find the other, and verify.</p>
<p><b>Example.</b> The incomes of two people are in the ratio 9 : 7 and their expenditures are in the ratio 4 : 3. Each saves ₹2000 a month. Find their monthly incomes.</p>
<p>Let the incomes be 9x and 7x and the expenditures 4y and 3y. Income − expenditure = savings:</p>
<p class="eq">9x − 4y = 2000  …(1)     7x − 3y = 2000  …(2)</p>
<p class="eq">(1) × 3: 27x − 12y = 6000;   (2) × 4: 28x − 12y = 8000</p>
<p class="eq">Second − first: x = 2000   ⇒  incomes 9x = ₹18 000 and 7x = ₹14 000</p>
<p>Check: y = 4000, so expenditures are ₹16 000 and ₹12 000; savings 18 000 − 16 000 = 14 000 − 12 000 = ₹2000 ✓.</p>
<p>As with substitution, if both variables vanish: 0 = 0 (a true statement) means infinitely many solutions; 0 = a non-zero number means no solution.</p>
<p><b>Which method?</b> Use substitution when a variable has coefficient ±1; use elimination when the coefficients are larger. If the question names the method, you must use that method to get full marks.</p>
"""),
("Simple situational (word) problems", """
<p>Every word problem follows the same plan: <b>define the variables</b> in a sentence (“Let the cost of one pen be ₹x”), turn each condition into an equation, solve, then <b>answer in words with units</b>. Standard translations:</p>
<ul>
  <li><b>Ages:</b> “5 years ago” → (x − 5); “in 10 years” → (x + 10). Shift <i>both</i> ages by the same number of years.</li>
  <li><b>Two-digit number:</b> tens digit x, units digit y → number = 10x + y; reversed number = 10y + x.</li>
  <li><b>Fraction:</b> x/y; “1 added to both” → (x + 1)/(y + 1). Cross-multiply to get a linear equation.</li>
  <li><b>Fixed charge + rate:</b> total = x + (number of units) × y (taxi fare, library fine, hostel mess bill).</li>
  <li><b>Geometry:</b> angles of a triangle add to 180°; opposite angles of a cyclic quadrilateral add to 180°; perimeter of a rectangle = 2(l + b).</li>
</ul>
<p>Finally check that the answer makes sense — a number of people cannot be negative or a fraction, and digits must be 0–9.</p>
"""),
],
"diagrams": [
("fair-graph", "Graphical solution of x − 2y = 0 and 3x + 4y = 20: the lines intersect at P(4, 2), so the pair has the unique solution x = 4, y = 2.", """
<svg viewBox="0 0 520 380" role="img" aria-labelledby="t-fair" xmlns="http://www.w3.org/2000/svg">
<title id="t-fair">Graphs of x minus 2y equals 0 and 3x plus 4y equals 20 meeting at the point (4, 2)</title>
<g stroke="#e5e7eb" stroke-width="1"><line x1="40.0" y1="30.0" x2="40.0" y2="330.0"/><line x1="84.0" y1="30.0" x2="84.0" y2="330.0"/><line x1="128.0" y1="30.0" x2="128.0" y2="330.0"/><line x1="172.0" y1="30.0" x2="172.0" y2="330.0"/><line x1="216.0" y1="30.0" x2="216.0" y2="330.0"/><line x1="260.0" y1="30.0" x2="260.0" y2="330.0"/><line x1="304.0" y1="30.0" x2="304.0" y2="330.0"/><line x1="348.0" y1="30.0" x2="348.0" y2="330.0"/><line x1="392.0" y1="30.0" x2="392.0" y2="330.0"/><line x1="436.0" y1="30.0" x2="436.0" y2="330.0"/><line x1="480.0" y1="30.0" x2="480.0" y2="330.0"/><line x1="40.0" y1="330.0" x2="480.0" y2="330.0"/><line x1="40.0" y1="292.5" x2="480.0" y2="292.5"/><line x1="40.0" y1="255.0" x2="480.0" y2="255.0"/><line x1="40.0" y1="217.5" x2="480.0" y2="217.5"/><line x1="40.0" y1="180.0" x2="480.0" y2="180.0"/><line x1="40.0" y1="142.5" x2="480.0" y2="142.5"/><line x1="40.0" y1="105.0" x2="480.0" y2="105.0"/><line x1="40.0" y1="67.5" x2="480.0" y2="67.5"/><line x1="40.0" y1="30.0" x2="480.0" y2="30.0"/></g><g stroke="#374151" stroke-width="1.6"><line x1="36.0" y1="255.0" x2="488.0" y2="255.0"/><line x1="84.0" y1="334.0" x2="84.0" y2="22.0"/></g><path d="M492.0 255.0 l-8 -4 v8z" fill="#374151"/><path d="M84.0 18.0 l-4 8 h8z" fill="#374151"/><g font-family="Inter,Segoe UI,sans-serif" font-size="13" font-style="italic" fill="#374151"><text x="486.0" y="272.0">x</text><text x="91.0" y="28.0">y</text></g><g font-family="Inter,Segoe UI,sans-serif" font-size="11" fill="#6b7280" text-anchor="middle"><text x="40.0" y="269.0">−1</text><text x="128.0" y="269.0">1</text><text x="172.0" y="269.0">2</text><text x="216.0" y="269.0">3</text><text x="260.0" y="269.0">4</text><text x="304.0" y="269.0">5</text><text x="348.0" y="269.0">6</text><text x="436.0" y="269.0">8</text><text x="480.0" y="269.0">9</text><text x="78.0" y="334.0" text-anchor="end">−2</text><text x="78.0" y="296.5" text-anchor="end">−1</text><text x="78.0" y="221.5" text-anchor="end">1</text><text x="78.0" y="184.0" text-anchor="end">2</text><text x="78.0" y="146.5" text-anchor="end">3</text><text x="78.0" y="109.0" text-anchor="end">4</text><text x="78.0" y="71.5" text-anchor="end">5</text><text x="78.0" y="34.0" text-anchor="end">6</text><text x="78.0" y="250.0" text-anchor="end">O</text></g><line x1="40.0" y1="273.8" x2="480.0" y2="86.2" stroke="#1d4ed8" stroke-width="2.6" stroke-linecap="round"/><line x1="40.0" y1="39.4" x2="480.0" y2="320.6" stroke="#b42318" stroke-width="2.6" stroke-linecap="round"/><circle cx="84.0" cy="255.0" r="3.5" fill="#fff7d6" stroke="#1d4ed8" stroke-width="2.2"/><circle cx="172.0" cy="217.5" r="3.5" fill="#fff7d6" stroke="#1d4ed8" stroke-width="2.2"/><circle cx="436.0" cy="105.0" r="3.5" fill="#fff7d6" stroke="#1d4ed8" stroke-width="2.2"/><circle cx="84.0" cy="67.5" r="3.5" fill="#fff7d6" stroke="#b42318" stroke-width="2.2"/><circle cx="436.0" cy="292.5" r="3.5" fill="#fff7d6" stroke="#b42318" stroke-width="2.2"/><circle cx="260.0" cy="180.0" r="5.5" fill="#fff7d6" stroke="#c9a227" stroke-width="2.2"/><text x="180.0" y="233.5" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="start" fill="#1d4ed8">(2, 1)</text><text x="428.0" y="96.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="end" fill="#1d4ed8">(8, 4)</text><text x="93.0" y="60.5" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="start" fill="#b42318">(0, 5)</text><text x="427.0" y="309.5" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="end" fill="#b42318">(8, −1)</text><text x="274.0" y="185.0" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="start" fill="#7a5c00" font-weight="700">P(4, 2)</text><text x="475.6" y="78.1" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="end" fill="#1d4ed8" font-weight="700" font-style="italic">x − 2y = 0</text><text x="138.6" y="93.2" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="start" fill="#b42318" font-weight="700" font-style="italic">3x + 4y = 20</text><rect x="95.0" y="271.9" width="196.0" height="64.0" rx="8" fill="#ffffff" stroke="#c7d2e5" stroke-width="1.2"/><text x="193.0" y="295.9" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#374151">lines intersect at P(4, 2)</text><text x="193.0" y="319.9" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#7a5c00" font-weight="700">4 Giant wheel, 2 Hoopla rides</text>
</svg>
"""),
("three-cases", "The three ways two lines can lie: intersecting (unique solution), coincident (infinitely many solutions) and parallel (no solution), with the ratio condition for each.", """
<svg viewBox="0 0 540 340" role="img" aria-labelledby="t-cases" xmlns="http://www.w3.org/2000/svg">
<title id="t-cases">Three possible graphs of a pair of linear equations: intersecting lines, coincident lines and parallel lines</title>
<text x="103.0" y="22.0" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="middle" fill="#374151" font-weight="700">(i) Intersecting</text><text x="103.0" y="42.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#7a5c00" font-weight="700">unique solution</text><g stroke="#e5e7eb" stroke-width="1"><line x1="28.0" y1="58.0" x2="28.0" y2="208.0"/><line x1="53.0" y1="58.0" x2="53.0" y2="208.0"/><line x1="78.0" y1="58.0" x2="78.0" y2="208.0"/><line x1="103.0" y1="58.0" x2="103.0" y2="208.0"/><line x1="128.0" y1="58.0" x2="128.0" y2="208.0"/><line x1="153.0" y1="58.0" x2="153.0" y2="208.0"/><line x1="178.0" y1="58.0" x2="178.0" y2="208.0"/><line x1="28.0" y1="208.0" x2="178.0" y2="208.0"/><line x1="28.0" y1="183.0" x2="178.0" y2="183.0"/><line x1="28.0" y1="158.0" x2="178.0" y2="158.0"/><line x1="28.0" y1="133.0" x2="178.0" y2="133.0"/><line x1="28.0" y1="108.0" x2="178.0" y2="108.0"/><line x1="28.0" y1="83.0" x2="178.0" y2="83.0"/><line x1="28.0" y1="58.0" x2="178.0" y2="58.0"/></g><g stroke="#374151" stroke-width="1.6"><line x1="24.0" y1="208.0" x2="186.0" y2="208.0"/><line x1="28.0" y1="212.0" x2="28.0" y2="50.0"/></g><path d="M190.0 208.0 l-8 -4 v8z" fill="#374151"/><path d="M28.0 46.0 l-4 8 h8z" fill="#374151"/><g font-family="Inter,Segoe UI,sans-serif" font-size="13" font-style="italic" fill="#374151"><text x="184.0" y="225.0">x</text><text x="35.0" y="56.0">y</text></g><line x1="28.0" y1="83.0" x2="153.0" y2="208.0" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round"/><line x1="53.0" y1="208.0" x2="178.0" y2="83.0" stroke="#b42318" stroke-width="2.4" stroke-linecap="round"/><circle cx="103.0" cy="158.0" r="5" fill="#fff7d6" stroke="#c9a227" stroke-width="2.2"/><text x="93.0" y="163.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="end" fill="#7a5c00" font-weight="700">(3, 2)</text><line x1="32.0" y1="232" x2="54.0" y2="232" stroke="#1d4ed8" stroke-width="2.4"/><text x="60.0" y="236.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="start" fill="#1d4ed8" font-style="italic">x + y = 5</text><line x1="32.0" y1="252" x2="54.0" y2="252" stroke="#b42318" stroke-width="2.4"/><text x="60.0" y="256.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="start" fill="#b42318" font-style="italic">x − y = 1</text><text x="103.0" y="296.0" font-family="Inter,Segoe UI,sans-serif" font-size="12.5" text-anchor="middle" fill="#374151" font-weight="700">a₁/a₂ ≠ b₁/b₂</text><text x="103.0" y="318.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#6b7280">consistent</text><text x="281.0" y="22.0" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="middle" fill="#374151" font-weight="700">(ii) Coincident</text><text x="281.0" y="42.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#7a5c00" font-weight="700">infinitely many</text><g stroke="#e5e7eb" stroke-width="1"><line x1="206.0" y1="58.0" x2="206.0" y2="208.0"/><line x1="231.0" y1="58.0" x2="231.0" y2="208.0"/><line x1="256.0" y1="58.0" x2="256.0" y2="208.0"/><line x1="281.0" y1="58.0" x2="281.0" y2="208.0"/><line x1="306.0" y1="58.0" x2="306.0" y2="208.0"/><line x1="331.0" y1="58.0" x2="331.0" y2="208.0"/><line x1="356.0" y1="58.0" x2="356.0" y2="208.0"/><line x1="206.0" y1="208.0" x2="356.0" y2="208.0"/><line x1="206.0" y1="183.0" x2="356.0" y2="183.0"/><line x1="206.0" y1="158.0" x2="356.0" y2="158.0"/><line x1="206.0" y1="133.0" x2="356.0" y2="133.0"/><line x1="206.0" y1="108.0" x2="356.0" y2="108.0"/><line x1="206.0" y1="83.0" x2="356.0" y2="83.0"/><line x1="206.0" y1="58.0" x2="356.0" y2="58.0"/></g><g stroke="#374151" stroke-width="1.6"><line x1="202.0" y1="208.0" x2="364.0" y2="208.0"/><line x1="206.0" y1="212.0" x2="206.0" y2="50.0"/></g><path d="M368.0 208.0 l-8 -4 v8z" fill="#374151"/><path d="M206.0 46.0 l-4 8 h8z" fill="#374151"/><g font-family="Inter,Segoe UI,sans-serif" font-size="13" font-style="italic" fill="#374151"><text x="362.0" y="225.0">x</text><text x="213.0" y="56.0">y</text></g><line x1="206.0" y1="133.0" x2="318.5" y2="208.0" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round"/><line x1="206.0" y1="133.0" x2="318.5" y2="208.0" stroke="#b42318" stroke-width="2.4" stroke-linecap="round" stroke-dasharray="7 6"/><line x1="210.0" y1="232" x2="232.0" y2="232" stroke="#1d4ed8" stroke-width="2.4"/><text x="238.0" y="236.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="start" fill="#1d4ed8" font-style="italic">2x + 3y = 9</text><line x1="210.0" y1="252" x2="232.0" y2="252" stroke="#b42318" stroke-width="2.4" stroke-dasharray="7 6"/><text x="238.0" y="256.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="start" fill="#b42318" font-style="italic">4x + 6y = 18</text><text x="281.0" y="296.0" font-family="Inter,Segoe UI,sans-serif" font-size="12.5" text-anchor="middle" fill="#374151" font-weight="700">a₁/a₂ = b₁/b₂ = c₁/c₂</text><text x="281.0" y="318.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#6b7280">dependent (consistent)</text><text x="459.0" y="22.0" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="middle" fill="#374151" font-weight="700">(iii) Parallel</text><text x="459.0" y="42.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#7a5c00" font-weight="700">no solution</text><g stroke="#e5e7eb" stroke-width="1"><line x1="384.0" y1="58.0" x2="384.0" y2="208.0"/><line x1="409.0" y1="58.0" x2="409.0" y2="208.0"/><line x1="434.0" y1="58.0" x2="434.0" y2="208.0"/><line x1="459.0" y1="58.0" x2="459.0" y2="208.0"/><line x1="484.0" y1="58.0" x2="484.0" y2="208.0"/><line x1="509.0" y1="58.0" x2="509.0" y2="208.0"/><line x1="534.0" y1="58.0" x2="534.0" y2="208.0"/><line x1="384.0" y1="208.0" x2="534.0" y2="208.0"/><line x1="384.0" y1="183.0" x2="534.0" y2="183.0"/><line x1="384.0" y1="158.0" x2="534.0" y2="158.0"/><line x1="384.0" y1="133.0" x2="534.0" y2="133.0"/><line x1="384.0" y1="108.0" x2="534.0" y2="108.0"/><line x1="384.0" y1="83.0" x2="534.0" y2="83.0"/><line x1="384.0" y1="58.0" x2="534.0" y2="58.0"/></g><g stroke="#374151" stroke-width="1.6"><line x1="380.0" y1="208.0" x2="542.0" y2="208.0"/><line x1="384.0" y1="212.0" x2="384.0" y2="50.0"/></g><path d="M546.0 208.0 l-8 -4 v8z" fill="#374151"/><path d="M384.0 46.0 l-4 8 h8z" fill="#374151"/><g font-family="Inter,Segoe UI,sans-serif" font-size="13" font-style="italic" fill="#374151"><text x="540.0" y="225.0">x</text><text x="391.0" y="56.0">y</text></g><line x1="384.0" y1="158.0" x2="484.0" y2="208.0" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round"/><line x1="384.0" y1="133.0" x2="534.0" y2="208.0" stroke="#b42318" stroke-width="2.4" stroke-linecap="round"/><line x1="388.0" y1="232" x2="410.0" y2="232" stroke="#1d4ed8" stroke-width="2.4"/><text x="416.0" y="236.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="start" fill="#1d4ed8" font-style="italic">x + 2y = 4</text><line x1="388.0" y1="252" x2="410.0" y2="252" stroke="#b42318" stroke-width="2.4"/><text x="416.0" y="256.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="start" fill="#b42318" font-style="italic">2x + 4y = 12</text><text x="459.0" y="296.0" font-family="Inter,Segoe UI,sans-serif" font-size="12.5" text-anchor="middle" fill="#374151" font-weight="700">a₁/a₂ = b₁/b₂ ≠ c₁/c₂</text><text x="459.0" y="318.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#6b7280">inconsistent</text>
</svg>
"""),
("triangle-x-axis", "x − y + 1 = 0 and 3x + 2y − 12 = 0 meet at C(2, 3) and cut the x-axis at A(−1, 0) and B(4, 0); the shaded triangle ABC has base 5, height 3 and area 7.5 square units.", """
<svg viewBox="0 0 520 390" role="img" aria-labelledby="t-tri" xmlns="http://www.w3.org/2000/svg">
<title id="t-tri">Graphs of x minus y plus 1 equals 0 and 3x plus 2y minus 12 equals 0 forming a triangle with the x-axis, vertices (minus 1, 0), (4, 0) and (2, 3)</title>
<g stroke="#e5e7eb" stroke-width="1"><line x1="40.0" y1="30.0" x2="40.0" y2="350.0"/><line x1="93.8" y1="30.0" x2="93.8" y2="350.0"/><line x1="147.5" y1="30.0" x2="147.5" y2="350.0"/><line x1="201.2" y1="30.0" x2="201.2" y2="350.0"/><line x1="255.0" y1="30.0" x2="255.0" y2="350.0"/><line x1="308.8" y1="30.0" x2="308.8" y2="350.0"/><line x1="362.5" y1="30.0" x2="362.5" y2="350.0"/><line x1="416.2" y1="30.0" x2="416.2" y2="350.0"/><line x1="470.0" y1="30.0" x2="470.0" y2="350.0"/><line x1="40.0" y1="350.0" x2="470.0" y2="350.0"/><line x1="40.0" y1="310.0" x2="470.0" y2="310.0"/><line x1="40.0" y1="270.0" x2="470.0" y2="270.0"/><line x1="40.0" y1="230.0" x2="470.0" y2="230.0"/><line x1="40.0" y1="190.0" x2="470.0" y2="190.0"/><line x1="40.0" y1="150.0" x2="470.0" y2="150.0"/><line x1="40.0" y1="110.0" x2="470.0" y2="110.0"/><line x1="40.0" y1="70.0" x2="470.0" y2="70.0"/><line x1="40.0" y1="30.0" x2="470.0" y2="30.0"/></g><g stroke="#374151" stroke-width="1.6"><line x1="36.0" y1="310.0" x2="478.0" y2="310.0"/><line x1="147.5" y1="354.0" x2="147.5" y2="22.0"/></g><path d="M482.0 310.0 l-8 -4 v8z" fill="#374151"/><path d="M147.5 18.0 l-4 8 h8z" fill="#374151"/><g font-family="Inter,Segoe UI,sans-serif" font-size="13" font-style="italic" fill="#374151"><text x="476.0" y="327.0">x</text><text x="154.5" y="28.0">y</text></g><g font-family="Inter,Segoe UI,sans-serif" font-size="11" fill="#6b7280" text-anchor="middle"><text x="40.0" y="324.0">−2</text><text x="93.8" y="324.0">−1</text><text x="201.2" y="324.0">1</text><text x="255.0" y="324.0">2</text><text x="308.8" y="324.0">3</text><text x="362.5" y="324.0">4</text><text x="416.2" y="324.0">5</text><text x="470.0" y="324.0">6</text><text x="141.5" y="354.0" text-anchor="end">−1</text><text x="141.5" y="274.0" text-anchor="end">1</text><text x="141.5" y="234.0" text-anchor="end">2</text><text x="141.5" y="194.0" text-anchor="end">3</text><text x="141.5" y="154.0" text-anchor="end">4</text><text x="141.5" y="114.0" text-anchor="end">5</text><text x="141.5" y="74.0" text-anchor="end">6</text><text x="141.5" y="34.0" text-anchor="end">7</text><text x="141.5" y="324.0" text-anchor="end">O</text></g><polygon points="93.8,310.0 362.5,310.0 255.0,190.0" fill="#fde68a" fill-opacity="0.55" stroke="none"/><line x1="40.0" y1="350.0" x2="470.0" y2="30.0" stroke="#1d4ed8" stroke-width="2.6" stroke-linecap="round"/><line x1="111.7" y1="30.0" x2="398.3" y2="350.0" stroke="#b42318" stroke-width="2.6" stroke-linecap="round"/><circle cx="147.5" cy="270.0" r="3.5" fill="#fff7d6" stroke="#1d4ed8" stroke-width="2.2"/><circle cx="362.5" cy="110.0" r="3.5" fill="#fff7d6" stroke="#1d4ed8" stroke-width="2.2"/><circle cx="147.5" cy="70.0" r="3.5" fill="#fff7d6" stroke="#b42318" stroke-width="2.2"/><circle cx="93.8" cy="310.0" r="5.5" fill="#fff7d6" stroke="#c9a227" stroke-width="2.2"/><circle cx="362.5" cy="310.0" r="5.5" fill="#fff7d6" stroke="#c9a227" stroke-width="2.2"/><circle cx="255.0" cy="190.0" r="5.5" fill="#fff7d6" stroke="#c9a227" stroke-width="2.2"/><text x="87.8" y="342.0" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="middle" fill="#7a5c00" font-weight="700">A(−1, 0)</text><text x="371.5" y="300.0" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="start" fill="#7a5c00" font-weight="700">B(4, 0)</text><text x="267.0" y="196.0" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="start" fill="#7a5c00" font-weight="700">C(2, 3)</text><text x="371.5" y="114.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="start" fill="#1d4ed8">(4, 5)</text><text x="156.5" y="66.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="start" fill="#b42318">(0, 6)</text><text x="139.5" y="263.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="end" fill="#1d4ed8">(0, 1)</text><text x="400.1" y="60.0" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="end" fill="#1d4ed8" font-weight="700" font-style="italic">x − y + 1 = 0</text><text x="400.1" y="342.0" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="start" fill="#b42318" font-weight="700" font-style="italic">3x + 2y − 12 = 0</text><line x1="255.0" y1="190.0" x2="255.0" y2="310.0" stroke="#15803d" stroke-width="1.6" stroke-dasharray="5 4"/><text x="261.0" y="256.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="start" fill="#15803d" font-weight="700">h = 3</text><text x="182.4" y="296.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#15803d" font-weight="700">base = 5</text><rect x="324.9" y="172.0" width="145.0" height="74.0" rx="8" fill="#ffffff" stroke="#c7d2e5" stroke-width="1.2"/><text x="397.4" y="193.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#374151">Area of ΔABC</text><text x="397.4" y="214.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#374151">= ½ × 5 × 3</text><text x="397.4" y="235.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#7a5c00" font-weight="700">= 7.5 sq units</text>
</svg>
"""),
],
"formulas": [
("Linear equation in two variables", "ax + by + c = 0, a² + b² ≠ 0", "2x + 3y − 12 = 0; solutions (0, 4), (3, 2), (6, 0)"),
("Pair of linear equations", "a₁x + b₁y + c₁ = 0, a₂x + b₂y + c₂ = 0", "x − 2y = 0, 3x + 4y − 20 = 0"),
("Intersecting lines", "a₁/a₂ ≠ b₁/b₂ → unique solution, consistent", "x + y = 5, x − y = 1: 1 ≠ −1 → (3, 2)"),
("Coincident lines", "a₁/a₂ = b₁/b₂ = c₁/c₂ → infinitely many, dependent", "2x + 3y = 9, 4x + 6y = 18: 1/2 = 1/2 = 1/2"),
("Parallel lines", "a₁/a₂ = b₁/b₂ ≠ c₁/c₂ → no solution, inconsistent", "x + 2y = 4, 2x + 4y = 12: 1/2 = 1/2 ≠ 1/3"),
("Consistent pair", "has at least one solution (unique or infinitely many)", "intersecting or coincident lines"),
("Substitution", "y = f(x) from one equation → put into the other", "y = 7 − 2x into 3x − 2y = 7 → x = 3"),
("Elimination", "make one coefficient equal, then add or subtract", "(28x − 12y = 8000) − (27x − 12y = 6000) → x = 2000"),
("Special results (algebra)", "true statement (0 = 0) → infinitely many; false (0 = 4) → none", "x + 2y = 4, 2x + 4y = 12 → 8 = 12, no solution"),
("Two-digit number", "10 × (tens digit) + (units digit); reversed = 10y + x", "digits 5 and 7: 57, reversed 75"),
],
"worked": [
("For what value of k will the pair kx + 3y = k − 3 and 12x + ky = k have no solution? (1 mark)", """
<p class="ans">No solution needs a₁/a₂ = b₁/b₂ ≠ c₁/c₂. k/12 = 3/k gives k² = 36, so k = 6 or −6. For k = 6 the ratios are 1/2, 1/2, 3/6 = 1/2 — all equal (infinitely many), so reject. For k = −6 they are −1/2, −1/2, (−9)/(−6) = 3/2 — the third differs. Hence <b>k = −6</b>.</p>
"""),
("Without drawing, state whether each pair is consistent or inconsistent: (i) 3x + 2y = 5, 2x − 3y = 7 (ii) 2x − 3y = 8, 4x − 6y = 9. (2 marks)", """
<ol>
<li><b>(i)</b> a₁/a₂ = 3/2, b₁/b₂ = 2/(−3) = −2/3. Since 3/2 ≠ −2/3, the lines intersect: unique solution, <b>consistent</b>.</li>
<li><b>(ii)</b> a₁/a₂ = 2/4 = 1/2, b₁/b₂ = −3/−6 = 1/2, c₁/c₂ = 8/9. Since 1/2 = 1/2 ≠ 8/9, the lines are parallel: no solution, <b>inconsistent</b>.</li>
</ol>
"""),
("Solve by substitution: s − t = 3 and s/3 + t/2 = 6. (2 marks)", """
<ol>
<li>Clear fractions in the second equation (× 6): 2s + 3t = 36.</li>
<li>From s − t = 3: s = t + 3.</li>
<li>Substitute: 2(t + 3) + 3t = 36 ⇒ 5t + 6 = 36 ⇒ t = 6.</li>
<li>s = 6 + 3 = 9.</li>
<li>Check: 9 − 6 = 3 ✓; 9/3 + 6/2 = 3 + 3 = 6 ✓.  <b>s = 9, t = 6.</b></li>
</ol>
"""),
("A taxi charges a fixed amount plus a fixed rate per km. A 10 km journey costs ₹180 and a 15 km journey costs ₹255. Find the fixed charge, the rate per km, and the fare for 25 km. (3 marks)", """
<ol>
<li>Let the fixed charge be ₹x and the rate ₹y per km. Then x + 10y = 180 …(1) and x + 15y = 255 …(2).</li>
<li>(2) − (1): 5y = 75 ⇒ y = 15.</li>
<li>From (1): x = 180 − 150 = 30.</li>
<li>Fare for 25 km = 30 + 25 × 15 = 30 + 375 = ₹405.</li>
</ol>
<p class="ans">Fixed charge <b>₹30</b>, rate <b>₹15 per km</b>, fare for 25 km <b>₹405</b>. (Check: 30 + 150 = 180 ✓, 30 + 225 = 255 ✓.)</p>
"""),
("The sum of the digits of a two-digit number is 12. The number obtained by reversing the digits is 18 more than the original number. Find the number. (3 marks)", """
<ol>
<li>Let the tens digit be x and the units digit y. Number = 10x + y; reversed number = 10y + x.</li>
<li>x + y = 12 …(1)</li>
<li>(10y + x) − (10x + y) = 18 ⇒ 9y − 9x = 18 ⇒ y − x = 2 …(2)</li>
<li>Adding (1) and (2): 2y = 14 ⇒ y = 7, so x = 5.</li>
</ol>
<p class="ans">The number is <b>57</b>. Check: 5 + 7 = 12 ✓; 75 − 57 = 18 ✓.</p>
"""),
("Find a and b for which the pair 2x + 3y = 7 and (a − b)x + (a + b)y = 3a + b − 2 has infinitely many solutions. (3 marks)", """
<ol>
<li>Infinitely many solutions: 2/(a − b) = 3/(a + b) = 7/(3a + b − 2).</li>
<li>From the first two: 2(a + b) = 3(a − b) ⇒ 2a + 2b = 3a − 3b ⇒ a = 5b …(1)</li>
<li>From the last two: 3(3a + b − 2) = 7(a + b) ⇒ 9a + 3b − 6 = 7a + 7b ⇒ 2a − 4b = 6 ⇒ a − 2b = 3 …(2)</li>
<li>Substitute (1) in (2): 5b − 2b = 3 ⇒ b = 1, a = 5.</li>
<li>Check: second equation becomes 4x + 6y = 14, which is exactly 2 × (2x + 3y = 7) ✓.</li>
</ol>
<p class="ans"><b>a = 5, b = 1.</b></p>
"""),
("Solve graphically: x − y + 1 = 0 and 3x + 2y − 12 = 0. Find the coordinates of the vertices of the triangle formed by these lines and the x-axis, and find its area. (5 marks)", """
<ol>
<li><b>Tables.</b> x − y + 1 = 0, i.e. y = x + 1: (−1, 0), (0, 1), (4, 5). 3x + 2y − 12 = 0, i.e. y = (12 − 3x)/2: (0, 6), (2, 3), (4, 0).</li>
<li><b>Plot</b> both lines on the same axes (Fig. 3). They meet at <b>C(2, 3)</b>, so the solution is <b>x = 2, y = 3</b>.</li>
<li>Verify: 2 − 3 + 1 = 0 ✓; 6 + 6 − 12 = 0 ✓.</li>
<li><b>Meeting the x-axis</b> (put y = 0): first line x = −1 → A(−1, 0); second line 3x = 12 → B(4, 0).</li>
<li>Vertices of the triangle: <b>A(−1, 0), B(4, 0), C(2, 3)</b>.</li>
<li>Base AB = 4 − (−1) = 5 units; height = y-coordinate of C = 3 units.</li>
<li>Area = ½ × base × height = ½ × 5 × 3 = <b>7.5 square units</b>.</li>
</ol>
"""),
("A fraction becomes 4/5 if 1 is added to both its numerator and denominator. If 5 is subtracted from both, it becomes 1/2. (i) Form the pair of equations. (ii) Check, using the ratios, that the pair has a unique solution. (iii) Solve it by elimination and find the fraction. (5 marks)", """
<p><b>(i)</b> Let the fraction be x/y.</p>
<ol>
<li>(x + 1)/(y + 1) = 4/5 ⇒ 5x + 5 = 4y + 4 ⇒ 5x − 4y = −1 …(1)</li>
<li>(x − 5)/(y − 5) = 1/2 ⇒ 2x − 10 = y − 5 ⇒ 2x − y = 5 …(2)</li>
</ol>
<p><b>(ii)</b> a₁/a₂ = 5/2, b₁/b₂ = −4/−1 = 4. Since 5/2 ≠ 4, the lines intersect: a unique solution exists.</p>
<p><b>(iii)</b></p>
<ol>
<li>(2) × 4: 8x − 4y = 20 …(3)</li>
<li>(3) − (1): 3x = 21 ⇒ x = 7.</li>
<li>From (2): y = 2(7) − 5 = 9.</li>
<li>Check: 8/10 = 4/5 ✓; 2/4 = 1/2 ✓.</li>
</ol>
<p class="ans">The fraction is <b>7/9</b>.</p>
"""),
],
"mistakes": [
("Stopping after a₁/a₂ = b₁/b₂", "a₁/a₂ = b₁/b₂, so the pair has no solution.", "Equal a- and b-ratios only mean parallel or coincident. Check c₁/c₂: equal → infinitely many; unequal → no solution."),
("Mixing forms when comparing ratios", "Takes c₁ from 2x + 3y − 9 = 0 and c₂ from 4x + 6y = 18, gets c₁/c₂ = −1/2.", "Write both equations in the same form first. As 2x + 3y − 9 = 0 and 4x + 6y − 18 = 0: c₁/c₂ = −9/−18 = 1/2."),
("Not testing both values of k", "k² = 36, so k = ±6.", "Put each value back into all three ratios. For ‘no solution’ only k = −6 works; k = 6 gives coincident lines."),
("Misreading 0 = 0", "0 = 0, so x = 0 and y = 0.", "A true statement like 0 = 0 means infinitely many solutions (coincident lines). A false one like 0 = 4 means no solution."),
("Writing a two-digit number as xy", "Number = xy, reversed = yx.", "Number = 10x + y (x = tens digit), reversed = 10y + x."),
("Plotting only two points, or uneven scales", "Two points per line, scale changed halfway along an axis.", "Plot at least three points per line on one uniform scale, label each line with its equation, and mark the point of intersection with its coordinates."),
("No final answer in words", "x = 30, y = 15.", "Fixed charge = ₹30 and rate = ₹15 per km. State what each variable stood for, with units."),
],
"revision": [
"Linear equation in two variables: ax + by + c = 0, a and b not both zero; its graph is a straight line.",
"Each equation alone has infinitely many solutions; a pair is needed to fix one answer.",
"Solution of a pair = point common to both lines.",
"Intersecting lines → unique solution → consistent: a₁/a₂ ≠ b₁/b₂.",
"Coincident lines → infinitely many → dependent (consistent): a₁/a₂ = b₁/b₂ = c₁/c₂.",
"Parallel lines → no solution → inconsistent: a₁/a₂ = b₁/b₂ ≠ c₁/c₂.",
"Write both equations in the same form before comparing ratios.",
"Graph: at least 3 points per line; x = 0 and y = 0 give the intercepts.",
"A line meets the x-axis where y = 0 and the y-axis where x = 0.",
"Substitution: make one variable the subject (coefficient ±1 is easiest), put it in the other equation.",
"Elimination: equalise one coefficient, then subtract (same signs) or add (opposite signs).",
"Algebra gives a true statement (e.g. 18 = 18) → infinitely many; false (8 = 12) → no solution.",
"Two-digit number = 10x + y; reversed = 10y + x.",
"Ages: shift both ages by the same number of years.",
"Always verify in both original equations and answer in words with units.",
"Not in 2026–27: cross-multiplication method and equations reducible to linear form.",
],
"practice": [
("cbse-class-10-maths-standard-mock-tests.html", "Class 10 Mathematics Standard mock tests"),
("cbse-class-10-maths-basic-mock-tests.html", "Class 10 Mathematics Basic mock tests"),
("virtual-labs/mathematics/03-pair-of-linear-equations-lab.html", "Virtual lab: pair of linear equations"),
("formula-board/", "Formula Board revision cards"),
],
}
