"""Class 10 Mathematics — Chapter 8: Introduction to Trigonometry (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "introduction-to-trigonometry",
"class": "10", "subject": "Mathematics", "subject_slug": "maths", "number": 8,
"title": "Introduction to Trigonometry",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-14",
"unit": "Unit V · Trigonometry",
"description": "CBSE Class 10 Maths Chapter 8 notes: the six trigonometric ratios of an acute angle, why they depend only on the angle, values at 0°, 30°, 45°, 60° and 90°, and the three identities with proofs — with diagrams, solved board questions and common mistakes.",
"glance": """
<p>Trigonometry means “measuring triangles”. In a right-angled triangle, the ratios of the sides depend only on the size of an acute angle, not on how big the triangle is. These six ratios — sine, cosine, tangent, cosecant, secant and cotangent — let you find unknown sides and angles, and they are the tools for Chapter 9 (heights and distances). The chapter is common to Mathematics Standard and Basic and, together with Chapter 9, carries about 12 marks. Trigonometric ratios of complementary angles (sin(90° − A) = cos A and so on) have been removed from the rationalised syllabus.</p>
<ul>
  <li>Given one ratio (e.g. tan A = 4/3), find all the others by drawing the triangle.</li>
  <li>Evaluating expressions using the values at 0°, 30°, 45°, 60°, 90°.</li>
  <li>Finding an angle or side, or A and B from conditions like sin(A − B) = 1/2.</li>
  <li>Proving identities using sin²A + cos²A = 1, sec²A − tan²A = 1, cosec²A − cot²A = 1.</li>
  <li>True/false and MCQ checks: can sin A exceed 1? is sin(A + B) = sin A + sin B?</li>
</ul>
""",
"concepts": [
("What trigonometry is for", """
<p>The height of a minaret, the width of a river or the distance of a ship from a lighthouse cannot be measured with a tape. In each case we can picture a <b>right-angled triangle</b>; if one side and one acute angle are known, trigonometry gives the other sides. This chapter builds the tools for <b>acute</b> angles (extended at the end to 0° and 90°); Chapter 9 uses them.</p>
"""),
("Naming the sides with respect to an angle", """
<p>Take △ABC right-angled at B (Fig. 1). The longest side AC, opposite the right angle, is always the <b>hypotenuse</b>. The other two sides are named <b>relative to the angle you are looking at</b>:</p>
<ul>
  <li>For ∠A: BC is the <b>side opposite</b> to ∠A and AB is the <b>side adjacent</b> to ∠A.</li>
  <li>For ∠C: AB is the side opposite and BC is the side adjacent.</li>
</ul>
<p>So the same side changes its name when the angle changes. Always mark the angle first, then name the sides.</p>
"""),
("The six trigonometric ratios", """
<p>For an acute angle A in △ABC right-angled at B:</p>
<p class="eq">sin A = opposite/hypotenuse = BC/AC     cos A = adjacent/hypotenuse = AB/AC     tan A = opposite/adjacent = BC/AB</p>
<p class="eq">cosec A = 1/sin A = AC/BC     sec A = 1/cos A = AC/AB     cot A = 1/tan A = AB/BC</p>
<p>Two relations follow straight from the definitions and are used constantly:</p>
<p class="eq">tan A = sin A / cos A        cot A = cos A / sin A</p>
<p>Notes for writing answers:</p>
<ul>
  <li>“sin A” is one symbol — the sine of angle A. It is <b>not</b> sin × A, and the “sin” has no meaning without an angle.</li>
  <li>(sin A)² is written <b>sin²A</b>; similarly cos²A, tan²A.</li>
  <li>The hypotenuse is the longest side, so for an acute angle <b>0 &lt; sin A &lt; 1</b> and <b>0 &lt; cos A &lt; 1</b>, while sec A and cosec A are greater than 1. tan A can take any positive value. A statement like “cos A = 4/3” or “sec A = 12/13” is therefore impossible.</li>
