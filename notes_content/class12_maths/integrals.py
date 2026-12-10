"""Class 12 Mathematics — Chapter 7: Integrals (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "integrals",
"class": "12", "subject": "Mathematics", "subject_slug": "maths", "number": 7,
"title": "Integrals",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-10",
"unit": "Unit III · Calculus",
"description": "CBSE Class 12 Maths Chapter 7 notes: integration as the inverse of differentiation, standard integrals, substitution, trigonometric identities, partial fractions, integration by parts, special integrals, the fundamental theorem of calculus and the properties of definite integrals — with diagrams, solved board questions and common mistakes.",
"glance": """
<p>Integration runs differentiation backwards: given the derivative f(x), find a function F(x) with F′(x) = f(x). Because a constant disappears on differentiating, every answer carries <b>+ C</b>. The chapter gives you four tools — <b>substitution</b>, <b>trigonometric identities</b>, <b>partial fractions</b> and <b>integration by parts</b> — plus a table of special integrals for quadratics. The second half links integration with area through the <b>fundamental theorem of calculus</b> and uses the <b>properties of definite integrals</b> to evaluate integrals that cannot be found directly. Unit III (Calculus) carries 35 of the 80 theory marks, and this is the single heaviest chapter in it.</p>
<ul>
  <li>Indefinite integrals by substitution, e.g. ∫ sin(log x)/x dx or ∫ e^(tan⁻¹x)/(1 + x²) dx.</li>
  <li>Partial fractions with linear, repeated and quadratic factors (3 marks).</li>
  <li>Integration by parts, especially ∫ eˣ[f(x) + f′(x)] dx = eˣ f(x) + C.</li>
  <li>Special integrals: ∫ dx/(ax² + bx + c), ∫ (px + q)/√(ax² + bx + c) dx, ∫ √(a² − x²) dx.</li>
  <li>Definite integrals using P4 (∫₀ᵃ f(x) dx = ∫₀ᵃ f(a − x) dx), modulus functions and the even/odd property — the usual 5-mark question.</li>
</ul>
""",
"concepts": [
("Integration as the inverse of differentiation", """
<p>If d/dx F(x) = f(x), then F is an <b>antiderivative</b> (primitive) of f. Since d/dx (sin x) = cos x, sin x is an antiderivative of cos x — and so is sin x + C for any constant C, because a constant differentiates to zero. Two functions with the same derivative differ only by a constant, so the whole family is written</p>
<p class="eq">∫ f(x) dx = F(x) + C, &nbsp; where F′(x) = f(x)</p>
<p>This is the <b>indefinite integral</b>. Read ∫ f(x) dx as “the integral of f with respect to x”; f(x) is the <b>integrand</b>, x the <b>variable of integration</b> and C the <b>constant of integration</b>.</p>
<p><b>Standard integrals</b> come straight from derivatives you already know (n ≠ −1 in the first):</p>
<ul>
  <li>∫ xⁿ dx = xⁿ⁺¹/(n + 1) + C; &nbsp; ∫ dx = x + C; &nbsp; ∫ (1/x) dx = log|x| + C</li>
  <li>∫ eˣ dx = eˣ + C; &nbsp; ∫ aˣ dx = aˣ/log a + C</li>
  <li>∫ cos x dx = sin x + C; &nbsp; ∫ sin x dx = −cos x + C</li>
  <li>∫ sec²x dx = tan x + C; &nbsp; ∫ cosec²x dx = −cot x + C</li>
  <li>∫ sec x tan x dx = sec x + C; &nbsp; ∫ cosec x cot x dx = −cosec x + C</li>
  <li>∫ dx/√(1 − x²) = sin⁻¹x + C; &nbsp; ∫ dx/(1 + x²) = tan⁻¹x + C; &nbsp; ∫ dx/(x√(x² − 1)) = sec⁻¹x + C</li>
</ul>
<p><b>Geometrical meaning (Fig. 1).</b> ∫ 2x dx = x² + C is not one curve but a family of parabolas y = x² + C, each a vertical shift of the others. At any fixed x = a every member has the same slope 2a, so their tangents at x = a are parallel. Fixing one extra condition (for example, the curve passes through (1, 3)) picks out one member: here C = 2.</p>
<p><b>Properties.</b> (i) d/dx ∫ f(x) dx = f(x) and ∫ f′(x) dx = f(x) + C. (ii) ∫ [f(x) ± g(x)] dx = ∫ f(x) dx ± ∫ g(x) dx. (iii) ∫ k f(x) dx = k ∫ f(x) dx for a constant k.</p>
<p>Differentiation gives one function (a slope at a point); integration gives a family, and a definite integral gives an area over an interval. Simplify before integrating: ∫ (x³ − 1)/x² dx = ∫ (x − x⁻²) dx = x²/2 + 1/x + C.</p>
"""),
("Integration by substitution", """
<p>If the integrand contains a function g(x) <b>together with its derivative</b> g′(x), put t = g(x), so dt = g′(x) dx:</p>
<p class="eq">∫ f(g(x)) g′(x) dx = ∫ f(t) dt</p>
<p>Integrate in t, then <b>write the answer back in x</b>. Examples: for ∫ 2x sin(x² + 1) dx put t = x² + 1 to get −cos(x² + 1) + C; for ∫ sin(log x)/x dx put t = log x.</p>
<p>A very useful special case: whenever the numerator is the derivative of the denominator,</p>
<p class="eq">∫ f′(x)/f(x) dx = log|f(x)| + C</p>
<p>Substitution gives the four remaining trigonometric integrals:</p>
<ul>
  <li>∫ tan x dx = log|sec x| + C (write tan x = sin x/cos x, put t = cos x)</li>
  <li>∫ cot x dx = log|sin x| + C</li>
  <li>∫ sec x dx = log|sec x + tan x| + C (multiply and divide by sec x + tan x)</li>
  <li>∫ cosec x dx = log|cosec x − cot x| + C</li>
</ul>
"""),
("Integration using trigonometric identities", """
<p>Powers and products of sines and cosines are first rewritten as sums using identities:</p>
<ul>
  <li><b>Squares</b>: cos²x = (1 + cos 2x)/2 and sin²x = (1 − cos 2x)/2, so ∫ cos²x dx = x/2 + (sin 2x)/4 + C.</li>
  <li><b>Products</b>: 2 sin A cos B = sin(A + B) + sin(A − B); 2 cos A cos B = cos(A + B) + cos(A − B); 2 sin A sin B = cos(A − B) − cos(A + B). So ∫ sin 2x cos 3x dx = ½ ∫ (sin 5x − sin x) dx = −(cos 5x)/10 + (cos x)/2 + C.</li>
  <li><b>Cubes</b>: sin 3x = 3 sin x − 4 sin³x gives sin³x = (3 sin x − sin 3x)/4, so ∫ sin³x dx = −(3/4) cos x + (cos 3x)/12 + C.</li>
  <li>sec²x − 1 = tan²x and cosec²x − 1 = cot²x turn ∫ tan²x dx into tan x − x + C.</li>
</ul>
"""),
("Integrals of some particular functions", """
<p>Six results (proved by partial fractions or by x = a tan θ, a sin θ, a sec θ) are the base of all special-integral questions:</p>
<ol>
  <li>∫ dx/(x² − a²) = (1/2a) log|(x − a)/(x + a)| + C</li>
  <li>∫ dx/(a² − x²) = (1/2a) log|(a + x)/(a − x)| + C</li>
  <li>∫ dx/(x² + a²) = (1/a) tan⁻¹(x/a) + C</li>
  <li>∫ dx/√(x² − a²) = log|x + √(x² − a²)| + C</li>
  <li>∫ dx/√(a² − x²) = sin⁻¹(x/a) + C</li>
  <li>∫ dx/√(x² + a²) = log|x + √(x² + a²)| + C</li>
