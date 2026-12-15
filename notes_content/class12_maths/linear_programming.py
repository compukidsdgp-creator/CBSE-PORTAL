"""Class 12 Mathematics — Chapter 12: Linear Programming (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "linear-programming",
"class": "12", "subject": "Mathematics", "subject_slug": "maths", "number": 12,
"title": "Linear Programming",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit V · Linear Programming",
"description": "CBSE Class 12 Maths Chapter 12 notes: objective function, constraints, feasible region, corner point method, unbounded regions, multiple and no solutions — with accurate graphs, solved board questions and common mistakes.",
"glance": """
<p>Linear programming finds the <b>greatest or least value</b> of a linear expression such as Z = 250x + 75y when x and y must obey several linear inequalities. You draw the inequalities, find the region they share, and compare Z at its corners. Unit V is this one chapter and carries <b>5 marks</b>. The CBSE 2026–27 sample paper asks one 2-mark question (write the constraints of a given region) and one 3-mark question (solve graphically).</p>
<ul>
  <li>Solve a maximum or minimum problem graphically by the corner point method.</li>
  <li>Write the constraints when the feasible region is drawn for you.</li>
  <li>Test an unbounded region with an open half-plane.</li>
  <li>Recognise many optimal solutions, or no feasible solution.</li>
  <li>Find the condition on p and q when Z = px + qy is optimal at two corners.</li>
</ul>
""",
"concepts": [
("What a linear programming problem is", """
<p>A furniture dealer has ₹50,000 to invest and space for at most 60 pieces. A table costs ₹2,500 and a chair ₹500. The profit is ₹250 on a table and ₹75 on a chair. How many of each should the dealer buy to earn the most?</p>
<p>Buying only tables gives 20 tables (the money runs out) and ₹5,000 profit. Buying only chairs gives 60 chairs (the space runs out) and ₹4,500. A mixture may do better, and there are many mixtures. We need a method that finds the best one without trying them all.</p>
<p>Problems that ask for the greatest profit, least cost or least use of resources are <b>optimisation problems</b>. A <b>linear programming problem (LPP)</b> is the special case in which we find the optimal value (maximum or minimum) of a <b>linear function</b> of some variables, where the variables are <b>non-negative</b> and satisfy a set of <b>linear inequalities</b>. “Linear” means that every relation used is of the first degree. “Programming” means planning a course of action.</p>
"""),
("Writing the problem in mathematical form", """
<p>Let the dealer buy x tables and y chairs. Each condition becomes an inequality:</p>
<ul>
  <li><b>Money:</b> 2500x + 500y ≤ 50000, i.e. 5x + y ≤ 100.</li>
  <li><b>Space:</b> x + y ≤ 60.</li>
  <li><b>Numbers of pieces cannot be negative:</b> x ≥ 0, y ≥ 0.</li>
</ul>
<p class="eq">Maximise Z = 250x + 75y &nbsp; subject to &nbsp; 5x + y ≤ 100, &nbsp; x + y ≤ 60, &nbsp; x ≥ 0, y ≥ 0</p>
<p>The names of the parts are often asked:</p>
<ul>
  <li><b>Decision variables:</b> x and y, the quantities to be decided.</li>
  <li><b>Objective function:</b> the linear function Z = ax + by (a, b constants) to be maximised or minimised.</li>
  <li><b>Constraints:</b> the linear inequalities or equations that restrict the variables.</li>
  <li><b>Non-negative restrictions:</b> x ≥ 0, y ≥ 0. They keep the whole graph in the <b>first quadrant</b>.</li>
</ul>
<p>“At most” and “not more than” give ≤. “At least” and “not less than” give ≥.</p>
"""),
("Drawing one constraint", """
<p>The line ax + by = c divides the plane into two half-planes. The inequality is satisfied on one side only. To draw it:</p>
<ol>
  <li>Replace the sign by “=” and draw the line through two points. The intercepts are quickest: put y = 0, then x = 0.</li>
  <li>Choose a <b>test point</b> not on the line. The origin is easiest.</li>
  <li>If the test point satisfies the inequality, shade its side. If not, shade the other side.</li>
</ol>
<p>If the line passes <b>through the origin</b>, as y = 2x does, O cannot be the test point. Use a point such as (3, 1) instead (Fig. 1). With ≤ or ≥, points on the line are included, so draw a <b>solid</b> line.</p>
<p>Do not guess the side from the sign. y ≤ 2x and 2x − y ≥ 0 are the same condition with opposite signs.</p>
"""),
("Feasible region, feasible solution, optimal solution", """
<ul>
  <li><b>Feasible region:</b> the region common to <b>all</b> the constraints, including x ≥ 0 and y ≥ 0. The rest of the plane is the <b>infeasible region</b>.</li>
  <li><b>Feasible solution:</b> any point inside or on the boundary of the feasible region. Any point outside it is an <b>infeasible solution</b>.</li>
  <li><b>Optimal (feasible) solution:</b> a feasible point at which Z has its maximum or minimum value.</li>
</ul>
<p>In the dealer's problem the feasible region is OABC (Fig. 2). The point (10, 40) is feasible, as it satisfies every constraint. The point (25, 40) is infeasible: 25 + 40 = 65 is more than 60. One failed constraint is enough.</p>
<p>A <b>corner point</b> (vertex) is a point of the feasible region where two boundary lines meet. A region is <b>bounded</b> if it can be enclosed in a circle; otherwise it is <b>unbounded</b>, which means that it extends indefinitely in some direction.</p>
"""),
("Why the answer is found at a corner", """
<p>The feasible region has infinitely many points, so we cannot test them all. Two theorems reduce the work to a few points. Let R be the feasible region (a convex polygon) of an LPP and let Z = ax + by be the objective function.</p>
<ul>
  <li><b>Theorem 1:</b> if Z has an optimal value, where x and y are subject to linear constraints, this value must occur at a <b>corner point</b> of R.</li>
  <li><b>Theorem 2:</b> if R is <b>bounded</b>, Z has <b>both</b> a maximum and a minimum on R, and each occurs at a corner point.</li>
</ul>
<p>“Convex” means that the segment joining any two points of the region stays inside it. NCERT states the theorems without proof, but the reason can be seen in Fig. 2. For each profit k, the points with 250x + 75y = k form a line. As k increases, this line moves parallel to itself. The last place where it touches the region must be a corner, or a whole edge if the line is parallel to that edge.</p>
"""),
("The corner point method", """
<ol>
  <li>Draw the constraints, shade the feasible region, and find its corner points. Read them from the graph or solve the equations of the two lines meeting there.</li>
  <li>Evaluate Z = ax + by at each corner point. Let <b>M</b> be the largest and <b>m</b> the smallest of these values.</li>
  <li><b>Region bounded:</b> M is the maximum and m is the minimum of Z.</li>
  <li><b>Region unbounded:</b>
    <ul>
      <li>M is the maximum only if the open half-plane <b>ax + by &gt; M</b> has no point in common with the feasible region. Otherwise Z has no maximum.</li>
      <li>m is the minimum only if the open half-plane <b>ax + by &lt; m</b> has no point in common with the feasible region. Otherwise Z has no minimum.</li>
    </ul></li>