</ul>
"""),
("Why the ratios depend only on the angle", """
<p>Take any point P on the hypotenuse AC and draw PM ⊥ AB (Fig. 2). Triangles AMP and ABC have ∠A common and ∠AMP = ∠ABC = 90°, so <b>△AMP ~ △ABC by the AA criterion</b>. Corresponding sides of similar triangles are proportional:</p>
<p class="eq">AM/AB = AP/AC = MP/BC   ⇒   MP/AP = BC/AC</p>
<p>So sin A works out the same in the small triangle and in the large one; the same argument holds for every ratio. A trigonometric ratio therefore has a <b>single, definite value for each angle</b> — it does not depend on the lengths of the sides. This is why we can make a table of values.</p>
<p>It also means that if one ratio is known, the triangle can be drawn with sides in that ratio: if tan A = 4/3, take BC = 4k and AB = 3k (k &gt; 0). By Pythagoras, AC² = 16k² + 9k² = 25k², so AC = 5k. Then sin A = 4/5, cos A = 3/5, cot A = 3/4, sec A = 5/3, cosec A = 5/4. The k cancels in every ratio.</p>
<p>A consequence (NCERT example): if ∠B and ∠Q are acute and sin B = sin Q, then ∠B = ∠Q. Placing them in right triangles ABC and PQR, AC/AB = PR/PQ = k, and Pythagoras gives BC/QR = k too, so the triangles are similar (SSS) and the angles are equal.</p>
"""),
("Using a known side and ratio", """
<p>Two standard patterns:</p>
<ul>
  <li><b>Two sides known.</b> In △ACB right-angled at C with AB = 29 and BC = 21, let ∠ABC = θ. Then AC = √(29² − 21²) = √400 = 20, so cos θ = 21/29, sin θ = 20/29 and cos²θ − sin²θ = (441 − 400)/841 = <b>41/841</b>.</li>
  <li><b>A sum of sides known.</b> In △OPQ right-angled at P, OP = 7 cm and OQ − PQ = 1 cm. Let PQ = x, so OQ = x + 1. Then (x + 1)² = x² + 49 gives 2x + 1 = 49, x = 24. So PQ = 24, OQ = 25 and sin Q = 7/25, cos Q = 24/25.</li>
</ul>
<p>In such questions, first find the missing side by Pythagoras, then read off the ratio for the angle asked — check which side is opposite <b>that</b> angle.</p>
"""),
("Ratios of 45°, 30° and 60°", """
<p><b>45°.</b> In △ABC right-angled at B with ∠A = 45°, ∠C is also 45°, so BC = AB = a. Then AC = √(a² + a²) = a√2 (Fig. 3, left):</p>
<p class="eq">sin 45° = cos 45° = 1/√2     tan 45° = 1     cosec 45° = sec 45° = √2     cot 45° = 1</p>
<p><b>30° and 60°.</b> Take an equilateral triangle ABC of side 2a and draw AD ⊥ BC. △ABD ≅ △ACD (RHS), so BD = DC = a and ∠BAD = 30°, ∠ABD = 60°. By Pythagoras, AD = √(4a² − a²) = a√3 (Fig. 3, right). In △ABD:</p>
<p class="eq">sin 30° = 1/2,  cos 30° = √3/2,  tan 30° = 1/√3     sin 60° = √3/2,  cos 60° = 1/2,  tan 60° = √3</p>
<p>The reciprocals give cosec 30° = 2, sec 30° = 2/√3, cot 30° = √3, cosec 60° = 2/√3, sec 60° = 2, cot 60° = 1/√3.</p>
"""),
("Ratios of 0° and 90°", """
<p>Keep the hypotenuse AC fixed and make ∠A smaller and smaller (Fig. 4). The side BC shrinks towards 0 and AB grows until it is almost equal to AC. So sin A = BC/AC gets close to 0 and cos A = AB/AC gets close to 1. We therefore <b>define</b> sin 0° = 0 and cos 0° = 1. Then tan 0° = 0 and sec 0° = 1, while cosec 0° and cot 0° are <b>not defined</b> (division by sin 0° = 0).</p>
<p>When ∠A is made larger and approaches 90°, ∠C approaches 0°, AB shrinks towards 0 and BC approaches AC. So sin 90° = 1 and cos 90° = 0; cot 90° = 0, cosec 90° = 1, and <b>tan 90° and sec 90° are not defined</b>.</p>
<p>The full table to memorise:</p>
<table>
<tr><th>∠A</th><th>0°</th><th>30°</th><th>45°</th><th>60°</th><th>90°</th></tr>
<tr><td>sin A</td><td>0</td><td>1/2</td><td>1/√2</td><td>√3/2</td><td>1</td></tr>
<tr><td>cos A</td><td>1</td><td>√3/2</td><td>1/√2</td><td>1/2</td><td>0</td></tr>
<tr><td>tan A</td><td>0</td><td>1/√3</td><td>1</td><td>√3</td><td>not defined</td></tr>
<tr><td>cosec A</td><td>not defined</td><td>2</td><td>√2</td><td>2/√3</td><td>1</td></tr>
<tr><td>sec A</td><td>1</td><td>2/√3</td><td>√2</td><td>2</td><td>not defined</td></tr>
<tr><td>cot A</td><td>not defined</td><td>√3</td><td>1</td><td>1/√3</td><td>0</td></tr>
</table>
<p>Memory aid: sin A for 0°, 30°, 45°, 60°, 90° is √0/2, √1/2, √2/2, √3/2, √4/2; cos A is the same list backwards. As A increases from 0° to 90°, sin A increases from 0 to 1 and cos A decreases from 1 to 0.</p>
<p><b>Using the table.</b> In △ABC right-angled at B with AB = 5 cm and ∠ACB = 30°: tan 30° = AB/BC gives BC = 5√3 cm, and sin 30° = AB/AC gives AC = 10 cm. In △PQR right-angled at Q with PQ = 3 cm and PR = 6 cm: sin R = 3/6 = 1/2, so ∠R = 30° and ∠P = 60°. If sin(A − B) = 1/2 and cos(A + B) = 1/2 with A &gt; B, then A − B = 30° and A + B = 60°, so A = 45°, B = 15°.</p>
<p>Note that sin(A + B) is <b>not</b> sin A + sin B: with A = B = 30°, sin 60° = √3/2 but sin 30° + sin 30° = 1.</p>
"""),
("Trigonometric identities", """
<p>An equation is an <b>identity</b> if it is true for every value of the angle for which both sides are defined. In △ABC right-angled at B, AB² + BC² = AC². Dividing by AC²:</p>
<p class="eq">(AB/AC)² + (BC/AC)² = 1   ⇒   cos²A + sin²A = 1   (0° ≤ A ≤ 90°)</p>
<p>Dividing AB² + BC² = AC² by AB² instead:</p>
<p class="eq">1 + tan²A = sec²A   (0° ≤ A &lt; 90°)</p>
<p>Dividing by BC²:</p>
<p class="eq">cot²A + 1 = cosec²A   (0° &lt; A ≤ 90°)</p>
<p>The ranges matter because tan and sec are not defined at 90°, and cot and cosec are not defined at 0°. You can check each identity with the table: at 30°, 1 + (1/√3)² = 4/3 = (2/√3)².</p>
<p>Useful rearranged forms: sin²A = 1 − cos²A; cos²A = 1 − sin²A; sec²A − tan²A = 1, i.e. (sec A − tan A)(sec A + tan A) = 1; cosec²A − cot²A = 1.</p>
<p><b>Expressing one ratio through another.</b> From cos²A = 1 − sin²A, cos A = √(1 − sin²A) (positive, since A is acute). Hence tan A = sin A/√(1 − sin²A) and sec A = 1/√(1 − sin²A). Likewise, if tan A = 1/√3, then sec²A = 1 + 1/3 = 4/3, sec A = 2/√3 and cos A = √3/2.</p>
<p><b>How to prove an identity.</b> Start from the more complicated side and work towards the other; never move terms across the “=” as if it were an equation you were solving. Common moves:</p>
<ol>
  <li>Change everything to sin and cos when nothing else suggests itself.</li>
  <li>Take an LCM and simplify.</li>
  <li>Replace 1 by sin²A + cos²A or by sec²A − tan²A, so that a difference of squares appears.</li>
  <li>Multiply numerator and denominator by a conjugate such as (1 + sin A).</li>