</ol>
<p><b>Quadratic in the denominator or under a root.</b> For ∫ dx/(ax² + bx + c) or ∫ dx/√(ax² + bx + c), take a out and <b>complete the square</b>: ax² + bx + c = a[(x + b/2a)² + (c/a − b²/4a²)]. Then put t = x + b/2a and use one of the six formulas. Example: ∫ dx/(x² + 6x + 13) = ∫ dx/((x + 3)² + 2²) = ½ tan⁻¹((x + 3)/2) + C.</p>
<p><b>Linear numerator.</b> For ∫ (px + q)/(ax² + bx + c) dx (or with √ in the denominator), write the numerator as a multiple of the derivative of the quadratic plus a constant:</p>
<p class="eq">px + q = A·d/dx(ax² + bx + c) + B = A(2ax + b) + B</p>
<p>Compare coefficients to find A and B. The A-part integrates to A log|ax² + bx + c| (or 2A√(ax² + bx + c) under a root) and the B-part is a special integral of the previous type.</p>
"""),
("Integration by partial fractions", """
<p>A rational function P(x)/Q(x) is <b>proper</b> if the degree of P is less than that of Q. If it is improper, first divide, so that P/Q = (polynomial) + (proper fraction). A proper fraction is split into simpler fractions according to the factors of Q(x):</p>
<table>
<tr><th>Form of the fraction</th><th>Partial fractions</th></tr>
<tr><td>(px + q)/((x − a)(x − b)), a ≠ b</td><td>A/(x − a) + B/(x − b)</td></tr>
<tr><td>(px + q)/(x − a)²</td><td>A/(x − a) + B/(x − a)²</td></tr>
<tr><td>(px² + qx + r)/((x − a)(x − b)(x − c))</td><td>A/(x − a) + B/(x − b) + C/(x − c)</td></tr>
<tr><td>(px² + qx + r)/((x − a)²(x − b))</td><td>A/(x − a) + B/(x − a)² + C/(x − b)</td></tr>
<tr><td>(px² + qx + r)/((x − a)(x² + bx + c))</td><td>A/(x − a) + (Bx + C)/(x² + bx + c)</td></tr>
</table>
<p>(In the last row x² + bx + c cannot be factorised further.) To find the constants, clear the denominators and either <b>put convenient values of x</b> (the roots) or <b>compare coefficients</b>. Each piece then integrates to a logarithm, a power, or a tan⁻¹/log term.</p>
<p>Example: 1/((x + 1)(x + 2)) = 1/(x + 1) − 1/(x + 2), so the integral is log|(x + 1)/(x + 2)| + C.</p>
"""),
("Integration by parts", """
<p>From the product rule, d/dx(uv) = u v′ + v u′. Integrating both sides gives the rule for a product of two functions:</p>
<p class="eq">∫ u·v dx = u ∫ v dx − ∫ [u′ · ∫ v dx] dx</p>
<p>Choose the <b>first function u</b> by the order <b>ILATE</b> — Inverse trigonometric, Logarithmic, Algebraic, Trigonometric, Exponential — so that u gets simpler on differentiating. Add only one C, at the end.</p>
<ul>
  <li>∫ x cos x dx = x sin x − ∫ sin x dx = x sin x + cos x + C.</li>
  <li>∫ log x dx: take log x as the first function and 1 as the second: x log x − x + C. The same trick works for ∫ sin⁻¹x dx and ∫ tan⁻¹x dx.</li>
  <li>∫ x² eˣ dx needs the rule twice: eˣ(x² − 2x + 2) + C.</li>
</ul>
<p><b>A special form.</b> Since d/dx[eˣ f(x)] = eˣ[f(x) + f′(x)],</p>
<p class="eq">∫ eˣ [f(x) + f′(x)] dx = eˣ f(x) + C</p>
<p>Spot the pair f, f′ inside the bracket: ∫ eˣ (sin x + cos x) dx = eˣ sin x + C; ∫ eˣ (x − 1)/x² dx = ∫ eˣ (1/x − 1/x²) dx = eˣ/x + C.</p>
"""),
("Integrals of √(x² ± a²) and √(a² − x²)", """
<p>By parts (root as first function, 1 as second) we get:</p>
<ul>
  <li>∫ √(x² − a²) dx = (x/2)√(x² − a²) − (a²/2) log|x + √(x² − a²)| + C</li>
  <li>∫ √(x² + a²) dx = (x/2)√(x² + a²) + (a²/2) log|x + √(x² + a²)| + C</li>
  <li>∫ √(a² − x²) dx = (x/2)√(a² − x²) + (a²/2) sin⁻¹(x/a) + C</li>
</ul>
<p>For ∫ √(ax² + bx + c) dx, complete the square first. Example: x² + 4x + 6 = (x + 2)² + (√2)², so ∫ √(x² + 4x + 6) dx = ((x + 2)/2)√(x² + 4x + 6) + log|x + 2 + √(x² + 4x + 6)| + C.</p>
"""),
("Definite integrals and the fundamental theorem of calculus", """
<p>The <b>definite integral</b> ∫ₐᵇ f(x) dx has a unique value; a is the lower limit and b the upper limit. Geometrically, for f(x) ≥ 0 on [a, b] it is the <b>area</b> of the region bounded by y = f(x), the x-axis and the lines x = a, x = b (Fig. 2).</p>
<p><b>Area function.</b> Fix a and let the right edge move: A(x) = ∫ₐˣ f(t) dt is the area from a up to x.</p>
<p><b>First fundamental theorem.</b> If f is continuous on [a, b], then A′(x) = f(x) for every x in [a, b]. Reason (Fig. 2): when x increases to x + h, the area grows by a thin strip of width h and height about f(x), so [A(x + h) − A(x)]/h → f(x) as h → 0. Thus the area function is an antiderivative of f.</p>
<p><b>Second fundamental theorem.</b> If F is any antiderivative of a continuous f on [a, b], then</p>
<p class="eq">∫ₐᵇ f(x) dx = [F(x)]ₐᵇ = F(b) − F(a)</p>
<p>The constant C cancels in the subtraction, so it is never written in a definite integral. (In these notes, a limit with no Unicode superscript is written with ^, e.g. ∫₀^(π/2) means the integral from 0 to π/2.) Method: (i) find the indefinite integral F(x); (ii) evaluate F(b) − F(a). Example: ∫₁² x² dx = [x³/3]₁² = 8/3 − 1/3 = 7/3. The theorem is stated without proof in the syllabus.</p>
<p><i>Syllabus note:</i> the definite integral as the limit of a sum is not in the 2026–27 syllabus.</p>
"""),
("Evaluating definite integrals by substitution", """
<p>When you substitute t = g(x) in a definite integral, <b>change the limits too</b>: x = a becomes t = g(a) and x = b becomes t = g(b). Then there is no need to return to x.</p>
<p>Example: ∫₀¹ 5x⁴√(x⁵ + 1) dx. Put t = x⁵ + 1, dt = 5x⁴ dx; when x = 0, t = 1 and when x = 1, t = 2. The integral becomes ∫₁² √t dt = (2/3)[t^(3/2)]₁² = (2/3)(2√2 − 1) = (4√2 − 2)/3.</p>
"""),
("Properties of definite integrals", """
<p>These let you evaluate integrals whose antiderivative is hard to find. Learn each with its condition.</p>
<ul>
  <li><b>P0</b>: ∫ₐᵇ f(x) dx = ∫ₐᵇ f(t) dt — the variable is a dummy.</li>
  <li><b>P1</b>: interchanging the limits changes the sign — the integral from b to a equals −∫ₐᵇ f(x) dx; in particular the integral from a to a is 0.</li>
  <li><b>P2</b>: ∫ₐᵇ f(x) dx = ∫ₐᶜ f(x) dx + (integral from c to b of f(x) dx) for any c — used to split at the point where a modulus or greatest-integer function changes form.</li>
  <li><b>P3</b>: ∫ₐᵇ f(x) dx = ∫ₐᵇ f(a + b − x) dx.</li>
  <li><b>P4</b>: ∫₀ᵃ f(x) dx = ∫₀ᵃ f(a − x) dx (a special case of P3).</li>
  <li><b>P5</b>: ∫₀²ᵃ f(x) dx = ∫₀ᵃ f(x) dx + ∫₀ᵃ f(2a − x) dx.</li>
  <li><b>P6</b>: ∫₀²ᵃ f(x) dx = 2∫₀ᵃ f(x) dx if f(2a − x) = f(x), and = 0 if f(2a − x) = −f(x).</li>
  <li><b>P7</b>: ∫₋ₐᵃ f(x) dx = 2∫₀ᵃ f(x) dx if f is <b>even</b> (f(−x) = f(x)), and = 0 if f is <b>odd</b> (f(−x) = −f(x)) — see Fig. 3.</li>
