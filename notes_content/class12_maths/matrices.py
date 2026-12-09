"""Class 12 Mathematics — Chapter 3: Matrices (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "matrices",
"class": "12", "subject": "Mathematics", "subject_slug": "maths", "number": 3,
"title": "Matrices",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-09",
"unit": "Unit II · Algebra",
"description": "CBSE Class 12 Maths Chapter 3 notes: order and types of matrices, equality, addition, scalar and matrix multiplication, transpose, symmetric and skew-symmetric matrices, and invertible matrices — with diagrams, solved board questions and common mistakes.",
"glance": """
<p>A matrix is a rectangular arrangement of numbers in rows and columns, and this chapter is about the algebra of such arrangements. You learn to read the <b>order</b> and the position of each element, recognise the special <b>types</b>, and then add, scale and <b>multiply</b> matrices — where the familiar rules of numbers partly break down (AB need not equal BA). The chapter ends with the <b>transpose</b>, <b>symmetric and skew-symmetric</b> matrices and <b>invertible</b> matrices. With Determinants it forms the Algebra unit (10 marks), and almost every paper has a 1-mark MCQ and a 2- or 3-mark question from here.</p>
<ul>
  <li>Construct a matrix from a rule such as aᵢⱼ = (i + 2j)²/2, and list the possible orders for a given number of elements.</li>
  <li>Use equality of matrices to find unknowns x, y, z, w.</li>
  <li>Multiply matrices row by column; show AB ≠ BA, or that AB = O with A, B non-zero.</li>
  <li>Verify identities such as A² − 5A + 7I = O, and use them to find A⁻¹.</li>
  <li>Write a square matrix as the sum of a symmetric and a skew-symmetric matrix.</li>
</ul>
""",
"concepts": [
("What a matrix is: order and elements", """
<p>A <b>matrix</b> is an ordered rectangular array of numbers (or functions), enclosed in brackets. The numbers are its <b>elements</b> or <b>entries</b>. Horizontal lines of elements are <b>rows</b> and vertical lines are <b>columns</b>. Matrices are named with capital letters A, B, C, …</p>
<p>Matrices give a compact way to store data. For example, if shop P sells 12 pens and 5 notebooks in a day and shop Q sells 9 pens and 8 notebooks, the sales can be recorded as a matrix with one row per shop and one column per item. In these notes a matrix is written row by row, with rows separated by semicolons:</p>
<p class="eq">S = [12  5 ; 9  8]   (row 1 = shop P, row 2 = shop Q)</p>
<p>A matrix with <b>m rows and n columns</b> has <b>order m × n</b> (read “m by n”) and contains <b>mn elements</b>. The element in the i-th row and j-th column is written <b>aᵢⱼ</b> — the first subscript is always the row, the second the column (Fig. 1). A general m × n matrix is written compactly as</p>
<p class="eq">A = [aᵢⱼ]ₘₓₙ,  1 ≤ i ≤ m, 1 ≤ j ≤ n</p>
<p><b>Possible orders.</b> If a matrix has 8 elements, its order m × n must satisfy mn = 8, so the possible orders are 1 × 8, 8 × 1, 2 × 4 and 4 × 2. A prime number of elements, such as 5, allows only 1 × 5 and 5 × 1.</p>
<p><b>Constructing a matrix from a rule.</b> To build a 2 × 2 matrix with aᵢⱼ = (i + 2j)²/2, substitute each (i, j): a₁₁ = 9/2, a₁₂ = 25/2, a₂₁ = 8, a₂₂ = 18, so A = [9/2  25/2 ; 8  18]. Work cell by cell and keep i for the row.</p>
<p>A point (x, y) of the plane can itself be stored as a column matrix [x ; y], which is why matrices are used to describe transformations of figures and in computer graphics.</p>
"""),
("Types of matrices", """
<p>Each type below is shown in Fig. 3. Learn the defining condition, because MCQs test it directly.</p>
<ul>
  <li><b>Column matrix</b> — only one column; order m × 1. Example: [4 ; 0 ; −3].</li>
  <li><b>Row matrix</b> — only one row; order 1 × n. Example: [2  −1  5].</li>
  <li><b>Square matrix</b> — number of rows equals number of columns (m = n); called a square matrix of order n. The elements a₁₁, a₂₂, …, aₙₙ form its <b>principal (leading) diagonal</b>.</li>
  <li><b>Diagonal matrix</b> — a square matrix in which every element off the diagonal is zero: bᵢⱼ = 0 whenever i ≠ j. Diagonal elements may be anything, including 0.</li>
  <li><b>Scalar matrix</b> — a diagonal matrix whose diagonal elements are all equal to the same number k: bᵢⱼ = 0 for i ≠ j and bᵢᵢ = k.</li>
  <li><b>Identity (unit) matrix</b> — a scalar matrix with every diagonal element 1; written Iₙ or simply I. So aᵢⱼ = 1 if i = j and 0 if i ≠ j.</li>
  <li><b>Zero (null) matrix</b> — every element is 0; written O. It can be of any order, not only square.</li>
</ul>
<p>The types nest inside one another: every identity matrix is a scalar matrix, every scalar matrix is a diagonal matrix, and every diagonal matrix is square. The reverse statements are false. A square matrix of order n has n² elements, of which n lie on the principal diagonal.</p>
"""),
("Equality of matrices", """
<p>Two matrices A = [aᵢⱼ] and B = [bᵢⱼ] are <b>equal</b>, A = B, only if</p>
<ol>
  <li>they have the <b>same order</b>, and</li>
  <li>every element of A equals the <b>corresponding</b> element of B: aᵢⱼ = bᵢⱼ for all i and j.</li>
