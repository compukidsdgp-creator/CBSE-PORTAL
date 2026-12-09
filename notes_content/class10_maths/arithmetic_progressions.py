"""Class 10 Mathematics — Chapter 5: Arithmetic Progressions (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "arithmetic-progressions",
"class": "10", "subject": "Mathematics", "subject_slug": "maths", "number": 5,
"title": "Arithmetic Progressions",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-09",
"unit": "Unit II · Algebra",
"description": "CBSE Class 10 Maths Chapter 5 notes: what an arithmetic progression is, common difference, the nth term aₙ = a + (n − 1)d, nth term from the end, and the sum of the first n terms Sₙ = n/2[2a + (n − 1)d] — with diagrams, solved board questions and common mistakes.",
"glance": """
<p>An <b>arithmetic progression (AP)</b> is a list of numbers in which each term is obtained by adding the same fixed number — the <b>common difference d</b> — to the term before it. The chapter has only two formulas: the <b>nth term</b> aₙ = a + (n − 1)d, and the <b>sum of the first n terms</b> Sₙ = n/2[2a + (n − 1)d]. Almost every board question is about choosing the right one, forming an equation from the data, and solving it. The chapter is the same for Mathematics Standard and Basic and usually carries 5–8 marks, often as a case-based question.</p>
<ul>
  <li>Checking whether a list is an AP and finding a, d and the next terms.</li>
  <li>Finding a particular term, or deciding which term equals a given number.</li>
  <li>Finding an AP from two conditions (e.g. given the 3rd and 7th terms).</li>
  <li>Counting terms: “how many three-digit numbers are divisible by 7?”</li>
  <li>Sum problems — including “how many terms give a sum of …”, prizes, savings and penalties.</li>
</ul>
""",
"concepts": [
("Patterns that grow by a fixed amount", """
<p>Many everyday lists change by the same amount at every step. A salary of ₹8000 that rises by ₹500 each year gives 8000, 8500, 9000, 9500, …. The rungs of a ladder that get 2 cm shorter from bottom to top give lengths such as 45, 43, 41, …, 25 cm. A taxi that charges ₹30 for the first km and ₹12 for each further km costs 30, 42, 54, 66, … rupees for 1, 2, 3, 4, … km. In each list, <b>subtracting any term from the next one always gives the same answer</b>. Such a list is called an arithmetic progression.</p>
"""),
("Arithmetic progressions: definition and general form", """
<p>An <b>arithmetic progression</b> is a list of numbers in which each term, except the first, is obtained by adding a fixed number to the preceding term. The fixed number is the <b>common difference</b>, d. It can be positive, negative or zero.</p>
<p class="eq">a, a + d, a + 2d, a + 3d, …   (first term a, common difference d)</p>
<ul>
  <li>1, 2, 3, 4, … has d = 1; 100, 70, 40, 10, … has d = −30; 3, 3, 3, … has d = 0.</li>
  <li>√3, 2√3, 3√3, … has d = √3; 3/2, 1/2, −1/2, … has d = −1.</li>
