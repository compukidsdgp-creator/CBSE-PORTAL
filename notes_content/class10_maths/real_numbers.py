"""Class 10 Mathematics — Chapter 1: Real Numbers (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "real-numbers",
"class": "10", "subject": "Mathematics", "subject_slug": "maths", "number": 1,
"title": "Real Numbers",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-05",
"unit": "Unit I · Number Systems",
"description": "CBSE Class 10 Maths Chapter 1 notes: the Fundamental Theorem of Arithmetic, HCF and LCM by prime factorisation, HCF × LCM = product of two numbers, and proofs that √2, √3 and √5 are irrational — with factor-tree diagrams, solved board questions and common mistakes.",
"glance": """
<p>Real Numbers is a short chapter with two big ideas. The first is the <b>Fundamental Theorem of Arithmetic</b>: every composite number breaks into primes in exactly one way. We use it to find HCF and LCM and to answer “can this number end in 0?” questions. The second is <b>proof by contradiction</b>: using the theorem, we prove that √2, √3 and √5 are irrational, and then that numbers like 5 − √3 are irrational too. The chapter is the same for Mathematics Standard and Basic, and carries steady marks every year.</p>
<ul>
  <li>Prime factorisation by a factor tree, written in index form (e.g. 2³ × 3² × 5).</li>
  <li>HCF and LCM of two or three numbers by prime factorisation, including word problems.</li>
  <li>Using HCF × LCM = product of the two numbers to find a missing HCF or LCM.</li>
  <li>Proving √2, √3 or √5 irrational — a favourite 3-mark question.</li>
  <li>Showing that a sum like 3 + 2√5 or a product like 3√2 is irrational.</li>
</ul>
""",
"concepts": [
("Real numbers: where this chapter fits", """
<p>A <b>rational number</b> can be written as p/q, where p and q are integers and q ≠ 0 — for example 3, −7/4 and 0.75. A number that <b>cannot</b> be written in this form is <b>irrational</b> — for example √2, √3, √5 and π. Rational and irrational numbers together make up the <b>real numbers</b>. Natural numbers, whole numbers and integers all sit inside the rational numbers (Fig. 3).</p>
<p>In earlier classes you met these numbers informally. Here we look at the integers more closely through their prime factors, and then use that to prove — not just assume — that certain numbers are irrational.</p>
"""),
("The Fundamental Theorem of Arithmetic", """
<p>A <b>prime</b> number has exactly two factors, 1 and itself (2, 3, 5, 7, 11, …). A <b>composite</b> number has more than two factors. The number 1 is neither prime nor composite. Multiplying primes always gives a composite number, and the reverse is also true: every composite number can be split into primes. A <b>factor tree</b> does this step by step — keep splitting each composite number into two factors until every branch ends in a prime (Fig. 1).</p>
<p class="eq">32760 = 2 × 2 × 2 × 3 × 3 × 5 × 7 × 13 = 2³ × 3² × 5 × 7 × 13</p>
<p>Even a large number like 123456789 factorises as 3² × 3803 × 3607. However you start the tree, you always reach the <b>same</b> primes. This is the theorem:</p>
<p><b>Fundamental Theorem of Arithmetic:</b> Every composite number can be expressed (factorised) as a product of primes, and this factorisation is <b>unique</b>, apart from the order in which the prime factors occur.</p>
<p>The word that does the work in board answers is <b>unique</b>. It means that if a prime does not appear in the factorisation of a number, no other way of factorising it will ever bring that prime in. We usually write the primes in ascending order: n = p₁ × p₂ × … × pₙ with p₁ ≤ p₂ ≤ … ≤ pₙ, and collect repeated primes as powers.</p>
"""),
("Using uniqueness: can 4ⁿ end with the digit 0?", """
<p>A number ends in 0 only if it is divisible by 10 = 2 × 5, so its prime factorisation must contain <b>both 2 and 5</b>.</p>
<p class="eq">4ⁿ = (2²)ⁿ = 2²ⁿ</p>
<p>The only prime in 4ⁿ is 2. By the uniqueness part of the theorem, there is no other factorisation of 4ⁿ, so 5 can never appear. Hence 4ⁿ cannot end with 0 for any natural number n. The same reasoning shows 6ⁿ = 2ⁿ × 3ⁿ and 12ⁿ = 2²ⁿ × 3ⁿ never end in 0.</p>
<p>A related question asks you to show that an expression is <b>composite</b>. Take a common factor out: 7 × 11 × 13 + 13 = 13 × (77 + 1) = 13 × 78 = 1014. It has factors other than 1 and itself (13 and 78), so it is composite.</p>
"""),
("HCF and LCM by prime factorisation", """
<p>Write each number as a product of prime powers, then:</p>
<ul>
  <li><b>HCF</b> = product of the <b>smallest</b> power of each prime that is <b>common</b> to all the numbers.</li>
  <li><b>LCM</b> = product of the <b>greatest</b> power of <b>every</b> prime that occurs in any of the numbers.</li>
