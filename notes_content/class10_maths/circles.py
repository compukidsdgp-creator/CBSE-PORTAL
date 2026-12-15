"""Class 10 Mathematics — Chapter 10: Circles (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "circles",
"class": "10", "subject": "Mathematics", "subject_slug": "maths", "number": 10,
"title": "Circles",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit IV · Geometry",
"description": "CBSE Class 10 Maths Chapter 10 Circles notes: secant and tangent, proofs that the tangent is perpendicular to the radius and that tangents from an external point are equal, with accurate figures, solved board questions and common mistakes.",
"glance": """
<p>A <b>tangent</b> is a line that meets a circle at exactly one point. The whole chapter rests on two theorems, and CBSE can ask you to prove either: the tangent at any point is <b>perpendicular to the radius</b> through the point of contact, and the two tangents from an external point are <b>equal in length</b>. The first gives you right angles, so Pythagoras theorem finds lengths. The second gives you equal segments, so you can write and solve equations for triangles and quadrilaterals drawn around a circle. The chapter is the same for Standard and Basic.</p>
<ul>
  <li>Proof of the two theorems, often with a short application attached.</li>
  <li>Length of a tangent, radius or distance from the centre, using OP² = OT² + PT².</li>
  <li>Angles between two tangents, between the radii, and between a tangent and a chord.</li>
  <li>A quadrilateral around a circle: AB + CD = AD + BC, and a parallelogram that becomes a rhombus.</li>
  <li>A triangle around a circle: finding unknown sides from the radius and two segments.</li>
</ul>
""",
"concepts": [
("A line and a circle: three possibilities", """
<p>For a circle and a line PQ in the same plane, only three things can happen (Fig. 1):</p>
<ul>
  <li><b>No common point.</b> PQ is a <b>non-intersecting line</b>. Its distance from the centre is more than the radius.</li>
  <li><b>Two common points A and B.</b> PQ is a <b>secant</b>, and the segment AB that it cuts off is a chord. Its distance from the centre is less than the radius.</li>
  <li><b>Exactly one common point A.</b> PQ is a <b>tangent</b>, and A is the <b>point of contact</b>. The line is said to <b>touch</b> the circle. Its distance from the centre equals the radius.</li>
</ul>
<p>A familiar picture of a tangent is a cycle wheel on a level road: the road line touches the wheel at one point, and the spoke to that point stands at right angles to the road. The free part of a rope hanging over the pulley of a well is also along a tangent to the pulley.</p>
"""),
("Tangent as a limiting case of a secant", """
<p><b>Activity 1 (turning a wire).</b> Fix a straight wire AB at a point P of a circular wire so that it can rotate about P. In most positions AB also cuts the circle at a second point Q. As the wire turns, Q slides along the circle towards P, reaches P in one position, and then appears on the other side of P. In that one position AB meets the circle only at P. <b>Observation:</b> there is exactly <b>one tangent at a point of the circle</b>.</p>
<p><b>Activity 2 (parallel lines).</b> Draw a circle and a secant PQ, then draw lines parallel to PQ on both sides of it. The chords cut off become shorter as the lines move away from the centre, until on each side the chord shrinks to a single point. <b>Observation:</b> there are exactly <b>two tangents parallel to a given secant</b>.</p>
<p>So a tangent is the special case of a secant in which the <b>two end points of the chord coincide</b>. The word comes from the Latin <i>tangere</i>, to touch.</p>
"""),
("Theorem 10.1: tangent ⊥ radius at the point of contact", """
<p><b>Statement.</b> The tangent at any point of a circle is perpendicular to the radius through the point of contact.</p>
<p><b>Given:</b> a circle with centre O and a tangent XY at the point P (Fig. 2). <b>To prove:</b> OP ⊥ XY. <b>Construction:</b> take any point Q on XY other than P, and join OQ.</p>
<p><b>Proof.</b></p>
<ul>
  <li>Q must lie <b>outside</b> the circle. If Q were inside, XY would cut the circle in two points and be a secant; Q is not on the circle either, because a tangent has only one point in common with the circle, and that is P.</li>
  <li>So OQ is longer than the radius: <b>OQ &gt; OP</b>.</li>
  <li>This is true for <b>every</b> point Q of XY except P. Hence OP is the shortest of all the distances from O to the points of XY.</li>
  <li>The shortest distance from a point to a line is the perpendicular distance. Therefore <b>OP ⊥ XY</b>.</li>
</ul>
<p>Two remarks follow. First, at any point on a circle there is <b>one and only one tangent</b>, because only one line through P is perpendicular to OP. Second, the line containing the radius through the point of contact is called the <b>normal</b> to the circle at that point. It also follows that the perpendicular to a tangent drawn at the point of contact <b>passes through the centre</b>.</p>
"""),
("How many tangents can be drawn from a point?", """
<p><b>Activity 3.</b> Try to draw tangents through a point inside, on and outside a circle.</p>
<table>
<tr><th>Position of the point</th><th>Number of tangents</th><th>Reason</th></tr>
<tr><td>Inside the circle</td><td><b>0</b></td><td>Every line through it cuts the circle at two points.</td></tr>
<tr><td>On the circle</td><td><b>1</b></td><td>Only the line perpendicular to the radius there.</td></tr>
<tr><td>Outside the circle</td><td><b>2</b></td><td>One line touches the circle on each side of the line joining the point to the centre.</td></tr>
</table>
<p>A circle as a whole has <b>infinitely many</b> tangents, one at each of its points, but at most <b>two</b> of them can be parallel to each other.</p>
<p>The length of the segment of the tangent from the external point P to the point of contact is the <b>length of the tangent</b> from P to the circle. If PT touches the circle at T, then ∠OTP = 90° and, in right triangle OTP,</p>
<p class="eq">OP² = OT² + PT²  ⇒  PT = √(d² − r²)</p>
<p>Here d = OP and r is the radius. The hypotenuse is always <b>OP</b>. If d = 10 cm and r = 6 cm, PT = √(100 − 36) = 8 cm.</p>
"""),
("Theorem 10.2: tangents from an external point are equal", """
<p><b>Statement.</b> The lengths of tangents drawn from an external point to a circle are equal.</p>
<p><b>Given:</b> a circle with centre O, a point P outside it, and tangents PQ and PR touching it at Q and R (Fig. 3). <b>To prove:</b> PQ = PR. <b>Construction:</b> join OP, OQ and OR.</p>
<p><b>Proof.</b> In right triangles OQP and ORP:</p>
<ul>
  <li>∠OQP = ∠ORP = 90° (tangent ⊥ radius at the point of contact, Theorem 10.1)</li>
  <li>OQ = OR (radii of the same circle)</li>
  <li>OP = OP (common side, the hypotenuse of both triangles)</li>
