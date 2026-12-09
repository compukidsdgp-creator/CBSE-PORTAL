"""Class 12 Mathematics — Chapter 4: Determinants (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "determinants",
"class": "12", "subject": "Mathematics", "subject_slug": "maths", "number": 4,
"title": "Determinants",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-09",
"unit": "Unit II · Algebra",
"description": "CBSE Class 12 Maths Chapter 4 notes: determinants of order 1, 2 and 3, area of a triangle, minors and cofactors, adjoint and inverse of a matrix, and solving linear equations by the matrix method — with diagrams, solved board questions and common mistakes.",
"glance": """
<p>Every square matrix has a single number attached to it, its <b>determinant</b>. This chapter teaches you to evaluate determinants of order up to 3, use them to find the <b>area of a triangle</b> and test collinearity, build <b>minors, cofactors and the adjoint</b>, and find the <b>inverse</b> A⁻¹ = (adj A)/|A|. Everything leads to the chapter's main application: writing a system of linear equations as AX = B, deciding whether it is consistent, and solving it by X = A⁻¹B. With Matrices it makes up the Algebra unit (10 marks), and the 5-mark “find A⁻¹ and hence solve” question appears in almost every paper.</p>
<ul>
  <li>Evaluate a 3 × 3 determinant, or solve |…| = |…| for x.</li>
  <li>Use |kA| = kⁿ|A|, |AB| = |A||B| and |adj A| = |A|ⁿ⁻¹ in 1-mark MCQs.</li>
  <li>Find the area of a triangle, a missing vertex k, or the equation of a line through two points.</li>
  <li>Find adj A and A⁻¹; verify A(adj A) = (adj A)A = |A| I.</li>
  <li>Solve three equations in three unknowns by the matrix method, or test a system for consistency.</li>
</ul>
""",
"concepts": [
("What a determinant is", """
<p>A <b>determinant</b> is a number associated with every <b>square</b> matrix. For A = [aᵢⱼ] of order n it is written |A|, det A or Δ. A rectangular (non-square) matrix has no determinant.</p>
<p>The idea comes from linear equations. The pair a₁x + b₁y = c₁, a₂x + b₂y = c₂ has a unique solution exactly when a₁b₂ − a₂b₁ ≠ 0. That number is the determinant of the coefficient matrix [a₁ b₁ ; a₂ b₂], so the determinant “determines” whether the system has a unique solution.</p>
<p><b>Notation.</b> In these notes a matrix is written row by row with semicolons between rows, e.g. [1 2 ; 3 4], and its determinant with vertical bars, |1 2 ; 3 4|. The bars here do <b>not</b> mean absolute value: a determinant can be negative.</p>
"""),
("Determinants of order 1 and 2", """
<p>For a 1 × 1 matrix A = [a], the determinant is the element itself: |A| = a. So |−5| as a determinant is −5.</p>
<p>For a 2 × 2 matrix, multiply along the leading diagonal and subtract the product along the other diagonal:</p>
<p class="eq">|a₁₁ a₁₂ ; a₂₁ a₂₂| = a₁₁a₂₂ − a₂₁a₁₂</p>
<p>Examples: |2 4 ; −1 2| = 2·2 − (−1)·4 = 4 + 4 = 8; |x x+1 ; x−1 x| = x² − (x² − 1) = 1.</p>
<p>Board questions often set two determinants equal and ask for x. Evaluate each side separately, then solve the resulting equation. A quadratic gives two values — keep both unless the question restricts x.</p>
"""),
("Determinants of order 3: expansion along a row or column", """
<p>A 3 × 3 determinant is reduced to three 2 × 2 determinants. To <b>expand along row 1</b>, take each element of row 1, multiply it by the 2 × 2 determinant left after deleting that element's row and column, and attach the signs + − + :</p>
<p class="eq">Δ = a₁₁(a₂₂a₃₃ − a₃₂a₂₃) − a₁₂(a₂₁a₃₃ − a₃₁a₂₃) + a₁₃(a₂₁a₃₂ − a₃₁a₂₂)</p>
<p>The sign of the term for the element in row i, column j is (−1)ⁱ⁺ʲ: <b>+</b> when i + j is even and <b>−</b> when it is odd. This gives the chessboard <b>sign chart</b> of Fig. 1, beginning with + in the top-left corner.</p>
<p>A determinant can be expanded along <b>any</b> row or column, and every expansion gives the same value. So choose the row or column with the <b>most zeros</b>, because every zero kills a whole term. For Δ = |1 2 4 ; −1 3 0 ; 4 1 0|, column 3 has two zeros. Its first element 4 has sign (−1)¹⁺³ = +, so Δ = 4·|−1 3 ; 4 1| = 4(−1 − 12) = <b>−52</b>.</p>
<p>The worked example of Fig. 1 expands |2 −3 5 ; 6 0 4 ; 1 5 −7| along row 1 to get −28. Expanding along row 2, which has a zero, gives the same answer: −6(21 − 25) + 0 − 4(10 + 3) = 24 − 52 = −28.</p>
<p><b>Two facts used in MCQs.</b></p>
<ul>
  <li>If A = kB, where A and B are square matrices of order n, then <b>|A| = kⁿ|B|</b>, because each of the n rows contributes a factor k. For example, if A is 3 × 3 with |A| = 5, then |2A| = 2³ × 5 = 40, not 10.</li>
  <li><b>|A′| = |A|</b>: expanding A′ along a row is the same as expanding A along the corresponding column.</li>
