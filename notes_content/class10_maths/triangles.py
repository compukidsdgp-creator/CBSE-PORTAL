"""Class 10 Mathematics — Chapter 6: Triangles (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "triangles",
"class": "10", "subject": "Mathematics", "subject_slug": "maths", "number": 6,
"title": "Triangles",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-10",
"unit": "Unit IV · Geometry",
"description": "CBSE Class 10 Maths Chapter 6 notes: similar figures, similarity of triangles, the Basic Proportionality Theorem (Thales) with proof and its converse, and the AAA/AA, SSS and SAS similarity criteria — with accurate figures, solved board questions on proofs and shadows, and common mistakes.",
"glance": """
<p>Two figures are <b>similar</b> when they have the same shape but not necessarily the same size. For triangles, similarity means <b>corresponding angles are equal and corresponding sides are in the same ratio</b>, written ΔABC ~ ΔPQR. The chapter proves the <b>Basic Proportionality Theorem</b> — a line parallel to one side of a triangle divides the other two sides in the same ratio — states its converse, and gives three tests for similarity: <b>AAA (or AA), SSS and SAS</b>. These let you find unknown lengths, prove ratio and product results, and measure heights from shadows. The chapter is the same for Standard and Basic.</p>
<ul>
  <li>Proof of the Basic Proportionality Theorem (a favourite 3- or 5-mark question).</li>
  <li>Finding a length or the value of x when DE ∥ BC.</li>
  <li>Checking whether DE ∥ BC from given lengths (converse of BPT).</li>
  <li>Proving two triangles similar by AA, SSS or SAS, then using the side ratios (e.g. CA² = CB × CD, or AO/BO = CO/DO in a trapezium).</li>
  <li>Shadow and lamp-post problems.</li>
</ul>
""",
"concepts": [
("Congruent and similar figures", """
<p>In Class IX you met <b>congruent</b> figures — same shape <i>and</i> same size. Figures with the <b>same shape but not necessarily the same size</b> are called <b>similar</b>. Any two circles are similar, any two squares are similar and any two equilateral triangles are similar, whatever their sizes. Two line segments are always similar too. A photograph and its enlargement, or a map and the region it shows, are similar: one is a scaled copy of the other.</p>
<p>Every pair of congruent figures is similar (scale factor 1), but similar figures need not be congruent. Similarity is the idea behind indirect measurement — finding the height of a tower or a hill, or the distance to an object you cannot reach, from a small, measurable copy of the situation.</p>
"""),
("When are two polygons similar?", """
<p>Two polygons with the <b>same number of sides</b> are similar if <b>both</b> conditions hold:</p>
<ol>
  <li>their corresponding angles are equal, and</li>
  <li>their corresponding sides are in the same ratio (proportion). This common ratio is the <b>scale factor</b> or representative fraction.</li>
</ol>
<p>Neither condition alone is enough for polygons:</p>
<ul>
  <li>A <b>square and a rectangle</b> (non-square) have all angles equal (90°), but their sides are not in the same ratio — not similar.</li>
  <li>A <b>square and a rhombus</b> (non-square) have all sides in the same ratio, but their angles are not equal — not similar.</li>
</ul>
<p><b>Activity (shadow of a polygon).</b> A cardboard polygon held parallel to a table under a bulb casts a shadow on the table. Measuring shows that each angle of the shadow equals the corresponding angle of the cardboard, and every shadow side is the same multiple of the matching cardboard side. The shadow is an enlargement — a similar figure.</p>
"""),
("Similarity of triangles", """
<p>Triangles are polygons, so <b>ΔABC ~ ΔDEF</b> (read “is similar to”) when</p>
<p class="eq">∠A = ∠D, ∠B = ∠E, ∠C = ∠F   and   AB/DE = BC/EF = CA/FD</p>
<p>The <b>order of letters</b> shows the correspondence: A ↔ D, B ↔ E, C ↔ F. Writing ΔABC ~ ΔEDF would claim a different matching, so always list vertices in corresponding order. Triangles with equal corresponding angles are called <b>equiangular</b>. The Greek mathematician <b>Thales</b> is credited with the key fact that, for two equiangular triangles, the ratio of any two corresponding sides is always the same. That fact rests on the theorem below.</p>
"""),
("Basic Proportionality Theorem (Thales theorem)", """
<p><b>Activity.</b> Draw an angle XAY and mark points P₁, P₂, P₃, P₄, P₅ on arm AX so that AP₁ = P₁P₂ = P₂P₃ = P₃P₄ = P₄P₅ = 1 unit. Through P₅ draw any line meeting AY at B, then through P₃ draw a line parallel to P₅B meeting AB at C. Measuring gives AC/CB = 3/2, exactly AP₃/P₃P₅. A parallel line cuts the two arms in the same ratio.</p>
<p><b>Theorem 6.1.</b> If a line is drawn parallel to one side of a triangle to intersect the other two sides in distinct points, the other two sides are divided in the same ratio.</p>
<p><b>Given:</b> In ΔABC, a line parallel to BC meets AB at D and AC at E. <b>To prove:</b> AD/DB = AE/EC. <b>Construction:</b> Join BE and CD; draw EN ⊥ AB and DM ⊥ AC (Fig. 1).</p>
<p><b>Proof.</b> Area of a triangle = ½ × base × height.</p>
<ul>
  <li>ar(ADE) = ½ × AD × EN and ar(BDE) = ½ × DB × EN, so ar(ADE)/ar(BDE) = AD/DB.</li>
  <li>ar(ADE) = ½ × AE × DM and ar(DEC) = ½ × EC × DM, so ar(ADE)/ar(DEC) = AE/EC.</li>
  <li>ΔBDE and ΔDEC stand on the <b>same base DE</b> and lie <b>between the same parallels</b> DE and BC, so ar(BDE) = ar(DEC).</li>
