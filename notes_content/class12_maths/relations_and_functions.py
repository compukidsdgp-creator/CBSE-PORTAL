"""Class 12 Mathematics — Chapter 1: Relations and Functions (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "relations-and-functions",
"class": "12", "subject": "Mathematics", "subject_slug": "maths", "number": 1,
"title": "Relations and Functions",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-08",
"unit": "Unit I · Relations and Functions",
"description": "CBSE Class 12 Maths Chapter 1 notes: empty, universal, reflexive, symmetric, transitive and equivalence relations, equivalence classes, and one-one, onto and bijective functions — with arrow diagrams, solved board questions and common mistakes.",
"glance": """
<p>This chapter builds on the relations and functions you met in Class 11 and asks two kinds of question. For a <b>relation</b> on a set: is it reflexive, symmetric, transitive — and therefore an <b>equivalence relation</b>? For a <b>function</b>: is it <b>one-one</b>, <b>onto</b>, both (bijective) or neither? Every answer is a short proof: check the definition for <i>all</i> elements, or give one counter-example to show it fails. Unit I (with Inverse Trigonometric Functions) carries 8 marks, and a 5-mark equivalence-relation or bijection proof is common.</p>
<ul>
  <li>Prove a relation is an equivalence relation, and write down an equivalence class.</li>
  <li>Show a relation is not reflexive / symmetric / transitive with a specific counter-example.</li>
  <li>Prove a function is one-one (f(x₁) = f(x₂) ⇒ x₁ = x₂) and onto (solve y = f(x) for x).</li>
  <li>Show a function is not one-one or not onto, e.g. f(x) = x² on R.</li>
  <li>Count relations, equivalence relations or one-one functions on small finite sets.</li>
</ul>
""",
"concepts": [
("Recap: relations and functions", """
<p>For two non-empty sets A and B, a <b>relation</b> R from A to B is any subset of the Cartesian product A × B. If (a, b) ∈ R we say “a is related to b” and write a R b. A relation from A to A is called a <b>relation on A</b> (or in A). Since A × B has mn elements when n(A) = m and n(B) = n, there are 2ᵐⁿ possible relations from A to B.</p>
<p>A <b>function</b> f : A → B is a special relation in which <b>every</b> element of A has <b>exactly one</b> image in B. A is the <b>domain</b>, B the <b>co-domain</b>, and the set of images actually reached, {f(x) : x ∈ A}, is the <b>range</b>. The range is always a subset of the co-domain — and whether it equals the co-domain is exactly the “onto” question later in the chapter.</p>
<p>The relations studied in this chapter compare elements of one set with each other: students in the same school, triangles in a plane, integers. The question each time is what kind of “link” the relation creates.</p>
"""),
("Empty, universal and trivial relations", """
<p>Two extreme relations on a set A are:</p>
<ul>
  <li><b>Empty (void) relation</b> — no element is related to any element: R = φ ⊂ A × A. Example: in a boys’ school, R = {(a, b) : a is a sister of b} is empty.</li>
  <li><b>Universal relation</b> — every element is related to every element: R = A × A. Example: on the students of a school, R = {(a, b) : the difference between the heights of a and b is less than 3 metres} relates everyone to everyone.</li>
</ul>
<p>Both are called <b>trivial relations</b>. When you are asked to “show the relation is empty”, prove that no pair can satisfy the condition; for “universal”, prove that every pair does.</p>
"""),
("Reflexive, symmetric and transitive relations", """
<p>A relation R on a set A is:</p>
<ul>
  <li><b>Reflexive</b> if (a, a) ∈ R for <b>every</b> a ∈ A — each element is related to itself.</li>
  <li><b>Symmetric</b> if (a₁, a₂) ∈ R ⇒ (a₂, a₁) ∈ R for all a₁, a₂ ∈ A — every link works both ways.</li>
  <li><b>Transitive</b> if (a₁, a₂) ∈ R and (a₂, a₃) ∈ R ⇒ (a₁, a₃) ∈ R for all a₁, a₂, a₃ ∈ A — links can be chained.</li>
</ul>
<p>To <b>prove</b> a property, argue for arbitrary elements. To <b>disprove</b> it, one numerical counter-example is enough — and it must be an actual pair from the set.</p>
<p><b>Standard examples.</b></p>
<ul>
  <li>On the set of lines in a plane, L₁ R L₂ if L₁ ⊥ L₂: <b>symmetric</b> (if L₁ ⊥ L₂ then L₂ ⊥ L₁), but <b>not reflexive</b> (no line is perpendicular to itself) and <b>not transitive</b> (L₁ ⊥ L₂ and L₂ ⊥ L₃ makes L₁ ∥ L₃, not perpendicular).</li>
  <li>On A = {1, 2, 3}, R = {(1, 1), (2, 2), (3, 3), (1, 2), (2, 3)}: <b>reflexive</b>, but <b>not symmetric</b> ((1, 2) ∈ R, (2, 1) ∉ R) and <b>not transitive</b> ((1, 2), (2, 3) ∈ R but (1, 3) ∉ R).</li>
  <li>On R (real numbers), R = {(a, b) : a ≤ b}: <b>reflexive</b> (a ≤ a) and <b>transitive</b> (a ≤ b, b ≤ c ⇒ a ≤ c), but <b>not symmetric</b> (1 ≤ 2 but 2 ≰ 1).</li>
  <li>On {1, 2, 3}, R = {(1, 2), (2, 1)}: symmetric, but not reflexive ((1, 1) ∉ R) and not transitive ((1, 2), (2, 1) ∈ R but (1, 1) ∉ R).</li>
