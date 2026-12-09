"""Class 12 Mathematics — Chapter 5: Continuity and Differentiability (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "continuity-and-differentiability",
"class": "12", "subject": "Mathematics", "subject_slug": "maths", "number": 5,
"title": "Continuity and Differentiability",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-09",
"unit": "Unit III · Calculus",
"description": "CBSE Class 12 Maths Chapter 5 notes: continuity at a point, algebra of continuous functions, differentiability, chain rule, implicit and inverse trigonometric derivatives, exponential and logarithmic functions, logarithmic differentiation, parametric and second order derivatives — with graphs, solved board questions and common mistakes.",
"glance": """
<p>This chapter makes precise two ideas you met informally in Class 11. A function is <b>continuous</b> at a point when its graph has no break there, and <b>differentiable</b> when the graph also has a single tangent there. You then build the full toolkit of differentiation: the <b>chain rule</b>, <b>implicit</b> functions, <b>inverse trigonometric</b> functions, <b>exponential and logarithmic</b> functions, <b>logarithmic differentiation</b>, <b>parametric</b> forms and <b>second order</b> derivatives. It opens the Calculus unit, the heaviest unit of the paper, and its rules are used in every later calculus chapter.</p>
<ul>
  <li>Find k (or a and b) so that a piecewise function is continuous at a point.</li>
  <li>Check continuity and differentiability of functions with |x| or [x] at a given point.</li>
  <li>Differentiate composite, implicit and inverse trigonometric functions (often after a substitution such as x = tan θ).</li>
  <li>Use logarithmic differentiation for xˣ-type functions and long products or quotients.</li>
  <li>Find dy/dx in parametric form and prove a relation involving d²y/dx².</li>
</ul>
""",
"concepts": [
("Continuity at a point", """
<p>Informally, a function is continuous at x = c if you can draw its graph through that point without lifting the pen. To make this exact we compare three numbers:</p>
<ul>
  <li>the <b>left hand limit</b> (LHL) lim (x→c⁻) f(x), the value f approaches from the left;</li>
  <li>the <b>right hand limit</b> (RHL) lim (x→c⁺) f(x), the value f approaches from the right;</li>
  <li>the <b>value</b> f(c) of the function at the point.</li>
</ul>
<p><b>Definition.</b> Let f be a real function and c a point in its domain. f is <b>continuous at c</b> if</p>
<p class="eq">lim (x→c) f(x) = f(c),  i.e.  LHL = RHL = f(c)</p>
<p>If any one of these fails, f is <b>discontinuous</b> at c, and c is a <b>point of discontinuity</b>. Fig. 1 shows the two ways it can fail: the one-sided limits differ (a jump), or the limit exists but is not equal to f(c) (a hole).</p>
<p><b>Examples.</b> f(x) = 2x + 3 at x = 1: the limit is 5 and f(1) = 5, so f is continuous. f(x) = x² at x = 0: limit 0 = f(0), continuous. For the modulus function f(x) = |x| at 0: LHL = lim (−x) = 0, RHL = lim x = 0 and f(0) = 0, so |x| is continuous at 0.</p>
<p><b>A piecewise function.</b> For f(x) = x + 1 when x ≤ 1 and f(x) = x² + 1 when x &gt; 1, LHL = 2, RHL = 2 and f(1) = 2, so f is continuous at x = 1. But for f(x) = x³ + 3 when x ≠ 0 and f(0) = 1, the limit at 0 is 3 while f(0) = 1, so f is discontinuous at 0. In board questions, always write the three numbers separately and then compare them.</p>
"""),
("Continuous functions on a domain", """
<p>A function is <b>continuous</b> if it is continuous at <b>every point of its domain</b>. On a closed interval [a, b] this means continuity at every interior point, right-continuity at a (lim (x→a⁺) f(x) = f(a)) and left-continuity at b.</p>
<ul>
  <li><b>Constant, identity and polynomial functions</b> are continuous at every real number.</li>
  <li><b>f(x) = 1/x</b> is continuous: at every point of its domain (all x ≠ 0) the limit equals the value. x = 0 is not in the domain, so it is not called a point of discontinuity. This is a common trick question.</li>
  <li><b>Rational functions</b> p(x)/q(x) are continuous wherever q(x) ≠ 0, i.e. at every point of their domain.</li>
  <li><b>sin x and cos x</b> are continuous everywhere; tan x, cot x, sec x and cosec x are continuous on their domains.</li>
  <li>The <b>greatest integer function</b> f(x) = [x] is discontinuous at every integer (Fig. 3). At x = 2, LHL = 1 but RHL = 2. At every non-integer it is continuous.</li>
</ul>
<p><b>Points of discontinuity of a piecewise function.</b> Each piece is usually a polynomial, so only the joining points need checking. For f(x) = x + 2 (x ≤ 1), x − 2 (x &gt; 1): at x = 1, LHL = 3 = f(1) but RHL = −1, so x = 1 is the only point of discontinuity.</p>
"""),
("Algebra of continuous functions and composition", """
<p><b>Theorem 1.</b> If f and g are continuous at c, then so are</p>
<ul>
  <li>f + g, f − g and f·g (sum, difference, product);</li>
  <li>f/g, provided g(c) ≠ 0 (quotient).</li>
