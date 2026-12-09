"""Class 12 Mathematics — Chapter 2: Inverse Trigonometric Functions (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "inverse-trigonometric-functions",
"class": "12", "subject": "Mathematics", "subject_slug": "maths", "number": 2,
"title": "Inverse Trigonometric Functions",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-09",
"unit": "Unit I · Relations and Functions",
"description": "CBSE Class 12 Maths Chapter 2 notes: why trigonometric functions need restricted domains, the principal value branch, domain and range of all six inverse functions, their graphs, and finding principal values — with graphs, solved board questions and common mistakes.",
"glance": """
<p>Trigonometric functions repeat their values, so they are not one-one and have no inverse on their full domains. This chapter restricts each one to an interval on which it is a bijection — the <b>principal value branch</b> — and defines the inverse there. Your job in the board exam is to know the <b>domain and range</b> of each branch, draw the graphs, and find <b>principal values</b>, including expressions such as sin⁻¹(sin 2π/3). Unit I (with Relations and Functions) carries 8 marks; questions from this chapter are usually 1- to 3-mark items.</p>
<ul>
  <li>State the domain and range (principal value branch) of sin⁻¹, cos⁻¹, tan⁻¹, cosec⁻¹, sec⁻¹, cot⁻¹.</li>
  <li>Find principal values of negative arguments, e.g. cos⁻¹(−½) = 2π/3, tan⁻¹(−√3) = −π/3.</li>
  <li>Evaluate sums such as tan⁻¹1 + cos⁻¹(−½) + sin⁻¹(−½).</li>
  <li>Evaluate sin⁻¹(sin θ), cos⁻¹(cos θ), tan⁻¹(tan θ) when θ lies outside the branch.</li>
  <li>Find the domain of functions like sin⁻¹(2x − 1); draw the graph of sin⁻¹x or cos⁻¹x.</li>
</ul>
""",
"concepts": [
("Why trigonometric functions need a restricted domain", """
<p>In Chapter 1 you saw that a function f : X → Y has an inverse <b>only if it is one-one and onto</b> (bijective). Then f⁻¹ : Y → X sends each y back to the unique x with f(x) = y, so f(x) = y ⇔ f⁻¹(y) = x.</p>
<p>The trigonometric functions fail this test on their natural domains. For example sin : R → R is <b>not one-one</b> (sin 0 = sin π = 0, and the values repeat every 2π) and <b>not onto</b> (its range is only [−1, 1]). The cure has two parts:</p>
<ol>
  <li><b>Shrink the co-domain to the range</b> — this makes the function onto. For sine and cosine the co-domain becomes [−1, 1].</li>
  <li><b>Restrict the domain</b> to an interval on which the function takes each value in that range exactly once — this makes it one-one.</li>
</ol>
<p>Many intervals would work, and each gives a different <b>branch</b> of the inverse. One branch is chosen by convention for each function; it is called the <b>principal value branch</b>, and the values it gives are <b>principal values</b>.</p>
<p><b>Notation.</b> sin⁻¹x (read “sine inverse x”, also written arcsin x) is an <i>angle</i>, the angle whose sine is x. It does <b>not</b> mean 1/sin x; that is (sin x)⁻¹ = cosec x. The same applies to all six functions.</p>
"""),
("The inverse sine function, sin⁻¹", """
<p>On [−π/2, π/2] the sine function increases steadily from −1 to 1, taking every value in [−1, 1] exactly once. So sin : [−π/2, π/2] → [−1, 1] is a bijection, and its inverse is</p>
<p class="eq">sin⁻¹ : [−1, 1] → [−π/2, π/2]</p>
<p>Other intervals such as [−3π/2, −π/2] or [π/2, 3π/2] also make sine a bijection onto [−1, 1] and give other branches of sin⁻¹; unless a question says otherwise, sin⁻¹ always means the principal branch above.</p>
<p>So y = sin⁻¹x means sin y = x <b>and</b> −π/2 ≤ y ≤ π/2. For example sin⁻¹(1/√2) = π/4, because sin π/4 = 1/√2 and π/4 lies in [−π/2, π/2]; 3π/4 also has sine 1/√2 but is outside the branch.</p>
<p><b>Graph (Fig. 1).</b> The graph of an inverse function is the mirror image of the graph of the original function in the line <b>y = x</b>: the point (a, b) on y = sin x becomes (b, a) on y = sin⁻¹x. To draw it, interchange the axes of the restricted sine graph. The curve runs from (−1, −π/2) through the origin to (1, π/2), is increasing, and is vertical at its two end points.</p>
<p class="eq">sin(sin⁻¹x) = x for −1 ≤ x ≤ 1 &nbsp; and &nbsp; sin⁻¹(sin x) = x only for −π/2 ≤ x ≤ π/2</p>
"""),
("The inverse cosine function, cos⁻¹", """
<p>Cosine decreases from 1 to −1 as x goes from 0 to π, so cos : [0, π] → [−1, 1] is a bijection. Its inverse is</p>
<p class="eq">cos⁻¹ : [−1, 1] → [0, π]</p>
<p>Intervals such as [−π, 0] and [π, 2π] give other branches. Note the difference from sine: the branch of cos⁻¹ is the <b>upper half</b> [0, π], not [−π/2, π/2], because cosine is not one-one on [−π/2, π/2] (cos(−π/3) = cos(π/3)).</p>
<p>The graph of y = cos⁻¹x (Fig. 2) is again the reflection of the restricted cosine graph in y = x. It starts at (−1, π), passes through (0, π/2), ends at (1, 0), and is <b>decreasing</b>. Every value of cos⁻¹x is between 0 and π, so cos⁻¹ is never negative.</p>
<p class="eq">cos(cos⁻¹x) = x for −1 ≤ x ≤ 1 &nbsp; and &nbsp; cos⁻¹(cos x) = x only for 0 ≤ x ≤ π</p>
"""),
("The inverse cosecant and secant functions", """
<p>cosec x = 1/sin x and sec x = 1/cos x take only values with |y| ≥ 1, so their range is R − (−1, 1), i.e. (−∞, −1] ∪ [1, ∞). This becomes the <b>domain</b> of the inverse functions.</p>
<ul>
  <li>Cosecant is undefined at x = 0, so its branch is [−π/2, π/2] with 0 removed: <b>cosec⁻¹ : R − (−1, 1) → [−π/2, π/2] − {0}</b>.</li>
  <li>Secant is undefined at x = π/2, so its branch is [0, π] with π/2 removed: <b>sec⁻¹ : R − (−1, 1) → [0, π] − {π/2}</b>.</li>
