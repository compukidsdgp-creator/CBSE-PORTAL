"""Class 10 Mathematics — Chapter 14: Probability (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "probability",
"class": "10", "subject": "Mathematics", "subject_slug": "maths", "number": 14,
"title": "Probability",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit VII · Statistics and Probability",
"description": "CBSE Class 10 Maths Chapter 14 notes: classical definition of probability, equally likely outcomes, complementary, sure and impossible events, and solved problems on coins, dice, cards and balls — with diagrams, board questions and common mistakes.",
"glance": """
<p>Probability measures <b>how likely</b> an event is, on a scale from 0 (impossible) to 1 (certain). This chapter uses one definition: count the outcomes that favour the event and divide by the number of all possible outcomes, provided the outcomes are <b>equally likely</b>. Every question is therefore a counting question, and most lost marks come from a wrong or incomplete list. Statistics and Probability together carry 11 marks, and the syllabus is the same for Standard and Basic.</p>
<ul>
  <li>One-mark MCQs on a die, a letter of a word, numbered cards or a pack of cards.</li>
  <li>Two dice thrown together: sum, product, doublets.</li>
  <li>Cards <b>removed or missing</b> from a pack, where the total is no longer 52.</li>
  <li>P(not E) = 1 − P(E), and the sure and impossible events.</li>
  <li>An unknown number of balls found from a given probability, and case studies from daily life.</li>
</ul>
""",
"concepts": [
("Random experiments and equally likely outcomes", """
<p>Toss a coin. It can land in only two ways, head (H) or tail (T), but nobody can say in advance which. A symmetrical coin has no reason to favour one side; it is called <b>fair</b> or <b>unbiased</b>. A toss in which it falls freely without interference is a <b>random</b> toss.</p>
<p>The possible results are called <b>outcomes</b>. They are <b>equally likely</b> when each has the same chance of occurring as any other. Examples: H and T of a fair coin; 1 to 6 of a fair die.</p>
<p><b>Outcomes are not always equally likely.</b> Suppose a bag has 4 red balls and 1 blue ball, and one ball is drawn without looking. Red is more likely than blue because there are more red balls. What is equally likely is the drawing of <b>each ball</b>. So count 5 balls, not 2 colours.</p>
<table><tr><th>Experiment</th><th>Equally likely?</th><th>Reason</th></tr>
<tr><td>A car starts or does not start</td><td>No</td><td>It depends on the condition of the car</td></tr>
<tr><td>A player shoots a basketball and scores or misses</td><td>No</td><td>It depends on the skill of the player</td></tr>
<tr><td>A baby is a boy or a girl</td><td>Yes</td><td>Both are taken to have the same chance</td></tr></table>
<p>“Fair die”, “well-shuffled pack” and “drawn at random” tell you that the outcomes are equally likely.</p>
"""),
("The classical definition of probability", """
<p>An <b>event</b> is a result, or a collection of results, that we are interested in, such as “getting an even number”. The <b>theoretical probability</b> (also called <b>classical probability</b>) of an event E, written P(E), is</p>
<p class="eq">P(E) = number of favourable outcomes<br>÷ number of all possible outcomes</p>
<p>It assumes that all the outcomes are <b>equally likely</b>, and was given by Pierre Simon Laplace in 1795.</p>
<p>For one toss of a fair coin, 1 of the 2 outcomes is “head”, so P(head) = 1/2. Similarly, P(tail) = 1/2.</p>
<p><b>Experimental or theoretical?</b> In Class IX you found the <b>experimental</b> (empirical) probability by actually doing an experiment many times:</p>
<p class="eq">Experimental probability =<br>trials in which the event happened<br>÷ total number of trials</p>
<p>Repeated trials are too costly or impossible for a satellite launch or an earthquake. Theoretical probability needs no trials; it <b>predicts</b> the result by assuming equal chances. For a very large number of trials we expect the two values to be nearly the same.</p>
"""),
("Elementary events and their sum", """
<p>An event that has only <b>one</b> outcome is an <b>elementary event</b>. If a bag holds one red, one blue and one yellow ball of the same size, then “red”, “blue” and “yellow” are elementary events, each with probability 1/3. Add them: 1/3 + 1/3 + 1/3 = 1. This is true for every experiment:</p>
<p class="eq">Sum of the probabilities of all the<br>elementary events of an experiment = 1</p>
<p>In one throw of a die, “getting 5” is an elementary event, but “getting a number greater than 4” is <b>not</b>, because it has two outcomes, 5 and 6.</p>
"""),
("Complementary events: E and not E", """
<p>Throw a die once and let E be “a number greater than 4” (Fig. 1). The favourable outcomes are 5 and 6, so P(E) = 2/6 = 1/3. The outcomes 1, 2, 3, 4 make the event “a number less than or equal to 4”, with P = 4/6 = 2/3. It happens exactly when E does <b>not</b>, so it is called <b>not E</b>, also written <span style="text-decoration:overline">E</span>. The two are <b>complementary events</b>.</p>
<p>Why do they add up to 1? Every possible outcome is either in E or in not E, and never in both, so the two counts together make the total. Therefore</p>
<p class="eq">P(E) + P(not E) = 1<br>P(not E) = 1 − P(E)</p>
<p>Use this whenever “not E” is easier, or is already given:</p>
<ul>
  <li>Sangeeta and Reshma play a tennis match. P(Sangeeta wins) = 0.62, so P(Reshma wins) = 1 − 0.62 = <b>0.38</b>.</li>
  <li>Birthdays of two friends (ignoring leap years): 364 of the 365 possible days differ from the first friend’s birthday. P(different birthdays) = <b>364/365</b>, so P(same birthday) = 1 − 364/365 = <b>1/365</b>.</li>