</ul>
<p>A careful point on transitivity: if no two pairs can be chained, the condition is never tested, so the relation is transitive. For example R = {(1, 2)} on {1, 2, 3} is transitive.</p>
"""),
("Equivalence relations", """
<p>A relation that is <b>reflexive, symmetric and transitive</b> is an <b>equivalence relation</b>. A board proof checks all three, each with its own heading.</p>
<p><b>Example 1 — congruent triangles.</b> On the set of all triangles in a plane, T₁ R T₂ if T₁ is congruent to T₂. Every triangle is congruent to itself (reflexive); T₁ ≅ T₂ ⇒ T₂ ≅ T₁ (symmetric); T₁ ≅ T₂ and T₂ ≅ T₃ ⇒ T₁ ≅ T₃ (transitive). So R is an equivalence relation. “Is similar to” works the same way.</p>
<p><b>Example 2 — integers with even difference.</b> On Z, R = {(a, b) : 2 divides a − b}.</p>
<ol>
  <li><b>Reflexive:</b> a − a = 0 = 2 × 0, so 2 | (a − a) and (a, a) ∈ R for every a ∈ Z.</li>
  <li><b>Symmetric:</b> if 2 | (a − b), write a − b = 2k. Then b − a = 2(−k), so 2 | (b − a) and (b, a) ∈ R.</li>
  <li><b>Transitive:</b> if a − b = 2k and b − c = 2m, adding gives a − c = 2(k + m), so (a, c) ∈ R.</li>
</ol>
<p class="eq">a − c = (a − b) + (b − c) — the key step in every “divisible by n” transitivity proof</p>
<p>The same three steps prove that “n divides a − b” (a ≡ b mod n) is an equivalence relation for any natural n, and that {(a, b) : |a − b| is even} or “is a multiple of 4” on a finite set of integers is one too.</p>
"""),
("Equivalence classes", """
<p>An equivalence relation sorts the set into groups of mutually related elements. For a ∈ A, the <b>equivalence class</b> of a is</p>
<p class="eq">[a] = {x ∈ A : (x, a) ∈ R}</p>
<p>In Example 2 above, every even integer is related to 0 and every odd integer to 1, and no even integer is related to an odd one. So Z splits into exactly two classes: [0] = E (the even integers) and [1] = O (the odd integers). Note [0] = [2] = [−4] — a class can be named by any of its members.</p>
<p>The classes always have three properties (Fig. 2): each one is non-empty; any two classes are either <b>identical or disjoint</b>; and together they make up the whole set. Such a family of subsets is called a <b>partition</b> of A, and the subsets are its equivalence classes.</p>
<ul>
  <li>On A = {1, 2, 3, 4, 5, 6, 7} with R = {(a, b) : |a − b| is even}: [1] = {1, 3, 5, 7} and [2] = {2, 4, 6}. All elements of {1, 3, 5, 7} are related to each other, all elements of {2, 4, 6} are related to each other, and no element of one set is related to any element of the other.</li>
  <li>On Z with 3 | (a − b): three classes [0] = {…, −3, 0, 3, 6, …}, [1] = {…, −2, 1, 4, 7, …}, [2] = {…, −1, 2, 5, 8, …}.</li>
</ul>
<p>Conversely, any partition of a set defines an equivalence relation: “a R b if a and b lie in the same part”.</p>
"""),
("One-one (injective) functions", """
<p>A function f : X → Y is <b>one-one</b> (injective) if different elements of X always have different images:</p>
<p class="eq">f(x₁) = f(x₂) ⇒ x₁ = x₂ for all x₁, x₂ ∈ X</p>
<p>Otherwise f is <b>many-one</b> — at least two elements share an image. In an arrow diagram (Fig. 1), a one-one function has no two arrows landing on the same point.</p>
<ul>
  <li><b>To prove one-one:</b> start from f(x₁) = f(x₂) and simplify to x₁ = x₂. For f(x) = 2x on N: 2x₁ = 2x₂ ⇒ x₁ = x₂.</li>
  <li><b>To disprove:</b> give two different inputs with the same output. For f(x) = x² on R: f(−1) = f(1) = 1, so f is not one-one.</li>