</ul>
<p>The proof uses the limit laws. Taking f a constant k shows that k·g is continuous too. This is why every polynomial is continuous: it is built from x and constants by sums and products.</p>
<p><b>Theorem 2 (composition).</b> If g is continuous at c and f is continuous at g(c), then f∘g is continuous at c.</p>
<p>Examples: sin(x²) is continuous, since x² and sin x are; |x| is continuous, so |sin x| and |1 − x + |x|| are continuous everywhere.</p>
"""),
("Differentiability", """
<p>The <b>derivative</b> of f at c is the limit of the slopes of chords PQ as Q slides towards P (Fig. 4):</p>
<p class="eq">f′(c) = lim (h→0) [f(c + h) − f(c)] / h</p>
<p>f is <b>differentiable at c</b> if this limit exists, i.e. the left hand derivative and the right hand derivative are equal:</p>
<p class="eq">LHD = lim (h→0⁻) [f(c + h) − f(c)]/h = lim (h→0⁺) [f(c + h) − f(c)]/h = RHD</p>
<p>f is differentiable on an interval if it is differentiable at every point of it. We write f′(x), dy/dx or d/dx (f(x)).</p>
<p><b>Theorem 3.</b> If f is differentiable at c, then f is <b>continuous</b> at c. Proof: f(x) − f(c) = {[f(x) − f(c)]/(x − c)}·(x − c) → f′(c)·0 = 0 as x → c, so lim f(x) = f(c).</p>
<p><b>The converse is false.</b> f(x) = |x| is continuous at 0, but LHD = −1 and RHD = +1 (Fig. 2): the graph has a sharp corner, so there is no single tangent and |x| is not differentiable at 0. Equivalently, if a function is <b>discontinuous</b> at a point it can never be differentiable there; [x] is not differentiable at any integer.</p>
<p><b>Rules from Class 11, used throughout:</b> (u ± v)′ = u′ ± v′; (uv)′ = u′v + uv′ (product rule); (u/v)′ = (u′v − uv′)/v², v ≠ 0 (quotient rule); d/dx(xⁿ) = nxⁿ⁻¹; d/dx sin x = cos x; d/dx cos x = −sin x; d/dx tan x = sec²x.</p>
"""),
("Derivatives of composite functions: the chain rule", """
<p>A <b>composite function</b> is a function of a function, like sin(x²): first square x, then take the sine. If y = f(t) and t = u(x), and both dy/dt and dt/dx exist, then</p>
<p class="eq">dy/dx = (dy/dt) · (dt/dx)</p>
<p>In words: differentiate the <b>outer</b> function, keep the inside unchanged, then multiply by the derivative of the <b>inside</b>. For longer chains y = f(t), t = u(v), v = w(x), multiply all the links: dy/dx = (dy/dt)(dt/dv)(dv/dx).</p>
<ul>
  <li>y = sin(x²): put t = x², so dy/dx = cos t · 2x = <b>2x cos(x²)</b>.</li>
  <li>y = tan(2x + 3): dy/dx = sec²(2x + 3) · 2 = <b>2 sec²(2x + 3)</b>.</li>
  <li>y = sin(cos(x²)): three links, dy/dx = cos(cos x²) · (−sin x²) · 2x = <b>−2x sin(x²) cos(cos x²)</b>.</li>
  <li>y = (2x + 1)³: dy/dx = 3(2x + 1)² · 2 = 6(2x + 1)².</li>
</ul>
"""),
("Implicit functions", """
<p>When y is given directly as y = f(x), the function is <b>explicit</b>. In a relation like x² + y² = 25 or x + sin xy − y = 0 it may be hard or impossible to solve for y; y is then an <b>implicit</b> function of x.</p>
<p>To find dy/dx, differentiate <b>both sides with respect to x</b>, treating y as a function of x. Every time you differentiate an expression in y, the chain rule attaches a factor dy/dx: d/dx(y²) = 2y·dy/dx, d/dx(sin y) = cos y·dy/dx, d/dx(xy) = y + x·dy/dx. Then collect the dy/dx terms on one side and solve.</p>
<ul>
  <li>x − y = π: 1 − dy/dx = 0, so dy/dx = 1.</li>
  <li>y + sin y = cos x: dy/dx + cos y·dy/dx = −sin x, so <b>dy/dx = −sin x / (1 + cos y)</b>, valid where cos y ≠ −1.</li>
  <li>x² + y² = 25: 2x + 2y·dy/dx = 0, so dy/dx = −x/y.</li>
</ul>
"""),
("Derivatives of inverse trigonometric functions", """
<p>These derivatives come from implicit differentiation. Let y = sin⁻¹x, so sin y = x with −π/2 ≤ y ≤ π/2. Differentiating, cos y·dy/dx = 1. In this range cos y ≥ 0, so cos y = √(1 − sin²y) = √(1 − x²), giving</p>
<p class="eq">d/dx (sin⁻¹x) = 1/√(1 − x²),  −1 &lt; x &lt; 1</p>
<p>In the same way, y = tan⁻¹x gives tan y = x, sec²y·dy/dx = 1, and sec²y = 1 + tan²y = 1 + x², so d/dx(tan⁻¹x) = 1/(1 + x²) for every real x. The full table:</p>
<ul>
  <li>d/dx sin⁻¹x = 1/√(1 − x²);  d/dx cos⁻¹x = −1/√(1 − x²)  (−1 &lt; x &lt; 1)</li>
  <li>d/dx tan⁻¹x = 1/(1 + x²);  d/dx cot⁻¹x = −1/(1 + x²)</li>
  <li>d/dx sec⁻¹x = 1/(|x|√(x² − 1));  d/dx cosec⁻¹x = −1/(|x|√(x² − 1))  (|x| &gt; 1)</li>