</ul>
<p>To <b>find d</b>, take any term minus the term just before it: d = a₂ − a₁ = a₃ − a₂ = … = aₖ₊₁ − aₖ. To <b>test</b> whether a list is an AP, compute <b>every</b> such difference shown; the list is an AP only if all of them are equal. For example, 1, 1, 2, 2, 3, 3, … is not an AP (differences 0, 1, 0, 1, …), and neither are 1, 4, 9, 16, … (differences 3, 5, 7) or 1, −1, 1, −1, ….</p>
<p>An AP may be <b>finite</b> (it has a last term, like the ladder lengths) or <b>infinite</b> (it goes on forever, like 1, 2, 3, …). An AP is completely fixed once a and d are known. Fig. 1 shows an AP as a staircase: each bar is taller than the last by the same step d.</p>
<p>Two useful facts follow. Three numbers a, b, c are in AP exactly when b − a = c − b, i.e. <b>2b = a + c</b> (the middle one is the average of the other two). And when three unknown terms of an AP are needed, it is convenient to take them as <b>a − d, a, a + d</b>, because their sum is simply 3a.</p>
"""),
("The nth term of an AP", """
<p>Starting from a, we add d once to reach the 2nd term, twice to reach the 3rd, and so on. To reach the nth term we add d exactly (n − 1) times:</p>
<p class="eq">aₙ = a + (n − 1)d</p>
<p>aₙ is called the <b>general term</b>. If the AP has m terms, its last term is l = a + (m − 1)d.</p>
<ul>
  <li><b>A particular term.</b> For 2, 7, 12, …: a = 2, d = 5, so a₁₀ = 2 + 9 × 5 = 47.</li>
  <li><b>Which term is a given number?</b> For 21, 18, 15, …: a = 21, d = −3. Setting 21 + (n − 1)(−3) = −81 gives n − 1 = 34, so −81 is the <b>35th term</b>. Is 0 a term? 21 − 3(n − 1) = 0 gives n = 8, a natural number, so yes — 0 is the 8th term. If solving gives n that is not a natural number, the number is <b>not</b> a term of the AP.</li>
  <li><b>Finding the AP from two terms.</b> If a₃ = 5 and a₇ = 9, then a + 2d = 5 and a + 6d = 9. Subtracting, 4d = 4, so d = 1 and a = 3: the AP is 3, 4, 5, 6, ….</li>
  <li><b>Counting terms.</b> Two-digit numbers divisible by 3 are 12, 15, …, 99. With a = 12, d = 3 and aₙ = 99: 12 + 3(n − 1) = 99 gives n = 30.</li>
  <li><b>Real-life example.</b> A salary starts at ₹5000 in 1995 with an increment of ₹200 every year. It reaches ₹7000 when 5000 + 200(n − 1) = 7000, i.e. n = 11 — the 11th year, which is 2005.</li>
</ul>
<p><b>nth term from the end.</b> Reading a finite AP backwards gives another AP with first term l and common difference −d. So the nth term from the end is</p>
<p class="eq">nth term from the end = l − (n − 1)d</p>
<p>For 10, 7, 4, …, −62: l = −62, d = −3, so the 11th term from the end is −62 − 10(−3) = −32. (Equivalently, the AP has m = 25 terms, and the nth term from the end is the (m − n + 1)th term from the start: the 15th term, 10 + 14(−3) = −32.)</p>
<p>Because aₙ = dn + (a − d), the nth term is a <b>linear</b> expression in n. Conversely, if aₙ = pn + q, the list is an AP with d = p — for example aₙ = 3 + 4n gives 7, 11, 15, … with d = 4. Fig. 3 shows APs with positive and negative d as equal jumps along a number line.</p>
"""),
("Sum of the first n terms", """
<p>A well-known story says that the young Gauss added 1 + 2 + … + 100 in moments. He wrote the sum forwards and backwards and added the two lines column by column: every column gives 101, and there are 100 columns, so twice the sum is 100 × 101 and the sum is 5050.</p>
<p>The same idea works for any AP (Fig. 2). Write</p>
<p class="eq">Sₙ = a + (a + d) + … + [a + (n − 1)d]<br>Sₙ = [a + (n − 1)d] + [a + (n − 2)d] + … + a</p>
<p>Adding term by term, each of the n pairs adds up to 2a + (n − 1)d, so 2Sₙ = n[2a + (n − 1)d]. Hence</p>
<p class="eq">Sₙ = n/2 [2a + (n − 1)d]</p>
<p>Since a + (n − 1)d is the last term l, this can also be written as</p>
<p class="eq">Sₙ = n/2 (a + l)</p>
<p>Use the second form when the last term is known and d is not needed. In words: <b>sum = number of terms × average of the first and last terms</b>.</p>
<ul>
  <li><b>Sum of first 22 terms</b> of 8, 3, −2, …: a = 8, d = −5, so S₂₂ = 11[16 + 21(−5)] = 11 × (−89) = −979.</li>
  <li><b>Sum of the first n positive integers:</b> a = 1, l = n, so Sₙ = n(n + 1)/2. For n = 100, this is 5050.</li>