</ul>
"""),
("Impossible events, sure events and the limits of P(E)", """
<p>No face of a die is marked 8, so P(getting 8) = 0/6 = 0. An event that cannot happen is an <b>impossible event</b>; its probability is <b>0</b>.</p>
<p>Every face has a number less than 7, so P(a number less than 7) = 6/6 = 1. An event that is certain to happen is a <b>sure</b> (or <b>certain</b>) <b>event</b>; its probability is <b>1</b>.</p>
<p>The favourable number is never negative and never more than the total, so (Fig. 2)</p>
<p class="eq">0 ≤ P(E) ≤ 1</p>
<p>So 2/3, 15% and 0.7 can be probabilities, but −1.5 and 4/3 cannot. In an answer, write the total, <b>list</b> the favourable outcomes, then simplify the fraction. A value above 1 means a counting mistake.</p>
"""),
("Drawing one object: balls, marbles, students, goods", """
<p>When one object is taken at random from a collection, each <b>object</b> is one outcome.</p>
<ul>
  <li><b>Marbles.</b> A box has 3 blue, 2 white and 4 red marbles, 9 in all. P(white) = 2/9, P(blue) = 3/9 = 1/3, P(red) = 4/9. Check: 2/9 + 3/9 + 4/9 = 1.</li>
  <li><b>Students.</b> A class has 25 girls and 15 boys. One name is drawn at random. P(girl) = 25/40 = 5/8 and P(boy) = 15/40 = 3/8.</li>
  <li><b>Shirts.</b> A carton of 100 shirts has 88 good, 8 with minor defects and 4 with major defects. Jimmy accepts only good shirts: P = 88/100 = 0.88. Sujatha rejects only major defects, so 88 + 8 = 96 shirts suit her: P = 96/100 = 0.96.</li>
</ul>
<p>The shirts are the same; the favourable number changes with the <b>condition</b>, so read it carefully.</p>
<p><b>Numbers on cards or discs.</b> For cards numbered from a to b, both included, the total is <b>b − a + 1</b>. Cards numbered 11 to 60 are 60 − 11 + 1 = 50 cards, not 49.</p>
<p><b>When an object is not put back,</b> both counts can change. A lot of 20 bulbs has 4 defective, so P(defective) = 4/20 = 1/5. If the bulb drawn is good and is not replaced, 15 of the 19 left are good, so P(next is good) = 15/19.</p>
"""),
("Playing cards", """
<p>Learn the pack in Fig. 3.</p>
<ul>
  <li>52 cards in <b>4 suits</b> of 13: spades ♠ and clubs ♣ are black; hearts ♥ and diamonds ♦ are red.</li>
  <li>Each suit has an ace, the numbers 2 to 10, a jack, a queen and a king.</li>
  <li>Kings, queens and jacks are the <b>face cards</b>: 12 in all, 6 red and 6 black. The <b>ace is not a face card</b>.</li>
</ul>
<p>From a well-shuffled pack, P(ace) = 4/52 = 1/13 and P(not an ace) = 1 − 1/13 = 12/13.</p>
<p><b>Read the joining word.</b> For “a king <b>or</b> a heart”, add and remove the repeated card: 4 + 13 − 1 = 16, because the king of hearts was counted twice; P = 16/52 = 4/13. For “a red king”, both conditions must hold: 2 cards; P = 2/52 = 1/26.</p>
<p><b>Removed cards.</b> If some cards are lost or removed, subtract them from the total <b>and</b> from the favourable cards they belong to. If all the red face cards are removed, 46 cards are left, and the number of hearts is 13 − 3 = 10. So P(heart) = 10/46 = 5/23.</p>
"""),
("Two or three coins", """
<p>When two coins of different values are tossed together, the outcomes are (H, H), (H, T), (T, H), (T, T). (H, T) and (T, H) are <b>different</b>, as the head is on a different coin. For “at least one head” 3 outcomes are favourable, so P = 3/4. Or use the complement (T, T): P = 1 − 1/4 = 3/4.</p>
<p>Three coins, or one coin tossed three times, give 8 outcomes (Fig. 4):</p>
<p class="eq">HHH, HHT, HTH, HTT,<br>THH, THT, TTH, TTT</p>
<table><tr><th>Event</th><th>Favourable outcomes</th><th>P</th></tr>
<tr><td>Exactly two heads</td><td>HHT, HTH, THH</td><td>3/8</td></tr>
<tr><td>At least two heads (2 or 3)</td><td>HHT, HTH, THH, HHH</td><td>4/8 = 1/2</td></tr>
<tr><td>At most two heads (0, 1 or 2)</td><td>all except HHH</td><td>7/8</td></tr>
<tr><td>The same result on all three</td><td>HHH, TTT</td><td>2/8 = 1/4</td></tr></table>
<p><b>“At least two”</b> means two or more; <b>“at most two”</b> means two or fewer.</p>
"""),
("Two dice", """
<p>Throw a blue die and a grey die together. Each number on the first can go with each of the 6 on the second, so there are 6 × 6 = <b>36</b> equally likely outcomes (Fig. 5). Write them as ordered pairs: (1, 4) and (4, 1) are different outcomes.</p>
<ul>
  <li><b>Sum 8:</b> (2, 6), (3, 5), (4, 4), (5, 3), (6, 2), so P = 5/36.</li>
  <li><b>Sum 13:</b> impossible, as the largest sum is 12, so P = 0.</li>
  <li><b>Sum at most 12:</b> certain, so P = 36/36 = 1.</li>
  <li><b>Doublet</b> (the same number on both): 6 outcomes, so P = 6/36 = 1/6. Here (4, 4) is <b>one</b> outcome, not two.</li>
