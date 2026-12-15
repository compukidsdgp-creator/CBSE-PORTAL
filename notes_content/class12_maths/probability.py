"""Class 12 Mathematics — Chapter 13: Probability (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "probability",
"class": "12", "subject": "Mathematics", "subject_slug": "maths", "number": 13,
"title": "Probability",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit VI · Probability",
"description": "CBSE Class 12 Maths Chapter 13 notes: conditional probability, multiplication theorem, independent events, partition, total probability and Bayes' theorem — with tree diagrams, solved board questions and common mistakes.",
"glance": """
<p>In Class 11 you found the probability of an event when nothing else was known. This chapter asks how the answer changes when you are told that <b>another event has already occurred</b>. From that one idea come the multiplication theorem, independent events, total probability and Bayes' theorem. Unit VI is this chapter alone and carries <b>8 marks</b>. The CBSE 2026–27 sample paper asks three 1-mark questions and one 5-mark question on total probability and Bayes' theorem.</p>
<ul>
  <li>Find P(E|F) from given probabilities or by counting a reduced sample space.</li>
  <li>Test whether two events are independent.</li>
  <li>Find the probability that “at least one” or “exactly one” of several independent events occurs.</li>
  <li>Find a total probability when there are several causes or routes.</li>
  <li>Use Bayes' theorem to go back from a result to its cause.</li>
</ul>
""",
"concepts": [
("What you need from Class 11", """
<p>An <b>event</b> is a subset of the sample space S. When all outcomes are equally likely, P(E) = n(E)/n(S). Three results are used throughout:</p>
<ul>
  <li><b>Addition rule:</b> P(E ∪ F) = P(E) + P(F) − P(E ∩ F).</li>
  <li><b>Complement:</b> P(E′) = 1 − P(E), where E′ is “not E”.</li>
  <li><b>De Morgan:</b> P(E′ ∩ F′) = 1 − P(E ∪ F), i.e. “neither” is the opposite of “at least one”.</li>
</ul>
<p>Events are <b>mutually exclusive</b> if they cannot happen together: E ∩ F = φ.</p>
"""),
("Conditional probability", """
<p>Three fair coins are tossed, so S has 8 equally likely outcomes. Let E be “at least two heads” = {HHH, HHT, HTH, THH} and F be “the first coin shows tail” = {THH, THT, TTH, TTT}. With no information, P(E) = 4/8 = 1/2.</p>
<p>Now suppose we are told that F has occurred. The four outcomes beginning with H are no longer possible. Only the 4 outcomes of F remain, and only one of them, THH, is in E. So the probability of E has become 1/4. The information has <b>reduced the sample space</b> from S to F (Fig. 1).</p>
<p>This is the <b>conditional probability of E given that F has occurred</b>, written P(E|F). For equally likely outcomes it is n(E ∩ F)/n(F). Dividing the numerator and the denominator by n(S) gives the general definition:</p>
<p class="eq">P(E|F) = P(E ∩ F) / P(F), &nbsp; provided P(F) ≠ 0</p>
<p>The event after the bar is the one that is <b>known</b>, and its probability goes in the denominator. So P(F|E) = P(E ∩ F)/P(E) is usually a different number.</p>
<p><b>By counting.</b> A die is thrown twice and the sum is 6. Find the probability that 4 appeared at least once. Here F = {(1, 5), (2, 4), (3, 3), (4, 2), (5, 1)}, and two of these contain a 4. So P(E|F) = 2/5 (Fig. 2).</p>
<p><b>When outcomes are not equally likely</b>, add probabilities; do not count outcomes. A coin is tossed. If it shows head, it is tossed again; if it shows tail, a die is thrown. Fig. 3 shows the 8 outcomes, but (H, T) has probability 1/4 and (T, 5) has probability 1/12. Let E be “the die shows a number greater than 4” and F be “there is at least one tail”. Then P(F) = 1/4 + 6 × 1/12 = 3/4 and P(E ∩ F) = 1/12 + 1/12 = 1/6. So P(E|F) = (1/6)/(3/4) = 2/9. Counting outcomes would give 2/7, which is wrong.</p>
"""),
("Properties of conditional probability", """
<p>Let E and F be events of a sample space S with P(F) ≠ 0.</p>
<ul>
  <li><b>P(S|F) = P(F|F) = 1.</b> Since S ∩ F = F and F ∩ F = F, both equal P(F)/P(F).</li>
  <li><b>P((A ∪ B)|F) = P(A|F) + P(B|F) − P((A ∩ B)|F)</b> for any events A and B. If A and B are mutually exclusive, the last term is 0.</li>
  <li><b>P(E′|F) = 1 − P(E|F).</b> Once F has occurred, E either occurs or does not.</li>
