"""Class 12 Mathematics — Chapter 8: Application of Integrals (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "application-of-integrals",
"class": "12", "subject": "Mathematics", "subject_slug": "maths", "number": 8,
"title": "Application of Integrals",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-13",
"unit": "Unit III · Calculus",
"description": "CBSE Class 12 Maths Chapter 8 notes: finding the area under simple curves — lines, parabolas, circles and ellipses in standard form — with vertical and horizontal strips, symmetry, regions below the x-axis, labelled graphs, solved board questions and common mistakes.",
"glance": """
<p>Chapter 7 showed that a definite integral of a non-negative function is an area. This short chapter turns that idea into a method: <b>sketch the region, slice it into thin strips, add the strips with a definite integral</b>. The 2026–27 syllabus limits it to areas under simple curves — <b>lines, parabolas, circles and ellipses in standard form</b>. Area between two curves is not in the syllabus. Expect one 3- or 5-mark question that starts with “Using integration, find the area of the region…”. Marks go to the sketch and the set-up as well as the final number.</p>
<ul>
  <li>Area of a circle x² + y² = a² (πa²) and an ellipse x²/a² + y²/b² = 1 (πab) by integration.</li>
  <li>Area bounded by a parabola y² = 4ax (or x² = 4ay) and a line such as x = c or y = c.</li>
  <li>Area bounded by a straight line, the x-axis and two ordinates — splitting where the line crosses the axis.</li>
  <li>Area with respect to the y-axis using horizontal strips: A = ∫ x dy.</li>
  <li>Area when the curve goes below the x-axis (take the absolute value of each part), e.g. y = x³ or y = cos x.</li>
</ul>
""",
"concepts": [
("Area as a sum of thin strips", """
<p>Take a curve y = f(x) that stays on or above the x-axis between x = a and x = b. The region bounded by the curve, the x-axis and the two vertical lines (ordinates) x = a and x = b can be cut into a very large number of thin vertical strips. A typical strip at x has width <b>dx</b> and height <b>y = f(x)</b>, so its area is about y dx. This is called the <b>elementary area</b> dA = y dx.</p>
<p>Adding all the strips from x = a to x = b and letting their width shrink to zero turns the sum into a definite integral (Fig. 1a):</p>
<p class="eq">A = ∫ₐᵇ dA = ∫ₐᵇ y dx = ∫ₐᵇ f(x) dx</p>
<p>This is exactly the geometrical meaning of a definite integral met in Chapter 7. The integral is evaluated with the second fundamental theorem: find an antiderivative F and work out F(b) − F(a).</p>
<p><b>Units.</b> If no units are given, write the answer in <b>square units</b> (sq units). An area is never negative.</p>
"""),
("Area with respect to the y-axis (horizontal strips)", """
<p>Sometimes the region is bounded by a curve x = g(y), the <b>y-axis</b> and two horizontal lines y = c and y = d. Then slice it horizontally. A typical strip at height y has thickness <b>dy</b> and length <b>x = g(y)</b>, so dA = x dy and (Fig. 1b)</p>
<p class="eq">A = ∫ x dy = ∫ g(y) dy, &nbsp; taken from y = c to y = d</p>
<p>Write the curve with x as the subject before integrating. For x² = 4y in the first quadrant, x = 2√y; so the area bounded by x² = 4y, the y-axis and the lines y = 1 and y = 4 is ∫₁⁴ 2√y dy = (4/3)[y^(3/2)]₁⁴ = (4/3)(8 − 1) = 28/3 sq units.</p>
<p><b>Which strips to choose?</b> Use vertical strips when the region sits on the x-axis between two ordinates x = a, x = b. Use horizontal strips when it leans on the y-axis between two lines y = c, y = d. Either choice gives the same area, but one is usually much easier to set up.</p>
"""),
("When the curve lies below the x-axis", """
<p>If f(x) ≤ 0 on [a, b], the curve is under the x-axis. Each strip still has a positive area, but y dx is now negative, so ∫ₐᵇ f(x) dx comes out <b>negative</b>. The area is its absolute value:</p>
<p class="eq">A = | ∫ₐᵇ f(x) dx |</p>
<p>If the curve is <b>partly above and partly below</b> the axis, find where it crosses (solve f(x) = 0), split the interval there, find each integral separately, and <b>add their absolute values</b>. Integrating straight across the crossing point lets the negative part cancel some of the positive part, and the answer is wrong.</p>
<p><b>Example (Fig. 5).</b> Area bounded by y = x³, the x-axis and the ordinates x = −2 and x = 1. The curve crosses the axis at x = 0. ∫₋₂⁰ x³ dx = [x⁴/4]₋₂⁰ = 0 − 4 = −4, so that part has area 4. ∫₀¹ x³ dx = ¼. Total area = 4 + ¼ = <b>17/4</b> sq units. (A single integral from −2 to 1 would wrongly give −15/4.)</p>
<p><b>Example.</b> Area bounded by y = cos x and the x-axis between x = 0 and x = 2π. cos x is positive on [0, π/2], negative on [π/2, 3π/2] and positive again on [3π/2, 2π]. The three parts have areas 1, 2 and 1, so the total is <b>4 sq units</b>. By symmetry, it is also 4 × ∫₀^(π/2) cos x dx = 4 × 1.</p>
"""),
("Using symmetry", """
<p>Circles, ellipses and parabolas in standard form are symmetric about one or both axes. Work out the area of one symmetric piece and multiply:</p>
<ul>
  <li>Symmetric about the <b>x-axis</b> (replacing y by −y leaves the equation unchanged, e.g. y² = 4ax): area = 2 × area of the part above the x-axis.</li>
  <li>Symmetric about the <b>y-axis</b> (replacing x by −x leaves it unchanged, e.g. x² = 4ay): area = 2 × area of the part to the right of the y-axis.</li>
  <li>Symmetric about <b>both axes</b> (circle, ellipse): area = 4 × area in the first quadrant.</li>
