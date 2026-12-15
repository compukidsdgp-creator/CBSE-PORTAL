"""Class 10 Mathematics — Chapter 13: Statistics (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "statistics",
"class": "10", "subject": "Mathematics", "subject_slug": "maths", "number": 13,
"title": "Statistics",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit VII · Statistics and Probability",
"description": "CBSE Class 10 Maths Chapter 13 notes: mean of grouped data by the direct, assumed mean and step-deviation methods, mode and median of grouped data, cumulative frequency and missing frequencies — with diagrams, solved board questions and common mistakes.",
"glance": """
<p>You already know the mean, median and mode of raw data from earlier classes. This chapter finds the same three averages when the data is <b>grouped into class intervals</b>. The original values are no longer visible, so each formula gives a careful <b>estimate</b>. The mean has three methods that all give the same answer; the median and the mode have one formula each. Statistics and Probability together carry 11 marks, and the syllabus is the same for Standard and Basic. Data with two modes is not asked.</p>
<ul>
  <li>Mean by the step-deviation (or any) method from a neat table.</li>
  <li>Median of grouped data, which needs a cumulative frequency column.</li>
  <li>Mode of grouped data from the modal class.</li>
  <li>Finding one or two <b>missing frequencies</b> when the mean or median is given.</li>
  <li>One-mark questions on the modal class, the median class and 3 Median = Mode + 2 Mean.</li>
</ul>
""",
"concepts": [
("From raw data to grouped data", """
<p>If observations x₁, x₂, …, xₙ occur f₁, f₂, …, fₙ times, their mean is the total of all the values divided by the number of values:</p>
<p class="eq">x̄ = (f₁x₁ + f₂x₂ + … + fₙxₙ) / (f₁ + f₂ + … + fₙ)<br>x̄ = Σfᵢxᵢ / Σfᵢ</p>
<p>The symbol Σ (sigma) means “add up all of these”. Long lists are condensed into a <b>grouped frequency distribution</b>. The marks of 30 students, used all through this chapter, look like this:</p>
<table><tr><th>Marks</th><th>10–25</th><th>25–40</th><th>40–55</th><th>55–70</th><th>70–85</th><th>85–100</th></tr>
<tr><td><b>Students</b></td><td>2</td><td>3</td><td>7</td><td>6</td><td>6</td><td>6</td></tr></table>
<p>By convention, an observation equal to an <b>upper limit</b> goes into the <b>next</b> class: a student with exactly 40 marks is counted in 40–55, not in 25–40.</p>
<p>Individual marks are no longer visible, so we assume that the frequency of a class is <b>centred at its mid-point</b>, called the <b>class mark</b>:</p>
<p class="eq">xᵢ = (upper limit + lower limit) / 2</p>
"""),
("Mean by the direct method", """
<p>Find each class mark xᵢ, multiply by its frequency, and use x̄ = Σfᵢxᵢ / Σfᵢ.</p>
<table><tr><th>Marks</th><th>fᵢ</th><th>xᵢ</th><th>fᵢxᵢ</th></tr>
<tr><td>10–25</td><td>2</td><td>17.5</td><td>35</td></tr>
<tr><td>25–40</td><td>3</td><td>32.5</td><td>97.5</td></tr>
<tr><td>40–55</td><td>7</td><td>47.5</td><td>332.5</td></tr>
<tr><td>55–70</td><td>6</td><td>62.5</td><td>375</td></tr>
<tr><td>70–85</td><td>6</td><td>77.5</td><td>465</td></tr>
<tr><td>85–100</td><td>6</td><td>92.5</td><td>555</td></tr>
<tr><td><b>Total</b></td><td><b>30</b></td><td></td><td><b>1860</b></td></tr></table>
<p class="eq">x̄ = 1860 / 30 = 62</p>
<p>In the NCERT example, the exact marks of these 30 students are also given, and their true mean is 59.3. The grouped mean, 62, is only <b>approximate</b> because of the mid-point assumption.</p>
"""),
("Mean by the assumed mean method", """
<p>When xᵢ and fᵢ are large, the products are slow to work out. So we make the xᵢ smaller by subtracting a fixed number a from each. Choose a to be one of the class marks near the middle; it is the <b>assumed mean</b>. The difference dᵢ = xᵢ − a is the <b>deviation</b>.</p>
<p>Why it works: the mean of the deviations is d̄ = Σfᵢdᵢ/Σfᵢ = Σfᵢ(xᵢ − a)/Σfᵢ = Σfᵢxᵢ/Σfᵢ − aΣfᵢ/Σfᵢ = x̄ − a. Therefore</p>
<p class="eq">x̄ = a + Σfᵢdᵢ / Σfᵢ,   where dᵢ = xᵢ − a</p>
<p>With a = 47.5, the deviations are −30, −15, 0, 15, 30, 45 and fᵢdᵢ = −60, −45, 0, 90, 180, 270, so Σfᵢdᵢ = 435. Then x̄ = 47.5 + 435/30 = 47.5 + 14.5 = <b>62</b>, as before. Any other choice of a gives the same mean.</p>
"""),
("Mean by the step-deviation method", """
<p>All the deviations above are multiples of 15, the class size h. Dividing by h makes them smaller still (Fig. 1). If uᵢ = (xᵢ − a)/h, then dᵢ = huᵢ, and the assumed mean formula becomes</p>
<p class="eq">x̄ = a + h × (Σfᵢuᵢ / Σfᵢ)<br>where uᵢ = (xᵢ − a)/h</p>
<table><tr><th>Marks</th><th>fᵢ</th><th>xᵢ</th><th>uᵢ</th><th>fᵢuᵢ</th></tr>
<tr><td>10–25</td><td>2</td><td>17.5</td><td>−2</td><td>−4</td></tr>
<tr><td>25–40</td><td>3</td><td>32.5</td><td>−1</td><td>−3</td></tr>
<tr><td>40–55</td><td>7</td><td>47.5</td><td>0</td><td>0</td></tr>
<tr><td>55–70</td><td>6</td><td>62.5</td><td>1</td><td>6</td></tr>
<tr><td>70–85</td><td>6</td><td>77.5</td><td>2</td><td>12</td></tr>
<tr><td>85–100</td><td>6</td><td>92.5</td><td>3</td><td>18</td></tr>
<tr><td><b>Total</b></td><td><b>30</b></td><td></td><td></td><td><b>29</b></td></tr></table>
<p class="eq">x̄ = 47.5 + 15 × 29/30<br>= 47.5 + 14.5 = 62</p>
<ul>
  <li><b>All three methods give the same mean</b>. Use the direct method for small numbers and step-deviation for large ones.</li>
  <li><b>Unequal classes:</b> the mean can still be found. Step-deviation works if the dᵢ have a common factor; take h as that factor. For example, wickets taken by 45 bowlers in the classes 20–60, 60–100, 100–150, 150–250, 250–350, 350–450, with frequencies 7, 5, 16, 12, 2, 3, have a mean of 6880/45 ≈ 152.89.</li>
