"""Class 10 Mathematics — Chapter 9: Some Applications of Trigonometry (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "some-applications-of-trigonometry",
"class": "10", "subject": "Mathematics", "subject_slug": "maths", "number": 9,
"title": "Some Applications of Trigonometry",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit V · Trigonometry",
"description": "CBSE Class 10 Maths Chapter 9 notes on heights and distances: line of sight, angle of elevation, angle of depression, choosing the right ratio, and problems with one or two right triangles — with scale diagrams, solved board questions and common mistakes.",
"glance": """
<p>This chapter puts Chapter 8 to work: it finds heights and distances that cannot be measured directly, such as a tower, the width of a river or the gap between two ships. You draw a right triangle, mark the angle of elevation or depression, and use sin, cos or tan. The syllabus allows only <b>30°, 45° and 60°</b> and <b>at most two right triangles</b> in a problem. The chapter is common to Mathematics Standard and Basic, and Chapters 8 and 9 together form the 12-mark Trigonometry unit.</p>
<ul>
  <li>One-triangle questions: tower, ladder, kite string, broken tree, Sun’s altitude from a shadow.</li>
  <li>One object seen at two angles as the observer (or the Sun, or a car) moves.</li>
  <li>Two angles of depression from the top of a tower, lighthouse or building.</li>
  <li>A flagstaff or statue standing on top of a building or pedestal.</li>
  <li>The labelled figure, which the working must match.</li>
</ul>
""",
"concepts": [
("Line of sight, angle of elevation and angle of depression", """
<p>Every problem in this chapter starts from three definitions (Fig. 1).</p>
<ul>
  <li><b>Line of sight</b>: the line drawn from the eye of an observer to the point on the object being viewed.</li>
  <li><b>Angle of elevation</b>: the angle between the line of sight and the horizontal when the point viewed is <b>above</b> the horizontal level — we raise our head to look at it.</li>
  <li><b>Angle of depression</b>: the angle between the line of sight and the horizontal when the point viewed is <b>below</b> the horizontal level — we lower our head to look at it.</li>
</ul>
<p>Both angles are measured <b>from the horizontal</b>, never from the vertical tower or wall.</p>
<p>The angle of depression lies outside the triangle we want to solve, so we move it inside. In Fig. 1, AX is horizontal and so is CB, so AX ∥ CB with the line of sight AC as transversal. Alternate angles are equal:</p>
<p class="eq">angle of depression of C from A (∠XAC) = angle of elevation of A from C (∠ACB)</p>
<p>Write this reason in your answer whenever a question gives an angle of depression.</p>
"""),
("Choosing the ratio", """
<p>To solve a right triangle you need one side and one acute angle. Mark the angle, name the side you know and the side you want relative to that angle, and pick the ratio containing exactly those two.</p>
<table>
<tr><th>Sides involved</th><th>Use</th><th>Typical question</th></tr>
<tr><td>Opposite and adjacent</td><td>tan θ</td><td>height of a tower from its distance; length of a shadow</td></tr>
<tr><td>Opposite and hypotenuse</td><td>sin θ</td><td>ladder, kite string, rope, slide with the height known</td></tr>
<tr><td>Adjacent and hypotenuse</td><td>cos θ</td><td>ladder or wire with the distance of its foot known</td></tr>
</table>
<p>The values needed are few:</p>
<p class="eq">tan 30° = 1/√3&nbsp;&nbsp;&nbsp;&nbsp; tan 45° = 1&nbsp;&nbsp;&nbsp;&nbsp; tan 60° = √3</p>
<p class="eq">sin 30° = cos 60° = 1/2&nbsp;&nbsp;&nbsp;&nbsp; sin 60° = cos 30° = √3/2&nbsp;&nbsp;&nbsp;&nbsp; sin 45° = cos 45° = 1/√2</p>
"""),
("The method, step by step", """
<ol>
  <li><b>Draw a neat figure.</b> Show vertical objects as vertical lines, the ground as a horizontal line, and mark the right angles.</li>
  <li><b>Say what each letter stands for</b>: “Let AB be the tower and C the point on the ground.”</li>
  <li><b>Mark the given lengths and angles</b>, moving an angle of depression inside the triangle by alternate angles.</li>
  <li><b>Use a letter for each unknown length</b>, such as h for height and x for distance.</li>
  <li><b>Write one trigonometric equation for each right triangle</b>, naming the triangle.</li>
  <li><b>Solve</b>, rationalise the denominator, and substitute √3 = 1.73 only at the end, and only if the question gives the value.</li>
  <li><b>Answer the question in words with the unit.</b></li>