</ul>
<p>State the symmetry in one line in your answer (“the region is symmetric about the x-axis”) before multiplying; it earns the step mark.</p>
<p>In the first quadrant y ≥ 0, so take the <b>positive square root</b> when you solve for y: from x² + y² = a², y = √(a² − x²).</p>
"""),
("Area of a circle", """
<p>Find the area enclosed by the circle x² + y² = a² (Fig. 3). The circle is centred at O with radius a, and is symmetric about both axes, so the area is 4 times the area of the quarter OAB in the first quadrant, where A(a, 0) and B(0, a).</p>
<p>A vertical strip in OAB has height y = √(a² − x²) and width dx, and x runs from 0 to a. Using ∫ √(a² − x²) dx = (x/2)√(a² − x²) + (a²/2) sin⁻¹(x/a):</p>
<p class="eq">Area = 4∫₀ᵃ √(a² − x²) dx = 4[(x/2)√(a² − x²) + (a²/2) sin⁻¹(x/a)]₀ᵃ</p>
<p>At x = a the bracket is 0 + (a²/2)(π/2) = πa²/4; at x = 0 it is 0. So the area = 4 × πa²/4 = <b>πa²</b> — the familiar formula, now proved by integration. For a numerical circle such as x² + y² = 4, put a = 2: area = 4π sq units.</p>
"""),
("Area of an ellipse", """
<p>Find the area enclosed by the ellipse x²/a² + y²/b² = 1 (Fig. 4). It cuts the x-axis at (±a, 0) and the y-axis at (0, ±b), and is symmetric about both axes. Solving for y in the first quadrant gives</p>
<p class="eq">y = (b/a)√(a² − x²)</p>
<p>So the area = 4 × area OAB = 4 ∫₀ᵃ (b/a)√(a² − x²) dx = (4b/a)[(x/2)√(a² − x²) + (a²/2) sin⁻¹(x/a)]₀ᵃ = (4b/a)(πa²/4) = <b>πab</b>.</p>
<p>Check: when b = a the ellipse becomes a circle and πab becomes πa². For x²/16 + y²/9 = 1 (a = 4, b = 3) the area is 12π sq units. If the larger number is under y² (for example x²/4 + y²/9 = 1), the major axis is along the y-axis; the same method works and the area is still π × 2 × 3 = 6π.</p>
<p>The area could equally be found with horizontal strips: x = (a/b)√(b² − y²), y from 0 to b. The result is the same.</p>
"""),
("Regions bounded by a parabola and a line", """
<p>The standard parabolas are y² = 4ax (opening right, symmetric about the x-axis) and x² = 4ay (opening up, symmetric about the y-axis). With a vertical line x = c (or a horizontal line y = c) they enclose a region that is an area under a simple curve.</p>
<p><b>Example (Fig. 2).</b> Area of the region bounded by y² = 4x and the line x = 3. The line meets the parabola where y² = 12, i.e. at A(3, 2√3) and B(3, −2√3). The region is symmetric about the x-axis. In the upper half a vertical strip has height y = 2√x, and x runs from 0 to 3:</p>
<p class="eq">Area = 2∫₀³ 2√x dx = 4 × (2/3)[x^(3/2)]₀³ = (8/3) × 3√3 = 8√3 sq units</p>
<p><b>General result.</b> The region bounded by y² = 4ax and x = c has area 2∫₀ᶜ 2√(ax) dx = (8/3)√a · c^(3/2). (This is two-thirds of the rectangle of width c and height 4√(ac) that encloses it — a useful check.)</p>
<p><b>With horizontal lines.</b> For x² = 4y between y = 2 and y = 4 and the y-axis in the first quadrant, use x = 2√y: area = ∫₂⁴ 2√y dy = (4/3)(8 − 2√2) = (32 − 8√2)/3 sq units.</p>
"""),
("Area bounded by a straight line", """
<p>A line y = mx + c, the x-axis and the ordinates x = a, x = b bound a trapezium or triangle — integration gives the same answer as geometry, which is a quick check.</p>
<p>First find where the line meets the x-axis: x = −c/m. If this point lies between a and b, the line is below the axis on one side and above it on the other, so <b>split the integral there</b> and add absolute values.</p>
<p><b>Example.</b> Area bounded by y = 3x + 2, the x-axis and x = −1, x = 1. The line crosses the axis at x = −2/3. With F(x) = 3x²/2 + 2x: ∫ from −1 to −2/3 gives −1/6 (area 1/6), and ∫ from −2/3 to 1 gives 25/6. Total area = 1/6 + 25/6 = <b>13/3 sq units</b>. Check with geometry: two triangles of areas ½ × (1/3) × 1 = 1/6 and ½ × (5/3) × 5 = 25/6.</p>
"""),
("A routine for every area question", """
<ol>
  <li><b>Sketch</b> the curve and the lines, mark the intersection points with coordinates, and <b>shade</b> the required region.</li>
  <li>Find the <b>points of intersection</b> by solving the equations together; these give the limits.</li>
  <li>Look for <b>symmetry</b> and decide whether to use vertical strips (dx) or horizontal strips (dy).</li>
  <li>Draw a typical strip and write its area: dA = y dx or x dy, with y (or x) taken from the curve.</li>
  <li>Write the integral with limits, evaluate it, and multiply for symmetry.</li>
  <li>Split where the curve crosses the axis and take absolute values. End with “sq units”.</li>
