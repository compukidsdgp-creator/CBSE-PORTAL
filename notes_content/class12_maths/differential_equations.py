"""Class 12 Mathematics — Chapter 9: Differential Equations (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "differential-equations",
"class": "12", "subject": "Mathematics", "subject_slug": "maths", "number": 9,
"title": "Differential Equations",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit III · Calculus",
"description": "CBSE Class 12 Maths Chapter 9 notes: order and degree, general and particular solutions, and solving first-order first-degree differential equations by separation of variables, the homogeneous substitution y = vx and the integrating factor for linear equations — with graphs, a method flowchart, solved board questions and common mistakes.",
"glance": """
<p>A differential equation links an unknown function with its derivatives. In this chapter you first <b>classify</b> an equation by its <b>order</b> and <b>degree</b>, then <b>solve</b> first-order, first-degree equations by one of three methods: <b>separating the variables</b>, the substitution <b>y = vx</b> for homogeneous equations, and the <b>integrating factor</b> for linear equations. Every method ends in integration, so Chapter 7 must be strong. Differential Equations is part of Unit III (Calculus, 35 marks) and usually brings a 1-mark question on order or degree and a 3- or 5-mark question on solving.</p>
<ul>
  <li>Find the order and degree (or say the degree is not defined), and their sum.</li>
  <li>Solve an equation with separable variables and find a particular solution from a given condition.</li>
  <li>Show an equation is homogeneous and solve it with y = vx.</li>
  <li>Solve a linear equation dy/dx + Py = Q (or dx/dy + P₁x = Q₁) using the integrating factor.</li>
  <li>Write the integrating factor, or the number of arbitrary constants in a general solution (1-mark MCQs).</li>
</ul>
""",
"concepts": [
("What a differential equation is", """
<p>In Chapter 7 you solved the simplest kind of differential equation without calling it one: if dy/dx = g(x), then y = ∫ g(x) dx + C. In general the derivative may also depend on y, as in dy/dx = y or x dy/dx + y = 0, and then plain integration of the right-hand side is not possible. A <b>differential equation</b> (DE) is an equation involving the derivative(s) of a dependent variable with respect to an independent variable.</p>
<p>Such equations describe anything whose <b>rate of change</b> is known: a population that grows in proportion to its size, money growing with continuously compounded interest, a cooling body, or a curve whose slope at each point is given.</p>
<p>If the derivatives are taken with respect to <b>only one</b> independent variable, the equation is an <b>ordinary differential equation</b>, e.g. 2 d²y/dx² + (dy/dx)³ = 0. Equations with partial derivatives (several independent variables) are not in your syllabus, so in this chapter “differential equation” always means an ordinary one.</p>
<p><b>Notation.</b> We write y′ for dy/dx, y″ for d²y/dx² and y‴ for d³y/dx³; for higher derivatives yₙ stands for dⁿy/dxⁿ.</p>
"""),
("Order of a differential equation", """
<p>The <b>order</b> of a differential equation is the order of the <b>highest-order derivative</b> of the dependent variable that occurs in it.</p>
<ul>
  <li>dy/dx = eˣ — highest derivative is dy/dx, so <b>order 1</b>.</li>
  <li>d²y/dx² + y = 0 — <b>order 2</b>.</li>
  <li>(d³y/dx³) + x² (d²y/dx²)³ = 0 — <b>order 3</b>, even though d²y/dx² carries the bigger power.</li>
</ul>
<p>Order depends only on <i>which</i> derivatives appear, never on their powers. It is always a positive integer.</p>
"""),
("Degree of a differential equation", """
<p>The degree is defined only when the equation is a <b>polynomial equation in its derivatives</b> y′, y″, y‴, … (the derivatives must not sit inside sin, cos, log, eˣ and so on, and must carry only positive-integer powers). Then the <b>degree</b> is the highest power (a positive integer) of the <b>highest-order derivative</b> (Fig. 1).</p>
<ul>
  <li>(d²y/dx²)³ + (dy/dx)⁴ + y = 0: order 2; the power of d²y/dx² is 3, so <b>degree 3</b> (the power 4 belongs to a lower-order derivative and is ignored).</li>
  <li>xy d²y/dx² + x (dy/dx)² − y dy/dx = 0: order 2, <b>degree 1</b>. Powers of x and y do not matter — only the derivatives count.</li>
  <li>d²y/dx² + sin(dy/dx) = 0: order 2, but sin(dy/dx) is not a polynomial in dy/dx, so the <b>degree is not defined</b>. The same is true for terms such as e^(dy/dx) or log(y′).</li>
  <li>If a derivative appears under a root, first remove the root by raising both sides to a power. For d²y/dx² = √(1 + (dy/dx)²), squaring gives (d²y/dx²)² = 1 + (dy/dx)², so order 2, <b>degree 2</b>.</li>
</ul>
<p>So the order and the degree (when defined) of a differential equation are always positive integers. A favourite 1-mark question asks for their sum or product.</p>
"""),
("General and particular solutions", """
<p>A <b>solution</b> of a differential equation is a function y = φ(x) that satisfies the equation when it and its derivatives are substituted. To <b>verify</b> a solution, differentiate it as many times as the order requires and substitute into the left-hand side; it must reduce to the right-hand side.</p>
<p>Example: take y = a cos x + b sin x. Then y′ = −a sin x + b cos x and y″ = −a cos x − b sin x = −y. So y″ + y = 0 for <b>every</b> choice of a and b: the function is a solution of d²y/dx² + y = 0.</p>
<ul>
  <li>A solution containing <b>arbitrary constants</b> is the <b>general solution</b> (also called the primitive). The general solution of a DE of order n contains <b>n</b> arbitrary constants — two (a and b) for the second-order equation above.</li>
  <li>A solution with <b>no</b> arbitrary constants, obtained by giving the constants particular values, is a <b>particular solution</b>. For instance y = 2 cos x (a = 2, b = 0) is a particular solution of y″ + y = 0.</li>