</ul>
<p>So cosec⁻¹x and sec⁻¹x are not defined for −1 &lt; x &lt; 1; for instance sec⁻¹(½) does not exist. Their principal branches follow the sine and cosine pattern respectively, with one point taken out.</p>
"""),
("The inverse tangent and cotangent functions", """
<p>Tangent is defined for all x except odd multiples of π/2, and its range is all of R. On the open interval (−π/2, π/2) it increases from −∞ to ∞, taking every real value once. Cotangent is defined except at multiples of π; on (0, π) it decreases from ∞ to −∞. Hence</p>
<p class="eq">tan⁻¹ : R → (−π/2, π/2) &nbsp;&nbsp;&nbsp; cot⁻¹ : R → (0, π)</p>
<p>The end points are excluded because tan and cot are undefined there. In the graphs (Fig. 3), the lines y = ±π/2 are <b>horizontal asymptotes</b> of y = tan⁻¹x, and y = 0 and y = π are asymptotes of y = cot⁻¹x: the curves come closer and closer to these lines but never touch them. tan⁻¹ is increasing and passes through the origin; cot⁻¹ is decreasing and passes through (0, π/2).</p>
"""),
("Summary of the principal value branches", """
<p>Learn this table — a 1-mark question on domain or range comes almost every year.</p>
<table>
<tr><th>Function</th><th>Domain</th><th>Range (principal value branch)</th></tr>
<tr><td>y = sin⁻¹x</td><td>[−1, 1]</td><td>[−π/2, π/2]</td></tr>
<tr><td>y = cos⁻¹x</td><td>[−1, 1]</td><td>[0, π]</td></tr>
<tr><td>y = cosec⁻¹x</td><td>R − (−1, 1)</td><td>[−π/2, π/2] − {0}</td></tr>
<tr><td>y = sec⁻¹x</td><td>R − (−1, 1)</td><td>[0, π] − {π/2}</td></tr>
<tr><td>y = tan⁻¹x</td><td>R</td><td>(−π/2, π/2)</td></tr>
<tr><td>y = cot⁻¹x</td><td>R</td><td>(0, π)</td></tr>
</table>
<p>A memory aid (Fig. 4): <b>sin⁻¹, tan⁻¹ and cosec⁻¹</b> live on the <b>right half</b> of the unit circle, from −π/2 to π/2; <b>cos⁻¹, cot⁻¹ and sec⁻¹</b> live on the <b>upper half</b>, from 0 to π.</p>
"""),
("Finding principal values", """
<p>The <b>principal value</b> of an inverse trigonometric function at x is the value of its principal branch at x. Method:</p>
<ol>
  <li>Let y = the given expression, e.g. y = cot⁻¹(−1/√3), so cot y = −1/√3.</li>
  <li>Find a standard angle with this ratio, ignoring the sign: cot π/3 = 1/√3.</li>
  <li>Use the sign to move the angle into the branch. Here the branch is (0, π) and the ratio is negative, so y is in the second quadrant: y = π − π/3 = <b>2π/3</b>.</li>
  <li>Check that the answer lies in the range of the branch.</li>
</ol>
<p><b>The sign rule.</b> For a <b>positive</b> argument every principal value lies in [0, π/2]. For a <b>negative</b> argument:</p>
<ul>
  <li>sin⁻¹, tan⁻¹, cosec⁻¹ give an angle between −π/2 and 0 (fourth quadrant): sin⁻¹(−½) = −π/6, tan⁻¹(−√3) = −π/3, cosec⁻¹(−√2) = −π/4.</li>
  <li>cos⁻¹, sec⁻¹, cot⁻¹ give an angle between π/2 and π (second quadrant): cos⁻¹(−½) = π − π/3 = 2π/3, cos⁻¹(−1/√2) = 3π/4, sec⁻¹(−2) = 2π/3.</li>