</ul>
<p><b>Finding a term from the sums.</b> Sₙ is the sum of the first n terms and Sₙ₋₁ the sum of the first (n − 1), so their difference is the nth term:</p>
<p class="eq">aₙ = Sₙ − Sₙ₋₁</p>
<p>If Sₙ = 4n − n², then a₁ = S₁ = 3, S₂ = 4, so a₂ = 4 − 3 = 1 and d = −2; in general aₙ = Sₙ − Sₙ₋₁ = 5 − 2n.</p>
"""),
("When Sₙ leads to a quadratic", """
<p>If the sum is given and the number of terms is asked, the formula gives a <b>quadratic equation in n</b>. Solve it, then check each root: n must be a <b>natural number</b> and must make sense in the situation.</p>
<p><b>Two valid answers.</b> How many terms of 24, 21, 18, … give 78? n/2[48 + (n − 1)(−3)] = 78 gives n² − 17n + 52 = 0, so n = 4 or n = 13. Both work: S₄ = 24 + 21 + 18 + 15 = 78, and the 5th to 13th terms (12, 9, 6, 3, 0, −3, −6, −9, −12) add up to 0, so S₁₃ is also 78.</p>
<p><b>One root rejected.</b> 200 logs are stacked with 20 in the bottom row, 19 in the next, 18 in the next, and so on. n/2[40 + (n − 1)(−1)] = 200 gives n² − 41n + 400 = 0, so n = 16 or 25. With 25 rows the 21st row onwards would have 0 or a negative number of logs, which is impossible, so n = 25 is rejected. There are <b>16 rows</b>, and the top row has 20 − 15 = <b>5 logs</b>.</p>
<p>In a board answer, always write a line saying why a root is accepted or rejected.</p>
"""),
("Applying APs to word problems", """
<p>Read the situation and decide three things before writing any formula: what a is, what d is (and its sign), and whether the question wants <b>one term</b> (use aₙ) or a <b>total</b> (use Sₙ).</p>
<ul>
  <li>“How much in the 10th month / how many in the 8th row / what is the 15th instalment?” → a <b>term</b>, aₙ.</li>
  <li>“How much in all / total savings / total penalty / how many in the whole pile?” → a <b>sum</b>, Sₙ.</li>