</ul>
<p>So, with F fixed, conditional probabilities obey the ordinary rules. The third property is about the event <b>before</b> the bar. There is no such rule for the event after it: P(E|F′) is <b>not</b> 1 − P(E|F) in general.</p>
"""),
("Multiplication theorem on probability", """
<p>Rearranging the definition gives the probability that <b>both</b> events occur. E ∩ F is also written EF.</p>
<p class="eq">P(E ∩ F) = P(E) P(F|E) = P(F) P(E|F), &nbsp; P(E) ≠ 0, P(F) ≠ 0</p>
<p>In words: the probability of the first event, times the probability of the second <b>given that the first has occurred</b>. It is natural for events that happen one after another.</p>
<p><b>Without replacement.</b> An urn has 10 black and 5 white balls. Two are drawn one after the other without replacement. P(first black) = 10/15. Now 14 balls are left, 9 of them black, so P(second black | first black) = 9/14. Hence P(both black) = (10/15) × (9/14) = 3/7.</p>
<p><b>Three events:</b></p>
<p class="eq">P(E ∩ F ∩ G) = P(E) P(F|E) P(G|(E ∩ F))</p>
<p>For example, three cards are drawn one after another, without replacement, from a pack of 52. The probability that the first two are kings and the third is an ace is (4/52) × (3/51) × (4/50) = 2/5525. The denominators fall by one each time. The last numerator is still 4 because no ace has been removed.</p>
"""),
("Independent events", """
<p>Sometimes knowing that F has occurred does not change the probability of E. Draw one card from a pack of 52. Let E be “the card is a spade” and F be “the card is an ace”. P(E) = 13/52 = 1/4. Among the 4 aces exactly one is a spade, so P(E|F) = 1/4 too.</p>
<p>Such events are <b>independent</b>: P(E|F) = P(E) when P(F) ≠ 0, and P(F|E) = P(F) when P(E) ≠ 0. Putting this in the multiplication theorem gives the form used in every proof, which also works when a probability is zero:</p>
<p class="eq">E and F are independent ⇔ P(E ∩ F) = P(E) · P(F)</p>
<p><b>How to test.</b> Find P(E), P(F) and P(E ∩ F) separately, then compare P(E ∩ F) with the product. For one throw of a die, let E = {3, 6} (a multiple of 3) and F = {2, 4, 6} (even). Then E ∩ F = {6}, so P(E ∩ F) = 1/6, and P(E) P(F) = (1/3)(1/2) = 1/6. They are independent. Events that are not independent are called <b>dependent</b>.</p>
<p><b>Independent experiments.</b> Two experiments are independent if every event of the first is independent of every event of the second. Two throws of a die, or two draws <b>with replacement</b>, are of this kind, so probabilities can be multiplied directly.</p>
<p><b>Three events</b> A, B, C are mutually independent only if all four conditions hold: P(A ∩ B) = P(A)P(B), P(A ∩ C) = P(A)P(C), P(B ∩ C) = P(B)P(C), and P(A ∩ B ∩ C) = P(A)P(B)P(C). The first three alone are not enough. Toss two coins and let A be “first is head”, B “second is head” and C “both are the same”. Each pair passes the test (1/4 = 1/2 × 1/2), but P(A ∩ B ∩ C) = 1/4, not 1/8.</p>
"""),
("Independent is not the same as mutually exclusive", """
<table>
<tr><th></th><th>Mutually exclusive</th><th>Independent</th></tr>
<tr><td>Meaning</td><td>They cannot occur together.</td><td>One occurring does not change the probability of the other.</td></tr>
<tr><td>Test</td><td>E ∩ F = φ, so P(E ∩ F) = 0</td><td>P(E ∩ F) = P(E) P(F)</td></tr>
<tr><td>One throw of a die</td><td>{1, 3, 5} and {2, 4, 6}</td><td>{3, 6} and {2, 4, 6}</td></tr>
</table>
<p>If P(E) and P(F) are both <b>non-zero</b>, then P(E) P(F) is not 0. So two such events cannot be independent and mutually exclusive at the same time. In fact, if mutually exclusive events have non-zero probabilities, they are dependent: when one occurs, the other becomes impossible.</p>
"""),
("Complements, “at least one” and “exactly one”", """
<p><b>If E and F are independent, so are E and F′.</b> This proof is often asked. E is made of two parts that do not overlap, E ∩ F and E ∩ F′. So</p>
<p class="eq">P(E ∩ F′) = P(E) − P(E ∩ F) = P(E) − P(E)P(F) = P(E)[1 − P(F)] = P(E) P(F′)</p>
<p>In the same way, E′ and F are independent, and so are E′ and F′. This gives three quick results for independent A and B:</p>
<ul>
  <li><b>At least one occurs:</b> P(A ∪ B) = 1 − P(A′) P(B′).</li>
  <li><b>Exactly one occurs:</b> P(A) P(B′) + P(A′) P(B).</li>
  <li><b>Neither occurs:</b> P(A′) P(B′).</li>
</ul>
<p>For three or more independent events, “at least one” is still 1 − (the product of all the “not” probabilities). It is much shorter than adding the separate cases.</p>
"""),
("Partition of a sample space", """
<p>Events E₁, E₂, …, Eₙ form a <b>partition</b> of S if they satisfy three conditions (Fig. 4):</p>
<ul>
  <li>No two overlap: Eᵢ ∩ Eⱼ = φ for i ≠ j.</li>
  <li>Together they cover S: E₁ ∪ E₂ ∪ … ∪ Eₙ = S.</li>
  <li>Each has non-zero probability: P(Eᵢ) &gt; 0 for every i.</li>
</ul>
<p>So <b>exactly one</b> of them occurs each time the experiment is performed. E and E′ form the simplest partition, if neither has probability 0. In problems, the partition is the list of possible sources: which bag, which machine, which vehicle, ill or healthy. Its probabilities must add up to <b>1</b>, which is a quick check on your work.</p>
"""),
("Theorem of total probability", """
<p>Let {E₁, E₂, …, Eₙ} be a partition of S and let A be any event of S. Then</p>
<p class="eq">P(A) = P(E₁)P(A|E₁) + P(E₂)P(A|E₂) + … + P(Eₙ)P(A|Eₙ)</p>
<p><b>Proof.</b> A = A ∩ S = A ∩ (E₁ ∪ E₂ ∪ … ∪ Eₙ) = (A ∩ E₁) ∪ (A ∩ E₂) ∪ … ∪ (A ∩ Eₙ). The Eᵢ do not overlap, so these pieces do not overlap either, and their probabilities can be added: P(A) = ΣP(A ∩ Eᵢ). By the multiplication theorem, P(A ∩ Eᵢ) = P(Eᵢ)P(A|Eᵢ), since P(Eᵢ) ≠ 0. This gives the result.</p>
<p><b>Example.</b> The probability of a strike is 0.65. A construction job is finished on time with probability 0.80 if there is no strike and 0.32 if there is a strike. The partition is {strike, no strike}, with probabilities 0.65 and 0.35. So P(on time) = 0.65 × 0.32 + 0.35 × 0.80 = 0.208 + 0.28 = <b>0.488</b>.</p>
"""),
("Bayes' theorem", """
<p>Total probability goes forward, from the causes to the result. Bayes' theorem goes <b>backward</b>: the result A has been seen, and we want the probability that it came from a particular cause Eᵢ.</p>
<p>If {E₁, E₂, …, Eₙ} is a partition of S and A is an event with P(A) ≠ 0, then for i = 1, 2, …, n</p>
<p class="eq">P(Eᵢ|A) = P(Eᵢ)P(A|Eᵢ) / [P(E₁)P(A|E₁) + P(E₂)P(A|E₂) + … + P(Eₙ)P(A|Eₙ)]</p>
<p><b>Proof.</b> By definition, P(Eᵢ|A) = P(A ∩ Eᵢ)/P(A). Use the multiplication theorem in the numerator and the theorem of total probability in the denominator.</p>
<p><b>Names.</b> E₁, …, Eₙ are called <b>hypotheses</b>. P(Eᵢ) is the <b>a priori</b> probability, known before the result. P(Eᵢ|A) is the <b>a posteriori</b> probability, found after it. The theorem is also called the formula for the probability of “causes”.</p>
<p><b>How to write the answer:</b></p>
<ol>
  <li>Define E₁, E₂, … (the causes) and A (what was observed) in words.</li>
  <li>Write every P(Eᵢ) and check that they add up to 1.</li>
  <li>Write every P(A|Eᵢ). These need not add up to 1.</li>
  <li>Write the formula, substitute, and simplify.</li>