</ul>
<p>The two ratios therefore have the same numerator and equal denominators: <b>AD/DB = AE/EC</b>.</p>
<p>Adding 1 to both sides (or inverting) gives useful forms: <b>AD/AB = AE/AC</b> and <b>DB/AB = EC/AC</b>.</p>
"""),
("Converse of the Basic Proportionality Theorem", """
<p><b>Activity.</b> Draw an angle XAY. Mark B₁, …, B₅ on AX and C₁, …, C₅ on AY with equal steps on each arm (the steps on the two arms may differ). Join B₁C₁, B₂C₂, …, B₅C₅. Every pair such as AB₁/B₁B₅ = AC₁/C₁C₅ (= 1/4), and the joining lines turn out to be <b>parallel</b> to one another.</p>
<p><b>Theorem 6.2.</b> If a line divides any two sides of a triangle in the same ratio, then the line is parallel to the third side. So if AD/DB = AE/EC in ΔABC, then <b>DE ∥ BC</b>. (This is to be understood and used; its proof by contradiction is not asked.)</p>
<p><b>Using both theorems.</b></p>
<ul>
  <li><b>Trapezium.</b> In trapezium ABCD with AB ∥ DC, let E and F lie on AD and BC with EF ∥ AB. Join AC, cutting EF at G (Fig. 3). In ΔADC, EG ∥ DC gives AE/ED = AG/GC; in ΔCAB, GF ∥ AB gives AG/GC = BF/FC. Hence <b>AE/ED = BF/FC</b>.</li>
  <li><b>Isosceles test.</b> If PS/SQ = PT/TR and ∠PST = ∠PRQ in ΔPQR, the converse gives ST ∥ QR, so ∠PST = ∠PQR (corresponding angles). Then ∠PQR = ∠PRQ, so PQ = PR and ΔPQR is <b>isosceles</b>.</li>
</ul>
"""),
("Criteria for similarity of triangles", """
<p>For triangles we do not need to check all six conditions: one set of equalities forces the other. These criteria are motivated by activities and used directly in proofs.</p>
<p><b>1. AAA criterion (Theorem 6.3).</b> If in two triangles the corresponding angles are equal, their corresponding sides are in the same ratio and the triangles are similar. <i>Activity:</i> draw BC = 3 cm and EF = 5 cm, and at their ends make equal pairs of angles (say 60° and 40°); the sides of the two triangles formed come out in the ratio 3 : 5. Since the angle sum is 180°, two equal pairs force the third, giving the <b>AA criterion</b>: <b>two angles of one triangle equal to two angles of another ⇒ the triangles are similar</b>.</p>
<p><b>2. SSS criterion (Theorem 6.4).</b> If the corresponding sides of two triangles are in the same ratio, their corresponding angles are equal and the triangles are similar. <i>Activity:</i> triangles with sides 4, 6, 5 cm and 6, 9, 7.5 cm (ratio 1.5) have matching angles equal when measured (Fig. 2).</p>
<p><b>3. SAS criterion (Theorem 6.5).</b> If one angle of a triangle equals one angle of the other and the <b>sides including these angles</b> are in the same ratio, the triangles are similar. <i>Activity:</i> ΔABC with AB = 2 cm, ∠A = 50°, AC = 4 cm and ΔDEF with DE = 3 cm, ∠D = 50°, DF = 6 cm: AB/DE = AC/DF = 2/3, and measuring shows ∠B = ∠E, ∠C = ∠F.</p>
<p>The equal angle in SAS must be the one <b>between</b> the two proportional sides. Remember also that for polygons other than triangles, equal angles alone or proportional sides alone do <b>not</b> give similarity.</p>
"""),
("Using similarity: standard results", """
<ul>
  <li><b>Parallel lines through a common point.</b> If PQ ∥ RS and PS, QR meet at O, then ∠P = ∠S and ∠Q = ∠R (alternate angles) and ∠POQ = ∠SOR (vertically opposite), so <b>ΔPOQ ~ ΔSOR</b> by AA. The same idea gives AO/CO = BO/DO for the diagonals of a trapezium.</li>
  <li><b>Finding an angle.</b> In ΔABC, AB = 3.8 cm, BC = 6 cm, CA = 3√3 cm, ∠A = 80° and ∠B = 60°; in ΔPQR, RQ = 7.6 cm, QP = 12 cm, PR = 6√3 cm. Then AB/RQ = BC/QP = CA/PR = ½, so ΔABC ~ ΔRQP (SSS) — the matching is not alphabetical. Hence ∠P = ∠C = 180° − 80° − 60° = <b>40°</b>.</li>
  <li><b>Product form.</b> If OA × OB = OC × OD for segments AC and BD meeting at O, then OA/OC = OD/OB and ∠AOD = ∠COB (vertically opposite), so ΔAOD ~ ΔCOB by SAS, giving ∠A = ∠C and ∠D = ∠B.</li>
  <li><b>Medians.</b> If ΔABC ~ ΔPQR and CM, RN are medians, then AB/PQ = AM/PN (halves of proportional sides) with ∠A = ∠P, so ΔAMC ~ ΔPNR (SAS) and <b>CM/RN = AB/PQ</b>: corresponding medians are in the ratio of corresponding sides.</li>
  <li><b>Shadows.</b> At the same moment the sun’s rays make equal angles with level ground, so a pole and its shadow form a triangle similar to a tower and its shadow. A 6 m pole casting a 4 m shadow means a tower casting 28 m has height h with h/28 = 6/4, so h = 42 m. For a lamp-post, the light ray through a person’s head gives two similar right triangles (Fig. 4).</li>