</ul>
<p><b>Example (two numbers).</b> 6 = 2 × 3 and 20 = 2² × 5. The only common prime is 2, smallest power 2¹, so HCF = 2. The primes present are 2, 3, 5 with greatest powers 2², 3¹, 5¹, so LCM = 4 × 3 × 5 = 60. Notice that 6 × 20 = 120 = 2 × 60.</p>
<p><b>Example (three numbers).</b> 6 = 2 × 3, 72 = 2³ × 3², 120 = 2³ × 3 × 5. HCF = 2¹ × 3¹ = 6; LCM = 2³ × 3² × 5 = 360.</p>
<p>Fig. 2 shows the same idea as a picture: the primes shared by both numbers multiply to give the HCF, and all the primes together (shared ones counted once) multiply to give the LCM.</p>
"""),
("The HCF × LCM relationship", """
<p>For any two positive integers a and b:</p>
<p class="eq">HCF(a, b) × LCM(a, b) = a × b</p>
<p>The reason is that the shared primes are counted once in the HCF and once in the LCM, while the unshared primes appear only in the LCM — so between them every prime factor of a and b is used exactly once. This lets you find one of HCF or LCM when the other is given. For 306 and 657 with HCF 9: LCM = (306 × 657) ÷ 9 = 22338.</p>
<p><b>This works only for two numbers.</b> For 6, 72 and 120, the product is 51840, but HCF × LCM = 6 × 360 = 2160. Never use the product rule for three numbers.</p>
"""),
("HCF and LCM in word problems", """
<p>Decide first which one the question wants:</p>
<ul>
  <li><b>HCF</b> — the <b>greatest</b> size that divides things <b>exactly</b>: largest number of equal columns, longest tape that measures several lengths, biggest square tile for a floor, most equal groups. Example: an army contingent of 616 members marches behind a band of 32 members in the same number of columns. Maximum columns = HCF(616, 32); 616 = 2³ × 7 × 11 and 32 = 2⁵, so HCF = 2³ = 8 columns.</li>
  <li><b>LCM</b> — the <b>first time</b> things happen <b>together again</b>: bells ringing together, traffic lights changing together, runners meeting at the start. Example: Sonia takes 18 minutes and Ravi 12 minutes to go once round a field. Starting together in the same direction, they meet again at the start after LCM(18, 12) = 36 minutes.</li>
</ul>
"""),
("Revisiting irrational numbers: the key theorem", """
<p>To prove that √2 is irrational we need one fact about primes, which follows from the Fundamental Theorem of Arithmetic:</p>
<p><b>Theorem:</b> Let p be a prime number. If p divides a², then p divides a, where a is a positive integer.</p>
<p><b>Why it is true.</b> Let a = p₁ × p₂ × … × pₙ be the prime factorisation of a. Then a² = p₁ × p₁ × p₂ × p₂ × … × pₙ × pₙ. If p divides a², then p is one of the primes in this factorisation; by uniqueness, the only primes available are p₁, p₂, …, pₙ. So p equals one of them, and therefore p divides a.</p>
<p>The theorem needs p to be <b>prime</b>: 4 divides 36 = 6², but 4 does not divide 6.</p>
"""),
("Proof that √2 is irrational", """
<p>We use <b>proof by contradiction</b>: assume the opposite, reason correctly, reach something impossible, and conclude the assumption was false (Fig. 4).</p>
<ol>
  <li>Suppose √2 is rational. Then √2 = a/b for integers a and b, b ≠ 0. Cancel all common factors so that a and b are <b>coprime</b> (their only common factor is 1).</li>
  <li>Then b√2 = a. Squaring, 2b² = a². So 2 divides a².</li>
  <li>2 is prime, so by the theorem 2 divides a. Write a = 2c for some integer c.</li>
  <li>Substituting, 2b² = 4c², so b² = 2c². Thus 2 divides b², and so 2 divides b.</li>
  <li>Now 2 divides both a and b, which contradicts the fact that a and b are coprime.</li>
  <li>The contradiction arose from assuming √2 is rational. Hence <b>√2 is irrational</b>.</li>