</ul>
<p>Geometrically, the general solution of a first-order DE is a <b>family of curves</b>, one curve for each value of C; a condition such as “y = 2 when x = 1” picks out <b>one</b> curve of the family (Fig. 2). Such a condition is called an initial condition, and the resulting problem an initial value problem.</p>
<p class="eq">General solution (with C) + condition → value of C → particular solution</p>
"""),
("Method 1: variables separable", """
<p>The three methods of this chapter are for equations of <b>first order and first degree</b>, which can be written dy/dx = F(x, y). If F(x, y) can be written as a product <b>g(x) · h(y)</b>, the variables can be separated:</p>
<p class="eq">dy/dx = g(x) h(y) &nbsp;⇒&nbsp; ∫ dy / h(y) = ∫ g(x) dx + C &nbsp;&nbsp; (h(y) ≠ 0)</p>
<ol>
  <li>Bring every y-term (with dy) to one side and every x-term (with dx) to the other.</li>
  <li>Integrate both sides and add <b>one</b> arbitrary constant C.</li>
  <li>Simplify; the constant may be renamed (log C, A = e^C, and so on) to give a neat answer.</li>
</ol>
<p><b>Example.</b> dy/dx = (1 + y²)/(1 + x²). Separating, dy/(1 + y²) = dx/(1 + x²); integrating, <b>tan⁻¹y = tan⁻¹x + C</b>.</p>
<p><b>Example with a condition.</b> dy/dx = −4xy², with y = 1 when x = 0. Then dy/y² = −4x dx, so −1/y = −2x² + C. Putting x = 0, y = 1 gives C = −1, hence 1/y = 2x² + 1, i.e. <b>y = 1/(2x² + 1)</b>.</p>
<p><b>Growth problems.</b> “The rate of increase is proportional to the amount present” means dP/dt = kP. Separating, dP/P = k dt, so log P = kt + C and <b>P = P₀ e^(kt)</b>, where P₀ is the amount at t = 0. This models continuously compounded interest and the growth of bacteria (see the worked questions and Fig. 4).</p>
"""),
("Method 2: homogeneous differential equations", """
<p>A function F(x, y) is a <b>homogeneous function of degree n</b> if F(λx, λy) = λⁿ F(x, y) for every non-zero λ. For example, x² + xy is homogeneous of degree 2, while x² + y is not homogeneous.</p>
<p>The equation dy/dx = F(x, y) is called a <b>homogeneous differential equation</b> if F(x, y) is homogeneous of <b>degree zero</b>, i.e. F(λx, λy) = F(x, y). Such an F can always be written as a function of y/x alone, F = g(y/x) (or of x/y alone). A quick test: for F = (x² + y²)/(2xy), F(λx, λy) = λ²(x² + y²)/(λ² · 2xy) = F(x, y), so it is homogeneous.</p>
<p>To solve dy/dx = g(y/x), substitute</p>
<p class="eq">y = vx &nbsp;⇒&nbsp; dy/dx = v + x dv/dx</p>
<p>Then v + x dv/dx = g(v), i.e. dv/(g(v) − v) = dx/x — the variables are now separable. Integrate, then put back <b>v = y/x</b>. If the equation is given as dx/dy = h(x/y), use <b>x = vy</b> and dx/dy = v + y dv/dy instead.</p>
<p><b>Example.</b> 2xy dy/dx = x² + y². Here dy/dx = (x² + y²)/(2xy) = (1 + v²)/(2v). With y = vx: x dv/dx = (1 + v²)/(2v) − v = (1 − v²)/(2v). Separating, 2v dv/(1 − v²) = dx/x. Integrating, −log|1 − v²| = log|x| + log|C₁|, so x(1 − v²) = C. Replacing v by y/x: <b>x² − y² = Cx</b>.</p>
"""),
("Method 3: linear differential equations", """
<p>A first-order <b>linear</b> differential equation has the form</p>
<p class="eq">dy/dx + P y = Q &nbsp;&nbsp; (P, Q constants or functions of x only)</p>
<p>y and dy/dx appear only to the first power and are not multiplied together. Examples: dy/dx − y = cos x; x dy/dx − y = 2x² (divide by x first: dy/dx − (1/x)y = 2x).</p>
<p><b>Why the integrating factor works.</b> Multiply both sides by a function g(x): g dy/dx + gPy = gQ. The left side will be the derivative of the product y·g, which is g dy/dx + y dg/dx, provided dg/dx = gP. Separating, dg/g = P dx, so log g = ∫P dx and</p>
<p class="eq">Integrating factor (IF) = e^(∫P dx)</p>
<p>The equation then becomes d/dx (y · IF) = Q · IF, and integrating gives the solution</p>
<p class="eq">y · (IF) = ∫ Q · (IF) dx + C</p>
<ol>
  <li>Make the coefficient of dy/dx equal to 1; read off P and Q.</li>
  <li>Find IF = e^(∫P dx), using e^(log f(x)) = f(x) to simplify (no constant is needed here).</li>
  <li>Write y · IF = ∫ Q · IF dx + C, integrate, and solve for y if asked.</li>
