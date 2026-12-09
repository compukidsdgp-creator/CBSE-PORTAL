"""Class 12 Mathematics — Chapter 6: Application of Derivatives (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "application-of-derivatives",
"class": "12", "subject": "Mathematics", "subject_slug": "maths", "number": 6,
"title": "Application of Derivatives",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-09",
"unit": "Unit III · Calculus",
"description": "CBSE Class 12 Maths Chapter 6 notes: rate of change of quantities, increasing and decreasing functions, critical points, local maxima and minima by the first and second derivative tests, absolute extreme values on a closed interval and optimisation word problems — with graphs, solved board questions and common mistakes.",
"glance": """
<p>Chapter 5 taught you how to differentiate; this chapter shows what the derivative <b>tells</b> you. dy/dx is the <b>rate</b> at which y changes with x, its <b>sign</b> says whether a function is rising or falling, and the points where it is zero are where peaks and valleys can occur. The chapter ends with real-life optimisation: the largest box, the least cost, the greatest area. Calculus (Unit III) carries 35 marks, and this chapter regularly supplies a 5-mark maxima–minima problem and a case-based question.</p>
<ul>
  <li>Related rates: find how fast area, volume or surface area changes, with correct units.</li>
  <li>Find the intervals on which a function is strictly increasing or strictly decreasing.</li>
  <li>Prove a function is increasing (or decreasing) on R or on a given interval.</li>
  <li>Find local maxima and minima by the first or second derivative test, with the local maximum/minimum values.</li>
  <li>Absolute maximum and minimum on a closed interval, and a 5-mark word problem (box, rectangle in a circle, cone, cylinder).</li>
</ul>
""",
"concepts": [
("Rate of change of quantities", """
<p>If y = f(x), then <b>dy/dx</b> measures how fast y changes per unit change in x, and <b>(dy/dx) at x = x₀</b> is the rate of change of y with respect to x at that instant. For example, the area of a circle is A = πr², so dA/dr = 2πr; at r = 5 cm the area is changing at 10π cm² per cm of radius.</p>
<p>When two quantities both change with <b>time t</b>, the chain rule links their rates:</p>
<p class="eq">dy/dt = (dy/dx) · (dx/dt) &nbsp;&nbsp; and &nbsp;&nbsp; dy/dx = (dy/dt) ÷ (dx/dt), provided dx/dt ≠ 0</p>
<p>The <b>sign</b> carries meaning: a positive rate means the quantity is increasing, a negative rate means it is decreasing. A leak that empties a tank gives dV/dt &lt; 0.</p>
<p><b>Units.</b> The unit of a rate is (unit of the top quantity) per (unit of the bottom quantity): cm²/s for area per second, cm³/s for volume per second. Always write the unit in the final answer; examiners deduct for it.</p>
<p><b>Marginal quantities.</b> In economics, if C(x) is the total cost and R(x) the total revenue of producing and selling x units, then the <b>marginal cost</b> MC = dC/dx and the <b>marginal revenue</b> MR = dR/dx — the instantaneous rate of change of cost or revenue with the number of units. For R(x) = 3x² + 36x + 5, MR = 6x + 36, so at x = 5 the marginal revenue is 66.</p>
"""),
("Solving a related-rates problem", """
<p>Board questions give one rate and ask for another. Use the same four steps every time:</p>
<ol>
  <li>Name the variables and write down the <b>given rate</b> (e.g. dr/dt = 0.7 cm/s) and the <b>required rate</b>.</li>
  <li>Write the <b>formula</b> that connects the quantities (A = πr², V = (4/3)πr³, V = x³, S = 6x², C = 2πr …). If there are extra variables, eliminate them first using the given relation (for a cone with h = r/2, write V in terms of r only).</li>
  <li><b>Differentiate both sides with respect to t</b>, using the chain rule.</li>
  <li><b>Only now</b> substitute the instantaneous values (r = 10 cm, x = 12 cm). Substituting before differentiating turns a variable into a constant and gives zero.</li>
</ol>
<p>Example: a balloon stays spherical. Since V = (4/3)πr³, dV/dt = 4πr² · dr/dt. If air is pumped in at 900 cm³/s, then when r = 15 cm, 900 = 4π(225) · dr/dt, so dr/dt = 1/π cm/s.</p>
"""),
("Increasing and decreasing functions", """
<p>Let I be an open interval in the domain of f. For any two points x₁ &lt; x₂ in I:</p>
<ul>
  <li>f is <b>increasing</b> on I if f(x₁) ≤ f(x₂), and <b>strictly increasing</b> if f(x₁) &lt; f(x₂).</li>
  <li>f is <b>decreasing</b> on I if f(x₁) ≥ f(x₂), and <b>strictly decreasing</b> if f(x₁) &gt; f(x₂).</li>
  <li>f is <b>constant</b> on I if f(x) = c for all x in I.</li>
</ul>
<p>A function is increasing (or decreasing) <b>at a point x₀</b> if there is an open interval around x₀ (a neighbourhood (x₀ − h, x₀ + h), h &gt; 0) on which it is increasing (or decreasing).</p>
<p>Graphically, a strictly increasing graph rises as you move to the right and a strictly decreasing graph falls (Fig. 1). For example f(x) = 7x − 3 is strictly increasing on R: if x₁ &lt; x₂ then 7x₁ − 3 &lt; 7x₂ − 3. The function x² is strictly decreasing on (−∞, 0) and strictly increasing on (0, ∞), so it is neither on the whole of R.</p>
"""),
("The derivative test for monotonicity", """
<p>The slope of the tangent tells us the direction of the graph. This is made precise in the following theorem, which you may quote in answers.</p>
<p><b>Theorem.</b> Let f be continuous on [a, b] and differentiable on (a, b). Then</p>
<ol>
  <li>f is <b>increasing</b> on [a, b] if f′(x) &gt; 0 for each x in (a, b);</li>
  <li>f is <b>decreasing</b> on [a, b] if f′(x) &lt; 0 for each x in (a, b);</li>
  <li>f is <b>constant</b> on [a, b] if f′(x) = 0 for each x in (a, b).</li>