</ul>
<p>Each “co-” function has the same derivative with a minus sign, since sin⁻¹x + cos⁻¹x = π/2 is a constant.</p>
<p><b>The substitution trick.</b> Many board questions hide a standard identity. For y = cos⁻¹[(1 − x²)/(1 + x²)], 0 &lt; x &lt; 1, put x = tan θ: (1 − tan²θ)/(1 + tan²θ) = cos 2θ, so y = 2θ = 2 tan⁻¹x and <b>dy/dx = 2/(1 + x²)</b>. Useful substitutions: x = tan θ for 1 + x², 2x/(1 − x²) or 2x/(1 + x²); x = sin θ or cos θ for √(1 − x²). Check that the resulting angle lies in the principal range before simplifying.</p>
"""),
("Exponential and logarithmic functions", """
<p>For a real number b &gt; 1, the <b>exponential function</b> to base b is y = bˣ. Its domain is all real numbers, its range is the positive reals, it always passes through (0, 1), and it is increasing. The most important base is the number <b>e</b> ≈ 2.718, giving y = eˣ.</p>
<p>Since bˣ is one-one and onto (0, ∞), it has an inverse: the <b>logarithmic function</b> y = log_b x, defined for x &gt; 0, with b^(log_b x) = x. logₑx is written <b>log x</b> (natural logarithm) in these notes and in NCERT. Its graph is the mirror image of y = eˣ in the line y = x; it passes through (1, 0), log x &lt; 0 for 0 &lt; x &lt; 1,.</p>
<p><b>Properties you need:</b> log(pq) = log p + log q; log(p/q) = log p − log q; log(pⁿ) = n log p; change of base logₐp = log p / log a.</p>
<p><b>Derivatives</b> (stated as facts in NCERT):</p>
<p class="eq">d/dx (eˣ) = eˣ   d/dx (log x) = 1/x  (x &gt; 0)</p>
<p>eˣ and log x are differentiable, hence continuous, on their domains. With the chain rule: d/dx(e^(−x)) = −e^(−x); d/dx(sin(log x)) = cos(log x)/x for x &gt; 0; d/dx(log cos eˣ) = (1/cos eˣ)(−sin eˣ)(eˣ) = −eˣ tan eˣ. Writing aˣ = e^(x log a) gives <b>d/dx(aˣ) = aˣ log a</b>.</p>
"""),
("Logarithmic differentiation", """
<p>Some functions are awkward to differentiate directly: a <b>variable raised to a variable power</b>, such as xˣ or (sin x)^(cos x), and <b>long products or quotients</b>. Take the logarithm first; logs turn powers into products and products into sums. The method for y = [u(x)]^(v(x)), u(x) &gt; 0:</p>
<ol>
  <li>Take log of both sides: log y = v(x) · log u(x).</li>
  <li>Differentiate implicitly: (1/y)·dy/dx = v′ log u + v·u′/u.</li>
  <li>Multiply by y and substitute it back:</li>
</ol>
<p class="eq">dy/dx = [u(x)]^(v(x)) · [ v′(x) log u(x) + v(x)·u′(x)/u(x) ]</p>
<p><b>Example.</b> y = xˣ, x &gt; 0: log y = x log x, so (1/y) dy/dx = log x + 1 and <b>dy/dx = xˣ(1 + log x)</b>.</p>
<p><b>Example (quotient).</b> y = √[(x − 3)(x² + 4)/(3x² + 4x + 5)]: log y = ½[log(x − 3) + log(x² + 4) − log(3x² + 4x + 5)], so dy/dx = (y/2)[1/(x − 3) + 2x/(x² + 4) − (6x + 4)/(3x² + 4x + 5)].</p>
<p><b>A sum of such terms</b> (e.g. y = xˣ + (sin x)^x) cannot be handled by taking log of the whole sum, because log(u + v) ≠ log u + log v. Put y = u + v, find du/dx and dv/dx separately by logs, and add.</p>
"""),
("Derivatives of functions in parametric form", """
<p>Sometimes x and y are both given in terms of a third variable t (a <b>parameter</b>): x = f(t), y = g(t). By the chain rule dy/dt = (dy/dx)(dx/dt), so</p>
<p class="eq">dy/dx = (dy/dt) / (dx/dt),  provided dx/dt ≠ 0</p>
<p>The answer is in terms of the parameter, and you do not need to eliminate t.</p>
<ul>
  <li>Circle x = a cos θ, y = a sin θ: dx/dθ = −a sin θ, dy/dθ = a cos θ, so dy/dx = <b>−cot θ</b>.</li>
  <li>Parabola x = at², y = 2at: dx/dt = 2at, dy/dt = 2a, so dy/dx = <b>1/t</b>.</li>
  <li>Cycloid x = a(θ + sin θ), y = a(1 − cos θ): dy/dx = a sin θ / a(1 + cos θ) = tan(θ/2).</li>