</ol>
<p><b>The dealer's problem solved.</b> To find B, solve 5x + y = 100 and x + y = 60. Subtracting, 4x = 40, so x = 10 and y = 50.</p>
<table>
<tr><th>Corner point</th><th>Z = 250x + 75y</th></tr>
<tr><td>O(0, 0)</td><td>0</td></tr>
<tr><td>A(20, 0)</td><td>5000</td></tr>
<tr><td>B(10, 50)</td><td>2500 + 3750 = <b>6250 (maximum)</b></td></tr>
<tr><td>C(0, 60)</td><td>4500</td></tr>
</table>
<p>The region is bounded, so the maximum profit is <b>₹6,250</b>, from 10 tables and 50 chairs.</p>
<p>A point where two lines cross is a corner only if it satisfies <b>all</b> the constraints. The points (0, 100) and (60, 0) lie on the lines of Fig. 2 but are outside the region, so they are not used.</p>
"""),
("More than one optimal solution", """
<p>Sometimes two corner points give the same best value. Then <b>every point of the segment joining them</b> gives that value too, so the problem has <b>infinitely many</b> optimal solutions. This happens when the line Z = constant is parallel to an edge of the region.</p>
<p>In Fig. 3(a), Z = 2x + 4y is 48 at both D(0, 12) and C(8, 8). On the edge DC we have x + 2y = 24, so Z = 2(x + 2y) = 48 all along it. For example, (4, 10) gives 8 + 40 = 48.</p>
<p><b>Condition on p and q.</b> If Z = px + qy (p, q &gt; 0) has its maximum at both (4, 3) and (0, 5), the two values are equal: 4p + 3q = 5q, so q = 2p.</p>
"""),
("Unbounded feasible region", """
<p>Theorem 2 does not apply here. A maximum or a minimum may or may not exist; if it does, it is at a corner point (Theorem 1). The half-plane test in step 4 is therefore part of the answer.</p>
<ul>
  <li><b>Minimum exists, Fig. 4(a).</b> For Z = 2x + 3y the corner values are 12, 9 and 12, so m = 9. The half-plane 2x + 3y &lt; 9 has no point in common with the region. Hence 9 is the minimum.</li>
  <li><b>No maximum, Fig. 4(b).</b> For Z = −x + 3y the corner values are 8 and −4, so M = 8. The half-plane −x + 3y &gt; 8 shares points with the region; for example, (3, 5) is feasible and gives Z = 12. Hence Z has no maximum.</li>
</ul>
<p>Use a <b>dashed</b> line for ax + by = m or M: the half-plane is open, so its boundary is not included.</p>
<p>The test is for unbounded regions only. For a bounded region, writing “the region is bounded” is enough.</p>
"""),
("No feasible region", """
<p>The constraints may contradict each other. In Fig. 5(a), x + y ≥ 8 and 3x + 5y ≤ 15 with x, y ≥ 0 have no common point: the second keeps x at most 5 and y at most 3, and x + y never more than 5. So there is <b>no feasible region</b>, no feasible solution, and no maximum or minimum.</p>
<p>Keep two endings apart. “No feasible solution” means that the region is empty. “No maximum” (or “no minimum”) means that the region exists but Z has no greatest (or least) value on it.</p>
"""),
("The standard NCERT problems at a glance", """
<p>All have x ≥ 0, y ≥ 0. Draw each one once; together they cover every type of ending.</p>
<table>
<tr><th>Problem</th><th>Corner points → Z</th><th>Result</th></tr>
<tr><td>Max Z = 4x + y; x + y ≤ 50, 3x + y ≤ 90</td><td>(0, 0) → 0; (30, 0) → 120; (20, 30) → 110; (0, 50) → 50</td><td>Max 120 at (30, 0)</td></tr>
<tr><td>Min Z = 200x + 500y; x + 2y ≥ 10, 3x + 4y ≤ 24</td><td>(0, 5) → 2500; (4, 3) → 2300; (0, 6) → 3000</td><td>Min 2300 at (4, 3)</td></tr>
<tr><td>Min and max Z = 3x + 9y; x + 3y ≤ 60, x + y ≥ 10, x ≤ y</td><td>(0, 10) → 90; (5, 5) → 60; (15, 15) → 180; (0, 20) → 180</td><td>Min 60 at (5, 5); max 180 at every point joining (15, 15) and (0, 20)</td></tr>
<tr><td>Min Z = −50x + 20y; 2x − y ≥ −5, 3x + y ≥ 3, 2x − 3y ≤ 12</td><td>(0, 5) → 100; (0, 3) → 60; (1, 0) → −50; (6, 0) → −300</td><td>Unbounded; −50x + 20y &lt; −300 shares points with the region, so no minimum</td></tr>
<tr><td>Min Z = 3x + 2y; x + y ≥ 8, 3x + 5y ≤ 15</td><td>none</td><td>No feasible region</td></tr>
</table>
"""),
("Writing the constraints from a given graph", """
<p>This reverses the usual work, and it is the 2-mark question in the 2026–27 sample paper.</p>
<ol>
  <li>For each boundary line, read two points and write its equation. With intercepts (a, 0) and (0, b), it is x/a + y/b = 1. A line through O and (h, k) is y = (k/h)x.</li>
  <li>Take a point <b>inside</b> the shaded region and put it in the left-hand side. This decides ≤ or ≥.</li>
  <li>Do the same for every boundary line. Add <b>x ≥ 0 and y ≥ 0</b> when the axes are boundaries.</li>