</ul>
"""),
("Mode of grouped data", """
<p>The <b>mode</b> is the observation that occurs most often. For the raw list 2, 6, 4, 5, 0, 2, 1, 3, 2, 3 the mode is 2, which appears three times. In grouped data we can see only the class with the highest frequency, called the <b>modal class</b>. The mode lies somewhere inside it and is given by</p>
<p class="eq">Mode = l + [(f₁−f₀) / (2f₁−f₀−f₂)] × h</p>
<ul>
  <li>l = lower limit of the modal class; h = class size (all classes of equal size);</li>
  <li>f₁ = frequency of the modal class; f₀ = frequency of the class <b>before</b> it; f₂ = frequency of the class <b>after</b> it.</li>
</ul>
<p>For the marks data the highest frequency is 7, so the modal class is 40–55, with l = 40, h = 15, f₁ = 7, f₀ = 3, f₂ = 6:</p>
<p class="eq">Mode = 40 + [(7 − 3) / (14 − 3 − 6)] × 15<br>= 40 + (4/5) × 15 = 52</p>
<p><b>Sense of the formula.</b> The denominator is (f₁ − f₀) + (f₁ − f₂). So the mode divides the modal class in the ratio (f₁ − f₀) : (f₁ − f₂) and is pulled towards the neighbour with the <b>larger</b> frequency. Here the ratio is 4 : 1, so 52 lies close to 55 (Fig. 2). If f₀ = f₂, the mode is exactly the class mark.</p>
<p>The students scored 62 on average, but marks near 52 were the most common. The mode can be less than, equal to or greater than the mean. If the modal class is the first class, take f₀ = 0; if it is the last, take f₂ = 0.</p>
"""),
("Cumulative frequency", """
<p>The <b>median</b> is the middle value when the data is arranged in order. For n ungrouped observations it is the ((n + 1)/2)th one if n is odd, and the average of the (n/2)th and (n/2 + 1)th if n is even. To locate it in a table we need a running total.</p>
<p>The <b>cumulative frequency (cf)</b> of a class is its own frequency plus the frequencies of all the classes before it. The marks data can be written as a cumulative frequency distribution in two ways:</p>
<table><tr><th>Less than type</th><th>cf</th><th>More than type</th><th>cf</th></tr>
<tr><td>Less than 25</td><td>2</td><td>More than or equal to 10</td><td>30</td></tr>
<tr><td>Less than 40</td><td>2 + 3 = 5</td><td>More than or equal to 25</td><td>30 − 2 = 28</td></tr>
<tr><td>Less than 55</td><td>5 + 7 = 12</td><td>More than or equal to 40</td><td>28 − 3 = 25</td></tr>
<tr><td>Less than 70</td><td>12 + 6 = 18</td><td>More than or equal to 55</td><td>25 − 7 = 18</td></tr>
<tr><td>Less than 85</td><td>18 + 6 = 24</td><td>More than or equal to 70</td><td>18 − 6 = 12</td></tr>
<tr><td>Less than 100</td><td>24 + 6 = 30</td><td>More than or equal to 85</td><td>12 − 6 = 6</td></tr></table>
<p>Less than type uses <b>upper</b> limits; more than type uses <b>lower</b> limits. Questions often give one of these tables, and then you must <b>subtract neighbouring values</b> to get back the ordinary frequencies before using any formula.</p>
"""),
("Median of grouped data", """
<p>Find n = Σfᵢ and n/2. The <b>median class</b> is the first class whose cumulative frequency is <b>greater than n/2</b>. Then</p>
<p class="eq">Median = l + [(n/2 − cf) / f] × h</p>
<ul>
  <li>l = lower limit of the median class; h = class size;</li>
  <li>cf = cumulative frequency of the class <b>before</b> the median class;</li>
  <li>f = frequency of the median class itself.</li>