</ol>
<p><i>Syllabus note:</i> the area between two curves (for example, between two circles, or between a parabola and a slanting line) was removed from the rationalised NCERT chapter and is not in the 2026–27 syllabus. Regions must be bounded by one simple curve and lines parallel to the axes or the axes themselves (or a single straight line with the x-axis).</p>
"""),
],
"diagrams": [
("strips", "Elementary strips. (a) Vertical strip of width dx and height y: A = ∫ₐᵇ y dx. (b) Horizontal strip of thickness dy and length x: A = ∫ x dy from y = c to y = d.", """
<svg viewBox="0 0 540 340" role="img" aria-labelledby="t-strips" xmlns="http://www.w3.org/2000/svg">
<title id="t-strips">Two panels. Left: area under y = f(x) between x = a and x = b found with vertical strips of width dx. Right: area between x = g(y) and the y-axis from y = c to y = d found with horizontal strips of thickness dy.</title>
<defs><marker id="ar-strips" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<path d="M68.2 180.8 L70.0 179.3 L71.9 177.9 L73.8 176.4 L75.6 175.0 L77.5 173.6 L79.4 172.3 L81.2 170.9 L83.1 169.6 L85.0 168.3 L86.8 167.1 L88.7 165.8 L90.5 164.6 L92.4 163.4 L94.3 162.3 L96.1 161.1 L98.0 160.0 L99.9 158.9 L101.7 157.9 L103.6 156.8 L105.5 155.8 L107.3 154.8 L109.2 153.8 L111.0 152.9 L112.9 151.9 L114.8 151.0 L116.6 150.2 L118.5 149.3 L120.4 148.5 L122.2 147.7 L124.1 146.9 L126.0 146.2 L127.8 145.4 L129.7 144.7 L131.5 144.0 L133.4 143.4 L135.3 142.7 L137.1 142.1 L139.0 141.5 L140.9 141.0 L142.7 140.4 L144.6 139.9 L146.5 139.4 L148.3 139.0 L150.2 138.5 L152.0 138.1 L153.9 137.7 L155.8 137.3 L157.6 137.0 L159.5 136.7 L161.4 136.4 L163.2 136.1 L165.1 135.9 L167.0 135.6 L168.8 135.4 L170.7 135.3 L172.5 135.1 L174.4 135.0 L176.3 134.9 L178.1 134.8 L180.0 134.7 L181.9 134.7 L183.7 134.7 L185.6 134.7 L187.5 134.8 L189.3 134.8 L191.2 134.9 L193.0 135.0 L194.9 135.2 L196.8 135.3 L198.6 135.5 L200.5 135.7 L202.4 135.9 L204.2 136.2 L206.1 136.5 L208.0 136.8 L209.8 137.1 L211.7 137.5 L213.5 137.9 L215.4 138.3 L217.3 138.7 L217.3 268.1 L68.2 268.1 Z" fill="#1d4ed8" fill-opacity=".14"/>
<path d="M142.7 268.1 L142.7 140.4 L154.7 137.6 L154.7 268.1 Z" fill="#ca8a04" fill-opacity=".55" stroke="#a16207"/>
<g stroke="#374151" stroke-width="1.4"><line x1="16.0" y1="268.1" x2="262.0" y2="268.1" marker-end="url(#ar-strips)"/><line x1="30.9" y1="290.0" x2="30.9" y2="40.0" marker-end="url(#ar-strips)"/></g><path d="M27.2 219.4 L30.0 216.4 L32.8 213.5 L35.6 210.6 L38.4 207.7 L41.2 204.9 L44.0 202.2 L46.8 199.5 L49.5 196.9 L52.3 194.3 L55.1 191.8 L57.9 189.4 L60.7 186.9 L63.5 184.6 L66.3 182.3 L69.1 180.0 L71.9 177.9 L74.7 175.7 L77.5 173.6 L80.3 171.6 L83.1 169.6 L85.9 167.7 L88.7 165.8 L91.5 164.0 L94.3 162.3 L97.1 160.6 L99.9 158.9 L102.7 157.3 L105.5 155.8 L108.2 154.3 L111.0 152.9 L113.8 151.5 L116.6 150.2 L119.4 148.9 L122.2 147.7 L125.0 146.5 L127.8 145.4 L130.6 144.4 L133.4 143.4 L136.2 142.4 L139.0 141.5 L141.8 140.7 L144.6 139.9 L147.4 139.2 L150.2 138.5 L153.0 137.9 L155.8 137.3 L158.6 136.8 L161.4 136.4 L164.2 136.0 L167.0 135.6 L169.8 135.3 L172.5 135.1 L175.3 134.9 L178.1 134.8 L180.9 134.7 L183.7 134.7 L186.5 134.7 L189.3 134.8 L192.1 135.0 L194.9 135.2 L197.7 135.4 L200.5 135.7 L203.3 136.1 L206.1 136.5 L208.9 137.0 L211.7 137.5 L214.5 138.1 L217.3 138.7 L220.1 139.4 L222.9 140.1 L225.7 140.9 L228.5 141.8 L231.2 142.7 L234.0 143.6 L236.8 144.6 L239.6 145.7 L242.4 146.8 L245.2 148.0 L248.0 149.2 L250.8 150.5" fill="none" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="68.2" y1="268.1" x2="68.2" y2="180.8" stroke="#374151" stroke-width="1.4"/><line x1="217.3" y1="268.1" x2="217.3" y2="138.7" stroke="#374151" stroke-width="1.4"/><text x="68.2" y="285.1" font-size="12.5" text-anchor="middle">x = a</text><text x="217.3" y="285.1" font-size="12.5" text-anchor="middle">x = b</text><text x="148.7" y="285.1" font-size="12.5" text-anchor="middle" font-weight="700" fill="#a16207">dx</text><line x1="132.7" y1="268.1" x2="132.7" y2="140.4" stroke="#a16207" stroke-width="1" stroke-dasharray="3 3"/><text x="128.7" y="208.3" font-size="13" text-anchor="end" font-weight="700" fill="#a16207" font-style="italic">y</text><text x="228.5" y="129.8" font-size="13" text-anchor="middle" font-weight="700" fill="#1d4ed8">y = f(x)</text><text x="25.9" y="283.1" font-size="12.5" text-anchor="end">O</text><text x="258.0" y="261.1" font-size="13" text-anchor="middle" font-style="italic">x</text><text x="39.9" y="46.0" font-size="13" font-style="italic">y</text><text x="139.0" y="22.0" font-size="13" text-anchor="middle" font-weight="700">(a) Vertical strips: A = ∫ₐᵇ y dx</text><path d="M311.2 237.0 L396.1 237.0 L398.9 234.4 L401.6 231.9 L404.2 229.4 L406.8 226.9 L409.3 224.3 L411.7 221.8 L414.1 219.3 L416.4 216.8 L418.6 214.2 L420.8 211.7 L423.0 209.2 L425.1 206.7 L427.2 204.1 L429.3 201.6 L431.3 199.1 L433.3 196.6 L435.3 194.0 L437.2 191.5 L439.1 189.0 L440.9 186.5 L442.8 183.9 L444.6 181.4 L446.4 178.9 L448.1 176.4 L449.9 173.8 L451.6 171.3 L453.3 168.8 L455.0 166.3 L456.7 163.7 L458.3 161.2 L459.9 158.7 L461.5 156.2 L463.1 153.6 L464.7 151.1 L466.3 148.6 L467.8 146.1 L469.3 143.5 L470.8 141.0 L472.3 138.5 L473.8 136.0 L475.3 133.4 L476.8 130.9 L478.2 128.4 L479.6 125.9 L481.1 123.3 L482.5 120.8 L483.9 118.3 L485.2 115.8 L486.6 113.2 L488.0 110.7 L489.3 108.2 L490.7 105.7 L492.0 103.1 L493.3 100.6 L494.7 98.1 L496.0 95.6 L497.3 93.0 L498.5 90.5 L499.8 88.0 L501.1 85.5 L311.2 85.5 Z" fill="#15803d" fill-opacity=".14"/>
<path d="M311.2 161.2 L458.3 161.2 L465.9 149.1 L311.2 149.1 Z" fill="#ca8a04" fill-opacity=".55" stroke="#a16207"/>
<g stroke="#374151" stroke-width="1.4"><line x1="290.0" y1="274.8" x2="532.0" y2="274.8" marker-end="url(#ar-strips)"/><line x1="311.2" y1="290.0" x2="311.2" y2="40.0" marker-end="url(#ar-strips)"/></g><path d="M311.2 274.8 L334.3 272.1 L343.8 269.3 L351.2 266.5 L357.3 263.7 L362.8 260.9 L367.7 258.1 L372.2 255.3 L376.5 252.5 L380.4 249.7 L384.1 246.9 L387.7 244.1 L391.1 241.3 L394.4 238.5 L397.5 235.7 L400.5 232.9 L403.5 230.2 L406.3 227.4 L409.1 224.6 L411.7 221.8 L414.4 219.0 L416.9 216.2 L419.4 213.4 L421.8 210.6 L424.2 207.8 L426.5 205.0 L428.8 202.2 L431.0 199.4 L433.2 196.6 L435.4 193.8 L437.5 191.0 L439.6 188.2 L441.7 185.5 L443.7 182.7 L445.7 179.9 L447.7 177.1 L449.6 174.3 L451.5 171.5 L453.4 168.7 L455.2 165.9 L457.1 163.1 L458.9 160.3 L460.7 157.5 L462.4 154.7 L464.2 151.9 L465.9 149.1 L467.6 146.3 L469.3 143.6 L471.0 140.8 L472.6 138.0 L474.3 135.2 L475.9 132.4 L477.5 129.6 L479.1 126.8 L480.7 124.0 L482.2 121.2 L483.8 118.4 L485.3 115.6 L486.8 112.8 L488.4 110.0 L489.8 107.2 L491.3 104.4 L492.8 101.6 L494.3 98.9 L495.7 96.1 L497.1 93.3 L498.6 90.5 L500.0 87.7 L501.4 84.9 L502.8 82.1 L504.2 79.3 L505.5 76.5 L506.9 73.7 L508.2 70.9 L509.6 68.1 L510.9 65.3 L512.3 62.5 L513.6 59.7 L514.9 57.0 L516.2 54.2 L517.5 51.4" fill="none" stroke="#15803d" stroke-width="2.4"/>
<line x1="311.2" y1="237.0" x2="396.1" y2="237.0" stroke="#374151" stroke-width="1.4"/><line x1="311.2" y1="85.5" x2="501.1" y2="85.5" stroke="#374151" stroke-width="1.4"/><text x="305.2" y="241.0" font-size="12.5" text-anchor="end">y = c</text><text x="305.2" y="89.5" font-size="12.5" text-anchor="end">y = d</text><text x="305.2" y="159.2" font-size="12.5" text-anchor="end" font-weight="700" fill="#a16207">dy</text><line x1="311.2" y1="170.2" x2="458.3" y2="170.2" stroke="#a16207" stroke-width="1" stroke-dasharray="3 3"/><text x="384.8" y="184.2" font-size="13" text-anchor="middle" font-weight="700" fill="#a16207" font-style="italic">x</text><text x="513.5" y="47.4" font-size="13" text-anchor="end" font-weight="700" fill="#15803d">x = g(y)</text><text x="306.2" y="289.8" font-size="12.5" text-anchor="end">O</text><text x="528.0" y="267.8" font-size="13" text-anchor="middle" font-style="italic">x</text><text x="320.2" y="46.0" font-size="13" font-style="italic">y</text><text x="411.0" y="22.0" font-size="13" text-anchor="middle" font-weight="700">(b) Horizontal strips: A = ∫ x dy (c to d)</text><text x="270.0" y="328.0" font-size="12.5" text-anchor="middle" fill="#4b5563">The shaded strip is the elementary area: y·dx (left) or x·dy (right).</text></g></svg>
"""),
("parabola", "Region bounded by y² = 4x and x = 3. It is symmetric about the x-axis, so the area is twice the upper half: 2∫₀³ 2√x dx = 8√3 sq units.", """
<svg viewBox="0 0 540 360" role="img" aria-labelledby="t-parabola" xmlns="http://www.w3.org/2000/svg">
<title id="t-parabola">Region bounded by the parabola y squared = 4x and the line x = 3, symmetric about the x-axis, with a vertical strip in the upper half</title>
<defs><marker id="ar-parabola" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<path d="M128.3 180.0 L131.2 163.4 L134.2 156.5 L137.1 151.2 L140.0 146.7 L142.9 142.8 L145.8 139.2 L148.8 136.0 L151.7 132.9 L154.6 130.1 L157.5 127.4 L160.4 124.8 L163.3 122.4 L166.2 120.0 L169.2 117.7 L172.1 115.6 L175.0 113.4 L177.9 111.4 L180.8 109.4 L183.8 107.5 L186.7 105.6 L189.6 103.7 L192.5 101.9 L195.4 100.2 L198.3 98.5 L201.2 96.8 L204.2 95.1 L207.1 93.5 L210.0 91.9 L212.9 90.4 L215.8 88.9 L218.8 87.3 L221.7 85.9 L224.6 84.4 L227.5 83.0 L230.4 81.6 L233.3 80.2 L236.2 78.8 L239.2 77.4 L242.1 76.1 L245.0 74.8 L247.9 73.4 L250.8 72.2 L253.8 70.9 L256.7 69.6 L259.6 68.4 L262.5 67.1 L265.4 65.9 L268.3 64.7 L271.2 63.5 L274.2 62.3 L277.1 61.2 L280.0 60.0 L282.9 58.9 L285.8 57.7 L288.8 56.6 L291.7 55.5 L294.6 54.4 L297.5 53.3 L300.4 52.2 L303.3 51.1 L303.3 308.9 L300.4 307.8 L297.5 306.7 L294.6 305.6 L291.7 304.5 L288.8 303.4 L285.8 302.3 L282.9 301.1 L280.0 300.0 L277.1 298.8 L274.2 297.7 L271.2 296.5 L268.3 295.3 L265.4 294.1 L262.5 292.9 L259.6 291.6 L256.7 290.4 L253.8 289.1 L250.8 287.8 L247.9 286.6 L245.0 285.2 L242.1 283.9 L239.2 282.6 L236.2 281.2 L233.3 279.8 L230.4 278.4 L227.5 277.0 L224.6 275.6 L221.7 274.1 L218.8 272.7 L215.8 271.1 L212.9 269.6 L210.0 268.1 L207.1 266.5 L204.2 264.9 L201.2 263.2 L198.3 261.5 L195.4 259.8 L192.5 258.1 L189.6 256.3 L186.7 254.4 L183.8 252.5 L180.8 250.6 L177.9 248.6 L175.0 246.6 L172.1 244.4 L169.2 242.3 L166.2 240.0 L163.3 237.6 L160.4 235.2 L157.5 232.6 L154.6 229.9 L151.7 227.1 L148.8 224.0 L145.8 220.8 L142.9 217.2 L140.0 213.3 L137.1 208.8 L134.2 203.5 L131.2 196.6 L128.3 180.0 Z" fill="#1d4ed8" fill-opacity=".15"/>
<path d="M221.7 180.0 L221.7 85.9 L231.0 81.3 L231.0 180.0 Z" fill="#ca8a04" fill-opacity=".6" stroke="#a16207"/>
<g stroke="#374151" stroke-width="1.4"><line x1="70.0" y1="180.0" x2="420.0" y2="180.0" marker-end="url(#ar-parabola)"/><line x1="128.3" y1="340.0" x2="128.3" y2="20.0" marker-end="url(#ar-parabola)"/></g><path d="M373.3 27.5 L370.3 28.4 L367.2 29.4 L364.1 30.4 L361.1 31.3 L358.0 32.3 L355.0 33.3 L351.9 34.3 L348.8 35.3 L345.8 36.3 L342.7 37.3 L339.6 38.4 L336.6 39.4 L333.5 40.4 L330.5 41.5 L327.4 42.5 L324.3 43.6 L321.3 44.7 L318.2 45.7 L315.1 46.8 L312.1 47.9 L309.0 49.0 L306.0 50.1 L302.9 51.3 L299.8 52.4 L296.8 53.5 L293.7 54.7 L290.6 55.9 L287.6 57.0 L284.5 58.2 L281.5 59.4 L278.4 60.6 L275.3 61.9 L272.3 63.1 L269.2 64.4 L266.1 65.6 L263.1 66.9 L260.0 68.2 L257.0 69.5 L253.9 70.8 L250.8 72.2 L247.8 73.5 L244.7 74.9 L241.6 76.3 L238.6 77.7 L235.5 79.1 L232.5 80.6 L229.4 82.0 L226.3 83.5 L223.3 85.1 L220.2 86.6 L217.1 88.2 L214.1 89.8 L211.0 91.4 L208.0 93.1 L204.9 94.7 L201.8 96.5 L198.8 98.2 L195.7 100.0 L192.6 101.9 L189.6 103.7 L186.5 105.7 L183.5 107.7 L180.4 109.7 L177.3 111.8 L174.3 114.0 L171.2 116.2 L168.1 118.5 L165.1 120.9 L162.0 123.4 L159.0 126.1 L155.9 128.8 L152.8 131.8 L149.8 134.9 L146.7 138.2 L143.6 141.9 L140.6 145.9 L137.5 150.5 L134.5 155.9 L131.4 162.9 L128.3 180.0 L131.4 197.1 L134.5 204.1 L137.5 209.5 L140.6 214.1 L143.6 218.1 L146.7 221.8 L149.8 225.1 L152.8 228.2 L155.9 231.2 L159.0 233.9 L162.0 236.6 L165.1 239.1 L168.1 241.5 L171.2 243.8 L174.3 246.0 L177.3 248.2 L180.4 250.3 L183.5 252.3 L186.5 254.3 L189.6 256.3 L192.6 258.1 L195.7 260.0 L198.8 261.8 L201.8 263.5 L204.9 265.3 L208.0 266.9 L211.0 268.6 L214.1 270.2 L217.1 271.8 L220.2 273.4 L223.3 274.9 L226.3 276.5 L229.4 278.0 L232.5 279.4 L235.5 280.9 L238.6 282.3 L241.6 283.7 L244.7 285.1 L247.8 286.5 L250.8 287.8 L253.9 289.2 L257.0 290.5 L260.0 291.8 L263.1 293.1 L266.1 294.4 L269.2 295.6 L272.3 296.9 L275.3 298.1 L278.4 299.4 L281.5 300.6 L284.5 301.8 L287.6 303.0 L290.6 304.1 L293.7 305.3 L296.8 306.5 L299.8 307.6 L302.9 308.7 L306.0 309.9 L309.0 311.0 L312.1 312.1 L315.1 313.2 L318.2 314.3 L321.3 315.3 L324.3 316.4 L327.4 317.5 L330.5 318.5 L333.5 319.6 L336.6 320.6 L339.6 321.6 L342.7 322.7 L345.8 323.7 L348.8 324.7 L351.9 325.7 L355.0 326.7 L358.0 327.7 L361.1 328.7 L364.1 329.6 L367.2 330.6 L370.3 331.6 L373.3 332.5" fill="none" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="303.3" y1="332.6" x2="303.3" y2="27.4" stroke="#b91c1c" stroke-width="2"/><circle cx="303.3" cy="51.1" r="3.5" fill="#b91c1c"/><circle cx="303.3" cy="308.9" r="3.5" fill="#b91c1c"/><circle cx="303.3" cy="180.0" r="3" fill="#374151"/>
<text x="295.3" y="41.1" font-size="13" text-anchor="end" font-weight="700">A(3, 2√3)</text><text x="295.3" y="328.9" font-size="13" text-anchor="end" font-weight="700">B(3, −2√3)</text><text x="309.3" y="196.0" font-size="12.5">C(3, 0)</text><text x="311.3" y="228.4" font-size="13" font-weight="700" fill="#b91c1c">x = 3</text><text x="379.3" y="33.5" font-size="13" font-weight="700" fill="#1d4ed8">y² = 4x</text><line x1="226.3" y1="132.9" x2="424.0" y2="140.0" stroke="#6b7280" stroke-width="1"/><text x="532.0" y="136.0" font-size="12.5" text-anchor="end">strip: height</text><text x="532.0" y="152.0" font-size="12.5" text-anchor="end">y = 2√x, width dx</text><text x="123.3" y="196.0" font-size="12.5" text-anchor="end">O</text><text x="418.0" y="172.0" font-size="13" text-anchor="middle" font-style="italic">x</text><text x="137.3" y="28.0" font-size="13" font-style="italic">y</text><text x="532.0" y="262.0" font-size="12.5" text-anchor="end" font-weight="700">Area = 2 × ∫₀³ 2√x dx</text><text x="532.0" y="280.0" font-size="12.5" text-anchor="end" font-weight="700">= 8√3 sq units</text></g></svg>
"""),
("circle", "Area of the circle x² + y² = a²: four times the quarter OAB, where a vertical strip has height √(a² − x²). Area = πa².", """
<svg viewBox="0 0 540 380" role="img" aria-labelledby="t-circle" xmlns="http://www.w3.org/2000/svg">
<title id="t-circle">Circle x squared plus y squared = a squared centred at the origin; the first-quadrant quarter OAB is shaded with a vertical strip; total area is 4 times the quarter</title>
<defs><marker id="ar-circle" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<circle cx="270.0" cy="190.0" r="125.9" fill="#1d4ed8" fill-opacity=".06" stroke="none"/>
<path d="M270.0 190.0 L395.9 190.0 L395.9 186.7 L395.8 183.4 L395.5 180.1 L395.2 176.8 L394.8 173.6 L394.4 170.3 L393.8 167.1 L393.2 163.8 L392.4 160.6 L391.6 157.4 L390.7 154.2 L389.8 151.1 L388.7 148.0 L387.6 144.9 L386.3 141.8 L385.0 138.8 L383.7 135.8 L382.2 132.8 L380.7 129.9 L379.1 127.0 L377.4 124.2 L375.6 121.4 L373.8 118.7 L371.9 116.0 L369.9 113.3 L367.9 110.8 L365.8 108.2 L363.6 105.7 L361.3 103.3 L359.0 101.0 L356.7 98.7 L354.3 96.4 L351.8 94.2 L349.2 92.1 L346.7 90.1 L344.0 88.1 L341.3 86.2 L338.6 84.4 L335.8 82.6 L333.0 80.9 L330.1 79.3 L327.2 77.8 L324.2 76.3 L321.2 75.0 L318.2 73.7 L315.1 72.4 L312.0 71.3 L308.9 70.2 L305.8 69.3 L302.6 68.4 L299.4 67.6 L296.2 66.8 L292.9 66.2 L289.7 65.6 L286.4 65.2 L283.2 64.8 L279.9 64.5 L276.6 64.2 L273.3 64.1 L270.0 64.1 Z" fill="#1d4ed8" fill-opacity=".18"/>
<path d="M333.0 190.0 L333.0 80.9 L340.5 85.7 L340.5 190.0 Z" fill="#ca8a04" fill-opacity=".65" stroke="#a16207"/>
<g stroke="#374151" stroke-width="1.4"><line x1="100.0" y1="190.0" x2="440.0" y2="190.0" marker-end="url(#ar-circle)"/><line x1="270.0" y1="360.0" x2="270.0" y2="20.0" marker-end="url(#ar-circle)"/></g><circle cx="270.0" cy="190.0" r="125.9" fill="none" stroke="#1d4ed8" stroke-width="2.4"/>
<circle cx="395.9" cy="190.0" r="3.5" fill="#b91c1c"/><circle cx="270.0" cy="64.1" r="3.5" fill="#b91c1c"/><circle cx="144.1" cy="190.0" r="3.5" fill="#b91c1c"/><circle cx="270.0" cy="315.9" r="3.5" fill="#b91c1c"/><text x="402.9" y="207.0" font-size="13" font-weight="700">A(a, 0)</text><text x="278.0" y="56.1" font-size="13" font-weight="700">B(0, a)</text><text x="137.1" y="207.0" font-size="12.5" text-anchor="end">(−a, 0)</text><text x="278.0" y="333.9" font-size="12.5">(0, −a)</text><text x="264.0" y="206.0" font-size="12.5" text-anchor="end">O</text><text x="438.0" y="182.0" font-size="13" text-anchor="middle" font-style="italic">x</text><text x="279.0" y="28.0" font-size="13" font-style="italic">y</text><line x1="368.2" y1="111.2" x2="455.0" y2="80.0" stroke="#6b7280" stroke-width="1"/><text x="452.0" y="62.0" font-size="13" font-weight="700" fill="#1d4ed8">x² + y² = a²</text><line x1="336.7" y1="130.0" x2="455.0" y2="160.0" stroke="#6b7280" stroke-width="1"/><text x="452.0" y="172.0" font-size="12.5">strip:</text><text x="452.0" y="188.0" font-size="12.5">y = √(a² − x²)</text><text x="452.0" y="204.0" font-size="12.5">width dx</text><text x="184.4" y="120.7" font-size="12.5" text-anchor="middle" font-weight="700">Area of circle</text><text x="184.4" y="136.7" font-size="12.5" text-anchor="middle" font-weight="700">= 4 × area OAB</text></g></svg>
"""),
("ellipse", "Area of the ellipse x²/a² + y²/b² = 1: four times the quarter OAB, where a vertical strip has height (b/a)√(a² − x²). Area = πab.", """
<svg viewBox="0 0 540 330" role="img" aria-labelledby="t-ellipse" xmlns="http://www.w3.org/2000/svg">
<title id="t-ellipse">Ellipse x squared over a squared plus y squared over b squared = 1 with a greater than b; the first-quadrant quarter OAB is shaded with a vertical strip</title>
<defs><marker id="ar-ellipse" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<ellipse cx="255.0" cy="155.0" rx="160.0" ry="100.0" fill="#7c3aed" fill-opacity=".06"/>
<path d="M255.0 155.0 L415.0 155.0 L414.9 152.4 L414.8 149.8 L414.5 147.2 L414.1 144.5 L413.6 141.9 L413.0 139.4 L412.3 136.8 L411.5 134.2 L410.6 131.7 L409.5 129.1 L408.4 126.6 L407.2 124.1 L405.8 121.6 L404.4 119.2 L402.8 116.7 L401.2 114.3 L399.4 111.9 L397.6 109.6 L395.6 107.3 L393.6 105.0 L391.4 102.8 L389.2 100.5 L386.9 98.4 L384.4 96.2 L381.9 94.1 L379.3 92.1 L376.7 90.1 L373.9 88.1 L371.1 86.2 L368.1 84.3 L365.1 82.5 L362.1 80.7 L358.9 79.0 L355.7 77.3 L352.4 75.7 L349.0 74.1 L345.6 72.6 L342.1 71.1 L338.6 69.7 L335.0 68.4 L331.3 67.1 L327.6 65.9 L323.9 64.7 L320.1 63.6 L316.2 62.6 L312.3 61.6 L308.4 60.7 L304.4 59.9 L300.4 59.1 L296.4 58.4 L292.4 57.8 L288.3 57.2 L284.2 56.7 L280.0 56.2 L275.9 55.9 L271.7 55.5 L267.6 55.3 L263.4 55.1 L259.2 55.0 L255.0 55.0 Z" fill="#7c3aed" fill-opacity=".18"/>
<path d="M335.0 155.0 L335.0 68.4 L344.0 71.9 L344.0 155.0 Z" fill="#ca8a04" fill-opacity=".65" stroke="#a16207"/>
<g stroke="#374151" stroke-width="1.4"><line x1="40.0" y1="155.0" x2="470.0" y2="155.0" marker-end="url(#ar-ellipse)"/><line x1="255.0" y1="290.0" x2="255.0" y2="20.0" marker-end="url(#ar-ellipse)"/></g><ellipse cx="255.0" cy="155.0" rx="160.0" ry="100.0" fill="none" stroke="#7c3aed" stroke-width="2.4"/>
<circle cx="415.0" cy="155.0" r="3.5" fill="#b91c1c"/><circle cx="255.0" cy="55.0" r="3.5" fill="#b91c1c"/><circle cx="95.0" cy="155.0" r="3.5" fill="#b91c1c"/><circle cx="255.0" cy="255.0" r="3.5" fill="#b91c1c"/><text x="421.0" y="172.0" font-size="13" font-weight="700">A(a, 0)</text><text x="263.0" y="47.0" font-size="13" font-weight="700">B(0, b)</text><text x="89.0" y="172.0" font-size="12.5" text-anchor="end">(−a, 0)</text><text x="263.0" y="273.0" font-size="12.5">(0, −b)</text><text x="249.0" y="171.0" font-size="12.5" text-anchor="end">O</text><text x="468.0" y="147.0" font-size="13" text-anchor="middle" font-style="italic">x</text><text x="264.0" y="28.0" font-size="13" font-style="italic">y</text><line x1="385.0" y1="96.7" x2="440.0" y2="40.0" stroke="#6b7280" stroke-width="1"/><text x="436.0" y="30.0" font-size="13" text-anchor="middle" font-weight="700" fill="#7c3aed">x²/a² + y²/b² = 1</text><line x1="339.5" y1="111.7" x2="452.0" y2="210.0" stroke="#6b7280" stroke-width="1"/><text x="484.0" y="214.0" font-size="12.5" text-anchor="middle">strip:</text><text x="484.0" y="230.0" font-size="12.5" text-anchor="middle">y = (b/a)√(a² − x²)</text><text x="484.0" y="246.0" font-size="12.5" text-anchor="middle">width dx</text><text x="183.0" y="110.0" font-size="12.5" text-anchor="middle" font-weight="700">Area = 4 × OAB</text><text x="183.0" y="126.0" font-size="12.5" text-anchor="middle" font-weight="700">= πab</text><text x="270.0" y="318.0" font-size="12.5" text-anchor="middle" fill="#4b5563">Here a &gt; b (major axis along the x-axis).</text></g></svg>
"""),
("cubic", "A curve on both sides of the x-axis: for y = x³ from x = −2 to x = 1, find each part separately and add the absolute values.", """
<svg viewBox="0 0 540 380" role="img" aria-labelledby="t-cubic" xmlns="http://www.w3.org/2000/svg">
<title id="t-cubic">Graph of y = x cubed from x = minus 2 to x = 1; the part between minus 2 and 0 lies below the x-axis with area 4, the part between 0 and 1 lies above with area one quarter</title>
<defs><marker id="ar-cubic" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<path d="M109.3 97.5 L109.3 336.1 L112.1 324.4 L114.8 313.1 L117.6 302.1 L120.3 291.5 L123.0 281.3 L125.8 271.5 L128.5 262.0 L131.3 252.9 L134.0 244.1 L136.7 235.6 L139.5 227.5 L142.2 219.7 L145.0 212.2 L147.7 205.1 L150.4 198.2 L153.2 191.6 L155.9 185.4 L158.7 179.4 L161.4 173.7 L164.1 168.2 L166.9 163.1 L169.6 158.2 L172.4 153.5 L175.1 149.1 L177.9 144.9 L180.6 141.0 L183.3 137.2 L186.1 133.7 L188.8 130.5 L191.6 127.4 L194.3 124.5 L197.0 121.8 L199.8 119.3 L202.5 117.0 L205.3 114.8 L208.0 112.8 L210.7 111.0 L213.5 109.3 L216.2 107.8 L219.0 106.4 L221.7 105.1 L224.4 104.0 L227.2 103.0 L229.9 102.1 L232.7 101.3 L235.4 100.6 L238.1 100.0 L240.9 99.5 L243.6 99.0 L246.4 98.6 L249.1 98.3 L251.9 98.1 L254.6 97.9 L257.3 97.8 L260.1 97.7 L262.8 97.6 L265.6 97.6 L268.3 97.6 L271.0 97.5 L273.8 97.5 Z" fill="#b91c1c" fill-opacity=".16"/>
<path d="M273.8 97.5 L273.8 97.5 L275.8 97.5 L277.9 97.5 L279.9 97.5 L282.0 97.5 L284.1 97.5 L286.1 97.4 L288.2 97.4 L290.2 97.3 L292.3 97.2 L294.3 97.1 L296.4 96.9 L298.4 96.7 L300.5 96.5 L302.6 96.3 L304.6 96.0 L306.7 95.6 L308.7 95.3 L310.8 94.8 L312.8 94.3 L314.9 93.8 L316.9 93.2 L319.0 92.6 L321.1 91.9 L323.1 91.1 L325.2 90.3 L327.2 89.4 L329.3 88.4 L331.3 87.3 L333.4 86.2 L335.4 85.0 L337.5 83.7 L339.6 82.3 L341.6 80.8 L343.7 79.2 L345.7 77.6 L347.8 75.8 L349.8 73.9 L351.9 72.0 L353.9 69.9 L356.0 67.7 L356.0 97.5 Z" fill="#1d4ed8" fill-opacity=".25"/>
<g stroke="#374151" stroke-width="1.4"><line x1="60.0" y1="97.5" x2="430.0" y2="97.5" marker-end="url(#ar-cubic)"/><line x1="273.8" y1="360.0" x2="273.8" y2="20.0" marker-end="url(#ar-cubic)"/></g><path d="M102.8 365.9 L105.6 352.8 L108.4 340.1 L111.3 327.8 L114.1 316.0 L116.9 304.5 L119.8 293.5 L122.6 282.9 L125.4 272.6 L128.3 262.8 L131.1 253.3 L134.0 244.2 L136.8 235.5 L139.6 227.1 L142.5 219.0 L145.3 211.3 L148.1 203.9 L151.0 196.9 L153.8 190.2 L156.7 183.8 L159.5 177.6 L162.3 171.8 L165.2 166.3 L168.0 161.0 L170.8 156.1 L173.7 151.4 L176.5 146.9 L179.3 142.7 L182.2 138.8 L185.0 135.1 L187.9 131.6 L190.7 128.3 L193.5 125.3 L196.4 122.4 L199.2 119.8 L202.0 117.4 L204.9 115.1 L207.7 113.0 L210.5 111.1 L213.4 109.4 L216.2 107.8 L219.1 106.3 L221.9 105.0 L224.7 103.9 L227.6 102.8 L230.4 101.9 L233.2 101.1 L236.1 100.4 L238.9 99.8 L241.8 99.3 L244.6 98.9 L247.4 98.5 L250.3 98.2 L253.1 98.0 L255.9 97.8 L258.8 97.7 L261.6 97.6 L264.4 97.6 L267.3 97.6 L270.1 97.5 L273.0 97.5 L275.8 97.5 L278.6 97.5 L281.5 97.5 L284.3 97.5 L287.1 97.4 L290.0 97.3 L292.8 97.2 L295.6 97.0 L298.5 96.7 L301.3 96.4 L304.2 96.0 L307.0 95.6 L309.8 95.0 L312.7 94.4 L315.5 93.6 L318.3 92.8 L321.2 91.8 L324.0 90.7 L326.9 89.5 L329.7 88.2 L332.5 86.7 L335.4 85.0 L338.2 83.2 L341.0 81.2 L343.9 79.1 L346.7 76.7 L349.5 74.2 L352.4 71.5 L355.2 68.6 L358.1 65.4 L360.9 62.1 L363.7 58.5 L366.6 54.7 L369.4 50.6 L372.2 46.3 L375.1 41.8 L377.9 37.0 L380.7 31.9 L383.6 26.5 L386.4 20.9" fill="none" stroke="#111827" stroke-width="2.4"/>
<line x1="109.3" y1="97.5" x2="109.3" y2="336.1" stroke="#374151" stroke-width="1.4" stroke-dasharray="5 4"/><line x1="356.0" y1="97.5" x2="356.0" y2="67.7" stroke="#374151" stroke-width="1.4" stroke-dasharray="5 4"/><circle cx="109.3" cy="336.1" r="3.5" fill="#b91c1c"/><circle cx="356.0" cy="67.7" r="3.5" fill="#1d4ed8"/><text x="103.3" y="340.1" font-size="12.5" text-anchor="end">(−2, −8)</text><text x="348.0" y="63.7" font-size="12.5" text-anchor="end">(1, 1)</text><text x="109.3" y="89.5" font-size="12.5" text-anchor="middle">x = −2</text><text x="360.0" y="113.5" font-size="12.5">x = 1</text><text x="267.8" y="91.5" font-size="12.5" text-anchor="end">O</text><text x="392.4" y="34.9" font-size="13" font-weight="700">y = x³</text><text x="428.0" y="89.5" font-size="13" text-anchor="middle" font-style="italic">x</text><text x="282.8" y="28.0" font-size="13" font-style="italic">y</text><line x1="199.8" y1="108.0" x2="300.0" y2="250.0" stroke="#6b7280" stroke-width="1"/><text x="304.0" y="254.0" font-size="12.5" font-weight="700" fill="#b91c1c">∫₋₂⁰ x³ dx = −4</text><text x="304.0" y="270.0" font-size="12.5" fill="#b91c1c">area = |−4| = 4</text><line x1="335.4" y1="93.1" x2="452.0" y2="110.0" stroke="#6b7280" stroke-width="1"/><text x="456.0" y="104.0" font-size="12.5" font-weight="700" fill="#1d4ed8">∫₀¹ x³ dx = ¼</text><text x="456.0" y="120.0" font-size="12.5" fill="#1d4ed8">area = ¼</text><text x="304.0" y="318.0" font-size="13" font-weight="700">Total area = 4 + ¼ = 17/4</text><text x="304.0" y="336.0" font-size="12.5" fill="#4b5563">(not −4 + ¼ = −15/4)</text></g></svg>
"""),
],
"formulas": [
("Area w.r.t. x-axis (vertical strips)", "A = ∫ₐᵇ y dx = ∫ₐᵇ f(x) dx, f(x) ≥ 0", "y = x², x = 1 to 2: A = 7/3"),
("Area w.r.t. y-axis (horizontal strips)", "A = ∫ x dy = ∫ g(y) dy, from y = c to y = d", "x² = 4y, y = 1 to 4: A = ∫₁⁴ 2√y dy = 28/3"),
("Curve below the x-axis", "A = |∫ₐᵇ f(x) dx|", "y = x³, x = −2 to 0: |−4| = 4"),
("Curve crosses the axis at x = c", "A = |∫ₐᶜ f(x) dx| + |integral from c to b of f(x) dx|", "y = x³, x = −2 to 1: 4 + ¼ = 17/4"),
("Circle x² + y² = a²", "4∫₀ᵃ √(a² − x²) dx = πa²", "x² + y² = 9: 9π"),
("Ellipse x²/a² + y²/b² = 1", "4∫₀ᵃ (b/a)√(a² − x²) dx = πab", "x²/16 + y²/9 = 1: 12π"),
("Parabola y² = 4ax and x = c", "2∫₀ᶜ 2√(ax) dx = (8/3)√a · c^(3/2)", "y² = 4x, x = 3: 8√3"),
("Key integral", "∫ √(a² − x²) dx = (x/2)√(a² − x²) + (a²/2) sin⁻¹(x/a) + C", "∫₀ᵃ √(a² − x²) dx = πa²/4"),
("Symmetry", "about x-axis or y-axis: × 2; about both: × 4", "circle, ellipse: 4 × first quadrant"),
],
"worked": [
("Find the area of the region bounded by y = x|x|, the x-axis and the ordinates x = −1 and x = 1. (1 mark)", """
<ol>
<li>For x ≥ 0, y = x² (above the axis); for x &lt; 0, y = −x² (below the axis). The two parts are mirror images through O.</li>
<li>Area = 2∫₀¹ x² dx = 2 × 1/3.</li>
</ol>
<p class="ans">Area = <b>2/3 sq units</b>. (Note ∫₋₁¹ x|x| dx = 0 because the function is odd — that is not the area.)</p>
"""),
("Find the area of the region bounded by the curve y = x², the x-axis and the lines x = 1 and x = 2. (2 marks)", """
<ol>
<li>y = x² ≥ 0, so the region lies above the x-axis between the ordinates x = 1 and x = 2.</li>
<li>A vertical strip has area y dx = x² dx, so A = ∫₁² x² dx = [x³/3]₁².</li>
<li>= 8/3 − 1/3 = 7/3.</li>
</ol>
<p class="ans">Area = <b>7/3 sq units</b>.</p>
"""),
("Find the area of the region bounded by y = cos x and the x-axis between x = 0 and x = 2π. (2 marks)", """
<ol>
<li>cos x ≥ 0 on [0, π/2] and [3π/2, 2π], and cos x ≤ 0 on [π/2, 3π/2].</li>
<li>Area = ∫₀^(π/2) cos x dx + |∫ from π/2 to 3π/2 of cos x dx| + ∫ from 3π/2 to 2π of cos x dx.</li>
<li>= [sin x]₀^(π/2) + |sin(3π/2) − sin(π/2)| + [sin 2π − sin(3π/2)] = 1 + |−1 − 1| + (0 + 1) = 1 + 2 + 1.</li>
</ol>
<p class="ans">Area = <b>4 sq units</b>. (Integrating straight from 0 to 2π gives 0, which is not the area.)</p>
"""),
("Using integration, find the area of the region bounded by the parabola y² = 4x and the line x = 3. (3 marks)", """
<ol>
<li><b>Sketch</b> (Fig. 2): y² = 4x opens to the right with vertex O. Putting x = 3 gives y² = 12, y = ±2√3, so the line meets the parabola at A(3, 2√3) and B(3, −2√3).</li>
<li>The region OAB is symmetric about the x-axis (y → −y leaves y² = 4x unchanged), so the area = 2 × area of the upper half OAC, where C(3, 0).</li>
<li>In the upper half, a vertical strip has height y = 2√x and width dx; x goes from 0 to 3. Area OAC = ∫₀³ 2√x dx = 2 × (2/3)[x^(3/2)]₀³ = (4/3) × 3√3 = 4√3.</li>
<li>Required area = 2 × 4√3.</li>
</ol>
<p class="ans">Area = <b>8√3 sq units</b> (≈ 13.86).</p>
"""),
("Find the area of the region in the first quadrant bounded by x² = 4y, the y-axis and the lines y = 2 and y = 4. (3 marks)", """
<ol>
<li>The region leans on the y-axis between two horizontal lines, so use <b>horizontal strips</b>. In the first quadrant x = 2√y.</li>
<li>A strip has length x = 2√y and thickness dy, with y from 2 to 4: A = ∫₂⁴ 2√y dy = 2 × (2/3)[y^(3/2)]₂⁴.</li>
<li>4^(3/2) = 8 and 2^(3/2) = 2√2, so A = (4/3)(8 − 2√2).</li>
</ol>
<p class="ans">Area = <b>(32 − 8√2)/3 sq units</b> (≈ 6.90).</p>
"""),
("Using integration, find the area of the region bounded by the line y = 3x + 2, the x-axis and the ordinates x = −1 and x = 1. (3 marks)", """
<ol>
<li>The line meets the x-axis where 3x + 2 = 0, i.e. at x = −2/3. For −1 ≤ x &lt; −2/3 the line is below the axis; for −2/3 &lt; x ≤ 1 it is above.</li>
<li>Let F(x) = 3x²/2 + 2x. Then F(−1) = −1/2, F(−2/3) = 2/3 − 4/3 = −2/3, F(1) = 7/2.</li>
<li>First part: ∫ from −1 to −2/3 of (3x + 2) dx = F(−2/3) − F(−1) = −2/3 + 1/2 = −1/6, so its area is 1/6.</li>
<li>Second part: ∫ from −2/3 to 1 of (3x + 2) dx = F(1) − F(−2/3) = 7/2 + 2/3 = 25/6.</li>
<li>Total = 1/6 + 25/6 = 26/6.</li>
</ol>
<p class="ans">Area = <b>13/3 sq units</b>. (Check: triangles ½ × ⅓ × 1 and ½ × (5/3) × 5.)</p>
"""),
("Using integration, find the area enclosed by the ellipse x²/16 + y²/9 = 1. (5 marks)", """
<ol>
<li><b>Sketch</b> (Fig. 4 with a = 4, b = 3): the ellipse meets the axes at (±4, 0) and (0, ±3). It is symmetric about both axes, so the area = 4 × area in the first quadrant, region OAB with A(4, 0), B(0, 3).</li>
<li>From the equation, y² = 9(1 − x²/16) = (9/16)(16 − x²), so in the first quadrant y = (3/4)√(16 − x²).</li>
<li>A vertical strip has area y dx; x runs from 0 to 4. Area OAB = (3/4)∫₀⁴ √(16 − x²) dx.</li>
<li>Using ∫ √(a² − x²) dx = (x/2)√(a² − x²) + (a²/2) sin⁻¹(x/a) with a = 4: [(x/2)√(16 − x²) + 8 sin⁻¹(x/4)]₀⁴ = (0 + 8 · π/2) − (0 + 0) = 4π.</li>
<li>Area OAB = (3/4) × 4π = 3π, so the whole area = 4 × 3π.</li>
</ol>
<p class="ans">Area of the ellipse = <b>12π sq units</b> (= πab with a = 4, b = 3).</p>
"""),
("Find the area of the smaller part of the circle x² + y² = a² cut off by the line x = a/√2. (5 marks)", """
<ol>
<li><b>Sketch</b>: the line x = a/√2 is parallel to the y-axis and meets the circle where y² = a² − a²/2 = a²/2, i.e. at P(a/√2, a/√2) and Q(a/√2, −a/√2). The smaller part is the cap to the right of the line, between x = a/√2 and x = a.</li>
<li>The cap is symmetric about the x-axis, so its area = 2 × (area above the x-axis) = 2∫ from a/√2 to a of √(a² − x²) dx.</li>
<li>Let F(x) = (x/2)√(a² − x²) + (a²/2) sin⁻¹(x/a). At x = a: F(a) = 0 + (a²/2)(π/2) = πa²/4.</li>
<li>At x = a/√2: √(a² − a²/2) = a/√2, so F = (a/(2√2))(a/√2) + (a²/2) sin⁻¹(1/√2) = a²/4 + (a²/2)(π/4) = a²/4 + πa²/8.</li>
<li>F(a) − F(a/√2) = πa²/4 − a²/4 − πa²/8 = πa²/8 − a²/4 = (a²/8)(π − 2).</li>
<li>Required area = 2 × (a²/8)(π − 2).</li>
</ol>
<p class="ans">Area = <b>(a²/4)(π − 2) sq units</b>. (Check with a = 1: (π − 2)/4 ≈ 0.285, well under half the circle's area π/2 ≈ 1.571, as a “smaller part” should be.)</p>
"""),
],
"mistakes": [
("Not drawing the figure", "Writing only the integral, with no sketch or shading.", "Always sketch, mark intersection points and shade the region — the figure carries marks."),
("Negative area", "∫₋₂⁰ x³ dx = −4, so the area is −4.", "An area is never negative: take |−4| = 4 sq units."),
("Integrating across a crossing point", "Area under y = 3x + 2 from −1 to 1 = ∫₋₁¹ (3x + 2) dx = 4.", "Split at x = −2/3 where y = 0: 1/6 + 25/6 = 13/3."),
("Forgetting symmetry", "Area bounded by y² = 4x and x = 3 = ∫₀³ 2√x dx = 4√3.", "That is only the upper half. Multiply by 2: 8√3."),
("Wrong variable in horizontal strips", "Area between x² = 4y, y-axis, y = 2, y = 4 written as ∫₂⁴ (x²/4) dx.", "With dy, the integrand must be x in terms of y: ∫₂⁴ 2√y dy."),
("Using the wrong root or radius", "Writing y = √(16 − x²) for x²/16 + y²/9 = 1.", "Solve properly: y = (3/4)√(16 − x²)."),
("Leaving out units", "Final answer 12π.", "Write 12π sq units (or the given unit squared)."),
],
"revision": [
"Area under y = f(x) ≥ 0 from x = a to x = b: A = ∫ₐᵇ y dx (vertical strips).",
"Area between x = g(y) ≥ 0 and the y-axis from y = c to y = d: A = ∫ x dy (horizontal strips).",
"Elementary area: dA = y dx or x dy; a sketch with a typical strip is part of the answer.",
"An area is always positive: if the curve is below the x-axis, take |∫ f(x) dx|.",
"If the curve crosses the axis inside [a, b], split at the crossing point and add absolute values.",
"Symmetric about one axis → × 2; about both axes → × 4 the first-quadrant area.",
"In the first quadrant take the positive root: y = √(a² − x²), y = 2√(ax).",
"∫ √(a² − x²) dx = (x/2)√(a² − x²) + (a²/2) sin⁻¹(x/a) + C; ∫₀ᵃ √(a² − x²) dx = πa²/4.",
"Circle x² + y² = a²: area = πa². Ellipse x²/a² + y²/b² = 1: area = πab.",
"y² = 4ax is symmetric about the x-axis; x² = 4ay is symmetric about the y-axis.",
"y² = 4x and x = 3: area = 8√3. In general y² = 4ax and x = c: (8/3)√a · c^(3/2).",
"y = x³, x = −2 to 1: area = 4 + ¼ = 17/4 (not −15/4).",
"y = cos x or y = sin x over 0 to 2π: area = 4 (the integral alone is 0).",
"Line y = mx + c: find where it meets the x-axis (x = −c/m) before integrating; check with triangle areas.",
"Write the answer in sq units.",
"Area between two curves is not in the 2026–27 syllabus.",
],
"practice": [
("chapters/integrals-12.html", "Integrals quiz (covers definite integrals and areas)"),
("cbse-class-12-maths-mock-papers.html", "Class 12 Maths mock papers"),
("virtual-labs/mathematics/20-integration-area-under-curve-lab.html", "Integration: Area Under a Curve virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