</ul>
<p>Both patterns can be read off the graphs: y = sin⁻¹x and y = tan⁻¹x are symmetric about the origin, while y = cos⁻¹x and y = cot⁻¹x are symmetric about the point (0, π/2). More standard values: cos⁻¹(√3/2) = π/6, cosec⁻¹2 = π/6, sec⁻¹(2/√3) = π/6, cot⁻¹√3 = π/6, tan⁻¹(−1) = −π/4, sin⁻¹1 = π/2, cos⁻¹(−1) = π, cos⁻¹0 = π/2.</p>
<p>When an expression adds several inverse functions, find each principal value separately and then add, e.g. cos⁻¹(½) + 2 sin⁻¹(½) = π/3 + 2(π/6) = 2π/3.</p>
"""),
("Expressions like sin⁻¹(sin θ) and tan(sin⁻¹ x)", """
<p>sin⁻¹(sin θ) equals θ <b>only if θ is in the branch</b> [−π/2, π/2]. If it is not, replace θ by an angle φ <i>inside</i> the branch with the same ratio, then the answer is φ.</p>
<ul>
  <li><b>sin⁻¹(sin 2π/3):</b> 2π/3 is not in [−π/2, π/2]. Since sin(π − θ) = sin θ, sin 2π/3 = sin π/3, and π/3 is in the branch. Answer: <b>π/3</b> (not 2π/3).</li>
  <li><b>tan⁻¹(tan 3π/4):</b> 3π/4 is not in (−π/2, π/2). tan has period π, so tan 3π/4 = tan(3π/4 − π) = tan(−π/4). Answer: <b>−π/4</b>.</li>
  <li><b>cos⁻¹(cos 7π/6):</b> 7π/6 is not in [0, π]. Since cos(2π − θ) = cos θ, cos 7π/6 = cos 5π/6, and 5π/6 is in [0, π]. Answer: <b>5π/6</b>.</li>