</ol>
<p class="eq">f′(x) &gt; 0 ⇒ f strictly increasing &nbsp;&nbsp;&nbsp; f′(x) &lt; 0 ⇒ f strictly decreasing</p>
<p>The proof uses the mean value theorem: for x₁ &lt; x₂, f(x₂) − f(x₁) = f′(c)(x₂ − x₁) for some c between them, and the sign of f′(c) fixes the sign of the difference.</p>
<p><b>A zero at an isolated point does not spoil monotonicity.</b> f(x) = x³ has f′(x) = 3x² ≥ 0 and f′(0) = 0, yet x³ is strictly increasing on R, because f′ is zero only at the single point x = 0. Likewise x³ − 3x² + 3x − 100 has f′(x) = 3(x − 1)² ≥ 0 and is increasing on R. So the converse of the theorem fails: a strictly increasing function need not have f′ &gt; 0 everywhere.</p>
"""),
("Finding the intervals of increase and decrease", """
<p>Method for a question such as “Find the intervals in which f(x) = 2x³ − 3x² − 36x + 7 is strictly increasing or strictly decreasing.”</p>
<ol>
  <li>Differentiate and <b>factorise</b>: f′(x) = 6x² − 6x − 36 = 6(x − 3)(x + 2).</li>
  <li>Solve f′(x) = 0: x = −2 and x = 3. These points split the real line into (−∞, −2), (−2, 3) and (3, ∞).</li>
  <li>Test the sign of f′ in each interval (pick any point, or use the signs of the factors): f′ &gt; 0 on (−∞, −2), f′ &lt; 0 on (−2, 3), f′ &gt; 0 on (3, ∞).</li>
  <li>Conclude: f is strictly increasing on (−∞, −2) and (3, ∞), and strictly decreasing on (−2, 3). This is exactly the graph in Fig. 1.</li>
</ol>
<p>Write the answer with <b>open intervals</b> joined by “and” (or ∪), and show the sign table — it carries a mark.</p>
<p><b>Trigonometric example.</b> On [0, 2π], f(x) = sin x + cos x has f′(x) = cos x − sin x, which is zero where tan x = 1, i.e. at x = π/4 and 5π/4. Testing points gives f′ &gt; 0 on [0, π/4) and (5π/4, 2π], and f′ &lt; 0 on (π/4, 5π/4). So f is strictly increasing on [0, π/4) and (5π/4, 2π] and strictly decreasing on (π/4, 5π/4). For trigonometric functions always restrict to the interval given in the question.</p>
"""),
("Maximum and minimum values", """
<p>Let f be defined on an interval I.</p>
<ul>
  <li>f has a <b>maximum value</b> in I if there is a point c in I with f(c) ≥ f(x) for all x in I. Then f(c) is the maximum value and c is a <b>point of maxima</b>.</li>
  <li>f has a <b>minimum value</b> in I if there is c in I with f(c) ≤ f(x) for all x in I; c is a <b>point of minima</b>.</li>
  <li>Either is called an <b>extreme value</b>, and c a <b>point of extremum</b>.</li>
</ul>
<p>Not every function has them. f(x) = x² has minimum value 0 at x = 0 but no maximum on R. f(x) = |x| has minimum 0 at x = 0 and no maximum. f(x) = x on the open interval (0, 1) has <b>neither</b>: whatever value you choose, there is a larger and a smaller one still inside (0, 1). A monotonic function on a closed interval [a, b] takes its extreme values at the end points.</p>
<p><b>Local (relative) extrema.</b> c is a point of <b>local maximum</b> if there is h &gt; 0 such that f(c) ≥ f(x) for all x in (c − h, c + h); f(c) is then a local maximum value. A <b>local minimum</b> is defined in the same way with f(c) ≤ f(x). A local maximum is the top of a “hill” and need not be the greatest value overall (Fig. 3).</p>
"""),
("Critical points and the first derivative test", """
<p><b>Theorem.</b> If f has a local maximum or local minimum at an interior point c and f is differentiable at c, then <b>f′(c) = 0</b> (the tangent there is horizontal).</p>
<p>A point c in the domain where <b>f′(c) = 0 or f is not differentiable</b> is called a <b>critical point</b>. Extreme values can occur only at critical points (and, on a closed interval, at the end points). The converse is false: f′(c) = 0 does not guarantee an extremum — x³ has f′(0) = 0 but no maximum or minimum at 0. And |x| has a minimum at 0 although f′(0) does not exist.</p>
<p><b>First derivative test.</b> Let c be a critical point and f be continuous at c. Look at the sign of f′ as x moves from left to right through c (Fig. 2):</p>
<ul>
  <li>f′ changes from <b>+ to −</b>: c is a point of <b>local maximum</b>.</li>
  <li>f′ changes from <b>− to +</b>: c is a point of <b>local minimum</b>.</li>
  <li>f′ does <b>not change sign</b>: c is neither; such a point is called a <b>point of inflection</b>.</li>
</ul>
<p>The test works even where f′(c) does not exist, so use it for functions like |x|, or when the second derivative is awkward or zero.</p>
"""),
("The second derivative test", """
<p>Let f be twice differentiable at c with <b>f′(c) = 0</b>. Then</p>
<ul>
  <li><b>f″(c) &lt; 0</b> ⇒ c is a point of <b>local maximum</b> (the curve bends downward, like ∩), and f(c) is the local maximum value;</li>
  <li><b>f″(c) &gt; 0</b> ⇒ c is a point of <b>local minimum</b> (the curve bends upward, like ∪);</li>
  <li><b>f″(c) = 0</b> ⇒ the test <b>fails</b>; go back to the first derivative test.</li>
</ul>
<p class="eq">f′(c) = 0, f″(c) &lt; 0 ⇒ local max &nbsp;&nbsp;&nbsp; f′(c) = 0, f″(c) &gt; 0 ⇒ local min</p>
<p>Why the test can fail: x⁴, −x⁴ and x³ all have f′(0) = 0 and f″(0) = 0, but x⁴ has a minimum at 0, −x⁴ has a maximum and x³ has neither.</p>
<p><b>Working rule.</b> (i) Find f′(x) and solve f′(x) = 0. (ii) Find f″(x) and evaluate it at each critical point. (iii) Decide max or min from the sign. (iv) Substitute into f to get the local maximum or minimum <b>value</b> — questions usually ask for both the point and the value. For f(x) = x³ − 6x² + 9x + 15: f′ = 3(x − 1)(x − 3), f″ = 6x − 12; f″(1) = −6 &lt; 0 gives a local maximum value f(1) = 19, and f″(3) = 6 &gt; 0 gives a local minimum value f(3) = 15.</p>
"""),
("Absolute maximum and minimum on a closed interval", """
<p><b>Theorem.</b> A function continuous on a closed interval [a, b] always has an <b>absolute maximum</b> and an <b>absolute minimum</b> value on it. Each is attained either at a critical point inside (a, b) or at an end point a or b.</p>
<p><b>Working rule</b> (Fig. 3):</p>
<ol>
  <li>Find all critical points of f in (a, b).</li>
  <li>Evaluate f at each critical point <b>and</b> at both end points a and b.</li>
  <li>The largest of these values is the absolute maximum; the smallest is the absolute minimum.</li>