</ol>
<p>So [1  2] ≠ [1 ; 2], even though the entries are the same, because the orders 1 × 2 and 2 × 1 differ. Equality of two m × n matrices gives mn separate equations, which is how unknown entries are found: equate corresponding elements and solve the resulting equations simultaneously. For example, [x + y  3 ; 5  x − y] = [7  3 ; 5  1] gives x + y = 7 and x − y = 1, so x = 4 and y = 3.</p>
"""),
("Addition, negative, difference and scalar multiplication", """
<p><b>Addition.</b> Two matrices of the <b>same order</b> are added by adding corresponding elements: if A = [aᵢⱼ] and B = [bᵢⱼ] are both m × n, then A + B = [aᵢⱼ + bᵢⱼ]ₘₓₙ. Matrices of different orders cannot be added — the sum is simply not defined.</p>
<p><b>Multiplication by a scalar.</b> For a number k, kA is obtained by multiplying <b>every</b> element of A by k: kA = [k aᵢⱼ]. The <b>negative</b> of A is −A = (−1)A, and the <b>difference</b> is A − B = A + (−1)B, formed by subtracting corresponding elements.</p>
<p>Example: with A = [2  −1 ; 3  0] and B = [1  4 ; −2  5],</p>
<p class="eq">A + B = [3  3 ; 1  5],  3A = [6  −3 ; 9  0],  A − B = [1  −5 ; 5  −5]</p>
<p><b>Properties of addition</b> (A, B, C of the same order): commutative, A + B = B + A; associative, (A + B) + C = A + (B + C); the zero matrix O of the same order is the additive identity, A + O = A; and −A is the additive inverse, A + (−A) = O.</p>
<p><b>Properties of scalar multiplication</b> (k, l numbers): k(A + B) = kA + kB; (k + l)A = kA + lA; and k(lA) = (kl)A. These let you solve matrix equations such as 2X + Y = P, X − Y = Q exactly as you would solve ordinary simultaneous equations — add, subtract and divide by numbers, but never divide by a matrix.</p>
"""),
("Multiplication of matrices", """
<p>The product AB is defined only when the <b>number of columns of A equals the number of rows of B</b>. If A is m × n and B is n × p, then AB is m × p:</p>
<p class="eq">(m × <b>n</b>) · (<b>n</b> × p) → m × p</p>
<p>To find the element cᵢₖ of AB, take the <b>i-th row of A</b> and the <b>k-th column of B</b>, multiply corresponding elements in pairs and add (Fig. 2):</p>
<p class="eq">cᵢₖ = aᵢ₁b₁ₖ + aᵢ₂b₂ₖ + … + aᵢₙbₙₖ = Σⱼ aᵢⱼbⱼₖ</p>
<p>For A = [1  2  3 ; 4  5  6] (2 × 3) and B = [2  1 ; 0  −1 ; 1  3] (3 × 2): c₁₁ = 1·2 + 2·0 + 3·1 = 5, c₁₂ = 1·1 + 2·(−1) + 3·3 = 8, c₂₁ = 4·2 + 5·0 + 6·1 = 14, c₂₂ = 4·1 + 5·(−1) + 6·3 = 17. So AB = [5  8 ; 14  17].</p>
<p><b>Multiplication is not commutative.</b> Three different things can go wrong when the order is reversed:</p>
<ul>
  <li>AB may exist while BA does not (A of order 3 × 2, B of order 2 × 4: AB is 3 × 4, but BA would need the 4 columns of B to match the 3 rows of A).</li>
  <li>Both may exist but have different orders (above, AB is 2 × 2 while BA is 3 × 3).</li>
  <li>Both may be square of the same order and still differ: for A = [1  2 ; 0  1] and B = [1  0 ; 3  1], AB = [7  2 ; 3  1] but BA = [1  2 ; 3  7].</li>
</ul>
<p><b>Zero product with non-zero factors.</b> For real numbers, ab = 0 forces a = 0 or b = 0. Not so for matrices: A = [0  −1 ; 0  2] and B = [3  5 ; 0  0] are both non-zero, yet AB = [0  0 ; 0  0] = O. Hence you cannot cancel a matrix from both sides of an equation.</p>
<p><b>Properties that do hold</b> (whenever the products are defined): associative, (AB)C = A(BC); distributive, A(B + C) = AB + AC and (A + B)C = AC + BC; and the identity, IA = AI = A for a square matrix A with I of the same order. Powers of a square matrix are defined by A² = AA, A³ = A²A, and so on. Because AB ≠ BA in general, (A + B)² = A² + AB + BA + B², which equals A² + 2AB + B² only when AB = BA.</p>
<p><b>Matrix polynomials.</b> If f(x) = x² − 5x + 7, then f(A) = A² − 5A + 7I — the constant term is multiplied by the identity matrix of the same order so that every term is a matrix.</p>
"""),
("Transpose of a matrix", """
<p>The <b>transpose</b> of an m × n matrix A, written A′ or Aᵀ, is the n × m matrix obtained by turning rows into columns: the first row of A becomes the first column of A′, and so on (Fig. 4). If A = [aᵢⱼ]ₘₓₙ then A′ = [aⱼᵢ]ₙₓₘ.</p>
<p class="eq">A = [1  2  3 ; 4  5  6]  ⇒  A′ = [1  4 ; 2  5 ; 3  6]</p>
<p><b>Properties of transpose</b> (for matrices of suitable orders and any scalar k):</p>
<ol>
  <li>(A′)′ = A</li>
  <li>(kA)′ = kA′</li>
  <li>(A + B)′ = A′ + B′</li>
  <li><b>(AB)′ = B′A′</b> — the order reverses. (A′B′ is usually a different matrix, and may not even have the right order: if A is 2 × 3 and B is 3 × 2, then (AB)′ is 2 × 2 but A′B′ is (3 × 2)(2 × 3) = 3 × 3.)</li>
</ol>
"""),
("Symmetric and skew-symmetric matrices", """
<p>A square matrix A = [aᵢⱼ] is</p>
<ul>
  <li><b>symmetric</b> if A′ = A, i.e. aᵢⱼ = aⱼᵢ for all i, j — entries mirror-imaged across the principal diagonal are equal;</li>
  <li><b>skew-symmetric</b> if A′ = −A, i.e. aᵢⱼ = −aⱼᵢ for all i, j — mirror-image entries are negatives of each other.</li>