</ol>
<p>The proofs for √3 and √5 are identical in shape: replace 2 by 3 (or 5), get 3b² = a², then a = 3c gives b² = 3c², so 3 divides both a and b. Every step must be written in a board answer — in particular “a and b coprime” at the start and “this contradicts” at the end.</p>
"""),
("Irrationality of sums and products", """
<p>Once √3 is known to be irrational, we can prove many related numbers irrational by the same contradiction method.</p>
<p><b>5 − √3 is irrational.</b> Suppose 5 − √3 = a/b, with a, b coprime integers, b ≠ 0. Then √3 = 5 − a/b = (5b − a)/b. Since a, b are integers, (5b − a)/b is rational, so √3 would be rational. This contradicts the fact that √3 is irrational. Hence 5 − √3 is irrational.</p>
<p><b>3√2 is irrational.</b> Suppose 3√2 = a/b. Then √2 = a/(3b), which is rational — a contradiction. Hence 3√2 is irrational.</p>
<p>In general: the sum or difference of a rational and an irrational number is irrational, and the product or quotient of a <b>non-zero</b> rational and an irrational number is irrational. But two irrationals can combine to give a rational: √2 + (−√2) = 0 and √2 × √2 = 2. So never assume the sum or product of two irrationals is irrational.</p>
"""),
],
"diagrams": [
("factor-tree", "Factor tree of 32760: keep splitting until every branch ends in a prime (circled). The primes give 32760 = 2³ × 3² × 5 × 7 × 13.", """
<svg viewBox="0 0 520 470" role="img" aria-labelledby="t-ft" xmlns="http://www.w3.org/2000/svg">
<title id="t-ft">Factor tree of 32760</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="15" text-anchor="middle">
<g stroke="#6b7280" stroke-width="1.6">
<line x1="110" y1="52" x2="62" y2="82"/><line x1="110" y1="52" x2="158" y2="82"/>
<line x1="160" y1="107" x2="112" y2="137"/><line x1="160" y1="107" x2="208" y2="137"/>
<line x1="210" y1="162" x2="162" y2="192"/><line x1="210" y1="162" x2="258" y2="192"/>
<line x1="260" y1="217" x2="212" y2="247"/><line x1="260" y1="217" x2="308" y2="247"/>
<line x1="310" y1="272" x2="262" y2="302"/><line x1="310" y1="272" x2="358" y2="302"/>
<line x1="360" y1="327" x2="312" y2="357"/><line x1="360" y1="327" x2="408" y2="357"/>
<line x1="410" y1="382" x2="362" y2="412"/><line x1="410" y1="382" x2="458" y2="412"/>
</g>
<g fill="#eef2f9" stroke="#1a3a6b" stroke-width="1.6">
<rect x="78" y="28" width="64" height="24" rx="6"/><rect x="128" y="83" width="64" height="24" rx="6"/>
<rect x="183" y="138" width="54" height="24" rx="6"/><rect x="233" y="193" width="54" height="24" rx="6"/>
<rect x="283" y="248" width="54" height="24" rx="6"/><rect x="338" y="303" width="44" height="24" rx="6"/>
<rect x="392" y="358" width="36" height="24" rx="6"/>
</g>
<g fill="#1a3a6b" font-weight="700">
<text x="110" y="45">32760</text><text x="160" y="100">16380</text><text x="210" y="155">8190</text>
<text x="260" y="210">4095</text><text x="310" y="265">1365</text><text x="360" y="320">455</text><text x="410" y="375">91</text>
</g>
<g fill="#fff7d6" stroke="#c9a227" stroke-width="2">
<circle cx="60" cy="95" r="14"/><circle cx="110" cy="150" r="14"/><circle cx="160" cy="205" r="14"/>
<circle cx="210" cy="260" r="14"/><circle cx="260" cy="315" r="14"/><circle cx="310" cy="370" r="14"/>
<circle cx="360" cy="425" r="14"/><circle cx="460" cy="425" r="14"/>
</g>
<g fill="#7a5c00" font-weight="700">
<text x="60" y="100">2</text><text x="110" y="155">2</text><text x="160" y="210">2</text><text x="210" y="265">3</text>
<text x="260" y="320">3</text><text x="310" y="375">5</text><text x="360" y="430">7</text><text x="460" y="430">13</text>
</g>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<text x="230" y="36" font-weight="700">32760 = 2 × 2 × 2 × 3 × 3 × 5 × 7 × 13</text>
<text x="230" y="58">= 2³ × 3² × 5 × 7 × 13</text>
<circle cx="28" cy="452" r="8" fill="#fff7d6" stroke="#c9a227" stroke-width="2"/><text x="44" y="457">prime: the branch stops here</text>
</g>
</svg>
"""),
("hcf-lcm", "HCF and LCM of 60 and 84 from their prime factors: shared primes give the HCF; all primes, shared ones counted once, give the LCM.", """
<svg viewBox="0 0 520 330" role="img" aria-labelledby="t-hl" xmlns="http://www.w3.org/2000/svg">
<title id="t-hl">Venn diagram of the prime factors of 60 and 84</title>
<circle cx="200" cy="150" r="110" fill="#dbeafe" fill-opacity=".7" stroke="#1d4ed8" stroke-width="2"/>
<circle cx="320" cy="150" r="110" fill="#fde68a" fill-opacity=".55" stroke="#b45309" stroke-width="2"/>
<g font-family="Inter,Segoe UI,sans-serif" text-anchor="middle" fill="#1f2937">
<text x="150" y="26" font-size="14" font-weight="700" fill="#1d4ed8">60 = 2² × 3 × 5</text>
<text x="370" y="26" font-size="14" font-weight="700" fill="#b45309">84 = 2² × 3 × 7</text>
<text x="145" y="160" font-size="24" font-weight="700">5</text>
<text x="375" y="160" font-size="24" font-weight="700">7</text>
<text x="260" y="104" font-size="22" font-weight="700">2</text>
<text x="260" y="136" font-size="22" font-weight="700">2</text>
<text x="260" y="168" font-size="22" font-weight="700">3</text>
<text x="140" y="190" font-size="12" fill="#374151">only in 60</text>
<text x="380" y="190" font-size="12" fill="#374151">only in 84</text>
<text x="260" y="196" font-size="12" fill="#374151">common</text>
<text x="260" y="290" font-size="14"><tspan font-weight="700">HCF</tspan> = 2 × 2 × 3 = 12  (multiply the common part)</text>
<text x="260" y="314" font-size="14"><tspan font-weight="700">LCM</tspan> = 2 × 2 × 3 × 5 × 7 = 420  (multiply everything)</text>
</g>
</svg>
"""),
("number-system", "The real number system: natural ⊂ whole ⊂ integers ⊂ rational numbers; rational and irrational numbers together form the real numbers.", """
<svg viewBox="0 0 520 330" role="img" aria-labelledby="t-ns" xmlns="http://www.w3.org/2000/svg">
<title id="t-ns">Nested sets of natural, whole, integer, rational and irrational numbers inside the real numbers</title>
<rect x="8" y="30" width="504" height="292" rx="12" fill="#f8fafc" stroke="#1a3a6b" stroke-width="2"/>
<rect x="24" y="64" width="300" height="246" rx="10" fill="#e0ecff" stroke="#1d4ed8" stroke-width="1.6"/>
<rect x="38" y="116" width="272" height="180" rx="9" fill="#cfe0fb" stroke="#2563eb" stroke-width="1.4"/>
<rect x="52" y="166" width="244" height="116" rx="8" fill="#bcd3f7" stroke="#2563eb" stroke-width="1.2"/>
<rect x="66" y="212" width="216" height="56" rx="7" fill="#a9c6f2" stroke="#2563eb" stroke-width="1.2"/>
<rect x="336" y="64" width="160" height="246" rx="10" fill="#fff4d6" stroke="#b45309" stroke-width="1.6"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="22" y="54" font-size="15" font-weight="700" fill="#1a3a6b">Real numbers (R)</text>
<text x="36" y="86" font-weight="700">Rational numbers (Q)</text>
<text x="36" y="104">p/q, q ≠ 0 · e.g. 2/3, −7/4, 0.75, 0.333…</text>
<text x="50" y="136" font-weight="700">Integers (Z)</text>
<text x="50" y="154">…, −3, −2, −1</text>
<text x="64" y="186" font-weight="700">Whole numbers (W)</text>
<text x="64" y="203">0</text>
<text x="78" y="232" font-weight="700">Natural numbers (N)</text>
<text x="78" y="252">1, 2, 3, 4, …</text>
<text x="348" y="86" font-weight="700">Irrational numbers</text>
<text x="348" y="104">not of the form p/q</text>
<text x="348" y="140">√2, √3, √5</text>
<text x="348" y="166">π</text>
<text x="348" y="192">0.1011011101…</text>
<text x="348" y="218">5 − √3,  3√2</text>
<text x="348" y="244">(non-terminating,</text>
<text x="348" y="260">non-repeating)</text>
</g>
</svg>
"""),
("root2-proof", "Proof that √2 is irrational, as a chain of steps: the assumption leads to a contradiction, so it must be false.", """
<svg viewBox="0 0 520 392" role="img" aria-labelledby="t-r2" xmlns="http://www.w3.org/2000/svg">
<title id="t-r2">Flow chart of the proof by contradiction that root 2 is irrational</title>
<defs><marker id="ar-r2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#6b7280"/></marker></defs>
<g stroke="#6b7280" stroke-width="1.8" marker-end="url(#ar-r2)">
<line x1="260" y1="54" x2="260" y2="74"/><line x1="260" y1="116" x2="260" y2="136"/><line x1="260" y1="178" x2="260" y2="198"/>
<line x1="260" y1="240" x2="260" y2="260"/><line x1="260" y1="302" x2="260" y2="322"/>
</g>
<g stroke-width="1.6">
<rect x="20" y="14" width="480" height="40" rx="8" fill="#eef2f9" stroke="#1a3a6b"/>
<rect x="20" y="76" width="480" height="40" rx="8" fill="#eef2f9" stroke="#1a3a6b"/>
<rect x="20" y="138" width="480" height="40" rx="8" fill="#eef2f9" stroke="#1a3a6b"/>
<rect x="20" y="200" width="480" height="40" rx="8" fill="#eef2f9" stroke="#1a3a6b"/>
<rect x="20" y="262" width="480" height="40" rx="8" fill="#fee2e2" stroke="#b91c1c"/>
<rect x="20" y="324" width="480" height="40" rx="8" fill="#dcfce7" stroke="#15803d"/>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<text x="260" y="39"><tspan font-weight="700">Assume</tspan> √2 = a/b, where a, b are coprime integers, b ≠ 0</text>
<text x="260" y="101">Square: a² = 2b², so 2 divides a²</text>
<text x="260" y="163">2 is prime ⇒ 2 divides a (theorem). Write a = 2c</text>
<text x="260" y="225">4c² = 2b² ⇒ b² = 2c² ⇒ 2 divides b², so 2 divides b</text>
<text x="260" y="287" fill="#991b1b"><tspan font-weight="700">Contradiction:</tspan> 2 divides both a and b, but they are coprime</text>
<text x="260" y="349" fill="#166534" font-weight="700">The assumption is false, so √2 is irrational</text>
</g>
<text x="260" y="384" font-family="Inter,Segoe UI,sans-serif" font-size="12" fill="#6b7280" text-anchor="middle">Same steps work for √3 and √5 — replace 2 by 3 or 5</text>
</svg>
"""),
],
"formulas": [
("Fundamental Theorem of Arithmetic", "every composite n = product of primes, unique apart from order", "32760 = 2³ × 3² × 5 × 7 × 13"),
("HCF by prime factorisation", "product of the smallest powers of the common primes", "HCF(6, 72, 120) = 2 × 3 = 6"),
("LCM by prime factorisation", "product of the greatest powers of all primes present", "LCM(6, 72, 120) = 2³ × 3² × 5 = 360"),
("HCF–LCM relation (two numbers only)", "HCF(a, b) × LCM(a, b) = a × b", "12 × 420 = 60 × 84 = 5040"),
("Ends in 0 test", "number must have both 2 and 5 as prime factors", "4ⁿ = 2²ⁿ has no 5 ⇒ never ends in 0"),
("Key theorem on primes", "p prime and p | a² ⇒ p | a", "2 | a² ⇒ 2 | a"),
("Rational number", "p/q with p, q integers, q ≠ 0", "−7/4, 0.75 = 3/4, 5 = 5/1"),
("Rational ± irrational; non-zero rational × irrational", "always irrational", "5 − √3, 3√2, 2√5/7"),
],
"worked": [
("Find the HCF and LCM of 96 and 404 by prime factorisation, and verify that HCF × LCM = product of the numbers. (2 marks)", """
<ol>
<li>96 = 2⁵ × 3 and 404 = 2² × 101.</li>
<li>HCF = smallest power of the common prime 2 = 2² = <b>4</b>.</li>
<li>LCM = 2⁵ × 3 × 101 = 32 × 303 = <b>9696</b>.</li>
<li>Check: HCF × LCM = 4 × 9696 = 38784, and 96 × 404 = 38784. Verified.</li>
</ol>
"""),
("Given that HCF(306, 657) = 9, find LCM(306, 657). (2 marks)", """
<ol>
<li>For two numbers, HCF × LCM = product of the numbers.</li>
<li>LCM = (306 × 657) ÷ 9 = 201042 ÷ 9.</li>
</ol>
<p class="ans"><b>LCM = 22338.</b> (Check by factors: 306 = 2 × 3² × 17, 657 = 3² × 73, so LCM = 2 × 3² × 17 × 73 = 22338.)</p>
"""),
("Check whether 6ⁿ can end with the digit 0 for any natural number n. (1 mark)", """
<p class="ans">6ⁿ = 2ⁿ × 3ⁿ. To end with 0 it must be divisible by 10 = 2 × 5, i.e. have 5 as a prime factor. By the uniqueness of prime factorisation, 6ⁿ has only the primes 2 and 3, so <b>6ⁿ can never end with 0</b>.</p>
"""),
("An army contingent of 616 members is to march behind an army band of 32 members in a parade. The two groups are to march in the same number of columns. What is the maximum number of columns in which they can march? (2 marks)", """
<ol>
<li>The number of columns must divide both 616 and 32 exactly, and we want the greatest such number, so we need HCF(616, 32).</li>
<li>616 = 2³ × 7 × 11 and 32 = 2⁵.</li>
<li>HCF = 2³ = 8.</li>
</ol>
<p class="ans">Maximum number of columns = <b>8</b> (77 members per column in the contingent, 4 in the band).</p>
"""),
("Find the HCF and LCM of 6, 72 and 120 by prime factorisation. Is HCF × LCM equal to the product of the three numbers? (3 marks)", """
<ol>
<li>6 = 2 × 3, 72 = 2³ × 3², 120 = 2³ × 3 × 5.</li>
<li>HCF = 2¹ × 3¹ = <b>6</b> (smallest powers of the common primes 2 and 3).</li>
<li>LCM = 2³ × 3² × 5 = 8 × 9 × 5 = <b>360</b> (greatest powers of all primes 2, 3, 5).</li>
<li>HCF × LCM = 6 × 360 = 2160, while 6 × 72 × 120 = 51840.</li>
</ol>
<p class="ans"><b>No.</b> HCF × LCM = product holds only for two numbers.</p>
"""),
("Explain why 7 × 11 × 13 + 13 and 7 × 6 × 5 × 4 × 3 × 2 × 1 + 5 are composite numbers. (3 marks)", """
<ol>
<li>7 × 11 × 13 + 13 = 13 × (7 × 11 + 1) = 13 × 78 = 1014. It has factors 13 and 78 besides 1 and itself, so it is composite.</li>
<li>7 × 6 × 5 × 4 × 3 × 2 × 1 + 5 = 5 × (7 × 6 × 4 × 3 × 2 × 1 + 1) = 5 × (1008 + 1) = 5 × 1009 = 5045. It has the factor 5 besides 1 and itself, so it is composite.</li>
</ol>
<p class="ans">Both numbers have a factor other than 1 and themselves, hence both are <b>composite</b>.</p>
"""),
("Given that √5 is irrational, prove that 3 + 2√5 is irrational. (3 marks)", """
<ol>
<li>Suppose, to the contrary, that 3 + 2√5 is rational. Then 3 + 2√5 = a/b for coprime integers a, b with b ≠ 0.</li>
<li>Rearranging: 2√5 = a/b − 3, so √5 = (a − 3b)/(2b).</li>
<li>a and b are integers, so (a − 3b)/(2b) is rational, which would make √5 rational.</li>
<li>This contradicts the given fact that √5 is irrational.</li>
</ol>
<p class="ans">So our assumption is wrong, and <b>3 + 2√5 is irrational</b>.</p>
"""),
("(a) Prove that √3 is irrational. (b) Hence prove that 4 − 5√3 is irrational. (5 marks)", """
<p><b>(a)</b></p>
<ol>
<li>Suppose √3 is rational. Then √3 = a/b, where a and b are integers, b ≠ 0, and a, b are coprime.</li>
<li>So b√3 = a. Squaring, 3b² = a². Hence 3 divides a².</li>
<li>Since 3 is prime and 3 divides a², 3 divides a. Let a = 3c for some integer c.</li>
<li>Substituting: 3b² = 9c², so b² = 3c². Hence 3 divides b², and so 3 divides b.</li>
<li>Thus 3 is a common factor of a and b, contradicting that a and b are coprime.</li>
<li>The contradiction comes from assuming √3 is rational. Hence <b>√3 is irrational</b>.</li>
</ol>
<p><b>(b)</b></p>
<ol>
<li>Suppose 4 − 5√3 is rational: 4 − 5√3 = p/q, p, q coprime integers, q ≠ 0.</li>
<li>Then 5√3 = 4 − p/q, so √3 = (4q − p)/(5q).</li>
<li>(4q − p)/(5q) is rational because p and q are integers, so √3 would be rational — contradicting part (a).</li>
</ol>
<p class="ans">Hence <b>4 − 5√3 is irrational</b>.</p>
"""),
],
"mistakes": [
("Mixing up the HCF and LCM rules", "Taking the greatest powers for HCF, e.g. HCF(72, 120) = 2³ × 3² = 72.", "HCF: smallest powers of common primes = 2³ × 3 = 24. LCM: greatest powers of all primes = 2³ × 3² × 5 = 360."),
("Using HCF × LCM = product for three numbers", "LCM(6, 72, 120) = (6 × 72 × 120) ÷ 6 = 8640.", "The rule is for two numbers only; find LCM from prime factors: 360."),
("Leaving composite factors in the answer", "72 = 4 × 18 or 72 = 8 × 9.", "Split until every factor is prime: 72 = 2³ × 3²."),
("Missing the coprime step in the √2 proof", "“Let √2 = a/b … 2 divides a and b, so √2 is irrational.”", "State at the start that a, b are coprime and b ≠ 0, and at the end that 2 dividing both contradicts this."),
("Skipping the reason that a is even", "“a² is even, so a is even.”", "“2 is a prime and 2 divides a², so 2 divides a” — quote the theorem."),
("Assuming irrational + irrational is irrational", "√2 + (−√2) is irrational.", "It equals 0, which is rational. Only rational ± irrational is always irrational."),
("Wrong reason for “ends in 0”", "“4ⁿ is even, so it can't end in 0.”", "20 is even and ends in 0. The reason is that 4ⁿ = 2²ⁿ has no prime factor 5."),
],
"revision": [
"Fundamental Theorem of Arithmetic: every composite number is a product of primes, uniquely apart from order.",
"1 is neither prime nor composite; 2 is the only even prime.",
"Write factorisations in index form with primes in ascending order: 32760 = 2³ × 3² × 5 × 7 × 13.",
"HCF = product of smallest powers of common primes.",
"LCM = product of greatest powers of all primes present.",
"HCF(a, b) × LCM(a, b) = a × b — for two numbers only.",
"HCF divides the LCM; HCF ≤ each number ≤ LCM.",
"Word problems: “greatest / maximum / exactly divide” → HCF; “together again / first time / least” → LCM.",
"A number ends in 0 only if its prime factors include both 2 and 5; 4ⁿ, 6ⁿ, 12ⁿ never end in 0.",
"Show a number composite by taking out a common factor: 7 × 11 × 13 + 13 = 13 × 78.",
"If a prime p divides a², then p divides a (p must be prime).",
"√2, √3, √5 are irrational — prove by contradiction with a/b in lowest terms (coprime).",
"Proof skeleton: assume a/b coprime → a² = kb² → k | a → a = kc → b² = kc² → k | b → contradiction.",
"Rational ± irrational is irrational; non-zero rational × irrational is irrational (5 − √3, 3√2).",
"Two irrationals can give a rational: √2 × √2 = 2, √2 + (−√2) = 0.",
],
"practice": [
("chapters/real-numbers-10.html", "Real Numbers chapter quiz"),
("cbse-class-10-maths-standard-mock-tests.html", "Class 10 Mathematics Standard mock tests"),
("cbse-class-10-maths-basic-mock-tests.html", "Class 10 Mathematics Basic mock tests"),
("formula-board/", "Formula Board revision cards"),
],
}