</ul>
<p>The useful identities for moving an angle are sin(π − θ) = sin θ, cos(2π − θ) = cos θ, cos(−θ) = cos θ, and tan(θ ± π) = tan θ, together with the period 2π of sine and cosine.</p>
<p>The other order is simpler: sin(sin⁻¹x) = x whenever x is in the domain [−1, 1]. To find a <i>different</i> ratio of an inverse function, draw a right triangle. For tan(sin⁻¹ 3/5): let θ = sin⁻¹(3/5), so sin θ = 3/5 with θ in (0, π/2); the sides are 3, 4, 5, so tan θ = 3/4.</p>
<p><b>Domain questions.</b> sin⁻¹(u) and cos⁻¹(u) exist only when −1 ≤ u ≤ 1. So the domain of sin⁻¹(2x) is −1 ≤ 2x ≤ 1, i.e. [−½, ½], and the domain of cos⁻¹(2x − 1) is 0 ≤ x ≤ 1.</p>
<p><i>Syllabus note:</i> for 2026–27 the chapter covers definition, domain, range, principal value branches and graphs. The longer identities such as formulas for tan⁻¹x + tan⁻¹y are not in the current syllabus.</p>
"""),
],
"diagrams": [
("sin-inverse-graph", "Graph of y = sin⁻¹x (green) as the mirror image of y = sin x on [−π/2, π/2] (blue) in the line y = x. Domain [−1, 1], range [−π/2, π/2].", """
<svg viewBox="0 0 520 380" role="img" aria-labelledby="t-asin" xmlns="http://www.w3.org/2000/svg">
<title id="t-asin">Graphs of y = sin x on minus pi by 2 to pi by 2 and y = inverse sine x, reflected in y = x</title>
<defs><marker id="ax-asin" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<g stroke="#374151" stroke-width="1.4"><line x1="96" y1="200" x2="432" y2="200" marker-end="url(#ax-asin)"/><line x1="260" y1="364" x2="260" y2="36" marker-end="url(#ax-asin)"/></g>
<g stroke="#374151" stroke-width="1.2"><line x1="134.3" y1="196" x2="134.3" y2="204"/><line x1="180" y1="196" x2="180" y2="204"/><line x1="340" y1="196" x2="340" y2="204"/><line x1="385.7" y1="196" x2="385.7" y2="204"/>
<line x1="256" y1="74.3" x2="264" y2="74.3"/><line x1="256" y1="120" x2="264" y2="120"/><line x1="256" y1="280" x2="264" y2="280"/><line x1="256" y1="325.7" x2="264" y2="325.7"/></g>
<line x1="110" y1="350" x2="410" y2="50" stroke="#9ca3af" stroke-width="1.6" stroke-dasharray="6 5"/>
<g stroke="#cbd5e1" stroke-dasharray="3 3"><line x1="340" y1="74.3" x2="340" y2="200"/><line x1="260" y1="74.3" x2="340" y2="74.3"/><line x1="385.7" y1="120" x2="260" y2="120"/></g>
<path d="M134.3 280.0 L140.6 279.8 L146.9 279.0 L153.2 277.8 L159.5 276.1 L165.8 273.9 L172.0 271.3 L178.3 268.2 L184.6 264.7 L190.9 260.8 L197.2 256.6 L203.5 252.0 L209.7 247.0 L216.0 241.8 L222.3 236.3 L228.6 230.6 L234.9 224.7 L241.2 218.7 L247.4 212.5 L253.7 206.3 L260.0 200.0 L266.3 193.7 L272.6 187.5 L278.8 181.3 L285.1 175.3 L291.4 169.4 L297.7 163.7 L304.0 158.2 L310.3 153.0 L316.5 148.0 L322.8 143.4 L329.1 139.2 L335.4 135.3 L341.7 131.8 L348.0 128.7 L354.2 126.1 L360.5 123.9 L366.8 122.2 L373.1 121.0 L379.4 120.2 L385.7 120.0" fill="none" stroke="#1d4ed8" stroke-width="2.6"/>
<path d="M180.0 325.7 L180.2 319.4 L181.0 313.1 L182.2 306.8 L183.9 300.5 L186.1 294.2 L188.7 288.0 L191.8 281.7 L195.3 275.4 L199.2 269.1 L203.4 262.8 L208.0 256.5 L213.0 250.3 L218.2 244.0 L223.7 237.7 L229.4 231.4 L235.3 225.1 L241.3 218.8 L247.5 212.6 L253.7 206.3 L260.0 200.0 L266.3 193.7 L272.5 187.4 L278.7 181.2 L284.7 174.9 L290.6 168.6 L296.3 162.3 L301.8 156.0 L307.0 149.7 L312.0 143.5 L316.6 137.2 L320.8 130.9 L324.7 124.6 L328.2 118.3 L331.3 112.0 L333.9 105.8 L336.1 99.5 L337.8 93.2 L339.0 86.9 L339.8 80.6 L340.0 74.3" fill="none" stroke="#15803d" stroke-width="2.6"/>
<g fill="#15803d"><circle cx="180" cy="325.7" r="4"/><circle cx="340" cy="74.3" r="4"/></g>
<g fill="#1d4ed8"><circle cx="134.3" cy="280" r="4"/><circle cx="385.7" cy="120" r="4"/></g>
<g font-size="12">
<text x="134.3" y="190" text-anchor="middle">−π/2</text><text x="184" y="190" text-anchor="middle">−1</text><text x="340" y="216" text-anchor="middle">1</text><text x="385.7" y="216" text-anchor="middle">π/2</text>
<text x="252" y="78" text-anchor="end">π/2</text><text x="252" y="124" text-anchor="end">1</text><text x="268" y="284">−1</text><text x="268" y="330">−π/2</text>
<text x="436" y="204">x</text><text x="266" y="44">y</text><text x="252" y="194" text-anchor="end">O</text>
</g>
<g font-size="12" font-weight="700"><text x="332" y="66" text-anchor="end" fill="#15803d">(1, π/2)</text><text x="188" y="346" fill="#15803d">(−1, −π/2)</text>
<text x="392" y="138" fill="#1d4ed8">(π/2, 1)</text><text x="128" y="298" text-anchor="end" fill="#1d4ed8">(−π/2, −1)</text></g>
<g font-size="12.5">
<line x1="18" y1="30" x2="44" y2="30" stroke="#15803d" stroke-width="2.6"/><text x="50" y="34">y = sin⁻¹x</text>
<line x1="18" y1="52" x2="44" y2="52" stroke="#1d4ed8" stroke-width="2.6"/><text x="50" y="56">y = sin x, −π/2 ≤ x ≤ π/2</text>
<line x1="18" y1="74" x2="44" y2="74" stroke="#9ca3af" stroke-width="1.6" stroke-dasharray="6 5"/><text x="50" y="78">y = x (mirror line)</text>
</g>
</g>
</svg>
"""),
("cos-inverse-graph", "Graph of y = cos⁻¹x (green): reflection of y = cos x on [0, π] (blue) in y = x. It decreases from (−1, π) to (1, 0); domain [−1, 1], range [0, π].", """
<svg viewBox="0 0 520 400" role="img" aria-labelledby="t-acos" xmlns="http://www.w3.org/2000/svg">
<title id="t-acos">Graphs of y = cos x on 0 to pi and y = inverse cosine x, reflected in y = x</title>
<defs><marker id="ax-acos" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<g stroke="#374151" stroke-width="1.4"><line x1="46" y1="290" x2="420" y2="290" marker-end="url(#ax-acos)"/><line x1="150" y1="384" x2="150" y2="36" marker-end="url(#ax-acos)"/></g>
<g stroke="#374151" stroke-width="1.2"><line x1="80" y1="286" x2="80" y2="294"/><line x1="220" y1="286" x2="220" y2="294"/><line x1="260" y1="286" x2="260" y2="294"/><line x1="370" y1="286" x2="370" y2="294"/>
<line x1="146" y1="70" x2="154" y2="70"/><line x1="146" y1="180" x2="154" y2="180"/><line x1="146" y1="220" x2="154" y2="220"/><line x1="146" y1="360" x2="154" y2="360"/></g>
<line x1="70" y1="370" x2="384" y2="56" stroke="#9ca3af" stroke-width="1.6" stroke-dasharray="6 5"/>
<g stroke="#cbd5e1" stroke-dasharray="3 3"><line x1="80" y1="70" x2="80" y2="290"/><line x1="80" y1="70" x2="150" y2="70"/><line x1="370" y1="290" x2="370" y2="360"/><line x1="150" y1="360" x2="370" y2="360"/></g>
<path d="M150.0 220.0 L155.5 220.2 L161.0 220.9 L166.5 221.9 L172.0 223.4 L177.5 225.3 L183.0 227.6 L188.5 230.3 L194.0 233.4 L199.5 236.8 L205.0 240.5 L210.5 244.5 L216.0 248.9 L221.5 253.4 L227.0 258.2 L232.5 263.2 L238.0 268.4 L243.5 273.7 L249.0 279.0 L254.5 284.5 L260.0 290.0 L265.5 295.5 L271.0 301.0 L276.4 306.3 L281.9 311.6 L287.4 316.8 L292.9 321.8 L298.4 326.6 L303.9 331.1 L309.4 335.5 L314.9 339.5 L320.4 343.2 L325.9 346.6 L331.4 349.7 L336.9 352.4 L342.4 354.7 L347.9 356.6 L353.4 358.1 L358.9 359.1 L364.4 359.8 L369.9 360.0" fill="none" stroke="#1d4ed8" stroke-width="2.6"/>
<path d="M220.0 290.0 L219.8 284.5 L219.1 279.0 L218.1 273.5 L216.6 268.0 L214.7 262.5 L212.4 257.0 L209.7 251.5 L206.6 246.0 L203.2 240.5 L199.5 235.0 L195.5 229.5 L191.1 224.0 L186.6 218.5 L181.8 213.0 L176.8 207.5 L171.6 202.0 L166.3 196.5 L161.0 191.0 L155.5 185.5 L150.0 180.0 L144.5 174.5 L139.0 169.0 L133.7 163.6 L128.4 158.1 L123.2 152.6 L118.2 147.1 L113.4 141.6 L108.9 136.1 L104.5 130.6 L100.5 125.1 L96.8 119.6 L93.4 114.1 L90.3 108.6 L87.6 103.1 L85.3 97.6 L83.4 92.1 L81.9 86.6 L80.9 81.1 L80.2 75.6 L80.0 70.1" fill="none" stroke="#15803d" stroke-width="2.6"/>
<g fill="#15803d"><circle cx="80" cy="70" r="4"/><circle cx="220" cy="290" r="4"/><circle cx="150" cy="180" r="3.5"/></g>
<g fill="#1d4ed8"><circle cx="150" cy="220" r="4"/><circle cx="370" cy="360" r="4"/></g>
<g font-size="12">
<text x="76" y="306" text-anchor="middle">−1</text><text x="224" y="306" text-anchor="middle">1</text><text x="262" y="280" text-anchor="middle">π/2</text><text x="370" y="280" text-anchor="middle">π</text>
<text x="158" y="74">π</text><text x="158" y="184">π/2</text><text x="142" y="224" text-anchor="end">1</text><text x="142" y="364" text-anchor="end">−1</text>
<text x="424" y="294">x</text><text x="156" y="44">y</text><text x="144" y="284" text-anchor="end">O</text>
</g>
<g font-size="12" font-weight="700"><text x="74" y="60" text-anchor="end" fill="#15803d">(−1, π)</text><text x="212" y="312" text-anchor="end" fill="#15803d">(1, 0)</text><text x="378" y="374" fill="#1d4ed8">(π, −1)</text></g>
<g font-size="13" font-weight="700"><text x="178" y="146" fill="#15803d">y = cos⁻¹x</text><text x="285" y="345" text-anchor="end" fill="#1d4ed8">y = cos x</text><text x="388" y="66" fill="#6b7280">y = x</text></g>
</g>
</svg>
"""),
("tan-cot-inverse-graphs", "Left: y = tan⁻¹x, increasing, between the asymptotes y = −π/2 and y = π/2. Right: y = cot⁻¹x, decreasing, between the asymptotes y = 0 and y = π. Both have domain R.", """
<svg viewBox="0 0 560 320" role="img" aria-labelledby="t-atan" xmlns="http://www.w3.org/2000/svg">
<title id="t-atan">Graphs of inverse tangent and inverse cotangent with their horizontal asymptotes</title>
<defs><marker id="ax-atan" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="140" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8">y = tan⁻¹x, range (−π/2, π/2)</text>
<g stroke="#374151" stroke-width="1.4"><line x1="14" y1="170" x2="268" y2="170" marker-end="url(#ax-atan)"/><line x1="140" y1="282" x2="140" y2="44" marker-end="url(#ax-atan)"/></g>
<g stroke="#b91c1c" stroke-width="1.5" stroke-dasharray="6 4"><line x1="18" y1="75.8" x2="262" y2="75.8"/><line x1="18" y1="264.2" x2="262" y2="264.2"/></g>
<path d="M23.0 251.1 L26.9 250.7 L30.8 250.2 L34.7 249.7 L38.6 249.2 L42.5 248.6 L46.4 248.0 L50.3 247.3 L54.2 246.6 L58.1 245.8 L62.0 244.9 L65.9 244.0 L69.8 243.0 L73.7 241.8 L77.6 240.6 L81.5 239.2 L85.4 237.6 L89.3 235.8 L93.2 233.8 L97.1 231.6 L101.0 229.0 L104.9 226.0 L108.8 222.6 L112.7 218.6 L116.6 214.0 L120.5 208.6 L124.4 202.4 L128.3 195.4 L132.2 187.5 L136.1 178.9 L140.0 170.0 L143.9 161.1 L147.8 152.5 L151.7 144.6 L155.6 137.6 L159.5 131.4 L163.4 126.0 L167.3 121.4 L171.2 117.4 L175.1 114.0 L179.0 111.0 L182.9 108.4 L186.8 106.2 L190.7 104.2 L194.6 102.4 L198.5 100.8 L202.4 99.4 L206.3 98.2 L210.2 97.0 L214.1 96.0 L218.0 95.1 L221.9 94.2 L225.8 93.4 L229.7 92.7 L233.6 92.0 L237.5 91.4 L241.4 90.8 L245.3 90.3 L249.2 89.8 L253.1 89.3 L257.0 88.9" fill="none" stroke="#1d4ed8" stroke-width="2.6"/>
<g font-size="12"><text x="134" y="70" text-anchor="end">π/2</text><text x="134" y="280" text-anchor="end">−π/2</text><text x="134" y="162" text-anchor="end">O</text><text x="262" y="186">x</text><text x="146" y="52">y</text></g>
<text x="20" y="300" font-size="12" fill="#b91c1c">asymptotes y = ±π/2 (never reached)</text>
<text x="420" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="#15803d">y = cot⁻¹x, range (0, π)</text>
<g stroke="#374151" stroke-width="1.4"><line x1="294" y1="250" x2="548" y2="250" marker-end="url(#ax-atan)"/><line x1="420" y1="282" x2="420" y2="40" marker-end="url(#ax-atan)"/></g>
<line x1="298" y1="61.5" x2="542" y2="61.5" stroke="#b91c1c" stroke-width="1.5" stroke-dasharray="6 4"/>
<line x1="416" y1="155.8" x2="424" y2="155.8" stroke="#374151" stroke-width="1.2"/>
<path d="M303.0 74.6 L306.9 75.1 L310.8 75.5 L314.7 76.0 L318.6 76.6 L322.5 77.1 L326.4 77.8 L330.3 78.4 L334.2 79.2 L338.1 79.9 L342.0 80.8 L345.9 81.8 L349.8 82.8 L353.7 83.9 L357.6 85.2 L361.5 86.6 L365.4 88.2 L369.3 89.9 L373.2 91.9 L377.1 94.2 L381.0 96.8 L384.9 99.8 L388.8 103.2 L392.7 107.2 L396.6 111.8 L400.5 117.1 L404.4 123.3 L408.3 130.4 L412.2 138.3 L416.1 146.8 L420.0 155.8 L423.9 164.7 L427.8 173.2 L431.7 181.1 L435.6 188.2 L439.5 194.4 L443.4 199.7 L447.3 204.3 L451.2 208.3 L455.1 211.7 L459.0 214.7 L462.9 217.3 L466.8 219.6 L470.7 221.6 L474.6 223.3 L478.5 224.9 L482.4 226.3 L486.3 227.6 L490.2 228.7 L494.1 229.8 L498.0 230.7 L501.9 231.6 L505.8 232.3 L509.7 233.1 L513.6 233.7 L517.5 234.4 L521.4 234.9 L525.3 235.5 L529.2 236.0 L533.1 236.4 L537.0 236.9" fill="none" stroke="#15803d" stroke-width="2.6"/>
<circle cx="420" cy="155.8" r="3.5" fill="#15803d"/>
<g font-size="12"><text x="414" y="56" text-anchor="end">π</text><text x="414" y="152" text-anchor="end">π/2</text><text x="414" y="266" text-anchor="end">O</text><text x="542" y="266">x</text><text x="426" y="48">y</text></g>
<text x="300" y="300" font-size="12" fill="#b91c1c">asymptotes y = π and y = 0</text>
</g>
</svg>
"""),
("principal-branches-circle", "Where the principal values lie. Left: sin⁻¹, tan⁻¹, cosec⁻¹ use the right half of the circle (−π/2 to π/2). Right: cos⁻¹, cot⁻¹, sec⁻¹ use the upper half (0 to π).", """
<svg viewBox="0 0 560 340" role="img" aria-labelledby="t-pvc" xmlns="http://www.w3.org/2000/svg">
<title id="t-pvc">Unit circles showing the principal value ranges of the inverse trigonometric functions</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="140" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8">sin⁻¹, tan⁻¹, cosec⁻¹</text>
<g stroke="#9ca3af" stroke-width="1.2"><line x1="40" y1="150" x2="240" y2="150"/><line x1="140" y1="50" x2="140" y2="250"/></g>
<circle cx="140" cy="150" r="80" fill="none" stroke="#cbd5e1" stroke-width="2"/>
<path d="M140 230 A80 80 0 0 0 140 70" fill="none" stroke="#1d4ed8" stroke-width="6" stroke-linecap="round"/>
<path d="M140 150 L140 70 A80 80 0 0 1 220 150 Z" fill="#1d4ed8" fill-opacity=".10"/>
<path d="M140 150 L220 150 A80 80 0 0 1 140 230 Z" fill="#b91c1c" fill-opacity=".10"/>
<g font-size="12.5"><text x="146" y="58">π/2</text><text x="146" y="246">−π/2</text><text x="230" y="146">0</text></g>
<g font-size="12" font-weight="700"><text x="168" y="124" fill="#1d4ed8">x &gt; 0</text><text x="168" y="186" fill="#b91c1c">x &lt; 0</text></g>
<g font-size="12.5"><text x="140" y="280" text-anchor="middle">x &gt; 0 → angle in (0, π/2]</text><text x="140" y="300" text-anchor="middle">x &lt; 0 → angle in [−π/2, 0)</text>
<text x="140" y="320" text-anchor="middle" fill="#6b7280">e.g. sin⁻¹(−½) = −π/6</text></g>
<text x="420" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="#15803d">cos⁻¹, cot⁻¹, sec⁻¹</text>
<g stroke="#9ca3af" stroke-width="1.2"><line x1="320" y1="150" x2="520" y2="150"/><line x1="420" y1="50" x2="420" y2="250"/></g>
<circle cx="420" cy="150" r="80" fill="none" stroke="#cbd5e1" stroke-width="2"/>
<path d="M500 150 A80 80 0 0 0 340 150" fill="none" stroke="#15803d" stroke-width="6" stroke-linecap="round"/>
<path d="M420 150 L500 150 A80 80 0 0 0 420 70 Z" fill="#15803d" fill-opacity=".10"/>
<path d="M420 150 L420 70 A80 80 0 0 0 340 150 Z" fill="#b91c1c" fill-opacity=".10"/>
<g font-size="12.5"><text x="426" y="58">π/2</text><text x="506" y="166">0</text><text x="334" y="166" text-anchor="end">π</text></g>
<g font-size="12" font-weight="700"><text x="446" y="132" fill="#15803d">x &gt; 0</text><text x="362" y="132" fill="#b91c1c">x &lt; 0</text></g>
<g font-size="12.5"><text x="420" y="280" text-anchor="middle">x &gt; 0 → angle in [0, π/2)</text><text x="420" y="300" text-anchor="middle">x &lt; 0 → angle in (π/2, π]</text>
<text x="420" y="320" text-anchor="middle" fill="#6b7280">e.g. cos⁻¹(−½) = 2π/3</text></g>
</g>
</svg>
"""),
],
"formulas": [
("Inverse of a function", "f⁻¹ exists only if f is a bijection; f(x) = y ⇔ f⁻¹(y) = x", "sin restricted to [−π/2, π/2] is a bijection onto [−1, 1]"),
("sin⁻¹x", "domain [−1, 1]; range [−π/2, π/2]", "sin⁻¹(−½) = −π/6"),
("cos⁻¹x", "domain [−1, 1]; range [0, π]", "cos⁻¹(−½) = 2π/3"),
("tan⁻¹x", "domain R; range (−π/2, π/2)", "tan⁻¹(−√3) = −π/3"),
("cot⁻¹x", "domain R; range (0, π)", "cot⁻¹(−1/√3) = 2π/3"),
("sec⁻¹x", "domain R − (−1, 1); range [0, π] − {π/2}", "sec⁻¹(−2) = 2π/3"),
("cosec⁻¹x", "domain R − (−1, 1); range [−π/2, π/2] − {0}", "cosec⁻¹(−√2) = −π/4"),
("Meaning of y = sin⁻¹x", "sin y = x and −π/2 ≤ y ≤ π/2 (similarly for the others)", "sin⁻¹(1/√2) = π/4, not 3π/4"),
("Composition (inner inverse)", "sin(sin⁻¹x) = x for x ∈ [−1, 1]; cos(cos⁻¹x) = x for x ∈ [−1, 1]", "sin(sin⁻¹ 0.3) = 0.3"),
("Composition (outer inverse)", "sin⁻¹(sin θ) = θ only if θ ∈ [−π/2, π/2]; cos⁻¹(cos θ) = θ only if θ ∈ [0, π]", "sin⁻¹(sin 2π/3) = π/3"),
("Graph of an inverse", "mirror image of the restricted graph in y = x", "(π/2, 1) on sin x ↔ (1, π/2) on sin⁻¹x"),
("Domain of sin⁻¹(u), cos⁻¹(u)", "need −1 ≤ u ≤ 1", "cos⁻¹(2x − 1): 0 ≤ x ≤ 1"),
],
"worked": [
("Find the principal value of sec⁻¹(−2). (1 mark)", """
<ol>
<li>Let y = sec⁻¹(−2), so sec y = −2, i.e. cos y = −½, with y ∈ [0, π] − {π/2}.</li>
<li>cos π/3 = ½. The ratio is negative, so y is in the second quadrant: y = π − π/3.</li>
</ol>
<p class="ans">sec⁻¹(−2) = <b>2π/3</b>.</p>
"""),
("Find the value of tan⁻¹√3 − sec⁻¹(−2). (1 mark)", """
<ol>
<li>tan⁻¹√3 = π/3, since tan π/3 = √3 and π/3 ∈ (−π/2, π/2).</li>
<li>sec⁻¹(−2) = 2π/3 (previous question).</li>
</ol>
<p class="ans">π/3 − 2π/3 = <b>−π/3</b>.</p>
"""),
("Find the value of sin⁻¹(sin 3π/5). (2 marks)", """
<ol>
<li>3π/5 = 108°, which is not in [−π/2, π/2], so the answer is <b>not</b> 3π/5.</li>
<li>Using sin(π − θ) = sin θ: sin 3π/5 = sin(π − 3π/5) = sin 2π/5.</li>
<li>2π/5 = 72° lies in [−π/2, π/2].</li>
</ol>
<p class="ans">sin⁻¹(sin 3π/5) = sin⁻¹(sin 2π/5) = <b>2π/5</b>.</p>
"""),
("Find the domain of f(x) = cos⁻¹(x² − 4). (2 marks)", """
<ol>
<li>cos⁻¹u is defined only for −1 ≤ u ≤ 1, so −1 ≤ x² − 4 ≤ 1.</li>
<li>Adding 4: 3 ≤ x² ≤ 5.</li>
<li>x² ≥ 3 gives x ≤ −√3 or x ≥ √3; x² ≤ 5 gives −√5 ≤ x ≤ √5.</li>
</ol>
<p class="ans">Domain = <b>[−√5, −√3] ∪ [√3, √5]</b>.</p>
"""),
("Evaluate tan⁻¹(1) + cos⁻¹(−½) + sin⁻¹(−½). (2 marks)", """
<ol>
<li>tan⁻¹(1) = π/4, since π/4 ∈ (−π/2, π/2).</li>
<li>cos⁻¹(−½): cos π/3 = ½, and a negative argument gives a second-quadrant angle, so cos⁻¹(−½) = π − π/3 = 2π/3.</li>
<li>sin⁻¹(−½): sin π/6 = ½, and a negative argument gives −π/6.</li>
<li>Sum = π/4 + 2π/3 − π/6 = (3π + 8π − 2π)/12 = 9π/12.</li>
</ol>
<p class="ans">= <b>3π/4</b>.</p>
"""),
("Find the value of sin(π/3 − sin⁻¹(−½)). (2 marks)", """
<ol>
<li>sin⁻¹(−½) = −π/6 (principal branch [−π/2, π/2]).</li>
<li>π/3 − (−π/6) = π/3 + π/6 = π/2.</li>
</ol>
<p class="ans">sin(π/2) = <b>1</b>.</p>
"""),
("Find the value of tan(sin⁻¹(3/5) + cot⁻¹(3/2)). (3 marks)", """
<ol>
<li>Let A = sin⁻¹(3/5), so sin A = 3/5 with A ∈ (0, π/2). In a right triangle with opposite 3 and hypotenuse 5, the adjacent side is √(25 − 9) = 4, so <b>tan A = 3/4</b>.</li>
<li>Let B = cot⁻¹(3/2), so cot B = 3/2 with B ∈ (0, π/2). Hence <b>tan B = 2/3</b>.</li>
<li>tan(A + B) = (tan A + tan B)/(1 − tan A tan B) = (3/4 + 2/3)/(1 − (3/4)(2/3)).</li>
<li>Numerator: 9/12 + 8/12 = 17/12. Denominator: 1 − 6/12 = 1/2.</li>
</ol>
<p class="ans">tan(A + B) = (17/12) ÷ (1/2) = <b>17/6</b>.</p>
"""),
("(a) Write the domain and the principal value branch of cos⁻¹x and draw its graph. (b) Find the values of cos⁻¹(cos 13π/6) and tan⁻¹(tan 7π/6). (c) Find the domain of sin⁻¹(2x − 1). (5 marks)", """
<ol>
<li><b>(a)</b> cos : [0, π] → [−1, 1] is a bijection, so cos⁻¹ : [−1, 1] → [0, π]. Domain [−1, 1], principal value branch [0, π]. Graph: reflect y = cos x (0 ≤ x ≤ π) in y = x; the curve decreases from (−1, π) through (0, π/2) to (1, 0) — see Fig. 2. Mark the end points and label the axes.</li>
<li><b>(b)</b> 13π/6 is not in [0, π]. Since cosine has period 2π, cos 13π/6 = cos(13π/6 − 2π) = cos π/6, and π/6 ∈ [0, π]. So cos⁻¹(cos 13π/6) = <b>π/6</b>.</li>
<li>7π/6 is not in (−π/2, π/2). Since tangent has period π, tan 7π/6 = tan(7π/6 − π) = tan π/6, and π/6 ∈ (−π/2, π/2). So tan⁻¹(tan 7π/6) = <b>π/6</b>.</li>
<li><b>(c)</b> sin⁻¹u needs −1 ≤ u ≤ 1: −1 ≤ 2x − 1 ≤ 1 ⇒ 0 ≤ 2x ≤ 2 ⇒ 0 ≤ x ≤ 1.</li>
</ol>
<p class="ans">(a) domain [−1, 1], range [0, π]; (b) π/6 and π/6; (c) domain <b>[0, 1]</b>.</p>
"""),
],
"mistakes": [
("Reading sin⁻¹x as a reciprocal", "sin⁻¹x = 1/sin x", "sin⁻¹x is an angle whose sine is x; 1/sin x is cosec x, written (sin x)⁻¹."),
("Wrong branch for a negative cosine", "cos⁻¹(−½) = −π/3", "cos⁻¹ values lie in [0, π]: cos⁻¹(−½) = π − π/3 = 2π/3."),
("Cancelling without checking the branch", "sin⁻¹(sin 2π/3) = 2π/3", "2π/3 ∉ [−π/2, π/2]; sin 2π/3 = sin π/3, so the answer is π/3."),
("Including excluded end points", "Range of tan⁻¹x is [−π/2, π/2].", "tan is undefined at ±π/2: range is the open interval (−π/2, π/2); cot⁻¹ range is (0, π)."),
("Wrong domain for sec⁻¹ and cosec⁻¹", "Domain of sec⁻¹x is [−1, 1].", "Domain is R − (−1, 1), i.e. |x| ≥ 1; sec⁻¹(½) is not defined."),
("Taking a non-principal angle", "tan⁻¹(−1) = 3π/4", "The principal value must be in (−π/2, π/2): tan⁻¹(−1) = −π/4."),
("Graph not reflected correctly", "Drawing sin⁻¹x over x from −π/2 to π/2.", "Interchange axes: the x-values of sin⁻¹x run from −1 to 1 and the y-values from −π/2 to π/2."),
],
"revision": [
"A function has an inverse only if it is one-one and onto; trig functions become bijections on restricted domains.",
"sin⁻¹x means the angle whose sine is x — not 1/sin x.",
"sin⁻¹: [−1, 1] → [−π/2, π/2].",
"cos⁻¹: [−1, 1] → [0, π].",
"tan⁻¹: R → (−π/2, π/2); cot⁻¹: R → (0, π) — open intervals.",
"sec⁻¹: R − (−1, 1) → [0, π] − {π/2}; cosec⁻¹: R − (−1, 1) → [−π/2, π/2] − {0}.",
"Right half of the circle: sin⁻¹, tan⁻¹, cosec⁻¹. Upper half: cos⁻¹, cot⁻¹, sec⁻¹.",
"Negative argument: sin⁻¹, tan⁻¹, cosec⁻¹ give −θ; cos⁻¹, sec⁻¹, cot⁻¹ give π − θ.",
"cos⁻¹(−½) = 2π/3, sin⁻¹(−½) = −π/6, tan⁻¹(−√3) = −π/3, cot⁻¹(−1/√3) = 2π/3.",
"sec⁻¹(−2) = 2π/3, cosec⁻¹(−√2) = −π/4, cos⁻¹(−1/√2) = 3π/4.",
"sin(sin⁻¹x) = x for x in [−1, 1]; sin⁻¹(sin θ) = θ only when θ is in [−π/2, π/2].",
"Move an angle into the branch: sin(π − θ) = sin θ, cos(2π − θ) = cos θ, tan(θ − π) = tan θ.",
"sin⁻¹(sin 2π/3) = π/3, tan⁻¹(tan 3π/4) = −π/4, cos⁻¹(cos 7π/6) = 5π/6.",
"The graph of an inverse is the reflection in y = x; tan⁻¹ has asymptotes y = ±π/2.",
"Domain of sin⁻¹(u) or cos⁻¹(u): solve −1 ≤ u ≤ 1.",
"tan(sin⁻¹ 3/5): draw a 3-4-5 triangle → 3/4.",
],
"practice": [
("cbse-class-12-maths-mock-papers.html", "Class 12 Maths mock papers"),
("formula-board/", "Formula Board revision cards"),
],
}