</ul>
"""),
("Area of a triangle", """
<p>From coordinate geometry, the area of a triangle with vertices (x₁, y₁), (x₂, y₂), (x₃, y₃) is ½[x₁(y₂ − y₃) + x₂(y₃ − y₁) + x₃(y₁ − y₂)]. This expression is exactly the expansion of a determinant, so</p>
<p class="eq">Area = ½ |x₁ y₁ 1 ; x₂ y₂ 1 ; x₃ y₃ 1|</p>
<p>Area is always positive, so we take the <b>absolute value</b> of the determinant (Fig. 3). For A(1, 1), B(6, 2), C(3, 5): Δ = 1(2 − 5) − 1(6 − 3) + 1(30 − 6) = 18, so the area is 9 square units.</p>
<p>Three uses of the formula:</p>
<ul>
  <li><b>Collinearity.</b> Three points lie on one line if and only if the “triangle” they form has zero area, i.e. the determinant is 0.</li>
  <li><b>Missing vertex.</b> If the area is given, write ½|Δ| = given area. Because of the absolute value, Δ can be + or − the value, so there are usually <b>two</b> answers for k.</li>
  <li><b>Equation of a line.</b> A general point P(x, y) lies on the line through (x₁, y₁) and (x₂, y₂) exactly when the three points are collinear: |x y 1 ; x₁ y₁ 1 ; x₂ y₂ 1| = 0. For (1, 2) and (3, 6): x(2 − 6) − y(1 − 3) + (6 − 6) = 0, i.e. −4x + 2y = 0, so <b>y = 2x</b>.</li>
</ul>
"""),
("Minors and cofactors", """
<p>The <b>minor</b> Mᵢⱼ of the element aᵢⱼ is the determinant left after deleting row i and column j (Fig. 2). In a 3 × 3 determinant each minor is a 2 × 2 determinant; in a 2 × 2 determinant each minor is a single element.</p>
<p>The <b>cofactor</b> of aᵢⱼ is the minor with its sign from the chart:</p>
<p class="eq">Aᵢⱼ = (−1)ⁱ⁺ʲ Mᵢⱼ</p>
<p>For Δ = |2 −3 5 ; 6 0 4 ; 1 5 −7|: M₁₂ = |6 4 ; 1 −7| = −42 − 4 = −46, so A₁₂ = (−1)³(−46) = 46. M₂₃ = |2 −3 ; 1 5| = 10 + 3 = 13, so A₂₃ = −13.</p>
<p>Two results connect cofactors with the value of Δ:</p>
<ul>
  <li><b>Elements × their own cofactors</b> along any row or column add up to Δ: Δ = a₁₁A₁₁ + a₁₂A₁₂ + a₁₃A₁₃. In the example the cofactors of row 1 are −20, 46, 30, and 2(−20) + (−3)(46) + 5(30) = −28 = Δ. This is just the expansion rule written with cofactors.</li>
  <li><b>Elements of one row × cofactors of a different row</b> always add up to 0: a₁₁A₂₁ + a₁₂A₂₂ + a₁₃A₂₃ = 0. In the example the cofactors of row 2 are 4, −19, −13, and 2(4) + (−3)(−19) + 5(−13) = 8 + 57 − 65 = 0. (This sum is the expansion of a determinant with two equal rows, which is zero.)</li>
</ul>
<p>These two results are the reason the adjoint formula for the inverse works.</p>
"""),
("Adjoint of a square matrix", """
<p>The <b>adjoint</b> of A, written adj A, is the <b>transpose of the matrix of cofactors</b>: replace every element by its cofactor, then turn rows into columns (Fig. 4). For a 3 × 3 matrix,</p>
<p class="eq">adj A = [A₁₁ A₂₁ A₃₁ ; A₁₂ A₂₂ A₃₂ ; A₁₃ A₂₃ A₃₃]</p>
<p>Notice that the cofactors of row 1 of A form <b>column</b> 1 of adj A. Forgetting this transpose is the most common error in the 5-mark question.</p>
<p><b>2 × 2 shortcut.</b> For A = [a b ; c d], the cofactors are A₁₁ = d, A₁₂ = −c, A₂₁ = −b, A₂₂ = a, so adj A = [d −b ; −c a]: <b>swap the diagonal elements and change the signs of the other two</b>.</p>
<p><b>Theorem 1.</b> For any square matrix A of order n,</p>
<p class="eq">A (adj A) = (adj A) A = |A| I</p>
<p>Reason: the (i, k) element of A(adj A) is row i of A times column k of adj A, i.e. the elements of row i times the cofactors of row k. When i = k this is Δ; when i ≠ k it is 0. So the product has |A| on the diagonal and 0 elsewhere, which is |A| I.</p>
"""),
("Singular matrices and the inverse", """
<p>A square matrix is <b>singular</b> if |A| = 0 and <b>non-singular</b> if |A| ≠ 0. The following results are stated in NCERT for square matrices of order n:</p>
<ul>
  <li><b>Theorem 2.</b> If A and B are non-singular matrices of the same order, then AB and BA are also non-singular. In general, <b>|AB| = |A| |B|</b>.</li>
  <li>Taking determinants in A(adj A) = |A| I gives |A| |adj A| = |A|ⁿ, so <b>|adj A| = |A|ⁿ⁻¹</b>. For a 3 × 3 matrix, |adj A| = |A|².</li>
  <li><b>Theorem 3.</b> A square matrix A is invertible <b>if and only if</b> it is non-singular. If |A| ≠ 0, dividing Theorem 1 by |A| shows that</li>