</ul>
<p><b>Diagonal of a skew-symmetric matrix.</b> Putting j = i in aᵢⱼ = −aⱼᵢ gives aᵢᵢ = −aᵢᵢ, so 2aᵢᵢ = 0 and <b>every diagonal element is zero</b>. This one-line proof is a favourite 1–2 mark question. The zero matrix is the only matrix that is both symmetric and skew-symmetric.</p>
<p><b>Theorem 1.</b> For any square matrix A with real entries, A + A′ is symmetric and A − A′ is skew-symmetric.</p>
<p><i>Proof.</i> Let B = A + A′. Then B′ = (A + A′)′ = A′ + (A′)′ = A′ + A = B, so B is symmetric. Let C = A − A′. Then C′ = A′ − (A′)′ = A′ − A = −(A − A′) = −C, so C is skew-symmetric.</p>
<p><b>Theorem 2.</b> Every square matrix can be written as the sum of a symmetric and a skew-symmetric matrix:</p>
<p class="eq">A = ½(A + A′) + ½(A − A′) = P + Q</p>
<p>By Theorem 1 (and since (kA)′ = kA′), P = ½(A + A′) is symmetric and Q = ½(A − A′) is skew-symmetric. In an answer, always <b>verify</b> both: show P′ = P, Q′ = −Q and P + Q = A.</p>
<p>Two quick consequences: if A and B are symmetric matrices of the same order, AB − BA is skew-symmetric (since (AB − BA)′ = B′A′ − A′B′ = BA − AB), and AB is symmetric if and only if AB = BA.</p>
"""),
("Invertible matrices", """
<p>Let A be a <b>square</b> matrix of order m. If there is a square matrix B of the same order such that</p>
<p class="eq">AB = BA = I</p>
<p>then B is called the <b>inverse</b> of A, written A⁻¹, and A is said to be <b>invertible</b>. Both products must give I. A rectangular matrix never has an inverse, because AB and BA cannot both be defined with the same order. A is then also the inverse of B.</p>
<p>Example: for A = [2  3 ; 1  2] and B = [2  −3 ; −1  2], AB = [4 − 3  −6 + 6 ; 2 − 2  −3 + 4] = I and BA = I as well, so B = A⁻¹. (A general method for finding inverses, using the determinant and adjoint, comes in Chapter 4.)</p>
<p><b>Theorem 3 (uniqueness of inverse).</b> The inverse of a square matrix, if it exists, is unique.</p>
<p><i>Proof.</i> Suppose B and C are both inverses of A, so AB = BA = I and AC = CA = I. Then</p>
<p class="eq">B = BI = B(AC) = (BA)C = IC = C</p>
<p>so the two inverses are the same matrix.</p>
<p><b>Theorem 4.</b> If A and B are invertible matrices of the same order, then AB is invertible and</p>
<p class="eq">(AB)⁻¹ = B⁻¹A⁻¹</p>
<p><i>Proof.</i> (AB)(B⁻¹A⁻¹) = A(BB⁻¹)A⁻¹ = AIA⁻¹ = AA⁻¹ = I, and (B⁻¹A⁻¹)(AB) = B⁻¹(A⁻¹A)B = B⁻¹IB = B⁻¹B = I. By definition and uniqueness, B⁻¹A⁻¹ is the inverse of AB.</p>
<p><b>Inverse from a matrix identity.</b> If A satisfies, say, A² − 5A + 7I = O, rearrange to A(A − 5I) = −7I, i.e. A · (1/7)(5I − A) = I. Hence A⁻¹ = (1/7)(5I − A). Multiplying by A⁻¹ on both sides gives the same result directly. This is a common 3-mark pattern (see the worked questions).</p>
"""),
],
"diagrams": [
("anatomy", "Parts of a matrix: a 3 × 4 matrix has 3 rows, 4 columns and 12 elements; aᵢⱼ sits in row i, column j.", """
<svg viewBox="0 0 560 330" role="img" aria-labelledby="t-an" xmlns="http://www.w3.org/2000/svg">
<title id="t-an">Anatomy of a 3 by 4 matrix: rows, columns, element a two three and order</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<rect x="192" y="132" width="48" height="36" rx="5" fill="#dbeafe"/>
<rect x="244" y="132" width="48" height="36" rx="5" fill="#dbeafe"/>
<rect x="296" y="132" width="48" height="36" rx="5" fill="#fcd34d"/>
<rect x="348" y="132" width="48" height="36" rx="5" fill="#dbeafe"/>
<rect x="296" y="92" width="48" height="36" rx="5" fill="#fef3c7"/>
<rect x="296" y="172" width="48" height="36" rx="5" fill="#fef3c7"/>
<path d="M195 86 H188 V214 H195" fill="none" stroke="#1f2937" stroke-width="2"/>
<path d="M393 86 H400 V214 H393" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="216" y="115.76" text-anchor="middle" font-size="16" fill="#1f2937">a₁₁</text>
<text x="268" y="115.76" text-anchor="middle" font-size="16" fill="#1f2937">a₁₂</text>
<text x="320" y="115.76" text-anchor="middle" font-size="16" fill="#1f2937">a₁₃</text>
<text x="372" y="115.76" text-anchor="middle" font-size="16" fill="#1f2937">a₁₄</text>
<text x="216" y="155.76" text-anchor="middle" font-size="16" fill="#1f2937">a₂₁</text>
<text x="268" y="155.76" text-anchor="middle" font-size="16" fill="#1f2937">a₂₂</text>
<text x="320" y="155.76" text-anchor="middle" font-size="16" fill="#1f2937">a₂₃</text>
<text x="372" y="155.76" text-anchor="middle" font-size="16" fill="#1f2937">a₂₄</text>
<text x="216" y="195.76" text-anchor="middle" font-size="16" fill="#1f2937">a₃₁</text>
<text x="268" y="195.76" text-anchor="middle" font-size="16" fill="#1f2937">a₃₂</text>
<text x="320" y="195.76" text-anchor="middle" font-size="16" fill="#1f2937">a₃₃</text>
<text x="372" y="195.76" text-anchor="middle" font-size="16" fill="#1f2937">a₃₄</text>
<text x="164" y="156.0" text-anchor="end" font-size="20" font-weight="700">A =</text>
<line x1="198" y1="165" x2="70" y2="224.0" stroke="#6b7280"/>
<text x="14" y="238.0" font-size="13" font-weight="700" fill="#1d4ed8">Row 2</text>
<text x="14" y="254.0" font-size="12">(horizontal line)</text>
<line x1="320.0" y1="84" x2="320.0" y2="46" stroke="#6b7280"/>
<text x="320.0" y="26" text-anchor="middle" font-size="13" font-weight="700" fill="#b45309">Column 3</text>
<text x="320.0" y="41" text-anchor="middle" font-size="12">(vertical line)</text>
<circle cx="320.0" cy="150.0" r="19" fill="none" stroke="#b91c1c" stroke-width="2"/>
<polyline points="333.4,136.6 346,130 346,76 440,64" fill="none" stroke="#6b7280"/>
<text x="444" y="50" font-size="13" font-weight="700" fill="#b91c1c">element a₂₃</text>
<text x="444" y="66" font-size="12">row 2, column 3</text>
<path d="M190 224 q0 8 8 8 H286.0 q8 0 8 8 q0 -8 8 -8 H390 q8 0 8 -8" fill="none" stroke="#6b7280" stroke-width="1.5"/>
<text x="294.0" y="260" text-anchor="middle" font-size="13">n = 4 columns</text>
<path d="M414 90 q8 0 8 8 V142.0 q0 8 8 8 q-8 0 -8 8 V202 q0 8 -8 8" fill="none" stroke="#6b7280" stroke-width="1.5"/>
<text x="436" y="155.0" font-size="13">m = 3 rows</text>
<text x="280" y="298" text-anchor="middle" font-size="14" font-weight="700">Order 3 × 4  ·  A = [aᵢⱼ]₃ₓ₄  ·  3 × 4 = 12 elements</text>
<text x="280" y="318" text-anchor="middle" font-size="12" fill="#6b7280">First subscript i = row number, second subscript j = column number</text>
</g>
</svg>
"""),
("multiplication", "Row-by-column multiplication: the element in row i, column k of AB uses row i of A and column k of B. The inner orders must match.", """
<svg viewBox="0 0 560 325" role="img" aria-labelledby="t-mu" xmlns="http://www.w3.org/2000/svg">
<title id="t-mu">Row-by-column multiplication of a 2 by 3 matrix and a 3 by 2 matrix</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<rect x="54" y="72" width="32" height="30" rx="5" fill="#dbeafe"/>
<rect x="90" y="72" width="32" height="30" rx="5" fill="#dbeafe"/>
<rect x="126" y="72" width="32" height="30" rx="5" fill="#dbeafe"/>
<path d="M57 66 H50 V142 H57" fill="none" stroke="#1f2937" stroke-width="2"/>
<path d="M155 66 H162 V142 H155" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="70" y="92.76" text-anchor="middle" font-size="16" fill="#1f2937">1</text>
<text x="106" y="92.76" text-anchor="middle" font-size="16" fill="#1f2937">2</text>
<text x="142" y="92.76" text-anchor="middle" font-size="16" fill="#1f2937">3</text>
<text x="70" y="126.76" text-anchor="middle" font-size="16" fill="#1f2937">4</text>
<text x="106" y="126.76" text-anchor="middle" font-size="16" fill="#1f2937">5</text>
<text x="142" y="126.76" text-anchor="middle" font-size="16" fill="#1f2937">6</text>
<rect x="230" y="55" width="36" height="30" rx="5" fill="#fef3c7"/>
<rect x="230" y="89" width="36" height="30" rx="5" fill="#fef3c7"/>
<rect x="230" y="123" width="36" height="30" rx="5" fill="#fef3c7"/>
<path d="M233 49 H226 V159 H233" fill="none" stroke="#1f2937" stroke-width="2"/>
<path d="M303 49 H310 V159 H303" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="248" y="75.76" text-anchor="middle" font-size="16" fill="#1f2937">2</text>
<text x="288" y="75.76" text-anchor="middle" font-size="16" fill="#1f2937">1</text>
<text x="248" y="109.76" text-anchor="middle" font-size="16" fill="#1f2937">0</text>
<text x="288" y="109.76" text-anchor="middle" font-size="16" fill="#1f2937">−1</text>
<text x="248" y="143.76" text-anchor="middle" font-size="16" fill="#1f2937">1</text>
<text x="288" y="143.76" text-anchor="middle" font-size="16" fill="#1f2937">3</text>
<rect x="394" y="72" width="40" height="30" rx="5" fill="#fcd34d"/>
<path d="M397 66 H390 V142 H397" fill="none" stroke="#1f2937" stroke-width="2"/>
<path d="M475 66 H482 V142 H475" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="414" y="92.76" text-anchor="middle" font-size="16" fill="#1f2937">5</text>
<text x="458" y="92.76" text-anchor="middle" font-size="16" fill="#1f2937">8</text>
<text x="414" y="126.76" text-anchor="middle" font-size="16" fill="#1f2937">14</text>
<text x="458" y="126.76" text-anchor="middle" font-size="16" fill="#1f2937">17</text>
<text x="197.0" y="110.0" text-anchor="middle" font-size="20">×</text>
<text x="350.0" y="110.0" text-anchor="middle" font-size="20">=</text>
<text x="106.0" y="52" text-anchor="middle" font-size="14" font-weight="700">A</text>
<text x="268.0" y="39" text-anchor="middle" font-size="14" font-weight="700">B</text>
<text x="436.0" y="52" text-anchor="middle" font-size="14" font-weight="700">AB</text>
<text x="106.0" y="200" text-anchor="middle" font-size="13" fill="#6b7280">2 × 3</text>
<text x="268.0" y="200" text-anchor="middle" font-size="13" fill="#6b7280">3 × 2</text>
<text x="436.0" y="200" text-anchor="middle" font-size="13" fill="#6b7280">2 × 2</text>
<text x="40" y="91" text-anchor="end" font-size="11" fill="#1d4ed8">row 1</text>
<text x="248" y="175" text-anchor="middle" font-size="11" fill="#b45309">column 1</text>
<rect x="40" y="212" width="480" height="40" rx="10" fill="#f8fafc" stroke="#cbd5e1"/>
<text x="280" y="237" text-anchor="middle" font-size="13">(2 × <tspan font-weight="700" fill="#b91c1c">3</tspan>) · (<tspan font-weight="700" fill="#b91c1c">3</tspan> × 2) → inner numbers equal, so AB exists and has order 2 × 2</text>
<text x="280" y="284" text-anchor="middle" font-size="15" font-weight="700">c₁₁ = (row 1 of A) · (column 1 of B) = 1·2 + 2·0 + 3·1 = 5</text>
<text x="280" y="308" text-anchor="middle" font-size="12" fill="#6b7280">In general cᵢₖ = aᵢ₁b₁ₖ + aᵢ₂b₂ₖ + … + aᵢₙbₙₖ  (multiply in pairs, then add)</text>
</g>
</svg>
"""),
("types", "The special types of matrices. Identity ⊂ scalar ⊂ diagonal ⊂ square.", """
<svg viewBox="0 0 560 385" role="img" aria-labelledby="t-ty" xmlns="http://www.w3.org/2000/svg">
<title id="t-ty">Types of matrices: row, column, square, diagonal, scalar, identity and zero</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<path d="M30.0 92.0 H23.0 V126.0 H30.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<path d="M110.0 92.0 H117.0 V126.0 H110.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="40" y="114.04" text-anchor="middle" font-size="14" fill="#1f2937">2</text>
<text x="70" y="114.04" text-anchor="middle" font-size="14" fill="#1f2937">−1</text>
<text x="100" y="114.04" text-anchor="middle" font-size="14" fill="#1f2937">5</text>
<text x="70" y="54" text-anchor="middle" font-size="13" font-weight="700" fill="#1a3a6b">Row matrix</text>
<text x="70" y="176" text-anchor="middle" font-size="12" fill="#6b7280">1 × 3</text>
<path d="M200.0 66.0 H193.0 V152.0 H200.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<path d="M220.0 66.0 H227.0 V152.0 H220.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="210" y="88.04" text-anchor="middle" font-size="14" fill="#1f2937">4</text>
<text x="210" y="114.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="210" y="140.04" text-anchor="middle" font-size="14" fill="#1f2937">−3</text>
<text x="210" y="54" text-anchor="middle" font-size="13" font-weight="700" fill="#1a3a6b">Column matrix</text>
<text x="210" y="176" text-anchor="middle" font-size="12" fill="#6b7280">3 × 1</text>
<rect x="307.0" y="72.0" width="26" height="22" rx="5" fill="#fef3c7"/>
<rect x="337.0" y="98.0" width="26" height="22" rx="5" fill="#fef3c7"/>
<rect x="367.0" y="124.0" width="26" height="22" rx="5" fill="#fef3c7"/>
<path d="M310.0 66.0 H303.0 V152.0 H310.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<path d="M390.0 66.0 H397.0 V152.0 H390.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="320" y="88.04" text-anchor="middle" font-size="14" fill="#1f2937">3</text>
<text x="350" y="88.04" text-anchor="middle" font-size="14" fill="#1f2937">1</text>
<text x="380" y="88.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="320" y="114.04" text-anchor="middle" font-size="14" fill="#1f2937">5</text>
<text x="350" y="114.04" text-anchor="middle" font-size="14" fill="#1f2937">−2</text>
<text x="380" y="114.04" text-anchor="middle" font-size="14" fill="#1f2937">7</text>
<text x="320" y="140.04" text-anchor="middle" font-size="14" fill="#1f2937">1</text>
<text x="350" y="140.04" text-anchor="middle" font-size="14" fill="#1f2937">4</text>
<text x="380" y="140.04" text-anchor="middle" font-size="14" fill="#1f2937">6</text>
<text x="350" y="54" text-anchor="middle" font-size="13" font-weight="700" fill="#1a3a6b">Square matrix</text>
<text x="350" y="176" text-anchor="middle" font-size="12" fill="#6b7280">m = n</text>
<rect x="447.0" y="72.0" width="26" height="22" rx="5" fill="#fef3c7"/>
<rect x="477.0" y="98.0" width="26" height="22" rx="5" fill="#fef3c7"/>
<rect x="507.0" y="124.0" width="26" height="22" rx="5" fill="#fef3c7"/>
<path d="M450.0 66.0 H443.0 V152.0 H450.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<path d="M530.0 66.0 H537.0 V152.0 H530.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="460" y="88.04" text-anchor="middle" font-size="14" fill="#1f2937">4</text>
<text x="490" y="88.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="520" y="88.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="460" y="114.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="490" y="114.04" text-anchor="middle" font-size="14" fill="#1f2937">−1</text>
<text x="520" y="114.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="460" y="140.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="490" y="140.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="520" y="140.04" text-anchor="middle" font-size="14" fill="#1f2937">2</text>
<text x="490" y="54" text-anchor="middle" font-size="13" font-weight="700" fill="#1a3a6b">Diagonal matrix</text>
<text x="490" y="176" text-anchor="middle" font-size="12" fill="#6b7280">bᵢⱼ = 0 for i ≠ j</text>
<rect x="67.0" y="232.0" width="26" height="22" rx="5" fill="#fef3c7"/>
<rect x="97.0" y="258.0" width="26" height="22" rx="5" fill="#fef3c7"/>
<rect x="127.0" y="284.0" width="26" height="22" rx="5" fill="#fef3c7"/>
<path d="M70.0 226.0 H63.0 V312.0 H70.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<path d="M150.0 226.0 H157.0 V312.0 H150.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="80" y="248.04" text-anchor="middle" font-size="14" fill="#1f2937">5</text>
<text x="110" y="248.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="140" y="248.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="80" y="274.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="110" y="274.04" text-anchor="middle" font-size="14" fill="#1f2937">5</text>
<text x="140" y="274.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="80" y="300.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="110" y="300.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="140" y="300.04" text-anchor="middle" font-size="14" fill="#1f2937">5</text>
<text x="110" y="214" text-anchor="middle" font-size="13" font-weight="700" fill="#1a3a6b">Scalar matrix</text>
<text x="110" y="336" text-anchor="middle" font-size="12" fill="#6b7280">equal diagonal entries</text>
<rect x="237.0" y="232.0" width="26" height="22" rx="5" fill="#fef3c7"/>
<rect x="267.0" y="258.0" width="26" height="22" rx="5" fill="#fef3c7"/>
<rect x="297.0" y="284.0" width="26" height="22" rx="5" fill="#fef3c7"/>
<path d="M240.0 226.0 H233.0 V312.0 H240.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<path d="M320.0 226.0 H327.0 V312.0 H320.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="250" y="248.04" text-anchor="middle" font-size="14" fill="#1f2937">1</text>
<text x="280" y="248.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="310" y="248.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="250" y="274.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="280" y="274.04" text-anchor="middle" font-size="14" fill="#1f2937">1</text>
<text x="310" y="274.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="250" y="300.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="280" y="300.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="310" y="300.04" text-anchor="middle" font-size="14" fill="#1f2937">1</text>
<text x="280" y="214" text-anchor="middle" font-size="13" font-weight="700" fill="#1a3a6b">Identity matrix I₃</text>
<text x="280" y="336" text-anchor="middle" font-size="12" fill="#6b7280">1s on the diagonal</text>
<path d="M410.0 239.0 H403.0 V299.0 H410.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<path d="M490.0 239.0 H497.0 V299.0 H490.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="420" y="261.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="450" y="261.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="480" y="261.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="420" y="287.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="450" y="287.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="480" y="287.04" text-anchor="middle" font-size="14" fill="#1f2937">0</text>
<text x="450" y="214" text-anchor="middle" font-size="13" font-weight="700" fill="#1a3a6b">Zero matrix O</text>
<text x="450" y="336" text-anchor="middle" font-size="12" fill="#6b7280">every entry 0</text>
<text x="280" y="372" text-anchor="middle" font-size="12" fill="#6b7280">Shaded cells = principal (leading) diagonal a₁₁, a₂₂, a₃₃ of a square matrix</text>
</g>
</svg>
"""),
("transpose", "Transpose turns rows into columns. A symmetric matrix equals its transpose; a skew-symmetric matrix equals the negative of its transpose and has zeros on the diagonal.", """
<svg viewBox="0 0 560 350" role="img" aria-labelledby="t-tr" xmlns="http://www.w3.org/2000/svg">
<title id="t-tr">Transpose of a 2 by 3 matrix, and examples of symmetric and skew-symmetric matrices</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<rect x="72" y="64" width="32" height="28" rx="5" fill="#dbeafe"/>
<rect x="108" y="64" width="32" height="28" rx="5" fill="#dbeafe"/>
<rect x="144" y="64" width="32" height="28" rx="5" fill="#dbeafe"/>
<path d="M75 58 H68 V130 H75" fill="none" stroke="#1f2937" stroke-width="2"/>
<path d="M173 58 H180 V130 H173" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="88" y="83.76" text-anchor="middle" font-size="16" fill="#1f2937">1</text>
<text x="124" y="83.76" text-anchor="middle" font-size="16" fill="#1f2937">2</text>
<text x="160" y="83.76" text-anchor="middle" font-size="16" fill="#1f2937">3</text>
<text x="88" y="115.76" text-anchor="middle" font-size="16" fill="#1f2937">4</text>
<text x="124" y="115.76" text-anchor="middle" font-size="16" fill="#1f2937">5</text>
<text x="160" y="115.76" text-anchor="middle" font-size="16" fill="#1f2937">6</text>
<rect x="382" y="48" width="32" height="28" rx="5" fill="#dbeafe"/>
<rect x="382" y="80" width="32" height="28" rx="5" fill="#dbeafe"/>
<rect x="382" y="112" width="32" height="28" rx="5" fill="#dbeafe"/>
<path d="M385 42 H378 V146 H385" fill="none" stroke="#1f2937" stroke-width="2"/>
<path d="M447 42 H454 V146 H447" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="398" y="67.76" text-anchor="middle" font-size="16" fill="#1f2937">1</text>
<text x="434" y="67.76" text-anchor="middle" font-size="16" fill="#1f2937">4</text>
<text x="398" y="99.76" text-anchor="middle" font-size="16" fill="#1f2937">2</text>
<text x="434" y="99.76" text-anchor="middle" font-size="16" fill="#1f2937">5</text>
<text x="398" y="131.76" text-anchor="middle" font-size="16" fill="#1f2937">3</text>
<text x="434" y="131.76" text-anchor="middle" font-size="16" fill="#1f2937">6</text>
<text x="52" y="100.0" text-anchor="end" font-size="18" font-weight="700">A =</text>
<text x="362" y="100.0" text-anchor="end" font-size="18" font-weight="700">A′ =</text>
<defs><marker id="ah-tr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#1a3a6b"/></marker></defs>
<line x1="194" y1="94" x2="300" y2="94" stroke="#1a3a6b" stroke-width="2" marker-end="url(#ah-tr)"/>
<text x="247.0" y="84" text-anchor="middle" font-size="12">row 1 → column 1</text>
<text x="124.0" y="150" text-anchor="middle" font-size="12" fill="#6b7280">order 2 × 3</text>
<text x="416.0" y="166" text-anchor="middle" font-size="12" fill="#6b7280">order 3 × 2</text>
<line x1="20" y1="184" x2="540" y2="184" stroke="#e5e7eb"/>
<rect x="134" y="224" width="32" height="26" rx="5" fill="#dbeafe"/>
<rect x="98" y="254" width="32" height="26" rx="5" fill="#dbeafe"/>
<rect x="170" y="224" width="32" height="26" rx="5" fill="#dcfce7"/>
<rect x="98" y="284" width="32" height="26" rx="5" fill="#dcfce7"/>
<rect x="170" y="254" width="32" height="26" rx="5" fill="#fef3c7"/>
<rect x="134" y="284" width="32" height="26" rx="5" fill="#fef3c7"/>
<rect x="98" y="224" width="32" height="26" rx="5" fill="#e5e7eb"/>
<rect x="134" y="254" width="32" height="26" rx="5" fill="#e5e7eb"/>
<rect x="170" y="284" width="32" height="26" rx="5" fill="#e5e7eb"/>
<path d="M101 218 H94 V316 H101" fill="none" stroke="#1f2937" stroke-width="2"/>
<path d="M199 218 H206 V316 H199" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="114" y="242.4" text-anchor="middle" font-size="15" fill="#1f2937">2</text>
<text x="150" y="242.4" text-anchor="middle" font-size="15" fill="#1f2937">7</text>
<text x="186" y="242.4" text-anchor="middle" font-size="15" fill="#1f2937">−3</text>
<text x="114" y="272.4" text-anchor="middle" font-size="15" fill="#1f2937">7</text>
<text x="150" y="272.4" text-anchor="middle" font-size="15" fill="#1f2937">0</text>
<text x="186" y="272.4" text-anchor="middle" font-size="15" fill="#1f2937">4</text>
<text x="114" y="302.4" text-anchor="middle" font-size="15" fill="#1f2937">−3</text>
<text x="150" y="302.4" text-anchor="middle" font-size="15" fill="#1f2937">4</text>
<text x="186" y="302.4" text-anchor="middle" font-size="15" fill="#1f2937">5</text>
<rect x="398" y="224" width="32" height="26" rx="5" fill="#dbeafe"/>
<rect x="362" y="254" width="32" height="26" rx="5" fill="#dbeafe"/>
<rect x="434" y="224" width="32" height="26" rx="5" fill="#dcfce7"/>
<rect x="362" y="284" width="32" height="26" rx="5" fill="#dcfce7"/>
<rect x="434" y="254" width="32" height="26" rx="5" fill="#fef3c7"/>
<rect x="398" y="284" width="32" height="26" rx="5" fill="#fef3c7"/>
<rect x="362" y="224" width="32" height="26" rx="5" fill="#fecaca"/>
<rect x="398" y="254" width="32" height="26" rx="5" fill="#fecaca"/>
<rect x="434" y="284" width="32" height="26" rx="5" fill="#fecaca"/>
<path d="M365 218 H358 V316 H365" fill="none" stroke="#1f2937" stroke-width="2"/>
<path d="M463 218 H470 V316 H463" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="378" y="242.4" text-anchor="middle" font-size="15" fill="#1f2937">0</text>
<text x="414" y="242.4" text-anchor="middle" font-size="15" fill="#1f2937">6</text>
<text x="450" y="242.4" text-anchor="middle" font-size="15" fill="#1f2937">−1</text>
<text x="378" y="272.4" text-anchor="middle" font-size="15" fill="#1f2937">−6</text>
<text x="414" y="272.4" text-anchor="middle" font-size="15" fill="#1f2937">0</text>
<text x="450" y="272.4" text-anchor="middle" font-size="15" fill="#1f2937">2</text>
<text x="378" y="302.4" text-anchor="middle" font-size="15" fill="#1f2937">1</text>
<text x="414" y="302.4" text-anchor="middle" font-size="15" fill="#1f2937">−2</text>
<text x="450" y="302.4" text-anchor="middle" font-size="15" fill="#1f2937">0</text>
<text x="150.0" y="206" text-anchor="middle" font-size="13" font-weight="700" fill="#1a3a6b">Symmetric: A′ = A (aᵢⱼ = aⱼᵢ)</text>
<text x="414.0" y="206" text-anchor="middle" font-size="13" font-weight="700" fill="#1a3a6b">Skew-symmetric: A′ = −A (aᵢⱼ = −aⱼᵢ)</text>
<text x="150.0" y="334" text-anchor="middle" font-size="12" fill="#6b7280">mirror entries are equal</text>
<text x="414.0" y="334" text-anchor="middle" font-size="12" fill="#6b7280">mirror entries opposite; diagonal all 0</text>
</g>
</svg>
"""),
],
"formulas": [
("Order", "m rows × n columns → mn elements; A = [aᵢⱼ]ₘₓₙ", "8 elements: 1 × 8, 8 × 1, 2 × 4, 4 × 2"),
("Equality", "same order and aᵢⱼ = bᵢⱼ for all i, j", "[x + y ; x − y] = [7 ; 1] ⇒ x = 4, y = 3"),
("Addition / scalar multiple", "A + B = [aᵢⱼ + bᵢⱼ] (same order); kA = [k aᵢⱼ]", "3[2  −1] = [6  −3]"),
("Product condition", "(m × n)(n × p) = m × p", "(2 × 3)(3 × 2) = 2 × 2"),
("Product element", "cᵢₖ = Σⱼ aᵢⱼ bⱼₖ (row i of A · column k of B)", "c₁₁ = 1·2 + 2·0 + 3·1 = 5"),
("Product properties", "(AB)C = A(BC); A(B + C) = AB + AC; AI = IA = A; AB ≠ BA in general", "[1 2 ; 0 1][1 0 ; 3 1] ≠ [1 0 ; 3 1][1 2 ; 0 1]"),
("Transpose", "(A′)′ = A; (kA)′ = kA′; (A + B)′ = A′ + B′; (AB)′ = B′A′", "[1  2  3]′ = [1 ; 2 ; 3]"),
("Symmetric / skew-symmetric", "A′ = A / A′ = −A (skew ⇒ aᵢᵢ = 0)", "[2  7 ; 7  0] / [0  6 ; −6  0]"),
("Decomposition", "A = ½(A + A′) + ½(A − A′)", "symmetric part + skew-symmetric part"),
("Inverse", "AB = BA = I ⇒ B = A⁻¹ (unique, square only)", "[2 3 ; 1 2]⁻¹ = [2 −3 ; −1 2]"),
("Inverse of a product", "(AB)⁻¹ = B⁻¹A⁻¹", "order reverses, like (AB)′ = B′A′"),
("Square of a sum", "(A + B)² = A² + AB + BA + B²", "= A² + 2AB + B² only if AB = BA"),
],
"worked": [
("If a matrix has 18 elements, what are its possible orders? (1 mark)", """
<p>The order m × n must satisfy mn = 18, with m and n natural numbers.</p>
<p class="ans">1 × 18, 18 × 1, 2 × 9, 9 × 2, 3 × 6, 6 × 3 — <b>six</b> possible orders.</p>
"""),
("If A is a square matrix such that A² = A, then (I + A)³ − 7A equals: (a) A (b) I − A (c) I (d) 3A (1 mark)", """
<ol>
<li>I and A commute (IA = AI = A), so the binomial expansion is valid: (I + A)³ = I + 3A + 3A² + A³.</li>
<li>A² = A and A³ = A²·A = A·A = A, so (I + A)³ = I + 3A + 3A + A = I + 7A.</li>
</ol>
<p class="ans">(I + A)³ − 7A = <b>I</b> — option (c).</p>
"""),
("Construct a 3 × 2 matrix whose elements are given by aᵢⱼ = ½|i − 3j|. (2 marks)", """
<ol>
<li>Row 1 (i = 1): a₁₁ = ½|1 − 3| = 1; a₁₂ = ½|1 − 6| = 5/2.</li>
<li>Row 2 (i = 2): a₂₁ = ½|2 − 3| = 1/2; a₂₂ = ½|2 − 6| = 2.</li>
<li>Row 3 (i = 3): a₃₁ = ½|3 − 3| = 0; a₃₂ = ½|3 − 6| = 3/2.</li>
</ol>
<p class="ans"><b>A = [1  5/2 ; 1/2  2 ; 0  3/2]</b></p>
"""),
("Find x, y, z and w if [x + y  2x + z ; x − y  2z + w] = [4  7 ; 0  10]. (2 marks)", """
<ol>
<li>Equal matrices have equal corresponding elements: x + y = 4, x − y = 0, 2x + z = 7, 2z + w = 10.</li>
<li>From the first two: 2x = 4 ⇒ x = 2, y = 2.</li>
<li>Then z = 7 − 2x = 3, and w = 10 − 2z = 4.</li>
</ol>
<p class="ans"><b>x = 2, y = 2, z = 3, w = 4</b></p>
"""),
("Show that A = [0  −1 ; 0  2] and B = [3  5 ; 0  0] satisfy AB = O although neither is the zero matrix. Is BA = O? (2 marks)", """
<ol>
<li>AB = [0·3 + (−1)·0   0·5 + (−1)·0 ; 0·3 + 2·0   0·5 + 2·0] = [0  0 ; 0  0] = O.</li>
<li>BA = [3·0 + 5·0   3·(−1) + 5·2 ; 0  0] = [0  7 ; 0  0] ≠ O.</li>
</ol>
<p class="ans">AB = O with A ≠ O and B ≠ O, so a zero product does not force a zero factor; and since BA ≠ AB, the example also shows multiplication is <b>not commutative</b>.</p>
"""),
("If A = [3  1 ; −1  2], show that A² − 5A + 7I = O. Hence find A⁻¹. (3 marks)", """
<ol>
<li>A² = [3·3 + 1·(−1)   3·1 + 1·2 ; (−1)·3 + 2·(−1)   (−1)·1 + 2·2] = [8  5 ; −5  3].</li>
<li>5A = [15  5 ; −5  10] and 7I = [7  0 ; 0  7].</li>
<li>A² − 5A + 7I = [8 − 15 + 7   5 − 5 + 0 ; −5 + 5 + 0   3 − 10 + 7] = [0  0 ; 0  0] = O. ✔</li>
<li>Rearranging: A² − 5A = −7I ⇒ A(A − 5I) = −7I ⇒ A · (1/7)(5I − A) = I. Similarly (1/7)(5I − A) · A = I.</li>
<li>5I − A = [5 − 3  0 − 1 ; 0 + 1  5 − 2] = [2  −1 ; 1  3].</li>
</ol>
<p class="ans"><b>A⁻¹ = (1/7)[2  −1 ; 1  3]</b>. Check: A · [2  −1 ; 1  3] = [7  0 ; 0  7] = 7I. ✔</p>
"""),
("Express A = [1  2  4 ; 6  8  1 ; 3  5  7] as the sum of a symmetric and a skew-symmetric matrix. (3 marks)", """
<ol>
<li>A′ = [1  6  3 ; 2  8  5 ; 4  1  7].</li>
<li>P = ½(A + A′) = ½[2  8  7 ; 8  16  6 ; 7  6  14] = [1  4  7/2 ; 4  8  3 ; 7/2  3  7]. P′ = P, so P is symmetric.</li>
<li>Q = ½(A − A′) = ½[0  −4  1 ; 4  0  −4 ; −1  4  0] = [0  −2  1/2 ; 2  0  −2 ; −1/2  2  0]. Q′ = −Q (zeros on the diagonal, mirror entries opposite), so Q is skew-symmetric.</li>
<li>Check: P + Q = [1  2  4 ; 6  8  1 ; 3  5  7] = A.</li>
</ol>
<p class="ans"><b>A = [1  4  7/2 ; 4  8  3 ; 7/2  3  7] + [0  −2  1/2 ; 2  0  −2 ; −1/2  2  0]</b> (symmetric + skew-symmetric).</p>
"""),
("A trust invests ₹50,000 in two bonds paying 6% and 8% simple interest a year. Using matrix multiplication, find how much is invested in each bond if the total annual interest is (i) ₹3,600 (ii) ₹3,200. (5 marks)", """
<ol>
<li>Let ₹x be invested in the 6% bond; then ₹(50,000 − x) is in the 8% bond. Write the investments as a row matrix and the rates as a column matrix.</li>
<li>Annual interest = [x   50000 − x] [0.06 ; 0.08] = [0.06x + 0.08(50000 − x)] = [4000 − 0.02x] — a 1 × 1 matrix.</li>
<li><b>(i)</b> 4000 − 0.02x = 3600 ⇒ 0.02x = 400 ⇒ x = 20,000. So ₹20,000 at 6% and ₹30,000 at 8%. Check: 1,200 + 2,400 = 3,600. ✔</li>
<li><b>(ii)</b> 4000 − 0.02x = 3200 ⇒ 0.02x = 800 ⇒ x = 40,000. So ₹40,000 at 6% and ₹10,000 at 8%. Check: 2,400 + 800 = 3,200. ✔</li>
</ol>
<p class="ans"><b>(i) ₹20,000 at 6%, ₹30,000 at 8%; (ii) ₹40,000 at 6%, ₹10,000 at 8%.</b> The product of a 1 × 2 and a 2 × 1 matrix is 1 × 1, a single number.</p>
"""),
],
"mistakes": [
("Assuming AB = BA", "“AB = [7 2 ; 3 1], so BA is the same.”", "Compute BA separately; matrix multiplication is not commutative."),
("Expanding (A + B)² like numbers", "(A + B)² = A² + 2AB + B²", "(A + B)² = A² + AB + BA + B²; it becomes 2AB only if AB = BA."),
("Transpose or inverse of a product in the wrong order", "(AB)′ = A′B′ and (AB)⁻¹ = A⁻¹B⁻¹", "(AB)′ = B′A′ and (AB)⁻¹ = B⁻¹A⁻¹ — the order reverses."),
("Cancelling from a zero product", "AB = O, so A = O or B = O; or AB = AC ⇒ B = C.", "Non-zero matrices can multiply to O; you cannot cancel a matrix."),
("Multiplying the wrong way round", "Multiplying row of A by row of B, or checking rows of A against rows of B.", "Row of A × column of B; need columns of A = rows of B; result is (rows of A) × (columns of B)."),
("Scalar multiple of only one row", "3[1  2 ; 4  5] = [3  6 ; 4  5]", "kA multiplies every element: [3  6 ; 12  15]."),
("Writing a constant without I", "A² − 5A + 7 = O", "The constant must be a matrix: A² − 5A + 7I = O."),
],
"revision": [
"A matrix of order m × n has m rows, n columns and mn elements; aᵢⱼ is in row i, column j.",
"Possible orders of a matrix with N elements: every factor pair m × n with mn = N.",
"Row matrix 1 × n; column matrix m × 1; square matrix m = n.",
"Identity ⊂ scalar ⊂ diagonal ⊂ square; the zero matrix O can be any order.",
"Equal matrices: same order and equal corresponding elements — equate to find unknowns.",
"Add or subtract only matrices of the same order; kA multiplies every element by k.",
"AB exists only if columns of A = rows of B; (m × n)(n × p) = m × p.",
"cᵢₖ = row i of A · column k of B (multiply in pairs, then add).",
"AB ≠ BA in general; AB = O is possible with A ≠ O, B ≠ O.",
"Associative and distributive laws hold; AI = IA = A.",
"Transpose: rows become columns; (A′)′ = A, (A + B)′ = A′ + B′, (kA)′ = kA′, (AB)′ = B′A′.",
"Symmetric: A′ = A. Skew-symmetric: A′ = −A, so all diagonal elements are 0.",
"A + A′ is symmetric, A − A′ is skew-symmetric; A = ½(A + A′) + ½(A − A′).",
"Inverse: AB = BA = I; only square matrices; the inverse is unique (B = BI = B(AC) = (BA)C = C).",
"(AB)⁻¹ = B⁻¹A⁻¹.",
"From A² − 5A + 7I = O: A⁻¹ = (1/7)(5I − A) — multiply through by A⁻¹.",
],
"practice": [
("chapters/matrices-12.html", "Matrices & Determinants quiz"),
("cbse-class-12-maths-mock-papers.html", "Class 12 Maths mock papers"),
("virtual-labs/mathematics/17-matrices-operations-studio.html", "Matrices Operations Studio virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