</ul>
"""),
("Second order derivative", """
<p>If y = f(x) is differentiable, dy/dx is again a function of x; differentiating it once more gives the <b>second order derivative</b>:</p>
<p class="eq">d²y/dx² = d/dx (dy/dx),  also written y″, y₂, f″(x) or D²y</p>
<ul>
  <li>y = x³ + tan x: y′ = 3x² + sec²x, y″ = 6x + 2 sec²x tan x.</li>
  <li>y = A sin x + B cos x: y′ = A cos x − B sin x, y″ = −A sin x − B cos x = −y, so <b>y″ + y = 0</b> for all constants A and B.</li>
  <li>y = 3e^(2x) + 2e^(3x): y′ = 6e^(2x) + 6e^(3x), y″ = 12e^(2x) + 18e^(3x), and y″ − 5y′ + 6y = 0.</li>
</ul>
<p>“Prove that” questions are easiest if you first clear fractions in y′ (multiply out), then differentiate again with the product rule, rather than differentiating a messy quotient. In parametric form, d²y/dx² is <b>not</b> (d²y/dt²)/(d²x/dt²): find dy/dx in terms of t, differentiate it with respect to t, and then multiply by dt/dx.</p>
"""),
],
"diagrams": [
("continuity-types", "Continuity at x = c. (a) LHL = RHL = f(c): continuous. (b) The one-sided limits differ: a jump, discontinuous. (c) The limit exists but f(c) is a different value: discontinuous.", """
<svg viewBox="0 0 600 270" role="img" aria-labelledby="t-cty" xmlns="http://www.w3.org/2000/svg">
<title id="t-cty">Three graphs comparing a continuous function, a jump discontinuity and a hole at x equals c</title>
<defs><marker id="ax-cty" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<!-- panel axes -->
<g stroke="#374151" stroke-width="1.6" marker-end="url(#ax-cty)">
<line x1="25" y1="200" x2="185" y2="200"/><line x1="30" y1="205" x2="30" y2="40"/>
<line x1="225" y1="200" x2="385" y2="200"/><line x1="230" y1="205" x2="230" y2="40"/>
<line x1="425" y1="200" x2="585" y2="200"/><line x1="430" y1="205" x2="430" y2="40"/>
</g>
<g stroke="#9ca3af" stroke-width="1" stroke-dasharray="4 3">
<line x1="105" y1="200" x2="105" y2="118"/><line x1="305" y1="200" x2="305" y2="96"/><line x1="505" y1="200" x2="505" y2="82"/>
</g>
<!-- (a) continuous -->
<path d="M40 175 Q80 160 105 118 Q130 76 175 66" fill="none" stroke="#1d4ed8" stroke-width="2.6"/>
<circle cx="105" cy="118" r="4.5" fill="#1d4ed8"/>
<!-- (b) jump -->
<path d="M240 170 Q275 160 305 140" fill="none" stroke="#1d4ed8" stroke-width="2.6"/>
<circle cx="305" cy="140" r="4.5" fill="#fff" stroke="#1d4ed8" stroke-width="2"/>
<path d="M305 96 Q340 82 375 76" fill="none" stroke="#1d4ed8" stroke-width="2.6"/>
<circle cx="305" cy="96" r="4.5" fill="#1d4ed8"/>
<!-- (c) hole -->
<path d="M440 180 Q480 160 505 135 Q530 110 575 92" fill="none" stroke="#1d4ed8" stroke-width="2.6"/>
<circle cx="505" cy="135" r="4.5" fill="#fff" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="505" cy="82" r="4.5" fill="#b91c1c"/>
<!-- c labels -->
<g font-size="13" text-anchor="middle"><text x="105" y="217">c</text><text x="305" y="217">c</text><text x="505" y="217">c</text></g>
<g font-size="12"><text x="114" y="130">f(c)</text>
<text x="314" y="152">LHL</text><text x="296" y="92" text-anchor="end">RHL = f(c)</text>
<text x="514" y="150">limit</text><text x="514" y="78" fill="#b91c1c">f(c)</text></g>
<g font-size="13" font-weight="700" text-anchor="middle">
<text x="105" y="22">(a) Continuous</text><text x="305" y="22">(b) Jump</text><text x="505" y="22">(c) Hole</text></g>
<g font-size="12" text-anchor="middle">
<text x="105" y="242">LHL = RHL = f(c)</text><text x="305" y="242">LHL ≠ RHL</text><text x="505" y="242">lim f(x) ≠ f(c)</text>
<text x="105" y="260" fill="#15803d" font-weight="700">continuous at c</text><text x="305" y="260" fill="#b91c1c" font-weight="700">discontinuous</text><text x="505" y="260" fill="#b91c1c" font-weight="700">discontinuous</text></g>
</g>
</svg>
"""),
("modulus-corner", "y = |x| is continuous at 0 but not differentiable there: the slope is −1 just to the left and +1 just to the right, so LHD ≠ RHD and there is no single tangent at the corner.", """
<svg viewBox="0 0 540 300" role="img" aria-labelledby="t-mod" xmlns="http://www.w3.org/2000/svg">
<title id="t-mod">Graph of y equals modulus x with a corner at the origin, left slope minus one and right slope plus one</title>
<defs><marker id="ax-mod" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<g stroke="#374151" stroke-width="1.6" marker-end="url(#ax-mod)"><line x1="40" y1="250" x2="430" y2="250"/><line x1="235" y1="270" x2="235" y2="25"/></g>
<text x="436" y="255" font-size="13">x</text><text x="241" y="32" font-size="13">y</text><text x="222" y="267" font-size="12">O</text>
<g font-size="11" fill="#6b7280" text-anchor="middle"><text x="155" y="266">−2</text><text x="315" y="266">2</text><text x="75" y="266">−4</text><text x="395" y="266">4</text></g>
<g stroke="#9ca3af"><line x1="155" y1="247" x2="155" y2="253"/><line x1="315" y1="247" x2="315" y2="253"/><line x1="75" y1="247" x2="75" y2="253"/><line x1="395" y1="247" x2="395" y2="253"/></g>
<polyline points="95,110 235,250 375,110" fill="none" stroke="#1d4ed8" stroke-width="2.8"/>
<circle cx="235" cy="250" r="4.5" fill="#1d4ed8"/>
<!-- candidate tangents at the corner -->
<g stroke="#b91c1c" stroke-width="1.3" stroke-dasharray="5 4"><line x1="160" y1="232" x2="310" y2="268"/><line x1="160" y1="268" x2="310" y2="232"/><line x1="150" y1="250" x2="320" y2="250"/></g>
<g font-size="13">
<text x="20" y="44" font-weight="700">y = −x  (x &lt; 0)</text><text x="20" y="62">slope −1 ⇒ LHD = −1</text>
<text x="385" y="44" font-weight="700">y = x  (x ≥ 0)</text><text x="385" y="62">slope +1 ⇒ RHD = +1</text>
<line x1="90" y1="68" x2="138" y2="150" stroke="#6b7280"/><line x1="440" y1="68" x2="333" y2="150" stroke="#6b7280"/>
</g>
<line x1="300" y1="238" x2="360" y2="200" stroke="#6b7280"/>
<g font-size="12.5"><text x="364" y="190" fill="#b91c1c">many lines touch</text><text x="364" y="206" fill="#b91c1c">at O: no unique</text><text x="364" y="222" fill="#b91c1c">tangent</text></g>
<g font-size="12.5" text-anchor="middle"><text x="235" y="290" font-weight="700">LHL = RHL = f(0) = 0 (continuous), but LHD ≠ RHD (not differentiable)</text></g>
</g>
</svg>
"""),
("greatest-integer", "The greatest integer function y = [x]. Each step includes its left end (filled dot) and excludes its right end (open dot), so the graph jumps at every integer: [x] is discontinuous, and hence not differentiable, at each integer.", """
<svg viewBox="0 0 540 300" role="img" aria-labelledby="t-gif" xmlns="http://www.w3.org/2000/svg">
<title id="t-gif">Step graph of the greatest integer function from x equals minus two to three</title>
<defs><marker id="ax-gif" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<g stroke="#374151" stroke-width="1.6" marker-end="url(#ax-gif)"><line x1="40" y1="150" x2="470" y2="150"/><line x1="200" y1="265" x2="200" y2="30"/></g>
<text x="476" y="155" font-size="13">x</text><text x="206" y="38" font-size="13">y</text>
<g font-size="11" fill="#6b7280" text-anchor="middle"><text x="60" y="166">−2</text><text x="130" y="166">−1</text><text x="270" y="140">1</text><text x="340" y="140">2</text><text x="410" y="140">3</text></g>
<g font-size="11" fill="#6b7280" text-anchor="end"><text x="190" y="114">1</text><text x="190" y="74">2</text><text x="188" y="186">−1</text><text x="188" y="226">−2</text><text x="192" y="164">O</text></g>
<g stroke="#9ca3af"><line x1="60" y1="147" x2="60" y2="153"/><line x1="130" y1="147" x2="130" y2="153"/><line x1="270" y1="147" x2="270" y2="153"/><line x1="340" y1="147" x2="340" y2="153"/><line x1="410" y1="147" x2="410" y2="153"/>
<line x1="197" y1="110" x2="203" y2="110"/><line x1="197" y1="70" x2="203" y2="70"/><line x1="197" y1="190" x2="203" y2="190"/><line x1="197" y1="230" x2="203" y2="230"/></g>
<g stroke="#1d4ed8" stroke-width="3">
<line x1="60" y1="230" x2="126" y2="230"/><line x1="130" y1="190" x2="196" y2="190"/><line x1="200" y1="150" x2="266" y2="150"/><line x1="270" y1="110" x2="336" y2="110"/><line x1="340" y1="70" x2="406" y2="70"/></g>
<g fill="#1d4ed8"><circle cx="60" cy="230" r="4.5"/><circle cx="130" cy="190" r="4.5"/><circle cx="200" cy="150" r="4.5"/><circle cx="270" cy="110" r="4.5"/><circle cx="340" cy="70" r="4.5"/></g>
<g fill="#fff" stroke="#1d4ed8" stroke-width="2"><circle cx="130" cy="230" r="4.5"/><circle cx="200" cy="190" r="4.5"/><circle cx="270" cy="150" r="4.5"/><circle cx="340" cy="110" r="4.5"/><circle cx="410" cy="70" r="4.5"/></g>
<line x1="340" y1="106" x2="340" y2="75" stroke="#b91c1c" stroke-width="1.4" stroke-dasharray="4 3"/><line x1="388" y1="158" x2="346" y2="92" stroke="#6b7280"/>
<g font-size="12.5"><text x="352" y="170" font-weight="700">At x = 2:</text><text x="352" y="188">LHL = 1, RHL = 2</text><text x="352" y="206" fill="#b91c1c">LHL ≠ RHL ⇒ jump</text></g>
<g font-size="12.5"><text x="40" y="52" font-weight="700">y = [x]</text><text x="40" y="70">greatest integer ≤ x</text><text x="40" y="88">e.g. [1.7] = 1, [−0.4] = −1</text></g>
<g font-size="12" text-anchor="middle"><text x="270" y="290">● value included   ○ value excluded</text></g>
</g>
</svg>
"""),
("secant-tangent", "The derivative as a limit: the slope of chord PQ is [f(c + h) − f(c)]/h. As h → 0, Q slides along the curve to P and the chord turns into the tangent at P, whose slope is f′(c).", """
<svg viewBox="0 0 540 310" role="img" aria-labelledby="t-sec" xmlns="http://www.w3.org/2000/svg">
<title id="t-sec">Curve with points P and Q, the chord P Q and the tangent at P, showing the derivative as the limit of chord slopes</title>
<defs><marker id="ax-sec" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker>
<marker id="ar-sec" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#6b7280"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<g stroke="#374151" stroke-width="1.6" marker-end="url(#ax-sec)"><line x1="60" y1="262" x2="480" y2="262"/><line x1="70" y1="275" x2="70" y2="25"/></g>
<text x="486" y="267" font-size="13">x</text><text x="76" y="33" font-size="13">y</text><text x="58" y="278" font-size="12">O</text>
<polyline points="97.0,241.0 124.0,238.0 151.0,233.1 178.0,226.2 205.0,217.2 232.0,206.4 259.0,193.5 286.0,178.6 313.0,161.8 340.0,143.0 367.0,122.2 394.0,99.4 421.0,74.7 448.0,48.0" fill="none" stroke="#1d4ed8" stroke-width="2.8"/>
<line x1="130" y1="259.1" x2="440" y2="77.3" stroke="#c2410c" stroke-width="2"/>
<line x1="100" y1="253.3" x2="440" y2="136.9" stroke="#15803d" stroke-width="2.2" stroke-dasharray="7 4"/>
<g stroke="#9ca3af" stroke-dasharray="4 3"><line x1="196" y1="220.4" x2="196" y2="262"/><line x1="376" y1="114.8" x2="376" y2="262"/><line x1="196" y1="220.4" x2="376" y2="220.4"/></g>
<circle cx="196" cy="220.4" r="5" fill="#1d4ed8"/><circle cx="376" cy="114.8" r="5" fill="#c2410c"/>
<g font-size="13" font-weight="700"><text x="180" y="208">P</text><text x="356" y="106">Q</text></g>
<g font-size="12.5" text-anchor="middle"><text x="196" y="280">c</text><text x="376" y="280">c + h</text><text x="286" y="236">h</text></g>
<text x="384" y="176" font-size="12.5">f(c + h) − f(c)</text>
<line x1="376" y1="216" x2="376" y2="120" stroke="#374151" stroke-width="1.2"/>
<g font-size="12.5"><text x="452" y="70" fill="#c2410c" font-weight="700">chord PQ</text>
<text x="446" y="134" fill="#15803d" font-weight="700">tangent</text><text x="446" y="150" fill="#15803d">at P</text>
<text x="420" y="40" fill="#1d4ed8">y = f(x)</text></g>
<path d="M362 104 Q262 108 214 192" fill="none" stroke="#6b7280" stroke-width="1.3" marker-end="url(#ar-sec)"/>
<text x="100" y="150" font-size="12" fill="#6b7280">Q → P as h → 0</text>
<g font-size="12.5" text-anchor="middle"><text x="270" y="302" font-weight="700">f′(c) = lim (h→0) [f(c + h) − f(c)] / h = slope of the tangent at P</text></g>
</g>
</svg>
"""),
],
"formulas": [
("Continuity at c", "LHL = RHL = f(c)", "|x| at 0: 0 = 0 = 0, continuous"),
("Differentiability at c", "LHD = RHD, f′(c) = lim [f(c+h) − f(c)]/h", "|x| at 0: −1 ≠ 1, not differentiable"),
("Algebra of continuity", "f ± g, f·g continuous; f/g if g(c) ≠ 0", "x² + sin x continuous everywhere"),
("Chain rule", "dy/dx = (dy/dt)(dt/dx)", "d/dx sin(x²) = 2x cos(x²)"),
("Implicit", "differentiate both sides; d/dx(yⁿ) = nyⁿ⁻¹ dy/dx", "x² + y² = 25 ⇒ dy/dx = −x/y"),
("sin⁻¹x, cos⁻¹x", "± 1/√(1 − x²), −1 < x < 1", "d/dx sin⁻¹(2x) = 2/√(1 − 4x²)"),
("tan⁻¹x, cot⁻¹x", "± 1/(1 + x²)", "d/dx tan⁻¹(x²) = 2x/(1 + x⁴)"),
("sec⁻¹x, cosec⁻¹x", "± 1/(|x|√(x² − 1)), |x| > 1", "d/dx sec⁻¹x at x = 2: 1/(2√3)"),
("Exponential", "d/dx eˣ = eˣ; d/dx aˣ = aˣ log a", "d/dx 2ˣ = 2ˣ log 2"),
("Logarithm", "d/dx log x = 1/x (x > 0)", "d/dx log(sin x) = cot x"),
("Log differentiation", "y = uᵛ ⇒ dy/dx = uᵛ[v′ log u + v u′/u]", "d/dx xˣ = xˣ(1 + log x)"),
("Parametric", "dy/dx = (dy/dt)/(dx/dt), dx/dt ≠ 0", "x = at², y = 2at ⇒ dy/dx = 1/t"),
("Second derivative", "d²y/dx² = d/dx(dy/dx)", "y = A sin x + B cos x ⇒ y″ + y = 0"),
],
"worked": [
("Find k so that f(x) = kx + 1 for x ≤ π and f(x) = cos x for x > π is continuous at x = π. (2 marks)", """
<ol>
<li>f(π) = kπ + 1, and LHL = lim (x→π⁻) (kx + 1) = kπ + 1.</li>
<li>RHL = lim (x→π⁺) cos x = cos π = −1.</li>
<li>For continuity, LHL = RHL = f(π): kπ + 1 = −1.</li>
</ol>
<p class="ans"><b>k = −2/π</b></p>
"""),
("Differentiate sin(cos(x²)) with respect to x. (2 marks)", """
<ol>
<li>Outer function sin, middle function cos, inner function x².</li>
<li>dy/dx = cos(cos x²) · d/dx(cos x²) = cos(cos x²) · (−sin x²) · d/dx(x²).</li>
</ol>
<p class="ans"><b>dy/dx = −2x sin(x²) cos(cos x²)</b></p>
"""),
("If x = a(θ − sin θ) and y = a(1 + cos θ), find dy/dx. (2 marks)", """
<ol>
<li>dx/dθ = a(1 − cos θ); dy/dθ = −a sin θ.</li>
<li>dy/dx = (dy/dθ)/(dx/dθ) = −sin θ/(1 − cos θ).</li>
<li>Using sin θ = 2 sin(θ/2) cos(θ/2) and 1 − cos θ = 2 sin²(θ/2): dy/dx = −2 sin(θ/2) cos(θ/2) / 2 sin²(θ/2).</li>
</ol>
<p class="ans"><b>dy/dx = −cot(θ/2)</b></p>
"""),
("Find a and b so that f(x) = 5 for x ≤ 2, f(x) = ax + b for 2 < x < 10, f(x) = 21 for x ≥ 10 is a continuous function. (3 marks)", """
<ol>
<li>Each piece is a polynomial, so only x = 2 and x = 10 need checking.</li>
<li>At x = 2: LHL = 5 = f(2); RHL = lim (x→2⁺)(ax + b) = 2a + b. Continuity gives 2a + b = 5.</li>
<li>At x = 10: LHL = lim (x→10⁻)(ax + b) = 10a + b; RHL = 21 = f(10). Continuity gives 10a + b = 21.</li>
<li>Subtracting: 8a = 16, so a = 2, and then b = 5 − 4 = 1.</li>
</ol>
<p class="ans"><b>a = 2, b = 1</b> (f is then 5, 2x + 1, 21 on the three intervals).</p>
"""),
("If x√(1 + y) + y√(1 + x) = 0, −1 < x < 1, x ≠ y, prove that dy/dx = −1/(1 + x)². (3 marks)", """
<ol>
<li>x√(1 + y) = −y√(1 + x). Squaring: x²(1 + y) = y²(1 + x).</li>
<li>x² − y² + x²y − xy² = 0 ⇒ (x − y)(x + y) + xy(x − y) = 0 ⇒ (x − y)(x + y + xy) = 0.</li>
<li>Since x ≠ y: x + y + xy = 0 ⇒ y(1 + x) = −x ⇒ y = −x/(1 + x).</li>
<li>Quotient rule: dy/dx = −[(1 + x)·1 − x·1]/(1 + x)² = −1/(1 + x)².</li>
</ol>
<p class="ans"><b>dy/dx = −1/(1 + x)²</b>, as required.</p>
"""),
("Differentiate y = (sin x)ˣ + sin⁻¹√x with respect to x, for 0 < x < 1. (3 marks)", """
<ol>
<li>Let u = (sin x)ˣ and v = sin⁻¹√x, so dy/dx = du/dx + dv/dx. (Do not take log of the whole sum.)</li>
<li>log u = x log sin x ⇒ (1/u) du/dx = log sin x + x·(cos x/sin x) ⇒ du/dx = (sin x)ˣ (x cot x + log sin x).</li>
<li>Chain rule: dv/dx = [1/√(1 − x)] · 1/(2√x) = 1/(2√x √(1 − x)) = 1/(2√(x − x²)).</li>
</ol>
<p class="ans"><b>dy/dx = (sin x)ˣ (x cot x + log sin x) + 1/(2√(x − x²))</b></p>
"""),
("Show that f(x) = |x| + |x − 1| is continuous everywhere but not differentiable at x = 0 and x = 1. (5 marks)", """
<ol>
<li><b>Remove the moduli.</b> For x &lt; 0: f(x) = −x − (x − 1) = 1 − 2x. For 0 ≤ x &lt; 1: f(x) = x − (x − 1) = 1. For x ≥ 1: f(x) = x + (x − 1) = 2x − 1.</li>
<li><b>Continuity.</b> |x| and |x − 1| are continuous everywhere (composition of continuous functions), so their sum is continuous. Checking directly: at x = 0, LHL = 1 − 0 = 1, RHL = 1, f(0) = 1; at x = 1, LHL = 1, RHL = 2 − 1 = 1, f(1) = 1. Both are continuous.</li>
<li><b>At x = 0.</b> LHD = lim (h→0⁻) [f(h) − f(0)]/h = lim [(1 − 2h) − 1]/h = −2. RHD = lim (h→0⁺) [1 − 1]/h = 0. LHD ≠ RHD.</li>
<li><b>At x = 1.</b> LHD = lim (h→0⁻) [f(1 + h) − f(1)]/h = lim (1 − 1)/h = 0. RHD = lim (h→0⁺) [(2(1 + h) − 1) − 1]/h = lim 2h/h = 2. LHD ≠ RHD.</li>
<li>At every other point f is a polynomial on an open interval, so it is differentiable there.</li>
</ol>
<p class="ans">f is <b>continuous for all real x</b>, and <b>not differentiable at x = 0 (LHD −2, RHD 0) and x = 1 (LHD 0, RHD 2)</b>. The graph has corners at these two points.</p>
"""),
("If y = (tan⁻¹x)², show that (x² + 1)² y₂ + 2x(x² + 1) y₁ = 2. (3 marks)", """
<ol>
<li>y₁ = 2 tan⁻¹x · 1/(1 + x²). Clear the fraction first: (1 + x²) y₁ = 2 tan⁻¹x.</li>
<li>Differentiate again (product rule on the left): (1 + x²) y₂ + 2x y₁ = 2/(1 + x²).</li>
<li>Multiply by (1 + x²): (1 + x²)² y₂ + 2x(1 + x²) y₁ = 2.</li>
</ol>
<p class="ans"><b>(x² + 1)² y₂ + 2x(x² + 1) y₁ = 2</b>, as required.</p>
"""),
],
"mistakes": [
("Checking only the limit", "“lim f(x) exists at c, so f is continuous.”", "Write LHL, RHL and f(c) separately; all three must be equal."),
("Calling 1/x discontinuous at 0", "“f(x) = 1/x is discontinuous at x = 0.”", "0 is not in the domain; 1/x is continuous at every point of its domain."),
("Continuity implies differentiability", "“|x| is continuous at 0, so it is differentiable there.”", "Differentiable ⇒ continuous, not the converse: for |x| at 0, LHD = −1 ≠ 1 = RHD."),
("Dropping the chain factor", "d/dx sin(x²) = cos(x²); d/dx(y²) = 2y.", "Multiply by the inner derivative: 2x cos(x²); 2y·dy/dx."),
("Power rule on xˣ", "d/dx xˣ = x·xˣ⁻¹.", "Use logs: log y = x log x, so dy/dx = xˣ(1 + log x)."),
("Taking log of a sum", "y = xˣ + (sin x)ˣ ⇒ log y = x log x + x log sin x.", "Split y = u + v, differentiate u and v by logs separately, then add."),
("Wrong second derivative in parametric form", "d²y/dx² = (d²y/dt²)/(d²x/dt²).", "d²y/dx² = d/dt(dy/dx) × dt/dx."),
],
"revision": [
"Continuous at c ⇔ LHL = RHL = f(c); discontinuity = jump (LHL ≠ RHL) or hole (limit ≠ f(c)).",
"A function is continuous if it is continuous at every point of its domain; 1/x is continuous.",
"Polynomials, sin x, cos x, |x| and eˣ are continuous everywhere; rational functions on their domains.",
"[x] is discontinuous at every integer and continuous at every non-integer.",
"Sum, difference, product, quotient (denominator ≠ 0) and composition of continuous functions are continuous.",
"f′(c) = lim (h→0) [f(c + h) − f(c)]/h; differentiable ⇔ LHD = RHD.",
"Differentiable ⇒ continuous; the converse fails: |x| at 0 (LHD −1, RHD 1).",
"Chain rule: dy/dx = (dy/dt)(dt/dx) — outer derivative × inner derivative.",
"Implicit: differentiate both sides, attach dy/dx to every y-term, then solve for dy/dx.",
"d/dx sin⁻¹x = 1/√(1 − x²); cos⁻¹x = −1/√(1 − x²); tan⁻¹x = 1/(1 + x²); “co-” versions take a minus sign.",
"Substitutions: x = tan θ for 2x/(1 ± x²) and (1 − x²)/(1 + x²); x = sin θ for √(1 − x²).",
"d/dx eˣ = eˣ; d/dx log x = 1/x; d/dx aˣ = aˣ log a.",
"Use logarithmic differentiation for uᵛ (both variable) and for long products/quotients; xˣ → xˣ(1 + log x).",
"Parametric: dy/dx = (dy/dt)/(dx/dt); x = at², y = 2at ⇒ 1/t; x = a cos θ, y = a sin θ ⇒ −cot θ.",
"Second derivative: y = A sin x + B cos x ⇒ y″ + y = 0; clear fractions in y′ before differentiating again.",
],
"practice": [
("cbse-class-12-maths-mock-papers.html", "Class 12 Maths mock papers"),
("virtual-labs/mathematics/19-differentiation-tangent-gradient-lab.html", "Differentiation: Tangent and Gradient virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