</ul>
<p>On a graph, f is one-one when every horizontal line meets the graph <b>at most once</b> (Fig. 3). The same rule f(x) = x² is one-one on N (no negative inputs), so the domain matters as much as the formula.</p>
"""),
("Onto (surjective) functions", """
<p>A function f : X → Y is <b>onto</b> (surjective) if every element of the co-domain is the image of some element of the domain — equivalently, <b>range = co-domain</b>:</p>
<p class="eq">for every y ∈ Y there exists x ∈ X with f(x) = y</p>
<ul>
  <li><b>To prove onto:</b> take an arbitrary y in the co-domain, solve y = f(x) for x, and check that this x lies in the domain. For f(x) = 3 − 4x on R: x = (3 − y)/4 is a real number and f(x) = y.</li>
  <li><b>To disprove:</b> name one element of the co-domain with no pre-image. For f(x) = 2x on N, 1 is not the image of any natural number (x = ½ ∉ N), so f is not onto. For f(x) = x² on R, −1 has no pre-image.</li>
</ul>
<p>So f : N → N, f(x) = 2x is one-one but not onto, while f : N → N with f(1) = f(2) = 1 and f(x) = x − 1 for x > 2 is onto but not one-one (both 1 and 2 go to 1, yet every natural number is reached).</p>
"""),
("Bijective functions and finite sets", """
<p>A function that is <b>both one-one and onto</b> is <b>bijective</b> (a one-one correspondence). Every element of the co-domain is hit by exactly one arrow. Examples: f(x) = 3 − 4x on R; the identity function on any set; and f : A × B → B × A, f(a, b) = (b, a).</p>
<p>The four possibilities are shown in Fig. 1. Some familiar functions on R that are <b>neither</b> one-one nor onto: the modulus function f(x) = |x| (f(−1) = f(1), and −1 is never reached), the greatest integer function f(x) = [x] (f(1.2) = f(1.9) = 1, and 0.7 is never reached), and the signum function (its range is only {−1, 0, 1}).</p>
<p><b>Finite sets.</b> If X and Y are finite with the same number of elements, then f : X → Y is one-one <b>if and only if</b> it is onto. For example, any one-one function from {1, 2, 3} to itself is automatically onto. This fails for infinite sets: f(x) = 2x on N is one-one but not onto.</p>
<p><b>Useful counts</b> (n(A) = m, n(B) = n): relations from A to B: 2ᵐⁿ; functions from A to B: nᵐ; one-one functions (m ≤ n): ⁿPₘ = n!/(n − m)!; bijections from A to itself: m!.</p>
"""),
],
"diagrams": [
("types-of-functions", "Arrow diagrams for the four types of function. One-one: no two arrows meet. Onto: every element of Y receives an arrow.", """
<svg viewBox="0 0 560 520" role="img" aria-labelledby="t-tf" xmlns="http://www.w3.org/2000/svg">
<title id="t-tf">Arrow diagrams: one-one not onto, onto not one-one, bijective, neither</title>
<defs><marker id="ah-tf" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#1a3a6b"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<!-- panel A: one-one, not onto -->
<g transform="translate(0,0)">
<text x="140" y="24" text-anchor="middle" font-size="14" font-weight="700">(a) One-one, not onto</text>
<ellipse cx="80" cy="130" rx="38" ry="78" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>
<ellipse cx="200" cy="130" rx="38" ry="78" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
<g font-size="14" text-anchor="middle"><text x="80" y="228" font-weight="700">X</text><text x="200" y="228" font-weight="700">Y</text></g>
<g fill="#1a3a6b"><circle cx="80" cy="85" r="4"/><circle cx="80" cy="130" r="4"/><circle cx="80" cy="175" r="4"/></g>
<g fill="#92400e"><circle cx="200" cy="76" r="4"/><circle cx="200" cy="112" r="4"/><circle cx="200" cy="148" r="4"/><circle cx="200" cy="184" r="4"/></g>
<g font-size="13"><text x="62" y="90" text-anchor="end">1</text><text x="62" y="135" text-anchor="end">2</text><text x="62" y="180" text-anchor="end">3</text>
<text x="212" y="81">a</text><text x="212" y="117">b</text><text x="212" y="153">c</text><text x="212" y="189">d</text></g>
<g stroke="#1a3a6b" stroke-width="1.6" marker-end="url(#ah-tf)"><line x1="85" y1="84" x2="193" y2="77"/><line x1="85" y1="129" x2="193" y2="113"/><line x1="85" y1="174" x2="193" y2="149"/></g>
<text x="140" y="250" text-anchor="middle" font-size="11" fill="#b91c1c">d receives no arrow</text>
</g>
<!-- panel B: onto, not one-one -->
<g transform="translate(280,0)">
<text x="140" y="24" text-anchor="middle" font-size="14" font-weight="700">(b) Onto, not one-one</text>
<ellipse cx="80" cy="130" rx="38" ry="78" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>
<ellipse cx="200" cy="130" rx="38" ry="78" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
<g font-size="14" text-anchor="middle"><text x="80" y="228" font-weight="700">X</text><text x="200" y="228" font-weight="700">Y</text></g>
<g fill="#1a3a6b"><circle cx="80" cy="85" r="4"/><circle cx="80" cy="130" r="4"/><circle cx="80" cy="175" r="4"/></g>
<g fill="#92400e"><circle cx="200" cy="100" r="4"/><circle cx="200" cy="160" r="4"/></g>
<g font-size="13"><text x="62" y="90" text-anchor="end">1</text><text x="62" y="135" text-anchor="end">2</text><text x="62" y="180" text-anchor="end">3</text>
<text x="212" y="105">a</text><text x="212" y="165">b</text></g>
<g stroke="#1a3a6b" stroke-width="1.6" marker-end="url(#ah-tf)"><line x1="85" y1="86" x2="193" y2="99"/><line x1="85" y1="129" x2="193" y2="102"/><line x1="85" y1="174" x2="193" y2="161"/></g>
<text x="140" y="250" text-anchor="middle" font-size="11" fill="#b91c1c">1 and 2 share the image a</text>
</g>
<!-- panel C: bijective -->
<g transform="translate(0,262)">
<text x="140" y="24" text-anchor="middle" font-size="14" font-weight="700">(c) One-one and onto (bijective)</text>
<ellipse cx="80" cy="130" rx="38" ry="78" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>
<ellipse cx="200" cy="130" rx="38" ry="78" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
<g font-size="14" text-anchor="middle"><text x="80" y="228" font-weight="700">X</text><text x="200" y="228" font-weight="700">Y</text></g>
<g fill="#1a3a6b"><circle cx="80" cy="85" r="4"/><circle cx="80" cy="130" r="4"/><circle cx="80" cy="175" r="4"/></g>
<g fill="#92400e"><circle cx="200" cy="85" r="4"/><circle cx="200" cy="130" r="4"/><circle cx="200" cy="175" r="4"/></g>
<g font-size="13"><text x="62" y="90" text-anchor="end">1</text><text x="62" y="135" text-anchor="end">2</text><text x="62" y="180" text-anchor="end">3</text>
<text x="212" y="90">a</text><text x="212" y="135">b</text><text x="212" y="180">c</text></g>
<g stroke="#1a3a6b" stroke-width="1.6" marker-end="url(#ah-tf)"><line x1="85" y1="85" x2="193" y2="128"/><line x1="85" y1="130" x2="193" y2="174"/><line x1="85" y1="175" x2="193" y2="88"/></g>
</g>
<!-- panel D: neither -->
<g transform="translate(280,262)">
<text x="140" y="24" text-anchor="middle" font-size="14" font-weight="700">(d) Neither one-one nor onto</text>
<ellipse cx="80" cy="130" rx="38" ry="78" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2"/>
<ellipse cx="200" cy="130" rx="38" ry="78" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>
<g font-size="14" text-anchor="middle"><text x="80" y="228" font-weight="700">X</text><text x="200" y="228" font-weight="700">Y</text></g>
<g fill="#1a3a6b"><circle cx="80" cy="85" r="4"/><circle cx="80" cy="130" r="4"/><circle cx="80" cy="175" r="4"/></g>
<g fill="#92400e"><circle cx="200" cy="85" r="4"/><circle cx="200" cy="130" r="4"/><circle cx="200" cy="175" r="4"/></g>
<g font-size="13"><text x="62" y="90" text-anchor="end">1</text><text x="62" y="135" text-anchor="end">2</text><text x="62" y="180" text-anchor="end">3</text>
<text x="212" y="90">a</text><text x="212" y="135">b</text><text x="212" y="180">c</text></g>
<g stroke="#1a3a6b" stroke-width="1.6" marker-end="url(#ah-tf)"><line x1="85" y1="85" x2="193" y2="85"/><line x1="85" y1="129" x2="193" y2="87"/><line x1="85" y1="175" x2="193" y2="132"/></g>
<text x="140" y="250" text-anchor="middle" font-size="11" fill="#b91c1c">1, 2 share a; c receives no arrow</text>
</g>
</g>
</svg>
"""),
("equivalence-classes", "An equivalence relation partitions a set into disjoint classes. Left: |a − b| even on {1, …, 7}. Right: 3 divides a − b on Z.", """
<svg viewBox="0 0 560 320" role="img" aria-labelledby="t-ec" xmlns="http://www.w3.org/2000/svg">
<title id="t-ec">Equivalence classes as a partition of a set</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<!-- left -->
<text x="135" y="24" text-anchor="middle" font-size="14" font-weight="700">A = {1, 2, …, 7}, |a − b| even</text>
<rect x="20" y="40" width="230" height="190" rx="16" fill="#f8fafc" stroke="#3a4a63" stroke-width="2"/>
<path d="M20 135 Q80 120 135 135 T250 135 L250 214 Q250 230 234 230 L36 230 Q20 230 20 214 Z" fill="#fef3c7"/>
<path d="M20 56 Q20 40 36 40 L234 40 Q250 40 250 56 L250 135 Q190 150 135 135 T20 135 Z" fill="#dbeafe"/>
<path d="M20 135 Q80 120 135 135 T250 135" fill="none" stroke="#3a4a63" stroke-width="2" stroke-dasharray="6 4"/>
<rect x="20" y="40" width="230" height="190" rx="16" fill="none" stroke="#3a4a63" stroke-width="2"/>
<g font-size="20" font-weight="700" text-anchor="middle" fill="#1a3a6b"><text x="60" y="95">1</text><text x="110" y="80">3</text><text x="160" y="100">5</text><text x="210" y="82">7</text></g>
<g font-size="20" font-weight="700" text-anchor="middle" fill="#92400e"><text x="75" y="190">2</text><text x="135" y="200">4</text><text x="195" y="185">6</text></g>
<text x="135" y="256" text-anchor="middle" font-size="13"><tspan font-weight="700" fill="#1d4ed8">[1] = {1, 3, 5, 7}</tspan>   <tspan font-weight="700" fill="#b45309">[2] = {2, 4, 6}</tspan></text>
<!-- right -->
<text x="420" y="24" text-anchor="middle" font-size="14" font-weight="700">Z, 3 divides a − b</text>
<rect x="300" y="40" width="240" height="190" rx="16" fill="#f8fafc"/>
<path d="M316 40 L524 40 Q540 40 540 56 L540 103 L300 103 L300 56 Q300 40 316 40 Z" fill="#dbeafe"/>
<rect x="300" y="103" width="240" height="63" fill="#dcfce7"/>
<path d="M300 166 L540 166 L540 214 Q540 230 524 230 L316 230 Q300 230 300 214 Z" fill="#fef3c7"/>
<g stroke="#3a4a63" stroke-width="2" stroke-dasharray="6 4"><line x1="300" y1="103" x2="540" y2="103"/><line x1="300" y1="166" x2="540" y2="166"/></g>
<rect x="300" y="40" width="240" height="190" rx="16" fill="none" stroke="#3a4a63" stroke-width="2"/>
<g font-size="14" text-anchor="middle">
<text x="420" y="66" font-weight="700" fill="#1d4ed8">[0]</text><text x="420" y="88">…, −3, 0, 3, 6, …</text>
<text x="420" y="129" font-weight="700" fill="#15803d">[1]</text><text x="420" y="151">…, −2, 1, 4, 7, …</text>
<text x="420" y="192" font-weight="700" fill="#b45309">[2]</text><text x="420" y="214">…, −1, 2, 5, 8, …</text>
</g>
<text x="280" y="290" text-anchor="middle" font-size="13">Classes are non-empty, any two are identical or disjoint,</text>
<text x="280" y="308" text-anchor="middle" font-size="13">and together they cover the whole set (a partition).</text>
</g>
</svg>
"""),
("horizontal-line-test", "Horizontal line test on R → R. Left: y = x² is not one-one (y = 4 meets the graph at x = −2 and x = 2). Right: y = x³ is one-one (every horizontal line meets it once).", """
<svg viewBox="0 0 540 300" role="img" aria-labelledby="t-hlt" xmlns="http://www.w3.org/2000/svg">
<title id="t-hlt">Graphs of y = x squared and y = x cubed with a horizontal line</title>
<defs><marker id="ax-hlt" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<!-- left panel: y = x^2, origin (135,250) -->
<g stroke="#374151" stroke-width="1.4"><line x1="30" y1="250" x2="245" y2="250" marker-end="url(#ax-hlt)"/><line x1="135" y1="275" x2="135" y2="45" marker-end="url(#ax-hlt)"/></g>
<path d="M41.4 60.7 L47.6 85.1 L53.9 107.8 L60.1 128.9 L66.4 148.2 L72.6 165.9 L78.8 181.9 L85.1 196.2 L91.3 208.8 L97.6 219.7 L103.8 229.0 L110.0 236.5 L116.3 242.4 L122.5 246.6 L128.8 249.2 L135.0 250.0 L141.2 249.2 L147.5 246.6 L153.7 242.4 L160.0 236.5 L166.2 229.0 L172.4 219.7 L178.7 208.8 L184.9 196.2 L191.2 181.9 L197.4 165.9 L203.6 148.2 L209.9 128.9 L216.1 107.8 L222.4 85.1 L228.6 60.7" fill="none" stroke="#1d4ed8" stroke-width="2.6"/>
<line x1="30" y1="138" x2="240" y2="138" stroke="#b91c1c" stroke-width="1.8" stroke-dasharray="6 4"/>
<g stroke="#9ca3af" stroke-dasharray="3 3"><line x1="63" y1="138" x2="63" y2="250"/><line x1="207" y1="138" x2="207" y2="250"/></g>
<g fill="#b91c1c"><circle cx="63" cy="138" r="4.5"/><circle cx="207" cy="138" r="4.5"/></g>
<g font-size="12"><text x="63" y="266" text-anchor="middle">−2</text><text x="207" y="266" text-anchor="middle">2</text><text x="129" y="131" text-anchor="end">4</text>
<text x="248" y="254">x</text><text x="141" y="50">y</text></g>
<text x="232" y="56" font-size="13" font-weight="700" fill="#1d4ed8">y = x²</text>
<text x="135" y="294" text-anchor="middle" font-size="13" font-weight="700">meets twice ⇒ not one-one</text>
<!-- right panel: y = x^3, origin (395,160) -->
<g stroke="#374151" stroke-width="1.4"><line x1="290" y1="160" x2="510" y2="160" marker-end="url(#ax-hlt)"/><line x1="395" y1="270" x2="395" y2="45" marker-end="url(#ax-hlt)"/></g>
<path d="M300.0 242.3 L306.3 226.9 L312.7 213.6 L319.0 202.1 L325.3 192.5 L331.7 184.4 L338.0 177.8 L344.3 172.5 L350.7 168.4 L357.0 165.3 L363.3 163.0 L369.7 161.6 L376.0 160.7 L382.3 160.2 L388.7 160.0 L395.0 160.0 L401.3 160.0 L407.7 159.8 L414.0 159.3 L420.3 158.4 L426.7 157.0 L433.0 154.7 L439.3 151.6 L445.7 147.5 L452.0 142.2 L458.3 135.6 L464.7 127.5 L471.0 117.9 L477.3 106.4 L483.7 93.1 L490.0 77.7" fill="none" stroke="#15803d" stroke-width="2.6"/>
<line x1="295" y1="124" x2="505" y2="124" stroke="#b91c1c" stroke-width="1.8" stroke-dasharray="6 4"/>
<circle cx="467.1" cy="124" r="4.5" fill="#b91c1c"/>
<g font-size="12"><text x="513" y="164">x</text><text x="401" y="50">y</text></g>
<text x="440" y="70" font-size="13" font-weight="700" fill="#15803d">y = x³</text>
<text x="400" y="294" text-anchor="middle" font-size="13" font-weight="700">meets once ⇒ one-one</text>
</g>
</svg>
"""),
],
"formulas": [
("Relation from A to B", "any subset of A × B; 2ᵐⁿ relations if n(A) = m, n(B) = n", "A = {1, 2}, B = {x}: 2² = 4 relations"),
("Empty / universal relation", "R = φ / R = A × A (both trivial)", "“is a sister of” in a boys’ school is empty"),
("Reflexive", "(a, a) ∈ R for every a ∈ A", "a ≤ a on R"),
("Symmetric", "(a, b) ∈ R ⇒ (b, a) ∈ R", "L₁ ⊥ L₂ ⇒ L₂ ⊥ L₁"),
("Transitive", "(a, b), (b, c) ∈ R ⇒ (a, c) ∈ R", "a ≤ b, b ≤ c ⇒ a ≤ c"),
("Equivalence relation", "reflexive + symmetric + transitive", "2 | (a − b) on Z; congruence of triangles"),
("Equivalence class", "[a] = {x ∈ A : (x, a) ∈ R}; classes partition A", "2 | (a − b) on Z: [0] = evens, [1] = odds"),
("One-one (injective)", "f(x₁) = f(x₂) ⇒ x₁ = x₂", "f(x) = 2x on N"),
("Onto (surjective)", "range = co-domain: every y has some x with f(x) = y", "f(x) = 3 − 4x on R: x = (3 − y)/4"),
("Bijective", "one-one and onto", "f(x) = 3 − 4x on R"),
("Finite sets, n(X) = n(Y)", "f : X → Y one-one ⇔ onto", "one-one f : {1, 2, 3} → {1, 2, 3} is onto"),
("Counting (n(A) = m, n(B) = n)", "functions nᵐ; one-one ⁿPₘ (m ≤ n); bijections A → A: m!", "{1, 2, 3} → {a, b, c, d}: 64 functions, 24 one-one"),
],
"worked": [
("Give an example of a relation on A = {1, 2, 3} which is symmetric but neither reflexive nor transitive. (1 mark)", """
<p class="ans">R = {(1, 2), (2, 1)}. It is <b>symmetric</b>; <b>not reflexive</b> since (1, 1) ∉ R; <b>not transitive</b> since (1, 2), (2, 1) ∈ R but (1, 1) ∉ R.</p>
"""),
("Find the number of equivalence relations on A = {1, 2, 3} containing (1, 2) and (2, 1). (1 mark)", """
<ol>
<li>Any equivalence relation contains (1, 1), (2, 2), (3, 3). With (1, 2), (2, 1) added, R₁ = {(1, 1), (2, 2), (3, 3), (1, 2), (2, 1)} is already an equivalence relation.</li>
<li>Adding any pair with 3, e.g. (2, 3), forces (3, 2), (1, 3), (3, 1) by symmetry and transitivity, giving the universal relation A × A.</li>
</ol>
<p class="ans"><b>2</b> equivalence relations.</p>
"""),
("Show that f : R → R, f(x) = x² is neither one-one nor onto. (2 marks)", """
<ol>
<li><b>Not one-one:</b> f(−1) = 1 = f(1), but −1 ≠ 1.</li>
<li><b>Not onto:</b> −1 is in the co-domain R, but x² = −1 has no real solution, so −1 has no pre-image. (The range is [0, ∞) ≠ R.)</li>
</ol>
"""),
("Check whether the relation R on R defined by R = {(a, b) : a ≤ b²} is reflexive, symmetric or transitive. (3 marks)", """
<ol>
<li><b>Not reflexive:</b> take a = ½. Then a² = ¼ and ½ ≰ ¼, so (½, ½) ∉ R.</li>
<li><b>Not symmetric:</b> (1, 4) ∈ R since 1 ≤ 16, but (4, 1) ∉ R since 4 ≰ 1.</li>
<li><b>Not transitive:</b> (10, 4) ∈ R since 10 ≤ 16, and (4, 2) ∈ R since 4 ≤ 4, but (10, 2) ∉ R since 10 ≰ 4.</li>
</ol>
<p class="ans">R is <b>neither reflexive, nor symmetric, nor transitive</b>.</p>
"""),
("Show that f : R → R, f(x) = 3 − 4x is a bijection. (3 marks)", """
<ol>
<li><b>One-one:</b> let f(x₁) = f(x₂). Then 3 − 4x₁ = 3 − 4x₂ ⇒ −4x₁ = −4x₂ ⇒ x₁ = x₂.</li>
<li><b>Onto:</b> let y ∈ R. Put y = 3 − 4x, so x = (3 − y)/4, which is a real number for every real y.</li>
<li>Check: f((3 − y)/4) = 3 − 4 · (3 − y)/4 = 3 − (3 − y) = y. So every y has a pre-image.</li>
</ol>
<p class="ans">f is one-one and onto, hence <b>bijective</b>.</p>
"""),
("Show that the relation R on A = {x ∈ Z : 0 ≤ x ≤ 12}, R = {(a, b) : |a − b| is a multiple of 4}, is an equivalence relation. Find the set of all elements related to 1. (3 marks)", """
<ol>
<li><b>Reflexive:</b> for any a ∈ A, |a − a| = 0 = 4 × 0, a multiple of 4. So (a, a) ∈ R.</li>
<li><b>Symmetric:</b> if (a, b) ∈ R, |a − b| = 4k. Since |b − a| = |a − b| = 4k, (b, a) ∈ R.</li>
<li><b>Transitive:</b> if (a, b), (b, c) ∈ R, then a − b = ±4k and b − c = ±4m. So a − c = (a − b) + (b − c) = 4(±k ± m), a multiple of 4; hence (a, c) ∈ R.</li>
<li>Hence R is an equivalence relation. Elements related to 1: |b − 1| ∈ {0, 4, 8, …} with 0 ≤ b ≤ 12, i.e. b = 1, 5, 9.</li>
</ol>
<p class="ans">R is an equivalence relation and <b>[1] = {1, 5, 9}</b>.</p>
"""),
("Let A = N × N and R be the relation on A defined by (a, b) R (c, d) if a + d = b + c. Show that R is an equivalence relation, and find the equivalence class [(2, 5)]. (5 marks)", """
<ol>
<li><b>Reflexive:</b> for any (a, b) ∈ A, a + b = b + a, so (a, b) R (a, b).</li>
<li><b>Symmetric:</b> let (a, b) R (c, d). Then a + d = b + c, i.e. c + b = d + a, which says (c, d) R (a, b).</li>
<li><b>Transitive:</b> let (a, b) R (c, d) and (c, d) R (e, f). Then a + d = b + c … (i) and c + f = d + e … (ii).</li>
<li>Adding (i) and (ii): a + d + c + f = b + c + d + e. Cancel c + d from both sides: a + f = b + e, so (a, b) R (e, f).</li>
<li>R is reflexive, symmetric and transitive, hence an <b>equivalence relation</b>.</li>
<li>Class of (2, 5): (x, y) R (2, 5) ⇔ x + 5 = y + 2 ⇔ y = x + 3.</li>
</ol>
<p class="ans"><b>[(2, 5)] = {(x, y) ∈ N × N : y = x + 3} = {(1, 4), (2, 5), (3, 6), (4, 7), …}</b></p>
"""),
("Let A = R − {3} and B = R − {1}. Show that f : A → B, f(x) = (x − 2)/(x − 3) is one-one and onto. (5 marks)", """
<ol>
<li><b>One-one:</b> let x₁, x₂ ∈ A with f(x₁) = f(x₂). Then (x₁ − 2)/(x₁ − 3) = (x₂ − 2)/(x₂ − 3).</li>
<li>Cross-multiplying: (x₁ − 2)(x₂ − 3) = (x₂ − 2)(x₁ − 3) ⇒ x₁x₂ − 3x₁ − 2x₂ + 6 = x₁x₂ − 3x₂ − 2x₁ + 6.</li>
<li>Simplifying: −3x₁ − 2x₂ = −3x₂ − 2x₁ ⇒ −x₁ = −x₂ ⇒ x₁ = x₂. So f is one-one.</li>
<li><b>Onto:</b> let y ∈ B, so y ≠ 1. Put y = (x − 2)/(x − 3): xy − 3y = x − 2 ⇒ x(y − 1) = 3y − 2 ⇒ x = (3y − 2)/(y − 1), defined because y ≠ 1.</li>
<li>This x is in A: if x = 3 then 3y − 2 = 3y − 3, i.e. −2 = −3, which is impossible. So x ≠ 3.</li>
<li>Check: x − 2 = (3y − 2 − 2y + 2)/(y − 1) = y/(y − 1) and x − 3 = (3y − 2 − 3y + 3)/(y − 1) = 1/(y − 1), so f(x) = y.</li>
</ol>
<p class="ans">Every y ∈ B has a pre-image in A, so f is onto. Hence f is <b>one-one and onto (bijective)</b>.</p>
"""),
],
"mistakes": [
("Proving a property with one example", "“(1, 1) ∈ R, so R is reflexive.”", "Show (a, a) ∈ R for every a in the set; one example only works to disprove."),
("Counter-example from outside the set", "Using x = ½ to show a relation on N is not reflexive.", "Choose elements that belong to the given set (here, natural numbers)."),
("Forgetting the transitive case with no chains", "Saying R = {(1, 2)} is not transitive “because nothing chains”.", "If no pairs (a, b), (b, c) exist, the condition holds vacuously: R is transitive."),
("Onto without checking the domain", "f : N → N, f(x) = 2x is onto “since x = y/2”.", "y/2 must lie in the domain; for y = 1, x = ½ ∉ N, so f is not onto."),
("Ignoring the domain and co-domain", "“f(x) = x² is never one-one.”", "x² is one-one on N but not on R; always state the sets."),
("Mixing up range and co-domain", "“The co-domain of x² on R is [0, ∞).”", "Co-domain is the given R; the range is [0, ∞). Onto means range = co-domain."),
("Calling a symmetric relation reflexive", "R = {(1, 2), (2, 1)} on {1, 2} is reflexive because pairs come back.", "Reflexive needs (1, 1) and (2, 2) themselves; R is not reflexive."),
],
"revision": [
"A relation from A to B is a subset of A × B; there are 2ᵐⁿ of them.",
"Empty relation: R = φ; universal relation: R = A × A; both are trivial relations.",
"Reflexive: (a, a) ∈ R for all a — every single element.",
"Symmetric: (a, b) ∈ R ⇒ (b, a) ∈ R.",
"Transitive: (a, b), (b, c) ∈ R ⇒ (a, c) ∈ R; true automatically if no chains exist.",
"Equivalence relation = reflexive + symmetric + transitive; prove all three separately.",
"Transitivity with divisibility: a − c = (a − b) + (b − c).",
"Equivalence classes are disjoint or equal, and their union is the whole set (a partition).",
"2 | (a − b) on Z gives two classes: evens and odds; n | (a − b) gives n classes.",
"Perpendicular lines: symmetric only. a ≤ b: reflexive and transitive, not symmetric.",
"One-one: f(x₁) = f(x₂) ⇒ x₁ = x₂; disprove by two inputs with the same output.",
"Onto: range = co-domain; prove by solving y = f(x) and checking x is in the domain.",
"Bijective = one-one + onto. f(x) = 3 − 4x on R is bijective.",
"x² on R, |x|, [x] and signum on R are neither one-one nor onto; 2x on N is one-one, not onto.",
"For finite sets of equal size, one-one ⇔ onto (not true for infinite sets).",
"Horizontal line test: meets the graph at most once ⇒ one-one.",
],
"practice": [
("cbse-class-12-maths-mock-papers.html", "Class 12 Maths mock papers"),
("formula-board/", "Formula Board revision cards"),
],
}