</ul>
<p>For the marks data, n/2 = 15. The cumulative frequencies are 2, 5, 12, 18, 24, 30, and the first one greater than 15 is 18, so the median class is 55–70 with l = 55, cf = 12, f = 6, h = 15:</p>
<p class="eq">Median = 55 + [(15 − 12) / 6] × 15<br>= 55 + 7.5 = 62.5</p>
<p>So about half the students scored less than 62.5.</p>
<p><b>Sense of the formula.</b> Before the class begins, 12 students are already counted, so we need 3 more out of the 6 in this class. Assuming those 6 are spread evenly, we go 3/6 of the way across the class (Fig. 3).</p>
"""),
("Inclusive classes must be made continuous", """
<p>The median and mode formulas need <b>continuous</b> classes, where each upper limit is the next lower limit. Classes such as 118–126, 127–135, 136–144 have a gap of 1. Subtract half the gap (0.5) from every lower limit and add it to every upper limit: 117.5–126.5, 126.5–135.5, 135.5–144.5, and so on. Now l ends in .5 and h = 9, not 8.</p>
<p>For the <b>mean</b> this change is not necessary, because the class marks stay the same: (118 + 126)/2 = (117.5 + 126.5)/2 = 122.</p>
"""),
("Finding missing frequencies", """
<p>Put the unknown in the table as x (or f, k) and treat the given average as an equation.</p>
<ul>
  <li><b>Mean given, one unknown:</b> Σfᵢxᵢ = x̄ × Σfᵢ gives a linear equation.</li>
  <li><b>Median and total given, two unknowns x and y:</b> the total gives x + y. The median tells you the median class, and the median formula gives the second equation, usually in x alone.</li>
</ul>
<p>In the second type, use the given median to pick the class: with classes 400–500, 500–600, …, a median of 525 makes 500–600 the median class. A frequency must be a whole number that is not negative, so a fraction or a minus sign means there is a slip in the working.</p>
"""),
("Which average should be used?", """
<ul>
  <li><b>Mean</b> uses every observation, so it is the most common choice and is best for comparing groups. But a few very large or very small values can pull it away from the rest.</li>
  <li><b>Median</b> is not affected by extreme values. It suits typical wages or output of workers, where a few values may be unusually high.</li>
  <li><b>Mode</b> suits “most frequent” or “most popular”, such as the most-watched programme.</li>