</ol>
<p>No derivative test is needed — just compare values. Example: f(x) = 3x⁴ − 8x³ + 12x² − 48x + 25 on [0, 3]. f′(x) = 12x³ − 24x² + 24x − 48 = 12(x − 2)(x² + 2), so the only critical point is x = 2 (x² + 2 is never zero). f(0) = 25, f(2) = −39, f(3) = 16. Absolute maximum <b>25 at x = 0</b>, absolute minimum <b>−39 at x = 2</b>.</p>
<p>An absolute extreme value may also be a local one (x = 2 above), and a local maximum may be smaller than the value at an end point.</p>
"""),
("Optimisation (word) problems", """
<p>The 5-mark question usually asks for the dimensions that make something as large or as small as possible. Follow this structure:</p>
<ol>
  <li>Draw a figure and name the variables (Fig. 4 for the open box).</li>
  <li>Write the quantity to be optimised (area, volume, cost, surface area) as a formula.</li>
  <li>Use the given condition (fixed perimeter, fixed volume, fixed sheet size, radius of a circle) to reduce it to <b>one variable</b>, and state the allowed range of that variable (e.g. 0 &lt; x &lt; 9).</li>
  <li>Differentiate, set the derivative to zero and solve. Reject values outside the allowed range.</li>
  <li>Confirm a maximum or minimum with the <b>second derivative</b> (or the first derivative test) — this step carries a mark.</li>
  <li>Answer the question actually asked: the dimensions, the maximum volume, or the proof of a stated relation.</li>