</ol>
<p><i>Syllabus note:</i> for this unit the 2026–27 syllabus lists the terms, the graphical method in two variables, bounded and unbounded regions, and optimal solutions with up to three non-trivial constraints (constraints other than x ≥ 0, y ≥ 0).</p>
"""),
],
"diagrams": [
("half-planes", "Graph of one constraint with x ≥ 0, y ≥ 0: draw the line, then use a test point to choose the side.", """
<svg viewBox="0 0 560 314" role="img" aria-labelledby="t-hp" xmlns="http://www.w3.org/2000/svg">
<title id="t-hp">Shading the half-plane of a linear constraint</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="130" y="20" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(a) line not through O</text>
<text x="424" y="20" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(b) line through O</text>
<polygon points="36,232 212,232 36,112" fill="#1d4ed8" fill-opacity="0.16"/>
<line x1="36" y1="232" x2="256" y2="232" stroke="#374151" stroke-width="1.6"/><path d="M264 232 l-9 -4 v8 Z" fill="#374151"/>
<line x1="36" y1="232" x2="36" y2="64" stroke="#374151" stroke-width="1.6"/><path d="M36 56 l-4 9 h8 Z" fill="#374151"/>
<text x="268" y="237" font-size="13" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">X</text>
<text x="36" y="51" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">Y</text>
<text x="30" y="247" font-size="13" text-anchor="end" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">O</text>
<line x1="80" y1="229" x2="80" y2="235" stroke="#374151"/><text x="80" y="249" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">2</text>
<line x1="124" y1="229" x2="124" y2="235" stroke="#374151"/><text x="124" y="249" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">4</text>
<line x1="168" y1="229" x2="168" y2="235" stroke="#374151"/><text x="168" y="249" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">6</text>
<line x1="212" y1="229" x2="212" y2="235" stroke="#374151"/><text x="212" y="249" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">8</text>
<line x1="33" y1="172" x2="39" y2="172" stroke="#374151"/><text x="29" y="176" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">2</text>
<line x1="33" y1="112" x2="39" y2="112" stroke="#374151"/><text x="29" y="116" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">4</text>
<line x1="20.6" y1="101.5" x2="242.8" y2="253" stroke="#1d4ed8" stroke-width="2.4"/>
<circle cx="212" cy="232" r="4" fill="#1d4ed8"/>
<circle cx="36" cy="112" r="4" fill="#1d4ed8"/>
<circle cx="36" cy="232" r="4" fill="#b91c1c"/>
<text x="216" y="223" font-size="13" text-anchor="start" fill="#1d4ed8" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(8, 0)</text>
<text x="45" y="106" font-size="13" text-anchor="start" fill="#1d4ed8" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(0, 4)</text>
<text x="137.6" y="168.5" font-size="13" text-anchor="start" fill="#1d4ed8" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">x + 2y = 8</text>
<text x="48.1" y="203.5" font-size="13" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">x + 2y ≤ 8</text>
<polygon points="330,232 504,232 504,70 411,70" fill="#1d4ed8" fill-opacity="0.16"/>
<line x1="330" y1="232" x2="510" y2="232" stroke="#374151" stroke-width="1.6"/><path d="M518 232 l-9 -4 v8 Z" fill="#374151"/>
<line x1="330" y1="232" x2="330" y2="64" stroke="#374151" stroke-width="1.6"/><path d="M330 56 l-4 9 h8 Z" fill="#374151"/>
<text x="522" y="237" font-size="13" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">X</text>
<text x="330" y="51" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">Y</text>
<text x="334" y="247" font-size="13" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">O</text>
<line x1="360" y1="229" x2="360" y2="235" stroke="#374151"/><text x="360" y="249" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">1</text>
<line x1="390" y1="229" x2="390" y2="235" stroke="#374151"/><text x="390" y="249" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">2</text>
<line x1="420" y1="229" x2="420" y2="235" stroke="#374151"/><text x="420" y="249" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">3</text>
<line x1="450" y1="229" x2="450" y2="235" stroke="#374151"/><text x="450" y="249" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">4</text>
<line x1="480" y1="229" x2="480" y2="235" stroke="#374151"/><text x="480" y="249" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">5</text>
<line x1="327" y1="172" x2="333" y2="172" stroke="#374151"/><text x="323" y="176" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">2</text>
<line x1="327" y1="112" x2="333" y2="112" stroke="#374151"/><text x="323" y="116" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">4</text>
<line x1="319.5" y1="253" x2="412.5" y2="67" stroke="#1d4ed8" stroke-width="2.4"/>
<circle cx="360" cy="172" r="4" fill="#1d4ed8"/>
<circle cx="390" cy="112" r="4" fill="#1d4ed8"/>
<circle cx="420" cy="202" r="4" fill="#b91c1c"/>
<text x="369" y="177" font-size="13" text-anchor="start" fill="#1d4ed8" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(1, 2)</text>
<text x="399" y="117" font-size="13" text-anchor="start" fill="#1d4ed8" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(2, 4)</text>
<text x="412.6" y="86.5" font-size="13" text-anchor="start" fill="#1d4ed8" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">y = 2x</text>
<text x="430" y="220" font-size="12" text-anchor="middle" fill="#b91c1c" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">test point (3, 1)</text>
<text x="432" y="149.5" font-size="13" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">y ≤ 2x</text>
<text x="130" y="280" font-size="12.5" text-anchor="middle" fill="#1f2937" stroke="#fff" stroke-width="3" paint-order="stroke">Test O: 0 ≤ 8 is true,</text>
<text x="130" y="298" font-size="12.5" text-anchor="middle" fill="#1f2937" stroke="#fff" stroke-width="3" paint-order="stroke">so shade the side with O.</text>
<text x="424" y="280" font-size="12.5" text-anchor="middle" fill="#1f2937" stroke="#fff" stroke-width="3" paint-order="stroke">O is on the line. Test (3, 1):</text>
<text x="424" y="298" font-size="12.5" text-anchor="middle" fill="#1f2937" stroke="#fff" stroke-width="3" paint-order="stroke">1 ≤ 6 is true, so shade that side.</text>
</g>
</svg>
"""),
("dealer", "Furniture dealer's problem: feasible region OABC. Profit is greatest at the corner B(10, 50).", """
<svg viewBox="0 0 540 404" role="img" aria-labelledby="t-dl" xmlns="http://www.w3.org/2000/svg">
<title id="t-dl">Feasible region OABC of the furniture dealer's problem</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<polygon points="84,372 206,372 145,217 84,186" fill="#15803d" fill-opacity="0.2"/>
<line x1="84" y1="372" x2="486.6" y2="372" stroke="#374151" stroke-width="1.6"/><path d="M494.6 372 l-9 -4 v8 Z" fill="#374151"/>
<line x1="84" y1="372" x2="84" y2="43.4" stroke="#374151" stroke-width="1.6"/><path d="M84 35.4 l-4 9 h8 Z" fill="#374151"/>
<text x="498.6" y="377" font-size="13" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">X</text>
<text x="84" y="30.4" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">Y</text>
<text x="78" y="387" font-size="13" text-anchor="end" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">O</text>
<line x1="145" y1="369" x2="145" y2="375" stroke="#374151"/><text x="145" y="389" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">10</text>
<line x1="206" y1="369" x2="206" y2="375" stroke="#374151"/><text x="206" y="389" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">20</text>
<line x1="267" y1="369" x2="267" y2="375" stroke="#374151"/><text x="267" y="389" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">30</text>
<line x1="328" y1="369" x2="328" y2="375" stroke="#374151"/><text x="328" y="389" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">40</text>
<line x1="389" y1="369" x2="389" y2="375" stroke="#374151"/><text x="389" y="389" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">50</text>
<line x1="450" y1="369" x2="450" y2="375" stroke="#374151"/><text x="450" y="389" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">60</text>
<line x1="81" y1="310" x2="87" y2="310" stroke="#374151"/><text x="77" y="314" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">20</text>
<line x1="81" y1="248" x2="87" y2="248" stroke="#374151"/><text x="77" y="252" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">40</text>
<line x1="81" y1="124" x2="87" y2="124" stroke="#374151"/><text x="77" y="128" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">80</text>
<line x1="81" y1="62" x2="87" y2="62" stroke="#374151"/><text x="77" y="66" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">100</text>
<line x1="84" y1="62" x2="206" y2="372" stroke="#1d4ed8" stroke-width="2.2"/>
<line x1="84" y1="186" x2="450" y2="372" stroke="#b45309" stroke-width="2.2"/>
<line x1="84" y1="113.7" x2="236.5" y2="372" stroke="#b91c1c" stroke-width="1.8" stroke-dasharray="6 4"/>
<circle cx="84" cy="372" r="4" fill="#1f2937"/>
<circle cx="206" cy="372" r="4" fill="#1f2937"/>
<circle cx="145" cy="217" r="4" fill="#1f2937"/>
<circle cx="84" cy="186" r="4" fill="#1f2937"/>
<text x="198" y="363" font-size="13" text-anchor="end" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">A(20, 0)</text>
<text x="155" y="212" font-size="13" text-anchor="start" fill="#b91c1c" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">B(10, 50)</text>
<text x="75" y="191" font-size="13" text-anchor="end" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">C(0, 60)</text>
<text x="103.9" y="84.8" font-size="13" text-anchor="start" fill="#1d4ed8" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">5x + y = 100</text>
<text x="323.8" y="297.8" font-size="13" text-anchor="start" fill="#b45309" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">x + y = 60</text>
<text x="248.7" y="127.1" font-size="13" text-anchor="start" fill="#b91c1c" stroke="#fff" stroke-width="3" paint-order="stroke">dashed: 250x + 75y = 6250,</text>
<text x="248.7" y="144.1" font-size="13" text-anchor="start" fill="#b91c1c" stroke="#fff" stroke-width="3" paint-order="stroke">the last profit line to touch the region</text>
<text x="97.4" y="303.8" font-size="13" text-anchor="start" fill="#15803d" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">feasible</text>
<text x="97.4" y="319.8" font-size="13" text-anchor="start" fill="#15803d" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">region</text>
</g>
</svg>
"""),
("bounded-regions", "Bounded regions: (a) the maximum is reached all along the edge DC; (b) the maximum is at one corner, R.", """
<svg viewBox="0 0 560 312" role="img" aria-labelledby="t-bd" xmlns="http://www.w3.org/2000/svg">
<title id="t-bd">Two bounded feasible regions with their corner points</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="140" y="18" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(a) Z = 2x + 4y</text>
<text x="425" y="18" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(b) Z = 3x + 5y</text>
<polygon points="40,153 100,199.5 200,122 40,60" fill="#15803d" fill-opacity="0.2"/>
<line x1="40" y1="246" x2="238" y2="246" stroke="#374151" stroke-width="1.6"/><path d="M246 246 l-9 -4 v8 Z" fill="#374151"/>
<line x1="40" y1="246" x2="40" y2="44.5" stroke="#374151" stroke-width="1.6"/><path d="M40 36.5 l-4 9 h8 Z" fill="#374151"/>
<text x="250" y="251" font-size="13" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">X</text>
<text x="40" y="31.5" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">Y</text>
<text x="34" y="261" font-size="13" text-anchor="end" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">O</text>
<line x1="80" y1="243" x2="80" y2="249" stroke="#374151"/><text x="80" y="263" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">2</text>
<line x1="120" y1="243" x2="120" y2="249" stroke="#374151"/><text x="120" y="263" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">4</text>
<line x1="160" y1="243" x2="160" y2="249" stroke="#374151"/><text x="160" y="263" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">6</text>
<line x1="200" y1="243" x2="200" y2="249" stroke="#374151"/><text x="200" y="263" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">8</text>
<line x1="37" y1="215" x2="43" y2="215" stroke="#374151"/><text x="33" y="219" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">2</text>
<line x1="37" y1="184" x2="43" y2="184" stroke="#374151"/><text x="33" y="188" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">4</text>
<line x1="37" y1="153" x2="43" y2="153" stroke="#374151"/><text x="33" y="157" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">6</text>
<line x1="37" y1="122" x2="43" y2="122" stroke="#374151"/><text x="33" y="126" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">8</text>
<line x1="37" y1="91" x2="43" y2="91" stroke="#374151"/><text x="33" y="95" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">10</text>
<line x1="37" y1="60" x2="43" y2="60" stroke="#374151"/><text x="33" y="64" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">12</text>
<line x1="40" y1="153" x2="160" y2="246" stroke="#b45309" stroke-width="2.2"/>
<line x1="40" y1="246" x2="232" y2="97.2" stroke="#15803d" stroke-width="2.2"/>
<line x1="40" y1="60" x2="222" y2="130.5" stroke="#1d4ed8" stroke-width="2.2"/>
<line x1="40" y1="60" x2="200" y2="122" stroke="#b91c1c" stroke-width="4.5"/>
<circle cx="40" cy="153" r="4" fill="#1f2937"/>
<circle cx="100" cy="199.5" r="4" fill="#1f2937"/>
<circle cx="200" cy="122" r="4" fill="#1f2937"/>
<circle cx="40" cy="60" r="4" fill="#1f2937"/>
<text x="49" y="149" font-size="12" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">A(0, 6)</text>
<text x="116" y="204.5" font-size="12" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">B(3, 3)</text>
<text x="202" y="145" font-size="12" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">C(8, 8)</text>
<text x="50" y="55" font-size="12" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">D(0, 12)</text>
<text x="144" y="228.9" font-size="12" text-anchor="start" fill="#b45309" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">x + y = 6</text>
<text x="167" y="161" font-size="12" text-anchor="start" fill="#15803d" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">y = x</text>
<text x="142" y="88.8" font-size="12" text-anchor="start" fill="#1d4ed8" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">x + 2y = 24</text>
<polygon points="350,206 470,206 390,126" fill="#15803d" fill-opacity="0.2"/>
<line x1="330" y1="246" x2="524" y2="246" stroke="#374151" stroke-width="1.6"/><path d="M532 246 l-9 -4 v8 Z" fill="#374151"/>
<line x1="330" y1="246" x2="330" y2="48" stroke="#374151" stroke-width="1.6"/><path d="M330 40 l-4 9 h8 Z" fill="#374151"/>
<text x="536" y="251" font-size="13" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">X</text>
<text x="330" y="35" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">Y</text>
<text x="324" y="261" font-size="13" text-anchor="end" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">O</text>
<line x1="370" y1="243" x2="370" y2="249" stroke="#374151"/><text x="370" y="263" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">2</text>
<line x1="410" y1="243" x2="410" y2="249" stroke="#374151"/><text x="410" y="263" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">4</text>
<line x1="450" y1="243" x2="450" y2="249" stroke="#374151"/><text x="450" y="263" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">6</text>
<line x1="490" y1="243" x2="490" y2="249" stroke="#374151"/><text x="490" y="263" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">8</text>
<line x1="327" y1="206" x2="333" y2="206" stroke="#374151"/><text x="323" y="210" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">2</text>
<line x1="327" y1="166" x2="333" y2="166" stroke="#374151"/><text x="323" y="170" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">4</text>
<line x1="327" y1="126" x2="333" y2="126" stroke="#374151"/><text x="323" y="130" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">6</text>
<line x1="327" y1="86" x2="333" y2="86" stroke="#374151"/><text x="323" y="90" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">8</text>
<line x1="330" y1="246" x2="424" y2="58" stroke="#15803d" stroke-width="2.2"/>
<line x1="330" y1="66" x2="510" y2="246" stroke="#1d4ed8" stroke-width="2.2"/>
<line x1="330" y1="206" x2="520" y2="206" stroke="#b45309" stroke-width="2.2"/>
<circle cx="350" cy="206" r="4" fill="#1f2937"/>
<circle cx="470" cy="206" r="4" fill="#1f2937"/>
<circle cx="390" cy="126" r="4" fill="#1f2937"/>
<text x="357" y="222" font-size="12" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">P(1, 2)</text>
<text x="472" y="197" font-size="12" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">Q(7, 2)</text>
<text x="401" y="126" font-size="12" text-anchor="start" fill="#b91c1c" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">R(3, 6)</text>
<text x="429" y="64" font-size="12" text-anchor="start" fill="#15803d" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">y = 2x</text>
<text x="443" y="164" font-size="12" text-anchor="start" fill="#1d4ed8" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">x + y = 9</text>
<text x="422" y="222" font-size="12" text-anchor="start" fill="#b45309" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">y = 2</text>
<text x="140" y="287" font-size="12.5" text-anchor="middle" fill="#1f2937" stroke="#fff" stroke-width="3" paint-order="stroke">Min 18 at B; max 48 at</text>
<text x="140" y="304" font-size="12.5" text-anchor="middle" fill="#b91c1c" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">every point of DC (red)</text>
<text x="425" y="287" font-size="12.5" text-anchor="middle" fill="#b91c1c" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">Max 39 at R(3, 6)</text>
</g>
</svg>
"""),
("unbounded", "Unbounded regions: draw the open half-plane to test whether the corner value is really the minimum or maximum.", """
<svg viewBox="0 0 560 314" role="img" aria-labelledby="t-ub" xmlns="http://www.w3.org/2000/svg">
<title id="t-ub">Testing an unbounded feasible region with an open half-plane</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="140" y="18" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(a) Minimum exists</text>
<text x="425" y="18" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(b) No maximum</text>
<polygon points="36,112 111,202 186,232 243.5,232 243.5,64 36,64" fill="#15803d" fill-opacity="0.2"/>
<polygon points="36,232 148.5,232 36,142" fill="#b91c1c" fill-opacity="0.13"/>
<line x1="36" y1="232" x2="246" y2="232" stroke="#374151" stroke-width="1.6"/><path d="M254 232 l-9 -4 v8 Z" fill="#374151"/>
<line x1="36" y1="232" x2="36" y2="61" stroke="#374151" stroke-width="1.6"/><path d="M36 53 l-4 9 h8 Z" fill="#374151"/>
<text x="258" y="237" font-size="13" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">X</text>
<text x="36" y="48" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">Y</text>
<text x="30" y="247" font-size="13" text-anchor="end" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">O</text>
<line x1="86" y1="229" x2="86" y2="235" stroke="#374151"/><text x="86" y="249" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">2</text>
<line x1="136" y1="229" x2="136" y2="235" stroke="#374151"/><text x="136" y="249" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">4</text>
<line x1="186" y1="229" x2="186" y2="235" stroke="#374151"/><text x="186" y="249" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">6</text>
<line x1="236" y1="229" x2="236" y2="235" stroke="#374151"/><text x="236" y="249" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">8</text>
<line x1="33" y1="172" x2="39" y2="172" stroke="#374151"/><text x="29" y="176" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">2</text>
<line x1="33" y1="112" x2="39" y2="112" stroke="#374151"/><text x="29" y="116" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">4</text>
<line x1="36" y1="112" x2="136" y2="232" stroke="#b45309" stroke-width="2.2"/>
<line x1="36" y1="172" x2="186" y2="232" stroke="#1d4ed8" stroke-width="2.2"/>
<line x1="36" y1="142" x2="148.5" y2="232" stroke="#b91c1c" stroke-width="2" stroke-dasharray="6 4"/>
<circle cx="36" cy="112" r="4" fill="#1f2937"/>
<circle cx="111" cy="202" r="4" fill="#1f2937"/>
<circle cx="186" cy="232" r="4" fill="#1f2937"/>
<text x="45" y="109" font-size="12" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(0, 4)</text>
<text x="118" y="193" font-size="12" text-anchor="start" fill="#b91c1c" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(3, 1)</text>
<text x="188" y="222" font-size="12" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(6, 0)</text>
<text x="136" y="106" font-size="13" text-anchor="middle" fill="#15803d" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">feasible region</text>
<text x="136" y="122" font-size="12" text-anchor="middle" fill="#15803d" stroke="#fff" stroke-width="3" paint-order="stroke">(unbounded)</text>
<text x="74" y="145" font-size="12" text-anchor="start" fill="#b45309" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">x + y = 4</text>
<text x="148.5" y="203.5" font-size="12" text-anchor="start" fill="#1d4ed8" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">x + 3y = 6</text>
<text x="42.2" y="221.5" font-size="12" text-anchor="start" fill="#b91c1c" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">2x + 3y &lt; 9</text>
<polygon points="355,157 430,232 517.5,232 517.5,102.8" fill="#15803d" fill-opacity="0.2"/>
<polygon points="355,157 447.5,64.5 517.5,64.5 517.5,102.8" fill="#b91c1c" fill-opacity="0.22"/>
<line x1="330" y1="232" x2="520" y2="232" stroke="#374151" stroke-width="1.6"/><path d="M528 232 l-9 -4 v8 Z" fill="#374151"/>
<line x1="330" y1="232" x2="330" y2="62" stroke="#374151" stroke-width="1.6"/><path d="M330 54 l-4 9 h8 Z" fill="#374151"/>
<text x="532" y="237" font-size="13" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">X</text>
<text x="330" y="49" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">Y</text>
<text x="324" y="247" font-size="13" text-anchor="end" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">O</text>
<line x1="380" y1="229" x2="380" y2="235" stroke="#374151"/><text x="380" y="249" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">2</text>
<line x1="430" y1="229" x2="430" y2="235" stroke="#374151"/><text x="430" y="249" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">4</text>
<line x1="480" y1="229" x2="480" y2="235" stroke="#374151"/><text x="480" y="249" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">6</text>
<line x1="327" y1="182" x2="333" y2="182" stroke="#374151"/><text x="323" y="186" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">2</text>
<line x1="327" y1="132" x2="333" y2="132" stroke="#374151"/><text x="323" y="136" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">4</text>
<line x1="327" y1="82" x2="333" y2="82" stroke="#374151"/><text x="323" y="86" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">6</text>
<line x1="330" y1="182" x2="448.8" y2="63.2" stroke="#1d4ed8" stroke-width="2.2"/>
<line x1="330" y1="132" x2="430" y2="232" stroke="#b45309" stroke-width="2.2"/>
<line x1="330" y1="165.3" x2="517.5" y2="102.8" stroke="#b91c1c" stroke-width="2" stroke-dasharray="6 4"/>
<circle cx="355" cy="157" r="4" fill="#1f2937"/>
<circle cx="430" cy="232" r="4" fill="#1f2937"/>
<text x="368" y="163" font-size="12" text-anchor="start" fill="#b91c1c" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(1, 3)</text>
<text x="435" y="223" font-size="12" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(4, 0)</text>
<text x="407" y="93" font-size="12" text-anchor="end" fill="#1d4ed8" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">y = x + 2</text>
<text x="473.8" y="93.2" font-size="12" text-anchor="middle" fill="#b91c1c" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">Z > 8 here</text>
<text x="470" y="172" font-size="12" text-anchor="middle" fill="#15803d" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">feasible region</text>
<text x="338.8" y="219.5" font-size="12" text-anchor="start" fill="#b45309" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">x + y = 4</text>
<text x="140" y="278" font-size="12.5" text-anchor="middle" fill="#1f2937" stroke="#fff" stroke-width="3" paint-order="stroke">2x + 3y &lt; 9 has no point in common</text>
<text x="140" y="295" font-size="12.5" text-anchor="middle" fill="#1f2937" stroke="#fff" stroke-width="3" paint-order="stroke">with the region: minimum is 9.</text>
<text x="425" y="278" font-size="12.5" text-anchor="middle" fill="#1f2937" stroke="#fff" stroke-width="3" paint-order="stroke">−x + 3y > 8 shares points (pink)</text>
<text x="425" y="295" font-size="12.5" text-anchor="middle" fill="#1f2937" stroke="#fff" stroke-width="3" paint-order="stroke">with the region: no maximum.</text>
</g>
</svg>
"""),
("empty-and-read", "(a) Constraints that contradict each other give no feasible region. (b) A region whose constraints must be written from the graph.", """
<svg viewBox="0 0 560 300" role="img" aria-labelledby="t-er" xmlns="http://www.w3.org/2000/svg">
<title id="t-er">An empty feasible region, and a feasible region whose constraints are to be read</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="140" y="18" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(a) No feasible region</text>
<text x="425" y="18" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(b) Read the constraints</text>
<polygon points="36,246 156,246 36,180" fill="#1d4ed8" fill-opacity="0.2"/>
<polygon points="228,246 242.4,246 242.4,50.2 36,50.2 36,70" fill="#b45309" fill-opacity="0.2"/>
<line x1="36" y1="246" x2="244.8" y2="246" stroke="#374151" stroke-width="1.6"/><path d="M252.8 246 l-9 -4 v8 Z" fill="#374151"/>
<line x1="36" y1="246" x2="36" y2="48" stroke="#374151" stroke-width="1.6"/><path d="M36 40 l-4 9 h8 Z" fill="#374151"/>
<text x="256.8" y="251" font-size="13" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">X</text>
<text x="36" y="35" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">Y</text>
<text x="30" y="261" font-size="13" text-anchor="end" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">O</text>
<line x1="84" y1="243" x2="84" y2="249" stroke="#374151"/><text x="84" y="263" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">2</text>
<line x1="132" y1="243" x2="132" y2="249" stroke="#374151"/><text x="132" y="263" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">4</text>
<line x1="180" y1="243" x2="180" y2="249" stroke="#374151"/><text x="180" y="263" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">6</text>
<line x1="228" y1="243" x2="228" y2="249" stroke="#374151"/><text x="228" y="263" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">8</text>
<line x1="33" y1="202" x2="39" y2="202" stroke="#374151"/><text x="29" y="206" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">2</text>
<line x1="33" y1="158" x2="39" y2="158" stroke="#374151"/><text x="29" y="162" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">4</text>
<line x1="33" y1="114" x2="39" y2="114" stroke="#374151"/><text x="29" y="118" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">6</text>
<line x1="33" y1="70" x2="39" y2="70" stroke="#374151"/><text x="29" y="74" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">8</text>
<line x1="36" y1="180" x2="156" y2="246" stroke="#1d4ed8" stroke-width="2.2"/>
<line x1="36" y1="70" x2="228" y2="246" stroke="#b45309" stroke-width="2.2"/>
<text x="75.6" y="192.6" font-size="12" text-anchor="start" fill="#1d4ed8" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">3x + 5y = 15</text>
<text x="132" y="178" font-size="12" text-anchor="end" fill="#b45309" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">x + y = 8</text>
<text x="170.4" y="100.8" font-size="13" text-anchor="middle" fill="#b45309" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">x + y ≥ 8</text>
<text x="43.2" y="232.8" font-size="11.5" text-anchor="start" fill="#1d4ed8" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">3x + 5y ≤ 15</text>
<polygon points="330,246 438,246 402,186 330,146" fill="#15803d" fill-opacity="0.2"/>
<line x1="330" y1="246" x2="522.6" y2="246" stroke="#374151" stroke-width="1.6"/><path d="M530.6 246 l-9 -4 v8 Z" fill="#374151"/>
<line x1="330" y1="246" x2="330" y2="48" stroke="#374151" stroke-width="1.6"/><path d="M330 40 l-4 9 h8 Z" fill="#374151"/>
<text x="534.6" y="251" font-size="13" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">X</text>
<text x="330" y="35" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">Y</text>
<text x="324" y="261" font-size="13" text-anchor="end" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">O</text>
<line x1="366" y1="243" x2="366" y2="249" stroke="#374151"/><text x="366" y="263" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">2</text>
<line x1="402" y1="243" x2="402" y2="249" stroke="#374151"/><text x="402" y="263" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">4</text>
<line x1="438" y1="243" x2="438" y2="249" stroke="#374151"/><text x="438" y="263" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">6</text>
<line x1="474" y1="243" x2="474" y2="249" stroke="#374151"/><text x="474" y="263" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">8</text>
<line x1="510" y1="243" x2="510" y2="249" stroke="#374151"/><text x="510" y="263" font-size="11.5" text-anchor="middle" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">10</text>
<line x1="327" y1="206" x2="333" y2="206" stroke="#374151"/><text x="323" y="210" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">2</text>
<line x1="327" y1="166" x2="333" y2="166" stroke="#374151"/><text x="323" y="170" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">4</text>
<line x1="327" y1="126" x2="333" y2="126" stroke="#374151"/><text x="323" y="130" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">6</text>
<line x1="327" y1="86" x2="333" y2="86" stroke="#374151"/><text x="323" y="90" font-size="11.5" text-anchor="end" fill="#4b5563" stroke="#fff" stroke-width="3" paint-order="stroke">8</text>
<line x1="330" y1="66" x2="438" y2="246" stroke="#1d4ed8" stroke-width="2.2"/>
<line x1="330" y1="146" x2="510" y2="246" stroke="#b45309" stroke-width="2.2"/>
<circle cx="330" cy="66" r="4" fill="#1f2937"/>
<circle cx="438" cy="246" r="4" fill="#1f2937"/>
<circle cx="330" cy="146" r="4" fill="#1f2937"/>
<circle cx="510" cy="246" r="4" fill="#1f2937"/>
<circle cx="402" cy="186" r="4" fill="#1f2937"/>
<text x="338" y="66" font-size="12" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(0, 9)</text>
<text x="444" y="238" font-size="12" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(6, 0)</text>
<text x="322" y="151" font-size="12" text-anchor="end" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(0, 5)</text>
<text x="505" y="235" font-size="12" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(10, 0)</text>
<text x="411" y="181" font-size="12" text-anchor="start" fill="#1f2937" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">(4, 3)</text>
<text x="367" y="109" font-size="14" text-anchor="start" fill="#1d4ed8" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">l₁</text>
<text x="467" y="213" font-size="14" text-anchor="start" fill="#b45309" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">l₂</text>
<text x="348" y="222" font-size="13" text-anchor="start" fill="#15803d" font-weight="700" stroke="#fff" stroke-width="3" paint-order="stroke">region R</text>
<text x="140" y="289" font-size="12.5" text-anchor="middle" fill="#1f2937" stroke="#fff" stroke-width="3" paint-order="stroke">The two shaded parts never overlap.</text>
<text x="425" y="289" font-size="12.5" text-anchor="middle" fill="#1f2937" stroke="#fff" stroke-width="3" paint-order="stroke">Line l₁ and line l₂ bound region R.</text>
</g>
</svg>
"""),
],
"formulas": [
("Objective function", "Z = ax + by (a, b constants)", "Z = 250x + 75y"),
("Constraints", "linear inequalities or equations in x, y", "5x + y ≤ 100, x + y ≤ 60"),
("Non-negative restrictions", "x ≥ 0, y ≥ 0", "graph stays in the first quadrant"),
("Feasible region", "region common to all the constraints", "OABC in Fig. 2"),
("Feasible / infeasible solution", "point in or on the region / outside it", "(10, 40) / (25, 40) in Fig. 2"),
("Optimal solution", "feasible point where Z is max or min", "(10, 50) in Fig. 2"),
("Corner point", "point of the region where two boundary lines meet", "B(10, 50)"),
("Bounded region", "can be enclosed in a circle", "max = M, min = m"),
("Unbounded: maximum", "M, if ax + by > M misses the region", "Fig. 4(b): it does not, so no max"),
("Unbounded: minimum", "m, if ax + by < m misses the region", "Fig. 4(a): min = 9"),
("Two optimal corners", "every point of the segment is optimal", "DC in Fig. 3(a)"),
("Line from its intercepts", "x/a + y/b = 1", "(6, 0), (0, 9): 3x + 2y = 18"),
],
"worked": [
("The constraints of an LPP are x + 2y ≤ 12, 3x + y ≤ 15, x ≥ 0, y ≥ 0. Is (3, 5) a feasible solution? Give a reason. (1 mark)", """
<p class="ans"><b>No.</b> At (3, 5), x + 2y = 3 + 10 = 13, which is greater than 12. One constraint fails, so (3, 5) is an infeasible solution, although 3x + y = 14 ≤ 15 is satisfied.</p>
"""),
("The feasible region of an LPP is the region R shaded in Fig. 5(b). Write all the constraints. (2 marks)", """
<ol>
<li>Line l₁ passes through (6, 0) and (0, 9): x/6 + y/9 = 1, i.e. 3x + 2y = 18.</li>
<li>Line l₂ passes through (10, 0) and (0, 5): x/10 + y/5 = 1, i.e. x + 2y = 10.</li>
<li>The point (1, 1) is inside R: 3 + 2 = 5 ≤ 18 and 1 + 2 = 3 ≤ 10, so both signs are ≤.</li>
<li>The axes are also boundaries, and R lies in the first quadrant.</li>
</ol>
<p class="ans">Constraints: <b>3x + 2y ≤ 18, x + 2y ≤ 10, x ≥ 0, y ≥ 0</b>. Check: (4, 3) satisfies 12 + 6 = 18 and 4 + 6 = 10.</p>
"""),
("The corner points of an unbounded feasible region are (0, 6), (2, 2) and (6, 0). If Z = px + qy (p, q > 0) has its minimum at both (2, 2) and (6, 0), find the relation between p and q. At how many points does the minimum occur? (2 marks)", """
<ol>
<li>The values at the two points are equal: 2p + 2q = 6p.</li>
<li>So 2q = 4p, i.e. q = 2p.</li>
<li>Check the third corner: at (0, 6), Z = 6q = 12p, which is greater than 6p.</li>
</ol>
<p class="ans"><b>q = 2p</b>. The minimum occurs at <b>infinitely many points</b>: every point of the segment joining (2, 2) and (6, 0).</p>
"""),
("Solve graphically: maximise Z = 3x + 5y subject to x + y ≤ 9, y ≤ 2x, y ≥ 2, x ≥ 0, y ≥ 0. (3 marks)", """
<ol>
<li>Draw x + y = 9 through (9, 0) and (0, 9); y = 2x through (0, 0) and (3, 6); and y = 2 parallel to the X-axis. The graph is Fig. 3(b).</li>
<li>Sides: O satisfies x + y ≤ 9. For y ≤ 2x test (3, 1), as O is on the line: 1 ≤ 6 is true. For y ≥ 2 take the side above the line.</li>
<li>Corner points: y = 2x and y = 2 give P(1, 2); x + y = 9 and y = 2 give Q(7, 2); x + y = 9 and y = 2x give 3x = 9, i.e. R(3, 6).</li>
</ol>
<table>
<tr><th>Corner point</th><th>Z = 3x + 5y</th></tr>
<tr><td>P(1, 2)</td><td>3 + 10 = 13</td></tr>
<tr><td>Q(7, 2)</td><td>21 + 10 = 31</td></tr>
<tr><td>R(3, 6)</td><td>9 + 30 = 39</td></tr>
</table>
<p class="ans">The region PQR is bounded, so the <b>maximum value of Z is 39, at x = 3, y = 6</b>.</p>
"""),
("Solve graphically: minimise Z = 2x + 3y subject to x + y ≥ 4, x + 3y ≥ 6, x ≥ 0, y ≥ 0. (3 marks)", """
<ol>
<li>Draw x + y = 4 through (4, 0), (0, 4) and x + 3y = 6 through (6, 0), (0, 2). O satisfies neither inequality, so shade the sides away from O. The graph is Fig. 4(a), and the region is unbounded.</li>
<li>Subtracting the two equations, 2y = 2, so the lines meet at (3, 1). The corner points are (0, 4), (3, 1) and (6, 0).</li>
<li>Z at (0, 4) = 12; at (3, 1) = 6 + 3 = 9; at (6, 0) = 12. So m = 9.</li>
<li>The region is unbounded, so draw the dashed line 2x + 3y = 9. The open half-plane 2x + 3y &lt; 9 has no point in common with the feasible region.</li>
</ol>
<p class="ans">The <b>minimum value of Z is 9, at x = 3, y = 1</b>.</p>
"""),
("Show that Z = −x + 3y has no maximum value subject to x − y ≥ −2, x + y ≥ 4, x ≥ 0, y ≥ 0. (3 marks)", """
<ol>
<li>Draw x − y = −2, i.e. y = x + 2, through (0, 2) and (1, 3), and x + y = 4 through (4, 0) and (0, 4). O satisfies 0 ≥ −2 but not 0 ≥ 4. The feasible region is shown in Fig. 4(b) and is unbounded.</li>
<li>Corner points: x + y = 4 and y = x + 2 give (1, 3); x + y = 4 and y = 0 give (4, 0).</li>
<li>Z at (1, 3) = −1 + 9 = 8; at (4, 0) = −4. So M = 8.</li>
<li>Draw the dashed line −x + 3y = 8. The open half-plane −x + 3y &gt; 8 has points in common with the region. For example, (3, 5) satisfies 3 − 5 = −2 ≥ −2 and 3 + 5 = 8 ≥ 4, and gives Z = −3 + 15 = 12 &gt; 8.</li>
</ol>
<p class="ans">So 8 is not the maximum, and <b>Z has no maximum value</b> under these constraints.</p>
"""),
("Find graphically the minimum and maximum values of Z = 2x + 4y subject to x + y ≥ 6, x + 2y ≤ 24, x ≤ y, x ≥ 0, y ≥ 0. (5 marks)", """
<ol>
<li>Lines: x + y = 6 through (6, 0), (0, 6); x + 2y = 24 through (24, 0), (0, 12); x = y through (0, 0), (8, 8).</li>
<li>Sides: O does not satisfy x + y ≥ 6, so shade away from O. O satisfies x + 2y ≤ 24. For x ≤ y test (0, 1): 0 ≤ 1 is true, so take the side towards the Y-axis.</li>
<li>The common region is ABCD in Fig. 3(a). Corner points: A(0, 6); B from x + y = 6 and x = y, i.e. (3, 3); C from x + 2y = 24 and x = y, i.e. 3x = 24, (8, 8); D(0, 12).</li>
<li>Evaluate Z:
<table>
<tr><th>Corner point</th><th>Z = 2x + 4y</th></tr>
<tr><td>A(0, 6)</td><td>24</td></tr>
<tr><td>B(3, 3)</td><td>6 + 12 = 18 (minimum)</td></tr>
<tr><td>C(8, 8)</td><td>16 + 32 = 48 (maximum)</td></tr>
<tr><td>D(0, 12)</td><td>48 (maximum)</td></tr>
</table></li>
<li>The region is bounded, so these are the minimum and maximum values. C and D give the same maximum, so every point of the segment CD gives it too.</li>
</ol>
<p class="ans"><b>Minimum Z = 18 at (3, 3). Maximum Z = 48 at every point of the line segment joining (8, 8) and (0, 12).</b></p>
"""),
("A workshop makes toys of types A and B. Each A needs 3 hours of cutting and 1 hour of finishing; each B needs 2 hours of cutting and 2 hours of finishing. At most 18 hours of cutting and 10 hours of finishing are available in a day. The profit is ₹500 on each A and ₹400 on each B. Formulate an LPP for the greatest daily profit and solve it graphically. (5 marks)", """
<ol>
<li>Let x toys of type A and y of type B be made in a day.</li>
<li>LPP: maximise Z = 500x + 400y subject to 3x + 2y ≤ 18 (cutting), x + 2y ≤ 10 (finishing), x ≥ 0, y ≥ 0.</li>
<li>Draw 3x + 2y = 18 through (6, 0), (0, 9) and x + 2y = 10 through (10, 0), (0, 5). O satisfies both inequalities. The feasible region is R in Fig. 5(b).</li>
<li>Subtracting the two equations, 2x = 8, so x = 4 and y = 3. The corner points are (0, 0), (6, 0), (4, 3) and (0, 5).</li>
<li>Evaluate Z:
<table>
<tr><th>Corner point</th><th>Z = 500x + 400y</th></tr>
<tr><td>(0, 0)</td><td>0</td></tr>
<tr><td>(6, 0)</td><td>3000</td></tr>
<tr><td>(4, 3)</td><td>2000 + 1200 = 3200 (maximum)</td></tr>
<tr><td>(0, 5)</td><td>2000</td></tr>
</table></li>
</ol>
<p class="ans">The region is bounded, so the greatest daily profit is <b>₹3,200, from 4 toys of type A and 3 of type B</b>.</p>
"""),
],
"mistakes": [
("Guessing the side from the sign", "“≤ means below the line” used for x − y ≤ −2", "Use a test point. O gives 0 ≤ −2, which is false, so shade the side away from O."),
("Testing O when the line passes through O", "y ≤ 2x tested at (0, 0)", "O is on the line and decides nothing. Test (3, 1) or any other point off the line."),
("Using every intersection as a corner", "Evaluating Z at (0, 100) in the dealer's problem", "Keep only the points that satisfy all the constraints."),
("No half-plane test for an unbounded region", "“The smallest corner value is 9, so the minimum is 9.”", "Add: 2x + 3y < 9 has no point in common with the feasible region, so the minimum is 9."),
("Stopping at two equal maxima", "“Maximum 48 at (8, 8) and (0, 12).”", "Maximum 48 at every point of the segment joining (8, 8) and (0, 12)."),
("Leaving out x ≥ 0, y ≥ 0", "Only the slant lines are written as constraints", "If the axes bound the region, x ≥ 0 and y ≥ 0 are constraints and must be written."),
("Incomplete final answer", "“Z = 39”", "State the value and the point: the maximum is 39, at x = 3, y = 6. In a word problem, say what x and y stand for."),
],
"revision": [
"LPP: maximise or minimise a linear function Z = ax + by under linear constraints with x ≥ 0, y ≥ 0.",
"x and y are decision variables; Z is the objective function.",
"“At most” gives ≤; “at least” gives ≥.",
"To draw a constraint: draw the line, then test a point that is not on it.",
"Feasible region = the region common to all the constraints, including x ≥ 0, y ≥ 0.",
"A feasible solution is any point in or on the feasible region; a point outside it is infeasible.",
"Theorem 1: if an optimal value exists, it occurs at a corner point.",
"Theorem 2: on a bounded region Z has both a maximum and a minimum, each at a corner point.",
"Corner point method: region → corner points → table of Z → conclusion.",
"Bounded region: largest corner value M is the maximum, smallest m is the minimum.",
"Unbounded, maximum: ax + by > M must have no point in common with the region.",
"Unbounded, minimum: ax + by < m must have no point in common with the region.",
"The same best value at two corners means that every point of the segment joining them is optimal.",
"Contradictory constraints: no feasible region, so no solution.",
"Line with intercepts (a, 0) and (0, b): x/a + y/b = 1.",
"Final answer: value of Z and the point (x, y), with the word “bounded” or the half-plane test.",
],
"practice": [
("cbse-class-12-maths-mock-papers.html", "Class 12 Maths mock papers"),
("virtual-labs/mathematics/03-pair-of-linear-equations-lab.html", "Pair of Linear Equations virtual lab (graphs of lines)"),
("formula-board/", "Formula Board revision cards"),
],
}