</ul>
<p class="eq">A⁻¹ = (1/|A|) adj A, &nbsp; provided |A| ≠ 0</p>
<p>Conversely, if A⁻¹ exists then AA⁻¹ = I gives |A| |A⁻¹| = 1, so |A| cannot be 0. The same equation shows <b>|A⁻¹| = 1/|A|</b>.</p>
<p><b>Method for A⁻¹.</b> (1) Find |A|; if it is 0, stop — A⁻¹ does not exist. (2) Find all cofactors. (3) Write adj A, remembering the transpose. (4) Divide every element by |A|. (5) If time allows, check that AA⁻¹ = I for one row.</p>
<p><b>Inverse from a matrix equation.</b> If A² − 4A + I = O, multiplying by A⁻¹ gives A − 4I + A⁻¹ = O, so A⁻¹ = 4I − A. Such questions do not need cofactors at all.</p>
"""),
("Systems of linear equations: consistency", """
<p>A system of equations is <b>consistent</b> if it has one or more solutions and <b>inconsistent</b> if it has none. The system</p>
<p class="eq">a₁x + b₁y + c₁z = d₁, &nbsp; a₂x + b₂y + c₂z = d₂, &nbsp; a₃x + b₃y + c₃z = d₃</p>
<p>is written as <b>AX = B</b>, with coefficient matrix A = [a₁ b₁ c₁ ; a₂ b₂ c₂ ; a₃ b₃ c₃], unknowns X = [x ; y ; z] and constants B = [d₁ ; d₂ ; d₃]. The test (Fig. 5) is:</p>
<ul>
  <li><b>|A| ≠ 0</b>: A⁻¹ exists, and multiplying AX = B on the left by A⁻¹ gives the <b>unique solution X = A⁻¹B</b>. The system is consistent.</li>
  <li><b>|A| = 0</b>: work out (adj A)B.
    <ul>
      <li>(adj A)B ≠ O (not the zero matrix) → <b>no solution</b>; the system is inconsistent.</li>
      <li>(adj A)B = O → the system is either consistent with <b>infinitely many solutions</b> or inconsistent, according to the particular equations.</li>
    </ul>
  </li>
</ul>
<p>Example: x + 3y = 5, 2x + 6y = 8. Here |A| = 6 − 6 = 0 and adj A = [6 −3 ; −2 1], so (adj A)B = [30 − 24 ; −10 + 8] = [6 ; −2] ≠ O. The system is inconsistent — geometrically the two lines are parallel.</p>
"""),
("Solving equations by the matrix method", """
<p>When |A| ≠ 0 the steps for the 5-mark question are:</p>
<ol>
  <li>Write the equations in the order x, y, z, with 0 for any missing variable, and form A, X and B.</li>
  <li>Find |A| and state that it is non-zero, so a unique solution exists.</li>
  <li>Find the nine cofactors, write adj A and then A⁻¹ = (adj A)/|A|.</li>
  <li>Compute X = A⁻¹B and read off x, y, z.</li>
  <li>Check the answer in one of the original equations.</li>