</ul>
<p>Example: a penalty for delay is ₹200 for the first day, ₹250 for the second, ₹300 for the third, and so on. The penalty on the 30th day alone is a₃₀ = 200 + 29 × 50 = ₹1650, while the total penalty for 30 days is S₃₀ = 15[400 + 29 × 50] = ₹27,750.</p>
"""),
],
"diagrams": [
("ap-staircase", "An AP as a staircase: 3, 7, 11, 15, 19. Each bar is d = 4 taller than the one before, so the nth bar has height a + (n − 1)d.", """
<svg viewBox="0 0 520 350" role="img" aria-labelledby="t-aps" xmlns="http://www.w3.org/2000/svg">
<title id="t-aps">Bar diagram of the arithmetic progression 3, 7, 11, 15, 19 with a common difference of 4</title>
<line x1="40" y1="290" x2="500" y2="290" stroke="#374151" stroke-width="1.6"/>
<g fill="#dbe7fb" stroke="#1a3a6b" stroke-width="1.6">
<rect x="60" y="254" width="50" height="36"/>
<rect x="150" y="206" width="50" height="84"/>
<rect x="240" y="158" width="50" height="132"/>
<rect x="330" y="110" width="50" height="180"/>
<rect x="420" y="62" width="50" height="228"/>
</g>
<g stroke="#9ca3af" stroke-width="1.2" stroke-dasharray="4 3">
<line x1="110" y1="254" x2="150" y2="254"/><line x1="200" y1="206" x2="240" y2="206"/>
<line x1="290" y1="158" x2="330" y2="158"/><line x1="380" y1="110" x2="420" y2="110"/>
</g>
<defs><marker id="ar-aps" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#c2410c"/></marker></defs>
<g stroke="#c2410c" stroke-width="1.6" marker-end="url(#ar-aps)">
<line x1="122" y1="254" x2="122" y2="208"/><line x1="212" y1="206" x2="212" y2="160"/>
<line x1="302" y1="158" x2="302" y2="112"/><line x1="392" y1="110" x2="392" y2="64"/>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="12" fill="#c2410c" font-weight="700">
<text x="126" y="236">+4</text><text x="216" y="188">+4</text><text x="306" y="140">+4</text><text x="396" y="92">+4</text>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="15" fill="#1a3a6b" font-weight="700" text-anchor="middle">
<text x="85" y="246">3</text><text x="175" y="198">7</text><text x="265" y="150">11</text><text x="355" y="102">15</text><text x="445" y="54">19</text>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<text x="85" y="310">a₁</text><text x="175" y="310">a₂</text><text x="265" y="310">a₃</text><text x="355" y="310">a₄</text><text x="445" y="310">a₅</text>
</g>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="40" y="26" font-size="14" font-weight="700">AP: 3, 7, 11, 15, 19   (a = 3, d = 4)</text>
<text x="40" y="44" font-size="13">a₅ = a + 4d = 3 + 4 × 4 = 19</text>
<text x="260" y="338" font-size="13" text-anchor="middle">aₙ = a + (n − 1)d   — add d once fewer times than the term number</text>
</g>
</svg>
"""),
("gauss-sum", "Why Sₙ = n/2 (a + l): the staircase 1 + 2 + 3 + 4 + 5 (blue) and the same staircase reversed (amber) fit together into a 5 × 6 rectangle, so 2S = 5 × 6 and S = 15.", """
<svg viewBox="0 0 520 330" role="img" aria-labelledby="t-gs" xmlns="http://www.w3.org/2000/svg">
<title id="t-gs">Two staircases of unit squares, one for 1 plus 2 plus 3 plus 4 plus 5 and one reversed, forming a 5 by 6 rectangle</title>
<g stroke="#ffffff" stroke-width="2">
<g fill="#3b6fd8">
<rect x="60" y="262" width="34" height="34"/>
<rect x="94" y="262" width="34" height="34"/><rect x="94" y="228" width="34" height="34"/>
<rect x="128" y="262" width="34" height="34"/><rect x="128" y="228" width="34" height="34"/><rect x="128" y="194" width="34" height="34"/>
<rect x="162" y="262" width="34" height="34"/><rect x="162" y="228" width="34" height="34"/><rect x="162" y="194" width="34" height="34"/><rect x="162" y="160" width="34" height="34"/>
<rect x="196" y="262" width="34" height="34"/><rect x="196" y="228" width="34" height="34"/><rect x="196" y="194" width="34" height="34"/><rect x="196" y="160" width="34" height="34"/><rect x="196" y="126" width="34" height="34"/>
</g>
<g fill="#f2b84b">
<rect x="60" y="92" width="34" height="34"/><rect x="60" y="126" width="34" height="34"/><rect x="60" y="160" width="34" height="34"/><rect x="60" y="194" width="34" height="34"/><rect x="60" y="228" width="34" height="34"/>
<rect x="94" y="92" width="34" height="34"/><rect x="94" y="126" width="34" height="34"/><rect x="94" y="160" width="34" height="34"/><rect x="94" y="194" width="34" height="34"/>
<rect x="128" y="92" width="34" height="34"/><rect x="128" y="126" width="34" height="34"/><rect x="128" y="160" width="34" height="34"/>
<rect x="162" y="92" width="34" height="34"/><rect x="162" y="126" width="34" height="34"/>
<rect x="196" y="92" width="34" height="34"/>
</g>
</g>
<rect x="60" y="92" width="170" height="204" fill="none" stroke="#1f2937" stroke-width="1.6"/>
<g stroke="#374151" stroke-width="1.3">
<line x1="44" y1="92" x2="44" y2="296"/><line x1="39" y1="92" x2="49" y2="92"/><line x1="39" y1="296" x2="49" y2="296"/>
<line x1="60" y1="312" x2="230" y2="312"/><line x1="60" y1="307" x2="60" y2="317"/><line x1="230" y1="307" x2="230" y2="317"/>
</g>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="30" y="198" font-size="13" text-anchor="middle" transform="rotate(-90 30 198)">a + l = 1 + 5 = 6</text>
<text x="145" y="328" font-size="13" text-anchor="middle">n = 5 columns</text>
<g font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle">
<text x="77" y="284">1</text><text x="111" y="284">2</text><text x="145" y="284">3</text><text x="179" y="284">4</text><text x="213" y="284">5</text>
</g>
<text x="60" y="30" font-size="14" font-weight="700">Gauss's pairing idea</text>
<text x="60" y="50" font-size="12" fill="#374151">count the squares two ways</text>
<g font-size="14">
<text x="262" y="112">S = 1 + 2 + 3 + 4 + 5</text>
<text x="262" y="138">S = 5 + 4 + 3 + 2 + 1</text>
<text x="262" y="170">2S = 6 + 6 + 6 + 6 + 6</text>
<text x="262" y="196">2S = 5 × 6 = 30  ⇒  S = 15</text>
<text x="262" y="236" font-weight="700">In general:</text>
<text x="262" y="260" font-weight="700">Sₙ = n/2 (a + l)</text>
</g>
<rect x="262" y="278" width="14" height="14" fill="#3b6fd8"/><text x="282" y="290" font-size="12">S, forwards</text>
<rect x="372" y="278" width="14" height="14" fill="#f2b84b"/><text x="392" y="290" font-size="12">S, reversed</text>
</g>
</svg>
"""),
("ap-number-line", "APs on a number line: equal jumps to the right when d is positive, and equal jumps to the left when d is negative.", """
<svg viewBox="0 0 520 300" role="img" aria-labelledby="t-apn" xmlns="http://www.w3.org/2000/svg">
<title id="t-apn">Two number lines: the AP 2, 5, 8, 11, 14 jumping right by 3 and the AP 10, 7, 4, 1, minus 2 jumping left by 3</title>
<defs>
<marker id="ar-apn1" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#1d4ed8"/></marker>
<marker id="ar-apn2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#b45309"/></marker>
<marker id="ax-apn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#374151"/></marker>
</defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="30" y="28" font-size="14" font-weight="700" fill="#1d4ed8">d = +3:  2, 5, 8, 11, 14, …</text>
<text x="30" y="168" font-size="14" font-weight="700" fill="#b45309">d = −3:  10, 7, 4, 1, −2, …</text>
</g>
<g stroke="#374151" stroke-width="1.5">
<line x1="24" y1="120" x2="500" y2="120" marker-end="url(#ax-apn)"/>
<line x1="24" y1="260" x2="500" y2="260" marker-end="url(#ax-apn)"/>
</g>
<g stroke="#9ca3af" stroke-width="1">
<line x1="40" y1="115" x2="40" y2="125"/><line x1="84" y1="115" x2="84" y2="125"/><line x1="128" y1="115" x2="128" y2="125"/><line x1="172" y1="115" x2="172" y2="125"/><line x1="216" y1="115" x2="216" y2="125"/><line x1="260" y1="115" x2="260" y2="125"/><line x1="304" y1="115" x2="304" y2="125"/><line x1="348" y1="115" x2="348" y2="125"/><line x1="392" y1="115" x2="392" y2="125"/><line x1="436" y1="115" x2="436" y2="125"/><line x1="480" y1="115" x2="480" y2="125"/>
<line x1="40" y1="255" x2="40" y2="265"/><line x1="84" y1="255" x2="84" y2="265"/><line x1="128" y1="255" x2="128" y2="265"/><line x1="172" y1="255" x2="172" y2="265"/><line x1="216" y1="255" x2="216" y2="265"/><line x1="260" y1="255" x2="260" y2="265"/><line x1="304" y1="255" x2="304" y2="265"/><line x1="348" y1="255" x2="348" y2="265"/><line x1="392" y1="255" x2="392" y2="265"/><line x1="436" y1="255" x2="436" y2="265"/><line x1="480" y1="255" x2="480" y2="265"/>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="11" fill="#6b7280" text-anchor="middle">
<text x="40" y="140">−4</text><text x="84" y="140">−2</text><text x="128" y="140">0</text><text x="172" y="140">2</text><text x="216" y="140">4</text><text x="260" y="140">6</text><text x="304" y="140">8</text><text x="348" y="140">10</text><text x="392" y="140">12</text><text x="436" y="140">14</text><text x="480" y="140">16</text>
<text x="40" y="280">−4</text><text x="84" y="280">−2</text><text x="128" y="280">0</text><text x="172" y="280">2</text><text x="216" y="280">4</text><text x="260" y="280">6</text><text x="304" y="280">8</text><text x="348" y="280">10</text><text x="392" y="280">12</text><text x="436" y="280">14</text><text x="480" y="280">16</text>
</g>
<g fill="none" stroke="#1d4ed8" stroke-width="1.6" marker-end="url(#ar-apn1)">
<path d="M172 114 Q205 72 236 113"/><path d="M238 114 Q271 72 302 113"/><path d="M304 114 Q337 72 368 113"/><path d="M370 114 Q403 72 434 113"/>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="12" fill="#1d4ed8" font-weight="700" text-anchor="middle">
<text x="205" y="80">+3</text><text x="271" y="80">+3</text><text x="337" y="80">+3</text><text x="403" y="80">+3</text>
</g>
<g fill="#1d4ed8"><circle cx="172" cy="120" r="5"/><circle cx="238" cy="120" r="5"/><circle cx="304" cy="120" r="5"/><circle cx="370" cy="120" r="5"/><circle cx="436" cy="120" r="5"/></g>
<g fill="none" stroke="#b45309" stroke-width="1.6" marker-end="url(#ar-apn2)">
<path d="M348 254 Q315 212 284 253"/><path d="M282 254 Q249 212 218 253"/><path d="M216 254 Q183 212 152 253"/><path d="M150 254 Q117 212 86 253"/>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="12" fill="#b45309" font-weight="700" text-anchor="middle">
<text x="315" y="220">−3</text><text x="249" y="220">−3</text><text x="183" y="220">−3</text><text x="117" y="220">−3</text>
</g>
<g fill="#b45309"><circle cx="348" cy="260" r="5"/><circle cx="282" cy="260" r="5"/><circle cx="216" cy="260" r="5"/><circle cx="150" cy="260" r="5"/><circle cx="84" cy="260" r="5"/></g>
</svg>
"""),
],
"formulas": [
("Common difference", "d = aₖ₊₁ − aₖ (same for every k)", "7, 11, 15, … : d = 11 − 7 = 4"),
("General form of an AP", "a, a + d, a + 2d, a + 3d, …", "a = 2, d = 5 → 2, 7, 12, 17, …"),
("nth term", "aₙ = a + (n − 1)d", "2, 7, 12, … : a₁₀ = 2 + 9 × 5 = 47"),
("Last term of an AP with m terms", "l = a + (m − 1)d", "12, 15, …, 99 : 99 = 12 + 3(m − 1) ⇒ m = 30"),
("nth term from the end", "l − (n − 1)d", "10, 7, …, −62 : 11th from end = −62 + 30 = −32"),
("Sum of first n terms", "Sₙ = n/2 [2a + (n − 1)d]", "8, 3, −2, … : S₂₂ = 11[16 − 105] = −979"),
("Sum using the last term", "Sₙ = n/2 (a + l)", "1 + 2 + … + 100 = 50 × 101 = 5050"),
("Sum of first n natural numbers", "n(n + 1)/2", "n = 20 → 210"),
("nth term from sums", "aₙ = Sₙ − Sₙ₋₁", "Sₙ = 4n − n² ⇒ aₙ = 5 − 2n"),
("Three numbers in AP", "a, b, c in AP ⇔ 2b = a + c; take terms as a − d, a, a + d", "2k + 1, 13, 5k − 3 in AP ⇒ 26 = 7k − 2 ⇒ k = 4"),
],
"worked": [
("Write the first term a and the common difference d of the AP 3/2, 1/2, −1/2, −3/2, …. (1 mark)", """
<p class="ans">a = <b>3/2</b>; d = 1/2 − 3/2 = <b>−1</b> (check: −1/2 − 1/2 = −1, −3/2 − (−1/2) = −1).</p>
"""),
("Which term of the AP 3, 8, 13, 18, … is 78? (2 marks)", """
<ol>
<li>a = 3, d = 8 − 3 = 5, aₙ = 78.</li>
<li>a + (n − 1)d = 78 ⇒ 3 + 5(n − 1) = 78 ⇒ 5(n − 1) = 75 ⇒ n − 1 = 15.</li>
</ol>
<p class="ans">n = 16, so 78 is the <b>16th term</b>.</p>
"""),
("The 11th term of an AP is 38 and the 16th term is 73. Find its 31st term. (2 marks)", """
<ol>
<li>a + 10d = 38 … (i) and a + 15d = 73 … (ii).</li>
<li>(ii) − (i): 5d = 35 ⇒ d = 7. Then a = 38 − 70 = −32.</li>
<li>a₃₁ = a + 30d = −32 + 210 = 178.</li>
</ol>
<p class="ans">The 31st term is <b>178</b>.</p>
"""),
("How many three-digit numbers are divisible by 7? (2 marks)", """
<ol>
<li>The smallest three-digit multiple of 7 is 105 and the largest is 994. They form the AP 105, 112, 119, …, 994 with a = 105, d = 7.</li>
<li>aₙ = 994 ⇒ 105 + 7(n − 1) = 994 ⇒ 7(n − 1) = 889 ⇒ n − 1 = 127.</li>
</ol>
<p class="ans">n = <b>128</b> three-digit numbers are divisible by 7.</p>
"""),
("If the sum of the first 7 terms of an AP is 49 and that of the first 17 terms is 289, find the sum of the first n terms. (3 marks)", """
<ol>
<li>S₇ = 7/2 (2a + 6d) = 49 ⇒ 7(a + 3d) = 49 ⇒ a + 3d = 7 … (i)</li>
<li>S₁₇ = 17/2 (2a + 16d) = 289 ⇒ 17(a + 8d) = 289 ⇒ a + 8d = 17 … (ii)</li>
<li>(ii) − (i): 5d = 10 ⇒ d = 2, and a = 7 − 6 = 1.</li>
<li>Sₙ = n/2 [2(1) + (n − 1)(2)] = n/2 × 2n = n².</li>
</ol>
<p class="ans"><b>Sₙ = n²</b>. (Check: S₇ = 49, S₁₇ = 289.)</p>
"""),
("How many terms of the AP 9, 17, 25, … must be taken to give a sum of 636? (3 marks)", """
<ol>
<li>a = 9, d = 8, Sₙ = 636.</li>
<li>n/2 [18 + 8(n − 1)] = 636 ⇒ n/2 (8n + 10) = 636 ⇒ n(4n + 5) = 636.</li>
<li>4n² + 5n − 636 = 0 ⇒ (n − 12)(4n + 53) = 0 ⇒ n = 12 or n = −53/4.</li>
<li>n is the number of terms, so it must be a natural number; reject −53/4.</li>
</ol>
<p class="ans"><b>12 terms</b> are needed. (Check: S₁₂ = 6[18 + 88] = 636.)</p>
"""),
("A sum of ₹700 is to be used to give seven cash prizes to students of a school for their overall academic performance. If each prize is ₹20 less than its preceding prize, find the value of each prize. (3 marks)", """
<ol>
<li>Let the first (largest) prize be ₹a. The prizes form an AP with d = −20 and n = 7, and S₇ = 700.</li>
<li>7/2 [2a + 6(−20)] = 700 ⇒ 2a − 120 = 200 ⇒ a = 160.</li>
<li>Prizes: 160, 140, 120, 100, 80, 60, 40. (Check: their sum is 700.)</li>
</ol>
<p class="ans">The prizes are <b>₹160, ₹140, ₹120, ₹100, ₹80, ₹60 and ₹40</b>.</p>
"""),
("The sum of the 4th and 8th terms of an AP is 24 and the sum of the 6th and 10th terms is 44. (a) Find the first three terms of the AP. (b) Find its 20th term and the sum of its first 20 terms. (5 marks)", """
<p><b>(a)</b></p>
<ol>
<li>a₄ + a₈ = (a + 3d) + (a + 7d) = 2a + 10d = 24 ⇒ a + 5d = 12 … (i)</li>
<li>a₆ + a₁₀ = (a + 5d) + (a + 9d) = 2a + 14d = 44 ⇒ a + 7d = 22 … (ii)</li>
<li>(ii) − (i): 2d = 10 ⇒ d = 5. From (i), a = 12 − 25 = −13.</li>
<li>First three terms: a = −13, a + d = −8, a + 2d = −3.</li>
</ol>
<p><b>(b)</b></p>
<ol>
<li>a₂₀ = a + 19d = −13 + 95 = 82.</li>
<li>S₂₀ = 20/2 (a + l) = 10(−13 + 82) = 10 × 69 = 690.</li>
<li>Check with the other form: S₂₀ = 10[2(−13) + 19(5)] = 10(−26 + 95) = 690.</li>
</ol>
<p class="ans">First three terms <b>−13, −8, −3</b>; a₂₀ = <b>82</b>; S₂₀ = <b>690</b>.</p>
"""),
],
"mistakes": [
("Wrong nth-term formula", "a₁₀ = a + 10d = 2 + 50 = 52 for 2, 7, 12, ….", "aₙ = a + (n − 1)d, so a₁₀ = 2 + 9 × 5 = 47."),
("Subtracting in the wrong order for d", "For 21, 18, 15, …: d = 21 − 18 = 3.", "d = later term − earlier term = 18 − 21 = −3."),
("Testing an AP with only one difference", "1, 4, 7, 11, …: “a₂ − a₁ = 3, so it is an AP.”", "Check every difference: 3, 3, 4 — not equal, so it is not an AP."),
("Confusing a term with a sum", "“Total saved in 12 months” answered with a₁₂.", "A total is Sₙ; a single month, row or instalment is aₙ."),
("Forgetting the +1 when counting terms", "Three-digit multiples of 7: (994 − 105) ÷ 7 = 127.", "Use aₙ = a + (n − 1)d: n − 1 = 127, so n = 128."),
("Not checking the roots of the quadratic in n", "Writing n = 16 or 25 rows of logs, or keeping n = −53/4.", "n must be a natural number that fits the situation; give the reason for rejecting a root."),
("Using a instead of l for a term from the end", "11th term from the end of 10, 7, …, −62 = 10 + 10(−3) = −20.", "From the end: l − (n − 1)d = −62 − 10(−3) = −32."),
],
"revision": [
"AP: each term = previous term + fixed number d; d can be positive, negative or zero.",
"d = aₖ₊₁ − aₖ — always later term minus earlier term.",
"A list is an AP only if all the differences you can check are equal.",
"General form: a, a + d, a + 2d, …; a and d fix the whole AP.",
"nth term: aₙ = a + (n − 1)d; last term l = a + (m − 1)d.",
"“Is x a term?” — solve aₙ = x; it is a term only if n comes out a natural number.",
"Given two terms → two linear equations in a and d → subtract to find d.",
"nth term from the end = l − (n − 1)d.",
"aₙ = pn + q is always an AP with d = p.",
"a, b, c in AP ⇔ 2b = a + c; take three unknown terms as a − d, a, a + d.",
"Sₙ = n/2 [2a + (n − 1)d] = n/2 (a + l).",
"1 + 2 + … + n = n(n + 1)/2; 1 + 2 + … + 100 = 5050.",
"aₙ = Sₙ − Sₙ₋₁ (and a₁ = S₁).",
"Sum given, n asked → quadratic in n → keep only natural-number roots that make sense.",
"Counting multiples: first multiple, last multiple, d = the divisor, then n from aₙ.",
"“Total / altogether” → Sₙ; “in the nth month/row/day” → aₙ.",
],
"practice": [
("chapters/arithmetic-progressions-10.html", "Arithmetic Progressions chapter quiz"),
("cbse-class-10-maths-standard-mock-tests.html", "Class 10 Mathematics Standard mock tests"),
("cbse-class-10-maths-basic-mock-tests.html", "Class 10 Mathematics Basic mock tests"),
("formula-board/", "Formula Board revision cards"),
],
}