</ol>
"""),
("Problems with one right triangle", """
<p><b>Tower.</b> From a point 15 m from the foot of a tower, the angle of elevation of its top is 60°. With AB the tower and C the point, tan 60° = AB/BC = AB/15, so AB = <b>15√3 m</b>.</p>
<p><b>Ladder.</b> An electrician must reach a point 1.3 m below the top of a 5 m pole, using a ladder inclined at 60° to the horizontal. The height to be reached is 5 − 1.3 = 3.7 m — <b>not</b> 5 m. The ladder is the hypotenuse:</p>
<p class="eq">sin 60° = 3.7/ladder ⇒ ladder = 3.7 × 2/√3 ≈ 4.28 m</p>
<p>The distance of its foot from the pole comes from cot 60° = distance/3.7, giving 3.7/√3 ≈ 2.14 m (taking √3 = 1.73).</p>
<p><b>Kite, rope and slide.</b> A kite string, a tight rope or a slide is always the <b>hypotenuse</b>, so use sin θ with its height. For a kite 60 m above the ground on a string at 60°: string = 60 ÷ sin 60° = 120/√3 = 40√3 m, assuming there is no slack in the string.</p>
<p><b>Broken tree.</b> When a tree breaks and its top touches the ground, the broken part becomes the hypotenuse and the standing part is the vertical side. The original height is the <b>sum</b> of the two.</p>
"""),
("When the observer’s height is given", """
<p>The line of sight starts at the <b>eye</b>, not at the feet. So if the observer’s height is given, draw the horizontal at eye level and add the observer’s height at the end (Fig. 2).</p>
<p>An observer 1.5 m tall stands 28.5 m from a chimney and sees its top at 45°. In the right triangle ADE, AE = DE tan 45° = 28.5 m. The chimney is AB = AE + EB = 28.5 + 1.5 = <b>30 m</b>.</p>
<p>If a question gives the height of the object and of the observer, <b>subtract</b> first: for a 30 m building seen by a 1.5 m tall boy, the vertical side of the triangle is 28.5 m. If no height is mentioned, treat the observer as a point on the ground.</p>
"""),
("Two triangles: one point, two heights", """
<p>A flagstaff on a building, or a statue on a pedestal, gives two right triangles with the <b>same base</b> (Fig. 3a). From P on the ground, the top of a 10 m building is at 30° and the top of the flagstaff on it is at 45°.</p>
<ul>
  <li>In △PAB: tan 30° = 10/PA ⇒ PA = 10√3 ≈ 17.32 m.</li>
  <li>In △PAD: tan 45° = AD/PA ⇒ AD = PA = 10√3 m.</li>
  <li>Flagstaff BD = AD − AB = 10√3 − 10 = <b>10(√3 − 1) ≈ 7.32 m</b> (√3 = 1.732).</li>
</ul>
<p>Find the common side first; then subtract to get the part on top.</p>
"""),
("Two triangles: one height, two distances", """
<p><b>Both points on the same side.</b> The shadow of a tower on level ground is 40 m longer when the Sun’s altitude is 30° than when it is 60° (Fig. 4). The <b>Sun’s altitude</b> is simply its angle of elevation, and a lower Sun gives a longer shadow. Let AB = h and BC = x, so BD = x + 40.</p>
<ul>
  <li>In △ABC: tan 60° = h/x ⇒ h = x√3.</li>
  <li>In △ABD: tan 30° = h/(x + 40) ⇒ h√3 = x + 40.</li>
  <li>Substituting: x√3 × √3 = x + 40 ⇒ 3x = x + 40 ⇒ x = 20, so h = <b>20√3 m</b>.</li>
</ul>
<p>The same figure solves a boy walking towards a building, a point moved back from a canal bank, and a car driving towards a tower. With uniform speed, <b>time is proportional to distance</b>, so the height is not needed to find the remaining time.</p>
<p><b>Points on opposite sides.</b> From a point on a bridge 3 m above the banks of a river, the banks on opposite sides have angles of depression 30° and 45° (Fig. 3b). Here the distances are <b>added</b>: AD = 3 ÷ tan 30° = 3√3 m and DB = 3 ÷ tan 45° = 3 m, so the width is <b>3(√3 + 1) m</b>.</p>
<p>So read the words “same side” and “opposite sides” carefully: same side means subtract, opposite sides means add.</p>
"""),
("Two triangles: two buildings", """
<p>When one building is seen from the top of another, draw a <b>horizontal through the top of the shorter one</b>. It cuts the taller building into two parts: one equal to the shorter building, and the other the vertical side of a right triangle.</p>
<p>In Fig. 5, the angles of depression of the top and bottom of an 8 m tall building from the top P of a multi-storeyed building are 30° and 45°. By alternate angles ∠PBD = 30° and ∠PAC = 45°.</p>
<ul>
  <li>In △PBD: tan 30° = PD/BD ⇒ BD = PD√3.</li>
  <li>In △PAC: tan 45° = PC/AC ⇒ PC = AC. But AC = BD and PC = PD + 8, so PD + 8 = PD√3.</li>
  <li>PD = 8/(√3 − 1) = 8(√3 + 1)/2 = 4(√3 + 1) m.</li>
  <li>PC = 4(√3 + 1) + 8 = <b>4(3 + √3) m</b>, and the distance between the buildings is the same, 4(3 + √3) m.</li>