</ul>
<p>The three are connected by an <b>empirical relation</b>, one found from experience rather than proved:</p>
<p class="eq">3 Median = Mode + 2 Mean</p>
<p>It is only approximate for real data, so use it <b>only when the question gives two of the averages</b> and asks for the third. If a frequency table is given, use the proper formula. For the marks data the relation would predict a mode of 3(62.5) − 2(62) = 63.5, while the mode formula gives 52.</p>
"""),
],
"diagrams": [
("step-deviation", "Step-deviation in pictures: subtract a = 47.5 and then divide by h = 15. The class marks become small whole numbers.", """
<svg viewBox="0 0 560 290" role="img" aria-labelledby="t-sd" xmlns="http://www.w3.org/2000/svg">
<title id="t-sd">Class marks 17.5 to 92.5 changed to deviations minus 30 to 45 and then to step deviations minus 2 to 3</title>
<defs><marker id="ar-sd" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#c2410c"/></marker></defs>
<rect x="254" y="36" width="52" height="204" rx="10" fill="#fff4d6" stroke="#c9a227" stroke-width="1.4"/>
<g stroke="#374151" stroke-width="1.6"><line x1="96" y1="64" x2="536" y2="64"/><line x1="96" y1="138" x2="536" y2="138"/><line x1="96" y1="212" x2="536" y2="212"/></g>
<g fill="#1a3a6b">
<circle cx="120" cy="64" r="4.5"/><circle cx="200" cy="64" r="4.5"/><circle cx="280" cy="64" r="4.5"/><circle cx="360" cy="64" r="4.5"/><circle cx="440" cy="64" r="4.5"/><circle cx="520" cy="64" r="4.5"/>
<circle cx="120" cy="138" r="4.5"/><circle cx="200" cy="138" r="4.5"/><circle cx="280" cy="138" r="4.5"/><circle cx="360" cy="138" r="4.5"/><circle cx="440" cy="138" r="4.5"/><circle cx="520" cy="138" r="4.5"/>
<circle cx="120" cy="212" r="4.5"/><circle cx="200" cy="212" r="4.5"/><circle cx="280" cy="212" r="4.5"/><circle cx="360" cy="212" r="4.5"/><circle cx="440" cy="212" r="4.5"/><circle cx="520" cy="212" r="4.5"/>
</g>
<g stroke="#c2410c" stroke-width="1.8" marker-end="url(#ar-sd)"><line x1="36" y1="76" x2="36" y2="122"/><line x1="36" y1="150" x2="36" y2="196"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937" text-anchor="middle">
<g font-weight="700" fill="#1a3a6b"><text x="36" y="68">xᵢ</text><text x="36" y="142">dᵢ</text><text x="36" y="217">uᵢ</text></g>
<text x="120" y="52">17.5</text><text x="200" y="52">32.5</text><text x="280" y="52">47.5</text><text x="360" y="52">62.5</text><text x="440" y="52">77.5</text><text x="520" y="52">92.5</text>
<text x="120" y="126">−30</text><text x="200" y="126">−15</text><text x="280" y="126">0</text><text x="360" y="126">15</text><text x="440" y="126">30</text><text x="520" y="126">45</text>
<text x="120" y="200">−2</text><text x="200" y="200">−1</text><text x="280" y="200">0</text><text x="360" y="200">1</text><text x="440" y="200">2</text><text x="520" y="200">3</text>
<g font-size="13" font-weight="700" fill="#c2410c" text-anchor="start"><text x="46" y="103">− 47.5</text><text x="46" y="177">÷ 15</text></g>
<text x="280" y="24" font-size="13" font-weight="700" fill="#8a6a00">assumed mean a</text>
<text x="280" y="270" font-size="14">Going back: xᵢ = a + huᵢ, so x̄ = a + h × (Σfᵢuᵢ / Σfᵢ)</text>
</g>
</svg>
"""),
("mode-histogram", "Why the mode formula works: the two crossing lines divide the modal class 40–55 in the ratio (f₁ − f₀) : (f₁ − f₂) = 4 : 1, giving mode = 52.", """
<svg viewBox="0 0 540 372" role="img" aria-labelledby="t-mh" xmlns="http://www.w3.org/2000/svg">
<title id="t-mh">Histogram of marks of 30 students with the modal class 40 to 55 and the mode 52 marked</title>
<g stroke="#1a3a6b" stroke-width="1.5">
<rect x="90" y="230" width="68" height="60" fill="#dbe7fb"/><rect x="158" y="200" width="68" height="90" fill="#dbe7fb"/>
<rect x="226" y="80" width="68" height="210" fill="#f7dfa0"/>
<rect x="294" y="110" width="68" height="180" fill="#dbe7fb"/><rect x="362" y="110" width="68" height="180" fill="#dbe7fb"/><rect x="430" y="110" width="68" height="180" fill="#dbe7fb"/>
</g>
<path d="M56 40 L56 290 L64 290 L69 282 L77 298 L82 290 L520 290" fill="none" stroke="#374151" stroke-width="1.6"/>
<g stroke="#374151" stroke-width="1.2"><line x1="51" y1="260" x2="56" y2="260"/><line x1="51" y1="230" x2="56" y2="230"/><line x1="51" y1="200" x2="56" y2="200"/><line x1="51" y1="170" x2="56" y2="170"/><line x1="51" y1="140" x2="56" y2="140"/><line x1="51" y1="110" x2="56" y2="110"/><line x1="51" y1="80" x2="56" y2="80"/></g>
<g stroke="#b42318" stroke-width="1.8"><line x1="226" y1="80" x2="294" y2="110"/><line x1="294" y1="80" x2="226" y2="200"/><line x1="280.4" y1="104" x2="280.4" y2="318" stroke-dasharray="5 4"/></g>
<circle cx="280.4" cy="104" r="3.8" fill="#b42318"/>
<g stroke="#237d69" stroke-width="1.5"><line x1="214" y1="80" x2="214" y2="200"/><line x1="209" y1="80" x2="222" y2="80"/><line x1="209" y1="199" x2="219" y2="199"/><line x1="306" y1="80" x2="306" y2="110"/><line x1="298" y1="80" x2="311" y2="80"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<g text-anchor="end"><text x="47" y="295">0</text><text x="47" y="264">1</text><text x="47" y="234">2</text><text x="47" y="204">3</text><text x="47" y="174">4</text><text x="47" y="144">5</text><text x="47" y="114">6</text><text x="47" y="84">7</text></g>
<g text-anchor="middle"><text x="90" y="308">10</text><text x="158" y="308">25</text><text x="226" y="308">40</text><text x="301" y="308">55</text><text x="362" y="308">70</text><text x="430" y="308">85</text><text x="498" y="308">100</text>
<text x="124" y="222">2</text><text x="192" y="192">3 = f₀</text><text x="260" y="70" font-weight="700">7 = f₁</text><text x="328" y="132">6 = f₂</text><text x="396" y="132">6</text><text x="464" y="132">6</text>
<text x="280" y="338" font-weight="700" fill="#b42318" font-size="14">mode = 52</text><text x="300" y="362">Marks</text></g>
<text x="20" y="28" font-weight="700">Number of students</text>
<g fill="#237d69" font-weight="700"><text x="202" y="140" text-anchor="end">f₁ − f₀ = 4</text><text x="318" y="98">f₁ − f₂ = 1</text></g>
</g>
</svg>
"""),
("median-class", "Why the median formula works: 12 students are counted before the median class, so the 15th position lies 3/6 of the way across 55–70.", """
<svg viewBox="0 0 540 300" role="img" aria-labelledby="t-mc" xmlns="http://www.w3.org/2000/svg">
<title id="t-mc">Cumulative frequency scale from 12 to 18 matched with the marks scale from 55 to 70, showing the median 62.5</title>
<defs><marker id="ar-mc" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="#237d69"/></marker></defs>
<rect x="90" y="100" width="360" height="84" fill="#eef4ff" stroke="#1a3a6b" stroke-width="1.6"/>
<rect x="90" y="100" width="180" height="84" fill="#f7dfa0" stroke="#1a3a6b" stroke-width="1.6"/>
<g stroke="#1a3a6b" stroke-width="1.1" stroke-dasharray="3 3"><line x1="150" y1="100" x2="150" y2="184"/><line x1="210" y1="100" x2="210" y2="184"/><line x1="330" y1="100" x2="330" y2="184"/><line x1="390" y1="100" x2="390" y2="184"/></g>
<line x1="270" y1="92" x2="270" y2="216" stroke="#b42318" stroke-width="2.2"/>
<g stroke="#237d69" stroke-width="1.5" marker-start="url(#ar-mc)" marker-end="url(#ar-mc)"><line x1="92" y1="244" x2="268" y2="244"/><line x1="92" y1="270" x2="448" y2="270"/></g>
<g stroke="#9ca3af" stroke-width="1"><line x1="90" y1="212" x2="90" y2="276"/><line x1="270" y1="226" x2="270" y2="250"/><line x1="450" y1="212" x2="450" y2="276"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<text x="270" y="22" font-size="14" font-weight="700">Median class 55–70: f = 6 students, h = 15 marks</text>
<text x="270" y="60" font-weight="700" fill="#b42318">n/2 = 15</text>
<text x="90" y="60" font-weight="700">cf = 12</text><text x="450" y="60" font-weight="700">cf = 18</text>
<text x="90" y="88">12</text><text x="150" y="88">13</text><text x="210" y="88">14</text><text x="270" y="88" fill="#b42318" font-weight="700">15</text><text x="330" y="88">16</text><text x="390" y="88">17</text><text x="450" y="88">18</text>
<text x="120" y="147">1</text><text x="180" y="147">1</text><text x="240" y="147">1</text><text x="300" y="147">1</text><text x="360" y="147">1</text><text x="420" y="147">1</text>
<text x="90" y="204" font-weight="700">l = 55</text><text x="450" y="204" font-weight="700">70</text><text x="330" y="208" fill="#b42318" font-weight="700">median = 62.5</text>
<g fill="#237d69" font-weight="700"><text x="180" y="236">(3/6) × 15 = 7.5</text><text x="270" y="290">h = 15</text></g>
</g>
</svg>
"""),
("choose-formula", "Flowchart for the exam: decide which average is asked, then build exactly the columns that formula needs.", """
<svg viewBox="0 0 560 420" role="img" aria-labelledby="t-cf" xmlns="http://www.w3.org/2000/svg">
<title id="t-cf">Flowchart showing the steps for mean, median and mode of grouped data</title>
<defs><marker id="ar-cf" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="#374151"/></marker></defs>
<rect x="150" y="10" width="260" height="44" rx="10" fill="#1a3a6b"/>
<g fill="none" stroke="#374151" stroke-width="1.6" marker-end="url(#ar-cf)">
<path d="M280 54 L280 88"/><path d="M280 70 L95 70 L95 88"/><path d="M280 70 L465 70 L465 88"/>
<path d="M95 126 L95 148"/><path d="M280 126 L280 148"/><path d="M465 126 L465 148"/>
<path d="M95 212 L95 234"/><path d="M280 212 L280 234"/><path d="M465 212 L465 234"/>
<path d="M95 298 L95 320"/><path d="M280 298 L280 320"/><path d="M465 298 L465 320"/>
</g>
<g stroke-width="1.5">
<g fill="#dbe7fb" stroke="#1a3a6b"><rect x="10" y="90" width="170" height="36" rx="8"/><rect x="10" y="150" width="170" height="62" rx="8"/><rect x="10" y="236" width="170" height="62" rx="8"/><rect x="10" y="322" width="170" height="84" rx="8"/></g>
<g fill="#dcf3ec" stroke="#237d69"><rect x="195" y="90" width="170" height="36" rx="8"/><rect x="195" y="150" width="170" height="62" rx="8"/><rect x="195" y="236" width="170" height="62" rx="8"/><rect x="195" y="322" width="170" height="84" rx="8"/></g>
<g fill="#fdf0cf" stroke="#b48a14"><rect x="380" y="90" width="170" height="36" rx="8"/><rect x="380" y="150" width="170" height="62" rx="8"/><rect x="380" y="236" width="170" height="62" rx="8"/><rect x="380" y="322" width="170" height="84" rx="8"/></g>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<text x="280" y="37" font-size="14" font-weight="700" fill="#fff">Which average is asked?</text>
<g font-size="15" font-weight="700"><text x="95" y="113">MEAN</text><text x="280" y="113">MEDIAN</text><text x="465" y="113">MODE</text></g>
<text x="95" y="176">Write the class marks</text><text x="95" y="194">xᵢ; choose a and h</text>
<text x="95" y="262">Make columns</text><text x="95" y="280">uᵢ and fᵢuᵢ</text>
<text x="95" y="358" font-weight="700">x̄ = a + h ×</text><text x="95" y="380" font-weight="700">(Σfᵢuᵢ / Σfᵢ)</text>
<text x="280" y="176">Make the classes</text><text x="280" y="194">continuous; add cf</text>
<text x="280" y="262">Find the first class</text><text x="280" y="280">with cf &gt; n/2</text>
<text x="280" y="358" font-weight="700">Median = l +</text><text x="280" y="380" font-weight="700">[(n/2 − cf) / f] × h</text>
<text x="465" y="176">Make the classes</text><text x="465" y="194">continuous</text>
<text x="465" y="262">Find the class with</text><text x="465" y="280">the highest frequency</text>
<text x="465" y="346" font-weight="700">Mode = l +</text><text x="465" y="368" font-weight="700">[(f₁ − f₀) ÷</text><text x="465" y="390" font-weight="700">(2f₁ − f₀ − f₂)] × h</text>
</g>
</svg>
"""),
],
"formulas": [
("Class mark", "xᵢ = (upper limit + lower limit) / 2", "40–55 : (40 + 55)/2 = 47.5"),
("Mean: direct method", "x̄ = Σfᵢxᵢ / Σfᵢ", "1860/30 = 62"),
("Mean: assumed mean method", "x̄ = a + Σfᵢdᵢ / Σfᵢ,  dᵢ = xᵢ − a", "47.5 + 435/30 = 62"),
("Mean: step-deviation method", "x̄ = a + h(Σfᵢuᵢ / Σfᵢ),  uᵢ = (xᵢ − a)/h", "47.5 + 15 × 29/30 = 62"),
("Modal class", "class with the highest frequency", "f = 2, 3, 7, 6, 6, 6 : modal class 40–55"),
("Mode", "l + [(f₁ − f₀)/(2f₁ − f₀ − f₂)] × h", "40 + (4/5) × 15 = 52"),
("Cumulative frequency", "cf = sum of frequencies up to and including the class", "2, 5, 12, 18, 24, 30"),
("Median class", "first class with cf > n/2", "n/2 = 15 : cf = 18, class 55–70"),
("Median", "l + [(n/2 − cf)/f] × h", "55 + (3/6) × 15 = 62.5"),
("Empirical relation", "3 Median = Mode + 2 Mean", "Mean 32, median 30 : mode = 90 − 64 = 26"),
],
"worked": [
("The mean of a data set is 32 and its median is 30. Use the empirical relation to find its mode. (1 mark)", """
<p class="ans">Mode = 3 Median − 2 Mean = 3(30) − 2(32) = 90 − 64 = <b>26</b>.</p>
"""),
("The daily screen time (in minutes) of 70 students is: 0–20: 5 students; 20–40: 12; 40–60: 26; 60–80: 20; 80–100: 7. Find the mode. (2 marks)", """
<ol>
<li>The highest frequency is 26, so the modal class is 40–60: l = 40, h = 20, f₁ = 26, f₀ = 12, f₂ = 20.</li>
<li>Mode = 40 + [(26 − 12)/(52 − 12 − 20)] × 20 = 40 + (14/20) × 20 = 40 + 14.</li>
</ol>
<p class="ans"><b>Mode = 54 minutes.</b></p>
"""),
("The distance (in km) covered in a day by 40 delivery riders is: 50–70: 5 riders; 70–90: 8; 90–110: 12; 110–130: 9; 130–150: 6. Find the mean distance by the step-deviation method. (3 marks)", """
<p>Take a = 100 and h = 20, so uᵢ = (xᵢ − 100)/20.</p>
<table style="margin:0 0 12px -22px"><tr><th>km</th><th>fᵢ</th><th>xᵢ</th><th>uᵢ</th><th>fᵢuᵢ</th></tr>
<tr><td>50–70</td><td>5</td><td>60</td><td>−2</td><td>−10</td></tr>
<tr><td>70–90</td><td>8</td><td>80</td><td>−1</td><td>−8</td></tr>
<tr><td>90–110</td><td>12</td><td>100</td><td>0</td><td>0</td></tr>
<tr><td>110–130</td><td>9</td><td>120</td><td>1</td><td>9</td></tr>
<tr><td>130–150</td><td>6</td><td>140</td><td>2</td><td>12</td></tr>
<tr><td><b>Total</b></td><td><b>40</b></td><td></td><td></td><td><b>3</b></td></tr></table>
<ol>
<li>Σfᵢ = 40 and Σfᵢuᵢ = 3.</li>
<li>x̄ = a + h(Σfᵢuᵢ/Σfᵢ) = 100 + 20 × 3/40 = 100 + 1.5.</li>
</ol>
<p class="ans"><b>Mean distance = 101.5 km.</b></p>
"""),
("The mean of this distribution is 25. Find the missing frequency k. Class 0–10: 6; 10–20: k; 20–30: 12; 30–40: 10; 40–50: 5. (3 marks)", """
<ol>
<li>Class marks: 5, 15, 25, 35, 45. Σfᵢ = 6 + k + 12 + 10 + 5 = 33 + k.</li>
<li>Σfᵢxᵢ = 30 + 15k + 300 + 350 + 225 = 905 + 15k.</li>
<li>Mean = 25 ⇒ 905 + 15k = 25(33 + k) = 825 + 25k ⇒ 10k = 80.</li>
</ol>
<p class="ans"><b>k = 8.</b> (Check: (905 + 120)/41 = 1025/41 = 25.)</p>
"""),
("The masses of 50 parcels, measured to the nearest kg, are: 11–20 kg: 6 parcels; 21–30: 10; 31–40: 20; 41–50: 9; 51–60: 5. Find the median mass. (3 marks)", """
<ol>
<li>The classes have gaps of 1, so make them continuous by subtracting and adding 0.5.
<table><tr><th>Mass (kg)</th><th>f</th><th>cf</th></tr>
<tr><td>10.5–20.5</td><td>6</td><td>6</td></tr>
<tr><td>20.5–30.5</td><td>10</td><td>16</td></tr>
<tr><td>30.5–40.5</td><td>20</td><td>36</td></tr>
<tr><td>40.5–50.5</td><td>9</td><td>45</td></tr>
<tr><td>50.5–60.5</td><td>5</td><td>50</td></tr></table></li>
<li>n/2 = 25. The first cf greater than 25 is 36, so the median class is 30.5–40.5: l = 30.5, cf = 16, f = 20, h = 10.</li>
<li>Median = 30.5 + [(25 − 16)/20] × 10 = 30.5 + 4.5.</li>
</ol>
<p class="ans"><b>Median mass = 35 kg.</b></p>
"""),
("The median of this distribution of 80 observations is 54. Class 0–20: 6; 20–40: x; 40–60: 20; 60–80: y; 80–100: 10. Find x and y, and hence find the mode. (5 marks)", """
<ol>
<li>Total: 6 + x + 20 + y + 10 = 80 ⇒ x + y = 44 … (i)</li>
<li>Cumulative frequencies: 6, 6 + x, 26 + x, 26 + x + y, 36 + x + y.</li>
<li>The median 54 lies in 40–60, so l = 40, h = 20, f = 20, cf = 6 + x and n/2 = 40.</li>
<li>54 = 40 + [(40 − 6 − x)/20] × 20 = 40 + 34 − x ⇒ x = 74 − 54 = 20. From (i), y = 24.</li>
<li>Frequencies are now 6, 20, 20, 24, 10. The highest is 24, so the modal class is 60–80: l = 60, f₁ = 24, f₀ = 20, f₂ = 10.</li>
<li>Mode = 60 + [(24 − 20)/(48 − 20 − 10)] × 20 = 60 + 80/18 = 60 + 4.44 (nearly).</li>
</ol>
<p class="ans"><b>x = 20, y = 24; mode ≈ 64.44.</b> (Check: cf before 40–60 is 26, so median = 40 + (14/20) × 20 = 54.)</p>
"""),
("Find the mean, the median and the mode of the following data. Class 0–10: 4; 10–20: 8; 20–30: 16; 30–40: 12; 40–50: 10. (5 marks)", """
<p>Take a = 25 and h = 10, so uᵢ = (xᵢ − 25)/10.</p>
<table style="margin:0 0 12px -22px"><tr><th>Class</th><th>fᵢ</th><th>xᵢ</th><th>uᵢ</th><th>fᵢuᵢ</th></tr>
<tr><td>0–10</td><td>4</td><td>5</td><td>−2</td><td>−8</td></tr>
<tr><td>10–20</td><td>8</td><td>15</td><td>−1</td><td>−8</td></tr>
<tr><td>20–30</td><td>16</td><td>25</td><td>0</td><td>0</td></tr>
<tr><td>30–40</td><td>12</td><td>35</td><td>1</td><td>12</td></tr>
<tr><td>40–50</td><td>10</td><td>45</td><td>2</td><td>20</td></tr>
<tr><td><b>Total</b></td><td><b>50</b></td><td></td><td></td><td><b>16</b></td></tr></table>
<ol>
<li><b>Mean</b> = 25 + 10 × 16/50 = 25 + 3.2 = 28.2.</li>
<li><b>Median:</b> the cumulative frequencies are 4, 12, 28, 40, 50 and n/2 = 25. The first cf greater than 25 is 28, so the median class is 20–30 with cf = 12, f = 16. Median = 20 + [(25 − 12)/16] × 10 = 20 + 8.125 = 28.125.</li>
<li><b>Mode:</b> the modal class is 20–30 with f₁ = 16, f₀ = 8, f₂ = 12. Mode = 20 + [(16 − 8)/(32 − 8 − 12)] × 10 = 20 + 80/12 = 26.67 (nearly).</li>
</ol>
<p class="ans"><b>Mean = 28.2, median ≈ 28.13, mode ≈ 26.67.</b></p>
"""),
("Case study. A school recorded the time that 100 students take to reach school. Less than 10 min: 12 students; less than 20 min: 30; less than 30 min: 62; less than 40 min: 84; less than 50 min: 100. (i) How many students take 20 minutes or more but less than 30 minutes? (ii) How many take 30 minutes or more? (iii) Find the median time. OR Find the modal time. (4 marks: 1 + 1 + 2)", """
<ol>
<li>The data is a “less than” cumulative table, so subtract neighbouring values.
<table><tr><th>Time (min)</th><th>f</th><th>cf</th></tr>
<tr><td>0–10</td><td>12</td><td>12</td></tr>
<tr><td>10–20</td><td>30 − 12 = 18</td><td>30</td></tr>
<tr><td>20–30</td><td>62 − 30 = 32</td><td>62</td></tr>
<tr><td>30–40</td><td>84 − 62 = 22</td><td>84</td></tr>
<tr><td>40–50</td><td>100 − 84 = 16</td><td>100</td></tr></table></li>
<li><b>(i)</b> 62 − 30 = <b>32 students</b>.</li>
<li><b>(ii)</b> 100 − 62 = <b>38 students</b>.</li>
<li><b>(iii)</b> n/2 = 50, so the median class is 20–30 (cf = 62 is the first greater than 50). Median = 20 + [(50 − 30)/32] × 10 = 20 + 6.25 = <b>26.25 minutes</b>.</li>
<li><b>OR</b> The modal class is 20–30: f₁ = 32, f₀ = 18, f₂ = 22. Mode = 20 + [(32 − 18)/(64 − 18 − 22)] × 10 = 20 + 140/24 = <b>25.83 minutes</b> (nearly).</li>
</ol>
<p class="ans"><b>(i) 32 (ii) 38 (iii) median 26.25 min OR mode ≈ 25.83 min</b></p>
"""),
],
"mistakes": [
("Using the wrong cf in the median formula", "cf = 18, the cumulative frequency of the median class 55–70 itself.", "cf is for the class before the median class: cf = 12."),
("Taking the modal class as the median class", "The highest frequency is 7, so the median class is 40–55.", "The median class is the first with cf > n/2 = 15, which is 55–70."),
("Not making classes continuous", "Median class 31–40: l = 31, h = 9.", "Use 30.5–40.5: l = 30.5, h = 10."),
("Forgetting to multiply by h", "x̄ = a + Σfᵢuᵢ/Σfᵢ = 47.5 + 29/30.", "x̄ = a + h(Σfᵢuᵢ/Σfᵢ) = 47.5 + 15 × 29/30 = 62."),
("Treating cumulative frequency as frequency", "“Less than 20: 30 students”, so f = 30 for 10–20.", "Subtract the previous value: f = 30 − 12 = 18."),
("Interchanging f₀ and f₂", "f₀ = 6 and f₂ = 3 for the modal class 40–55.", "f₀ is the class before (3) and f₂ is the class after (6)."),
("Using the empirical relation as a shortcut", "Finding the mean and median, then mode = 3 Median − 2 Mean, although a table is given.", "Use the mode formula. The relation is approximate; use it only when two averages are given."),
],
"revision": [
"Class mark = (upper limit + lower limit)/2; h = upper limit − lower limit.",
"An observation equal to an upper limit belongs to the next class.",
"Direct: x̄ = Σfᵢxᵢ/Σfᵢ.",
"Assumed mean: x̄ = a + Σfᵢdᵢ/Σfᵢ with dᵢ = xᵢ − a.",
"Step-deviation: x̄ = a + h(Σfᵢuᵢ/Σfᵢ) with uᵢ = (xᵢ − a)/h.",
"All three methods give the same mean, whatever a you choose.",
"The grouped mean is approximate because each class is centred at its class mark.",
"Modal class = class with the highest frequency, not the highest class.",
"Mode = l + [(f₁ − f₀)/(2f₁ − f₀ − f₂)] × h; f₀ before, f₂ after.",
"Median class = first class with cumulative frequency greater than n/2.",
"Median = l + [(n/2 − cf)/f] × h; cf is from the class before.",
"Make inclusive classes continuous (±0.5) for median and mode; the mean does not need it.",
"“Less than” or “more than” table given: subtract neighbouring values to get frequencies first.",
"Missing frequencies: the total gives one equation, the mean or median gives the other.",
"3 Median = Mode + 2 Mean — only when two of the averages are given.",
"Extreme values in the data → median; most popular item → mode; comparing groups → mean.",
],
"practice": [
("chapters/statistics-probability-10.html", "Statistics and Probability chapter quiz"),
("virtual-labs/mathematics/14-statistics-mean-median-mode-lab.html", "Virtual lab: mean, median and mode"),
("cbse-class-10-maths-standard-mock-tests.html", "Class 10 Mathematics Standard mock tests"),
("cbse-class-10-maths-basic-mock-tests.html", "Class 10 Mathematics Basic mock tests"),
("formula-board/", "Formula Board revision cards"),
],
}