</ol>
<p>Example: sec A(1 − sin A)(sec A + tan A) = (1/cos A)(1 − sin A)(1 + sin A)/cos A = (1 − sin²A)/cos²A = cos²A/cos²A = <b>1</b>. Example: (cot A − cos A)/(cot A + cos A): divide each term by cos A (using cot A/cos A = 1/sin A = cosec A) to get <b>(cosec A − 1)/(cosec A + 1)</b>.</p>
"""),
],
"diagrams": [
("sides", "Naming the sides of △ABC (right-angled at B). The hypotenuse AC never changes; “opposite” and “adjacent” swap when you move from ∠A to ∠C.", """
<svg viewBox="0 0 600 340" role="img" aria-labelledby="t-sd" xmlns="http://www.w3.org/2000/svg">
<title id="t-sd">Two copies of right triangle ABC showing the opposite, adjacent and hypotenuse sides for angle A and for angle C</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="140" y="34" font-size="14" font-weight="700" text-anchor="middle">With respect to ∠A</text>
<text x="440" y="34" font-size="14" font-weight="700" text-anchor="middle">With respect to ∠C</text>
<!-- left triangle -->
<line x1="50" y1="250" x2="230" y2="90" stroke="#1d4ed8" stroke-width="3"/>
<line x1="50" y1="250" x2="230" y2="250" stroke="#0f766e" stroke-width="3"/>
<line x1="230" y1="250" x2="230" y2="90" stroke="#c2410c" stroke-width="3"/>
<path d="M216 250 L216 236 L230 236" fill="none" stroke="#1f2937" stroke-width="1.4"/>
<path d="M84 250 A34 34 0 0 0 75.4 227.4" fill="#fde68a" fill-opacity=".6" stroke="#92400e" stroke-width="1.6"/>
<g font-size="14" font-weight="700"><text x="40" y="266" text-anchor="end">A</text><text x="238" y="266">B</text><text x="238" y="86">C</text></g>
<text x="128" y="158" font-size="13" font-weight="700" fill="#1d4ed8" text-anchor="end">hypotenuse</text>
<text x="140" y="272" font-size="13" font-weight="700" fill="#0f766e" text-anchor="middle">adjacent to ∠A</text>
<text x="238" y="166" font-size="13" font-weight="700" fill="#c2410c">opposite</text>
<text x="238" y="182" font-size="13" font-weight="700" fill="#c2410c">to ∠A</text>
<text x="140" y="304" font-size="12.5" text-anchor="middle">sin A = BC/AC,  cos A = AB/AC</text>
<text x="140" y="324" font-size="12.5" text-anchor="middle">tan A = BC/AB</text>
<!-- right triangle -->
<line x1="350" y1="250" x2="530" y2="90" stroke="#1d4ed8" stroke-width="3"/>
<line x1="350" y1="250" x2="530" y2="250" stroke="#c2410c" stroke-width="3"/>
<line x1="530" y1="250" x2="530" y2="90" stroke="#0f766e" stroke-width="3"/>
<path d="M516 250 L516 236 L530 236" fill="none" stroke="#1f2937" stroke-width="1.4"/>
<path d="M530 120 A30 30 0 0 1 507.6 109.9" fill="#fde68a" fill-opacity=".6" stroke="#92400e" stroke-width="1.6"/>
<g font-size="14" font-weight="700"><text x="340" y="266" text-anchor="end">A</text><text x="538" y="266">B</text><text x="538" y="86">C</text></g>
<text x="428" y="158" font-size="13" font-weight="700" fill="#1d4ed8" text-anchor="end">hypotenuse</text>
<text x="440" y="272" font-size="13" font-weight="700" fill="#c2410c" text-anchor="middle">opposite to ∠C</text>
<text x="538" y="166" font-size="13" font-weight="700" fill="#0f766e">adjacent</text>
<text x="538" y="182" font-size="13" font-weight="700" fill="#0f766e">to ∠C</text>
<text x="440" y="304" font-size="12.5" text-anchor="middle">sin C = AB/AC,  cos C = BC/AC</text>
<text x="440" y="324" font-size="12.5" text-anchor="middle">tan C = AB/BC</text>
</g>
</svg>
"""),
("similar", "Why a ratio depends only on the angle: △AMP ~ △ABC (AA), so MP/AM = BC/AB. Here both equal 1/2, so tan A = 1/2 whichever triangle you measure.", """
<svg viewBox="0 0 520 370" role="img" aria-labelledby="t-sm" xmlns="http://www.w3.org/2000/svg">
<title id="t-sm">Right triangle ABC with a smaller similar triangle AMP inside it sharing angle A</title>
<path d="M60 260 L460 260 L460 60 Z" fill="#dbe7fb" fill-opacity=".45"/>
<path d="M60 260 L260 260 L260 160 Z" fill="#fde7c4" fill-opacity=".85"/>
<g stroke="#1f2937" stroke-width="2.2" fill="none"><path d="M60 260 L460 260 L460 60 Z"/></g>
<line x1="260" y1="260" x2="260" y2="160" stroke="#c2410c" stroke-width="2.6"/>
<g fill="none" stroke="#1f2937" stroke-width="1.4"><path d="M446 260 L446 246 L460 246"/><path d="M246 260 L246 246 L260 246"/></g>
<path d="M100 260 A40 40 0 0 0 95.8 242.1" fill="none" stroke="#92400e" stroke-width="1.8"/>
<g fill="#1f2937"><circle cx="260" cy="160" r="4"/><circle cx="260" cy="260" r="4"/></g>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<g font-size="14" font-weight="700"><text x="50" y="276" text-anchor="end">A</text><text x="468" y="276">B</text><text x="468" y="58">C</text><text x="260" y="280" text-anchor="middle">M</text><text x="252" y="148" text-anchor="end">P</text></g>
<g font-size="13" font-weight="700">
<text x="160" y="280" text-anchor="middle" fill="#c2410c">AM = 4</text>
<text x="268" y="214" fill="#c2410c">MP = 2</text>
<text x="468" y="165" fill="#1d4ed8">BC = 4</text>
</g>
<line x1="60" y1="296" x2="460" y2="296" stroke="#1d4ed8" stroke-width="1.2"/>
<g stroke="#1d4ed8" stroke-width="1.2"><line x1="60" y1="290" x2="60" y2="302"/><line x1="460" y1="290" x2="460" y2="302"/></g>
<text x="360" y="290" font-size="13" font-weight="700" fill="#1d4ed8" text-anchor="middle">AB = 8</text>
<text x="260" y="328" font-size="13.5" font-weight="700" text-anchor="middle">△AMP ~ △ABC (∠A common, ∠M = ∠B = 90°)</text>
<text x="260" y="352" font-size="13.5" font-weight="700" text-anchor="middle" fill="#0f766e">tan A = MP/AM = 2/4 = BC/AB = 4/8 = 1/2</text>
</g>
</svg>
"""),
("special-angles", "Left: an isosceles right triangle gives the ratios of 45°. Right: half of an equilateral triangle of side 2a gives the ratios of 30° and 60°.", """
<svg viewBox="0 0 600 340" role="img" aria-labelledby="t-sa" xmlns="http://www.w3.org/2000/svg">
<title id="t-sa">Isosceles right triangle with sides a, a and a root 2, and an equilateral triangle of side 2a split by its altitude a root 3</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="140" y="30" font-size="13" font-weight="700" text-anchor="middle">45°: isosceles right triangle</text>
<text x="440" y="30" font-size="13" font-weight="700" text-anchor="middle">30° and 60°: half an equilateral triangle</text>
<!-- 45 triangle -->
<path d="M50 260 L230 260 L230 80 Z" fill="#dbe7fb" fill-opacity=".55" stroke="#1f2937" stroke-width="2.2"/>
<path d="M216 260 L216 246 L230 246" fill="none" stroke="#1f2937" stroke-width="1.4"/>
<g font-size="14" font-weight="700"><text x="40" y="276" text-anchor="end">A</text><text x="238" y="276">B</text><text x="238" y="76">C</text></g>
<g font-size="13" font-weight="700" fill="#0f766e"><text x="140" y="280" text-anchor="middle">a</text><text x="240" y="175">a</text></g>
<text x="128" y="160" font-size="13" font-weight="700" fill="#1d4ed8" text-anchor="end">a√2</text>
<g font-size="12" fill="#92400e" font-weight="700"><text x="86" y="252">45°</text><text x="224" y="122" text-anchor="end">45°</text></g>
<text x="140" y="316" font-size="12" text-anchor="middle">sin 45° = cos 45° = 1/√2,  tan 45° = 1</text>
<!-- equilateral -->
<path d="M330 270 L530 270 L430 96.8 Z" fill="#fde7c4" fill-opacity=".6" stroke="#1f2937" stroke-width="2.2"/>
<line x1="430" y1="96.8" x2="430" y2="270" stroke="#c2410c" stroke-width="2.2" stroke-dasharray="6 4"/>
<path d="M430 256 L444 256 L444 270" fill="none" stroke="#1f2937" stroke-width="1.4"/>
<g font-size="14" font-weight="700"><text x="430" y="88" text-anchor="middle">A</text><text x="320" y="286" text-anchor="end">B</text><text x="540" y="286">C</text><text x="430" y="290" text-anchor="middle">D</text></g>
<g font-size="13" font-weight="700" fill="#0f766e"><text x="370" y="180" text-anchor="end">2a</text><text x="490" y="180">2a</text><text x="380" y="290" text-anchor="middle">a</text><text x="480" y="290" text-anchor="middle">a</text></g>
<text x="436" y="206" font-size="13" font-weight="700" fill="#c2410c">a√3</text>
<g font-size="12" fill="#92400e" font-weight="700"><text x="348" y="262">60°</text><text x="426" y="160" text-anchor="end">30°</text></g>
<text x="440" y="316" font-size="12" text-anchor="middle">In △ABD: sin 30° = a/2a = 1/2,  cos 30° = √3/2</text>
<text x="440" y="334" font-size="12" text-anchor="middle">sin 60° = √3/2,  cos 60° = 1/2,  tan 60° = √3</text>
</g>
</svg>
"""),
("zero-ninety", "Keeping the hypotenuse fixed and shrinking ∠A: BC → 0 and AB → AC, which is why sin 0° = 0 and cos 0° = 1. Enlarging ∠A towards 90° gives sin 90° = 1 and cos 90° = 0.", """
<svg viewBox="0 0 600 320" role="img" aria-labelledby="t-zn" xmlns="http://www.w3.org/2000/svg">
<title id="t-zn">Three right triangles with the same hypotenuse and decreasing angle A, showing the opposite side shrinking to zero</title>
<path d="M340 280 A280 280 0 0 0 200 37.5" fill="none" stroke="#9ca3af" stroke-width="1.3" stroke-dasharray="5 4"/>
<line x1="40" y1="280" x2="360" y2="280" stroke="#1f2937" stroke-width="2"/>
<g stroke-width="2.4">
<line x1="60" y1="280" x2="220.6" y2="50.6" stroke="#c2410c"/><line x1="220.6" y1="50.6" x2="220.6" y2="280" stroke="#c2410c" stroke-dasharray="5 3"/>
<line x1="60" y1="280" x2="302.5" y2="140" stroke="#0f766e"/><line x1="302.5" y1="140" x2="302.5" y2="280" stroke="#0f766e" stroke-dasharray="5 3"/>
<line x1="60" y1="280" x2="335.7" y2="231.4" stroke="#1d4ed8"/><line x1="335.7" y1="231.4" x2="335.7" y2="280" stroke="#1d4ed8" stroke-dasharray="5 3"/>
</g>
<g fill="#1f2937"><circle cx="60" cy="280" r="4.5"/></g>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="50" y="298" font-size="14" font-weight="700" text-anchor="end">A</text>
<g font-size="13" font-weight="700">
<text x="228" y="48" fill="#c2410c">C₁</text><text x="310" y="136" fill="#0f766e">C₂</text><text x="343" y="228" fill="#1d4ed8">C₃</text>
<text x="220.6" y="300" text-anchor="middle" fill="#c2410c">B₁</text><text x="298" y="300" text-anchor="middle" fill="#0f766e">B₂</text><text x="340" y="300" text-anchor="middle" fill="#1d4ed8">B₃</text>
</g>
<text x="120" y="128" font-size="12" fill="#6b7280" text-anchor="end">AC same</text>
<text x="120" y="144" font-size="12" fill="#6b7280" text-anchor="end">in all three</text>
<g font-size="13">
<text x="382" y="70" font-weight="700">As ∠A shrinks to 0°:</text>
<text x="382" y="92">BC shrinks to 0</text>
<text x="382" y="112">AB grows until AB = AC</text>
<text x="382" y="134" fill="#1d4ed8">sin A = BC/AC → 0</text>
<text x="382" y="154" fill="#1d4ed8">cos A = AB/AC → 1</text>
<text x="382" y="182" font-weight="700">So sin 0° = 0, cos 0° = 1</text>
<text x="382" y="216" font-weight="700">As ∠A grows to 90°:</text>
<text x="382" y="238" fill="#c2410c">AB → 0 and BC → AC</text>
<text x="382" y="262" font-weight="700">So sin 90° = 1, cos 90° = 0</text>
</g>
</g>
</svg>
"""),
],
"formulas": [
("sine, cosine, tangent", "sin A = opp/hyp, cos A = adj/hyp, tan A = opp/adj", "BC = 4, AB = 3, AC = 5: sin A = 4/5, cos A = 3/5, tan A = 4/3"),
("Reciprocal ratios", "cosec A = 1/sin A, sec A = 1/cos A, cot A = 1/tan A", "sin A = 4/5 ⇒ cosec A = 5/4"),
("Quotient relations", "tan A = sin A/cos A, cot A = cos A/sin A", "tan 60° = (√3/2)/(1/2) = √3"),
("Range for acute A", "0 < sin A, cos A < 1; sec A, cosec A > 1", "cos A = 4/3 is impossible"),
("45°", "sin = cos = 1/√2, tan = 1", "2 sin 45° cos 45° = 1"),
("30°", "sin = 1/2, cos = √3/2, tan = 1/√3", "tan 30° = AB/BC with AB = 5 ⇒ BC = 5√3"),
("60°", "sin = √3/2, cos = 1/2, tan = √3", "cos²30° − sin²60° = 0"),
("0° and 90°", "sin 0° = 0, cos 0° = 1; sin 90° = 1, cos 90° = 0", "tan 90°, sec 90°, cot 0°, cosec 0° not defined"),
("Identity 1", "sin²A + cos²A = 1", "sin A = 3/5 ⇒ cos A = 4/5"),
("Identity 2", "1 + tan²A = sec²A (A ≠ 90°)", "tan A = 1/√3 ⇒ sec A = 2/√3"),
("Identity 3", "1 + cot²A = cosec²A (A ≠ 0°)", "cot A = 8/15 ⇒ cosec A = 17/15"),
("Difference-of-squares forms", "(sec A − tan A)(sec A + tan A) = 1; (cosec A − cot A)(cosec A + cot A) = 1", "sec A + tan A = 2 ⇒ sec A − tan A = 1/2"),
],
"worked": [
("Find the value of 9 sec²A − 9 tan²A. (1 mark)", """
<p class="ans">9 sec²A − 9 tan²A = 9(sec²A − tan²A) = 9 × 1 = <b>9</b>.</p>
"""),
("If 15 cot A = 8, find sin A and sec A. (2 marks)", """
<ol>
<li>cot A = 8/15 = adjacent/opposite. Take AB = 8k (adjacent) and BC = 15k (opposite) in △ABC right-angled at B.</li>
<li>AC = √(64k² + 225k²) = √(289k²) = 17k.</li>
<li>sin A = BC/AC = 15k/17k = 15/17; sec A = AC/AB = 17k/8k = 17/8.</li>
</ol>
<p class="ans"><b>sin A = 15/17, sec A = 17/8</b>.</p>
"""),
("Evaluate: (5 cos²60° + 4 sec²30° − tan²45°) / (sin²30° + cos²30°). (2 marks)", """
<ol>
<li>cos 60° = 1/2 ⇒ 5 cos²60° = 5/4. sec 30° = 2/√3 ⇒ 4 sec²30° = 4 × 4/3 = 16/3. tan²45° = 1.</li>
<li>Numerator = 5/4 + 16/3 − 1 = (15 + 64 − 12)/12 = 67/12.</li>
<li>Denominator = sin²30° + cos²30° = 1/4 + 3/4 = 1.</li>
</ol>
<p class="ans">Value = <b>67/12</b>.</p>
"""),
("If sin(A − B) = 1/2 and cos(A + B) = 1/2, 0° < A + B ≤ 90°, A > B, find A and B. (2 marks)", """
<ol>
<li>sin(A − B) = 1/2 = sin 30° ⇒ A − B = 30° … (1)</li>
<li>cos(A + B) = 1/2 = cos 60° ⇒ A + B = 60° … (2)</li>
<li>Adding: 2A = 90° ⇒ A = 45°; then B = 60° − 45° = 15°.</li>
</ol>
<p class="ans"><b>A = 45°, B = 15°</b>.</p>
"""),
("In △PQR, right-angled at Q, PR + QR = 25 cm and PQ = 5 cm. Find sin P, cos P and tan P. (3 marks)", """
<ol>
<li>Let QR = x cm. Then PR = (25 − x) cm.</li>
<li>By Pythagoras, PR² = PQ² + QR²: (25 − x)² = 25 + x² ⇒ 625 − 50x + x² = 25 + x² ⇒ 50x = 600 ⇒ x = 12.</li>
<li>So QR = 12 cm, PR = 13 cm. For ∠P the opposite side is QR and the adjacent side is PQ.</li>
<li>sin P = QR/PR = 12/13; cos P = PQ/PR = 5/13; tan P = QR/PQ = 12/5.</li>
</ol>
<p class="ans"><b>sin P = 12/13, cos P = 5/13, tan P = 12/5</b>. (Check: (12/13)² + (5/13)² = 169/169 = 1.)</p>
"""),
("Prove that (1 + sec A)/sec A = sin²A/(1 − cos A). (3 marks)", """
<ol>
<li>LHS = (1 + 1/cos A) ÷ (1/cos A) = ((cos A + 1)/cos A) × cos A = 1 + cos A.</li>
<li>RHS = sin²A/(1 − cos A) = (1 − cos²A)/(1 − cos A) = (1 − cos A)(1 + cos A)/(1 − cos A) = 1 + cos A.</li>
</ol>
<p class="ans">LHS = RHS = 1 + cos A. <b>Hence proved.</b></p>
"""),
("Prove that (sin θ − cos θ + 1)/(sin θ + cos θ − 1) = 1/(sec θ − tan θ), using sec²θ = 1 + tan²θ. (3 marks)", """
<ol>
<li>Divide numerator and denominator of the LHS by cos θ: LHS = (tan θ − 1 + sec θ)/(tan θ + 1 − sec θ).</li>
<li>Write the numerator as (tan θ + sec θ) − 1 and replace this 1 by sec²θ − tan²θ = (sec θ − tan θ)(sec θ + tan θ).</li>
<li>Numerator = (sec θ + tan θ) − (sec θ + tan θ)(sec θ − tan θ) = (sec θ + tan θ)[1 − sec θ + tan θ].</li>
<li>The bracket [1 − sec θ + tan θ] is exactly the denominator (tan θ + 1 − sec θ), so it cancels: LHS = sec θ + tan θ.</li>
<li>Since (sec θ + tan θ)(sec θ − tan θ) = 1, sec θ + tan θ = 1/(sec θ − tan θ).</li>
</ol>
<p class="ans">LHS = 1/(sec θ − tan θ) = RHS. <b>Hence proved.</b></p>
"""),
("(a) Prove that tan θ/(1 − cot θ) + cot θ/(1 − tan θ) = 1 + sec θ cosec θ. (b) If sin θ + cos θ = √2 cos θ (θ ≠ 90°), show that cos θ − sin θ = √2 sin θ. (5 marks)", """
<p><b>(a)</b> Change to sin and cos.</p>
<ol>
<li>tan θ/(1 − cot θ) = (sin θ/cos θ) ÷ ((sin θ − cos θ)/sin θ) = sin²θ/[cos θ(sin θ − cos θ)].</li>
<li>cot θ/(1 − tan θ) = (cos θ/sin θ) ÷ ((cos θ − sin θ)/cos θ) = cos²θ/[sin θ(cos θ − sin θ)] = −cos²θ/[sin θ(sin θ − cos θ)].</li>
<li>LHS = [sin³θ − cos³θ]/[sin θ cos θ (sin θ − cos θ)].</li>
<li>Using a³ − b³ = (a − b)(a² + ab + b²): sin³θ − cos³θ = (sin θ − cos θ)(sin²θ + sin θ cos θ + cos²θ) = (sin θ − cos θ)(1 + sin θ cos θ).</li>
<li>LHS = (1 + sin θ cos θ)/(sin θ cos θ) = 1/(sin θ cos θ) + 1 = sec θ cosec θ + 1 = RHS.</li>
</ol>
<p><b>(b)</b></p>
<ol>
<li>sin θ + cos θ = √2 cos θ ⇒ sin θ = (√2 − 1) cos θ.</li>
<li>So cos θ = sin θ/(√2 − 1) = sin θ (√2 + 1)/[(√2 − 1)(√2 + 1)] = (√2 + 1) sin θ.</li>
<li>cos θ = √2 sin θ + sin θ ⇒ cos θ − sin θ = √2 sin θ.</li>
</ol>
<p class="ans">Both results are <b>proved</b>.</p>
"""),
],
"mistakes": [
("Naming sides without fixing the angle", "Writing sin C = BC/AC in △ABC right-angled at B.", "For ∠C the opposite side is AB: sin C = AB/AC."),
("Treating sin A as sin × A", "sin 2A/2 = sin A, or sin A/A = sin.", "sin A is one symbol; it cannot be split or cancelled."),
("Adding angles inside a ratio", "sin(30° + 60°) = sin 30° + sin 60°.", "sin(30° + 60°) = sin 90° = 1, not 1/2 + √3/2."),
("Mixing up the 30° and 60° values", "sin 30° = √3/2, cos 60° = √3/2.", "sin 30° = cos 60° = 1/2; sin 60° = cos 30° = √3/2."),
("Calling undefined values 0 or ∞", "tan 90° = 0, or writing tan 90° = ∞ as a value.", "tan 90°, sec 90°, cot 0°, cosec 0° are not defined."),
("Proving an identity by working on both sides as an equation", "Cross-multiplying LHS and RHS and ending with 1 = 1.", "Start from one side and transform it step by step into the other side."),
("Accepting an impossible value", "Taking sec A = 12/13 or sin A = 5/3 and continuing.", "sin A, cos A ≤ 1 and sec A, cosec A ≥ 1 — such values cannot occur."),
],
"revision": [
"In △ABC right-angled at B: for ∠A, BC is opposite, AB adjacent, AC hypotenuse.",
"sin = opp/hyp, cos = adj/hyp, tan = opp/adj.",
"cosec = 1/sin, sec = 1/cos, cot = 1/tan.",
"tan A = sin A/cos A; cot A = cos A/sin A.",
"Ratios depend only on the angle — proved by similar triangles (AA).",
"Given one ratio, take sides as k-multiples, find the third side by Pythagoras.",
"sin and cos of an acute angle lie between 0 and 1; sec and cosec are greater than 1.",
"sin: 0, 1/2, 1/√2, √3/2, 1 for 0°, 30°, 45°, 60°, 90°; cos is the reverse.",
"tan: 0, 1/√3, 1, √3, not defined for 0°, 30°, 45°, 60°, 90°.",
"Not defined: tan 90°, sec 90°, cot 0°, cosec 0°.",
"As A goes from 0° to 90°, sin A increases (0 → 1) and cos A decreases (1 → 0).",
"sin²A + cos²A = 1 (0° ≤ A ≤ 90°).",
"1 + tan²A = sec²A (A ≠ 90°); 1 + cot²A = cosec²A (A ≠ 0°).",
"(sec A − tan A)(sec A + tan A) = 1 — key trick for harder proofs.",
"sin(A + B) ≠ sin A + sin B.",
"Complementary-angle results like sin(90° − A) = cos A are deleted from the 2026–27 syllabus.",
],
"practice": [
("cbse-class-10-maths-standard-mock-tests.html", "Class 10 Mathematics Standard mock tests"),
("cbse-class-10-maths-basic-mock-tests.html", "Class 10 Mathematics Basic mock tests"),
("virtual-labs/mathematics/11-trigonometric-ratio-explorer.html", "Virtual lab: trigonometric ratio explorer"),
("formula-board/", "Formula Board revision cards"),
],
}