</ul>
<table><tr><th>Sum</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th><th>9</th><th>10</th><th>11</th><th>12</th></tr>
<tr><td><b>Outcomes</b></td><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td></tr></table>
<p>There are 11 possible sums, but the probability of each is <b>not</b> 1/11, because the sums are not equally likely.</p>
"""),
("When outcomes cannot be counted", """
<p>NCERT gives two starred, <b>optional</b> examples in which the outcomes are infinitely many. Instead of counting, we compare lengths or areas.</p>
<ul>
  <li><b>Musical chair.</b> The music may stop at any moment within 2 minutes. The probability that it stops within the first half-minute is (1/2) ÷ 2 = <b>1/4</b>.</li>
  <li><b>Missing helicopter.</b> It has crashed somewhere in a rectangular region of 9 km × 4.5 km = 40.5 km², which contains a lake of 3 km × 2.5 km = 7.5 km². P(it crashed in the lake) = 7.5/40.5 = <b>5/27</b>.</li>
</ul>
"""),
],
"diagrams": [
("die-complement", "One throw of a die: every outcome is either in E or in not E, so the two probabilities add up to 1.", """
<svg viewBox="0 0 520 220" role="img" aria-labelledby="t-die" xmlns="http://www.w3.org/2000/svg">
<title id="t-die">Six faces of a die: 1 to 4 form the event not E, and 5 and 6 form the event E, a number greater than 4</title>
<rect x="12" y="44" width="324" height="104" rx="14" fill="#eef4ff" stroke="#1a3a6b" stroke-width="1.6"/>
<rect x="346" y="44" width="162" height="104" rx="14" fill="#fdf0cf" stroke="#b48a14" stroke-width="1.6"/>
<rect x="26" y="66" width="60" height="60" rx="10" fill="#fff" stroke="#374151" stroke-width="1.8"/><circle cx="56" cy="96" r="5" fill="#1f2937"/>
<rect x="104" y="66" width="60" height="60" rx="10" fill="#fff" stroke="#374151" stroke-width="1.8"/><circle cx="118" cy="80" r="5" fill="#1f2937"/><circle cx="150" cy="112" r="5" fill="#1f2937"/>
<rect x="182" y="66" width="60" height="60" rx="10" fill="#fff" stroke="#374151" stroke-width="1.8"/><circle cx="196" cy="80" r="5" fill="#1f2937"/><circle cx="212" cy="96" r="5" fill="#1f2937"/><circle cx="228" cy="112" r="5" fill="#1f2937"/>
<rect x="260" y="66" width="60" height="60" rx="10" fill="#fff" stroke="#374151" stroke-width="1.8"/><circle cx="274" cy="80" r="5" fill="#1f2937"/><circle cx="306" cy="80" r="5" fill="#1f2937"/><circle cx="274" cy="112" r="5" fill="#1f2937"/><circle cx="306" cy="112" r="5" fill="#1f2937"/>
<rect x="360" y="66" width="60" height="60" rx="10" fill="#fff" stroke="#374151" stroke-width="1.8"/><circle cx="374" cy="80" r="5" fill="#1f2937"/><circle cx="406" cy="80" r="5" fill="#1f2937"/><circle cx="374" cy="112" r="5" fill="#1f2937"/><circle cx="406" cy="112" r="5" fill="#1f2937"/><circle cx="390" cy="96" r="5" fill="#1f2937"/>
<rect x="434" y="66" width="60" height="60" rx="10" fill="#fff" stroke="#374151" stroke-width="1.8"/><circle cx="448" cy="80" r="5" fill="#1f2937"/><circle cx="448" cy="96" r="5" fill="#1f2937"/><circle cx="448" cy="112" r="5" fill="#1f2937"/><circle cx="480" cy="80" r="5" fill="#1f2937"/><circle cx="480" cy="96" r="5" fill="#1f2937"/><circle cx="480" cy="112" r="5" fill="#1f2937"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937" text-anchor="middle">
<text x="174" y="30" font-weight="700" fill="#1a3a6b">not E: a number not greater than 4</text><text x="427" y="30" font-weight="700" fill="#8a6a00">E: greater than 4</text>
<text x="174" y="172">P(not E) = 4/6 = 2/3</text><text x="427" y="172">P(E) = 2/6 = 1/3</text>
<text x="260" y="206" font-weight="700" fill="#237d69">P(E) + P(not E) = 1/3 + 2/3 = 1</text>
</g>
</svg>
"""),
("probability-scale", "The probability scale: an impossible event has probability 0, a sure event has probability 1, and every other event lies between them.", """
<svg viewBox="0 0 540 230" role="img" aria-labelledby="t-ps" xmlns="http://www.w3.org/2000/svg">
<title id="t-ps">Probability scale from 0, impossible, to 1, certain, with examples from one throw of a die</title>
<defs><linearGradient id="g-ps" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fde2dd"/><stop offset=".5" stop-color="#fdf0cf"/><stop offset="1" stop-color="#cfeee3"/></linearGradient></defs>
<rect x="60" y="96" width="420" height="22" fill="url(#g-ps)" stroke="#374151" stroke-width="1.5"/>
<g stroke="#374151" stroke-width="1.8"><line x1="60" y1="88" x2="60" y2="126"/><line x1="130" y1="88" x2="130" y2="126"/><line x1="270" y1="88" x2="270" y2="126"/><line x1="410" y1="88" x2="410" y2="126"/><line x1="480" y1="88" x2="480" y2="126"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<text x="270" y="20" font-size="14" font-weight="700" fill="#1a3a6b">One throw of a die</text>
<text x="60" y="62">getting</text><text x="60" y="79">8</text><text x="130" y="62">getting</text><text x="130" y="79">6</text><text x="270" y="62">an even</text><text x="270" y="79">number</text><text x="410" y="62">not getting</text><text x="410" y="79">6</text><text x="480" y="62">a number</text><text x="480" y="79">less than 7</text>
<g font-size="15" font-weight="700"><text x="60" y="145">0</text><text x="130" y="145">1/6</text><text x="270" y="145">1/2</text><text x="410" y="145">5/6</text><text x="480" y="145">1</text></g>
<g font-weight="700"><text x="60" y="172" fill="#b42318">impossible</text><text x="60" y="189" fill="#b42318">event</text><text x="270" y="172" fill="#8a6a00">even chance</text><text x="480" y="172" fill="#237d69">sure</text><text x="480" y="189" fill="#237d69">event</text></g>
<text x="270" y="217" font-size="14">No event can lie to the left of 0 or to the right of 1.</text>
</g>
</svg>
"""),
("pack-of-cards", "A pack of 52 playing cards. Aces are not face cards.", """
<svg viewBox="0 0 560 330" role="img" aria-labelledby="t-cd" xmlns="http://www.w3.org/2000/svg">
<title id="t-cd">A pack of 52 cards divided into 26 black and 26 red cards and then into four suits of 13 cards</title>
<g fill="none" stroke="#374151" stroke-width="1.6"><path d="M280 46 L280 60 M146 74 L146 60 L414 60 L414 74"/><path d="M146 110 L146 124 M79 138 L79 124 L213 124 L213 138"/><path d="M414 110 L414 124 M347 138 L347 124 L481 124 L481 138"/></g>
<rect x="190" y="10" width="180" height="36" rx="9" fill="#1a3a6b"/><rect x="66" y="74" width="160" height="36" rx="9" fill="#e5e7eb" stroke="#374151" stroke-width="1.5"/><rect x="334" y="74" width="160" height="36" rx="9" fill="#fde2dd" stroke="#b42318" stroke-width="1.5"/>
<rect x="18" y="138" width="122" height="80" rx="9" fill="#fff" stroke="#1f2937" stroke-width="1.5"/><rect x="152" y="138" width="122" height="80" rx="9" fill="#fff" stroke="#1f2937" stroke-width="1.5"/><rect x="286" y="138" width="122" height="80" rx="9" fill="#fff" stroke="#b42318" stroke-width="1.5"/><rect x="420" y="138" width="122" height="80" rx="9" fill="#fff" stroke="#b42318" stroke-width="1.5"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937" text-anchor="middle">
<text x="280" y="33" font-weight="700" fill="#fff">Pack of 52 cards</text><text x="146" y="97" font-weight="700">26 black cards</text><text x="414" y="97" font-weight="700" fill="#b42318">26 red cards</text>
<text x="79" y="166" font-size="24" fill="#1f2937">♠</text><text x="79" y="188" font-weight="700" fill="#1f2937">Spades</text><text x="79" y="207">13 cards</text><text x="213" y="166" font-size="24" fill="#1f2937">♣</text><text x="213" y="188" font-weight="700" fill="#1f2937">Clubs</text><text x="213" y="207">13 cards</text><text x="347" y="166" font-size="24" fill="#b42318">♥</text><text x="347" y="188" font-weight="700" fill="#b42318">Hearts</text><text x="347" y="207">13 cards</text><text x="481" y="166" font-size="24" fill="#b42318">♦</text><text x="481" y="188" font-weight="700" fill="#b42318">Diamonds</text><text x="481" y="207">13 cards</text>
</g>
<rect x="18" y="234" width="524" height="84" rx="9" fill="#fdf0cf" stroke="#b48a14" stroke-width="1.5"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937" text-anchor="middle"><text x="280" y="257">Each suit: ace, 2, 3, 4, 5, 6, 7, 8, 9, 10, jack, queen, king</text><text x="280" y="281" font-weight="700">Face cards: jack, queen, king → 3 × 4 = 12 in the pack</text><text x="280" y="305">4 of each kind: 4 aces, 4 kings, 4 queens, and so on</text></g>
</svg>
"""),
("three-coins", "Tree diagram for three coins: 2 × 2 × 2 = 8 outcomes. The three outcomes with exactly two heads are shaded.", """
<svg viewBox="0 0 500 350" role="img" aria-labelledby="t-ct" xmlns="http://www.w3.org/2000/svg">
<title id="t-ct">Tree diagram for three coins giving the eight outcomes HHH, HHT, HTH, HTT, THH, THT, TTH and TTT</title>
<g stroke="#6b7280" stroke-width="1.5"><line x1="30" y1="184" x2="130" y2="112"/><line x1="30" y1="184" x2="130" y2="256"/><line x1="130" y1="112" x2="230" y2="76"/><line x1="130" y1="112" x2="230" y2="148"/><line x1="130" y1="256" x2="230" y2="220"/><line x1="130" y1="256" x2="230" y2="292"/><line x1="230" y1="76" x2="330" y2="58"/><line x1="230" y1="76" x2="330" y2="94"/><line x1="230" y1="148" x2="330" y2="130"/><line x1="230" y1="148" x2="330" y2="166"/><line x1="230" y1="220" x2="330" y2="202"/><line x1="230" y1="220" x2="330" y2="238"/><line x1="230" y1="292" x2="330" y2="274"/><line x1="230" y1="292" x2="330" y2="310"/></g>
<circle cx="30" cy="184" r="5" fill="#374151"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937" text-anchor="middle">
<g font-weight="700" font-size="13" fill="#1a3a6b"><text x="130" y="24">1st coin</text><text x="230" y="24">2nd coin</text><text x="330" y="24">3rd coin</text><text x="428" y="24">Outcome</text></g>
<circle cx="130" cy="112" r="13" fill="#dbe7fb" stroke="#1a3a6b" stroke-width="1.5"/><text x="130" y="117" font-weight="700">H</text><circle cx="130" cy="256" r="13" fill="#fdf0cf" stroke="#b48a14" stroke-width="1.5"/><text x="130" y="261" font-weight="700">T</text><circle cx="230" cy="76" r="13" fill="#dbe7fb" stroke="#1a3a6b" stroke-width="1.5"/><text x="230" y="81" font-weight="700">H</text><circle cx="230" cy="148" r="13" fill="#fdf0cf" stroke="#b48a14" stroke-width="1.5"/><text x="230" y="153" font-weight="700">T</text><circle cx="230" cy="220" r="13" fill="#dbe7fb" stroke="#1a3a6b" stroke-width="1.5"/><text x="230" y="225" font-weight="700">H</text><circle cx="230" cy="292" r="13" fill="#fdf0cf" stroke="#b48a14" stroke-width="1.5"/><text x="230" y="297" font-weight="700">T</text><circle cx="330" cy="58" r="13" fill="#dbe7fb" stroke="#1a3a6b" stroke-width="1.5"/><text x="330" y="63" font-weight="700">H</text><circle cx="330" cy="94" r="13" fill="#fdf0cf" stroke="#b48a14" stroke-width="1.5"/><text x="330" y="99" font-weight="700">T</text><circle cx="330" cy="130" r="13" fill="#dbe7fb" stroke="#1a3a6b" stroke-width="1.5"/><text x="330" y="135" font-weight="700">H</text><circle cx="330" cy="166" r="13" fill="#fdf0cf" stroke="#b48a14" stroke-width="1.5"/><text x="330" y="171" font-weight="700">T</text><circle cx="330" cy="202" r="13" fill="#dbe7fb" stroke="#1a3a6b" stroke-width="1.5"/><text x="330" y="207" font-weight="700">H</text><circle cx="330" cy="238" r="13" fill="#fdf0cf" stroke="#b48a14" stroke-width="1.5"/><text x="330" y="243" font-weight="700">T</text><circle cx="330" cy="274" r="13" fill="#dbe7fb" stroke="#1a3a6b" stroke-width="1.5"/><text x="330" y="279" font-weight="700">H</text><circle cx="330" cy="310" r="13" fill="#fdf0cf" stroke="#b48a14" stroke-width="1.5"/><text x="330" y="315" font-weight="700">T</text>
<text x="400" y="63" font-weight="700">HHH</text><text x="453" y="63" font-size="13">3 heads</text><rect x="372" y="81" width="112" height="26" rx="6" fill="#dcf3ec" stroke="#237d69" stroke-width="1.4"/><text x="400" y="99" font-weight="700">HHT</text><text x="453" y="99" font-size="13">2 heads</text><rect x="372" y="117" width="112" height="26" rx="6" fill="#dcf3ec" stroke="#237d69" stroke-width="1.4"/><text x="400" y="135" font-weight="700">HTH</text><text x="453" y="135" font-size="13">2 heads</text><text x="400" y="171" font-weight="700">HTT</text><text x="453" y="171" font-size="13">1 head</text><rect x="372" y="189" width="112" height="26" rx="6" fill="#dcf3ec" stroke="#237d69" stroke-width="1.4"/><text x="400" y="207" font-weight="700">THH</text><text x="453" y="207" font-size="13">2 heads</text><text x="400" y="243" font-weight="700">THT</text><text x="453" y="243" font-size="13">1 head</text><text x="400" y="279" font-weight="700">TTH</text><text x="453" y="279" font-size="13">1 head</text><text x="400" y="315" font-weight="700">TTT</text><text x="453" y="315" font-size="13">0 heads</text>
</g>
</svg>
"""),
("two-dice", "The 36 outcomes of two dice. Outcomes with the same sum lie along a slanting line; the doublets lie along the main diagonal.", """
<svg viewBox="0 0 500 372" role="img" aria-labelledby="t-dg" xmlns="http://www.w3.org/2000/svg">
<title id="t-dg">Grid of the 36 outcomes of two dice with the five outcomes whose sum is 8 shaded and the six doublets outlined</title>
<rect x="84" y="72" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="150" y="72" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="216" y="72" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="282" y="72" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="348" y="72" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="414" y="72" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="84" y="112" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="150" y="112" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="216" y="112" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="282" y="112" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="348" y="112" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="414" y="112" width="66" height="40" fill="#f7dfa0" stroke="#9ca3af" stroke-width="1"/><rect x="84" y="152" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="150" y="152" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="216" y="152" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="282" y="152" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="348" y="152" width="66" height="40" fill="#f7dfa0" stroke="#9ca3af" stroke-width="1"/><rect x="414" y="152" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="84" y="192" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="150" y="192" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="216" y="192" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="282" y="192" width="66" height="40" fill="#f7dfa0" stroke="#9ca3af" stroke-width="1"/><rect x="348" y="192" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="414" y="192" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="84" y="232" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="150" y="232" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="216" y="232" width="66" height="40" fill="#f7dfa0" stroke="#9ca3af" stroke-width="1"/><rect x="282" y="232" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="348" y="232" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="414" y="232" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="84" y="272" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="150" y="272" width="66" height="40" fill="#f7dfa0" stroke="#9ca3af" stroke-width="1"/><rect x="216" y="272" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="282" y="272" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="348" y="272" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/><rect x="414" y="272" width="66" height="40" fill="#fff" stroke="#9ca3af" stroke-width="1"/>
<rect x="87" y="75" width="60" height="34" rx="7" fill="none" stroke="#237d69" stroke-width="2"/><rect x="153" y="115" width="60" height="34" rx="7" fill="none" stroke="#237d69" stroke-width="2"/><rect x="219" y="155" width="60" height="34" rx="7" fill="none" stroke="#237d69" stroke-width="2"/><rect x="285" y="195" width="60" height="34" rx="7" fill="none" stroke="#237d69" stroke-width="2"/><rect x="351" y="235" width="60" height="34" rx="7" fill="none" stroke="#237d69" stroke-width="2"/><rect x="417" y="275" width="60" height="34" rx="7" fill="none" stroke="#237d69" stroke-width="2"/>
<rect x="84" y="72" width="396" height="240" fill="none" stroke="#1a3a6b" stroke-width="2"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937" text-anchor="middle">
<text x="282" y="34" font-weight="700">Number on the second die</text><text transform="translate(36 192) rotate(-90)" font-weight="700">Number on the first die</text>
<text x="117" y="60" font-weight="700" fill="#1a3a6b">1</text><text x="68" y="97" font-weight="700" fill="#1a3a6b">1</text><text x="117" y="97">(1, 1)</text><text x="183" y="97">(1, 2)</text><text x="249" y="97">(1, 3)</text><text x="315" y="97">(1, 4)</text><text x="381" y="97">(1, 5)</text><text x="447" y="97">(1, 6)</text><text x="183" y="60" font-weight="700" fill="#1a3a6b">2</text><text x="68" y="137" font-weight="700" fill="#1a3a6b">2</text><text x="117" y="137">(2, 1)</text><text x="183" y="137">(2, 2)</text><text x="249" y="137">(2, 3)</text><text x="315" y="137">(2, 4)</text><text x="381" y="137">(2, 5)</text><text x="447" y="137">(2, 6)</text><text x="249" y="60" font-weight="700" fill="#1a3a6b">3</text><text x="68" y="177" font-weight="700" fill="#1a3a6b">3</text><text x="117" y="177">(3, 1)</text><text x="183" y="177">(3, 2)</text><text x="249" y="177">(3, 3)</text><text x="315" y="177">(3, 4)</text><text x="381" y="177">(3, 5)</text><text x="447" y="177">(3, 6)</text><text x="315" y="60" font-weight="700" fill="#1a3a6b">4</text><text x="68" y="217" font-weight="700" fill="#1a3a6b">4</text><text x="117" y="217">(4, 1)</text><text x="183" y="217">(4, 2)</text><text x="249" y="217">(4, 3)</text><text x="315" y="217">(4, 4)</text><text x="381" y="217">(4, 5)</text><text x="447" y="217">(4, 6)</text><text x="381" y="60" font-weight="700" fill="#1a3a6b">5</text><text x="68" y="257" font-weight="700" fill="#1a3a6b">5</text><text x="117" y="257">(5, 1)</text><text x="183" y="257">(5, 2)</text><text x="249" y="257">(5, 3)</text><text x="315" y="257">(5, 4)</text><text x="381" y="257">(5, 5)</text><text x="447" y="257">(5, 6)</text><text x="447" y="60" font-weight="700" fill="#1a3a6b">6</text><text x="68" y="297" font-weight="700" fill="#1a3a6b">6</text><text x="117" y="297">(6, 1)</text><text x="183" y="297">(6, 2)</text><text x="249" y="297">(6, 3)</text><text x="315" y="297">(6, 4)</text><text x="381" y="297">(6, 5)</text><text x="447" y="297">(6, 6)</text>
</g>
<rect x="84" y="336" width="26" height="18" fill="#f7dfa0" stroke="#9ca3af"/><rect x="290" y="336" width="26" height="18" rx="5" fill="#fff" stroke="#237d69" stroke-width="2"/><g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937"><text x="118" y="350">sum 8: 5 outcomes</text><text x="324" y="350">doublets: 6 outcomes</text></g>
</svg>
"""),
],
"formulas": [
("Probability of an event E", "P(E) = favourable outcomes / all possible outcomes", "Die, even number: 3/6 = 1/2"),
("Equally likely outcomes", "each has the same chance of occurring", "H and T of a fair coin"),
("Elementary event", "an event with only one outcome", "Getting 5 on a die: P = 1/6"),
("Sum of elementary events", "sum of all their probabilities = 1", "1/6 × 6 = 1"),
("Complementary events", "P(not E) = 1 − P(E)", "P(E) = 0.62 : P(not E) = 0.38"),
("Impossible event", "P(E) = 0", "Getting 8 on a die"),
("Sure (certain) event", "P(E) = 1", "A number less than 7 on a die"),
("Limits of probability", "0 ≤ P(E) ≤ 1", "4/3 and −1.5 are not possible"),
("Coins", "2, 4, 8 outcomes for 1, 2, 3 coins", "Two coins: HH, HT, TH, TT"),
("Two dice", "6 × 6 = 36 outcomes", "Sum 8: 5/36"),
("Cards numbered a to b", "total = b − a + 1", "11 to 60 : 50 cards"),
],
"worked": [
("A letter is chosen at random from the letters of the word MATHEMATICS. Find the probability that it is a vowel. (1 mark)", """
<p class="ans">The word has 11 letters. The vowels are A, E, A, I, which is 4 letters. P(vowel) = <b>4/11</b>.</p>
"""),
("Assertion (A): When two fair coins are tossed together, the probability of getting exactly one head is 1/3. Reason (R): P(E) = favourable outcomes / all possible outcomes, when the outcomes are equally likely. Choose: (a) both true and R explains A; (b) both true but R does not explain A; (c) A true, R false; (d) A false, R true. (1 mark)", """
<ol>
<li>The equally likely outcomes are HH, HT, TH, TT. Exactly one head: HT and TH, so P = 2/4 = 1/2, not 1/3. A is false.</li>
<li>“0 heads, 1 head, 2 heads” are three results, but they are not equally likely. R is the correct definition.</li>
</ol>
<p class="ans"><b>(d) A is false but R is true.</b></p>
"""),
("Two dice are thrown together. Find the probability that the product of the numbers on them is 12. (2 marks)", """
<ol>
<li>Total number of outcomes = 6 × 6 = 36.</li>
<li>Favourable outcomes: (2, 6), (3, 4), (4, 3), (6, 2), which is 4 outcomes.</li>
</ol>
<p class="ans"><b>P(product 12) = 4/36 = 1/9.</b></p>
"""),
("All the black kings and black queens are removed from a pack of 52 cards, and the rest are shuffled well. One card is drawn at random. Find the probability that it is (i) a face card, (ii) a red card, (iii) a king. (3 marks)", """
<ol>
<li>Cards removed = 2 black kings + 2 black queens = 4. Cards left = 52 − 4 = 48.</li>
<li><b>(i)</b> Face cards left = 12 − 4 = 8. P(face card) = 8/48 = <b>1/6</b>.</li>
<li><b>(ii)</b> No red card was removed, so there are 26. P(red card) = 26/48 = <b>13/24</b>.</li>
<li><b>(iii)</b> Only the 2 red kings are left. P(king) = 2/48 = <b>1/24</b>.</li>
</ol>
<p class="ans"><b>(i) 1/6 (ii) 13/24 (iii) 1/24</b></p>
"""),
("Cards numbered 11 to 60 are put in a box and mixed well. One card is drawn at random. Find the probability that the number on it is (i) a perfect square, (ii) divisible by 7, (iii) a prime number. (3 marks)", """
<ol>
<li>Total number of cards = 60 − 11 + 1 = 50.</li>
<li><b>(i)</b> Perfect squares: 16, 25, 36, 49, which is 4 numbers. P = 4/50 = <b>2/25</b>.</li>
<li><b>(ii)</b> Divisible by 7: 14, 21, 28, 35, 42, 49, 56, which is 7 numbers. P = <b>7/50</b>.</li>
<li><b>(iii)</b> Primes: 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, which is 13 numbers. P = <b>13/50</b>.</li>
</ol>
<p class="ans"><b>(i) 2/25 (ii) 7/50 (iii) 13/50</b></p>
"""),
("A bag contains 24 balls, of which x are white. If 12 more white balls are put in the bag, the probability of drawing a white ball becomes double what it was. Find x. (3 marks)", """
<ol>
<li>At first, P(white) = x/24.</li>
<li>After adding 12 white balls there are x + 12 white balls out of 24 + 12 = 36. P(white) = (x + 12)/36.</li>
<li>By the condition, (x + 12)/36 = 2 × x/24 = x/12.</li>
<li>Multiply both sides by 36: x + 12 = 3x ⇒ 2x = 12 ⇒ x = 6.</li>
</ol>
<p class="ans"><b>x = 6.</b> (Check: first 6/24 = 1/4, then 18/36 = 1/2, which is double.)</p>
"""),
("Two different dice are thrown together. Find the probability that (i) the sum is 9, (ii) the sum is a prime number, (iii) a doublet appears, (iv) 5 appears on at least one die, (v) the sum is at least 10. (5 marks)", """
<p>Total number of outcomes = 6 × 6 = 36.</p>
<ol>
<li><b>(i)</b> Sum 9: (3, 6), (4, 5), (5, 4), (6, 3), which is 4 outcomes. P = 4/36 = <b>1/9</b>.</li>
<li><b>(ii)</b> Prime sums are 2, 3, 5, 7, 11, with 1 + 2 + 4 + 6 + 2 = 15 outcomes:
<ul><li>sum 2: (1, 1); sum 3: (1, 2), (2, 1)</li><li>sum 5: (1, 4), (2, 3), (3, 2), (4, 1)</li><li>sum 7: (1, 6), (2, 5), (3, 4), (4, 3), (5, 2), (6, 1)</li><li>sum 11: (5, 6), (6, 5)</li></ul>
P = 15/36 = <b>5/12</b>.</li>
<li><b>(iii)</b> Doublets: (1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6). P = 6/36 = <b>1/6</b>.</li>
<li><b>(iv)</b> 5 on the first die: 6 outcomes; 5 on the second: 6 outcomes; (5, 5) is in both lists. Number = 6 + 6 − 1 = 11. P = <b>11/36</b>.</li>
<li><b>(v)</b> Sum 10, 11 or 12: (4, 6), (5, 5), (6, 4), (5, 6), (6, 5), (6, 6), which is 6 outcomes. P = 6/36 = <b>1/6</b>.</li>
</ol>
<p class="ans"><b>(i) 1/9 (ii) 5/12 (iii) 1/6 (iv) 11/36 (v) 1/6</b></p>
"""),
("Case study. At a school fair, a spinner is divided into 12 equal sectors numbered 1 to 12, and the arrow is equally likely to stop in any sector. Rohit wins if it stops at a factor of 12. Meera wins if it stops at a multiple of 3. (i) Find the probability that it stops at a multiple of 5. (ii) Find the probability that it does not stop at a multiple of 5. (iii) Who has the better chance of winning? Give reasons. OR Find the probability that neither Rohit nor Meera wins. (4 marks: 1 + 1 + 2)", """
<ol>
<li><b>(i)</b> Total outcomes = 12. Multiples of 5: 5, 10. P = 2/12 = <b>1/6</b>.</li>
<li><b>(ii)</b> P(not a multiple of 5) = 1 − 1/6 = <b>5/6</b>.</li>
<li><b>(iii)</b> Factors of 12: 1, 2, 3, 4, 6, 12, so P(Rohit wins) = 6/12 = 1/2. Multiples of 3: 3, 6, 9, 12, so P(Meera wins) = 4/12 = 1/3. Since 1/2 &gt; 1/3, <b>Rohit has the better chance</b>.</li>
<li><b>OR</b> At least one of them wins at 1, 2, 3, 4, 6, 9, 12. The numbers left are 5, 7, 8, 10, 11, which is 5 outcomes. P(neither wins) = <b>5/12</b>.</li>
</ol>
<p class="ans"><b>(i) 1/6 (ii) 5/6 (iii) Rohit, as 1/2 &gt; 1/3 OR 5/12</b></p>
"""),
],
"mistakes": [
("Treating unequal outcomes as equally likely", "4 red balls and 1 blue ball: two colours, so P(blue) = 1/2.", "Count the balls, not the colours: P(blue) = 1/5."),
("Leaving out reversed pairs", "Two dice, sum 9: (3, 6), (4, 5), so P = 2/36.", "(3, 6), (4, 5), (5, 4), (6, 3): P = 4/36 = 1/9."),
("Keeping 52 after cards are removed", "4 black cards removed; P(red card) = 26/52.", "The total is now 48: P(red card) = 26/48 = 13/24."),
("Counting aces as face cards", "Face cards = 16.", "Face cards are kings, queens and jacks only: 12."),
("Wrong total for numbered cards", "Cards 11 to 60: 60 − 11 = 49 cards.", "60 − 11 + 1 = 50 cards."),
("Confusing “at least” and “at most”", "At least two heads with three coins: 3/8.", "At least two means 2 or 3 heads: 4/8 = 1/2."),
("Taking 1 as a prime number", "Primes on a die: 1, 2, 3, 5, so P = 4/6.", "1 is neither prime nor composite. Primes: 2, 3, 5, so P = 3/6 = 1/2."),
],
"revision": [
"P(E) = number of favourable outcomes ÷ number of all possible outcomes.",
"The formula works only when the outcomes are equally likely.",
"Theoretical probability needs no experiment; experimental probability comes from actual trials.",
"0 ≤ P(E) ≤ 1: a probability is never negative and never more than 1.",
"Impossible event: P = 0. Sure event: P = 1.",
"P(E) + P(not E) = 1, so P(not E) = 1 − P(E).",
"An elementary event has one outcome; the probabilities of all elementary events add up to 1.",
"One coin: 2 outcomes; two coins: 4; three coins: 8.",
"Two dice: 36 outcomes; (1, 4) and (4, 1) are different, but (4, 4) is only one.",
"Sum of two dice: 7 is the most likely (6/36); 2 and 12 are the least likely (1/36 each).",
"Doublets on two dice: 6 outcomes, P = 1/6.",
"52 cards = 4 suits × 13; 26 red (hearts, diamonds) and 26 black (spades, clubs).",
"Face cards: 12 (kings, queens, jacks). Aces: 4, and they are not face cards.",
"Cards removed or lost: change the total and, if needed, the favourable number.",
"Cards numbered a to b: total = b − a + 1.",
"At least two = two or more; at most two = two or fewer. 1 is not a prime number.",
],
"practice": [
("chapters/statistics-probability-10.html", "Statistics and Probability chapter quiz"),
("virtual-labs/mathematics/15-probability-dice-coin-laboratory.html", "Virtual lab: probability with dice and coins"),
("cbse-class-10-maths-standard-mock-tests.html", "Class 10 Mathematics Standard mock tests"),
("cbse-class-10-maths-basic-mock-tests.html", "Class 10 Mathematics Basic mock tests"),
("formula-board/", "Formula Board revision cards"),
],
}