</ul>
<p>The rationalising step used here appears in many answers:</p>
<p class="eq">1/(√3 − 1) = (√3 + 1)/[(√3 − 1)(√3 + 1)] = (√3 + 1)/2</p>
"""),
("Checking your answer", """
<ul>
  <li>At 45° the height equals the distance; at 60° the height is greater than the distance; at 30° it is less. If your answer disagrees, the ratio is upside down.</li>
  <li>Moving <b>towards</b> an object increases the angle of elevation; moving away decreases it.</li>
  <li>The hypotenuse (ladder, string, line of sight) must be the longest side of its triangle.</li>
</ul>
"""),
],
"diagrams": [
("angles", "Angle of elevation and angle of depression. The horizontal AX is parallel to the ground CB, so the two angles are equal.", """
<svg viewBox="0 0 520 330" role="img" aria-labelledby="t-ang" xmlns="http://www.w3.org/2000/svg">
<title id="t-ang">Tower AB and ground point C: the angle of depression from A equals the angle of elevation from C</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<rect x="440" y="70" width="16" height="200" fill="#dbe7fb" stroke="none"/>
<rect x="40" y="270" width="450" height="6" fill="#e5e7eb"/><line x1="40" y1="270" x2="490" y2="270" stroke="#1f2937" stroke-width="2.2"/>
<line x1="440" y1="70" x2="440" y2="270" stroke="#1f2937" stroke-width="2.2"/>
<line x1="440" y1="70" x2="70" y2="70" stroke="#6b7280" stroke-width="1.6" stroke-dasharray="6 4"/>
<line x1="440" y1="70" x2="93.6" y2="270" stroke="#1d4ed8" stroke-width="2.6"/>
<path d="M427 270 L427 257 L440 257" fill="none" stroke="#1f2937" stroke-width="1.4"/>
<path d="M155.6 270 A62 62 0 0 0 147.3 239" fill="none" stroke="#92400e" stroke-width="1.8"/>
<path d="M378 70 A62 62 0 0 0 386.3 101" fill="none" stroke="#92400e" stroke-width="1.8"/>
<circle cx="440" cy="70" r="4"/>
<circle cx="93.6" cy="270" r="4"/>
<text x="448" y="62" font-size="14" font-weight="700">A</text>
<text x="448" y="294" font-size="14" font-weight="700">B</text>
<text x="84" y="294" font-size="14" font-weight="700" text-anchor="middle">C</text>
<text x="62" y="75" font-size="14" font-weight="700" text-anchor="end">X</text>
<text x="166" y="256" font-size="14" font-weight="700" fill="#92400e">θ</text>
<text x="364" y="91" font-size="14" font-weight="700" text-anchor="end" fill="#92400e">θ</text>
<text x="205" y="58" font-size="13" font-weight="600" text-anchor="middle" fill="#4b5563">horizontal through A</text>
<text x="292" y="254" font-size="13" font-weight="700" text-anchor="middle" fill="#92400e">angle of elevation</text>
<text x="268" y="92" font-size="13" font-weight="700" text-anchor="middle" fill="#92400e">angle of depression</text>
<text x="232" y="164" font-size="14" font-weight="700" text-anchor="end" fill="#1d4ed8">line of sight</text>
<text x="464" y="166" font-size="13" font-weight="600">tower</text>
<text x="260" y="294" font-size="13" font-weight="600" text-anchor="middle" fill="#4b5563">horizontal ground</text>
<text x="260" y="320" font-size="13.5" font-weight="700" text-anchor="middle" fill="#0f766e">AX ∥ CB, so ∠XAC = ∠ACB (alternate angles)</text>
</g>
</svg>
"""),
("observer", "Observer’s height: the triangle starts at eye level D, and the observer’s height is added at the end. (Observer drawn larger than scale.)", """
<svg viewBox="0 0 480 330" role="img" aria-labelledby="t-obs" xmlns="http://www.w3.org/2000/svg">
<title id="t-obs">Observer CD looking at the top A of chimney AB, with the horizontal DE drawn at eye level</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<rect x="310" y="35" width="16" height="245" fill="#dbe7fb" stroke="none"/>
<rect x="70" y="280" width="330" height="6" fill="#e5e7eb"/><line x1="70" y1="280" x2="400" y2="280" stroke="#1f2937" stroke-width="2.2"/>
<line x1="310" y1="35" x2="310" y2="280" stroke="#1f2937" stroke-width="2.2"/>
<line x1="110" y1="235" x2="310" y2="235" stroke="#0f766e" stroke-width="2.2" stroke-dasharray="6 4"/>
<line x1="110" y1="235" x2="310" y2="35" stroke="#1d4ed8" stroke-width="2.6"/>
<line x1="110" y1="235" x2="110" y2="280" stroke="#c2410c" stroke-width="3.4"/>
<path d="M297 235 L297 222 L310 222" fill="none" stroke="#1f2937" stroke-width="1.4"/>
<path d="M152 235 A42 42 0 0 0 139.7 205.3" fill="none" stroke="#92400e" stroke-width="1.8"/>
<circle cx="110" cy="235" r="5" fill="#c2410c"/>
<text x="333" y="40" font-size="14" font-weight="700">A</text>
<text x="333" y="240" font-size="14" font-weight="700">E</text>
<text x="333" y="298" font-size="14" font-weight="700">B</text>
<text x="98" y="234" font-size="14" font-weight="700" text-anchor="end">D</text>
<text x="98" y="298" font-size="14" font-weight="700" text-anchor="end">C</text>
<text x="160" y="222" font-size="14" font-weight="700" fill="#92400e">45°</text>
<text x="194" y="130" font-size="14" font-weight="700" text-anchor="end" fill="#1d4ed8">line of sight</text>
<text x="98" y="262" font-size="13" font-weight="700" text-anchor="end" fill="#c2410c">1.5 m</text>
<text x="210" y="254" font-size="13" font-weight="700" text-anchor="middle" fill="#0f766e">DE = CB = 28.5 m</text>
<text x="333" y="140" font-size="13" font-weight="700" fill="#1d4ed8">AE = DE tan 45°</text>
<text x="333" y="158" font-size="13" font-weight="700" fill="#1d4ed8">= 28.5 m</text>
<text x="333" y="264" font-size="13" font-weight="700" fill="#c2410c">EB = 1.5 m</text>
<text x="240" y="320" font-size="13.5" font-weight="700" text-anchor="middle">Height AB = AE + EB = 28.5 + 1.5 = 30 m</text>
</g>
</svg>
"""),
("two-triangles", "(a) A flagstaff on a building: the two triangles share the base PA. (b) River banks seen from a bridge: the two triangles share the height PD.", """
<svg viewBox="0 0 520 560" role="img" aria-labelledby="t-two" xmlns="http://www.w3.org/2000/svg">
<title id="t-two">Top: building AB with flagstaff BD seen from P at 30 and 45 degrees. Bottom: point P on a bridge above a river with banks A and B at depressions 30 and 45 degrees</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="260" y="24" font-size="13.5" font-weight="700" text-anchor="middle">(a) Same point, two heights</text>
<rect x="312.5" y="160" width="60" height="140" fill="#dbe7fb"/>
<rect x="40" y="300" width="440" height="6" fill="#e5e7eb"/><line x1="40" y1="300" x2="480" y2="300" stroke="#1f2937" stroke-width="2.2"/>
<line x1="312.5" y1="300" x2="312.5" y2="160" stroke="#1f2937" stroke-width="2.2"/>
<line x1="312.5" y1="160" x2="312.5" y2="57.5" stroke="#c2410c" stroke-width="3.4"/>
<path d="M312.5 57.5 l34 9 l-34 9 Z" fill="#c2410c"/>
<line x1="70" y1="300" x2="312.5" y2="160" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="70" y1="300" x2="312.5" y2="57.5" stroke="#1d4ed8" stroke-width="2.4"/>
<path d="M122 300 A52 52 0 0 0 115 274" fill="none" stroke="#92400e" stroke-width="1.8"/>
<path d="M178 300 A108 108 0 0 0 146.4 223.6" fill="none" stroke="#92400e" stroke-width="1.8"/>
<path d="M299.5 300 L299.5 287 L312.5 287" fill="none" stroke="#1f2937" stroke-width="1.4"/>
<text x="60" y="318" font-size="14" font-weight="700" text-anchor="end">P</text>
<text x="312.5" y="324" font-size="14" font-weight="700" text-anchor="middle">A</text>
<text x="321.5" y="155" font-size="14" font-weight="700">B</text>
<text x="304.5" y="55.5" font-size="14" font-weight="700" text-anchor="end">D</text>
<text x="128" y="292" font-size="13" font-weight="700" fill="#92400e">30°</text>
<text x="189" y="213" font-size="13" font-weight="700" text-anchor="middle" fill="#92400e">45°</text>
<text x="321.5" y="235" font-size="14" font-weight="700">10 m</text>
<text x="324.5" y="105" font-size="14" font-weight="700" fill="#c2410c">flagstaff = ?</text>
<text x="190" y="324" font-size="14" font-weight="700" text-anchor="middle" fill="#0f766e">PA = ?</text>
<text x="260" y="364" font-size="13.5" font-weight="700" text-anchor="middle">(b) One height, two opposite sides</text>
<rect x="100" y="500" width="245.9" height="14" fill="#bfdbfe"/>
<line x1="60" y1="500" x2="440" y2="500" stroke="#1f2937" stroke-width="2.2"/>
<line x1="70" y1="410" x2="385.9" y2="410" stroke="#6b7280" stroke-width="1.6" stroke-dasharray="6 4"/>
<line x1="255.9" y1="410" x2="255.9" y2="500" stroke="#1f2937" stroke-width="2.2"/>
<line x1="255.9" y1="410" x2="100" y2="500" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="255.9" y1="410" x2="345.9" y2="500" stroke="#1d4ed8" stroke-width="2.4"/>
<path d="M268.9 500 L268.9 487 L255.9 487" fill="none" stroke="#1f2937" stroke-width="1.4"/>
<path d="M144 500 A44 44 0 0 0 138.1 478" fill="none" stroke="#92400e" stroke-width="1.8"/>
<path d="M315.9 500 A30 30 0 0 1 324.7 478.8" fill="none" stroke="#92400e" stroke-width="1.8"/>
<path d="M211.9 410 A44 44 0 0 0 217.8 432" fill="none" stroke="#92400e" stroke-width="1.8"/>
<path d="M285.9 410 A30 30 0 0 1 277.1 431.2" fill="none" stroke="#92400e" stroke-width="1.8"/>
<text x="255.9" y="401" font-size="14" font-weight="700" text-anchor="middle">P</text>
<text x="100" y="532" font-size="14" font-weight="700" text-anchor="middle">A</text>
<text x="255.9" y="532" font-size="14" font-weight="700" text-anchor="middle">D</text>
<text x="345.9" y="532" font-size="14" font-weight="700" text-anchor="middle">B</text>
<text x="150" y="492" font-size="13" font-weight="700" fill="#92400e">30°</text>
<text x="310.9" y="491" font-size="13" font-weight="700" text-anchor="end" fill="#92400e">45°</text>
<text x="206.9" y="426" font-size="13" font-weight="700" text-anchor="end" fill="#92400e">30°</text>
<text x="290.9" y="430" font-size="13" font-weight="700" fill="#92400e">45°</text>
<text x="248.9" y="472" font-size="13" font-weight="700" text-anchor="end">3 m</text>
<text x="393.9" y="415" font-size="13" font-weight="600" fill="#4b5563">bridge level</text>
<text x="222.9" y="554" font-size="13.5" font-weight="700" text-anchor="middle" fill="#0f766e">width AB = AD + DB = 3√3 + 3 m</text>
</g>
</svg>
"""),
("shadow", "Same side: the shadow grows from BC to BD as the Sun’s altitude falls from 60° to 30°.", """
<svg viewBox="0 0 520 340" role="img" aria-labelledby="t-shd" xmlns="http://www.w3.org/2000/svg">
<title id="t-shd">Tower AB with shadow BC when the Sun is at 60 degrees and longer shadow BD when it is at 30 degrees</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<rect x="420" y="52.2" width="16" height="207.8" fill="#dbe7fb" stroke="none"/>
<rect x="35" y="260" width="445" height="6" fill="#e5e7eb"/><line x1="35" y1="260" x2="480" y2="260" stroke="#1f2937" stroke-width="2.2"/>
<line x1="420" y1="52.2" x2="420" y2="260" stroke="#1f2937" stroke-width="2.2"/>
<line x1="420" y1="52.2" x2="300" y2="260" stroke="#c2410c" stroke-width="2.4"/>
<line x1="420" y1="52.2" x2="60" y2="260" stroke="#1d4ed8" stroke-width="2.4"/>
<path d="M407 260 L407 247 L420 247" fill="none" stroke="#1f2937" stroke-width="1.4"/>
<path d="M330 260 A30 30 0 0 0 315 234" fill="none" stroke="#92400e" stroke-width="1.8"/>
<path d="M118 260 A58 58 0 0 0 110.2 231" fill="none" stroke="#92400e" stroke-width="1.8"/>
<text x="428" y="44.2" font-size="14" font-weight="700">A</text>
<text x="428" y="284" font-size="14" font-weight="700">B</text>
<text x="300" y="284" font-size="14" font-weight="700" text-anchor="middle">C</text>
<text x="60" y="284" font-size="14" font-weight="700" text-anchor="middle">D</text>
<text x="335" y="248" font-size="13" font-weight="700" fill="#92400e">60°</text>
<text x="124" y="250" font-size="13" font-weight="700" fill="#92400e">30°</text>
<text x="444" y="160" font-size="14" font-weight="700">h</text>
<line x1="62" y1="300" x2="298" y2="300" stroke="#0f766e" stroke-width="1.2"/><line x1="62" y1="294" x2="62" y2="306" stroke="#0f766e" stroke-width="1.2"/><line x1="298" y1="294" x2="298" y2="306" stroke="#0f766e" stroke-width="1.2"/>
<line x1="302" y1="300" x2="420" y2="300" stroke="#c2410c" stroke-width="1.2"/><line x1="302" y1="294" x2="302" y2="306" stroke="#c2410c" stroke-width="1.2"/><line x1="420" y1="294" x2="420" y2="306" stroke="#c2410c" stroke-width="1.2"/>
<text x="180" y="320" font-size="14" font-weight="700" text-anchor="middle" fill="#0f766e">40 m</text>
<text x="361" y="320" font-size="14" font-weight="700" text-anchor="middle" fill="#c2410c">x</text>
<text x="205" y="150" font-size="13" font-weight="700" text-anchor="end" fill="#1d4ed8">Sun at 30°</text>
<text x="340" y="170" font-size="13" font-weight="700" text-anchor="end" fill="#c2410c">Sun at 60°</text>
</g>
</svg>
"""),
("depression", "Two buildings: draw BD horizontal, then use alternate angles to bring both angles of depression inside the triangles.", """
<svg viewBox="0 0 480 360" role="img" aria-labelledby="t-dep" xmlns="http://www.w3.org/2000/svg">
<title id="t-dep">Taller building PC and 8 m building AB, with angles of depression 30 and 45 degrees from P</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<rect x="72.9" y="186.1" width="40" height="96" fill="#fde7c4"/><rect x="340" y="55" width="44" height="227.1" fill="#dbe7fb"/>
<rect x="45" y="282.1" width="375" height="6" fill="#e5e7eb"/><line x1="45" y1="282.1" x2="420" y2="282.1" stroke="#1f2937" stroke-width="2.2"/>
<line x1="340" y1="55" x2="340" y2="282.1" stroke="#1f2937" stroke-width="2.2"/>
<line x1="112.9" y1="282.1" x2="112.9" y2="186.1" stroke="#1f2937" stroke-width="2.2"/>
<line x1="340" y1="55" x2="90" y2="55" stroke="#6b7280" stroke-width="1.6" stroke-dasharray="6 4"/>
<line x1="340" y1="55" x2="112.9" y2="186.1" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="340" y1="55" x2="112.9" y2="282.1" stroke="#c2410c" stroke-width="2.4"/>
<line x1="112.9" y1="186.1" x2="340" y2="186.1" stroke="#0f766e" stroke-width="2.2" stroke-dasharray="6 4"/>
<path d="M327 186.1 L327 173.1 L340 173.1" fill="none" stroke="#1f2937" stroke-width="1.4"/>
<path d="M327 282.1 L327 269.1 L340 269.1" fill="none" stroke="#1f2937" stroke-width="1.4"/>
<path d="M280 55 A60 60 0 0 0 288 85" fill="none" stroke="#92400e" stroke-width="1.8"/>
<path d="M225 55 A115 115 0 0 0 258.7 136.3" fill="none" stroke="#92400e" stroke-width="1.8"/>
<path d="M156.9 186.1 A44 44 0 0 0 151 164.1" fill="none" stroke="#92400e" stroke-width="1.8"/>
<path d="M146.9 282.1 A34 34 0 0 0 136.9 258.1" fill="none" stroke="#92400e" stroke-width="1.8"/>
<text x="348" y="48" font-size="14" font-weight="700">P</text>
<text x="82" y="60" font-size="14" font-weight="700" text-anchor="end">Q</text>
<text x="392" y="191.1" font-size="14" font-weight="700">D</text>
<text x="340" y="306.1" font-size="14" font-weight="700" text-anchor="middle">C</text>
<text x="112.9" y="306.1" font-size="14" font-weight="700" text-anchor="middle">A</text>
<text x="106.9" y="178.1" font-size="14" font-weight="700" text-anchor="end">B</text>
<text x="258" y="81" font-size="13" font-weight="700" text-anchor="middle" fill="#92400e">30°</text>
<text x="221" y="151" font-size="13" font-weight="700" text-anchor="middle" fill="#92400e">45°</text>
<text x="161.9" y="180.1" font-size="13" font-weight="700" fill="#92400e">30°</text>
<text x="151.9" y="273.1" font-size="13" font-weight="700" fill="#92400e">45°</text>
<text x="92.9" y="238.1" font-size="14" font-weight="700" text-anchor="middle">8 m</text>
<text x="392" y="238.1" font-size="13" font-weight="700">DC = 8 m</text>
<text x="392" y="125" font-size="13" font-weight="700" fill="#1d4ed8">PD = ?</text>
<text x="226.4" y="306.1" font-size="13" font-weight="700" text-anchor="middle" fill="#0f766e">AC = BD = ?</text>
<text x="240" y="342.1" font-size="13.5" font-weight="700" text-anchor="middle" fill="#92400e">∠QPB = ∠PBD = 30°,  ∠QPA = ∠PAC = 45°</text>
</g>
</svg>
"""),
],
"formulas": [
("Line of sight", "line from the observer’s eye to the point viewed", "AC in Fig. 1"),
("Angle of elevation", "horizontal up to the line of sight", "looking up at a tower top"),
("Angle of depression", "horizontal down to the line of sight", "lighthouse top to a ship"),
("Elevation = depression", "alternate angles between parallel horizontals", "∠XAC = ∠ACB"),
("Height from distance", "height = distance × tan θ", "15 m away, 60° ⇒ 15√3 m"),
("Distance from height", "distance = height ÷ tan θ", "height 30 m, 30° ⇒ 30√3 m"),
("Ladder, string, rope", "length = height ÷ sin θ", "height 60 m, 60° ⇒ 40√3 m"),
("With observer’s height", "object = distance × tan θ + eye height", "28.5 × 1 + 1.5 = 30 m"),
("Same side", "gap = h/tan α − h/tan β (α < β)", "h = 20√3; 30°, 60° ⇒ 40 m"),
("Opposite sides", "gap = h/tan α + h/tan β", "h = 3; 30°, 45° ⇒ 3√3 + 3 m"),
("Rationalising", "1/(√3 − 1) = (√3 + 1)/2", "8/(√3 − 1) = 4(√3 + 1)"),
],
"worked": [
("A vertical pole 6 m high casts a shadow 2√3 m long on level ground. Find the Sun’s altitude. (1 mark)", """
<ol>
<li>If θ is the Sun’s altitude, tan θ = height/shadow = 6/(2√3) = 3/√3 = √3.</li>
</ol>
<p class="ans">tan θ = tan 60°, so the Sun’s altitude is <b>60°</b>.</p>
"""),
("A ladder leaning against a vertical wall makes an angle of 60° with the ground. Its foot is 2.5 m from the wall. Find the length of the ladder and the height it reaches. (2 marks)", """
<ol>
<li>Let AC be the ladder, AB the height reached on the wall and BC = 2.5 m. ∠ACB = 60°, ∠B = 90°.</li>
<li>cos 60° = BC/AC ⇒ 1/2 = 2.5/AC ⇒ AC = 5 m.</li>
<li>tan 60° = AB/BC ⇒ AB = 2.5√3 m.</li>
</ol>
<p class="ans">Length of ladder = <b>5 m</b>; height reached = <b>2.5√3 m</b>. (Check: 5² = 25 and 2.5² + (2.5√3)² = 6.25 + 18.75 = 25.)</p>
"""),
("A tree breaks in a storm and the broken part bends so that its top touches the ground, making an angle of 30° with it. The distance from the foot of the tree to the point where the top touches the ground is 12 m. Find the original height of the tree. (Use √3 = 1.73) (3 marks)", """
<ol>
<li>Let the tree break at A, with AB the standing part and AC the broken part touching the ground at C. BC = 12 m, ∠ACB = 30°, ∠B = 90°.</li>
<li>tan 30° = AB/BC ⇒ AB = 12/√3 = 4√3 m.</li>
<li>cos 30° = BC/AC ⇒ AC = 12 × 2/√3 = 24/√3 = 8√3 m.</li>
<li>Original height = AB + AC = 4√3 + 8√3 = 12√3 m = 12 × 1.73 = 20.76 m.</li>
</ol>
<p class="ans">The tree was <b>12√3 m ≈ 20.76 m</b> tall.</p>
"""),
("A boy 1.5 m tall is standing at some distance from a building 31.5 m high. As he walks towards the building, the angle of elevation of its top from his eyes increases from 30° to 60°. Find the distance he walked. (3 marks)", """
<ol>
<li>Height of the top above his eye level = 31.5 − 1.5 = 30 m. Let x₁ and x₂ be his distances from the building at the start and at the end.</li>
<li>tan 30° = 30/x₁ ⇒ x₁ = 30√3 m.</li>
<li>tan 60° = 30/x₂ ⇒ x₂ = 30/√3 = 10√3 m.</li>
<li>Distance walked = x₁ − x₂ = 30√3 − 10√3 = 20√3 m.</li>
</ol>
<p class="ans">He walked <b>20√3 m</b> (≈ 34.6 m).</p>
"""),
("Two ships are on opposite sides of a lighthouse 60 m high, in line with its foot. From the top of the lighthouse the angles of depression of the ships are 30° and 45°. Find the distance between the ships. (Use √3 = 1.73) (3 marks)", """
<ol>
<li>Let AB = 60 m be the lighthouse (A the top), and C and D the ships on opposite sides of B. By alternate angles, ∠ACB = 30° and ∠ADB = 45°.</li>
<li>In △ABC: tan 30° = 60/BC ⇒ BC = 60√3 m.</li>
<li>In △ABD: tan 45° = 60/BD ⇒ BD = 60 m.</li>
<li>The ships are on opposite sides, so CD = BC + BD = 60√3 + 60 = 60(√3 + 1) = 60 × 2.73 = 163.8 m.</li>
</ol>
<p class="ans">Distance between the ships = <b>60(√3 + 1) m ≈ 163.8 m</b>.</p>
"""),
("Case study. A flagstaff stands on the roof of a school building 12 m high. From a point P on the level ground, the angle of elevation of the bottom of the flagstaff is 45° and that of its top is 60°. (i) Find the distance of P from the building. (ii) Find the length of the line of sight from P to the bottom of the flagstaff. (iii) Find the length of the flagstaff. (Use √3 = 1.73) (1 + 1 + 2 = 4 marks)", """
<p>Let AB = 12 m be the building, BD the flagstaff and PA the horizontal distance. Then ∠APB = 45° and ∠APD = 60°.</p>
<ol>
<li>(i) In △PAB: tan 45° = 12/PA ⇒ PA = <b>12 m</b>.</li>
<li>(ii) sin 45° = AB/PB ⇒ PB = 12 ÷ (1/√2) = <b>12√2 m</b>.</li>
<li>(iii) In △PAD: tan 60° = AD/PA ⇒ AD = 12√3 m.</li>
<li>BD = AD − AB = 12√3 − 12 = 12(√3 − 1) = 12 × 0.73 = 8.76 m.</li>
</ol>
<p class="ans">(i) 12 m; (ii) 12√2 m; (iii) the flagstaff is <b>12(√3 − 1) m ≈ 8.76 m</b> long.</p>
"""),
("From the top of a building 9 m high, the angle of elevation of the top of a cable tower is 60° and the angle of depression of its foot is 45°. Find the height of the tower and its distance from the building. (Use √3 = 1.73) (5 marks)", """
<ol>
<li>Let AB = 9 m be the building (A the top) and CD the tower (C the top). Draw AE ⊥ CD. Then AE = BD, ED = AB = 9 m, ∠CAE = 60° and ∠EAD = 45°.</li>
<li>AE ∥ BD, so ∠ADB = ∠EAD = 45° (alternate angles).</li>
<li>In right △ABD: tan 45° = AB/BD ⇒ 1 = 9/BD ⇒ BD = 9 m. So AE = 9 m.</li>
<li>In right △AEC: tan 60° = CE/AE ⇒ CE = 9√3 m.</li>
<li>Height CD = CE + ED = 9√3 + 9 = 9(√3 + 1) = 9 × 2.73 = 24.57 m.</li>
</ol>
<p class="ans">Height of the tower = <b>9(√3 + 1) m ≈ 24.57 m</b>; its distance from the building = <b>9 m</b>.</p>
"""),
("A man on the top of a vertical tower observes a car moving at uniform speed along a straight road towards the foot of the tower. The angle of depression of the car changes from 30° to 45° in 12 minutes. How much more time will the car take to reach the foot of the tower? (Use √3 = 1.73) (5 marks)", """
<ol>
<li>Let AB = h be the tower (A the top), D the first position of the car and C the second. By alternate angles, ∠ADB = 30° and ∠ACB = 45°.</li>
<li>In right △ABC: tan 45° = h/BC ⇒ BC = h.</li>
<li>In right △ABD: tan 30° = h/BD ⇒ BD = h√3.</li>
<li>Distance covered in 12 minutes: DC = BD − BC = h√3 − h = h(√3 − 1).</li>
<li>The speed is uniform, so time is proportional to distance: t/12 = BC/DC = h/[h(√3 − 1)] = 1/(√3 − 1).</li>
<li>t = 12/(√3 − 1) = 12(√3 + 1)/2 = 6(√3 + 1) = 6 × 2.73 = 16.38.</li>
</ol>
<p class="ans">The car needs <b>6(√3 + 1) ≈ 16.38 minutes</b> more. The height h cancels, so it is not needed.</p>
"""),
],
"mistakes": [
("Marking the angle of depression from the vertical", "Placing 30° between the tower and the line of sight.", "Draw the horizontal through the observer’s eye and mark 30° below it; then use alternate angles."),
("Ratio upside down", "tan 30° = distance/height.", "tan θ = opposite/adjacent = height/distance."),
("Forgetting the observer’s height", "Chimney = 28.5 tan 45° = 28.5 m.", "Add the eye height: 28.5 + 1.5 = 30 m."),
("Using tan when the hypotenuse is involved", "Kite string = 60 × tan 60°.", "The string is the hypotenuse: sin 60° = 60/string ⇒ string = 40√3 m."),
("Adding instead of subtracting", "Two points on the same side: distance = h√3 + h.", "Same side: h√3 − h. Add only when the points are on opposite sides."),
("Exchanging the two angles", "Marking 60° at the farther point and 30° at the nearer point.", "The nearer point always has the larger angle of elevation."),
("Incomplete answer", "Ending with “x = 20” when the height is asked, or leaving out the unit.", "Go back to the question: h = x√3 = 20√3 m, written as a sentence with the unit."),
],
"revision": [
"Line of sight: from the observer’s eye to the point viewed.",
"Angle of elevation: the object is above the horizontal; angle of depression: below it.",
"Both angles are measured from the horizontal, never from the vertical.",
"Angle of depression from the top = angle of elevation from the bottom (alternate angles).",
"Height and distance → tan; a ladder, string or rope is the hypotenuse → sin or cos.",
"tan 30° = 1/√3, tan 45° = 1, tan 60° = √3.",
"At 45°, height = distance.",
"Nearer point → larger angle of elevation.",
"Lower Sun → smaller altitude → longer shadow.",
"Observer’s height given: work at eye level, then add the height.",
"Same side → subtract distances; opposite sides → add distances.",
"Flagstaff on a building: find the common base, then subtract the heights.",
"Two buildings: draw a horizontal through the top of the shorter one.",
"Uniform speed: time is proportional to distance, and the height cancels.",
"1/(√3 − 1) = (√3 + 1)/2.",
"Only 30°, 45° and 60°, and at most two right triangles, are in the syllabus.",
],
"practice": [
("cbse-class-10-maths-standard-mock-tests.html", "Class 10 Mathematics Standard mock tests"),
("cbse-class-10-maths-basic-mock-tests.html", "Class 10 Mathematics Basic mock tests"),
("virtual-labs/mathematics/12-heights-distances-simulator.html", "Virtual lab: heights and distances with a clinometer"),
("formula-board/", "Formula Board revision cards"),
],
}