</ol>
<p><b>Two bags (Fig. 5).</b> Bag I has 3 red and 4 black balls. Bag II has 5 red and 6 black. A bag is chosen at random and a ball drawn from it is red. Multiplying along the branches gives 3/14 for “Bag I and red” and 5/22 for “Bag II and red”. So P(Bag II | red) = (5/22)/(3/14 + 5/22) = <b>35/68</b>.</p>
"""),
("Standard situations for Bayes' theorem", """
<ul>
  <li><b>Machines.</b> Machines A, B, C make 25%, 35% and 40% of the bolts in a factory; 5%, 4% and 2% of their output is defective. A bolt is found defective. The products are 0.0125, 0.0140 and 0.0080, with sum 0.0345. P(made by B | defective) = 0.0140/0.0345 = <b>28/69</b>.</li>
  <li><b>Medical test.</b> A disease is present in 0.1% of people. A test detects it in 90% of those who have it, and wrongly shows positive for 1% of those who do not. P(has it | positive) = (0.001 × 0.9)/(0.001 × 0.9 + 0.999 × 0.01) = 0.0009/0.01089 = 10/121 ≈ <b>0.083</b>. This is small because healthy people are 999 in every 1000, so even a 1% error among them outnumbers the true cases.</li>
  <li><b>Truth-telling.</b> A man speaks the truth 3 times out of 4. He throws a die and reports a six. With E₁ = “it is a six” and E₂ = “it is not”, P(six | reports six) = (1/6 × 3/4)/(1/6 × 3/4 + 5/6 × 1/4) = <b>3/8</b>. Here “not a six” is always reported as a six when he lies, which is what the question assumes.</li>
</ul>
"""),
("Which rule should I use?", """
<ul>
  <li>“<b>Given that</b>”, “if it is known that” → conditional probability.</li>
  <li>“<b>One after another, without replacement</b>” → multiplication theorem, with changing denominators.</li>
  <li>“<b>Independently</b>”, “with replacement” → multiply the separate probabilities.</li>
  <li>Several sources, and the question asks for the <b>result</b> → total probability.</li>
  <li>The result is <b>known</b> and the question asks for the <b>source</b> → Bayes' theorem.</li>