</ol>
<p><b>Order matters:</b> it is X = A⁻¹B, not BA⁻¹ (B is 3 × 1, so BA⁻¹ is not even defined).</p>
<p><b>The product trick.</b> A common 5-mark variant gives two matrices and asks you to find their product first. If PQ = I, then P⁻¹ = Q with no cofactors needed, and a system with coefficient matrix P is solved by X = QB. If PQ = kI, then P⁻¹ = (1/k)Q.</p>
<p><i>Syllabus note:</i> for 2026–27 the chapter covers determinants up to 3 × 3, minors, cofactors, area of a triangle, adjoint and inverse, consistency of systems, and solving systems with a unique solution using the inverse. The section on properties of determinants and Cramer's rule are not in the current syllabus.</p>
"""),
],
"diagrams": [
("sign-chart-expansion", "Left: the sign chart (−1)ⁱ⁺ʲ for a 3 × 3 determinant. Right: expanding a determinant along row 1 with the signs + − +.", """
<svg viewBox="0 0 560 300" role="img" aria-labelledby="t-sgn" xmlns="http://www.w3.org/2000/svg">
<title id="t-sgn">Sign chart of a three by three determinant and expansion of an example along the first row</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="135" y="24" text-anchor="middle" font-size="14" font-weight="700">Sign chart (−1)ⁱ⁺ʲ</text>
<g font-size="12" fill="#6b7280" text-anchor="middle"><text x="75" y="50">C1</text><text x="135" y="50">C2</text><text x="195" y="50">C3</text></g>
<g font-size="12" fill="#6b7280" text-anchor="end"><text x="38" y="89">R1</text><text x="38" y="149">R2</text><text x="38" y="209">R3</text></g>
<g stroke="#94a3b8" stroke-width="1.2">
<rect x="45" y="60" width="60" height="60" fill="#dcfce7"/><rect x="105" y="60" width="60" height="60" fill="#fee2e2"/><rect x="165" y="60" width="60" height="60" fill="#dcfce7"/>
<rect x="45" y="120" width="60" height="60" fill="#fee2e2"/><rect x="105" y="120" width="60" height="60" fill="#dcfce7"/><rect x="165" y="120" width="60" height="60" fill="#fee2e2"/>
<rect x="45" y="180" width="60" height="60" fill="#dcfce7"/><rect x="105" y="180" width="60" height="60" fill="#fee2e2"/><rect x="165" y="180" width="60" height="60" fill="#dcfce7"/>
</g>
<g font-size="26" font-weight="700" text-anchor="middle">
<text x="75" y="99" fill="#15803d">+</text><text x="135" y="99" fill="#b91c1c">−</text><text x="195" y="99" fill="#15803d">+</text>
<text x="75" y="159" fill="#b91c1c">−</text><text x="135" y="159" fill="#15803d">+</text><text x="195" y="159" fill="#b91c1c">−</text>
<text x="75" y="219" fill="#15803d">+</text><text x="135" y="219" fill="#b91c1c">−</text><text x="195" y="219" fill="#15803d">+</text>
</g>
<g font-size="12.5" text-anchor="middle"><text x="135" y="264">+ if i + j is even, − if i + j is odd</text>
<text x="135" y="284" fill="#6b7280">expand along the line with most zeros</text></g>
<line x1="275" y1="20" x2="275" y2="285" stroke="#e5e7eb" stroke-width="1.5"/>
<text x="420" y="24" text-anchor="middle" font-size="14" font-weight="700">Expansion along R1</text>
<rect x="352" y="44" width="136" height="26" rx="5" fill="#1d4ed8" fill-opacity=".12"/>
<g stroke="#1f2937" stroke-width="2"><line x1="350" y1="40" x2="350" y2="136"/><line x1="490" y1="40" x2="490" y2="136"/></g>
<g font-size="16" text-anchor="middle">
<text x="375" y="63" fill="#1d4ed8" font-weight="700">2</text><text x="420" y="63" fill="#1d4ed8" font-weight="700">−3</text><text x="465" y="63" fill="#1d4ed8" font-weight="700">5</text>
<text x="375" y="95">6</text><text x="420" y="95">0</text><text x="465" y="95">4</text>
<text x="375" y="127">1</text><text x="420" y="127">5</text><text x="465" y="127">−7</text>
</g>
<text x="338" y="95" text-anchor="end" font-size="16">Δ =</text>
<g font-size="13">
<text x="300" y="168">M₁₁ = 0·(−7) − 4·5 = −20</text>
<text x="300" y="190">M₁₂ = 6·(−7) − 4·1 = −46</text>
<text x="300" y="212">M₁₃ = 6·5 − 0·1 = 30</text>
<text x="300" y="242">Δ = 2(−20) − (−3)(−46) + 5(30)</text>
<text x="312" y="266" font-weight="700">= −40 − 138 + 150 = −28</text>
</g>
</g>
</svg>
"""),
("minor-cofactor", "Finding a minor: delete the row and the column of the element. For a₁₂ = −3, the minor M₁₂ = −46 and the cofactor A₁₂ = (−1)¹⁺² M₁₂ = 46.", """
<svg viewBox="0 0 560 250" role="img" aria-labelledby="t-min" xmlns="http://www.w3.org/2000/svg">
<title id="t-min">Minor and cofactor of the element in row one, column two of a three by three determinant</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<rect x="114" y="62" width="172" height="30" fill="#b91c1c" fill-opacity=".12"/>
<rect x="182" y="50" width="36" height="150" fill="#b91c1c" fill-opacity=".12"/>
<g stroke="#1f2937" stroke-width="2"><line x1="110" y1="50" x2="110" y2="200"/><line x1="290" y1="50" x2="290" y2="200"/></g>
<g font-size="18" text-anchor="middle">
<text x="150" y="84" fill="#9ca3af">2</text><text x="200" y="84" fill="#b91c1c" font-weight="700">−3</text><text x="250" y="84" fill="#9ca3af">5</text>
<text x="150" y="132" fill="#1d4ed8" font-weight="700">6</text><text x="200" y="132" fill="#9ca3af">0</text><text x="250" y="132" fill="#1d4ed8" font-weight="700">4</text>
<text x="150" y="180" fill="#1d4ed8" font-weight="700">1</text><text x="200" y="180" fill="#9ca3af">5</text><text x="250" y="180" fill="#1d4ed8" font-weight="700">−7</text>
</g>
<g stroke="#b91c1c" stroke-width="1.6"><line x1="120" y1="77" x2="280" y2="77"/><line x1="200" y1="56" x2="200" y2="194"/></g>
<g font-size="12.5" fill="#b91c1c"><text x="200" y="38" text-anchor="middle">delete column 2</text><text x="100" y="82" text-anchor="end">delete row 1</text></g>
<text x="200" y="228" text-anchor="middle" font-size="12.5">element a₁₂ = −3 (row 1, column 2)</text>
<defs><marker id="ar-min" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<line x1="304" y1="128" x2="352" y2="128" stroke="#374151" stroke-width="2" marker-end="url(#ar-min)"/>
<text x="430" y="62" text-anchor="middle" font-size="13" font-weight="700">Minor M₁₂</text>
<g stroke="#1f2937" stroke-width="2"><line x1="390" y1="80" x2="390" y2="160"/><line x1="470" y1="80" x2="470" y2="160"/></g>
<g font-size="18" text-anchor="middle" fill="#1d4ed8" font-weight="700"><text x="413" y="112">6</text><text x="449" y="112">4</text><text x="413" y="148">1</text><text x="449" y="148">−7</text></g>
<g font-size="13" text-anchor="middle"><text x="440" y="192">M₁₂ = 6(−7) − 4(1) = −46</text>
<text x="440" y="218" font-weight="700" fill="#15803d">A₁₂ = (−1)¹⁺² M₁₂ = +46</text></g>
</g>
</svg>
"""),
("area-triangle", "Area of a triangle from its vertices: ½ × |determinant|. For A(1, 1), B(6, 2), C(3, 5) the determinant is 18, so the area is 9 square units. A zero determinant means the points are collinear.", """
<svg viewBox="0 0 560 320" role="img" aria-labelledby="t-ar" xmlns="http://www.w3.org/2000/svg">
<title id="t-ar">Triangle with vertices A one one, B six two and C three five on a grid, with the determinant formula for its area</title>
<defs><marker id="ax-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<g stroke="#e5e7eb" stroke-width="1">
<line x1="85" y1="35" x2="85" y2="280"/><line x1="120" y1="35" x2="120" y2="280"/><line x1="155" y1="35" x2="155" y2="280"/><line x1="190" y1="35" x2="190" y2="280"/><line x1="225" y1="35" x2="225" y2="280"/><line x1="260" y1="35" x2="260" y2="280"/>
<line x1="50" y1="245" x2="290" y2="245"/><line x1="50" y1="210" x2="290" y2="210"/><line x1="50" y1="175" x2="290" y2="175"/><line x1="50" y1="140" x2="290" y2="140"/><line x1="50" y1="105" x2="290" y2="105"/><line x1="50" y1="70" x2="290" y2="70"/>
</g>
<g stroke="#374151" stroke-width="1.4"><line x1="50" y1="280" x2="296" y2="280" marker-end="url(#ax-ar)"/><line x1="50" y1="280" x2="50" y2="28" marker-end="url(#ax-ar)"/></g>
<g font-size="11" fill="#6b7280" text-anchor="middle"><text x="85" y="295">1</text><text x="120" y="295">2</text><text x="155" y="295">3</text><text x="190" y="295">4</text><text x="225" y="295">5</text><text x="260" y="295">6</text></g>
<g font-size="11" fill="#6b7280" text-anchor="end"><text x="44" y="249">1</text><text x="44" y="214">2</text><text x="44" y="179">3</text><text x="44" y="144">4</text><text x="44" y="109">5</text><text x="44" y="74">6</text></g>
<g font-size="12"><text x="296" y="296">x</text><text x="56" y="34">y</text><text x="44" y="295" text-anchor="end">O</text></g>
<path d="M85 245 L260 210 L155 105 Z" fill="#1d4ed8" fill-opacity=".14" stroke="#1d4ed8" stroke-width="2.4" stroke-linejoin="round"/>
<g fill="#1d4ed8"><circle cx="85" cy="245" r="4.5"/><circle cx="260" cy="210" r="4.5"/><circle cx="155" cy="105" r="4.5"/></g>
<g font-size="13" font-weight="700" fill="#1d4ed8"><text x="85" y="266" text-anchor="middle">A(1, 1)</text><text x="267" y="204">B(6, 2)</text><text x="155" y="94" text-anchor="middle">C(3, 5)</text></g>
<text x="430" y="40" text-anchor="middle" font-size="14" font-weight="700">Area of triangle ABC</text>
<text x="380" y="124" text-anchor="end" font-size="15">Area = ½ ×</text>
<g stroke="#1f2937" stroke-width="2"><line x1="392" y1="78" x2="392" y2="160"/><line x1="522" y1="78" x2="522" y2="160"/></g>
<g font-size="15" text-anchor="middle">
<text x="415" y="100">1</text><text x="457" y="100">1</text><text x="499" y="100">1</text>
<text x="415" y="125">6</text><text x="457" y="125">2</text><text x="499" y="125">1</text>
<text x="415" y="150">3</text><text x="457" y="150">5</text><text x="499" y="150">1</text>
</g>
<g font-size="13">
<text x="330" y="192">Δ = 1(2 − 5) − 1(6 − 3) + 1(30 − 6)</text>
<text x="330" y="214">= −3 − 3 + 24 = 18</text>
<text x="330" y="240" font-weight="700" fill="#15803d">Area = ½ × |18| = 9 sq units</text>
<text x="330" y="270" fill="#b91c1c">Δ = 0 ⇔ points are collinear</text>
<text x="330" y="292" fill="#6b7280">use |Δ|: area is never negative</text>
</g>
</g>
</svg>
"""),
("adjoint-inverse", "From A to A⁻¹: replace each element by its cofactor, transpose to get adj A, then divide by |A| (only if |A| ≠ 0). Below: the 2 × 2 shortcut.", """
<svg viewBox="0 0 560 300" role="img" aria-labelledby="t-adj" xmlns="http://www.w3.org/2000/svg">
<title id="t-adj">Flow chart for finding the adjoint and inverse of a matrix, and the two by two shortcut</title>
<defs><marker id="ar-adj" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<g stroke-width="1.6">
<rect x="8" y="30" width="116" height="96" rx="10" fill="#eff6ff" stroke="#1d4ed8"/>
<rect x="152" y="30" width="116" height="96" rx="10" fill="#eff6ff" stroke="#1d4ed8"/>
<rect x="296" y="30" width="116" height="96" rx="10" fill="#eff6ff" stroke="#1d4ed8"/>
<rect x="440" y="30" width="116" height="96" rx="10" fill="#f0fdf4" stroke="#15803d"/>
</g>
<g stroke="#374151" stroke-width="2" marker-end="url(#ar-adj)"><line x1="126" y1="78" x2="149" y2="78"/><line x1="270" y1="78" x2="293" y2="78"/><line x1="414" y1="78" x2="437" y2="78"/></g>
<g font-size="12.5" text-anchor="middle">
<text x="66" y="54" font-weight="700" fill="#1d4ed8">Step 1</text><text x="66" y="76">Find |A|</text><text x="66" y="96">If |A| = 0,</text><text x="66" y="114">no inverse</text>
<text x="210" y="54" font-weight="700" fill="#1d4ed8">Step 2</text><text x="210" y="76">Every cofactor</text><text x="210" y="96">Aᵢⱼ = (−1)ⁱ⁺ʲMᵢⱼ</text><text x="210" y="114">→ matrix [Aᵢⱼ]</text>
<text x="354" y="54" font-weight="700" fill="#1d4ed8">Step 3</text><text x="354" y="76">Transpose it:</text><text x="354" y="96">adj A = [Aᵢⱼ]′</text><text x="354" y="114">(rows → columns)</text>
<text x="498" y="54" font-weight="700" fill="#15803d">Step 4</text><text x="498" y="78">A⁻¹ =</text><text x="498" y="98" font-weight="700">adj A ÷ |A|</text><text x="498" y="116">check AA⁻¹ = I</text>
</g>
<text x="280" y="152" text-anchor="middle" font-size="13" fill="#6b7280">Key identity: A(adj A) = (adj A)A = |A| I</text>
<text x="280" y="184" text-anchor="middle" font-size="13.5" font-weight="700">2 × 2 shortcut</text>
<text x="132" y="236" text-anchor="end" font-size="16">A =</text>
<g fill="none" stroke="#1f2937" stroke-width="2"><path d="M146 202 L140 202 L140 262 L146 262"/><path d="M216 202 L222 202 L222 262 L216 262"/></g>
<g font-size="17" text-anchor="middle"><text x="162" y="226" fill="#1d4ed8" font-weight="700">a</text><text x="200" y="226" fill="#b91c1c" font-weight="700">b</text><text x="162" y="254" fill="#b91c1c" font-weight="700">c</text><text x="200" y="254" fill="#1d4ed8" font-weight="700">d</text></g>
<line x1="240" y1="232" x2="288" y2="232" stroke="#374151" stroke-width="2" marker-end="url(#ar-adj)"/>
<text x="360" y="236" text-anchor="end" font-size="16">adj A =</text>
<g fill="none" stroke="#1f2937" stroke-width="2"><path d="M374 202 L368 202 L368 262 L374 262"/><path d="M452 202 L458 202 L458 262 L452 262"/></g>
<g font-size="17" text-anchor="middle"><text x="392" y="226" fill="#1d4ed8" font-weight="700">d</text><text x="434" y="226" fill="#b91c1c" font-weight="700">−b</text><text x="392" y="254" fill="#b91c1c" font-weight="700">−c</text><text x="434" y="254" fill="#1d4ed8" font-weight="700">a</text></g>
<text x="280" y="290" text-anchor="middle" font-size="12.5">swap a and d · change the signs of b and c · A⁻¹ = adj A ÷ (ad − bc)</text>
</g>
</svg>
"""),
("consistency-chart", "Deciding what kind of solution AX = B has. Board 5-mark questions use the left branch: |A| ≠ 0, so X = A⁻¹B.", """
<svg viewBox="0 0 560 330" role="img" aria-labelledby="t-con" xmlns="http://www.w3.org/2000/svg">
<title id="t-con">Decision chart for consistency of a system of linear equations AX = B</title>
<defs><marker id="ar-con" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<rect x="130" y="12" width="300" height="40" rx="10" fill="#f8fafc" stroke="#475569" stroke-width="1.6"/>
<text x="280" y="37" text-anchor="middle" font-size="13.5"><tspan font-weight="700">AX = B</tspan> (write the system in matrix form)</text>
<line x1="280" y1="52" x2="280" y2="76" stroke="#374151" stroke-width="2" marker-end="url(#ar-con)"/>
<rect x="215" y="78" width="130" height="36" rx="10" fill="#f8fafc" stroke="#475569" stroke-width="1.6"/>
<text x="280" y="101" text-anchor="middle" font-size="13.5" font-weight="700">Find |A|</text>
<g fill="none" stroke="#374151" stroke-width="2"><path d="M215 96 L110 96 L110 134" marker-end="url(#ar-con)"/><path d="M345 96 L420 96 L420 134" marker-end="url(#ar-con)"/></g>
<g font-size="13" font-weight="700"><text x="162" y="88" text-anchor="middle" fill="#15803d">|A| ≠ 0</text><text x="382" y="88" text-anchor="middle" fill="#b91c1c">|A| = 0</text></g>
<rect x="20" y="136" width="180" height="96" rx="10" fill="#f0fdf4" stroke="#15803d" stroke-width="1.8"/>
<g font-size="13" text-anchor="middle"><text x="110" y="160" font-weight="700" fill="#15803d">A⁻¹ exists</text><text x="110" y="182">unique solution</text><text x="110" y="204" font-weight="700">X = A⁻¹B</text><text x="110" y="224" fill="#15803d">consistent</text></g>
<g font-size="12" fill="#6b7280" text-anchor="middle"><text x="110" y="258">board questions solve</text><text x="110" y="276">this case</text></g>
<rect x="330" y="136" width="180" height="38" rx="10" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.6"/>
<text x="420" y="160" text-anchor="middle" font-size="13.5" font-weight="700">Find (adj A)B</text>
<g fill="none" stroke="#374151" stroke-width="2"><path d="M420 174 L420 192"/><path d="M318 192 L480 192"/><path d="M318 192 L318 218" marker-end="url(#ar-con)"/><path d="M480 192 L480 218" marker-end="url(#ar-con)"/></g>
<rect x="240" y="220" width="156" height="96" rx="10" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.6"/>
<g font-size="13" text-anchor="middle"><text x="318" y="244" font-weight="700">(adj A)B ≠ O</text><text x="318" y="270">no solution</text><text x="318" y="294" fill="#b91c1c" font-weight="700">inconsistent</text></g>
<rect x="404" y="220" width="152" height="96" rx="10" fill="#fffbeb" stroke="#b45309" stroke-width="1.6"/>
<g font-size="13" text-anchor="middle"><text x="480" y="244" font-weight="700">(adj A)B = O</text><text x="480" y="268">infinitely many</text><text x="480" y="286">solutions or</text><text x="480" y="304">no solution</text></g>
</g>
</svg>
"""),
],
"formulas": [
("Order 2", "|a b ; c d| = ad − bc", "|2 4 ; −1 2| = 4 + 4 = 8"),
("Order 3 (along R1)", "Δ = a₁₁M₁₁ − a₁₂M₁₂ + a₁₃M₁₃; signs (−1)ⁱ⁺ʲ", "|2 −3 5 ; 6 0 4 ; 1 5 −7| = −28"),
("Scalar multiple", "|kA| = kⁿ|A| for A of order n", "|A| = 5, A is 3 × 3 ⇒ |2A| = 40"),
("Transpose", "|A′| = |A|", "|1 2 ; 3 4| = |1 3 ; 2 4| = −2"),
("Area of a triangle", "½ |x₁ y₁ 1 ; x₂ y₂ 1 ; x₃ y₃ 1| (take absolute value)", "(1, 1), (6, 2), (3, 5) → 9 sq units"),
("Collinear points / line", "determinant = 0; line: |x y 1 ; x₁ y₁ 1 ; x₂ y₂ 1| = 0", "through (1, 2), (3, 6): y = 2x"),
("Minor and cofactor", "Mᵢⱼ = determinant after deleting row i, column j; Aᵢⱼ = (−1)ⁱ⁺ʲMᵢⱼ", "M₁₂ = −46 ⇒ A₁₂ = 46"),
("Cofactor sums", "Σ aᵢⱼAᵢⱼ (same row) = Δ; Σ aᵢⱼAₖⱼ (different rows) = 0", "2(4) + (−3)(−19) + 5(−13) = 0"),
("Adjoint", "adj A = transpose of [Aᵢⱼ]; 2 × 2: [a b ; c d] → [d −b ; −c a]", "adj [3 2 ; 1 1] = [1 −2 ; −1 3]"),
("Adjoint identity", "A(adj A) = (adj A)A = |A| I", "|A| = 11 ⇒ A(adj A) = 11I"),
("Inverse", "A⁻¹ = (adj A)/|A|, exists ⇔ |A| ≠ 0", "[3 2 ; 1 1]⁻¹ = [1 −2 ; −1 3]"),
("Determinant rules", "|AB| = |A||B|; |A⁻¹| = 1/|A|; |adj A| = |A|ⁿ⁻¹", "3 × 3, |A| = 4 ⇒ |adj A| = 16"),
("Matrix method", "AX = B, |A| ≠ 0 ⇒ X = A⁻¹B (unique solution)", "x = 1, y = 2, z = 3 (worked Q7)"),
("Consistency when |A| = 0", "(adj A)B ≠ O → no solution; (adj A)B = O → infinitely many or none", "x + 3y = 5, 2x + 6y = 8: inconsistent"),
],
"worked": [
("If |2x 5 ; 8 x| = |6 −2 ; 7 3|, find x. (1 mark)", """
<ol>
<li>Left side: 2x · x − 8 · 5 = 2x² − 40.</li>
<li>Right side: 6 · 3 − 7 · (−2) = 18 + 14 = 32.</li>
<li>2x² − 40 = 32 ⇒ 2x² = 72 ⇒ x² = 36.</li>
</ol>
<p class="ans">x = <b>±6</b>.</p>
"""),
("A is a square matrix of order 3 with |A| = 4. Find (i) |2A| (ii) |adj A| (iii) |A⁻¹|. (1 mark each)", """
<ol>
<li>|kA| = kⁿ|A| with n = 3: |2A| = 2³ × 4 = <b>32</b>.</li>
<li>|adj A| = |A|ⁿ⁻¹ = 4² = <b>16</b>.</li>
<li>|A⁻¹| = 1/|A| = <b>1/4</b>.</li>
</ol>
<p class="ans">32, 16 and 1/4. (A common wrong answer for (i) is 8 — the factor 2 applies to all three rows.)</p>
"""),
("Find the values of k if the area of the triangle with vertices (k, 0), (4, 0) and (0, 2) is 4 square units. (2 marks)", """
<ol>
<li>Area = ½ |Δ|, where Δ = |k 0 1 ; 4 0 1 ; 0 2 1|.</li>
<li>Expand along row 1: Δ = k(0·1 − 2·1) − 0 + 1(4·2 − 0·0) = −2k + 8.</li>
<li>½ |8 − 2k| = 4 ⇒ |8 − 2k| = 8 ⇒ 8 − 2k = 8 or 8 − 2k = −8.</li>
</ol>
<p class="ans">k = <b>0</b> or k = <b>8</b>.</p>
"""),
("Examine the consistency of the system x + 3y = 5, 2x + 6y = 8. (2 marks)", """
<ol>
<li>A = [1 3 ; 2 6], X = [x ; y], B = [5 ; 8]. |A| = 6 − 6 = 0, so A is singular.</li>
<li>adj A = [6 −3 ; −2 1] (swap the diagonal, change the other signs).</li>
<li>(adj A)B = [6·5 − 3·8 ; −2·5 + 1·8] = [6 ; −2] ≠ O.</li>
</ol>
<p class="ans">Since |A| = 0 and (adj A)B ≠ O, the system has no solution: it is <b>inconsistent</b>.</p>
"""),
("For A = [1 −1 2 ; 3 0 −2 ; 1 0 3], find adj A and verify that A(adj A) = (adj A)A = |A| I. (3 marks)", """
<ol>
<li>|A|: expand along column 2 (two zeros). a₁₂ = −1 has sign −, and M₁₂ = |3 −2 ; 1 3| = 9 + 2 = 11. So |A| = −(−1)(11) = <b>11</b>.</li>
<li>Cofactors: A₁₁ = |0 −2 ; 0 3| = 0, A₁₂ = −11, A₁₃ = |3 0 ; 1 0| = 0; A₂₁ = −|−1 2 ; 0 3| = 3, A₂₂ = |1 2 ; 1 3| = 1, A₂₃ = −|1 −1 ; 1 0| = −1; A₃₁ = |−1 2 ; 0 −2| = 2, A₃₂ = −|1 2 ; 3 −2| = 8, A₃₃ = |1 −1 ; 3 0| = 3.</li>
<li>Cofactor rows become columns: <b>adj A = [0 3 2 ; −11 1 8 ; 0 −1 3]</b>.</li>
<li>A(adj A): row 1 · columns = (0 + 11 + 0, 3 − 1 − 2, 2 − 8 + 6) = (11, 0, 0); similarly rows 2 and 3 give (0, 11, 0) and (0, 0, 11). The product (adj A)A works out the same.</li>
</ol>
<p class="ans">A(adj A) = (adj A)A = [11 0 0 ; 0 11 0 ; 0 0 11] = 11 I = |A| I. Verified.</p>
"""),
("For A = [3 2 ; 1 1], find numbers a and b such that A² + aA + bI = O. Hence find A⁻¹. (3 marks)", """
<ol>
<li>A² = [3 2 ; 1 1][3 2 ; 1 1] = [9 + 2  6 + 2 ; 3 + 1  2 + 1] = [11 8 ; 4 3].</li>
<li>A² + aA + bI = [11 + 3a + b  8 + 2a ; 4 + a  3 + a + b] = O.</li>
<li>8 + 2a = 0 ⇒ a = −4. Then 11 − 12 + b = 0 ⇒ b = 1. (Check: 3 − 4 + 1 = 0 ✓.)</li>
<li>So A² − 4A + I = O. Since |A| = 3 − 2 = 1 ≠ 0, A⁻¹ exists; multiply by A⁻¹: A − 4I + A⁻¹ = O ⇒ A⁻¹ = 4I − A.</li>
<li>4I − A = [4 − 3  0 − 2 ; 0 − 1  4 − 1].</li>
</ol>
<p class="ans">a = −4, b = 1, and <b>A⁻¹ = [1 −2 ; −1 3]</b> (check: adj A ÷ |A| gives the same).</p>
"""),
("Solve by the matrix method: 2x − 3y + 5z = 11, 3x + 2y − 4z = −5, x + y − 2z = −3. (5 marks)", """
<ol>
<li>AX = B with A = [2 −3 5 ; 3 2 −4 ; 1 1 −2], X = [x ; y ; z], B = [11 ; −5 ; −3].</li>
<li>|A| = 2(−4 + 4) + 3(−6 + 4) + 5(3 − 2) = 0 − 6 + 5 = <b>−1 ≠ 0</b>, so A⁻¹ exists and the solution is unique.</li>
<li>Cofactors: A₁₁ = 0, A₁₂ = 2, A₁₃ = 1; A₂₁ = −1, A₂₂ = −9, A₂₃ = −5; A₃₁ = 2, A₃₂ = 23, A₃₃ = 13.</li>
<li>adj A = [0 −1 2 ; 2 −9 23 ; 1 −5 13], so A⁻¹ = (adj A)/(−1) = [0 1 −2 ; −2 9 −23 ; −1 5 −13].</li>
<li>X = A⁻¹B: x = 0(11) + 1(−5) − 2(−3) = 1; y = −2(11) + 9(−5) − 23(−3) = −22 − 45 + 69 = 2; z = −1(11) + 5(−5) − 13(−3) = −11 − 25 + 39 = 3.</li>
<li>Check in equation 1: 2(1) − 3(2) + 5(3) = 2 − 6 + 15 = 11 ✓.</li>
</ol>
<p class="ans"><b>x = 1, y = 2, z = 3</b>.</p>
"""),
("Find the product AB, where A = [1 −1 2 ; 0 2 −3 ; 3 −2 4] and B = [−2 0 1 ; 9 2 −3 ; 6 1 −2]. Use it to solve x − y + 2z = 1, 2y − 3z = 1, 3x − 2y + 4z = 2. (5 marks)", """
<ol>
<li>Row 1 of A × columns of B: (−2 − 9 + 12, 0 − 2 + 2, 1 + 3 − 4) = (1, 0, 0).</li>
<li>Row 2: (0 + 18 − 18, 0 + 4 − 3, 0 − 6 + 6) = (0, 1, 0). Row 3: (−6 − 18 + 24, 0 − 4 + 4, 3 + 6 − 8) = (0, 0, 1).</li>
<li>So AB = I, which means <b>A⁻¹ = B</b>.</li>
<li>The system (with 0x in the second equation) is AX = C, where X = [x ; y ; z] and C = [1 ; 1 ; 2]. Hence X = A⁻¹C = BC.</li>
<li>BC: x = −2(1) + 0(1) + 1(2) = 0; y = 9(1) + 2(1) − 3(2) = 5; z = 6(1) + 1(1) − 2(2) = 3.</li>
<li>Check in equation 3: 3(0) − 2(5) + 4(3) = −10 + 12 = 2 ✓.</li>
</ol>
<p class="ans">AB = I; <b>x = 0, y = 5, z = 3</b>.</p>
"""),
],
"mistakes": [
("Forgetting the transpose in adj A", "Writing the matrix of cofactors [Aᵢⱼ] itself as adj A.", "adj A = [Aᵢⱼ]′: the cofactors of row 1 go into column 1."),
("Treating |kA| like k|A|", "A is 3 × 3, |A| = 5, so |2A| = 10.", "|kA| = kⁿ|A|: |2A| = 2³ × 5 = 40."),
("Missing the sign of a cofactor", "A₁₂ = M₁₂ = −46.", "A₁₂ = (−1)¹⁺² M₁₂ = +46; use the + − + chessboard."),
("Keeping a negative area", "Area = ½ × (−18) = −9 sq units, or only one value of k.", "Area = ½|Δ| = 9; when the area is given, solve Δ = ± (2 × area) for two values."),
("Not checking |A| first", "Finding all nine cofactors, then discovering |A| = 0.", "Find |A| first and state |A| ≠ 0, so A⁻¹ exists and the solution is unique."),
("Multiplying in the wrong order", "X = BA⁻¹", "X = A⁻¹B (B is a column matrix, so BA⁻¹ is not defined)."),
("Using |A| = 0 as ‘no solution’", "|A| = 0, so the system is inconsistent.", "|A| = 0 needs (adj A)B: ≠ O → no solution; = O → infinitely many or none."),
],
"revision": [
"Only square matrices have determinants; |…| here is not absolute value — a determinant can be negative.",
"|a b ; c d| = ad − bc.",
"3 × 3: expand along any row or column with signs (−1)ⁱ⁺ʲ — pick the line with most zeros.",
"|kA| = kⁿ|A| for order n; |A′| = |A|.",
"Area of triangle = ½ |x₁ y₁ 1 ; x₂ y₂ 1 ; x₃ y₃ 1|; take the absolute value.",
"Collinear points ⇔ determinant = 0; line through two points: |x y 1 ; x₁ y₁ 1 ; x₂ y₂ 1| = 0.",
"Given area ⇒ two values of k (Δ = ± 2 × area).",
"Minor Mᵢⱼ: delete row i, column j. Cofactor Aᵢⱼ = (−1)ⁱ⁺ʲMᵢⱼ.",
"Elements × own cofactors = Δ; elements × another row's cofactors = 0.",
"adj A = transpose of the cofactor matrix; 2 × 2: swap a and d, negate b and c.",
"A(adj A) = (adj A)A = |A| I.",
"Singular: |A| = 0. A⁻¹ exists ⇔ |A| ≠ 0, and A⁻¹ = (adj A)/|A|.",
"|AB| = |A||B|, |A⁻¹| = 1/|A|, |adj A| = |A|ⁿ⁻¹ (= |A|² for 3 × 3).",
"AX = B with |A| ≠ 0 ⇒ unique solution X = A⁻¹B (not BA⁻¹).",
"|A| = 0: (adj A)B ≠ O → inconsistent; (adj A)B = O → infinitely many or no solution.",
"If PQ = I then P⁻¹ = Q; if A² − 4A + I = O then A⁻¹ = 4I − A.",
],
"practice": [
("chapters/matrices-12.html", "Matrices & Determinants quiz"),
("cbse-class-12-maths-mock-papers.html", "Class 12 Maths mock papers"),
("virtual-labs/mathematics/17-matrices-operations-studio.html", "Matrices Operations Studio virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