</ul>
<p>Therefore <b>ΔOQP ≅ ΔORP</b> (RHS), and so <b>PQ = PR</b> (CPCT).</p>
<p><b>Another way.</b> By Pythagoras theorem PQ² = OP² − OQ² = OP² − OR² = PR², so PQ = PR.</p>
<p>The same congruence gives two more results: <b>∠OPQ = ∠OPR</b>, so the centre lies on the <b>bisector of the angle between the two tangents</b>, and <b>∠POQ = ∠POR</b>, so OP also bisects the angle between the radii.</p>
"""),
("Angles made by two tangents", """
<p>In quadrilateral OQPR (Fig. 3) the angles at Q and R are 90° each, and the four angles add up to 360°. So the other two angles add up to 180°:</p>
<p class="eq">∠QPR + ∠QOR = 180°</p>
<p>So the angle between two tangents and the angle between the radii to the points of contact are <b>supplementary</b>. If the tangents meet at 80°, the radii meet at 100°, and OP cuts these into 40° and 50°.</p>
<p><b>Adding the chord QR.</b> Since PQ = PR, ΔPQR is <b>isosceles</b>, with ∠PQR = ∠PRQ. As OP bisects ∠QPR, OP is the <b>perpendicular bisector of QR</b>. Also ∠OQR = 90° − ∠PQR = ½∠QPR, which can be written as <b>∠QPR = 2∠OQR</b>.</p>
"""),
("Two standard figures: concentric circles and tangents at the ends of a chord", """
<p><b>Concentric circles (Fig. 4, left).</b> Let a chord AB of the larger circle touch the smaller circle at P. For the smaller circle, AB is a tangent, so <b>OP ⊥ AB</b>. For the larger circle, AB is a chord, and the perpendicular from the centre bisects a chord, so <b>AP = PB</b>. Hence the chord is bisected at the point of contact, and AB = 2√(R² − r²).</p>
<p><b>Tangents at the ends of a chord (Fig. 4, right).</b> The tangents at P and Q meet at T, and OT cuts the chord PQ at right angles at its mid-point R. In right triangle OPT, ∠TPR + ∠RPO = 90°; in right triangle TRP, ∠TPR + ∠PTR = 90°. So ∠RPO = ∠PTR, and <b>ΔTRP ~ ΔPRO</b> by AA. This gives the length of the tangent:</p>
<p class="eq">TP / PO = RP / RO</p>
<p>The <b>tangents at the two ends of a diameter are parallel</b>. Each is perpendicular to the same diameter, so the alternate angles are equal, both being 90°.</p>
"""),
("Quadrilaterals and triangles drawn around a circle", """
<p>When every side of a figure touches a circle, the figure <b>circumscribes</b> the circle. Each vertex is an external point, so the two tangent segments from it are equal.</p>
<p><b>Quadrilateral ABCD</b> touching the circle at P, Q, R and S on AB, BC, CD and DA (Fig. 5, left): AP = AS, BP = BQ, CR = CQ and DR = DS. Adding,</p>
<p class="eq">AP + BP + CR + DR = AS + BQ + CQ + DS</p>
<p class="eq">AB + CD = AD + BC</p>
<ul>
  <li><b>Parallelogram ⇒ rhombus.</b> In a parallelogram AB = CD and AD = BC, so 2AB = 2BC and AB = BC. Adjacent sides are equal, so a parallelogram circumscribing a circle is a <b>rhombus</b>.</li>
  <li><b>Opposite sides subtend supplementary angles at the centre.</b> The lines from O to the vertices and points of contact make eight angles at O, which are equal in pairs: ∠1 = ∠2, ∠3 = ∠4, ∠5 = ∠6, ∠7 = ∠8. As all eight add up to 360°, one from each pair add up to 180°. Hence ∠AOB + ∠COD = 180° and ∠BOC + ∠DOA = 180°.</li>
  <li><b>A third tangent between two parallel tangents.</b> If XY ∥ X′Y′ are tangents and a third tangent meets them at A and B, then OA and OB bisect the two co-interior angles, whose sum is 180°. So ∠OAB + ∠OBA = 90° and <b>∠AOB = 90°</b>.</li>
</ul>
<p><b>Triangle ABC</b> around a circle of radius r (Fig. 5, right): join O to the three vertices. The radii are the heights of triangles OBC, OCA and OAB, because each radius is perpendicular to the side it touches. Adding the three areas,</p>
<p class="eq">ar(ABC) = ½ r (BC + CA + AB) = r × s</p>
<p>Here s is the semi-perimeter. Equate this to the area from Heron’s formula to find an unknown side (see the 5-mark worked question).</p>
"""),
("Writing a proof or calculation for full marks", """
<ol>
  <li><b>Draw the figure</b> and mark the centre, the points of contact and the right angles. Join O to every point of contact.</li>
  <li><b>For a theorem</b>, write Given, To prove, Construction and Proof as separate lines.</li>
  <li><b>Give the reason in brackets</b>: “radius ⊥ tangent at the point of contact” or “tangents from an external point are equal”.</li>
  <li><b>For lengths</b>, name the right triangle and its right angle before using Pythagoras theorem.</li>
  <li><b>For figures around a circle</b>, write one equality for each vertex, then add.</li>