</ul>
<p><i>Syllabus note:</i> for 2026–27, CBSE lists conditional probability, the multiplication theorem, independent events, total probability and Bayes' theorem. Random variables, probability distributions and the binomial distribution, found in older books and papers, are not listed for this unit.</p>
"""),
],
"diagrams": [
("reduced-space", "Conditional probability: once F has occurred, F becomes the sample space and only E ∩ F counts as success.", """
<svg viewBox="0 0 532 256" role="img" aria-labelledby="t-cv" xmlns="http://www.w3.org/2000/svg">
<title id="t-cv">Conditional probability as a reduced sample space</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="130" y="22" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">(a) Before: sample space S</text>
<text x="402" y="22" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">(b) F has occurred</text>
<defs><clipPath id="cpF"><circle cx="164" cy="128" r="58"/></clipPath><clipPath id="cpF2"><circle cx="426" cy="128" r="58"/></clipPath></defs>
<rect x="14" y="36" width="232" height="184" rx="6" fill="#f8fafc" stroke="#3a4a63" stroke-width="2"/>
<text x="30" y="56" font-size="15" text-anchor="middle" fill="#1f2937" font-weight="700">S</text>
<circle cx="96" cy="128" r="58" fill="#dbeafe"/><circle cx="164" cy="128" r="58" fill="#fdf0c8"/>
<circle cx="96" cy="128" r="58" fill="#8fcab9" clip-path="url(#cpF)"/>
<circle cx="96" cy="128" r="58" fill="none" stroke="#1d4ed8" stroke-width="2"/><circle cx="164" cy="128" r="58" fill="none" stroke="#9a7411" stroke-width="2"/>
<text x="62" y="133" font-size="16" text-anchor="middle" fill="#1f2937" font-weight="700">E</text>
<text x="198" y="133" font-size="16" text-anchor="middle" fill="#1f2937" font-weight="700">F</text>
<text x="130" y="133" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">E∩F</text>
<text x="130" y="244" font-size="13" text-anchor="middle" fill="#1f2937">P(E) = part of S in E</text>
<rect x="286" y="36" width="232" height="184" rx="6" fill="none" stroke="#9ca3af" stroke-width="1.6" stroke-dasharray="6 5"/>
<text x="302" y="56" font-size="15" text-anchor="middle" fill="#6b7280">S</text>
<circle cx="426" cy="128" r="58" fill="#fdf0c8"/><circle cx="358" cy="128" r="58" fill="#8fcab9" clip-path="url(#cpF2)"/>
<circle cx="358" cy="128" r="58" fill="none" stroke="#9ca3af" stroke-width="1.6" stroke-dasharray="6 5"/><circle cx="426" cy="128" r="58" fill="none" stroke="#9a7411" stroke-width="2.6"/>
<text x="330" y="133" font-size="16" text-anchor="middle" fill="#6b7280">E</text>
<text x="460" y="133" font-size="16" text-anchor="middle" fill="#1f2937" font-weight="700">F</text>
<text x="392" y="133" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">E∩F</text>
<text x="402" y="208" font-size="13" text-anchor="middle" fill="#6b4e00" font-weight="700">only F is left</text>
<text x="402" y="244" font-size="13" text-anchor="middle" fill="#1f2937">P(E|F) = part of F in E</text>
</g>
</svg>
"""),
("dice-grid", "Two throws of a die: the five outcomes with sum 6, of which two contain a 4.", """
<svg viewBox="0 0 512 264" role="img" aria-labelledby="t-gr" xmlns="http://www.w3.org/2000/svg">
<title id="t-gr">Outcomes of two throws of a die with sum 6 marked</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="196" y="20" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">number on second throw</text>
<text x="86" y="40" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">1</text>
<text x="130" y="40" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">2</text>
<text x="174" y="40" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">3</text>
<text x="218" y="40" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">4</text>
<text x="262" y="40" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">5</text>
<text x="306" y="40" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">6</text>
<text x="50" y="70" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">1</text>
<rect x="64" y="48" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="86" y="70" font-size="13" text-anchor="middle" fill="#4b5563">(1,1)</text>
<rect x="108" y="48" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="130" y="70" font-size="13" text-anchor="middle" fill="#4b5563">(1,2)</text>
<rect x="152" y="48" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="174" y="70" font-size="13" text-anchor="middle" fill="#4b5563">(1,3)</text>
<rect x="196" y="48" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="218" y="70" font-size="13" text-anchor="middle" fill="#4b5563">(1,4)</text>
<rect x="240" y="48" width="44" height="34" fill="#fbe3a0" stroke="#9ca3af"/>
<text x="262" y="70" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">(1,5)</text>
<rect x="284" y="48" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="306" y="70" font-size="13" text-anchor="middle" fill="#4b5563">(1,6)</text>
<text x="50" y="104" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">2</text>
<rect x="64" y="82" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="86" y="104" font-size="13" text-anchor="middle" fill="#4b5563">(2,1)</text>
<rect x="108" y="82" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="130" y="104" font-size="13" text-anchor="middle" fill="#4b5563">(2,2)</text>
<rect x="152" y="82" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="174" y="104" font-size="13" text-anchor="middle" fill="#4b5563">(2,3)</text>
<rect x="196" y="82" width="44" height="34" fill="#8fcab9" stroke="#9ca3af"/>
<text x="218" y="104" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">(2,4)</text>
<rect x="240" y="82" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="262" y="104" font-size="13" text-anchor="middle" fill="#4b5563">(2,5)</text>
<rect x="284" y="82" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="306" y="104" font-size="13" text-anchor="middle" fill="#4b5563">(2,6)</text>
<text x="50" y="138" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">3</text>
<rect x="64" y="116" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="86" y="138" font-size="13" text-anchor="middle" fill="#4b5563">(3,1)</text>
<rect x="108" y="116" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="130" y="138" font-size="13" text-anchor="middle" fill="#4b5563">(3,2)</text>
<rect x="152" y="116" width="44" height="34" fill="#fbe3a0" stroke="#9ca3af"/>
<text x="174" y="138" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">(3,3)</text>
<rect x="196" y="116" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="218" y="138" font-size="13" text-anchor="middle" fill="#4b5563">(3,4)</text>
<rect x="240" y="116" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="262" y="138" font-size="13" text-anchor="middle" fill="#4b5563">(3,5)</text>
<rect x="284" y="116" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="306" y="138" font-size="13" text-anchor="middle" fill="#4b5563">(3,6)</text>
<text x="50" y="172" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">4</text>
<rect x="64" y="150" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="86" y="172" font-size="13" text-anchor="middle" fill="#4b5563">(4,1)</text>
<rect x="108" y="150" width="44" height="34" fill="#8fcab9" stroke="#9ca3af"/>
<text x="130" y="172" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">(4,2)</text>
<rect x="152" y="150" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="174" y="172" font-size="13" text-anchor="middle" fill="#4b5563">(4,3)</text>
<rect x="196" y="150" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="218" y="172" font-size="13" text-anchor="middle" fill="#4b5563">(4,4)</text>
<rect x="240" y="150" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="262" y="172" font-size="13" text-anchor="middle" fill="#4b5563">(4,5)</text>
<rect x="284" y="150" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="306" y="172" font-size="13" text-anchor="middle" fill="#4b5563">(4,6)</text>
<text x="50" y="206" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">5</text>
<rect x="64" y="184" width="44" height="34" fill="#fbe3a0" stroke="#9ca3af"/>
<text x="86" y="206" font-size="13" text-anchor="middle" fill="#1f2937" font-weight="700">(5,1)</text>
<rect x="108" y="184" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="130" y="206" font-size="13" text-anchor="middle" fill="#4b5563">(5,2)</text>
<rect x="152" y="184" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="174" y="206" font-size="13" text-anchor="middle" fill="#4b5563">(5,3)</text>
<rect x="196" y="184" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="218" y="206" font-size="13" text-anchor="middle" fill="#4b5563">(5,4)</text>
<rect x="240" y="184" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="262" y="206" font-size="13" text-anchor="middle" fill="#4b5563">(5,5)</text>
<rect x="284" y="184" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="306" y="206" font-size="13" text-anchor="middle" fill="#4b5563">(5,6)</text>
<text x="50" y="240" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">6</text>
<rect x="64" y="218" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="86" y="240" font-size="13" text-anchor="middle" fill="#4b5563">(6,1)</text>
<rect x="108" y="218" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="130" y="240" font-size="13" text-anchor="middle" fill="#4b5563">(6,2)</text>
<rect x="152" y="218" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="174" y="240" font-size="13" text-anchor="middle" fill="#4b5563">(6,3)</text>
<rect x="196" y="218" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="218" y="240" font-size="13" text-anchor="middle" fill="#4b5563">(6,4)</text>
<rect x="240" y="218" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="262" y="240" font-size="13" text-anchor="middle" fill="#4b5563">(6,5)</text>
<rect x="284" y="218" width="44" height="34" fill="#fff" stroke="#9ca3af"/>
<text x="306" y="240" font-size="13" text-anchor="middle" fill="#4b5563">(6,6)</text>
<text transform="translate(26 150) rotate(-90)" font-size="14" text-anchor="middle" font-weight="700">first throw</text>
<rect x="346" y="62" width="20" height="20" fill="#fbe3a0" stroke="#9ca3af"/><rect x="368" y="62" width="20" height="20" fill="#8fcab9" stroke="#9ca3af"/>
<text x="396" y="77" font-size="14" text-anchor="start" fill="#1f2937" font-weight="700">F: sum is 6</text>
<text x="346" y="102" font-size="14" text-anchor="start" fill="#1f2937">5 outcomes</text>
<rect x="346" y="124" width="20" height="20" fill="#8fcab9" stroke="#9ca3af"/>
<text x="374" y="139" font-size="14" text-anchor="start" fill="#1f2937" font-weight="700">E∩F: a 4 also</text>
<text x="346" y="164" font-size="14" text-anchor="start" fill="#1f2937">appears, 2 outcomes</text>
<text x="346" y="214" font-size="17" text-anchor="start" fill="#1a3a6b" font-weight="700">P(E|F) = 2/5</text>
</g>
</svg>
"""),
("coin-die-tree", "Outcomes that are not equally likely: multiply along the branches to get each probability.", """
<svg viewBox="0 0 520 338" role="img" aria-labelledby="t-ct" xmlns="http://www.w3.org/2000/svg">
<title id="t-ct">Tree diagram: toss a coin, then toss again or throw a die</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="34" y="158" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">Start</text>
<line x1="58" y1="148" x2="146" y2="74" stroke="#1a3a6b" stroke-width="2"/>
<line x1="58" y1="158" x2="146" y2="220" stroke="#1a3a6b" stroke-width="2"/>
<text x="84" y="98" font-size="14" text-anchor="middle" fill="#b42318" font-weight="700">1/2</text>
<text x="84" y="212" font-size="14" text-anchor="middle" fill="#b42318" font-weight="700">1/2</text>
<text x="160" y="74" font-size="17" text-anchor="middle" fill="#1f2937" font-weight="700">H</text>
<text x="160" y="226" font-size="17" text-anchor="middle" fill="#1f2937" font-weight="700">T</text>
<text x="160" y="16" font-size="13" text-anchor="middle" fill="#4b5563">first toss</text>
<text x="300" y="16" font-size="13" text-anchor="middle" fill="#4b5563">second step</text>
<text x="386" y="16" font-size="13" text-anchor="middle" fill="#4b5563">outcome</text>
<text x="468" y="16" font-size="13" text-anchor="middle" fill="#4b5563">probability</text>
<line x1="174" y1="64" x2="284" y2="44" stroke="#1a3a6b" stroke-width="2"/>
<line x1="174" y1="72" x2="284" y2="90" stroke="#1a3a6b" stroke-width="2"/>
<text x="226" y="44" font-size="14" text-anchor="middle" fill="#b42318" font-weight="700">1/2</text>
<text x="226" y="100" font-size="14" text-anchor="middle" fill="#b42318" font-weight="700">1/2</text>
<text x="300" y="48" font-size="15" text-anchor="middle" fill="#1f2937" font-weight="700">H</text>
<text x="300" y="96" font-size="15" text-anchor="middle" fill="#1f2937" font-weight="700">T</text>
<text x="386" y="48" font-size="14" text-anchor="middle" fill="#1f2937">(H, H)</text>
<text x="468" y="48" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">1/4</text>
<text x="386" y="96" font-size="14" text-anchor="middle" fill="#1f2937">(H, T)</text>
<text x="468" y="96" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">1/4</text>
<line x1="174" y1="220" x2="286" y2="129" stroke="#1a3a6b" stroke-width="1.6"/>
<text x="300" y="134" font-size="15" text-anchor="middle" fill="#1f2937" font-weight="700">1</text>
<text x="386" y="134" font-size="14" text-anchor="middle" fill="#1f2937">(T, 1)</text>
<text x="468" y="134" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">1/12</text>
<line x1="174" y1="220" x2="286" y2="161" stroke="#1a3a6b" stroke-width="1.6"/>
<text x="300" y="166" font-size="15" text-anchor="middle" fill="#1f2937" font-weight="700">2</text>
<text x="386" y="166" font-size="14" text-anchor="middle" fill="#1f2937">(T, 2)</text>
<text x="468" y="166" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">1/12</text>
<line x1="174" y1="220" x2="286" y2="193" stroke="#1a3a6b" stroke-width="1.6"/>
<text x="300" y="198" font-size="15" text-anchor="middle" fill="#1f2937" font-weight="700">3</text>
<text x="386" y="198" font-size="14" text-anchor="middle" fill="#1f2937">(T, 3)</text>
<text x="468" y="198" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">1/12</text>
<line x1="174" y1="220" x2="286" y2="225" stroke="#1a3a6b" stroke-width="1.6"/>
<text x="300" y="230" font-size="15" text-anchor="middle" fill="#1f2937" font-weight="700">4</text>
<text x="386" y="230" font-size="14" text-anchor="middle" fill="#1f2937">(T, 4)</text>
<text x="468" y="230" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">1/12</text>
<line x1="174" y1="220" x2="286" y2="257" stroke="#1a3a6b" stroke-width="1.6"/>
<text x="300" y="262" font-size="15" text-anchor="middle" fill="#1f2937" font-weight="700">5</text>
<text x="386" y="262" font-size="14" text-anchor="middle" fill="#237d69" font-weight="700">(T, 5)</text>
<text x="468" y="262" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">1/12</text>
<line x1="174" y1="220" x2="286" y2="289" stroke="#1a3a6b" stroke-width="1.6"/>
<text x="300" y="294" font-size="15" text-anchor="middle" fill="#1f2937" font-weight="700">6</text>
<text x="386" y="294" font-size="14" text-anchor="middle" fill="#237d69" font-weight="700">(T, 6)</text>
<text x="468" y="294" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">1/12</text>
<text x="120" y="276" font-size="14" text-anchor="middle" fill="#b42318" font-weight="700">each number: 1/6</text>
<rect x="350" y="246" width="152" height="60" rx="8" fill="none" stroke="#237d69" stroke-width="1.8"/>
<text x="502" y="326" font-size="13" text-anchor="end" fill="#237d69" font-weight="700">E: the die shows more than 4</text>
</g>
</svg>
"""),
("partition", "A partition E₁, E₂, E₃, E₄ of S cuts the event A into pieces that do not overlap.", """
<svg viewBox="0 0 524 290" role="img" aria-labelledby="t-pt" xmlns="http://www.w3.org/2000/svg">
<title id="t-pt">Partition of a sample space and an event A cutting across it</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<defs><clipPath id="cpA"><ellipse cx="262" cy="140" rx="196" ry="58"/></clipPath></defs>
<g><rect x="14" y="30" width="124" height="220" fill="#dbeafe"/><rect x="138" y="30" width="124" height="220" fill="#fdf0c8"/><rect x="262" y="30" width="124" height="220" fill="#dcf3ea"/><rect x="386" y="30" width="124" height="220" fill="#f5e0ee"/></g>
<g clip-path="url(#cpA)"><rect x="14" y="30" width="124" height="220" fill="#9fc2f5"/><rect x="138" y="30" width="124" height="220" fill="#f3d372"/><rect x="262" y="30" width="124" height="220" fill="#93d1ba"/><rect x="386" y="30" width="124" height="220" fill="#dfa5c9"/></g>
<line x1="138" y1="30" x2="138" y2="250" stroke="#3a4a63" stroke-width="1.8"/>
<line x1="262" y1="30" x2="262" y2="250" stroke="#3a4a63" stroke-width="1.8"/>
<line x1="386" y1="30" x2="386" y2="250" stroke="#3a4a63" stroke-width="1.8"/>
<rect x="14" y="30" width="496" height="220" fill="none" stroke="#3a4a63" stroke-width="2.2"/><ellipse cx="262" cy="140" rx="196" ry="58" fill="none" stroke="#7a1f1f" stroke-width="2.4"/>
<text x="76" y="58" font-size="17" text-anchor="middle" fill="#1f2937" font-weight="700">E₁</text>
<text x="103" y="145" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">A∩E₁</text>
<text x="200" y="58" font-size="17" text-anchor="middle" fill="#1f2937" font-weight="700">E₂</text>
<text x="200" y="145" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">A∩E₂</text>
<text x="324" y="58" font-size="17" text-anchor="middle" fill="#1f2937" font-weight="700">E₃</text>
<text x="324" y="145" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">A∩E₃</text>
<text x="448" y="58" font-size="17" text-anchor="middle" fill="#1f2937" font-weight="700">E₄</text>
<text x="421" y="145" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">A∩E₄</text>
<line x1="330" y1="195" x2="344" y2="220" stroke="#7a1f1f" stroke-width="1.4"/>
<text x="352" y="236" font-size="14" text-anchor="middle" fill="#7a1f1f" font-weight="700">event A</text>
<text x="16" y="20" font-size="14" text-anchor="start" fill="#1f2937" font-weight="700">S = E₁ ∪ E₂ ∪ E₃ ∪ E₄, no two overlap</text>
<text x="262" y="276" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">A = (A∩E₁) ∪ (A∩E₂) ∪ (A∩E₃) ∪ (A∩E₄)</text>
</g>
</svg>
"""),
("bayes-tree", "Tree for the two-bag problem: the red branches give both P(red) and P(Bag II | red).", """
<svg viewBox="0 0 500 326" role="img" aria-labelledby="t-bt" xmlns="http://www.w3.org/2000/svg">
<title id="t-bt">Tree diagram for two bags, used for total probability and Bayes theorem</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="34" y="152" font-size="14" text-anchor="middle" fill="#1f2937" font-weight="700">Start</text>
<line x1="58" y1="142" x2="136" y2="78" stroke="#1a3a6b" stroke-width="2"/>
<line x1="58" y1="152" x2="136" y2="214" stroke="#1a3a6b" stroke-width="2"/>
<text x="82" y="98" font-size="14" text-anchor="middle" fill="#b42318" font-weight="700">1/2</text>
<text x="82" y="206" font-size="14" text-anchor="middle" fill="#b42318" font-weight="700">1/2</text>
<text x="146" y="70" font-size="15" text-anchor="start" fill="#1f2937" font-weight="700">Bag I</text>
<text x="146" y="88" font-size="13" text-anchor="start" fill="#4b5563">3R, 4B</text>
<text x="146" y="214" font-size="15" text-anchor="start" fill="#1f2937" font-weight="700">Bag II</text>
<text x="146" y="232" font-size="13" text-anchor="start" fill="#4b5563">5R, 6B</text>
<line x1="198" y1="70" x2="286" y2="44" stroke="#b42318" stroke-width="2.4"/>
<line x1="198" y1="78" x2="286" y2="106" stroke="#1a3a6b" stroke-width="2"/>
<text x="236" y="46" font-size="14" text-anchor="middle" fill="#b42318" font-weight="700">3/7</text>
<text x="236" y="114" font-size="14" text-anchor="middle" fill="#b42318" font-weight="700">4/7</text>
<text x="294" y="48" font-size="15" text-anchor="start" fill="#b42318" font-weight="700">red</text>
<text x="294" y="112" font-size="15" text-anchor="start" fill="#1f2937">black</text>
<text x="346" y="48" font-size="14" text-anchor="start" fill="#b42318" font-weight="700">1/2 × 3/7 = 3/14</text>
<text x="346" y="112" font-size="14" text-anchor="start" fill="#1f2937">1/2 × 4/7 = 2/7</text>
<line x1="198" y1="214" x2="286" y2="188" stroke="#b42318" stroke-width="2.4"/>
<line x1="198" y1="222" x2="286" y2="250" stroke="#1a3a6b" stroke-width="2"/>
<text x="236" y="190" font-size="14" text-anchor="middle" fill="#b42318" font-weight="700">5/11</text>
<text x="236" y="258" font-size="14" text-anchor="middle" fill="#b42318" font-weight="700">6/11</text>
<text x="294" y="192" font-size="15" text-anchor="start" fill="#b42318" font-weight="700">red</text>
<text x="294" y="256" font-size="15" text-anchor="start" fill="#1f2937">black</text>
<text x="346" y="192" font-size="14" text-anchor="start" fill="#b42318" font-weight="700">1/2 × 5/11 = 5/22</text>
<text x="346" y="256" font-size="14" text-anchor="start" fill="#1f2937">1/2 × 6/11 = 3/11</text>
<text x="12" y="290" font-size="14" text-anchor="start" fill="#1f2937" font-weight="700">P(red) = 3/14 + 5/22 = 34/77</text>
<text x="12" y="314" font-size="14" text-anchor="start" fill="#1a3a6b" font-weight="700">P(Bag II | red) = (5/22) ÷ (34/77) = 35/68</text>
</g>
</svg>
"""),
],
"formulas": [
("Conditional probability", "P(E|F) = P(E ∩ F)/P(F), P(F) ≠ 0", "P(E ∩ F) = 0.2, P(F) = 0.4 ⇒ 0.5"),
("Equally likely outcomes", "P(E|F) = n(E ∩ F)/n(F)", "a 4, given sum 6: 2/5"),
("Complement", "P(E′|F) = 1 − P(E|F)", "P(E|F) = 2/5 ⇒ P(E′|F) = 3/5"),
("Union, given F", "P(A|F) + P(B|F) − P((A ∩ B)|F)", "0.5 + 0.4 − 0.2 = 0.7"),
("Multiplication theorem", "P(E ∩ F) = P(E) P(F|E)", "(10/15)(9/14) = 3/7"),
("Three events", "P(E) P(F|E) P(G|(E ∩ F))", "(4/52)(3/51)(4/50) = 2/5525"),
("Independent events", "P(E ∩ F) = P(E) P(F)", "(1/3)(1/2) = 1/6"),
("At least one (independent)", "1 − P(A′) P(B′)", "1 − (1/2)(2/3) = 2/3"),
("Exactly one (independent)", "P(A)P(B′) + P(A′)P(B)", "(1/2)(2/3) + (1/2)(1/3) = 1/2"),
("Total probability", "P(A) = Σ P(Eⱼ) P(A|Eⱼ)", "0.65 × 0.32 + 0.35 × 0.80 = 0.488"),
("Bayes' theorem", "P(Eᵢ|A) = P(Eᵢ)P(A|Eᵢ) / Σ P(Eⱼ)P(A|Eⱼ)", "(5/22)/(34/77) = 35/68"),
],
"worked": [
("If P(A) = 0.5, P(B) = 0.4 and P(A ∪ B) = 0.7, find P(A|B). (1 mark)", """
<ol>
<li>P(A ∩ B) = P(A) + P(B) − P(A ∪ B) = 0.5 + 0.4 − 0.7 = 0.2.</li>
<li>P(A|B) = P(A ∩ B)/P(B) = 0.2/0.4 = <b>1/2</b>.</li>
</ol>
<p class="ans"><b>P(A|B) = 1/2.</b> This equals P(A), so A and B are also independent.</p>
"""),
("A box has 20 bulbs, of which 4 are defective. Three bulbs are drawn one after another without replacement. Find the probability that all three are good. (2 marks)", """
<ol>
<li>There are 16 good bulbs. Let A, B, C be the events that the first, second and third bulbs are good.</li>
<li>P(A) = 16/20, P(B|A) = 15/19, P(C|(A ∩ B)) = 14/18.</li>
<li>By the multiplication theorem, P(A ∩ B ∩ C) = (16/20)(15/19)(14/18) = 3360/6840.</li>
</ol>
<p class="ans"><b>P(all good) = 28/57.</b></p>
"""),
("A and B are independent events with P(A) = 1/4 and P(B) = k. The probability that exactly one of them occurs is 5/12. Find k. (2 marks)", """
<ol>
<li>As A and B are independent, so are A and B′, and A′ and B. So P(exactly one) = P(A)P(B′) + P(A′)P(B).</li>
<li>(1/4)(1 − k) + (3/4)k = 5/12 ⇒ 1/4 + k/2 = 5/12.</li>
<li>k/2 = 5/12 − 3/12 = 1/6, so k = 1/3.</li>
</ol>
<p class="ans"><b>k = 1/3.</b> Check: (1/4)(2/3) + (3/4)(1/3) = 2/12 + 3/12 = 5/12.</p>
"""),
("A die is thrown twice. Let A be “the first number is 3”, B be “the sum is 7” and C be “the sum is 8”. Are A and B independent? Are A and C independent? (3 marks)", """
<ol>
<li>There are 36 equally likely outcomes. P(A) = 6/36 = 1/6.</li>
<li>B = {(1, 6), (2, 5), (3, 4), (4, 3), (5, 2), (6, 1)}, so P(B) = 6/36 = 1/6. C = {(2, 6), (3, 5), (4, 4), (5, 3), (6, 2)}, so P(C) = 5/36.</li>
<li>A ∩ B = {(3, 4)}, so P(A ∩ B) = 1/36. Also P(A)P(B) = (1/6)(1/6) = 1/36. They are equal.</li>
<li>A ∩ C = {(3, 5)}, so P(A ∩ C) = 1/36. But P(A)P(C) = (1/6)(5/36) = 5/216. They are not equal.</li>
</ol>
<p class="ans"><b>A and B are independent. A and C are not independent.</b></p>
"""),
("Three students solve a problem independently. Their probabilities of solving it are 1/2, 1/3 and 1/4. Find the probability that (i) the problem is solved, (ii) exactly one of them solves it. (3 marks)", """
<ol>
<li>Let A, B, C be the events that the first, second and third students solve it. Then P(A′) = 1/2, P(B′) = 2/3, P(C′) = 3/4.</li>
<li>(i) The problem is solved if at least one solves it. P = 1 − P(A′)P(B′)P(C′) = 1 − (1/2)(2/3)(3/4) = 1 − 1/4 = <b>3/4</b>.</li>
<li>(ii) P(exactly one) = P(A)P(B′)P(C′) + P(A′)P(B)P(C′) + P(A′)P(B′)P(C)</li>
<li>= (1/2)(2/3)(3/4) + (1/2)(1/3)(3/4) + (1/2)(2/3)(1/4) = 1/4 + 1/8 + 1/12 = (6 + 3 + 2)/24.</li>
</ol>
<p class="ans"><b>(i) 3/4 &nbsp; (ii) 11/24</b></p>
"""),
("Bag I has 5 red and 3 black balls. Bag II has 4 red and 5 black balls. One ball is moved at random from Bag I to Bag II, and then a ball is drawn at random from Bag II. It is red. Find the probability that the ball moved was black. (3 marks)", """
<ol>
<li>Let E₁: the ball moved is red; E₂: the ball moved is black; A: the ball drawn from Bag II is red. P(E₁) = 5/8, P(E₂) = 3/8.</li>
<li>Bag II now has 10 balls. If a red ball was moved it has 5 red, so P(A|E₁) = 5/10. If a black ball was moved it has 4 red, so P(A|E₂) = 4/10.</li>
<li>By Bayes' theorem, P(E₂|A) = P(E₂)P(A|E₂)/[P(E₁)P(A|E₁) + P(E₂)P(A|E₂)]</li>
<li>= (3/8 × 4/10)/(5/8 × 5/10 + 3/8 × 4/10) = (12/80)/(25/80 + 12/80).</li>
</ol>
<p class="ans"><b>P(ball moved was black | red drawn) = 12/37.</b></p>
"""),
("An online store sends 50% of its parcels by courier A, 30% by courier B and 20% by courier C. The couriers deliver late 2%, 3% and 5% of the time respectively. A parcel is chosen at random. (i) Find the probability that it is late. (ii) If it is late, find the probability that courier C carried it. (iii) If it is not late, find the probability that courier A carried it. (5 marks)", """
<ol>
<li>Let E₁, E₂, E₃ be the events that A, B, C carried the parcel, and L be “the parcel is late”. The Eᵢ form a partition: 0.50 + 0.30 + 0.20 = 1.</li>
<li>P(L|E₁) = 0.02, P(L|E₂) = 0.03, P(L|E₃) = 0.05.</li>
<li>(i) By the theorem of total probability, P(L) = 0.50 × 0.02 + 0.30 × 0.03 + 0.20 × 0.05 = 0.010 + 0.009 + 0.010 = <b>0.029</b>.</li>
<li>(ii) By Bayes' theorem, P(E₃|L) = P(E₃)P(L|E₃)/P(L) = 0.010/0.029 = <b>10/29</b>.</li>
<li>(iii) P(L′) = 1 − 0.029 = 0.971 and P(L′|E₁) = 1 − 0.02 = 0.98. So P(E₁|L′) = (0.50 × 0.98)/0.971 = 0.490/0.971 = <b>490/971</b>.</li>
</ol>
<p class="ans"><b>(i) 0.029 &nbsp; (ii) 10/29 ≈ 0.345 &nbsp; (iii) 490/971 ≈ 0.505</b></p>
"""),
("Case study: a health camp screens people for a condition that 0.5% of the population has. The test is positive for 95% of those who have it, and also for 2% of those who do not. A person is chosen at random and tested. (i) Find the probability that the person does not have the condition. (ii) Write the probability that the test is negative if the person does not have it. (iii) The test is positive. Find the probability that the person has the condition. (1 + 1 + 2 = 4 marks)", """
<ol>
<li>Let E₁: the person has the condition; E₂: the person does not; A: the test is positive.</li>
<li>(i) P(E₁) = 0.005, so P(E₂) = 1 − 0.005 = <b>0.995</b>.</li>
<li>(ii) P(A|E₂) = 0.02, so P(A′|E₂) = 1 − 0.02 = <b>0.98</b>.</li>
<li>(iii) P(E₁|A) = P(E₁)P(A|E₁)/[P(E₁)P(A|E₁) + P(E₂)P(A|E₂)] = (0.005 × 0.95)/(0.005 × 0.95 + 0.995 × 0.02)</li>
<li>= 0.00475/(0.00475 + 0.01990) = 0.00475/0.02465 = <b>95/493 ≈ 0.193</b>.</li>
</ol>
<p class="ans">About 19%. Most people who test positive here do not have the condition, so a positive result needs a second test.</p>
"""),
],
"mistakes": [
("Dividing by the wrong event", "P(A|B) = P(A ∩ B)/P(A).", "P(A|B) = P(A ∩ B)/P(B). The denominator is the event after the bar, the one that is known."),
("Mixing up “and” with “given”", "“5% of machine A's bolts are defective, so P(A ∩ D) = 0.05.”", "That is P(D|A) = 0.05. P(A ∩ D) = P(A) × P(D|A)."),
("Multiplying without checking independence", "P(A ∩ B) = P(A) × P(B) in every question.", "Use this only if independence is given or proved. Otherwise P(A ∩ B) = P(A) P(B|A)."),
("Independent = mutually exclusive", "“A and B are independent, so P(A ∩ B) = 0.”", "Independent: P(A ∩ B) = P(A)P(B). Mutually exclusive: P(A ∩ B) = 0."),
("Not reducing the total", "Two balls without replacement: (10/15) × (10/15).", "(10/15) × (9/14). One ball fewer in the urn, and one black ball fewer."),
("Complement on the wrong side", "P(E|F′) = 1 − P(E|F).", "P(E′|F) = 1 − P(E|F). The event after the bar stays the same."),
("Bayes' theorem without defining events", "Only a fraction such as 0.010/0.029 with no events or formula.", "Define E₁, E₂, … and A in words, list the probabilities, state the theorem, then substitute."),
],
"revision": [
"P(E|F) = P(E ∩ F)/P(F), P(F) ≠ 0: the known event goes in the denominator.",
"For equally likely outcomes, P(E|F) = n(E ∩ F)/n(F). If they are not equally likely, add probabilities.",
"P(S|F) = P(F|F) = 1 and P(E′|F) = 1 − P(E|F).",
"P((A ∪ B)|F) = P(A|F) + P(B|F) − P((A ∩ B)|F).",
"Multiplication theorem: P(E ∩ F) = P(E) P(F|E) = P(F) P(E|F).",
"Without replacement: both the numerator and the denominator can change at each draw.",
"Independent: P(E ∩ F) = P(E) P(F). Find all three values separately and compare.",
"Mutually exclusive: P(E ∩ F) = 0. Two events with non-zero probabilities cannot be both independent and mutually exclusive.",
"If E and F are independent, so are E and F′, E′ and F, and E′ and F′.",
"At least one (independent events) = 1 − product of the “not” probabilities.",
"Exactly one of two independent events: P(A)P(B′) + P(A′)P(B).",
"Three events are independent only if all three pairs and the triple product pass the test.",
"Partition: no overlap, covers S, each P(Eᵢ) > 0; the probabilities add up to 1.",
"Total probability: P(A) = Σ P(Eⱼ) P(A|Eⱼ). Result wanted → use this.",
"Bayes' theorem: P(Eᵢ|A) = P(Eᵢ)P(A|Eᵢ)/P(A). Result known, cause wanted → use this.",
"In a Bayes answer, define the events in words first and check that ΣP(Eᵢ) = 1.",
],
"practice": [
("chapters/probability-12.html", "Probability quiz"),
("cbse-class-12-maths-mock-papers.html", "Class 12 Maths mock papers"),
("virtual-labs/mathematics/15-probability-dice-coin-laboratory.html", "Probability: Dice and Coin virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