</ol>
<p><b>Example.</b> dy/dx − y = cos x. P = −1, so IF = e^(−x). Then y e^(−x) = ∫ e^(−x) cos x dx = ½ e^(−x)(sin x − cos x) + C (integration by parts twice). Hence <b>y = ½(sin x − cos x) + C eˣ</b>.</p>
<p><b>Linear in x.</b> Some equations become linear when x is treated as the dependent variable: <b>dx/dy + P₁x = Q₁</b>, with P₁, Q₁ constants or functions of y only. Then IF = e^(∫P₁ dy) and x · IF = ∫ Q₁ · IF dy + C. Use this when dy/dx is not linear in y but x appears only to the first power: y dx − (x + 2y²) dy = 0 gives dy/dx = y/(x + 2y²), which is not linear in y, while dx/dy − x/y = 2y is linear in x.</p>
"""),
("Choosing the method", """
<p>In the exam the hardest step is often recognising the type (Fig. 3). Rewrite the equation as dy/dx = F(x, y) and check, in order:</p>
<ol>
  <li><b>Separable?</b> Can it be split into g(x) dx = h(y) dy? Watch for e^(x − y) = eˣ · e^(−y) and for factorising, e.g. 1 + x + y + xy = (1 + x)(1 + y).</li>
  <li><b>Homogeneous?</b> Replace x by λx and y by λy; if λ cancels completely, use y = vx. Every term in the numerator and denominator usually has the same total degree.</li>
  <li><b>Linear in y?</b> Can it be put in the form dy/dx + Py = Q with P, Q in x? Then use IF = e^(∫P dx).</li>
  <li><b>Linear in x?</b> Otherwise try dx/dy + P₁x = Q₁ with P₁, Q₁ in y.</li>