</ul>
<p><b>The P4 trick.</b> Call the integral I, apply P4 to get a second expression for I, and <b>add the two</b> so that the awkward part cancels. For I = ∫₀^(π/2) sin x/(sin x + cos x) dx, P4 replaces sin x by cos x and cos x by sin x, giving I = ∫₀^(π/2) cos x/(cos x + sin x) dx. Adding, 2I = ∫₀^(π/2) 1 dx = π/2, so I = π/4.</p>
<p><b>Modulus functions.</b> For ∫ |f(x)| dx, find where f(x) changes sign, split the interval there with P2, and drop the modulus with the correct sign on each part. Example: ∫₀⁴ |x − 1| dx = ∫₀¹ (1 − x) dx + ∫₁⁴ (x − 1) dx = ½ + 9/2 = 5.</p>
<p><b>Odd functions.</b> P7 settles many questions at once: the integral of sin⁷x from −π/2 to π/2 is 0, since sin⁷(−x) = −sin⁷x is odd.</p>
"""),
],
"diagrams": [
("family-of-curves", "Geometrical meaning of ∫2x dx = x² + C: a family of parabolas, one for each value of C. At x = 1 every curve has slope 2, so all the tangents there are parallel.", """
<svg viewBox="0 0 540 430" role="img" aria-labelledby="t-fam" xmlns="http://www.w3.org/2000/svg">
<title id="t-fam">Family of curves y = x squared plus C for C = minus 2 to 3, with parallel tangents where they cross the line x = 1</title>
<defs><marker id="ax-fam" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<g stroke="#374151" stroke-width="1.4"><line x1="23.0" y1="320" x2="464.0" y2="320" marker-end="url(#ax-fam)"/><line x1="240" y1="416.0" x2="240" y2="56.0" marker-end="url(#ax-fam)"/></g>
<g stroke="#374151" stroke-width="1.2"><line x1="30.0" y1="316" x2="30.0" y2="324"/><line x1="100.0" y1="316" x2="100.0" y2="324"/><line x1="170.0" y1="316" x2="170.0" y2="324"/><line x1="310.0" y1="316" x2="310.0" y2="324"/><line x1="380.0" y1="316" x2="380.0" y2="324"/><line x1="450.0" y1="316" x2="450.0" y2="324"/><line x1="236" y1="170.0" x2="244" y2="170.0"/></g>
<line x1="310.0" y1="410.0" x2="310.0" y2="62.0" stroke="#9ca3af" stroke-width="1.4" stroke-dasharray="5 4"/>
<path d="M30.0 110.0 L35.2 123.3 L40.5 136.3 L45.8 149.0 L51.0 161.3 L56.2 173.3 L61.5 184.9 L66.8 196.2 L72.0 207.2 L77.2 217.8 L82.5 228.1 L87.8 238.1 L93.0 247.7 L98.2 257.0 L103.5 265.9 L108.8 274.5 L114.0 282.8 L119.2 290.7 L124.5 298.3 L129.8 305.6 L135.0 312.5 L140.2 319.1 L145.5 325.3 L150.8 331.2 L156.0 336.8 L161.2 342.0 L166.5 346.9 L171.8 351.5 L177.0 355.7 L182.2 359.6 L187.5 363.1 L192.8 366.3 L198.0 369.2 L203.2 371.7 L208.5 373.9 L213.8 375.8 L219.0 377.3 L224.2 378.5 L229.5 379.3 L234.8 379.8 L240.0 380.0 L245.2 379.8 L250.5 379.3 L255.8 378.5 L261.0 377.3 L266.2 375.8 L271.5 373.9 L276.8 371.7 L282.0 369.2 L287.2 366.3 L292.5 363.1 L297.8 359.6 L303.0 355.7 L308.2 351.5 L313.5 346.9 L318.8 342.0 L324.0 336.8 L329.2 331.2 L334.5 325.3 L339.8 319.1 L345.0 312.5 L350.2 305.6 L355.5 298.3 L360.8 290.7 L366.0 282.8 L371.2 274.5 L376.5 265.9 L381.8 257.0 L387.0 247.7 L392.2 238.1 L397.5 228.1 L402.8 217.8 L408.0 207.2 L413.2 196.2 L418.5 184.9 L423.8 173.3 L429.0 161.3 L434.2 149.0 L439.5 136.3 L444.8 123.3 L450.0 110.0" fill="none" stroke="#7c3aed" stroke-width="2.2"/>
<line x1="287.6" y1="369.2" x2="332.4" y2="330.8" stroke="#111827" stroke-width="1.6"/>
<circle cx="310.0" cy="350.0" r="3.2" fill="#7c3aed"/>
<line x1="470" y1="238" x2="492" y2="238" stroke="#7c3aed" stroke-width="3"/><text x="498" y="242" font-size="12" font-weight="700" fill="#7c3aed">C = −2</text>
<path d="M30.0 80.0 L35.2 93.3 L40.5 106.3 L45.8 119.0 L51.0 131.3 L56.2 143.3 L61.5 154.9 L66.8 166.2 L72.0 177.2 L77.2 187.8 L82.5 198.1 L87.8 208.1 L93.0 217.7 L98.2 227.0 L103.5 235.9 L108.8 244.5 L114.0 252.8 L119.2 260.7 L124.5 268.3 L129.8 275.6 L135.0 282.5 L140.2 289.1 L145.5 295.3 L150.8 301.2 L156.0 306.8 L161.2 312.0 L166.5 316.9 L171.8 321.5 L177.0 325.7 L182.2 329.6 L187.5 333.1 L192.8 336.3 L198.0 339.2 L203.2 341.7 L208.5 343.9 L213.8 345.8 L219.0 347.3 L224.2 348.5 L229.5 349.3 L234.8 349.8 L240.0 350.0 L245.2 349.8 L250.5 349.3 L255.8 348.5 L261.0 347.3 L266.2 345.8 L271.5 343.9 L276.8 341.7 L282.0 339.2 L287.2 336.3 L292.5 333.1 L297.8 329.6 L303.0 325.7 L308.2 321.5 L313.5 316.9 L318.8 312.0 L324.0 306.8 L329.2 301.2 L334.5 295.3 L339.8 289.1 L345.0 282.5 L350.2 275.6 L355.5 268.3 L360.8 260.7 L366.0 252.8 L371.2 244.5 L376.5 235.9 L381.8 227.0 L387.0 217.7 L392.2 208.1 L397.5 198.1 L402.8 187.8 L408.0 177.2 L413.2 166.2 L418.5 154.9 L423.8 143.3 L429.0 131.3 L434.2 119.0 L439.5 106.3 L444.8 93.3 L450.0 80.0" fill="none" stroke="#0891b2" stroke-width="2.2"/>
<line x1="287.6" y1="339.2" x2="332.4" y2="300.8" stroke="#111827" stroke-width="1.6"/>
<circle cx="310.0" cy="320.0" r="3.2" fill="#0891b2"/>
<line x1="470" y1="214" x2="492" y2="214" stroke="#0891b2" stroke-width="3"/><text x="498" y="218" font-size="12" font-weight="700" fill="#0891b2">C = −1</text>
<path d="M34.7 62.0 L39.9 74.7 L45.0 87.2 L50.1 99.2 L55.2 111.0 L60.4 122.5 L65.5 133.6 L70.6 144.4 L75.8 154.9 L80.9 165.0 L86.0 174.9 L91.2 184.4 L96.3 193.6 L101.4 202.4 L106.6 211.0 L111.7 219.2 L116.8 227.1 L122.0 234.7 L127.1 242.0 L132.2 248.9 L137.4 255.5 L142.5 261.8 L147.6 267.8 L152.8 273.4 L157.9 278.7 L163.0 283.7 L168.2 288.4 L173.3 292.7 L178.4 296.8 L183.5 300.5 L188.7 303.9 L193.8 306.9 L198.9 309.7 L204.1 312.1 L209.2 314.2 L214.3 316.0 L219.5 317.4 L224.6 318.5 L229.7 319.4 L234.9 319.8 L240.0 320.0 L245.1 319.8 L250.3 319.4 L255.4 318.5 L260.5 317.4 L265.7 316.0 L270.8 314.2 L275.9 312.1 L281.1 309.7 L286.2 306.9 L291.3 303.9 L296.5 300.5 L301.6 296.8 L306.7 292.7 L311.8 288.4 L317.0 283.7 L322.1 278.7 L327.2 273.4 L332.4 267.8 L337.5 261.8 L342.6 255.5 L347.8 248.9 L352.9 242.0 L358.0 234.7 L363.2 227.1 L368.3 219.2 L373.4 211.0 L378.6 202.4 L383.7 193.6 L388.8 184.4 L394.0 174.9 L399.1 165.0 L404.2 154.9 L409.4 144.4 L414.5 133.6 L419.6 122.5 L424.8 111.0 L429.9 99.2 L435.0 87.2 L440.1 74.7 L445.3 62.0" fill="none" stroke="#1d4ed8" stroke-width="2.2"/>
<line x1="287.6" y1="309.2" x2="332.4" y2="270.8" stroke="#111827" stroke-width="1.6"/>
<circle cx="310.0" cy="290.0" r="3.2" fill="#1d4ed8"/>
<line x1="470" y1="190" x2="492" y2="190" stroke="#1d4ed8" stroke-width="3"/><text x="498" y="194" font-size="12" font-weight="700" fill="#1d4ed8">C = 0</text>
<path d="M47.0 62.0 L51.8 73.3 L56.7 84.2 L61.5 94.9 L66.3 105.3 L71.1 115.4 L76.0 125.3 L80.8 134.8 L85.6 144.1 L90.4 153.1 L95.3 161.8 L100.1 170.2 L104.9 178.3 L109.7 186.1 L114.6 193.7 L119.4 200.9 L124.2 207.9 L129.0 214.6 L133.9 221.0 L138.7 227.2 L143.5 233.0 L148.3 238.6 L153.2 243.8 L158.0 248.8 L162.8 253.5 L167.6 257.9 L172.5 262.1 L177.3 265.9 L182.1 269.5 L186.9 272.8 L191.8 275.8 L196.6 278.5 L201.4 280.9 L206.2 283.0 L211.1 284.9 L215.9 286.4 L220.7 287.7 L225.5 288.7 L230.4 289.4 L235.2 289.9 L240.0 290.0 L244.8 289.9 L249.6 289.4 L254.5 288.7 L259.3 287.7 L264.1 286.4 L268.9 284.9 L273.8 283.0 L278.6 280.9 L283.4 278.5 L288.2 275.8 L293.1 272.8 L297.9 269.5 L302.7 265.9 L307.5 262.1 L312.4 257.9 L317.2 253.5 L322.0 248.8 L326.8 243.8 L331.7 238.6 L336.5 233.0 L341.3 227.2 L346.1 221.0 L351.0 214.6 L355.8 207.9 L360.6 200.9 L365.4 193.7 L370.3 186.1 L375.1 178.3 L379.9 170.2 L384.7 161.8 L389.6 153.1 L394.4 144.1 L399.2 134.8 L404.0 125.3 L408.9 115.4 L413.7 105.3 L418.5 94.9 L423.3 84.2 L428.2 73.3 L433.0 62.0" fill="none" stroke="#15803d" stroke-width="2.2"/>
<line x1="287.6" y1="279.2" x2="332.4" y2="240.8" stroke="#111827" stroke-width="1.6"/>
<circle cx="310.0" cy="260.0" r="3.2" fill="#15803d"/>
<line x1="470" y1="166" x2="492" y2="166" stroke="#15803d" stroke-width="3"/><text x="498" y="170" font-size="12" font-weight="700" fill="#15803d">C = 1</text>
<path d="M60.2 62.0 L64.7 71.8 L69.2 81.3 L73.7 90.6 L78.2 99.6 L82.6 108.4 L87.1 116.9 L91.6 125.2 L96.1 133.3 L100.6 141.1 L105.1 148.6 L109.6 155.9 L114.1 163.0 L118.6 169.8 L123.1 176.3 L127.6 182.7 L132.1 188.7 L136.6 194.5 L141.1 200.1 L145.6 205.4 L150.1 210.5 L154.6 215.3 L159.1 219.9 L163.6 224.2 L168.1 228.3 L172.6 232.2 L177.1 235.7 L181.6 239.1 L186.1 242.2 L190.5 245.0 L195.0 247.6 L199.5 250.0 L204.0 252.1 L208.5 253.9 L213.0 255.5 L217.5 256.9 L222.0 258.0 L226.5 258.9 L231.0 259.5 L235.5 259.9 L240.0 260.0 L244.5 259.9 L249.0 259.5 L253.5 258.9 L258.0 258.0 L262.5 256.9 L267.0 255.5 L271.5 253.9 L276.0 252.1 L280.5 250.0 L285.0 247.6 L289.5 245.0 L293.9 242.2 L298.4 239.1 L302.9 235.7 L307.4 232.2 L311.9 228.3 L316.4 224.2 L320.9 219.9 L325.4 215.3 L329.9 210.5 L334.4 205.4 L338.9 200.1 L343.4 194.5 L347.9 188.7 L352.4 182.7 L356.9 176.3 L361.4 169.8 L365.9 163.0 L370.4 155.9 L374.9 148.6 L379.4 141.1 L383.9 133.3 L388.4 125.2 L392.9 116.9 L397.4 108.4 L401.8 99.6 L406.3 90.6 L410.8 81.3 L415.3 71.8 L419.8 62.0" fill="none" stroke="#ca8a04" stroke-width="2.2"/>
<line x1="287.6" y1="249.2" x2="332.4" y2="210.8" stroke="#111827" stroke-width="1.6"/>
<circle cx="310.0" cy="230.0" r="3.2" fill="#ca8a04"/>
<line x1="470" y1="142" x2="492" y2="142" stroke="#ca8a04" stroke-width="3"/><text x="498" y="146" font-size="12" font-weight="700" fill="#ca8a04">C = 2</text>
<path d="M74.3 62.0 L78.5 70.3 L82.6 78.4 L86.8 86.3 L90.9 93.9 L95.1 101.4 L99.2 108.6 L103.3 115.7 L107.5 122.5 L111.6 129.1 L115.8 135.5 L119.9 141.7 L124.0 147.7 L128.2 153.5 L132.3 159.0 L136.5 164.4 L140.6 169.5 L144.8 174.5 L148.9 179.2 L153.0 183.7 L157.2 188.0 L161.3 192.1 L165.5 196.0 L169.6 199.7 L173.7 203.1 L177.9 206.4 L182.0 209.4 L186.2 212.3 L190.3 214.9 L194.4 217.3 L198.6 219.5 L202.7 221.5 L206.9 223.3 L211.0 224.9 L215.2 226.2 L219.3 227.4 L223.4 228.3 L227.6 229.1 L231.7 229.6 L235.9 229.9 L240.0 230.0 L244.1 229.9 L248.3 229.6 L252.4 229.1 L256.6 228.3 L260.7 227.4 L264.8 226.2 L269.0 224.9 L273.1 223.3 L277.3 221.5 L281.4 219.5 L285.6 217.3 L289.7 214.9 L293.8 212.3 L298.0 209.4 L302.1 206.4 L306.3 203.1 L310.4 199.7 L314.5 196.0 L318.7 192.1 L322.8 188.0 L327.0 183.7 L331.1 179.2 L335.2 174.5 L339.4 169.5 L343.5 164.4 L347.7 159.0 L351.8 153.5 L356.0 147.7 L360.1 141.7 L364.2 135.5 L368.4 129.1 L372.5 122.5 L376.7 115.7 L380.8 108.6 L384.9 101.4 L389.1 93.9 L393.2 86.3 L397.4 78.4 L401.5 70.3 L405.7 62.0" fill="none" stroke="#b91c1c" stroke-width="2.2"/>
<line x1="287.6" y1="219.2" x2="332.4" y2="180.8" stroke="#111827" stroke-width="1.6"/>
<circle cx="310.0" cy="200.0" r="3.2" fill="#b91c1c"/>
<line x1="470" y1="118" x2="492" y2="118" stroke="#b91c1c" stroke-width="3"/><text x="498" y="122" font-size="12" font-weight="700" fill="#b91c1c">C = 3</text>
<g font-size="12"><text x="30.0" y="338" text-anchor="middle">−3</text><text x="100.0" y="338" text-anchor="middle">−2</text><text x="170.0" y="338" text-anchor="middle">−1</text><text x="380.0" y="338" text-anchor="middle">2</text><text x="450.0" y="338" text-anchor="middle">3</text><text x="320.0" y="338" text-anchor="start">1</text><text x="232" y="174.0" text-anchor="end">5</text><text x="234" y="336" text-anchor="end">O</text><text x="467.5" y="324">x</text><text x="248" y="62.0">y</text><text x="316.0" y="407.0" fill="#6b7280">x = 1</text></g>
<g font-size="12.5"><text x="16" y="24" font-weight="700">y = x² + C, i.e. ∫2x dx</text><line x1="16" y1="40" x2="40" y2="40" stroke="#111827" stroke-width="1.6"/><text x="46" y="44">tangents at x = 1: slope 2</text></g>
</g></svg>
"""),
("area-function", "The definite integral as area. A(x) = ∫ₐˣ f(t) dt is the shaded area; moving x to x + h adds a strip of area about f(x)·h, so A′(x) = f(x) (first fundamental theorem).", """
<svg viewBox="0 0 540 340" role="img" aria-labelledby="t-area" xmlns="http://www.w3.org/2000/svg">
<title id="t-area">Area function A of x equals the integral from a to x of f of t, shaded under a curve, with a thin strip of width h at x</title>
<defs><marker id="ax-area" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<path d="M122.8 280.0 L122.8 177.2 L125.9 175.5 L129.0 173.8 L132.2 172.1 L135.3 170.5 L138.4 168.9 L141.5 167.3 L144.6 165.8 L147.8 164.3 L150.9 162.8 L154.0 161.4 L157.1 160.0 L160.2 158.7 L163.4 157.4 L166.5 156.2 L169.6 155.1 L172.7 153.9 L175.8 152.9 L179.0 151.9 L182.1 150.9 L185.2 150.1 L188.3 149.2 L191.4 148.5 L194.6 147.8 L197.7 147.1 L200.8 146.5 L203.9 146.0 L207.0 145.6 L210.2 145.2 L213.3 144.8 L216.4 144.6 L219.5 144.3 L222.6 144.2 L225.8 144.1 L228.9 144.0 L232.0 144.1 L235.1 144.1 L238.2 144.2 L241.4 144.4 L244.5 144.6 L247.6 144.9 L250.7 145.2 L253.8 145.5 L257.0 145.9 L260.1 146.4 L263.2 146.8 L266.3 147.3 L269.4 147.9 L272.6 148.4 L275.7 149.0 L278.8 149.6 L281.9 150.3 L285.0 150.9 L288.2 151.6 L291.3 152.2 L294.4 152.9 L297.5 153.6 L300.6 154.3 L303.8 155.0 L306.9 155.6 L310.0 156.3 L310.0 280.0 Z" fill="#1d4ed8" fill-opacity=".16" stroke="none"/>
<path d="M310.0 280.0 L310.0 156.3 L312.1 156.7 L314.2 157.2 L316.2 157.6 L318.3 158.0 L320.4 158.4 L322.5 158.8 L324.6 159.2 L326.6 159.6 L328.7 159.9 L330.8 160.3 L332.9 160.6 L335.0 160.9 L337.0 161.2 L339.1 161.5 L341.2 161.8 L343.3 162.0 L345.4 162.2 L347.4 162.4 L349.5 162.6 L351.6 162.8 L351.6 280.0 Z" fill="#ca8a04" fill-opacity=".45" stroke="#a16207" stroke-width="1"/>
<g stroke="#9ca3af" stroke-dasharray="4 4" stroke-width="1.2"><line x1="466.0" y1="280" x2="466.0" y2="121.4"/></g>
<g stroke="#374151" stroke-width="1.2"><line x1="122.8" y1="280" x2="122.8" y2="177.2"/><line x1="310.0" y1="280" x2="310.0" y2="156.3"/></g>
<g stroke="#374151" stroke-width="1.4"><line x1="30" y1="280" x2="520" y2="280" marker-end="url(#ax-area)"/><line x1="50" y1="300" x2="50" y2="24" marker-end="url(#ax-area)"/></g>
<path d="M65.6 209.0 L69.3 207.1 L73.1 205.2 L76.8 203.2 L80.5 201.2 L84.2 199.1 L88.0 197.0 L91.7 194.9 L95.4 192.8 L99.1 190.7 L102.9 188.5 L106.6 186.4 L110.3 184.2 L114.0 182.1 L117.8 180.0 L121.5 177.9 L125.2 175.9 L129.0 173.8 L132.7 171.9 L136.4 169.9 L140.1 168.0 L143.9 166.1 L147.6 164.4 L151.3 162.6 L155.0 160.9 L158.8 159.3 L162.5 157.8 L166.2 156.3 L169.9 154.9 L173.7 153.6 L177.4 152.4 L181.1 151.2 L184.9 150.2 L188.6 149.2 L192.3 148.3 L196.0 147.5 L199.8 146.7 L203.5 146.1 L207.2 145.5 L210.9 145.1 L214.7 144.7 L218.4 144.4 L222.1 144.2 L225.8 144.1 L229.6 144.0 L233.3 144.1 L237.0 144.2 L240.8 144.4 L244.5 144.6 L248.2 144.9 L251.9 145.3 L255.7 145.8 L259.4 146.3 L263.1 146.8 L266.8 147.4 L270.6 148.1 L274.3 148.8 L278.0 149.5 L281.7 150.2 L285.5 151.0 L289.2 151.8 L292.9 152.6 L296.7 153.4 L300.4 154.2 L304.1 155.0 L307.8 155.8 L311.6 156.6 L315.3 157.4 L319.0 158.1 L322.7 158.9 L326.5 159.5 L330.2 160.2 L333.9 160.8 L337.6 161.3 L341.4 161.8 L345.1 162.2 L348.8 162.5 L352.6 162.8 L356.3 163.0 L360.0 163.1 L363.7 163.2 L367.5 163.1 L371.2 163.0 L374.9 162.7 L378.6 162.4 L382.4 161.9 L386.1 161.3 L389.8 160.7 L393.5 159.9 L397.3 159.0 L401.0 158.0 L404.7 156.9 L408.5 155.6 L412.2 154.2 L415.9 152.8 L419.6 151.1 L423.4 149.4 L427.1 147.6 L430.8 145.6 L434.5 143.5 L438.3 141.3 L442.0 139.0 L445.7 136.6 L449.4 134.0 L453.2 131.4 L456.9 128.6 L460.6 125.7 L464.4 122.8 L468.1 119.7 L471.8 116.5 L475.5 113.3 L479.3 109.9 L483.0 106.5 L486.7 103.0 L490.4 99.4 L494.2 95.8 L497.9 92.1 L501.6 88.3 L505.3 84.5 L509.1 80.6 L512.8 76.7" fill="none" stroke="#15803d" stroke-width="2.6"/>
<g font-size="12.5"><text x="122.8" y="298" text-anchor="middle">a</text><text x="310.0" y="298" text-anchor="middle">x</text><text x="355.6" y="298" text-anchor="start">x + h</text><text x="466.0" y="298" text-anchor="middle">b</text><text x="42" y="296" text-anchor="end">O</text><text x="522" y="298" text-anchor="end">x</text><text x="58" y="32">y</text></g>
<text x="216.4" y="230.0" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8">A(x)</text>
<text x="216.4" y="250.0" text-anchor="middle" font-size="12.5" fill="#1d4ed8">= ∫ₐˣ f(t) dt</text>
<text x="481.6" y="82.8" text-anchor="end" font-size="13" font-weight="700" fill="#15803d">y = f(x)</text>
<line x1="330.8" y1="240.0" x2="375.0" y2="240.0" stroke="#a16207" stroke-width="1.2"/>
<text x="377.6" y="244.0" font-size="12.5" fill="#a16207">strip ≈ f(x)·h</text>
<g font-size="12.5"><text x="76" y="30" font-weight="700">Fundamental theorem:</text><text x="76" y="48">A′(x) = f(x), and</text><text x="76" y="66">∫ₐᵇ f(x) dx = F(b) − F(a)</text></g>
</g></svg>
"""),
("even-odd-integrals", "Property P7. For an even function the areas on either side of the y-axis are equal; for an odd function they are equal in size but opposite in sign, so the integral from −a to a is zero.", """
<svg viewBox="0 0 560 300" role="img" aria-labelledby="t-eo" xmlns="http://www.w3.org/2000/svg">
<title id="t-eo">Integral from minus a to a: equal areas for an even function, cancelling areas for an odd function</title>
<defs><marker id="ax-eo" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="140" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="#1d4ed8">Even: f(−x) = f(x)</text>
<path d="M48.0 200.0 L48.0 135.2 L49.5 136.9 L51.1 138.5 L52.6 140.1 L54.1 141.7 L55.7 143.2 L57.2 144.8 L58.7 146.3 L60.3 147.7 L61.8 149.2 L63.3 150.6 L64.9 152.0 L66.4 153.3 L67.9 154.7 L69.5 156.0 L71.0 157.2 L72.5 158.5 L74.1 159.7 L75.6 160.9 L77.1 162.1 L78.7 163.2 L80.2 164.3 L81.7 165.4 L83.3 166.4 L84.8 167.5 L86.3 168.4 L87.9 169.4 L89.4 170.4 L90.9 171.3 L92.5 172.1 L94.0 173.0 L95.5 173.8 L97.1 174.6 L98.6 175.4 L100.1 176.1 L101.7 176.8 L103.2 177.5 L104.7 178.2 L106.3 178.8 L107.8 179.4 L109.3 180.0 L110.9 180.5 L112.4 181.1 L113.9 181.6 L115.5 182.0 L117.0 182.4 L118.5 182.9 L120.1 183.2 L121.6 183.6 L123.1 183.9 L124.7 184.2 L126.2 184.5 L127.7 184.7 L129.3 184.9 L130.8 185.1 L132.3 185.2 L133.9 185.4 L135.4 185.5 L136.9 185.5 L138.5 185.6 L140.0 185.6 L140.0 200.0 Z" fill="#1d4ed8" fill-opacity=".18" stroke="none"/>
<path d="M140.0 200.0 L140.0 185.6 L141.5 185.6 L143.1 185.5 L144.6 185.5 L146.1 185.4 L147.7 185.2 L149.2 185.1 L150.7 184.9 L152.3 184.7 L153.8 184.5 L155.3 184.2 L156.9 183.9 L158.4 183.6 L159.9 183.2 L161.5 182.9 L163.0 182.4 L164.5 182.0 L166.1 181.6 L167.6 181.1 L169.1 180.5 L170.7 180.0 L172.2 179.4 L173.7 178.8 L175.3 178.2 L176.8 177.5 L178.3 176.8 L179.9 176.1 L181.4 175.4 L182.9 174.6 L184.5 173.8 L186.0 173.0 L187.5 172.1 L189.1 171.3 L190.6 170.4 L192.1 169.4 L193.7 168.4 L195.2 167.5 L196.7 166.4 L198.3 165.4 L199.8 164.3 L201.3 163.2 L202.9 162.1 L204.4 160.9 L205.9 159.7 L207.5 158.5 L209.0 157.2 L210.5 156.0 L212.1 154.7 L213.6 153.3 L215.1 152.0 L216.7 150.6 L218.2 149.2 L219.7 147.7 L221.3 146.3 L222.8 144.8 L224.3 143.2 L225.9 141.7 L227.4 140.1 L228.9 138.5 L230.5 136.9 L232.0 135.2 L232.0 200.0 Z" fill="#1d4ed8" fill-opacity=".18" stroke="none"/>
<g stroke="#374151" stroke-width="1.4"><line x1="11.2" y1="200" x2="273.4" y2="200" marker-end="url(#ax-eo)"/><line x1="140" y1="218.0" x2="140" y2="92.0" marker-end="url(#ax-eo)"/></g>
<path d="M25.0 106.9 L27.3 110.0 L29.6 113.0 L31.9 116.0 L34.2 118.9 L36.5 121.8 L38.8 124.6 L41.1 127.4 L43.4 130.0 L45.7 132.6 L48.0 135.2 L50.3 137.7 L52.6 140.1 L54.9 142.5 L57.2 144.8 L59.5 147.0 L61.8 149.2 L64.1 151.3 L66.4 153.3 L68.7 155.3 L71.0 157.2 L73.3 159.1 L75.6 160.9 L77.9 162.6 L80.2 164.3 L82.5 165.9 L84.8 167.5 L87.1 168.9 L89.4 170.4 L91.7 171.7 L94.0 173.0 L96.3 174.2 L98.6 175.4 L100.9 176.5 L103.2 177.5 L105.5 178.5 L107.8 179.4 L110.1 180.3 L112.4 181.1 L114.7 181.8 L117.0 182.4 L119.3 183.0 L121.6 183.6 L123.9 184.1 L126.2 184.5 L128.5 184.8 L130.8 185.1 L133.1 185.3 L135.4 185.5 L137.7 185.6 L140.0 185.6 L142.3 185.6 L144.6 185.5 L146.9 185.3 L149.2 185.1 L151.5 184.8 L153.8 184.5 L156.1 184.1 L158.4 183.6 L160.7 183.0 L163.0 182.4 L165.3 181.8 L167.6 181.1 L169.9 180.3 L172.2 179.4 L174.5 178.5 L176.8 177.5 L179.1 176.5 L181.4 175.4 L183.7 174.2 L186.0 173.0 L188.3 171.7 L190.6 170.4 L192.9 168.9 L195.2 167.5 L197.5 165.9 L199.8 164.3 L202.1 162.6 L204.4 160.9 L206.7 159.1 L209.0 157.2 L211.3 155.3 L213.6 153.3 L215.9 151.3 L218.2 149.2 L220.5 147.0 L222.8 144.8 L225.1 142.5 L227.4 140.1 L229.7 137.7 L232.0 135.2 L234.3 132.6 L236.6 130.0 L238.9 127.4 L241.2 124.6 L243.5 121.8 L245.8 118.9 L248.1 116.0 L250.4 113.0 L252.7 110.0 L255.0 106.9" fill="none" stroke="#1d4ed8" stroke-width="2.6"/>
<g stroke="#374151" stroke-width="1.2" stroke-dasharray="3 3"><line x1="48.0" y1="200" x2="48.0" y2="135.2"/><line x1="232.0" y1="200" x2="232.0" y2="135.2"/></g>
<g font-size="12.5"><text x="48.0" y="216" text-anchor="middle">−a</text><text x="232.0" y="216" text-anchor="middle">a</text><text x="134" y="216" text-anchor="end">O</text></g>
<g font-size="12.5"><text x="140" y="266" text-anchor="middle">the two areas are equal</text><text x="140" y="286" text-anchor="middle" font-weight="700" fill="#1d4ed8">∫₋ₐᵃ f = 2∫₀ᵃ f</text></g>
<text x="420" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="#15803d">Odd: f(−x) = −f(x)</text>
<path d="M328.0 150.0 L328.0 213.4 L329.5 210.2 L331.1 207.2 L332.6 204.3 L334.1 201.5 L335.7 198.8 L337.2 196.2 L338.7 193.7 L340.3 191.2 L341.8 188.9 L343.3 186.7 L344.9 184.5 L346.4 182.4 L347.9 180.5 L349.5 178.6 L351.0 176.7 L352.5 175.0 L354.1 173.3 L355.6 171.7 L357.1 170.2 L358.7 168.8 L360.2 167.4 L361.7 166.1 L363.3 164.9 L364.8 163.7 L366.3 162.6 L367.9 161.5 L369.4 160.5 L370.9 159.6 L372.5 158.7 L374.0 157.9 L375.5 157.2 L377.1 156.4 L378.6 155.8 L380.1 155.2 L381.7 154.6 L383.2 154.1 L384.7 153.6 L386.3 153.1 L387.8 152.7 L389.3 152.3 L390.9 152.0 L392.4 151.7 L393.9 151.4 L395.5 151.2 L397.0 151.0 L398.5 150.8 L400.1 150.6 L401.6 150.5 L403.1 150.4 L404.7 150.3 L406.2 150.2 L407.7 150.2 L409.3 150.1 L410.8 150.1 L412.3 150.0 L413.9 150.0 L415.4 150.0 L416.9 150.0 L418.5 150.0 L420.0 150.0 L420.0 150.0 Z" fill="#b91c1c" fill-opacity=".18" stroke="none"/>
<path d="M420.0 150.0 L420.0 150.0 L421.5 150.0 L423.1 150.0 L424.6 150.0 L426.1 150.0 L427.7 150.0 L429.2 149.9 L430.7 149.9 L432.3 149.8 L433.8 149.8 L435.3 149.7 L436.9 149.6 L438.4 149.5 L439.9 149.4 L441.5 149.2 L443.0 149.0 L444.5 148.8 L446.1 148.6 L447.6 148.3 L449.1 148.0 L450.7 147.7 L452.2 147.3 L453.7 146.9 L455.3 146.4 L456.8 145.9 L458.3 145.4 L459.9 144.8 L461.4 144.2 L462.9 143.6 L464.5 142.8 L466.0 142.1 L467.5 141.3 L469.1 140.4 L470.6 139.5 L472.1 138.5 L473.7 137.4 L475.2 136.3 L476.7 135.1 L478.3 133.9 L479.8 132.6 L481.3 131.2 L482.9 129.8 L484.4 128.3 L485.9 126.7 L487.5 125.0 L489.0 123.3 L490.5 121.4 L492.1 119.5 L493.6 117.6 L495.1 115.5 L496.7 113.3 L498.2 111.1 L499.7 108.8 L501.3 106.3 L502.8 103.8 L504.3 101.2 L505.9 98.5 L507.4 95.7 L508.9 92.8 L510.5 89.8 L512.0 86.6 L512.0 150.0 Z" fill="#15803d" fill-opacity=".18" stroke="none"/>
<g stroke="#374151" stroke-width="1.4"><line x1="291.2" y1="150" x2="553.4" y2="150" marker-end="url(#ax-eo)"/><line x1="420" y1="243.6" x2="420" y2="42.0" marker-end="url(#ax-eo)"/></g>
<path d="M318.8 234.3 L320.8 229.4 L322.8 224.6 L324.9 220.0 L326.9 215.7 L328.9 211.5 L330.9 207.5 L333.0 203.6 L335.0 200.0 L337.0 196.5 L339.0 193.2 L341.1 190.0 L343.1 187.0 L345.1 184.2 L347.1 181.5 L349.2 178.9 L351.2 176.5 L353.2 174.2 L355.2 172.1 L357.3 170.1 L359.3 168.2 L361.3 166.5 L363.3 164.8 L365.4 163.3 L367.4 161.9 L369.4 160.5 L371.4 159.3 L373.4 158.2 L375.5 157.2 L377.5 156.2 L379.5 155.4 L381.5 154.6 L383.6 153.9 L385.6 153.3 L387.6 152.8 L389.6 152.3 L391.7 151.9 L393.7 151.5 L395.7 151.2 L397.7 150.9 L399.8 150.7 L401.8 150.5 L403.8 150.3 L405.8 150.2 L407.9 150.1 L409.9 150.1 L411.9 150.0 L413.9 150.0 L416.0 150.0 L418.0 150.0 L420.0 150.0 L422.0 150.0 L424.0 150.0 L426.1 150.0 L428.1 150.0 L430.1 149.9 L432.1 149.9 L434.2 149.8 L436.2 149.7 L438.2 149.5 L440.2 149.3 L442.3 149.1 L444.3 148.8 L446.3 148.5 L448.3 148.1 L450.4 147.7 L452.4 147.2 L454.4 146.7 L456.4 146.1 L458.5 145.4 L460.5 144.6 L462.5 143.8 L464.5 142.8 L466.6 141.8 L468.6 140.7 L470.6 139.5 L472.6 138.1 L474.6 136.7 L476.7 135.2 L478.7 133.5 L480.7 131.8 L482.7 129.9 L484.8 127.9 L486.8 125.8 L488.8 123.5 L490.8 121.1 L492.9 118.5 L494.9 115.8 L496.9 113.0 L498.9 110.0 L501.0 106.8 L503.0 103.5 L505.0 100.0 L507.0 96.4 L509.1 92.5 L511.1 88.5 L513.1 84.3 L515.1 80.0 L517.2 75.4 L519.2 70.6 L521.2 65.7" fill="none" stroke="#15803d" stroke-width="2.6"/>
<g stroke="#374151" stroke-width="1.2" stroke-dasharray="3 3"><line x1="328.0" y1="150" x2="328.0" y2="213.4"/><line x1="512.0" y1="150" x2="512.0" y2="86.6"/></g>
<g font-size="12.5"><text x="328.0" y="142" text-anchor="middle">−a</text><text x="512.0" y="166" text-anchor="middle">a</text><text x="414" y="166" text-anchor="end">O</text></g>
<g font-size="12.5"><text x="420" y="266" text-anchor="middle">+ area and − area cancel</text><text x="420" y="286" text-anchor="middle" font-weight="700" fill="#15803d">∫₋ₐᵃ f = 0</text></g>
<g font-size="12" font-weight="700"><text x="494" y="142" fill="#15803d">+</text><text x="340" y="166" fill="#b91c1c">−</text></g>
</g></svg>
"""),
("choosing-a-method", "A quick decision chart for choosing the method of integration in an exam.", """
<svg viewBox="0 0 560 430" role="img" aria-labelledby="t-flow" xmlns="http://www.w3.org/2000/svg">
<title id="t-flow">Flowchart for choosing a method of integration</title>
<defs><marker id="ax-flow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<rect x="20" y="20" width="250" height="56" rx="10" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.4"/>
<text x="145.0" y="43" text-anchor="middle" font-size="12.5">Is it a standard form</text><text x="145.0" y="61" text-anchor="middle" font-size="12.5">(after expanding / identities)?</text>
<rect x="330" y="20" width="210" height="56" rx="10" fill="#f0fdf4" stroke="#15803d" stroke-width="1.4"/>
<text x="435.0" y="43" text-anchor="middle" font-size="12.5" font-weight="700" fill="#166534">Write the answer from</text><text x="435.0" y="61" text-anchor="middle" font-size="12.5" fill="#166534">the formula table</text>
<line x1="270" y1="48.0" x2="328" y2="48.0" stroke="#374151" stroke-width="1.4" marker-end="url(#ax-flow)"/>
<text x="300.0" y="42.0" text-anchor="middle" font-size="12" font-weight="700" fill="#15803d">Yes</text>
<line x1="145.0" y1="76" x2="145.0" y2="98" stroke="#374151" stroke-width="1.4" marker-end="url(#ax-flow)"/>
<text x="153.0" y="93" font-size="12" font-weight="700" fill="#b91c1c">No</text>
<rect x="20" y="100" width="250" height="56" rx="10" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.4"/>
<text x="145.0" y="123" text-anchor="middle" font-size="12.5">Is there g′(x) beside</text><text x="145.0" y="141" text-anchor="middle" font-size="12.5">a function of g(x)?</text>
<rect x="330" y="100" width="210" height="56" rx="10" fill="#f0fdf4" stroke="#15803d" stroke-width="1.4"/>
<text x="435.0" y="123" text-anchor="middle" font-size="12.5" font-weight="700" fill="#166534">Substitute t = g(x)</text><text x="435.0" y="141" text-anchor="middle" font-size="12.5" fill="#166534">(dt = g′(x) dx)</text>
<line x1="270" y1="128.0" x2="328" y2="128.0" stroke="#374151" stroke-width="1.4" marker-end="url(#ax-flow)"/>
<text x="300.0" y="122.0" text-anchor="middle" font-size="12" font-weight="700" fill="#15803d">Yes</text>
<line x1="145.0" y1="156" x2="145.0" y2="178" stroke="#374151" stroke-width="1.4" marker-end="url(#ax-flow)"/>
<text x="153.0" y="173" font-size="12" font-weight="700" fill="#b91c1c">No</text>
<rect x="20" y="180" width="250" height="56" rx="10" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.4"/>
<text x="145.0" y="203" text-anchor="middle" font-size="12.5">Is it a rational function</text><text x="145.0" y="221" text-anchor="middle" font-size="12.5">P(x)/Q(x)?</text>
<rect x="330" y="180" width="210" height="56" rx="10" fill="#f0fdf4" stroke="#15803d" stroke-width="1.4"/>
<text x="435.0" y="203" text-anchor="middle" font-size="12.5" font-weight="700" fill="#166534">Divide if deg P ≥ deg Q,</text><text x="435.0" y="221" text-anchor="middle" font-size="12.5" fill="#166534">then partial fractions</text>
<line x1="270" y1="208.0" x2="328" y2="208.0" stroke="#374151" stroke-width="1.4" marker-end="url(#ax-flow)"/>
<text x="300.0" y="202.0" text-anchor="middle" font-size="12" font-weight="700" fill="#15803d">Yes</text>
<line x1="145.0" y1="236" x2="145.0" y2="258" stroke="#374151" stroke-width="1.4" marker-end="url(#ax-flow)"/>
<text x="153.0" y="253" font-size="12" font-weight="700" fill="#b91c1c">No</text>
<rect x="20" y="260" width="250" height="56" rx="10" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.4"/>
<text x="145.0" y="283" text-anchor="middle" font-size="12.5">Quadratic ax² + bx + c in</text><text x="145.0" y="301" text-anchor="middle" font-size="12.5">denominator or under √ ?</text>
<rect x="330" y="260" width="210" height="56" rx="10" fill="#f0fdf4" stroke="#15803d" stroke-width="1.4"/>
<text x="435.0" y="283" text-anchor="middle" font-size="12.5" font-weight="700" fill="#166534">Complete the square →</text><text x="435.0" y="301" text-anchor="middle" font-size="12.5" fill="#166534">special-integral formulas</text>
<line x1="270" y1="288.0" x2="328" y2="288.0" stroke="#374151" stroke-width="1.4" marker-end="url(#ax-flow)"/>
<text x="300.0" y="282.0" text-anchor="middle" font-size="12" font-weight="700" fill="#15803d">Yes</text>
<line x1="145.0" y1="316" x2="145.0" y2="338" stroke="#374151" stroke-width="1.4" marker-end="url(#ax-flow)"/>
<text x="153.0" y="333" font-size="12" font-weight="700" fill="#b91c1c">No</text>
<rect x="20" y="340" width="250" height="56" rx="10" fill="#eff6ff" stroke="#1d4ed8" stroke-width="1.4"/>
<text x="145.0" y="363" text-anchor="middle" font-size="12.5">Product of two different</text><text x="145.0" y="381" text-anchor="middle" font-size="12.5">kinds of function?</text>
<rect x="330" y="340" width="210" height="56" rx="10" fill="#f0fdf4" stroke="#15803d" stroke-width="1.4"/>
<text x="435.0" y="363" text-anchor="middle" font-size="12.5" font-weight="700" fill="#166534">Integration by parts</text><text x="435.0" y="381" text-anchor="middle" font-size="12.5" fill="#166534">(choose u by ILATE)</text>
<line x1="270" y1="368.0" x2="328" y2="368.0" stroke="#374151" stroke-width="1.4" marker-end="url(#ax-flow)"/>
<text x="300.0" y="362.0" text-anchor="middle" font-size="12" font-weight="700" fill="#15803d">Yes</text>
<text x="280.0" y="422" text-anchor="middle" font-size="12" fill="#6b7280">Always finish with + C, and check by differentiating the answer.</text>
</g></svg>
"""),
],
"formulas": [
("Indefinite integral", "∫ f(x) dx = F(x) + C where F′(x) = f(x)", "∫ cos x dx = sin x + C"),
("Power rule", "∫ xⁿ dx = xⁿ⁺¹/(n + 1) + C, n ≠ −1; ∫ dx/x = log|x| + C", "∫ √x dx = (2/3)x^(3/2) + C"),
("Exponentials", "∫ eˣ dx = eˣ + C; ∫ aˣ dx = aˣ/log a + C", "∫ 2ˣ dx = 2ˣ/log 2 + C"),
("tan, cot, sec, cosec", "log|sec x|, log|sin x|, log|sec x + tan x|, log|cosec x − cot x| (+ C)", "∫ tan 2x dx = ½ log|sec 2x| + C"),
("Log rule", "∫ f′(x)/f(x) dx = log|f(x)| + C", "∫ 2x/(x² + 1) dx = log(x² + 1) + C"),
("x² ± a² (denominator)", "∫ dx/(x² + a²) = (1/a) tan⁻¹(x/a); ∫ dx/(x² − a²) = (1/2a) log|(x − a)/(x + a)|", "∫ dx/(x² + 4) = ½ tan⁻¹(x/2) + C"),
("a² − x² (denominator)", "∫ dx/(a² − x²) = (1/2a) log|(a + x)/(a − x)|; ∫ dx/√(a² − x²) = sin⁻¹(x/a)", "∫ dx/√(9 − x²) = sin⁻¹(x/3) + C"),
("√(x² ± a²) (denominator)", "∫ dx/√(x² ± a²) = log|x + √(x² ± a²)| + C", "∫ dx/√(x² + 1) = log|x + √(x² + 1)| + C"),
("Root in the numerator", "∫ √(a² − x²) dx = (x/2)√(a² − x²) + (a²/2) sin⁻¹(x/a); ∫ √(x² ± a²) dx = (x/2)√(x² ± a²) ± (a²/2) log|x + √(x² ± a²)|", "∫ √(4 − x²) dx = (x/2)√(4 − x²) + 2 sin⁻¹(x/2) + C"),
("Linear numerator", "px + q = A(2ax + b) + B, then split", "(x + 2) = ½(2x + 2) + 1"),
("By parts", "∫ u v dx = u∫v dx − ∫(u′ ∫v dx) dx; choose u by ILATE", "∫ x eˣ dx = eˣ(x − 1) + C"),
("eˣ special form", "∫ eˣ[f(x) + f′(x)] dx = eˣ f(x) + C", "∫ eˣ(tan x + sec²x) dx = eˣ tan x + C"),
("Fundamental theorem", "∫ₐᵇ f(x) dx = F(b) − F(a); d/dx ∫ₐˣ f(t) dt = f(x)", "∫₀¹ eˣ dx = e − 1"),
("Properties P3/P4", "∫ₐᵇ f(x) dx = ∫ₐᵇ f(a + b − x) dx; ∫₀ᵃ f(x) dx = ∫₀ᵃ f(a − x) dx", "∫₀^(π/2) sin x/(sin x + cos x) dx = π/4"),
("Properties P6/P7", "∫₋ₐᵃ f = 2∫₀ᵃ f (f even) or 0 (f odd); ∫₀²ᵃ f = 2∫₀ᵃ f if f(2a − x) = f(x)", "∫₋₁¹ x³ cos x dx = 0"),
],
"worked": [
("Find ∫ (sin²x − cos²x)/(sin²x cos²x) dx. (2 marks)", """
<ol>
<li>Split the fraction: sin²x/(sin²x cos²x) − cos²x/(sin²x cos²x) = 1/cos²x − 1/sin²x = sec²x − cosec²x.</li>
<li>∫ sec²x dx = tan x and ∫ cosec²x dx = −cot x.</li>
<li>So the integral = tan x − (−cot x) + C.</li>
</ol>
<p class="ans">∫ (sin²x − cos²x)/(sin²x cos²x) dx = <b>tan x + cot x + C</b>.</p>
"""),
("Find ∫ eˣ (tan⁻¹x + 1/(1 + x²)) dx. (2 marks)", """
<ol>
<li>Take f(x) = tan⁻¹x. Then f′(x) = 1/(1 + x²), so the integrand is eˣ[f(x) + f′(x)].</li>
<li>Use ∫ eˣ[f(x) + f′(x)] dx = eˣ f(x) + C.</li>
</ol>
<p class="ans">= <b>eˣ tan⁻¹x + C</b>.</p>
"""),
("Find ∫ x/((x − 1)(x − 2)) dx. (3 marks)", """
<ol>
<li>The fraction is proper. Write x/((x − 1)(x − 2)) = A/(x − 1) + B/(x − 2), so x = A(x − 2) + B(x − 1).</li>
<li>Put x = 1: 1 = A(−1), so A = −1. Put x = 2: 2 = B(1), so B = 2.</li>
<li>∫ [−1/(x − 1) + 2/(x − 2)] dx = −log|x − 1| + 2 log|x − 2| + C.</li>
</ol>
<p class="ans">= −log|x − 1| + 2 log|x − 2| + C = <b>log|(x − 2)²/(x − 1)| + C</b>.</p>
"""),
("Find ∫ (x + 2)/√(x² + 2x + 3) dx. (3 marks)", """
<ol>
<li>d/dx(x² + 2x + 3) = 2x + 2. Write x + 2 = A(2x + 2) + B. Comparing coefficients: 2A = 1 ⇒ A = ½; 2A + B = 2 ⇒ B = 1.</li>
<li>So I = ½ ∫ (2x + 2)/√(x² + 2x + 3) dx + ∫ dx/√(x² + 2x + 3) = I₁ + I₂.</li>
<li>I₁: put t = x² + 2x + 3, dt = (2x + 2) dx: ½ ∫ t^(−1/2) dt = ½ · 2√t = √(x² + 2x + 3).</li>
<li>I₂: complete the square, x² + 2x + 3 = (x + 1)² + (√2)². Using ∫ dx/√(u² + a²) = log|u + √(u² + a²)|: I₂ = log|x + 1 + √(x² + 2x + 3)|.</li>
</ol>
<p class="ans">I = <b>√(x² + 2x + 3) + log|x + 1 + √(x² + 2x + 3)| + C</b>.</p>
"""),
("Find ∫ (3x + 5)/(x³ − x² − x + 1) dx. (3 marks)", """
<ol>
<li>Factorise: x³ − x² − x + 1 = x²(x − 1) − (x − 1) = (x − 1)(x² − 1) = (x − 1)²(x + 1).</li>
<li>Write (3x + 5)/((x − 1)²(x + 1)) = A/(x − 1) + B/(x − 1)² + C/(x + 1), so 3x + 5 = A(x − 1)(x + 1) + B(x + 1) + C(x − 1)².</li>
<li>Put x = 1: 8 = 2B ⇒ B = 4. Put x = −1: 2 = 4C ⇒ C = ½. Compare x² coefficients: 0 = A + C ⇒ A = −½.</li>
<li>Integrate each term: −½ log|x − 1| + 4 ∫ (x − 1)⁻² dx + ½ log|x + 1| = −½ log|x − 1| − 4/(x − 1) + ½ log|x + 1|.</li>
</ol>
<p class="ans">= <b>½ log|(x + 1)/(x − 1)| − 4/(x − 1) + C</b>.</p>
"""),
("Evaluate ∫₀^(π/2) √(sin x)/(√(sin x) + √(cos x)) dx. (3 marks)", """
<ol>
<li>Let I = ∫₀^(π/2) √(sin x)/(√(sin x) + √(cos x)) dx. … (1)</li>
<li>By P4, replace x by π/2 − x: sin(π/2 − x) = cos x and cos(π/2 − x) = sin x, so I = ∫₀^(π/2) √(cos x)/(√(cos x) + √(sin x)) dx. … (2)</li>
<li>Add (1) and (2): 2I = ∫₀^(π/2) (√(sin x) + √(cos x))/(√(sin x) + √(cos x)) dx = ∫₀^(π/2) 1 dx = π/2.</li>
</ol>
<p class="ans">I = <b>π/4</b>.</p>
"""),
("Evaluate ∫₋₁² |x³ − x| dx. (3 marks)", """
<ol>
<li>x³ − x = x(x − 1)(x + 1) changes sign at x = −1, 0, 1. Sign check: on [−1, 0] it is ≥ 0 (e.g. x = −½ gives 3/8); on [0, 1] it is ≤ 0; on [1, 2] it is ≥ 0.</li>
<li>By P2: I = ∫₋₁⁰ (x³ − x) dx + ∫₀¹ (x − x³) dx + ∫₁² (x³ − x) dx.</li>
<li>Using F(x) = x⁴/4 − x²/2: first part = F(0) − F(−1) = 0 − (¼ − ½) = ¼; second part = −[F(1) − F(0)] = −(−¼) = ¼; third part = F(2) − F(1) = (4 − 2) − (−¼) = 9/4.</li>
<li>I = ¼ + ¼ + 9/4 = 11/4.</li>
</ol>
<p class="ans">∫₋₁² |x³ − x| dx = <b>11/4</b>.</p>
"""),
("Evaluate ∫₀^π x dx/(a²cos²x + b²sin²x), a, b &gt; 0. (5 marks)", """
<ol>
<li>Let I = ∫₀^π x/(a²cos²x + b²sin²x) dx. By P4 (x → π − x), and since cos²(π − x) = cos²x and sin²(π − x) = sin²x: I = ∫₀^π (π − x)/(a²cos²x + b²sin²x) dx.</li>
<li>Add: 2I = π ∫₀^π dx/(a²cos²x + b²sin²x).</li>
<li>The integrand f(x) satisfies f(π − x) = f(x), so by P6: 2I = 2π ∫₀^(π/2) dx/(a²cos²x + b²sin²x), i.e. I = π ∫₀^(π/2) dx/(a²cos²x + b²sin²x).</li>
<li>Divide numerator and denominator by cos²x: I = π ∫₀^(π/2) sec²x dx/(a² + b²tan²x).</li>
<li>Put t = tan x, dt = sec²x dx; x = 0 → t = 0, x → π/2 → t → ∞: I = π ∫₀^∞ dt/(a² + b²t²) = (π/b²) ∫₀^∞ dt/(t² + (a/b)²).</li>
<li>= (π/b²) · (b/a) [tan⁻¹(bt/a)]₀^∞ = (π/ab)(π/2 − 0).</li>
</ol>
<p class="ans">I = <b>π²/(2ab)</b>. (Check: a = 2, b = 3 gives π²/12 ≈ 0.822, matching a numerical evaluation.)</p>
"""),
],
"mistakes": [
("Forgetting the constant", "∫ cos x dx = sin x", "Every indefinite integral needs + C: sin x + C. (No C in a definite integral.)"),
("Power rule applied to 1/x", "∫ x⁻¹ dx = x⁰/0", "The power rule needs n ≠ −1; ∫ dx/x = log|x| + C, with the modulus."),
("Not changing limits after substitution", "∫₁² 2x e^(x²) dx: put t = x², then [eᵗ]₁² = e² − e", "Convert the limits too: x = 1 → t = 1, x = 2 → t = 4, so the answer is e⁴ − e."),
("Wrong sign for sin x", "∫ sin x dx = cos x + C", "d/dx(cos x) = −sin x, so ∫ sin x dx = −cos x + C."),
("Partial fractions on an improper fraction", "Splitting x²/((x − 1)(x − 2)) directly into A/(x − 1) + B/(x − 2)", "If deg P ≥ deg Q, divide first: x²/(x² − 3x + 2) = 1 + (3x − 2)/((x − 1)(x − 2))."),
("Wrong choice of u in by parts", "∫ x eˣ dx with u = eˣ, which makes the integral harder", "Follow ILATE: algebraic x before exponential eˣ, so u = x: x eˣ − eˣ + C."),
("Dropping the modulus without splitting", "∫₀⁴ |x − 1| dx = [x²/2 − x]₀⁴ = 4", "Split at x = 1 where x − 1 changes sign: ½ + 9/2 = 5."),
],
"revision": [
"∫ f(x) dx = F(x) + C means F′(x) = f(x); the answer is a family of curves with parallel tangents at each x.",
"∫ xⁿ dx = xⁿ⁺¹/(n + 1) + C (n ≠ −1); ∫ dx/x = log|x| + C.",
"∫ sin x dx = −cos x; ∫ cosec²x dx = −cot x; ∫ cosec x cot x dx = −cosec x.",
"∫ tan x dx = log|sec x|; ∫ cot x dx = log|sin x|; ∫ sec x dx = log|sec x + tan x|; ∫ cosec x dx = log|cosec x − cot x|.",
"Substitution: spot g(x) with g′(x) and put t = g(x); ∫ f′/f dx = log|f| + C.",
"sin²x = (1 − cos 2x)/2, cos²x = (1 + cos 2x)/2, sin³x = (3 sin x − sin 3x)/4.",
"∫ dx/(x² + a²) = (1/a) tan⁻¹(x/a); ∫ dx/√(a² − x²) = sin⁻¹(x/a).",
"∫ dx/(x² − a²) = (1/2a) log|(x − a)/(x + a)|; ∫ dx/(a² − x²) = (1/2a) log|(a + x)/(a − x)|.",
"∫ dx/√(x² ± a²) = log|x + √(x² ± a²)|.",
"Quadratic in the denominator: complete the square. Linear numerator: px + q = A(2ax + b) + B.",
"Partial fractions: divide first if improper; repeated factor (x − a)² needs A/(x − a) + B/(x − a)².",
"By parts: ∫ u v dx = u∫v dx − ∫(u′∫v dx) dx, u chosen by ILATE.",
"∫ eˣ[f(x) + f′(x)] dx = eˣ f(x) + C.",
"∫ √(a² − x²) dx = (x/2)√(a² − x²) + (a²/2) sin⁻¹(x/a) + C.",
"Fundamental theorem: ∫ₐᵇ f(x) dx = F(b) − F(a); and d/dx ∫ₐˣ f(t) dt = f(x).",
"P4: ∫₀ᵃ f(x) dx = ∫₀ᵃ f(a − x) dx, then add; P7: odd function on [−a, a] gives 0, even gives 2∫₀ᵃ.",
],
"practice": [
("chapters/integrals-12.html", "Integrals quiz"),
("cbse-class-12-maths-mock-papers.html", "Class 12 Maths mock papers"),
("virtual-labs/mathematics/20-integration-area-under-curve-lab.html", "Integration: Area Under a Curve virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