</ul>
"""),
("Writing a similarity proof: a board-answer routine", """
<ol>
  <li><b>Name the two triangles</b> you will compare, usually the ones whose sides appear in the required ratio.</li>
  <li><b>List the equal angles or proportional sides</b>, one per line, each with a reason: given, common angle, vertically opposite angles, alternate angles (AB ∥ CD), corresponding angles, or BPT.</li>
  <li><b>Name the criterion</b>: ∴ ΔABC ~ ΔPQR (AA / SSS / SAS) — vertices in corresponding order.</li>
  <li><b>Write the side ratios</b> from the correspondence: AB/PQ = BC/QR = CA/RP, and pick the pair you need.</li>
  <li><b>Cross-multiply or rearrange</b> to reach the required result, e.g. CA/CB = CD/CA ⇒ CA² = CB × CD.</li>
</ol>
<p>The theorem on areas of similar triangles and Pythagoras theorem with its converse are <b>not</b> in the 2026–27 syllabus for this chapter, so do not quote them as reasons here.</p>
"""),
],
"diagrams": [
("bpt-proof", "Proof of the Basic Proportionality Theorem: DE ∥ BC; join BE and CD and draw EN ⊥ AB, DM ⊥ AC. Triangles BDE and DEC have the same base DE and lie between the same parallels, so their areas are equal.", """
<svg viewBox="0 0 630 360" role="img" aria-labelledby="t-bpt" xmlns="http://www.w3.org/2000/svg">
<title id="t-bpt">Basic Proportionality Theorem: triangle ABC with DE parallel to BC, BE and CD joined, EN perpendicular to AB and DM perpendicular to AC, giving AD over DB equals AE over EC</title>
<polygon points="190,48 131.2,166.4 269.8,166.4" fill="#eef4ff" stroke="none"/>
<polygon points="131.2,166.4 50,330 269.8,166.4" fill="#fff7d6" stroke="none" opacity="0.9"/>
<polygon points="190.0,48.0 50.0,330.0 380.0,330.0" fill="none" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/>
<line x1="131.2" y1="166.4" x2="269.8" y2="166.4" stroke="#1d4ed8" stroke-width="2.6" stroke-linecap="round"/>
<line x1="50.0" y1="330.0" x2="269.8" y2="166.4" stroke="#c9a227" stroke-width="1.8" stroke-linecap="round" stroke-dasharray="6 4"/>
<line x1="380.0" y1="330.0" x2="131.2" y2="166.4" stroke="#15803d" stroke-width="1.8" stroke-linecap="round" stroke-dasharray="6 4"/>
<line x1="269.8" y1="166.4" x2="158.6" y2="111.2" stroke="#6b7280" stroke-width="1.5" stroke-linecap="round" stroke-dasharray="3 3"/>
<line x1="131.2" y1="166.4" x2="226.5" y2="102.2" stroke="#6b7280" stroke-width="1.5" stroke-linecap="round" stroke-dasharray="3 3"/>
<polyline points="166.7,115.2 170.7,107.2 162.6,103.2" fill="none" stroke="#6b7280" stroke-width="1.5"/>
<polyline points="219.1,107.2 214.0,99.8 221.5,94.7" fill="none" stroke="#6b7280" stroke-width="1.5"/>
<polyline points="193.5,171.3 200.5,166.4 193.5,161.5" fill="none" stroke="#1d4ed8" stroke-width="2"/>
<polyline points="208.0,334.9 215.0,330.0 208.0,325.1" fill="none" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="190.0" cy="48.0" r="3" fill="#1f2937"/>
<circle cx="50.0" cy="330.0" r="3" fill="#1f2937"/>
<circle cx="380.0" cy="330.0" r="3" fill="#1f2937"/>
<circle cx="131.2" cy="166.4" r="3" fill="#1f2937"/>
<circle cx="269.8" cy="166.4" r="3" fill="#1f2937"/>
<circle cx="158.6" cy="111.2" r="3" fill="#1f2937"/>
<circle cx="226.5" cy="102.2" r="3" fill="#1f2937"/>
<text x="190.0" y="36.0" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">A</text>
<text x="44.0" y="350.0" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">B</text>
<text x="386.0" y="350.0" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">C</text>
<text x="117.2" y="170.4" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="end" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">D</text>
<text x="283.8" y="170.4" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="start" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">E</text>
<text x="148.6" y="107.2" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="end" fill="#374151" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">N</text>
<text x="236.5" y="98.2" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="start" fill="#374151" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">M</text>
<rect x="420" y="40" width="190" height="290" rx="10" fill="#ffffff" stroke="#c7d2e5" stroke-width="1.2"/>
<text x="515.0" y="66.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">Given: DE ∥ BC</text>
<text x="515.0" y="86.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">To prove:</text>
<text x="515.0" y="106.0" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="middle" fill="#7a5c00" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">AD/DB = AE/EC</text>
<text x="515.0" y="134.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">Construction:</text>
<text x="515.0" y="154.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#374151" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">join BE and CD;</text>
<text x="515.0" y="174.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#374151" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">EN ⊥ AB, DM ⊥ AC</text>
<text x="515.0" y="202.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">ar(ADE)/ar(BDE) = AD/DB</text>
<text x="515.0" y="222.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">ar(ADE)/ar(DEC) = AE/EC</text>
<text x="515.0" y="248.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#15803d" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">ar(BDE) = ar(DEC)</text>
<text x="515.0" y="268.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#374151" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">same base DE,</text>
<text x="515.0" y="288.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#374151" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">between DE ∥ BC</text>
</svg>
"""),
("similar-sss", "Similar triangles by the SSS criterion: sides 4, 6, 5 cm and 6, 9, 7.5 cm are in the ratio 1.5, so the matching angles (shown by equal arc marks) are equal and ΔABC ~ ΔPQR.", """
<svg viewBox="0 0 745 320" role="img" aria-labelledby="t-sss" xmlns="http://www.w3.org/2000/svg">
<title id="t-sss">Two similar triangles ABC and PQR with sides 4, 6, 5 cm and 6, 9, 7.5 cm; the ratio of corresponding sides is 1.5 so corresponding angles are equal</title>
<polygon points="88.5,194.0 30.0,280.0 186.0,280.0" fill="#eef4ff" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/>
<path d="M77.2 210.5 A20 20 0 0 0 103.5 207.2" fill="none" stroke="#c9a227" stroke-width="1.8"/>
<path d="M52.0 280.0 A22 22 0 0 0 42.4 261.8" fill="none" stroke="#15803d" stroke-width="1.8"/><path d="M57.0 280.0 A27 27 0 0 0 45.2 257.7" fill="none" stroke="#15803d" stroke-width="1.8"/>
<path d="M169.5 265.4 A22 22 0 0 0 164.0 280.0" fill="none" stroke="#dc2626" stroke-width="1.8"/><path d="M165.8 262.1 A27 27 0 0 0 159.0 280.0" fill="none" stroke="#dc2626" stroke-width="1.8"/><path d="M162.0 258.8 A32 32 0 0 0 154.0 280.0" fill="none" stroke="#dc2626" stroke-width="1.8"/>
<polygon points="337.8,151.0 250.0,280.0 484.0,280.0" fill="#eef4ff" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/>
<path d="M326.5 167.6 A20 20 0 0 0 352.8 164.2" fill="none" stroke="#c9a227" stroke-width="1.8"/>
<path d="M272.0 280.0 A22 22 0 0 0 262.4 261.8" fill="none" stroke="#15803d" stroke-width="1.8"/><path d="M277.0 280.0 A27 27 0 0 0 265.2 257.7" fill="none" stroke="#15803d" stroke-width="1.8"/>
<path d="M467.5 265.4 A22 22 0 0 0 462.0 280.0" fill="none" stroke="#dc2626" stroke-width="1.8"/><path d="M463.8 262.1 A27 27 0 0 0 457.0 280.0" fill="none" stroke="#dc2626" stroke-width="1.8"/><path d="M460.0 258.8 A32 32 0 0 0 452.0 280.0" fill="none" stroke="#dc2626" stroke-width="1.8"/>
<text x="41.1" y="229.6" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">4 cm</text>
<text x="108.0" y="301.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">6 cm</text>
<text x="151.8" y="225.5" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">5 cm</text>
<text x="275.7" y="208.1" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">6 cm</text>
<text x="367.0" y="301.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">9 cm</text>
<text x="430.7" y="198.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">7.5 cm</text>
<circle cx="88.5" cy="194.0" r="3" fill="#1f2937"/>
<text x="88.5" y="187.0" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">A</text>
<circle cx="30.0" cy="280.0" r="3" fill="#1f2937"/>
<text x="18.0" y="293.0" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">B</text>
<circle cx="186.0" cy="280.0" r="3" fill="#1f2937"/>
<text x="198.0" y="293.0" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">C</text>
<circle cx="337.8" cy="151.0" r="3" fill="#1f2937"/>
<text x="337.8" y="144.0" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">P</text>
<circle cx="250.0" cy="280.0" r="3" fill="#1f2937"/>
<text x="238.0" y="293.0" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">Q</text>
<circle cx="484.0" cy="280.0" r="3" fill="#1f2937"/>
<text x="496.0" y="293.0" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">R</text>
<rect x="525" y="30" width="200" height="270" rx="10" fill="#ffffff" stroke="#c7d2e5" stroke-width="1.2"/>
<text x="625.0" y="56.0" font-family="Inter,Segoe UI,sans-serif" font-size="15" text-anchor="middle" fill="#1a3a6b" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">ΔABC ~ ΔPQR</text>
<text x="625.0" y="83.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">PQ/AB = 6/4 = 1.5</text>
<text x="625.0" y="104.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">QR/BC = 9/6 = 1.5</text>
<text x="625.0" y="125.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">RP/CA = 7.5/5 = 1.5</text>
<text x="625.0" y="152.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#7a5c00" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">sides proportional (SSS)</text>
<text x="625.0" y="181.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#c9a227" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">so ∠A = ∠P</text>
<text x="625.0" y="202.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#15803d" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">∠B = ∠Q</text>
<text x="625.0" y="223.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#dc2626" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">∠C = ∠R</text>
<text x="625.0" y="250.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#374151" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">PQR : ABC = 3 : 2</text>
</svg>
"""),
("trapezium", "Trapezium ABCD with AB ∥ EF ∥ DC. The diagonal AC meets EF at G; applying BPT in ΔADC and ΔCAB gives AE/ED = BF/FC.", """
<svg viewBox="0 0 710 330" role="img" aria-labelledby="t-trap" xmlns="http://www.w3.org/2000/svg">
<title id="t-trap">Trapezium ABCD with AB parallel to DC, a line EF parallel to AB, and diagonal AC cutting EF at G, used to show AE over ED equals BF over FC</title>
<polygon points="130.0,70.0 340.0,70.0 450.0,300.0 50.0,300.0" fill="#f8fafc" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/>
<line x1="98.0" y1="162.0" x2="384.0" y2="162.0" stroke="#1d4ed8" stroke-width="2.6" stroke-linecap="round"/>
<line x1="130.0" y1="70.0" x2="450.0" y2="300.0" stroke="#c9a227" stroke-width="1.8" stroke-linecap="round" stroke-dasharray="6 4"/>
<polyline points="228.0,74.9 235.0,70.0 228.0,65.1" fill="none" stroke="#1d4ed8" stroke-width="2"/>
<polyline points="171.0,166.9 178.0,162.0 171.0,157.1" fill="none" stroke="#1d4ed8" stroke-width="2"/>
<polyline points="314.0,166.9 321.0,162.0 314.0,157.1" fill="none" stroke="#1d4ed8" stroke-width="2"/>
<polyline points="243.0,304.9 250.0,300.0 243.0,295.1" fill="none" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="130.0" cy="70.0" r="3.2" fill="#1f2937"/>
<text x="124.0" y="60.0" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="end" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">A</text>
<circle cx="340.0" cy="70.0" r="3.2" fill="#1f2937"/>
<text x="346.0" y="60.0" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="start" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">B</text>
<circle cx="450.0" cy="300.0" r="3.2" fill="#1f2937"/>
<text x="458.0" y="318.0" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="start" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">C</text>
<circle cx="50.0" cy="300.0" r="3.2" fill="#1f2937"/>
<text x="42.0" y="318.0" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="end" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">D</text>
<circle cx="98.0" cy="162.0" r="3.2" fill="#1f2937"/>
<text x="86.0" y="167.0" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="end" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">E</text>
<circle cx="384.0" cy="162.0" r="3.2" fill="#1f2937"/>
<text x="396.0" y="167.0" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="start" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">F</text>
<circle cx="258.0" cy="162.0" r="3.2" fill="#1f2937"/>
<text x="262.0" y="152.0" font-family="Inter,Segoe UI,sans-serif" font-size="16" text-anchor="start" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">G</text>
<rect x="480" y="40" width="210" height="236" rx="10" fill="#ffffff" stroke="#c7d2e5" stroke-width="1.2"/>
<text x="585.0" y="66.0" font-family="Inter,Segoe UI,sans-serif" font-size="14" text-anchor="middle" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">AB ∥ EF ∥ DC</text>
<text x="585.0" y="96.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">In ΔADC, EG ∥ DC:</text>
<text x="585.0" y="120.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#7a5c00" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">AE/ED = AG/GC</text>
<text x="585.0" y="150.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">In ΔCAB, GF ∥ AB:</text>
<text x="585.0" y="174.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#7a5c00" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">AG/GC = BF/FC</text>
<text x="585.0" y="206.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#374151" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">Hence</text>
<text x="585.0" y="230.0" font-family="Inter,Segoe UI,sans-serif" font-size="15" text-anchor="middle" fill="#15803d" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">AE/ED = BF/FC</text>
</svg>
"""),
("lamp-post", "Lamp-post problem: a girl 0.9 m tall walks 4.8 m from a 3.6 m lamp-post. The light ray through her head makes ΔABE ~ ΔCDE, so her shadow DE = 1.6 m.", """
<svg viewBox="0 0 680 370" role="img" aria-labelledby="t-lamp" xmlns="http://www.w3.org/2000/svg">
<title id="t-lamp">A girl CD of height 0.9 m stands 4.8 m from a lamp-post AB of height 3.6 m; the light ray through her head meets the ground at E, giving similar triangles ABE and CDE and a shadow DE of 1.6 m</title>
<line x1="20.0" y1="300.0" x2="486.8" y2="300.0" stroke="#374151" stroke-width="2" stroke-linecap="round"/>
<line x1="25.0" y1="300.0" x2="17.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="39.0" y1="300.0" x2="31.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="53.0" y1="300.0" x2="45.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="67.0" y1="300.0" x2="59.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="81.0" y1="300.0" x2="73.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="95.0" y1="300.0" x2="87.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="109.0" y1="300.0" x2="101.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="123.0" y1="300.0" x2="115.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="137.0" y1="300.0" x2="129.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="151.0" y1="300.0" x2="143.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="165.0" y1="300.0" x2="157.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="179.0" y1="300.0" x2="171.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="193.0" y1="300.0" x2="185.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="207.0" y1="300.0" x2="199.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="221.0" y1="300.0" x2="213.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="235.0" y1="300.0" x2="227.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="249.0" y1="300.0" x2="241.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="263.0" y1="300.0" x2="255.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="277.0" y1="300.0" x2="269.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="291.0" y1="300.0" x2="283.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="305.0" y1="300.0" x2="297.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="319.0" y1="300.0" x2="311.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="333.0" y1="300.0" x2="325.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="347.0" y1="300.0" x2="339.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="361.0" y1="300.0" x2="353.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="375.0" y1="300.0" x2="367.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="389.0" y1="300.0" x2="381.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="403.0" y1="300.0" x2="395.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="417.0" y1="300.0" x2="409.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="431.0" y1="300.0" x2="423.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="445.0" y1="300.0" x2="437.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="459.0" y1="300.0" x2="451.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<line x1="473.0" y1="300.0" x2="465.0" y2="308.0" stroke="#9ca3af" stroke-width="1" stroke-linecap="round"/>
<rect x="35" y="76.8" width="10" height="223.2" fill="#6b7280"/>
<path d="M40 76.8 h22 v-4 h-22z" fill="#6b7280"/>
<circle cx="40.0" cy="76.8" r="8" fill="#fde68a" stroke="#c9a227" stroke-width="2"/>
<line x1="40.0" y1="76.8" x2="436.8" y2="300.0" stroke="#c9a227" stroke-width="1.8" stroke-linecap="round" stroke-dasharray="7 5"/>
<polygon points="337.6,300.0 337.6,244.2 436.8,300.0" fill="#e5e7eb" stroke="none"/>
<line x1="337.6" y1="300.0" x2="436.8" y2="300.0" stroke="#111827" stroke-width="5" stroke-linecap="round"/>
<line x1="337.6" y1="300.0" x2="337.6" y2="258.2" stroke="#1d4ed8" stroke-width="4" stroke-linecap="round"/>
<line x1="337.6" y1="274.0" x2="328.6" y2="287.6" stroke="#1d4ed8" stroke-width="3" stroke-linecap="round"/>
<line x1="337.6" y1="274.0" x2="346.6" y2="287.6" stroke="#1d4ed8" stroke-width="3" stroke-linecap="round"/>
<circle cx="337.6" cy="251.2" r="7" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2.2"/>
<circle cx="40.0" cy="76.8" r="3" fill="#1f2937"/>
<text x="26.0" y="80.8" font-family="Inter,Segoe UI,sans-serif" font-size="15" text-anchor="end" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">A</text>
<circle cx="40.0" cy="300.0" r="3" fill="#1f2937"/>
<text x="32.0" y="320.0" font-family="Inter,Segoe UI,sans-serif" font-size="15" text-anchor="end" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">B</text>
<circle cx="337.6" cy="244.2" r="3" fill="#1f2937"/>
<text x="345.6" y="238.2" font-family="Inter,Segoe UI,sans-serif" font-size="15" text-anchor="start" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">C</text>
<circle cx="337.6" cy="300.0" r="3" fill="#1f2937"/>
<text x="337.6" y="322.0" font-family="Inter,Segoe UI,sans-serif" font-size="15" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">D</text>
<circle cx="436.8" cy="300.0" r="3" fill="#1f2937"/>
<text x="444.8" y="320.0" font-family="Inter,Segoe UI,sans-serif" font-size="15" text-anchor="start" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">E</text>
<text x="60.0" y="188.4" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="start" fill="#374151" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">3.6 m</text>
<text x="323.6" y="262.8" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="end" fill="#1d4ed8" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">0.9 m</text>
<line x1="40.0" y1="344.0" x2="337.6" y2="344.0" stroke="#6b7280" stroke-width="1.2" stroke-linecap="round"/>
<line x1="337.6" y1="344.0" x2="436.8" y2="344.0" stroke="#6b7280" stroke-width="1.2" stroke-linecap="round"/>
<line x1="40.0" y1="338.0" x2="40.0" y2="350.0" stroke="#6b7280" stroke-width="1.2" stroke-linecap="round"/>
<line x1="337.6" y1="338.0" x2="337.6" y2="350.0" stroke="#6b7280" stroke-width="1.2" stroke-linecap="round"/>
<line x1="436.8" y1="338.0" x2="436.8" y2="350.0" stroke="#6b7280" stroke-width="1.2" stroke-linecap="round"/>
<text x="188.8" y="338.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#374151" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">BD = 1.2 × 4 = 4.8 m</text>
<text x="387.2" y="364.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#111827" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">DE = x</text>
<rect x="470" y="30" width="190" height="150" rx="10" fill="#ffffff" stroke="#c7d2e5" stroke-width="1.2"/>
<text x="565.0" y="56.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#1a3a6b" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">ΔABE ~ ΔCDE (AA)</text>
<text x="565.0" y="83.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">CD/AB = DE/BE</text>
<text x="565.0" y="110.0" font-family="Inter,Segoe UI,sans-serif" font-size="13" text-anchor="middle" fill="#1f2937" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">0.9/3.6 = x/(4.8 + x)</text>
<text x="565.0" y="137.0" font-family="Inter,Segoe UI,sans-serif" font-size="12" text-anchor="middle" fill="#374151" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke">3.6x = 4.32 + 0.9x</text>
<text x="565.0" y="164.0" font-family="Inter,Segoe UI,sans-serif" font-size="15" text-anchor="middle" fill="#15803d" stroke="#ffffff" stroke-width="3" stroke-linejoin="round" paint-order="stroke" font-weight="700">x = 1.6 m</text>
</svg>
"""),
],
"formulas": [
("Similar polygons", "same number of sides; corresponding angles equal AND corresponding sides in the same ratio", "square and rhombus: sides proportional, angles not equal ⇒ not similar"),
("Similar triangles", "ΔABC ~ ΔDEF ⇔ ∠A = ∠D, ∠B = ∠E, ∠C = ∠F and AB/DE = BC/EF = CA/FD", "order of letters fixes A ↔ D, B ↔ E, C ↔ F"),
("Basic Proportionality Theorem", "DE ∥ BC in ΔABC ⇒ AD/DB = AE/EC", "AD = 1.5, DB = 3, AE = 1 ⇒ EC = 2"),
("Other forms of BPT", "AD/AB = AE/AC and DB/AB = EC/AC", "AD = 2, AB = 6, AC = 9 ⇒ AE = 3"),
("Converse of BPT", "AD/DB = AE/EC ⇒ DE ∥ BC", "AD/DB = 8/4 = 2 and AE/EC = 12/6 = 2 ⇒ DE ∥ BC"),
("AAA / AA criterion", "two pairs of corresponding angles equal ⇒ triangles similar", "PQ ∥ RS ⇒ ΔPOQ ~ ΔSOR"),
("SSS criterion", "AB/DE = BC/EF = CA/FD ⇒ triangles similar", "4, 6, 5 and 6, 9, 7.5 (ratio 1.5)"),
("SAS criterion", "∠A = ∠D and AB/DE = AC/DF (sides including the angle) ⇒ similar", "AB = 2, AC = 4, DE = 3, DF = 6, ∠A = ∠D = 50°"),
("Product result", "∠ADC = ∠BAC ⇒ ΔADC ~ ΔBAC ⇒ CA² = CB × CD", "CB = 9, CD = 4 ⇒ CA = 6"),
("Medians of similar triangles", "ΔABC ~ ΔPQR, AD and PM medians ⇒ AB/PQ = AD/PM", "sides in ratio 3 : 2 ⇒ medians in ratio 3 : 2"),
("Shadows (same time)", "height of object / its shadow is the same for all objects", "6 m pole, 4 m shadow; 28 m shadow ⇒ 42 m tower"),
],
"worked": [
("In ΔABC, D and E are points on AB and AC such that DE ∥ BC. If AD = 1.5 cm, DB = 3 cm and AE = 1 cm, find EC. (1 mark)", """
<ol>
<li>DE ∥ BC, so by BPT: AD/DB = AE/EC.</li>
<li>1.5/3 = 1/EC ⇒ EC = 3/1.5 = 2.</li>
</ol>
<p class="ans"><b>EC = 2 cm</b>.</p>
"""),
("In ΔABC, DE ∥ BC with D on AB and E on AC. If AD = x, DB = x − 2, AE = x + 2 and EC = x − 1, find x. (2 marks)", """
<ol>
<li>By BPT, AD/DB = AE/EC ⇒ x/(x − 2) = (x + 2)/(x − 1).</li>
<li>Cross-multiply: x(x − 1) = (x − 2)(x + 2) ⇒ x² − x = x² − 4 ⇒ −x = −4.</li>
<li>Check: AD = 4, DB = 2, AE = 6, EC = 3 ⇒ 4/2 = 6/3 = 2 ✓ (all lengths positive).</li>
</ol>
<p class="ans"><b>x = 4</b>.</p>
"""),
("D and E are points on sides AB and AC of ΔABC with AB = 12 cm, AD = 8 cm, AE = 12 cm and AC = 18 cm. Show that DE ∥ BC. (2 marks)", """
<ol>
<li>DB = AB − AD = 12 − 8 = 4 cm; EC = AC − AE = 18 − 12 = 6 cm.</li>
<li>AD/DB = 8/4 = 2 and AE/EC = 12/6 = 2, so AD/DB = AE/EC.</li>
</ol>
<p class="ans">DE divides AB and AC in the same ratio, so by the <b>converse of BPT, DE ∥ BC</b>.</p>
"""),
("D is a point on side BC of ΔABC such that ∠ADC = ∠BAC. Show that CA² = CB × CD. If CB = 9 cm and CD = 4 cm, find CA. (3 marks)", """
<ol>
<li>In ΔADC and ΔBAC: ∠ADC = ∠BAC (given) and ∠ACD = ∠BCA (common angle C).</li>
<li>∴ ΔADC ~ ΔBAC (AA similarity), with A ↔ B, D ↔ A, C ↔ C.</li>
<li>Corresponding sides are proportional: CA/CB = CD/CA.</li>
<li>Cross-multiplying: <b>CA² = CB × CD</b>.</li>
<li>CA² = 9 × 4 = 36 ⇒ CA = 6 cm (length is positive).</li>
</ol>
<p class="ans">CA² = CB × CD is proved; <b>CA = 6 cm</b>.</p>
"""),
("ABCD is a trapezium with AB ∥ DC whose diagonals intersect at O. Show that AO/BO = CO/DO. (3 marks)", """
<ol>
<li>In ΔAOB and ΔCOD: ∠OAB = ∠OCD and ∠OBA = ∠ODC (alternate angles, AB ∥ DC with transversals AC and BD).</li>
<li>Also ∠AOB = ∠COD (vertically opposite angles).</li>
<li>∴ ΔAOB ~ ΔCOD (AA similarity), with A ↔ C, O ↔ O, B ↔ D.</li>
<li>So AO/CO = BO/DO = AB/CD.</li>
<li>From AO/CO = BO/DO, interchange the means: AO/BO = CO/DO.</li>
</ol>
<p class="ans">Hence <b>AO/BO = CO/DO</b>.</p>
"""),
("A girl of height 90 cm is walking away from the base of a lamp-post at a speed of 1.2 m/s. If the lamp is 3.6 m above the ground, find the length of her shadow after 4 seconds. (3 marks)", """
<ol>
<li>Let AB be the lamp-post (AB = 3.6 m) and CD the girl (CD = 0.9 m) after 4 s (Fig. 4). Distance walked BD = 1.2 × 4 = 4.8 m. Let the shadow DE = x m.</li>
<li>In ΔABE and ΔCDE: ∠B = ∠D = 90° (both vertical) and ∠E is common, so ΔABE ~ ΔCDE (AA).</li>
<li>CD/AB = DE/BE ⇒ 0.9/3.6 = x/(4.8 + x).</li>
<li>3.6x = 0.9(4.8 + x) = 4.32 + 0.9x ⇒ 2.7x = 4.32 ⇒ x = 1.6.</li>
</ol>
<p class="ans">Length of her shadow after 4 s = <b>1.6 m</b>.</p>
"""),
("AD and PM are medians of triangles ABC and PQR respectively, where ΔABC ~ ΔPQR. Prove that AB/PQ = AD/PM. (3 marks)", """
<ol>
<li>ΔABC ~ ΔPQR ⇒ ∠B = ∠Q and AB/PQ = BC/QR.</li>
<li>D and M are midpoints, so BC = 2BD and QR = 2QM. Hence AB/PQ = 2BD/2QM = BD/QM.</li>
<li>In ΔABD and ΔPQM: ∠B = ∠Q and AB/PQ = BD/QM (sides including the equal angles).</li>
<li>∴ ΔABD ~ ΔPQM (SAS similarity).</li>
<li>Corresponding sides: AB/PQ = AD/PM.</li>
</ol>
<p class="ans">Hence <b>AB/PQ = AD/PM</b> — medians are in the ratio of corresponding sides.</p>
"""),
("State and prove the Basic Proportionality Theorem. Using it, prove that if ABCD is a trapezium with AB ∥ DC and E, F are points on the non-parallel sides AD and BC such that EF ∥ AB, then AE/ED = BF/FC. (5 marks)", """
<p><b>Statement.</b> If a line is drawn parallel to one side of a triangle to intersect the other two sides in distinct points, the other two sides are divided in the same ratio.</p>
<ol>
<li><b>Given:</b> ΔABC with DE ∥ BC, D on AB, E on AC. <b>To prove:</b> AD/DB = AE/EC. <b>Construction:</b> join BE and CD; draw EN ⊥ AB and DM ⊥ AC (Fig. 1).</li>
<li>ar(ADE)/ar(BDE) = (½ × AD × EN)/(½ × DB × EN) = AD/DB … (1)</li>
<li>ar(ADE)/ar(DEC) = (½ × AE × DM)/(½ × EC × DM) = AE/EC … (2)</li>
<li>ΔBDE and ΔDEC are on the same base DE and between the same parallels DE and BC, so ar(BDE) = ar(DEC) … (3)</li>
<li>From (1), (2) and (3): AD/DB = AE/EC. Hence proved.</li>
<li><b>Application:</b> join AC, meeting EF at G (Fig. 3). Since EF ∥ AB ∥ DC, EG ∥ DC and GF ∥ AB.</li>
<li>In ΔADC, EG ∥ DC ⇒ AE/ED = AG/GC (BPT) … (4)</li>
<li>In ΔCAB, GF ∥ AB ⇒ CG/GA = CF/FB, i.e. AG/GC = BF/FC (BPT) … (5)</li>
<li>From (4) and (5): AE/ED = BF/FC.</li>
</ol>
<p class="ans">Both results proved: <b>AD/DB = AE/EC</b>, and in the trapezium <b>AE/ED = BF/FC</b>.</p>
"""),
],
"mistakes": [
("Writing vertices in the wrong order", "∠A = ∠Q, ∠B = ∠P, ∠C = ∠R, so ΔABC ~ ΔPQR.", "Match equal angles in order: ΔABC ~ ΔQPR. The order decides which sides you may put in a ratio."),
("Mixing parts and wholes in BPT", "DE ∥ BC ⇒ AD/AB = AE/EC.", "Use part/part or part/whole on both sides alike: AD/DB = AE/EC or AD/AB = AE/AC."),
("Using BPT ratios for the parallel side", "DE ∥ BC ⇒ AD/DB = DE/BC.", "DE/BC = AD/AB (from ΔADE ~ ΔABC by AA), not AD/DB."),
("Wrong angle in SAS", "AB/PQ = BC/QR and ∠A = ∠P ⇒ similar (SAS).", "The equal angle must lie between the proportional sides: here it must be ∠B = ∠Q."),
("Assuming all quadrilaterals with equal angles (or proportional sides) are similar", "A square and a rectangle are similar because all angles are 90°.", "For polygons both conditions are needed; a square and a non-square rectangle (or rhombus) are not similar."),
("Missing reasons in proofs", "∠1 = ∠2, ∠3 = ∠4, so triangles similar.", "Write each reason (alternate angles as AB ∥ DC, common angle, vertically opposite) and name the criterion (AA)."),
("Quoting deleted theorems", "Using ratio of areas = (ratio of sides)² or Pythagoras as a step.", "These are not in the 2026–27 syllabus for this chapter; use BPT and AA/SSS/SAS only."),
],
"revision": [
"Similar figures: same shape, not necessarily the same size; congruent figures are always similar.",
"All circles, all squares, all equilateral triangles and all line segments are similar.",
"Polygons are similar only if corresponding angles are equal AND corresponding sides are proportional.",
"Square vs rectangle: angles equal, sides not proportional; square vs rhombus: sides proportional, angles not equal.",
"ΔABC ~ ΔDEF means ∠A = ∠D, ∠B = ∠E, ∠C = ∠F and AB/DE = BC/EF = CA/FD.",
"The order of letters in a similarity statement fixes the correspondence.",
"BPT (Thales): DE ∥ BC ⇒ AD/DB = AE/EC; also AD/AB = AE/AC.",
"BPT proof: join BE, CD; draw EN ⊥ AB, DM ⊥ AC; ar(BDE) = ar(DEC) (same base, same parallels).",
"Converse of BPT: AD/DB = AE/EC ⇒ DE ∥ BC.",
"AAA ⇒ similar; two equal angles are enough (AA) because angles sum to 180°.",
"SSS: all three side ratios equal ⇒ similar.",
"SAS: one equal angle and proportional sides INCLUDING it ⇒ similar.",
"Parallel lines give equal alternate/corresponding angles — the usual route to AA.",
"∠ADC = ∠BAC ⇒ ΔADC ~ ΔBAC ⇒ CA² = CB × CD.",
"Shadows at the same time: height ÷ shadow is constant; lamp-post problems use AA with a common angle.",
"Areas of similar triangles and Pythagoras theorem are deleted from this chapter for 2026–27.",
],
"practice": [
("chapters/triangles-10.html", "Triangles chapter quiz"),
("cbse-class-10-maths-standard-mock-tests.html", "Class 10 Mathematics Standard mock tests"),
("cbse-class-10-maths-basic-mock-tests.html", "Class 10 Mathematics Basic mock tests"),
("formula-board/", "Formula Board revision cards"),
],
}