</ol>
"""),
],
"diagrams": [
("positions", 'A line PQ and a circle: a non-intersecting line, a secant cutting the circle at A and B, and a tangent touching it at the point of contact A.', """
<svg viewBox="0 0 640 290" role="img" aria-labelledby="t-cpos" xmlns="http://www.w3.org/2000/svg">
<title id="t-cpos">Three positions of a line and a circle: non-intersecting, secant and tangent</title>
<g font-family="Inter,Segoe UI,sans-serif" stroke-linejoin="round">
<circle cx="110.0" cy="125.0" r="62.0" fill="#eef4ff" stroke="#1d4ed8" stroke-width="2.4"/>
<circle cx="110.0" cy="125.0" r="3.6" fill="#1f2937"/>
<text x="97.0" y="121.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">O</text>
<line x1="18.0" y1="211.0" x2="202.0" y2="211.0" stroke="#b91c1c" stroke-width="2.6" stroke-linecap="round"/>
<text x="22.0" y="202.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">P</text>
<text x="198.0" y="202.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">Q</text>
<text x="110.0" y="252.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1a3a6b">Non-intersecting</text>
<text x="110.0" y="275.0" font-size="16" font-weight="400" text-anchor="middle" fill="#374151">no common point</text>
<circle cx="320.0" cy="125.0" r="62.0" fill="#eef4ff" stroke="#1d4ed8" stroke-width="2.4"/>
<circle cx="320.0" cy="125.0" r="3.6" fill="#1f2937"/>
<text x="307.0" y="121.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">O</text>
<line x1="228.0" y1="157.0" x2="412.0" y2="157.0" stroke="#b91c1c" stroke-width="2.6" stroke-linecap="round"/>
<text x="232.0" y="148.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">P</text>
<text x="408.0" y="148.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">Q</text>
<circle cx="266.9" cy="157.0" r="3.6" fill="#1f2937"/>
<circle cx="373.1" cy="157.0" r="3.6" fill="#1f2937"/>
<text x="262.9" y="179.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">A</text>
<text x="378.1" y="179.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">B</text>
<text x="320.0" y="252.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1a3a6b">Secant</text>
<text x="320.0" y="275.0" font-size="16" font-weight="400" text-anchor="middle" fill="#374151">two common points</text>
<circle cx="530.0" cy="125.0" r="62.0" fill="#eef4ff" stroke="#1d4ed8" stroke-width="2.4"/>
<circle cx="530.0" cy="125.0" r="3.6" fill="#1f2937"/>
<text x="517.0" y="121.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">O</text>
<line x1="438.0" y1="187.0" x2="622.0" y2="187.0" stroke="#b91c1c" stroke-width="2.6" stroke-linecap="round"/>
<text x="442.0" y="178.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">P</text>
<text x="618.0" y="178.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">Q</text>
<line x1="530.0" y1="125.0" x2="530.0" y2="187.0" stroke="#1f2937" stroke-width="1.8" stroke-linecap="round" stroke-dasharray="5 4"/>
<path d="M530.0 175.0 L542.0 175.0 L542.0 187.0" fill="none" stroke="#b91c1c" stroke-width="1.8"/>
<circle cx="530.0" cy="187.0" r="3.6" fill="#1f2937"/>
<text x="530.0" y="209.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">A</text>
<text x="530.0" y="252.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1a3a6b">Tangent</text>
<text x="530.0" y="275.0" font-size="16" font-weight="400" text-anchor="middle" fill="#374151">one common point</text>
</g>
</svg>
"""),
("tangent-radius", 'Theorem 10.1: Q is any point of the tangent XY other than P. Q lies outside the circle, so OQ = OR + RQ > OP; OP is the shortest distance, hence OP ⊥ XY.', """
<svg viewBox="0 0 520 270" role="img" aria-labelledby="t-crad" xmlns="http://www.w3.org/2000/svg">
<title id="t-crad">Radius OP perpendicular to the tangent XY at P, with OQ longer than OP</title>
<g font-family="Inter,Segoe UI,sans-serif" stroke-linejoin="round">
<circle cx="250.0" cy="130.0" r="95.0" fill="#eef4ff" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="40.0" y1="225.0" x2="480.0" y2="225.0" stroke="#b91c1c" stroke-width="2.6" stroke-linecap="round"/>
<line x1="250.0" y1="130.0" x2="250.0" y2="225.0" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round"/>
<line x1="250.0" y1="130.0" x2="395.0" y2="225.0" stroke="#1f2937" stroke-width="2" stroke-linecap="round" stroke-dasharray="6 5"/>
<path d="M250.0 213.0 L262.0 213.0 L262.0 225.0" fill="none" stroke="#b91c1c" stroke-width="1.8"/>
<circle cx="250.0" cy="130.0" r="3.6" fill="#1f2937"/>
<circle cx="250.0" cy="225.0" r="3.6" fill="#1f2937"/>
<circle cx="395.0" cy="225.0" r="3.6" fill="#1f2937"/>
<circle cx="329.5" cy="182.1" r="3.6" fill="#1f2937"/>
<text x="236.0" y="124.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">O</text>
<text x="250.0" y="249.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">P</text>
<text x="395.0" y="249.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">Q</text>
<text x="349.5" y="178.1" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">R</text>
<text x="50.0" y="215.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">X</text>
<text x="470.0" y="215.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">Y</text>
<text x="212.0" y="186.0" font-size="16" font-weight="700" text-anchor="middle" fill="#1d4ed8">radius</text>
<text x="118.0" y="249.0" font-size="16" font-weight="700" text-anchor="middle" fill="#b91c1c">tangent</text>
</g>
</svg>
"""),
("two-tangents", 'Theorem 10.2: ΔOQP ≅ ΔORP by RHS, so PQ = PR. OP bisects the angle between the tangents and the angle between the radii.', """
<svg viewBox="0 0 470 320" role="img" aria-labelledby="t-ctwo" xmlns="http://www.w3.org/2000/svg">
<title id="t-ctwo">Two equal tangents PQ and PR from an external point P, with radii OQ and OR perpendicular to them</title>
<g font-family="Inter,Segoe UI,sans-serif" stroke-linejoin="round">
<circle cx="160.0" cy="160.0" r="95.0" fill="#eef4ff" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="420.0" y1="160.0" x2="122.6" y2="43.3" stroke="#b91c1c" stroke-width="2.6" stroke-linecap="round"/>
<line x1="420.0" y1="160.0" x2="122.6" y2="276.7" stroke="#b91c1c" stroke-width="2.6" stroke-linecap="round"/>
<line x1="160.0" y1="160.0" x2="194.7" y2="71.6" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round"/>
<line x1="160.0" y1="160.0" x2="194.7" y2="248.4" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round"/>
<line x1="160.0" y1="160.0" x2="420.0" y2="160.0" stroke="#1f2937" stroke-width="2" stroke-linecap="round" stroke-dasharray="6 5"/>
<path d="M190.3 82.7 L201.5 87.1 L205.9 76.0" fill="none" stroke="#b91c1c" stroke-width="1.8"/>
<path d="M190.3 237.3 L201.5 232.9 L205.9 244.0" fill="none" stroke="#b91c1c" stroke-width="1.8"/>
<line x1="312.7" y1="110.4" x2="307.6" y2="123.4" stroke="#15803d" stroke-width="2.2" stroke-linecap="round"/><line x1="307.1" y1="108.2" x2="302.0" y2="121.2" stroke="#15803d" stroke-width="2.2" stroke-linecap="round"/>
<line x1="307.6" y1="196.6" x2="312.7" y2="209.6" stroke="#15803d" stroke-width="2.2" stroke-linecap="round"/><line x1="302.0" y1="198.8" x2="307.1" y2="211.8" stroke="#15803d" stroke-width="2.2" stroke-linecap="round"/>
<line x1="183.9" y1="118.3" x2="170.8" y2="113.2" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/>
<line x1="170.8" y1="206.8" x2="183.9" y2="201.7" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/>
<path d="M377.2 143.2 A46 46 0 0 0 374.0 160.0" fill="none" stroke="#8a6500" stroke-width="2"/>
<path d="M368.0 160.0 A52 52 0 0 0 371.6 179.0" fill="none" stroke="#8a6500" stroke-width="2"/>
<path d="M168.8 137.7 A24 24 0 0 1 184.0 160.0" fill="none" stroke="#8a6500" stroke-width="2"/>
<path d="M189.0 160.0 A29 29 0 0 1 170.6 187.0" fill="none" stroke="#8a6500" stroke-width="2"/>
<circle cx="160.0" cy="160.0" r="3.6" fill="#1f2937"/>
<circle cx="420.0" cy="160.0" r="3.6" fill="#1f2937"/>
<circle cx="194.7" cy="71.6" r="3.6" fill="#1f2937"/>
<circle cx="194.7" cy="248.4" r="3.6" fill="#1f2937"/>
<text x="142.0" y="166.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">O</text>
<text x="436.0" y="166.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">P</text>
<text x="202.7" y="59.6" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">Q</text>
<text x="202.7" y="272.4" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">R</text>
<text x="318.0" y="86.0" font-size="17" font-weight="700" text-anchor="start" fill="#15803d">PQ = PR</text>
</g>
</svg>
"""),
("standard-figures", 'Left: a chord AB of the larger circle touching the smaller one at P is bisected there (radii 13 cm and 5 cm). Right: TP and TQ are tangents at the ends of the chord PQ; OT bisects PQ at right angles at R, and ΔTRP ~ ΔPRO (lengths in cm).', """
<svg viewBox="0 0 640 305" role="img" aria-labelledby="t-cstd" xmlns="http://www.w3.org/2000/svg">
<title id="t-cstd">Chord of a larger concentric circle touching the smaller circle, and tangents at the ends of a chord meeting at T</title>
<g font-family="Inter,Segoe UI,sans-serif" stroke-linejoin="round">
<circle cx="150.0" cy="145.0" r="119.6" fill="#f6f9ff" stroke="#1d4ed8" stroke-width="2.4"/>
<circle cx="150.0" cy="145.0" r="46.0" fill="#dbe7ff" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="39.6" y1="191.0" x2="260.4" y2="191.0" stroke="#b91c1c" stroke-width="2.6" stroke-linecap="round"/>
<line x1="150.0" y1="145.0" x2="150.0" y2="191.0" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round"/>
<line x1="150.0" y1="145.0" x2="39.6" y2="191.0" stroke="#1f2937" stroke-width="2" stroke-linecap="round" stroke-dasharray="6 5"/>
<path d="M150.0 181.0 L160.0 181.0 L160.0 191.0" fill="none" stroke="#b91c1c" stroke-width="1.8"/>
<line x1="94.8" y1="198.0" x2="94.8" y2="184.0" stroke="#15803d" stroke-width="2.2" stroke-linecap="round"/>
<line x1="205.2" y1="198.0" x2="205.2" y2="184.0" stroke="#15803d" stroke-width="2.2" stroke-linecap="round"/>
<circle cx="150.0" cy="145.0" r="3.6" fill="#1f2937"/>
<circle cx="150.0" cy="191.0" r="3.6" fill="#1f2937"/>
<circle cx="39.6" cy="191.0" r="3.6" fill="#1f2937"/>
<circle cx="260.4" cy="191.0" r="3.6" fill="#1f2937"/>
<text x="150.0" y="136.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">O</text>
<text x="25.6" y="203.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">A</text>
<text x="274.4" y="203.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">B</text>
<text x="150.0" y="214.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">P</text>
<text x="163.0" y="175.0" font-size="16" font-weight="700" text-anchor="middle" fill="#1d4ed8">5</text>
<text x="76.0" y="164.0" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2937">13</text>
<text x="150.0" y="290.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Concentric circles: AP = PB</text>
<circle cx="528.0" cy="145.0" r="96.0" fill="#eef4ff" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="408.0" y1="145.0" x2="451.2" y2="87.4" stroke="#b91c1c" stroke-width="2.6" stroke-linecap="round"/>
<line x1="408.0" y1="145.0" x2="451.2" y2="202.6" stroke="#b91c1c" stroke-width="2.6" stroke-linecap="round"/>
<line x1="451.2" y1="87.4" x2="451.2" y2="202.6" stroke="#15803d" stroke-width="2.4" stroke-linecap="round"/>
<line x1="528.0" y1="145.0" x2="451.2" y2="87.4" stroke="#1d4ed8" stroke-width="2.4" stroke-linecap="round"/>
<line x1="528.0" y1="145.0" x2="408.0" y2="145.0" stroke="#1f2937" stroke-width="2" stroke-linecap="round" stroke-dasharray="6 5"/>
<path d="M451.2 135.0 L461.2 135.0 L461.2 145.0" fill="none" stroke="#b91c1c" stroke-width="1.8"/>
<path d="M459.2 93.4 L453.2 101.4 L445.2 95.4" fill="none" stroke="#b91c1c" stroke-width="1.8"/>
<circle cx="528.0" cy="145.0" r="3.6" fill="#1f2937"/>
<circle cx="408.0" cy="145.0" r="3.6" fill="#1f2937"/>
<circle cx="451.2" cy="145.0" r="3.6" fill="#1f2937"/>
<circle cx="451.2" cy="87.4" r="3.6" fill="#1f2937"/>
<circle cx="451.2" cy="202.6" r="3.6" fill="#1f2937"/>
<text x="542.0" y="151.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">O</text>
<text x="395.0" y="151.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">T</text>
<text x="445.2" y="76.4" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">P</text>
<text x="445.2" y="226.6" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">Q</text>
<text x="464.2" y="164.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">R</text>
<text x="500.0" y="108.0" font-size="16" font-weight="700" text-anchor="middle" fill="#1d4ed8">10</text>
<text x="460.2" y="126.0" font-size="16" font-weight="700" text-anchor="middle" fill="#15803d">6</text>
<text x="495.0" y="164.0" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2937">8</text>
<text x="498.0" y="290.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Tangents at P and Q meet at T</text>
</g>
</svg>
"""),
("circumscribed", 'Left: ABCD circumscribes a circle; equal marks show equal tangents from each vertex. Right: ΔABC circumscribing a circle of radius 6 cm, with BD = 10 cm and DC = 18 cm.', """
<svg viewBox="0 0 640 305" role="img" aria-labelledby="t-ccir" xmlns="http://www.w3.org/2000/svg">
<title id="t-ccir">A quadrilateral circumscribing a circle and a triangle circumscribing a circle of radius 6 cm</title>
<g font-family="Inter,Segoe UI,sans-serif" stroke-linejoin="round">
<circle cx="148.0" cy="142.0" r="76.0" fill="#eef4ff" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="60.0" y1="80.4" x2="216.5" y2="52.8" stroke="#1f2937" stroke-width="2.4" stroke-linecap="round"/>
<line x1="216.5" y1="52.8" x2="229.6" y2="202.4" stroke="#1f2937" stroke-width="2.4" stroke-linecap="round"/>
<line x1="229.6" y1="202.4" x2="86.8" y2="232.7" stroke="#1f2937" stroke-width="2.4" stroke-linecap="round"/>
<line x1="86.8" y1="232.7" x2="60.0" y2="80.4" stroke="#1f2937" stroke-width="2.4" stroke-linecap="round"/>
<line x1="98.6" y1="80.6" x2="96.2" y2="66.9" stroke="#15803d" stroke-width="2.2" stroke-linecap="round"/>
<line x1="59.7" y1="119.0" x2="73.4" y2="116.6" stroke="#15803d" stroke-width="2.2" stroke-linecap="round"/>
<line x1="177.4" y1="52.5" x2="179.8" y2="66.3" stroke="#b91c1c" stroke-width="2.2" stroke-linecap="round"/><line x1="171.5" y1="53.6" x2="173.9" y2="67.4" stroke="#b91c1c" stroke-width="2.2" stroke-linecap="round"/>
<line x1="212.9" y1="91.7" x2="226.8" y2="90.5" stroke="#b91c1c" stroke-width="2.2" stroke-linecap="round"/><line x1="213.4" y1="97.7" x2="227.3" y2="96.4" stroke="#b91c1c" stroke-width="2.2" stroke-linecap="round"/>
<line x1="234.1" y1="174.2" x2="220.2" y2="175.5" stroke="#8a6500" stroke-width="2.2" stroke-linecap="round"/><line x1="233.6" y1="168.3" x2="219.7" y2="169.5" stroke="#8a6500" stroke-width="2.2" stroke-linecap="round"/><line x1="233.1" y1="162.3" x2="219.1" y2="163.5" stroke="#8a6500" stroke-width="2.2" stroke-linecap="round"/>
<line x1="201.1" y1="201.3" x2="204.0" y2="214.9" stroke="#8a6500" stroke-width="2.2" stroke-linecap="round"/><line x1="195.2" y1="202.5" x2="198.1" y2="216.2" stroke="#8a6500" stroke-width="2.2" stroke-linecap="round"/><line x1="189.4" y1="203.7" x2="192.3" y2="217.4" stroke="#8a6500" stroke-width="2.2" stroke-linecap="round"/>
<line x1="118.0" y1="233.2" x2="115.1" y2="219.5" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/><line x1="123.8" y1="232.0" x2="120.9" y2="218.3" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/><line x1="129.7" y1="230.7" x2="126.8" y2="217.0" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/><line x1="135.6" y1="229.5" x2="132.7" y2="215.8" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/>
<line x1="88.4" y1="201.6" x2="74.7" y2="204.0" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/><line x1="87.4" y1="195.7" x2="73.6" y2="198.1" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/><line x1="86.4" y1="189.8" x2="72.6" y2="192.2" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/><line x1="85.3" y1="183.9" x2="71.5" y2="186.3" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/>
<circle cx="148.0" cy="142.0" r="3.6" fill="#1f2937"/>
<circle cx="60.0" cy="80.4" r="3.6" fill="#1f2937"/>
<circle cx="216.5" cy="52.8" r="3.6" fill="#1f2937"/>
<circle cx="229.6" cy="202.4" r="3.6" fill="#1f2937"/>
<circle cx="86.8" cy="232.7" r="3.6" fill="#1f2937"/>
<circle cx="134.8" cy="67.2" r="3.6" fill="#1f2937"/>
<circle cx="223.7" cy="135.4" r="3.6" fill="#1f2937"/>
<circle cx="163.8" cy="216.3" r="3.6" fill="#1f2937"/>
<circle cx="73.2" cy="155.2" r="3.6" fill="#1f2937"/>
<text x="161.0" y="148.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">O</text>
<text x="48.0" y="74.4" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">A</text>
<text x="228.5" y="46.8" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">B</text>
<text x="243.6" y="216.4" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">C</text>
<text x="73.8" y="246.7" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">D</text>
<text x="134.8" y="56.2" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">P</text>
<text x="238.7" y="140.4" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">Q</text>
<text x="163.8" y="239.3" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">R</text>
<text x="58.2" y="160.2" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">S</text>
<text x="148.0" y="290.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">AB + CD = AD + BC</text>
<circle cx="432.0" cy="176.8" r="61.2" fill="#eef4ff" stroke="#1d4ed8" stroke-width="2.4"/>
<polygon points="411.6,85.0 330.0,238.0 615.6,238.0" fill="none" stroke="#1f2937" stroke-width="2.4"/>
<line x1="432.0" y1="176.8" x2="432.0" y2="238.0" stroke="#1d4ed8" stroke-width="2" stroke-linecap="round"/>
<line x1="432.0" y1="176.8" x2="468.7" y2="127.8" stroke="#1d4ed8" stroke-width="2" stroke-linecap="round"/>
<line x1="432.0" y1="176.8" x2="378.0" y2="148.0" stroke="#1d4ed8" stroke-width="2" stroke-linecap="round"/>
<path d="M432.0 229.0 L441.0 229.0 L441.0 238.0" fill="none" stroke="#b91c1c" stroke-width="1.8"/>
<path d="M463.3 135.0 L456.1 129.6 L461.5 122.4" fill="none" stroke="#b91c1c" stroke-width="1.8"/>
<path d="M385.9 152.2 L390.2 144.3 L382.2 140.1" fill="none" stroke="#b91c1c" stroke-width="1.8"/>
<circle cx="411.6" cy="85.0" r="3.6" fill="#1f2937"/>
<circle cx="330.0" cy="238.0" r="3.6" fill="#1f2937"/>
<circle cx="615.6" cy="238.0" r="3.6" fill="#1f2937"/>
<circle cx="432.0" cy="176.8" r="3.6" fill="#1f2937"/>
<circle cx="432.0" cy="238.0" r="3.6" fill="#1f2937"/>
<circle cx="468.7" cy="127.8" r="3.6" fill="#1f2937"/>
<circle cx="378.0" cy="148.0" r="3.6" fill="#1f2937"/>
<text x="411.6" y="74.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">A</text>
<text x="321.0" y="258.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">B</text>
<text x="621.6" y="258.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">C</text>
<text x="429.0" y="166.8" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">O</text>
<text x="432.0" y="260.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">D</text>
<text x="478.7" y="119.8" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">E</text>
<text x="364.0" y="144.0" font-size="18" font-weight="700" text-anchor="middle" fill="#1f2937">F</text>
<text x="442.0" y="214.8" font-size="16" font-weight="700" text-anchor="middle" fill="#1d4ed8">6</text>
<text x="381.0" y="258.0" font-size="16" font-weight="700" text-anchor="middle" fill="#b91c1c">10</text>
<text x="523.8" y="258.0" font-size="16" font-weight="700" text-anchor="middle" fill="#8a6500">18</text>
<text x="338.0" y="193.0" font-size="16" font-weight="700" text-anchor="middle" fill="#b91c1c">10</text>
<text x="556.2" y="174.9" font-size="16" font-weight="700" text-anchor="middle" fill="#8a6500">18</text>
<text x="381.8" y="117.5" font-size="16" font-weight="700" text-anchor="middle" fill="#15803d">x</text>
<text x="450.2" y="101.4" font-size="16" font-weight="700" text-anchor="middle" fill="#15803d">x</text>
<text x="475.0" y="290.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">area = r × s (lengths in cm)</text>
</g>
</svg>
"""),
],
"formulas": [
("Secant", "line meeting a circle at two points", "distance from centre < r"),
("Tangent", "line meeting a circle at exactly one point", "distance from centre = r"),
("Theorem 10.1", "tangent at P ⊥ radius OP", "∠OPX = ∠OPY = 90°"),
("Theorem 10.2", "PQ, PR tangents from P ⇒ PQ = PR", "PQ = 8 cm ⇒ PR = 8 cm"),
("Length of tangent", "PT = √(d² − r²), d = OP", "d = 10, r = 6 ⇒ PT = 8"),
("Number of tangents from a point", "inside 0, on 1, outside 2", "parallel to a given secant: 2"),
("Angle between two tangents", "∠QPR + ∠QOR = 180°", "∠QPR = 80° ⇒ ∠QOR = 100°"),
("Tangent–chord angle", "∠QPR = 2∠OQR", "∠QPR = 50° ⇒ ∠OQR = 25°"),
("Chord touching inner circle", "AB = 2√(R² − r²)", "R = 13, r = 5 ⇒ AB = 24"),
("Circumscribed quadrilateral", "AB + CD = AD + BC", "6 + 4 = 3 + 7"),
("Circumscribed triangle", "area = r × s", "r = 6, s = 35 ⇒ area = 210"),
],
"worked": [
("A point P is 17 cm from the centre O of a circle of radius 8 cm. PT is a tangent touching the circle at T. Find the length of PT. (2 marks)", """
<ol>
<li>OT ⊥ PT (radius ⊥ tangent at the point of contact), so ΔOTP is right-angled at T and OP is the hypotenuse.</li>
<li>PT² = OP² − OT² = 17² − 8² = 289 − 64 = 225.</li>
</ol>
<p class="ans">PT = √225 = <b>15 cm</b>.</p>
"""),
("PA and PB are tangents from an external point P to a circle with centre O. If ∠APB = 50°, find ∠AOB and ∠OAB. (2 marks)", """
<ol>
<li>∠OAP = ∠OBP = 90° (radius ⊥ tangent). In quadrilateral OAPB, ∠AOB = 360° − 90° − 90° − 50° = 130°.</li>
<li>In ΔOAB, OA = OB (radii), so ∠OAB = ∠OBA = (180° − 130°) ÷ 2 = 25°.</li>
</ol>
<p class="ans"><b>∠AOB = 130°, ∠OAB = 25°</b>. (Check: ∠APB = 2∠OAB = 50°.)</p>
"""),
("Prove that the tangents drawn at the ends of a diameter of a circle are parallel. (2 marks)", """
<ol>
<li>Let AB be a diameter of a circle with centre O. Let XY be the tangent at A and X′Y′ the tangent at B, with X and X′ on the same side of AB.</li>
<li>OA ⊥ XY and OB ⊥ X′Y′ (radius ⊥ tangent at the point of contact), so ∠XAB = 90° and ∠Y′BA = 90°.</li>
<li>So ∠XAB = ∠Y′BA. These are alternate angles for the lines XY and X′Y′ with transversal AB.</li>
</ol>
<p class="ans">Since a pair of alternate angles is equal, <b>XY ∥ X′Y′</b>.</p>
"""),
("Two concentric circles have radii 13 cm and 5 cm. A chord AB of the larger circle touches the smaller circle at P. Prove that P is the mid-point of AB, and find AB. (3 marks)", """
<ol>
<li>Join OP and OA (Fig. 4, left). AB is a tangent to the smaller circle at P, so OP ⊥ AB (radius ⊥ tangent).</li>
<li>AB is a chord of the larger circle and OP is the perpendicular from its centre. The perpendicular from the centre bisects a chord, so AP = PB.</li>
<li>In right triangle OPA: AP² = OA² − OP² = 13² − 5² = 169 − 25 = 144, so AP = 12 cm.</li>
<li>AB = 2 × AP = 2 × 12 = 24 cm.</li>
</ol>
<p class="ans">P is the mid-point of AB, and <b>AB = 24 cm</b>.</p>
"""),
("Two tangents TP and TQ are drawn to a circle with centre O from an external point T. Prove that ∠PTQ = 2∠OPQ. (3 marks)", """
<ol>
<li>Let ∠PTQ = θ. TP = TQ (tangents from an external point are equal), so ΔTPQ is isosceles.</li>
<li>∴ ∠TPQ = ∠TQP = ½(180° − θ) = 90° − ½θ.</li>
<li>∠OPT = 90° (radius ⊥ tangent at the point of contact).</li>
<li>∠OPQ = ∠OPT − ∠TPQ = 90° − (90° − ½θ) = ½θ = ½∠PTQ.</li>
</ol>
<p class="ans">Hence <b>∠PTQ = 2∠OPQ</b>.</p>
"""),
("PQ is a chord of length 12 cm of a circle of radius 10 cm. The tangents at P and Q meet at T. Find the length of TP. (3 marks)", """
<ol>
<li>Join OT, meeting PQ at R (Fig. 4, right). TP = TQ and OT bisects ∠PTQ, so OT ⊥ PQ and R is the mid-point of PQ. PR = 6 cm.</li>
<li>In right triangle ORP: OR² = OP² − PR² = 100 − 36 = 64, so OR = 8 cm.</li>
<li>∠TPR + ∠RPO = 90° (radius ⊥ tangent) and ∠TPR + ∠PTR = 90° (ΔTRP is right-angled at R). So ∠RPO = ∠PTR.</li>
<li>Also ∠TRP = ∠PRO = 90°, so ΔTRP ~ ΔPRO (AA).</li>
<li>TP/PO = RP/RO ⇒ TP/10 = 6/8 ⇒ TP = 60/8 = 7.5.</li>
</ol>
<p class="ans">TP = <b>7.5 cm</b>.</p>
"""),
("Prove that the lengths of tangents drawn from an external point to a circle are equal. Using this result, find AD if a quadrilateral ABCD circumscribes a circle and AB = 6 cm, BC = 7 cm, CD = 4 cm. (5 marks)", """
<p><b>Given:</b> PQ and PR are tangents from an external point P to a circle with centre O, touching it at Q and R (Fig. 3). <b>To prove:</b> PQ = PR. <b>Construction:</b> join OP, OQ, OR.</p>
<ol>
<li>In ΔOQP and ΔORP: ∠OQP = ∠ORP = 90° (radius ⊥ tangent at the point of contact); OQ = OR (radii); OP = OP (common).</li>
<li>∴ ΔOQP ≅ ΔORP (RHS), so PQ = PR (CPCT). Proved.</li>
<li>Let ABCD touch the circle at P, Q, R, S on AB, BC, CD, DA (Fig. 5, left; these letters are new for this part). By the result: AP = AS, BP = BQ, CR = CQ, DR = DS.</li>
<li>Adding: (AP + BP) + (CR + DR) = (AS + DS) + (BQ + CQ), so AB + CD = AD + BC.</li>
<li>6 + 4 = AD + 7 ⇒ AD = 3.</li>
</ol>
<p class="ans">The tangents are equal, and <b>AD = 3 cm</b>.</p>
"""),
("A triangle ABC is drawn to circumscribe a circle of radius 6 cm. The circle touches BC at D, and BD = 10 cm, DC = 18 cm. Find the sides AB and AC. (5 marks)", """
<ol>
<li>Let the circle, with centre O, touch AC at E and AB at F (Fig. 5, right). Tangents from an external point are equal: BF = BD = 10 cm, CE = CD = 18 cm, and let AF = AE = x cm.</li>
<li>AB = (x + 10) cm, AC = (x + 18) cm, BC = 28 cm. Semi-perimeter s = ½(x + 10 + x + 18 + 28) = (x + 28) cm.</li>
<li>Heron’s formula: s − BC = x, s − AC = 10, s − AB = 18, so area = √[(x + 28)(x)(10)(18)] = √[180x(x + 28)].</li>
<li>Also OD, OE, OF are perpendicular to the sides, so area = ar(OBC) + ar(OCA) + ar(OAB) = ½ × 6 × (BC + CA + AB) = 6s = 6(x + 28).</li>
<li>Equating and squaring: 180x(x + 28) = 36(x + 28)². As x + 28 ≠ 0, 180x = 36(x + 28) ⇒ 5x = x + 28 ⇒ x = 7.</li>
</ol>
<p class="ans"><b>AB = 17 cm and AC = 25 cm</b>. (Check: s = 35, area = 6 × 35 = 210 cm², and √(35 × 7 × 10 × 18) = √44100 = 210 cm².)</p>
"""),
],
"mistakes": [
("Wrong hypotenuse", "PT² = OP² + OT² = 17² + 8².", "The right angle is at T, so OP is the hypotenuse: PT² = OP² − OT²."),
("Right angle not justified", "∠OTP = 90° (from the figure).", "∠OTP = 90° (radius ⊥ tangent at the point of contact)."),
("Saying a point on the circle has two tangents", "From a point on the circle two tangents can be drawn.", "On the circle: one tangent. Only a point outside the circle has two."),
("Wrong angle relation", "∠APB = ∠AOB (opposite angles of OAPB).", "∠APB + ∠AOB = 180°: the other two angles are 90° each."),
("Pairing the wrong segments", "In a quadrilateral around a circle, AP = PB because both are tangents.", "Equal tangents start from the SAME vertex: AP = AS and BP = BQ."),
("Wrong sum of sides", "AB + BC = CD + DA for a circumscribed quadrilateral.", "Add OPPOSITE sides: AB + CD = AD + BC."),
("Half the chord given as the answer", "AP = √(13² − 5²) = 12, so the chord is 12 cm.", "AP is only half the chord: AB = 2 × 12 = 24 cm."),
],
"revision": [
"Non-intersecting line: 0 common points; tangent: 1; secant: 2.",
"A tangent is a secant whose chord has shrunk to a single point: its end points coincide.",
"The common point of a tangent and a circle is the point of contact.",
"Theorem 10.1: tangent ⊥ radius at the point of contact. Proof idea: OP is the shortest distance from O to the tangent.",
"The perpendicular to a tangent at the point of contact passes through the centre.",
"Tangents from a point: inside 0, on the circle 1, outside 2.",
"A circle has infinitely many tangents, but exactly two are parallel to a given secant.",
"Length of tangent PT = √(OP² − r²); OP is always the hypotenuse.",
"Theorem 10.2: tangents from an external point are equal. Proof: ΔOQP ≅ ΔORP by RHS, then CPCT.",
"OP bisects both the angle between the tangents and the angle between the radii.",
"Angle between two tangents + angle between the radii = 180°.",
"Tangents at the ends of a diameter are parallel.",
"A chord of the larger concentric circle that touches the smaller one is bisected at the point of contact.",
"Quadrilateral around a circle: AB + CD = AD + BC; a parallelogram around a circle is a rhombus.",
"Triangle around a circle: area = r × s; equate it to Heron’s formula to find an unknown side.",
],
"practice": [
("virtual-labs/mathematics/08-circle-tangent-radius-explorer.html", "Virtual lab: tangent and radius of a circle"),
("cbse-class-10-maths-standard-mock-tests.html", "Class 10 Mathematics Standard mock tests"),
("cbse-class-10-maths-basic-mock-tests.html", "Class 10 Mathematics Basic mock tests"),
("formula-board/", "Formula Board revision cards"),
],
}