</ol>
<p>Some equations fit more than one type (dy/dx = y/x is separable, homogeneous and linear); any correct method earns full marks. If the question names the method (“show that the equation is homogeneous and solve it”), you must use that method and show the test.</p>
<p><i>Syllabus note:</i> for 2026–27 the chapter covers definition, order and degree, general and particular solutions, and the solution of first-order, first-degree equations by separation of variables, the homogeneous method and the linear (integrating factor) method. Forming a differential equation from a given family of curves is not in the current syllabus.</p>
"""),
],
"diagrams": [
("order-degree", "Reading order and degree. The order comes from the highest-order derivative; the degree is that derivative's power, and only exists when the equation is a polynomial in the derivatives.", """
<svg viewBox="0 0 560 300" role="img" aria-labelledby="t-od" xmlns="http://www.w3.org/2000/svg">
<title id="t-od">Annotated differential equation showing how to read its order and degree</title>
<defs><marker id="ar-od" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#6b7280"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<rect x="40" y="80" width="480" height="62" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>
<rect x="72" y="88" width="148" height="46" rx="6" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.5"/>
<g font-family="Cambria Math,STIX Two Math,Georgia,serif" font-size="25">
<text x="80" y="121">(d²y/dx²)³</text>
<text x="234" y="121">+ (dy/dx)⁴</text>
<text x="370" y="121">+ y = 0</text>
</g>
<line x1="298" y1="42" x2="212" y2="100" stroke="#6b7280" stroke-width="1.3" marker-end="url(#ar-od)"/>
<text x="304" y="30" font-size="13" font-weight="700" fill="#b45309">power of the highest-order</text>
<text x="304" y="47" font-size="13" font-weight="700" fill="#b45309">derivative → DEGREE = 3</text>
<line x1="140" y1="180" x2="140" y2="138" stroke="#6b7280" stroke-width="1.3" marker-end="url(#ar-od)"/>
<text x="40" y="196" font-size="13" font-weight="700" fill="#1d4ed8">highest-order derivative is</text>
<text x="40" y="213" font-size="13" font-weight="700" fill="#1d4ed8">d²y/dx² → ORDER = 2</text>
<line x1="318" y1="180" x2="306" y2="132" stroke="#6b7280" stroke-width="1.3" marker-end="url(#ar-od)"/>
<text x="300" y="196" font-size="13" fill="#4b5563">power 4 is on a lower-order</text>
<text x="300" y="213" font-size="13" fill="#4b5563">derivative → ignore it</text>
<rect x="40" y="236" width="480" height="50" rx="10" fill="#fef2f2" stroke="#fca5a5"/>
<text x="56" y="257" font-size="13" font-weight="700" fill="#b91c1c">Degree not defined:</text>
<text x="56" y="277" font-size="13" fill="#1f2937">d²y/dx² + sin(dy/dx) = 0 — a derivative sits inside sin (order is still 2)</text>
</g>
</svg>
"""),
("solution-family", "The general solution y = x² + C of dy/dx = 2x is a family of parabolas, one for each C. The condition y = 2 at x = 1 picks out the particular solution y = x² + 1 (green).", """
<svg viewBox="0 0 520 380" role="img" aria-labelledby="t-fam" xmlns="http://www.w3.org/2000/svg">
<title id="t-fam">Family of solution curves y = x squared plus C with one particular solution highlighted</title>
<defs><marker id="ax-fam" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<g stroke="#374151" stroke-width="1.4"><line x1="70" y1="264" x2="470" y2="264" marker-end="url(#ax-fam)"/><line x1="260" y1="352" x2="260" y2="30" marker-end="url(#ax-fam)"/></g>
<g stroke="#374151" stroke-width="1.2"><line x1="120" y1="260" x2="120" y2="268"/><line x1="190" y1="260" x2="190" y2="268"/><line x1="330" y1="260" x2="330" y2="268"/><line x1="400" y1="260" x2="400" y2="268"/>
<line x1="256" y1="200" x2="264" y2="200"/><line x1="256" y1="136" x2="264" y2="136"/><line x1="256" y1="72" x2="264" y2="72"/><line x1="256" y1="328" x2="264" y2="328"/></g>
<g fill="none" stroke="#94a3b8" stroke-width="1.8">
<path d="M111.5 56.0 L118.3 68.8 L125.0 81.0 L131.8 92.6 L138.5 103.6 L145.3 114.0 L152.0 123.8 L158.8 133.1 L165.5 141.7 L172.3 149.7 L179.0 157.2 L185.8 164.0 L192.5 170.2 L199.3 175.9 L206.0 181.0 L212.8 185.4 L219.5 189.3 L226.3 192.6 L233.0 195.2 L239.8 197.3 L246.5 198.8 L253.3 199.7 L260.0 200.0 L266.7 199.7 L273.5 198.8 L280.2 197.3 L287.0 195.2 L293.7 192.6 L300.5 189.3 L307.2 185.4 L314.0 181.0 L320.7 175.9 L327.5 170.2 L334.2 164.0 L341.0 157.2 L347.7 149.7 L354.5 141.7 L361.2 133.1 L368.0 123.8 L374.7 114.0 L381.5 103.6 L388.2 92.6 L395.0 81.0 L401.7 68.8 L408.5 56.0"/>
<path d="M106.0 109.1 L113.0 122.9 L120.0 136.0 L127.0 148.5 L134.0 160.3 L141.0 171.5 L148.0 182.1 L155.0 192.0 L162.0 201.3 L169.0 209.9 L176.0 217.9 L183.0 225.3 L190.0 232.0 L197.0 238.1 L204.0 243.5 L211.0 248.3 L218.0 252.5 L225.0 256.0 L232.0 258.9 L239.0 261.1 L246.0 262.7 L253.0 263.7 L260.0 264.0 L267.0 263.7 L274.0 262.7 L281.0 261.1 L288.0 258.9 L295.0 256.0 L302.0 252.5 L309.0 248.3 L316.0 243.5 L323.0 238.1 L330.0 232.0 L337.0 225.3 L344.0 217.9 L351.0 209.9 L358.0 201.3 L365.0 192.0 L372.0 182.1 L379.0 171.5 L386.0 160.3 L393.0 148.5 L400.0 136.0 L407.0 122.9 L414.0 109.1"/>
<path d="M106.0 141.1 L113.0 154.9 L120.0 168.0 L127.0 180.5 L134.0 192.3 L141.0 203.5 L148.0 214.1 L155.0 224.0 L162.0 233.3 L169.0 241.9 L176.0 249.9 L183.0 257.3 L190.0 264.0 L197.0 270.1 L204.0 275.5 L211.0 280.3 L218.0 284.5 L225.0 288.0 L232.0 290.9 L239.0 293.1 L246.0 294.7 L253.0 295.7 L260.0 296.0 L267.0 295.7 L274.0 294.7 L281.0 293.1 L288.0 290.9 L295.0 288.0 L302.0 284.5 L309.0 280.3 L316.0 275.5 L323.0 270.1 L330.0 264.0 L337.0 257.3 L344.0 249.9 L351.0 241.9 L358.0 233.3 L365.0 224.0 L372.0 214.1 L379.0 203.5 L386.0 192.3 L393.0 180.5 L400.0 168.0 L407.0 154.9 L414.0 141.1"/>
<path d="M106.0 173.1 L113.0 186.9 L120.0 200.0 L127.0 212.5 L134.0 224.3 L141.0 235.5 L148.0 246.1 L155.0 256.0 L162.0 265.3 L169.0 273.9 L176.0 281.9 L183.0 289.3 L190.0 296.0 L197.0 302.1 L204.0 307.5 L211.0 312.3 L218.0 316.5 L225.0 320.0 L232.0 322.9 L239.0 325.1 L246.0 326.7 L253.0 327.7 L260.0 328.0 L267.0 327.7 L274.0 326.7 L281.0 325.1 L288.0 322.9 L295.0 320.0 L302.0 316.5 L309.0 312.3 L316.0 307.5 L323.0 302.1 L330.0 296.0 L337.0 289.3 L344.0 281.9 L351.0 273.9 L358.0 265.3 L365.0 256.0 L372.0 246.1 L379.0 235.5 L386.0 224.3 L393.0 212.5 L400.0 200.0 L407.0 186.9 L414.0 173.1"/>
</g>
<path d="M106.0 77.1 L113.0 90.9 L120.0 104.0 L127.0 116.5 L134.0 128.3 L141.0 139.5 L148.0 150.1 L155.0 160.0 L162.0 169.3 L169.0 177.9 L176.0 185.9 L183.0 193.3 L190.0 200.0 L197.0 206.1 L204.0 211.5 L211.0 216.3 L218.0 220.5 L225.0 224.0 L232.0 226.9 L239.0 229.1 L246.0 230.7 L253.0 231.7 L260.0 232.0 L267.0 231.7 L274.0 230.7 L281.0 229.1 L288.0 226.9 L295.0 224.0 L302.0 220.5 L309.0 216.3 L316.0 211.5 L323.0 206.1 L330.0 200.0 L337.0 193.3 L344.0 185.9 L351.0 177.9 L358.0 169.3 L365.0 160.0 L372.0 150.1 L379.0 139.5 L386.0 128.3 L393.0 116.5 L400.0 104.0 L407.0 90.9 L414.0 77.1" fill="none" stroke="#15803d" stroke-width="3"/>
<g stroke="#cbd5e1" stroke-dasharray="3 3"><line x1="330" y1="200" x2="330" y2="264"/><line x1="260" y1="200" x2="330" y2="200"/></g>
<circle cx="330" cy="200" r="5" fill="#b91c1c"/>
<g font-size="12.5">
<text x="420" y="60" fill="#64748b">C = 2</text><text x="420" y="81" fill="#15803d" font-weight="700">C = 1</text><text x="420" y="113" fill="#64748b">C = 0</text><text x="420" y="145" fill="#64748b">C = −1</text><text x="420" y="177" fill="#64748b">C = −2</text>
</g>
<g font-size="12">
<text x="120" y="282" text-anchor="middle">−2</text><text x="190" y="282" text-anchor="middle">−1</text><text x="330" y="282" text-anchor="middle">1</text><text x="400" y="282" text-anchor="middle">2</text>
<g stroke="#fff" stroke-width="4" paint-order="stroke"><text x="249" y="76" text-anchor="end">6</text><text x="249" y="140" text-anchor="end">4</text><text x="249" y="204" text-anchor="end">2</text><text x="249" y="332" text-anchor="end">−2</text></g>
<text x="474" y="268">x</text><text x="266" y="38">y</text><text x="252" y="280" text-anchor="end">O</text>
</g>
<line x1="335" y1="203" x2="432" y2="236" stroke="#b91c1c" stroke-width="1"/><text x="436" y="241" font-size="12.5" font-weight="700" fill="#b91c1c">(1, 2)</text>
<g font-size="12.5">
<line x1="18" y1="22" x2="44" y2="22" stroke="#94a3b8" stroke-width="1.8"/><text x="50" y="26">general solution y = x² + C</text>
<line x1="18" y1="44" x2="44" y2="44" stroke="#15803d" stroke-width="3"/><text x="50" y="48">particular solution y = x² + 1</text>
</g>
</g>
</svg>
"""),
("method-flowchart", "Choosing a method for a first-order, first-degree equation: test in this order — separable, homogeneous, linear in y, linear in x.", """
<svg viewBox="0 0 560 420" role="img" aria-labelledby="t-flow" xmlns="http://www.w3.org/2000/svg">
<title id="t-flow">Flowchart for choosing the method to solve a first order first degree differential equation</title>
<defs><marker id="ar-fl" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="12.5" fill="#1f2937">
<rect x="20" y="10" width="250" height="44" rx="22" fill="#1a3a6b"/>
<text x="145" y="29" text-anchor="middle" fill="#fff" font-weight="700">First order, first degree:</text>
<text x="145" y="46" text-anchor="middle" fill="#fff">dy/dx = F(x, y)</text>
<g fill="#fff7e6" stroke="#c9a227" stroke-width="1.6">
<rect x="20" y="84" width="250" height="52" rx="8"/><rect x="20" y="166" width="250" height="52" rx="8"/>
<rect x="20" y="248" width="250" height="52" rx="8"/><rect x="20" y="330" width="250" height="52" rx="8"/>
</g>
<text x="145" y="106" text-anchor="middle" font-weight="700">Can you write it as</text><text x="145" y="124" text-anchor="middle">g(x) dx = h(y) dy ?</text>
<text x="145" y="188" text-anchor="middle" font-weight="700">Is F(λx, λy) = F(x, y) ?</text><text x="145" y="206" text-anchor="middle">(F depends only on y/x)</text>
<text x="145" y="270" text-anchor="middle" font-weight="700">Is it dy/dx + Py = Q,</text><text x="145" y="288" text-anchor="middle">P, Q functions of x ?</text>
<text x="145" y="352" text-anchor="middle" font-weight="700">Is it dx/dy + P₁x = Q₁,</text><text x="145" y="370" text-anchor="middle">P₁, Q₁ functions of y ?</text>
<g fill="#ecfdf5" stroke="#15803d" stroke-width="1.6">
<rect x="318" y="84" width="232" height="52" rx="8"/><rect x="318" y="166" width="232" height="52" rx="8"/>
<rect x="318" y="248" width="232" height="52" rx="8"/><rect x="318" y="330" width="232" height="52" rx="8"/>
</g>
<text x="434" y="106" text-anchor="middle" font-weight="700" fill="#166534">Variables separable</text><text x="434" y="124" text-anchor="middle">∫ dy/h(y) = ∫ g(x) dx + C</text>
<text x="434" y="188" text-anchor="middle" font-weight="700" fill="#166534">Homogeneous: put y = vx</text><text x="434" y="206" text-anchor="middle">dy/dx = v + x dv/dx</text>
<text x="434" y="270" text-anchor="middle" font-weight="700" fill="#166534">Linear: IF = e^(∫P dx)</text><text x="434" y="288" text-anchor="middle">y · IF = ∫ Q · IF dx + C</text>
<text x="434" y="352" text-anchor="middle" font-weight="700" fill="#166534">Linear in x: IF = e^(∫P₁ dy)</text><text x="434" y="370" text-anchor="middle">x · IF = ∫ Q₁ · IF dy + C</text>
<g stroke="#374151" stroke-width="1.5" marker-end="url(#ar-fl)">
<line x1="145" y1="54" x2="145" y2="82"/><line x1="145" y1="136" x2="145" y2="164"/><line x1="145" y1="218" x2="145" y2="246"/><line x1="145" y1="300" x2="145" y2="328"/>
<line x1="270" y1="110" x2="316" y2="110"/><line x1="270" y1="192" x2="316" y2="192"/><line x1="270" y1="274" x2="316" y2="274"/><line x1="270" y1="356" x2="316" y2="356"/>
</g>
<g font-size="11.5" font-weight="700">
<text x="293" y="104" text-anchor="middle" fill="#15803d">Yes</text><text x="293" y="186" text-anchor="middle" fill="#15803d">Yes</text><text x="293" y="268" text-anchor="middle" fill="#15803d">Yes</text><text x="293" y="350" text-anchor="middle" fill="#15803d">Yes</text>
<text x="153" y="154" fill="#b91c1c">No</text><text x="153" y="236" fill="#b91c1c">No</text><text x="153" y="318" fill="#b91c1c">No</text>
</g>
<text x="280" y="408" text-anchor="middle" font-size="12" fill="#4b5563">Then: integrate, add one C, apply any given condition</text>
</g>
</svg>
"""),
("growth-curve", "Continuous growth: dP/dt = 0.05P gives P = 1000 e^(0.05t). The amount doubles to ₹2000 when t = 20 logₑ2 ≈ 13.86 years.", """
<svg viewBox="0 0 520 380" role="img" aria-labelledby="t-gr" xmlns="http://www.w3.org/2000/svg">
<title id="t-gr">Exponential growth curve of principal under continuous compounding with the doubling time marked</title>
<defs><marker id="ax-gr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<g stroke="#374151" stroke-width="1.4"><line x1="70" y1="330" x2="496" y2="330" marker-end="url(#ax-gr)"/><line x1="70" y1="330" x2="70" y2="34" marker-end="url(#ax-gr)"/></g>
<g stroke="#e5e7eb"><line x1="70" y1="236.7" x2="480" y2="236.7"/><line x1="70" y1="143.3" x2="480" y2="143.3"/><line x1="70" y1="50" x2="480" y2="50"/></g>
<g stroke="#374151" stroke-width="1.2"><line x1="170" y1="326" x2="170" y2="334"/><line x1="270" y1="326" x2="270" y2="334"/><line x1="370" y1="326" x2="370" y2="334"/><line x1="470" y1="326" x2="470" y2="334"/>
<line x1="66" y1="236.7" x2="74" y2="236.7"/><line x1="66" y1="143.3" x2="74" y2="143.3"/><line x1="66" y1="50" x2="74" y2="50"/></g>
<path d="M70.0 236.7 L80.0 234.3 L90.0 231.9 L100.0 229.4 L110.0 226.9 L120.0 224.2 L130.0 221.6 L140.0 218.8 L150.0 216.0 L160.0 213.1 L170.0 210.2 L180.0 207.1 L190.0 204.0 L200.0 200.8 L210.0 197.6 L220.0 194.2 L230.0 190.8 L240.0 187.2 L250.0 183.6 L260.0 179.9 L270.0 176.1 L280.0 172.2 L290.0 168.2 L300.0 164.1 L310.0 159.9 L320.0 155.6 L330.0 151.2 L340.0 146.7 L350.0 142.0 L360.0 137.3 L370.0 132.4 L380.0 127.4 L390.0 122.3 L400.0 117.0 L410.0 111.6 L420.0 106.1 L430.0 100.4 L440.0 94.6 L450.0 88.7 L460.0 82.6 L470.0 76.3" fill="none" stroke="#1d4ed8" stroke-width="2.8"/>
<g stroke="#b91c1c" stroke-dasharray="4 3" stroke-width="1.4"><line x1="347.3" y1="143.3" x2="347.3" y2="330"/></g>
<circle cx="70" cy="236.7" r="4.5" fill="#1d4ed8"/><circle cx="347.3" cy="143.3" r="5" fill="#b91c1c"/>
<g font-size="12">
<text x="62" y="240.7" text-anchor="end">1000</text><text x="62" y="147.3" text-anchor="end">2000</text><text x="62" y="54" text-anchor="end">3000</text><text x="62" y="334" text-anchor="end">0</text>
<text x="170" y="348" text-anchor="middle">5</text><text x="270" y="348" text-anchor="middle">10</text><text x="370" y="348" text-anchor="middle">15</text><text x="470" y="348" text-anchor="middle">20</text>
<text x="280" y="372" text-anchor="middle">time t (years)</text>
<text x="80" y="30">amount P (₹)</text>
</g>
<text x="332" y="126" font-size="12.5" font-weight="700" fill="#b91c1c" text-anchor="end">doubled: t ≈ 13.86 years</text>
<text x="84" y="262" font-size="12.5" fill="#1d4ed8">P₀ = ₹1000 at t = 0</text>
<text x="300" y="80" font-size="13" font-weight="700" fill="#1d4ed8">P = 1000 e^(0.05t)</text>
</g>
</svg>
"""),
],
"formulas": [
("Order", "order of the highest-order derivative present", "(d²y/dx²)³ + (dy/dx)⁴ + y = 0 → order 2"),
("Degree", "highest power of the highest-order derivative, when the DE is a polynomial in its derivatives", "same equation → degree 3; y″ + sin y′ = 0 → not defined"),
("Arbitrary constants", "general solution of an order-n DE has n arbitrary constants; a particular solution has none", "y = a cos x + b sin x solves y″ + y = 0"),
("Variables separable", "dy/dx = g(x)h(y) ⇒ ∫ dy/h(y) = ∫ g(x) dx + C", "dy/dx = −4xy², y(0) = 1 ⇒ y = 1/(2x² + 1)"),
("Exponential growth", "dP/dt = kP ⇒ P = P₀ e^(kt)", "k = 0.05: doubling time = 20 logₑ2 ≈ 13.86"),
("Homogeneous function", "F(λx, λy) = λⁿ F(x, y) (degree n)", "x² + xy: degree 2"),
("Homogeneous DE", "dy/dx = F(x, y), F of degree 0; put y = vx, dy/dx = v + x dv/dx", "2xy y′ = x² + y² ⇒ x² − y² = Cx"),
("Homogeneous DE (x/y form)", "dx/dy = h(x/y); put x = vy, dx/dy = v + y dv/dy", "use when the equation is given as dx/dy"),
("Linear DE in y", "dy/dx + Py = Q (P, Q in x); IF = e^(∫P dx); y · IF = ∫ Q · IF dx + C", "y′ − y = cos x ⇒ y = ½(sin x − cos x) + Ceˣ"),
("Linear DE in x", "dx/dy + P₁x = Q₁ (P₁, Q₁ in y); IF = e^(∫P₁ dy); x · IF = ∫ Q₁ · IF dy + C", "y dx − (x + 2y²) dy = 0 ⇒ x = 2y² + Cy"),
("Useful simplifications", "e^(log f) = f; e^(−log x) = 1/x; e^(log sec x) = sec x", "P = −1/x ⇒ IF = 1/x (x > 0)"),
],
"worked": [
("Find the order and degree of (d²y/dx²)³ + (dy/dx)⁴ + x = 0, and write their sum. (1 mark)", """
<ol>
<li>The highest-order derivative is d²y/dx², so the order is 2.</li>
<li>The equation is a polynomial in the derivatives, and the power of d²y/dx² is 3, so the degree is 3.</li>
</ol>
<p class="ans">Order 2, degree 3, sum = <b>5</b>.</p>
"""),
("Find the integrating factor of x dy/dx − y = 2x² (x > 0). (1 mark)", """
<ol>
<li>Divide by x to make the coefficient of dy/dx equal to 1: dy/dx − (1/x) y = 2x. So P = −1/x.</li>
<li>IF = e^(∫ −1/x dx) = e^(−log x) = e^(log(1/x)).</li>
</ol>
<p class="ans">IF = <b>1/x</b>. (Continuing: y/x = ∫ 2 dx = 2x + C, so y = 2x² + Cx.)</p>
"""),
("Find the general solution of dy/dx = e^(x − y) + x² e^(−y). (2 marks)", """
<ol>
<li>Write e^(x − y) = eˣ e^(−y): dy/dx = e^(−y)(eˣ + x²). The variables separate.</li>
<li>Multiply by e^y: e^y dy = (eˣ + x²) dx.</li>
<li>Integrate both sides: e^y = eˣ + x³/3 + C.</li>
</ol>
<p class="ans"><b>e^y = eˣ + x³/3 + C</b>.</p>
"""),
("In a bank, principal increases continuously at the rate of 5% per year. In how many years will ₹1000 double itself? (Take logₑ2 = 0.6931.) (3 marks)", """
<ol>
<li>Let P be the principal at time t years. Then dP/dt = (5/100) P = P/20.</li>
<li>Separate: dP/P = dt/20. Integrate: logₑP = t/20 + C, so P = A e^(t/20).</li>
<li>At t = 0, P = 1000, so A = 1000: P = 1000 e^(t/20).</li>
<li>For P = 2000: e^(t/20) = 2 ⇒ t/20 = logₑ2 ⇒ t = 20 × 0.6931 = 13.862.</li>
</ol>
<p class="ans">The money doubles in <b>20 logₑ2 ≈ 13.86 years</b> (see Fig. 4).</p>
"""),
("Find the equation of the curve passing through (−2, 3) whose slope at any point (x, y) is 2x/y². (3 marks)", """
<ol>
<li>Slope = dy/dx, so dy/dx = 2x/y². Separate: y² dy = 2x dx.</li>
<li>Integrate: y³/3 = x² + C.</li>
<li>The curve passes through (−2, 3): 27/3 = 4 + C ⇒ 9 = 4 + C ⇒ C = 5.</li>
<li>So y³/3 = x² + 5.</li>
</ol>
<p class="ans">Required curve: <b>y³ = 3x² + 15</b>. Check: at x = −2, y³ = 12 + 15 = 27, so y = 3.</p>
"""),
("Find the particular solution of dy/dx + 2y tan x = sin x, given that y = 0 when x = π/3. (3 marks)", """
<ol>
<li>The equation is linear: P = 2 tan x, Q = sin x.</li>
<li>IF = e^(∫ 2 tan x dx) = e^(2 log|sec x|) = sec²x.</li>
<li>Solution: y sec²x = ∫ sin x · sec²x dx = ∫ sec x tan x dx = sec x + C.</li>
<li>At x = π/3, y = 0 and sec(π/3) = 2: 0 = 2 + C ⇒ C = −2.</li>
<li>y sec²x = sec x − 2; multiply by cos²x: y = cos x − 2cos²x.</li>
</ol>
<p class="ans"><b>y = cos x − 2 cos²x</b>.</p>
"""),
("Solve: y dx − (x + 2y²) dy = 0. (3 marks)", """
<ol>
<li>In terms of dy/dx the equation is not linear in y, so write it with dx/dy: y dx/dy = x + 2y², i.e. dx/dy − (1/y) x = 2y.</li>
<li>This is linear in x with P₁ = −1/y, Q₁ = 2y. IF = e^(∫ −1/y dy) = e^(−log y) = 1/y (y > 0).</li>
<li>Solution: x · (1/y) = ∫ 2y · (1/y) dy = ∫ 2 dy = 2y + C.</li>
</ol>
<p class="ans"><b>x = 2y² + Cy</b>.</p>
"""),
("Show that x² dy + (xy + y²) dx = 0 is homogeneous, and find its particular solution given that y = 1 when x = 1. (5 marks)", """
<ol>
<li>dy/dx = −(xy + y²)/x² = F(x, y). Then F(λx, λy) = −(λ²xy + λ²y²)/(λ²x²) = F(x, y), so F is homogeneous of degree 0 and the equation is <b>homogeneous</b>.</li>
<li>Put y = vx, dy/dx = v + x dv/dx: v + x dv/dx = −(v + v²), so x dv/dx = −(2v + v²) = −v(v + 2).</li>
<li>Separate: dv/(v(v + 2)) = −dx/x. Partial fractions: 1/(v(v + 2)) = ½ [1/v − 1/(v + 2)].</li>
<li>Integrate: ½ [log|v| − log|v + 2|] = −log|x| + log|C₁|, i.e. log|v/(v + 2)| = log(C₁²/x²). Hence v x²/(v + 2) = C, where C is a constant.</li>
<li>Put v = y/x: (y/x) x² / ((y + 2x)/x) = C ⇒ x²y/(y + 2x) = C, i.e. x²y = C(y + 2x). This is the general solution.</li>
<li>At x = 1, y = 1: 1 = C(1 + 2) ⇒ C = 1/3. So 3x²y = y + 2x.</li>
</ol>
<p class="ans">Particular solution: <b>3x²y = 2x + y</b>, i.e. y = 2x/(3x² − 1).</p>
"""),
],
"mistakes": [
("Degree from the wrong term", "Degree of (y″)³ + (y′)⁴ + y = 0 is 4.", "Degree is the power of the highest-order derivative y″: degree 3."),
("Degree when a derivative is inside a function", "Order 2, degree 1 for y″ + sin(y′) = 0.", "sin(y′) is not a polynomial in y′, so the degree is not defined."),
("Reading P before dividing", "For x dy/dx − y = 2x², P = −1 and IF = e^(−x).", "Divide by x first: P = −1/x, IF = e^(−log x) = 1/x."),
("Leaving the IF out of the integral", "y · IF = ∫ Q dx + C.", "y · IF = ∫ Q · IF dx + C — the IF multiplies Q inside the integral."),
("Wrong derivative after y = vx", "Putting dy/dx = v (or dv/dx).", "y = vx gives dy/dx = v + x dv/dx (product rule)."),
("Forgetting the constant, or adding two", "Integrating both sides without C, or writing C₁ on one side and C₂ on the other.", "Add one arbitrary constant C straight after integrating; find it from the condition for a particular solution."),
("Not substituting back", "Ending a homogeneous problem with an answer in v and x.", "Replace v by y/x so that the final answer is in x and y only."),
],
"revision": [
"Order = order of the highest-order derivative; it never depends on powers.",
"Degree = power of the highest-order derivative, only when the DE is a polynomial in y′, y″, …",
"y″ + sin(y′) = 0 or a term like e^(y′): degree not defined. Remove roots first, then read the degree.",
"Order and degree (when defined) are positive integers.",
"A general solution of an order-n DE has n arbitrary constants; a particular solution has none.",
"Verify a solution by differentiating and substituting: y = a cos x + b sin x satisfies y″ + y = 0.",
"Separable: dy/dx = g(x)h(y) ⇒ ∫ dy/h(y) = ∫ g(x) dx + C.",
"Particular solution: find the general solution first, then put in the given values to find C.",
"dP/dt = kP ⇒ P = P₀ e^(kt); ₹1000 at 5% compounded continuously doubles in 20 logₑ2 ≈ 13.86 years.",
"Homogeneous DE: F(λx, λy) = F(x, y); put y = vx and dy/dx = v + x dv/dx, then separate.",
"For dx/dy = h(x/y), put x = vy and dx/dy = v + y dv/dy.",
"Linear: dy/dx + Py = Q ⇒ IF = e^(∫P dx), y · IF = ∫ Q · IF dx + C.",
"Linear in x: dx/dy + P₁x = Q₁ ⇒ IF = e^(∫P₁ dy), x · IF = ∫ Q₁ · IF dy + C.",
"Make the coefficient of dy/dx 1 before reading P; use e^(log f) = f.",
"IF of dy/dx + 2y tan x = sin x is sec²x; IF of x y′ − y = 2x² is 1/x.",
"Forming a DE from a family of curves is not in the 2026–27 syllabus.",
],
"practice": [
("chapters/differential-equations-12.html", "Differential Equations quiz"),
("cbse-class-12-maths-mock-papers.html", "Class 12 Maths mock papers"),
("formula-board/", "Formula Board revision cards"),
],
}