</ol>
<p><b>Useful trick.</b> If the expression contains a square root, optimise its square instead: A and A² are greatest at the same point when A &gt; 0. Also, to minimise the distance, minimise the square of the distance.</p>
<p>Standard results worth recognising: of all rectangles with a given perimeter the square has the greatest area; of all rectangles inscribed in a given circle the square has the greatest area; for an open box made from a square sheet of side a, the corner cut x = a/6 gives the greatest volume.</p>
<p><i>Syllabus note:</i> for 2026–27 the chapter covers rate of change, increasing/decreasing functions and maxima–minima (first derivative test motivated geometrically, second derivative test as a tool). Tangents and normals and approximations are not in the current syllabus.</p>
"""),
],
"diagrams": [
("increasing-decreasing", "y = 2x³ − 3x² − 36x + 7: increasing (green) where f′(x) > 0 and the tangent slopes upward, decreasing (red) where f′(x) < 0. The direction changes at x = −2 and x = 3, where f′ = 0.", """
<svg viewBox="0 0 560 360" role="img" aria-labelledby="t-incdec" xmlns="http://www.w3.org/2000/svg">
<title id="t-incdec">Graph of y = 2x³ − 3x² − 36x + 7: increasing where the tangent slopes upward, decreasing where it slopes downward</title>
<defs><marker id="ax-incdec" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<g stroke="#374151" stroke-width="1.4"><line x1="40" y1="151.4" x2="536" y2="151.4" marker-end="url(#ax-incdec)"/><line x1="248.6" y1="322" x2="248.6" y2="22" marker-end="url(#ax-incdec)"/></g>
<line x1="158.8" y1="56.7" x2="158.8" y2="151.4" stroke="#94a3b8" stroke-dasharray="4 4"/>
<line x1="383.3" y1="288.9" x2="383.3" y2="151.4" stroke="#94a3b8" stroke-dasharray="4 4"/>
<path d="M69.0 197.9 L71.2 190.2 L73.5 182.8 L75.7 175.6 L78.0 168.6 L80.2 161.9 L82.4 155.5 L84.7 149.2 L86.9 143.2 L89.2 137.5 L91.4 131.9 L93.7 126.6 L95.9 121.5 L98.2 116.6 L100.4 112.0 L102.7 107.5 L104.9 103.2 L107.1 99.2 L109.4 95.4 L111.6 91.7 L113.9 88.3 L116.1 85.0 L118.4 82.0 L120.6 79.1 L122.9 76.4 L125.1 74.0 L127.3 71.6 L129.6 69.5 L131.8 67.5 L134.1 65.8 L136.3 64.1 L138.6 62.7 L140.8 61.4 L143.1 60.3 L145.3 59.3 L147.6 58.5 L149.8 57.9 L152.0 57.4 L154.3 57.0 L156.5 56.8 L158.8 56.7" fill="none" stroke="#15803d" stroke-width="3"/>
<path d="M158.8 56.7 L162.5 56.9 L166.3 57.5 L170.0 58.4 L173.7 59.7 L177.5 61.3 L181.2 63.2 L185.0 65.5 L188.7 68.0 L192.4 70.8 L196.2 73.9 L199.9 77.3 L203.7 80.9 L207.4 84.7 L211.2 88.7 L214.9 93.0 L218.6 97.4 L222.4 102.1 L226.1 106.9 L229.9 111.8 L233.6 116.9 L237.3 122.1 L241.1 127.5 L244.8 132.9 L248.6 138.4 L252.3 144.0 L256.1 149.7 L259.8 155.4 L263.5 161.2 L267.3 167.0 L271.0 172.8 L274.8 178.6 L278.5 184.4 L282.2 190.1 L286.0 195.9 L289.7 201.5 L293.5 207.1 L297.2 212.7 L301.0 218.1 L304.7 223.5 L308.4 228.7 L312.2 233.8 L315.9 238.7 L319.7 243.5 L323.4 248.1 L327.1 252.6 L330.9 256.8 L334.6 260.9 L338.4 264.7 L342.1 268.3 L345.9 271.7 L349.6 274.8 L353.3 277.6 L357.1 280.1 L360.8 282.4 L364.6 284.3 L368.3 285.9 L372.0 287.2 L375.8 288.1 L379.5 288.7 L383.3 288.9" fill="none" stroke="#b91c1c" stroke-width="3"/>
<path d="M383.3 288.9 L386.1 288.7 L388.9 288.4 L391.7 287.9 L394.5 287.1 L397.3 286.0 L400.1 284.7 L402.9 283.2 L405.7 281.4 L408.5 279.4 L411.3 277.1 L414.1 274.5 L416.9 271.6 L419.7 268.5 L422.6 265.0 L425.4 261.3 L428.2 257.3 L431.0 253.0 L433.8 248.3 L436.6 243.4 L439.4 238.1 L442.2 232.5 L445.0 226.5 L447.8 220.3 L450.6 213.6 L453.4 206.7 L456.2 199.4 L459.0 191.7 L461.8 183.6 L464.6 175.2 L467.4 166.4 L470.3 157.3 L473.1 147.7 L475.9 137.8 L478.7 127.4 L481.5 116.7 L484.3 105.5 L487.1 94.0 L489.9 82.0 L492.7 69.6 L495.5 56.7" fill="none" stroke="#15803d" stroke-width="3"/>
<line x1="81.0" y1="151.4" x2="119.8" y2="72.5" stroke="#1d4ed8" stroke-width="2.4" stroke-dasharray="7 4"/><circle cx="100.4" cy="112.0" r="3" fill="#1d4ed8"/>
<line x1="247.2" y1="135.8" x2="294.9" y2="209.8" stroke="#1d4ed8" stroke-width="2.4" stroke-dasharray="7 4"/><circle cx="271.0" cy="172.8" r="3" fill="#1d4ed8"/>
<line x1="439.4" y1="243.4" x2="470.8" y2="161.2" stroke="#1d4ed8" stroke-width="2.4" stroke-dasharray="7 4"/><circle cx="455.1" cy="202.3" r="3" fill="#1d4ed8"/>
<circle cx="158.8" cy="56.7" r="4.5" fill="#1f2937"/>
<circle cx="383.3" cy="288.9" r="4.5" fill="#1f2937"/>
<g font-size="12.5">
<text x="158.8" y="44.7" text-anchor="middle">f′(−2) = 0</text>
<text x="383.3" y="308.9" text-anchor="middle">f′(3) = 0</text>
<text x="164.8" y="167.4" text-anchor="start">−2</text>
<text x="389.3" y="145.4" text-anchor="start">3</text>
<text x="242.6" y="167.4" text-anchor="end">O</text>
<text x="540.0" y="155.4" text-anchor="end">x</text>
<text x="256.6" y="32.0" text-anchor="start">y</text>
<text x="16.0" y="262.0" text-anchor="start" font-weight="700" fill="#15803d">f′(x) &gt; 0</text>
<text x="16.0" y="278.0" text-anchor="start" fill="#15803d">tangent slopes up</text>
<text x="286.0" y="166.0" text-anchor="start" font-weight="700" fill="#b91c1c">f′(x) &lt; 0</text>
<text x="286.0" y="182.0" text-anchor="start" fill="#b91c1c">tangent slopes down</text>
<text x="552.0" y="262.0" text-anchor="end" font-weight="700" fill="#15803d">f′(x) &gt; 0</text>
<text x="552.0" y="278.0" text-anchor="end" fill="#15803d">tangent slopes up</text>
<text x="100.0" y="346.0" text-anchor="middle" fill="#15803d" font-weight="700">increasing on (−∞, −2)</text>
<text x="268.0" y="346.0" text-anchor="middle" fill="#b91c1c" font-weight="700">decreasing on (−2, 3)</text>
<text x="460.0" y="346.0" text-anchor="middle" fill="#15803d" font-weight="700">increasing on (3, ∞)</text>
</g></g>
</svg>
"""),
("first-derivative-test", "First derivative test: a local minimum where f′ changes from − to +, a local maximum where it changes from + to −, and a point of inflection where f′ = 0 but keeps the same sign.", """
<svg viewBox="0 0 560 390" role="img" aria-labelledby="t-fdt" xmlns="http://www.w3.org/2000/svg">
<title id="t-fdt">First derivative test: f′ changes sign from minus to plus at a local minimum, from plus to minus at a local maximum, and does not change sign at a point of inflection</title>
<defs><marker id="ax-fdt" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<g stroke="#374151" stroke-width="1.4"><line x1="30" y1="179.1" x2="546" y2="179.1" marker-end="url(#ax-fdt)"/><line x1="267.2" y1="300" x2="267.2" y2="24" marker-end="url(#ax-fdt)"/></g>
<line x1="124.5" y1="267.5" x2="124.5" y2="179.1" stroke="#94a3b8" stroke-dasharray="4 4"/>
<line x1="409.9" y1="147.1" x2="409.9" y2="179.1" stroke="#94a3b8" stroke-dasharray="4 4"/>
<path d="M71.1 66.5 L73.8 89.9 L76.4 111.4 L79.1 131.2 L81.7 149.3 L84.4 165.8 L87.0 180.8 L89.7 194.3 L92.3 206.5 L95.0 217.3 L97.6 226.9 L100.3 235.3 L102.9 242.5 L105.6 248.8 L108.3 254.0 L110.9 258.3 L113.6 261.7 L116.2 264.3 L118.9 266.1 L121.5 267.1 L124.2 267.5 L126.8 267.3 L129.5 266.5 L132.1 265.1 L134.8 263.3 L137.4 261.0 L140.1 258.2 L142.7 255.1 L145.4 251.7 L148.1 247.9 L150.7 243.9 L153.4 239.6 L156.0 235.1 L158.7 230.5 L161.3 225.7 L164.0 220.7 L166.6 215.7 L169.3 210.6 L171.9 205.4 L174.6 200.2 L177.2 195.0 L179.9 189.8 L182.5 184.7 L185.2 179.5 L187.8 174.5 L190.5 169.5 L193.2 164.6 L195.8 159.8 L198.5 155.2 L201.1 150.7 L203.8 146.3 L206.4 142.0 L209.1 137.9 L211.7 134.0 L214.4 130.2 L217.0 126.6 L219.7 123.2 L222.3 120.0 L225.0 117.0 L227.6 114.2 L230.3 111.5 L233.0 109.1 L235.6 106.8 L238.3 104.7 L240.9 102.9 L243.6 101.2 L246.2 99.7 L248.9 98.4 L251.5 97.3 L254.2 96.4 L256.8 95.7 L259.5 95.1 L262.1 94.7 L264.8 94.5 L267.4 94.4 L270.1 94.5 L272.7 94.8 L275.4 95.2 L278.1 95.7 L280.7 96.3 L283.4 97.1 L286.0 98.0 L288.7 99.0 L291.3 100.1 L294.0 101.3 L296.6 102.6 L299.3 103.9 L301.9 105.4 L304.6 106.8 L307.2 108.4 L309.9 110.0 L312.5 111.6 L315.2 113.2 L317.8 114.9 L320.5 116.6 L323.2 118.3 L325.8 120.0 L328.5 121.7 L331.1 123.3 L333.8 125.0 L336.4 126.6 L339.1 128.2 L341.7 129.7 L344.4 131.2 L347.0 132.7 L349.7 134.1 L352.3 135.4 L355.0 136.7 L357.6 137.9 L360.3 139.0 L363.0 140.0 L365.6 141.0 L368.3 141.9 L370.9 142.7 L373.6 143.5 L376.2 144.2 L378.9 144.8 L381.5 145.3 L384.2 145.7 L386.8 146.1 L389.5 146.4 L392.1 146.6 L394.8 146.8 L397.4 146.9 L400.1 147.0 L402.7 147.1 L405.4 147.1 L408.1 147.1 L410.7 147.1 L413.4 147.1 L416.0 147.2 L418.7 147.2 L421.3 147.3 L424.0 147.5 L426.6 147.7 L429.3 148.0 L431.9 148.4 L434.6 149.0 L437.2 149.7 L439.9 150.6 L442.5 151.7 L445.2 153.1 L447.8 154.6 L450.5 156.5 L453.2 158.6 L455.8 161.1 L458.5 164.0 L461.1 167.3 L463.8 171.0 L466.4 175.1 L469.1 179.8 L471.7 185.0 L474.4 190.8 L477.0 197.3 L479.7 204.4 L482.3 212.2 L485.0 220.8 L487.6 230.2 L490.3 240.4 L493.0 251.6 L495.6 263.7" fill="none" stroke="#1d4ed8" stroke-width="3"/>
<line x1="92.5" y1="267.5" x2="156.5" y2="267.5" stroke="#b91c1c" stroke-width="2" stroke-dasharray="5 3"/><circle cx="124.5" cy="267.5" r="4.5" fill="#b91c1c"/>
<line x1="235.2" y1="94.4" x2="299.2" y2="94.4" stroke="#15803d" stroke-width="2" stroke-dasharray="5 3"/><circle cx="267.2" cy="94.4" r="4.5" fill="#15803d"/>
<line x1="377.9" y1="147.1" x2="441.9" y2="147.1" stroke="#7c3aed" stroke-width="2" stroke-dasharray="5 3"/><circle cx="409.9" cy="147.1" r="4.5" fill="#7c3aed"/>
<g font-size="12.5">
<text x="124.5" y="289.5" text-anchor="middle" font-weight="700" fill="#b91c1c">Local minimum</text>
<text x="124.5" y="305.5" text-anchor="middle" fill="#b91c1c">f′ changes − to +</text>
<text x="277.2" y="70.4" text-anchor="start" font-weight="700" fill="#15803d">Local maximum</text>
<text x="277.2" y="85.4" text-anchor="start" fill="#15803d">f′ changes + to −</text>
<text x="548.0" y="103.1" text-anchor="end" font-weight="700" fill="#7c3aed">Point of inflection</text>
<text x="548.0" y="119.1" text-anchor="end" fill="#7c3aed">f′ = 0, no sign change</text>
<text x="261.2" y="195.1" text-anchor="end">O</text>
<text x="540.0" y="171.1" text-anchor="end">x</text>
<text x="275.2" y="32.0" text-anchor="start">y</text>
<text x="124.5" y="173.1" text-anchor="middle">−2</text>
<text x="413.9" y="195.1" text-anchor="start">2</text>
</g>
<line x1="60" y1="330" x2="510" y2="330" stroke="#374151" stroke-width="1.4"/>
<text x="20" y="335" font-size="12.5" font-weight="700">f′:</text>
<line x1="124.5" y1="323" x2="124.5" y2="337" stroke="#374151" stroke-width="1.4"/><text x="124.5" y="354.0" text-anchor="middle" font-size="12">x = −2</text>
<line x1="267.2" y1="323" x2="267.2" y2="337" stroke="#374151" stroke-width="1.4"/><text x="267.2" y="354.0" text-anchor="middle" font-size="12">x = 0</text>
<line x1="409.9" y1="323" x2="409.9" y2="337" stroke="#374151" stroke-width="1.4"/><text x="409.9" y="354.0" text-anchor="middle" font-size="12">x = 2</text>
<text x="92.2" y="322.0" text-anchor="middle" font-size="20" font-weight="700" fill="#b91c1c">−</text>
<text x="195.8" y="322.0" text-anchor="middle" font-size="20" font-weight="700" fill="#15803d">+</text>
<text x="338.5" y="322.0" text-anchor="middle" font-size="20" font-weight="700" fill="#b91c1c">−</text>
<text x="463.4" y="322.0" text-anchor="middle" font-size="20" font-weight="700" fill="#b91c1c">−</text>
<text x="280.0" y="380.0" text-anchor="middle" font-size="12.5" fill="#374151">f′(x) = −x(x + 2)(x − 2)²</text>
</g>
</svg>
"""),
("absolute-extrema", "On a closed interval [a, b] the absolute maximum and minimum may occur at the end points, not at the local maximum or minimum. Compare f at the critical points and at a and b.", """
<svg viewBox="0 0 560 340" role="img" aria-labelledby="t-abs" xmlns="http://www.w3.org/2000/svg">
<title id="t-abs">Local and absolute extreme values of a continuous function on a closed interval from a to b</title>
<defs><marker id="ax-abs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<g stroke="#374151" stroke-width="1.4"><line x1="30" y1="191.0" x2="546" y2="191.0" marker-end="url(#ax-abs)"/><line x1="140.5" y1="312" x2="140.5" y2="24" marker-end="url(#ax-abs)"/></g>
<line x1="101.2" y1="276.9" x2="101.2" y2="191.0" stroke="#94a3b8" stroke-dasharray="4 4"/>
<line x1="470.9" y1="72.7" x2="470.9" y2="191.0" stroke="#94a3b8" stroke-dasharray="4 4"/>
<path d="M101.2 276.9 L104.3 266.8 L107.4 257.0 L110.4 247.6 L113.5 238.6 L116.6 229.9 L119.7 221.6 L122.8 213.6 L125.8 206.0 L128.9 198.7 L132.0 191.8 L135.1 185.1 L138.2 178.8 L141.3 172.8 L144.3 167.1 L147.4 161.7 L150.5 156.7 L153.6 151.8 L156.7 147.3 L159.7 143.1 L162.8 139.1 L165.9 135.4 L169.0 132.0 L172.1 128.8 L175.1 125.8 L178.2 123.1 L181.3 120.6 L184.4 118.4 L187.5 116.4 L190.6 114.6 L193.6 113.0 L196.7 111.6 L199.8 110.4 L202.9 109.4 L206.0 108.6 L209.0 108.0 L212.1 107.5 L215.2 107.2 L218.3 107.1 L221.4 107.1 L224.4 107.3 L227.5 107.6 L230.6 108.1 L233.7 108.7 L236.8 109.4 L239.8 110.3 L242.9 111.2 L246.0 112.3 L249.1 113.4 L252.2 114.7 L255.3 116.1 L258.3 117.5 L261.4 119.0 L264.5 120.6 L267.6 122.2 L270.7 123.9 L273.7 125.7 L276.8 127.5 L279.9 129.4 L283.0 131.2 L286.1 133.2 L289.1 135.1 L292.2 137.0 L295.3 139.0 L298.4 141.0 L301.5 142.9 L304.6 144.9 L307.6 146.9 L310.7 148.8 L313.8 150.7 L316.9 152.6 L320.0 154.4 L323.0 156.2 L326.1 157.9 L329.2 159.6 L332.3 161.3 L335.4 162.8 L338.4 164.3 L341.5 165.7 L344.6 167.0 L347.7 168.3 L350.8 169.4 L353.9 170.4 L356.9 171.3 L360.0 172.1 L363.1 172.8 L366.2 173.4 L369.3 173.8 L372.3 174.1 L375.4 174.2 L378.5 174.2 L381.6 174.0 L384.7 173.6 L387.7 173.1 L390.8 172.4 L393.9 171.6 L397.0 170.5 L400.1 169.2 L403.1 167.8 L406.2 166.1 L409.3 164.2 L412.4 162.1 L415.5 159.8 L418.6 157.3 L421.6 154.5 L424.7 151.5 L427.8 148.2 L430.9 144.6 L434.0 140.9 L437.0 136.8 L440.1 132.5 L443.2 127.8 L446.3 122.9 L449.4 117.7 L452.4 112.3 L455.5 106.5 L458.6 100.4 L461.7 93.9 L464.8 87.2 L467.9 80.1 L470.9 72.7" fill="none" stroke="#1d4ed8" stroke-width="3"/>
<circle cx="101.2" cy="276.9" r="5" fill="#b91c1c"/>
<circle cx="219.2" cy="107.1" r="5" fill="#15803d"/>
<circle cx="376.5" cy="174.2" r="5" fill="#ea580c"/>
<circle cx="470.9" cy="72.7" r="5" fill="#7c3aed"/>
<g font-size="12.5">
<text x="113.2" y="280.9" text-anchor="start" font-weight="700" fill="#b91c1c" stroke="#fff" stroke-width="4" paint-order="stroke">Absolute minimum</text>
<text x="113.2" y="296.9" text-anchor="start" fill="#b91c1c" stroke="#fff" stroke-width="4" paint-order="stroke">at the end point x = a</text>
<text x="219.2" y="81.1" text-anchor="middle" font-weight="700" fill="#15803d">Local maximum</text>
<text x="219.2" y="96.1" text-anchor="middle" fill="#15803d">(not the greatest value)</text>
<text x="376.5" y="213.0" text-anchor="middle" font-weight="700" fill="#ea580c">Local minimum</text>
<text x="458.9" y="48.7" text-anchor="end" font-weight="700" fill="#7c3aed">Absolute maximum</text>
<text x="458.9" y="63.7" text-anchor="end" fill="#7c3aed">at the end point x = b</text>
<text x="97.2" y="185.0" text-anchor="end" font-weight="700">a</text>
<text x="476.9" y="207.0" text-anchor="start" font-weight="700">b</text>
<text x="146.5" y="207.0" text-anchor="start">O</text>
<text x="540.0" y="183.0" text-anchor="end">x</text>
<text x="148.5" y="32.0" text-anchor="start">y</text>
<text x="280.0" y="332.0" text-anchor="middle" font-size="12" fill="#374151">Check f at the critical points AND at both end points; the largest is the absolute maximum.</text>
</g></g>
</svg>
"""),
("open-box", "Open box from a square sheet of side 18 cm: cut squares of side x from the corners and fold up. Volume V = x(18 − 2x)², which is greatest at x = 3 cm.", """
<svg viewBox="0 0 560 300" role="img" aria-labelledby="t-box" xmlns="http://www.w3.org/2000/svg">
<title id="t-box">A square sheet of side 18 centimetres with equal squares of side x cut from each corner, folded into an open box</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<rect x="40" y="50" width="200" height="200" fill="#eff6ff" stroke="#1e3a8a" stroke-width="2"/>
<rect x="40" y="50" width="40" height="40" fill="#fecaca" stroke="#b91c1c" stroke-width="1.5"/>
<rect x="200" y="50" width="40" height="40" fill="#fecaca" stroke="#b91c1c" stroke-width="1.5"/>
<rect x="40" y="210" width="40" height="40" fill="#fecaca" stroke="#b91c1c" stroke-width="1.5"/>
<rect x="200" y="210" width="40" height="40" fill="#fecaca" stroke="#b91c1c" stroke-width="1.5"/>
<g stroke="#1e3a8a" stroke-width="1.3" stroke-dasharray="6 4"><line x1="80" y1="90" x2="200" y2="90"/><line x1="80" y1="210" x2="200" y2="210"/><line x1="80" y1="90" x2="80" y2="210"/><line x1="200" y1="90" x2="200" y2="210"/></g>
<g font-size="12.5">
<text x="140.0" y="38.0" text-anchor="middle" font-weight="700">18 cm</text>
<text x="60.0" y="75.0" text-anchor="middle" font-weight="700" fill="#b91c1c">x</text>
<text x="32.0" y="75.0" text-anchor="end" font-weight="700" fill="#b91c1c">x</text>
<text x="140.0" y="136.0" text-anchor="middle" fill="#1e3a8a">base</text>
<text x="140.0" y="152.0" text-anchor="middle" fill="#1e3a8a">(18 − 2x)</text>
<text x="140.0" y="168.0" text-anchor="middle" fill="#1e3a8a">by (18 − 2x)</text>
<text x="140.0" y="272.0" text-anchor="middle">cut a square of side x from each corner;</text>
<text x="140.0" y="288.0" text-anchor="middle">fold up along the dashed lines</text>
</g>
<defs><marker id="ar-box" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#6b7280"/></marker></defs>
<line x1="262" y1="150" x2="306" y2="150" stroke="#6b7280" stroke-width="2.5" marker-end="url(#ar-box)"/>
<polygon points="386,108 526,108 526,156 386,156" fill="#dbeafe" stroke="#1e3a8a" stroke-width="1.2" stroke-dasharray="4 3"/>
<polygon points="470,150 526,108 526,156 470,198" fill="#bfdbfe" stroke="#1e3a8a" stroke-width="2"/>
<polygon points="330,150 386,108 386,156 330,198" fill="#c7dcfa" stroke="#1e3a8a" stroke-width="1.2" stroke-dasharray="4 3"/>
<polygon points="330,150 470,150 470,198 330,198" fill="#93c5fd" fill-opacity=".85" stroke="#1e3a8a" stroke-width="2"/>
<polygon points="330,150 470,150 526,108 386,108" fill="none" stroke="#1e3a8a" stroke-width="2"/>
<g font-size="12.5">
<text x="400.0" y="218.0" text-anchor="middle" font-weight="700">18 − 2x</text>
<text x="322.0" y="179.0" text-anchor="end" font-weight="700" fill="#b91c1c">x</text>
<text x="508.0" y="195.0" text-anchor="start" font-weight="700">18 − 2x</text>
<text x="428.0" y="96.0" text-anchor="middle" fill="#6b7280">open top</text>
<text x="428.0" y="254.0" text-anchor="middle" font-weight="700" fill="#1e3a8a">V = x(18 − 2x)²,  0 &lt; x &lt; 9</text>
</g></g>
</svg>
"""),
],
"formulas": [
("Rate of change", "dy/dx at x = x₀ is the rate of change of y with respect to x at x₀", "A = πr² ⇒ dA/dr = 2πr = 10π at r = 5"),
("Related rates (chain rule)", "dy/dt = (dy/dx)(dx/dt); dy/dx = (dy/dt)/(dx/dt)", "V = (4/3)πr³ ⇒ dV/dt = 4πr² dr/dt"),
("Marginal cost / revenue", "MC = dC/dx, MR = dR/dx", "R = 3x² + 36x + 5 ⇒ MR(5) = 66"),
("Strictly increasing", "f′(x) > 0 on (a, b) (f continuous on [a, b])", "7x − 3: f′ = 7 > 0"),
("Strictly decreasing", "f′(x) < 0 on (a, b)", "x² on (−∞, 0): f′ = 2x < 0"),
("Constant", "f′(x) = 0 on (a, b)", "f(x) = 5"),
("Critical point", "f′(c) = 0 or f′(c) does not exist", "|x| at 0; x³ − 3x at ±1"),
("First derivative test", "f′: + → − local max; − → + local min; no change: inflection", "x³ at 0: inflection"),
("Second derivative test", "f′(c) = 0 and f″(c) < 0 ⇒ max; f″(c) > 0 ⇒ min; f″(c) = 0 ⇒ test fails", "x³ − 6x² + 9x + 15: max at 1, min at 3"),
("Absolute extrema on [a, b]", "largest / smallest of f(critical points), f(a), f(b)", "3x⁴ − 8x³ + 12x² − 48x + 25 on [0, 3]: max 25, min −39"),
("Mensuration for rates", "circle A = πr², C = 2πr; sphere V = (4/3)πr³, S = 4πr²; cube V = x³, S = 6x²", "cone V = (1/3)πr²h; cylinder V = πr²h"),
("Open box from square sheet a", "V = x(a − 2x)², 0 < x < a/2; max at x = a/6", "a = 18 ⇒ x = 3, V = 432 cm³"),
],
"worked": [
("The radius of a circle is increasing at 0.7 cm/s. Find the rate of increase of its circumference. (1 mark)", """
<ol>
<li>C = 2πr, so dC/dt = 2π · dr/dt.</li>
<li>dC/dt = 2π × 0.7.</li>
</ol>
<p class="ans">dC/dt = <b>1.4π cm/s</b> (independent of the radius).</p>
"""),
("Show that f(x) = x³ − 3x² + 3x − 100 is increasing on R. (2 marks)", """
<ol>
<li>f′(x) = 3x² − 6x + 3 = 3(x² − 2x + 1) = 3(x − 1)².</li>
<li>A square is never negative, so f′(x) ≥ 0 for all real x, and f′(x) = 0 only at the single point x = 1.</li>
</ol>
<p class="ans">Hence f is <b>increasing on R</b> (in fact strictly increasing, since f′ vanishes only at an isolated point).</p>
"""),
("The volume of a cube is increasing at 8 cm³/s. How fast is its surface area increasing when the edge is 12 cm? (3 marks)", """
<ol>
<li>Let the edge be x. V = x³ ⇒ dV/dt = 3x² · dx/dt.</li>
<li>At x = 12: 8 = 3(144) · dx/dt ⇒ dx/dt = 8/432 = <b>1/54 cm/s</b>.</li>
<li>S = 6x² ⇒ dS/dt = 12x · dx/dt.</li>
<li>dS/dt = 12 × 12 × 1/54 = 144/54.</li>
</ol>
<p class="ans">dS/dt = <b>8/3 cm²/s</b> (≈ 2.67 cm²/s).</p>
"""),
("Find the intervals in which f(x) = 2x³ − 3x² − 36x + 7 is (a) strictly increasing, (b) strictly decreasing. (3 marks)", """
<ol>
<li>f′(x) = 6x² − 6x − 36 = 6(x² − x − 6) = 6(x − 3)(x + 2).</li>
<li>f′(x) = 0 ⇒ x = −2, 3. These divide R into (−∞, −2), (−2, 3), (3, ∞).</li>
<li>Sign of f′: on (−∞, −2) both factors negative ⇒ f′ &gt; 0; on (−2, 3) (x − 3) &lt; 0, (x + 2) &gt; 0 ⇒ f′ &lt; 0; on (3, ∞) both positive ⇒ f′ &gt; 0.</li>
</ol>
<p class="ans">(a) Strictly increasing on <b>(−∞, −2) ∪ (3, ∞)</b>; (b) strictly decreasing on <b>(−2, 3)</b>.</p>
"""),
("Find the local maximum and local minimum values of f(x) = x³ − 6x² + 9x + 15. (3 marks)", """
<ol>
<li>f′(x) = 3x² − 12x + 9 = 3(x − 1)(x − 3). f′(x) = 0 ⇒ x = 1 or x = 3.</li>
<li>f″(x) = 6x − 12.</li>
<li>f″(1) = −6 &lt; 0 ⇒ local maximum at x = 1; f(1) = 1 − 6 + 9 + 15 = 19.</li>
<li>f″(3) = 6 &gt; 0 ⇒ local minimum at x = 3; f(3) = 27 − 54 + 27 + 15 = 15.</li>
</ol>
<p class="ans">Local maximum value <b>19 at x = 1</b>; local minimum value <b>15 at x = 3</b>.</p>
"""),
("Find the absolute maximum and absolute minimum values of f(x) = 2x³ − 15x² + 36x + 1 on [1, 5]. (3 marks)", """
<ol>
<li>f′(x) = 6x² − 30x + 36 = 6(x − 2)(x − 3). Critical points in (1, 5): x = 2, 3.</li>
<li>Values: f(1) = 2 − 15 + 36 + 1 = 24; f(2) = 16 − 60 + 72 + 1 = 29; f(3) = 54 − 135 + 108 + 1 = 28; f(5) = 250 − 375 + 180 + 1 = 56.</li>
<li>Compare: largest 56, smallest 24.</li>
</ol>
<p class="ans">Absolute maximum <b>56 at x = 5</b>; absolute minimum <b>24 at x = 1</b> — both at the end points.</p>
"""),
("A square tin sheet of side 18 cm is to be made into a box without a top by cutting equal squares from each corner and folding up the flaps. What should be the side of the square cut off so that the volume of the box is maximum? Find the maximum volume. (5 marks)", """
<ol>
<li>Let the side of each square cut off be x cm (Fig. 4). The box has base (18 − 2x) by (18 − 2x) and height x, with 0 &lt; x &lt; 9.</li>
<li>Volume V(x) = x(18 − 2x)².</li>
<li>V′(x) = (18 − 2x)² + x · 2(18 − 2x)(−2) = (18 − 2x)(18 − 2x − 4x) = (18 − 2x)(18 − 6x) = 12(x − 9)(x − 3).</li>
<li>V′(x) = 0 ⇒ x = 9 or x = 3. x = 9 makes the base zero (outside 0 &lt; x &lt; 9), so x = 3.</li>
<li>V″(x) = 24x − 144 (from V′ = 12x² − 144x + 324). V″(3) = 72 − 144 = −72 &lt; 0, so V is maximum at x = 3.</li>
<li>Maximum volume = 3 × (18 − 6)² = 3 × 144 = 432.</li>
</ol>
<p class="ans">Cut squares of side <b>3 cm</b>; maximum volume = <b>432 cm³</b>.</p>
"""),
("Show that of all the rectangles inscribed in a given fixed circle, the square has the maximum area. (5 marks)", """
<ol>
<li>Let the circle have radius a, and the rectangle have sides x and y. Its diagonal is a diameter, so x² + y² = (2a)² ⇒ y = √(4a² − x²), with 0 &lt; x &lt; 2a.</li>
<li>Area A = x√(4a² − x²). Since A &gt; 0, A is greatest when S = A² = x²(4a² − x²) = 4a²x² − x⁴ is greatest.</li>
<li>dS/dx = 8a²x − 4x³ = 4x(2a² − x²). dS/dx = 0 ⇒ x² = 2a² ⇒ x = √2 a (x &gt; 0).</li>
<li>d²S/dx² = 8a² − 12x². At x² = 2a²: 8a² − 24a² = −16a² &lt; 0, so S (and hence A) is maximum.</li>
<li>Then y = √(4a² − 2a²) = √2 a = x.</li>
</ol>
<p class="ans">At maximum area x = y = √2 a, so the rectangle is a <b>square</b> (maximum area 2a²). Hence proved.</p>
"""),
],
"mistakes": [
("Substituting too early in related rates", "Putting r = 10 into V = (4/3)πr³ and then differentiating, getting dV/dt = 0.", "Differentiate with respect to t first, then substitute the instantaneous values."),
("Missing or wrong units", "dS/dt = 8/3 (no unit), or cm³/s for a rate of area.", "Area per second: cm²/s; volume per second: cm³/s; write the unit every time."),
("Assuming f′(c) = 0 always gives an extremum", "“f′(0) = 0, so x³ has a maximum or minimum at 0.”", "Check the sign change (or f″). x³ has a point of inflection at 0."),
("Forgetting the end points", "Absolute max of 2x³ − 15x² + 36x + 1 on [1, 5] is 29 (at x = 2).", "Also evaluate f(1) = 24 and f(5) = 56; the absolute maximum is 56."),
("Giving the point instead of the value", "“The local maximum value is x = 1.”", "x = 1 is the point of local maximum; the local maximum value is f(1) = 19."),
("Concluding from f″(c) = 0", "“f″(0) = 0, so there is no maximum or minimum.”", "The second derivative test fails; use the first derivative test (x⁴ has a minimum at 0)."),
("Skipping the max/min check in word problems", "Stopping at x = 3 from V′ = 0 without justification.", "Show V″(3) < 0 (or the sign change of V′) and reject values outside the allowed range."),
],
"revision": [
"dy/dx is the rate of change of y with respect to x; dy/dt = (dy/dx)(dx/dt).",
"Related rates: write the formula, differentiate w.r.t. t, then substitute values.",
"Positive rate = increasing quantity; negative rate = decreasing; always give units.",
"Marginal cost = dC/dx; marginal revenue = dR/dx.",
"f′ > 0 on (a, b) ⇒ strictly increasing; f′ < 0 ⇒ strictly decreasing; f′ = 0 ⇒ constant.",
"x³ is strictly increasing on R even though f′(0) = 0 (an isolated zero is fine).",
"Intervals: factorise f′, solve f′ = 0, make a sign table, write open intervals.",
"Critical point: f′(c) = 0 or f′(c) does not exist.",
"First derivative test: + to − ⇒ local max; − to + ⇒ local min; no change ⇒ inflection.",
"Second derivative test: f″(c) < 0 ⇒ max; f″(c) > 0 ⇒ min; f″(c) = 0 ⇒ test fails.",
"A local maximum value can be smaller than a local minimum value elsewhere.",
"On [a, b], a continuous f has both an absolute max and min: check critical points and end points.",
"Optimise A² (or distance²) instead of A when there is a square root.",
"Open box from a square sheet of side a: x = a/6 gives maximum volume; a = 18 ⇒ 432 cm³.",
"Rectangle of fixed perimeter or inscribed in a circle: the square has the greatest area.",
"Tangents, normals and approximations are not in the 2026–27 syllabus.",
],
"practice": [
("chapters/application-derivatives-12.html", "Application of Derivatives quiz"),
("cbse-class-12-maths-mock-papers.html", "Class 12 Maths mock papers"),
("virtual-labs/mathematics/19-differentiation-tangent-gradient-lab.html", "Differentiation: Tangent and Gradient virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
