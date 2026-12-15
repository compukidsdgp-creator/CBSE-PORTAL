"""Class 10 Mathematics — Chapter 11: Areas Related to Circles (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "areas-related-to-circles",
"class": "10", "subject": "Mathematics", "subject_slug": "maths", "number": 11,
"title": "Areas Related to Circles",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit VI · Mensuration",
"description": "CBSE Class 10 Maths Chapter 11 Areas Related to Circles notes: area of a sector, length of an arc, area and perimeter of a segment for 60°, 90° and 120°, with labelled figures, solved board questions and common mistakes.",
"glance": """
<p>A pizza slice, the area swept by a wiper and the beam of a lighthouse are all <b>sectors</b>: fractions of a circle fixed by the angle at the centre. This chapter finds the area and arc length of a sector, then subtracts a triangle to get the area of a <b>segment</b>. Every formula comes from one idea: an angle of θ out of 360° takes the fraction θ/360 of the whole circle. Segment questions use only central angles of 60°, 90° and 120°; sectors can have any angle.</p>
<ul>
  <li>Area of a sector and length of an arc, including finding θ or r backwards.</li>
  <li>Area of the minor and major segments when the chord subtends 60°, 90° or 120°.</li>
  <li>Perimeter of a sector (arc + 2r) and of a segment (arc + chord).</li>
  <li>Word problems: clock hands, tied animals, wipers, umbrellas, lighthouses.</li>
  <li>Case-study questions on equal designs around a circular table cover or brooch.</li>
</ul>
""",
"concepts": [
("What you need from earlier classes", """
<p>For a circle of radius r, <b>circumference = 2πr</b> and <b>area = πr²</b>. The number π is the constant ratio of circumference to diameter. It is irrational, so 22/7 and 3.14 are only approximations. Use the value the question gives; if none is given, NCERT tells you to take <b>π = 22/7</b>.</p>
<p>Check whether you are given the radius or the <b>diameter</b>, and find r first. If the circumference is given, use r = C/2π: a circumference of 22 cm gives r = 3.5 cm.</p>
"""),
("Sector and segment: two ways to cut a circle", """
<ul>
  <li>A <b>sector</b> is the part of the circular region enclosed by <b>two radii and the arc</b> between them. The angle between the radii is the <b>angle of the sector</b>, θ.</li>
  <li>A <b>segment</b> is the part of the circular region enclosed by <b>a chord and the arc</b> it cuts off.</li>
</ul>
<p>Two radii OA and OB make two sectors (Fig. 1, left). The smaller is the <b>minor sector</b>, with angle θ. The larger is the <b>major sector</b>, with angle <b>360° − θ</b>. In the same way a chord makes a <b>minor segment</b> and a <b>major segment</b> (Fig. 1, right). If a question says only “sector” or “segment”, it means the <b>minor</b> one.</p>
<p>A diameter is the special case: it divides the circle into two equal semicircles, so there is no minor or major part.</p>
"""),
("Area of a sector", """
<p>Think of the whole circle as a sector of angle 360°. Its area is πr². The area of a sector is proportional to its angle, so by the unitary method:</p>
<ul>
  <li>angle 360° at the centre → area πr²</li>
  <li>angle 1° at the centre → area πr²/360</li>
  <li>angle θ at the centre → area (πr²/360) × θ</li>
</ul>
<p class="eq">Area of a sector of angle θ = (θ/360) × πr²</p>
<p>Here θ is in degrees. A quadrant has θ = 90°, so its area is ¼πr²; a semicircle has θ = 180°, so its area is ½πr².</p>
<p><b>Example.</b> For r = 4 cm and θ = 30°, with π = 3.14, the sector area is (30/360) × 3.14 × 16 = 12.56/3 ≈ 4.19 cm². The major sector is the rest of the circle: 3.14 × 16 − 4.19 = 50.24 − 4.19 = 46.05 cm². You can also use the angle 360° − 30° = 330°; the answer is the same.</p>
<p class="eq">Area of major sector = πr² − area of minor sector</p>
"""),
("Length of an arc and perimeter of a sector", """
<p>The same argument works for length. The whole circle, 360°, has arc length 2πr, so an angle of θ cuts off the fraction θ/360 of it:</p>
<p class="eq">Length of arc, l = (θ/360) × 2πr</p>
<p>The boundary of a sector is made of the arc <b>and two radii</b>, so</p>
<p class="eq">Perimeter of a sector = l + 2r</p>
<p><b>Example.</b> If r = 21 cm and θ = 60°, then l = (60/360) × 2 × (22/7) × 21 = 22 cm and the perimeter is 22 + 42 = 64 cm.</p>
<p><b>Linking arc and area.</b> Since (θ/360) × πr² = ½ × [(θ/360) × 2πr] × r,</p>
<p class="eq">Area of a sector = ½ × l × r</p>
<p>This is the quickest route when the arc length or the perimeter is given and the angle is not. For the sector above, ½ × 22 × 21 = 231 cm².</p>
"""),
("Area of a segment: sector minus triangle", """
<p>Let chord AB subtend an angle θ at the centre O, and let P be a point on the minor arc (Fig. 2). Joining OA and OB makes the sector OAPB. This sector consists of the triangle OAB and the segment APB, so</p>
<p class="eq">Area of segment APB = area of sector OAPB − area of ΔOAB</p>
<p class="eq">Area of segment = (θ/360) × πr² − area of ΔOAB</p>
<p>The major segment is everything else in the circle:</p>
<p class="eq">Area of major segment = πr² − area of minor segment</p>
<p>Do not confuse the major segment with the major sector. The major <b>segment</b> is the major sector <b>plus</b> triangle OAB.</p>
"""),
("Area of triangle OAB for 60°, 90° and 120°", """
<p>The syllabus limits segment problems to these three angles. In each case the triangle can be found with Class 10 methods (Fig. 3).</p>
<ul>
  <li><b>θ = 60°.</b> OA = OB, so the base angles are equal, and each is (180° − 60°)/2 = 60°. The triangle is <b>equilateral</b> with side r. Area = (√3/4)r² and AB = r.</li>
  <li><b>θ = 90°.</b> The triangle is right-angled at O, with base r and height r. Area = ½r² and, by Pythagoras theorem, AB = r√2.</li>
  <li><b>θ = 120°.</b> Draw <b>OM ⊥ AB</b>. Then ΔAMO ≅ ΔBMO (RHS), so M is the mid-point of AB and ∠AOM = ∠BOM = 60°. In ΔOMA, OM = r cos 60° = r/2 and AM = r sin 60° = (√3/2)r. So AB = 2AM = r√3, and area = ½ × r√3 × r/2 = (√3/4)r².</li>
</ul>
<p>The triangles for 60° and 120° have the <b>same area</b>, but the sectors do not, so the segments are different.</p>
<p><b>Example.</b> For r = 21 cm and θ = 120° with π = 22/7, the sector is (120/360) × (22/7) × 441 = 462 cm². OM = 21/2 cm and AB = 21√3 cm, so the triangle is ½ × 21√3 × 21/2 = (441√3)/4 cm². The segment is</p>
<p class="eq">462 − (441√3)/4 = (21/4)(88 − 21√3) cm²</p>
<p>If no value of √3 is given, this exact form is a complete answer. With √3 = 1.73 it is about 271.27 cm².</p>
"""),
("Perimeter of a segment", """
<p>The boundary of a segment is its <b>arc and its chord</b>. No radius is included.</p>
<p class="eq">Perimeter of minor segment = (θ/360) × 2πr + chord AB</p>
<p>Use the chord lengths found above: r for 60°, r√2 for 90° and r√3 for 120°. For the major segment, add the same chord to the <b>major</b> arc.</p>
"""),
("Word problems: find the angle first", """
<p>In most applications the radius is stated and the angle is hidden in the story (Fig. 4). These are the NCERT situations; the last column gives each result so that you can test yourself.</p>
<table>
<tr><th>Situation</th><th>Angle and radius</th><th>Result</th></tr>
<tr><td>Minute hand of 14 cm, for 5 minutes</td><td>360° in 60 min is <b>6° per minute</b>, so θ = 30°; r = 14 cm</td><td>154/3 cm² swept</td></tr>
<tr><td>Horse tied at a corner of a 15 m square field with a 5 m rope</td><td>θ = 90°, the angle of the corner; r = rope = 5 m</td><td>19.625 m² (π = 3.14); with a 10 m rope 78.5 m², an increase of 58.875 m²</td></tr>
<tr><td>Brooch of diameter 35 mm with 5 diameters of wire</td><td>10 equal sectors, so θ = 36°; r = 35/2 mm</td><td>Wire = 110 + 5 × 35 = 285 mm; each sector 385/4 mm²</td></tr>
<tr><td>Umbrella with 8 equally spaced ribs, opened flat</td><td>θ = 360° ÷ 8 = 45°; r = 45 cm</td><td>22275/28 cm² between two ribs</td></tr>
<tr><td>Two wipers that do not overlap, each sweeping 115°</td><td>r = blade = 25 cm; take <b>2 ×</b> one sector</td><td>158125/126 cm² cleaned</td></tr>
<tr><td>Lighthouse beam over 80°, reaching 16.5 km</td><td>θ = 80°; r = 16.5 km</td><td>189.97 km² (π = 3.14)</td></tr>
</table>
<p>For an animal tied at a corner, also check that the rope is <b>not longer than the side</b> of a square field. Only then is the grazed region a complete quadrant.</p>
"""),
("Equal designs around a circle", """
<p>When six equal segments are cut off around a circle, as on a round table cover, their chords form a <b>regular hexagon</b> (Fig. 5). Each chord subtends 360° ÷ 6 = 60° at the centre, so every triangle is equilateral with side r.</p>
<p>For a cover of radius 28 cm with √3 = 1.7, one sector is (60/360) × (22/7) × 784 = 1232/3 cm² and one triangle is (1.7/4) × 784 = 333.2 cm². Six designs measure 6 × (1232/3 − 333.2) = 2464 − 1999.2 = <b>464.8 cm²</b>. At ₹0.35 per cm² the cost is ₹162.68.</p>
<p><b>Keep fractions until the last step.</b> Multiplying a rounded 77.47 by 6 gives 464.82, which no longer matches exactly.</p>
"""),
("Writing the answer for full marks", """
<ol>
  <li>Draw a small figure and <b>shade</b> the required region.</li>
  <li>Write r and θ with units, then the <b>formula</b>, then the substitution. The formula usually earns a mark.</li>
  <li>For a segment, show the sector and the triangle as <b>two separate results</b>, with the reason for the triangle’s area.</li>
  <li>Use only the given values of π and √3. Round off once, at the end.</li>
  <li>Give square units for area and plain units for arc length and perimeter.</li>
</ol>
"""),
],
"diagrams": [
("parts", "Two radii divide a circle into a minor and a major sector. A chord divides it into a minor and a major segment.", """
<svg viewBox="0 0 640 304" role="img" aria-labelledby="t-arparts" xmlns="http://www.w3.org/2000/svg">
<title id="t-arparts">A circle divided into minor and major sectors by two radii, and into minor and major segments by a chord</title>
<g font-family="Inter,Segoe UI,sans-serif" stroke-linejoin="round">
<circle cx="150.0" cy="140.0" r="100.0" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2.4"/>
<path d="M150.0 140.0 L92.6 221.9 A100.0 100.0 0 0 0 207.4 221.9 Z" fill="#fde68a" stroke="none" stroke-width="2.2" stroke-linejoin="round"/>
<line x1="150.0" y1="140.0" x2="92.6" y2="221.9" stroke="#1f2937" stroke-width="2.2" stroke-linecap="round"/>
<line x1="150.0" y1="140.0" x2="207.4" y2="221.9" stroke="#1f2937" stroke-width="2.2" stroke-linecap="round"/>
<path d="M136.2 159.7 A24.0 24.0 0 0 0 163.8 159.7" fill="none" stroke="#8a6500" stroke-width="2"/>
<circle cx="150.0" cy="140.0" r="100.0" fill="none" stroke="#1d4ed8" stroke-width="2.4"/>
<circle cx="150.0" cy="140.0" r="3.6" fill="#1f2937"/>
<circle cx="92.6" cy="221.9" r="3.6" fill="#1f2937"/>
<circle cx="207.4" cy="221.9" r="3.6" fill="#1f2937"/>
<text x="150.0" y="128.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">O</text>
<text x="80.6" y="237.9" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">A</text>
<text x="219.4" y="237.9" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">B</text>
<text x="150.0" y="186.0" font-size="17" font-weight="700" text-anchor="middle" fill="#8a6500">θ</text>
<text x="150.0" y="80.0" font-size="16" font-weight="700" text-anchor="middle" fill="#1d4ed8">major sector</text>
<text x="150.0" y="216.0" font-size="15" font-weight="700" text-anchor="middle" fill="#8a6500">minor</text>
<text x="150.0" y="232.0" font-size="15" font-weight="700" text-anchor="middle" fill="#8a6500">sector</text>
<text x="150.0" y="286.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Sectors: two radii + arc</text>
<circle cx="490.0" cy="140.0" r="100.0" fill="#dbeafe" stroke="#1d4ed8" stroke-width="2.4"/>
<path d="M403.4 190.0 A100.0 100.0 0 0 0 576.6 190.0 Z" fill="#bbf7d0" stroke="none" stroke-width="2.2"/>
<line x1="403.4" y1="190.0" x2="576.6" y2="190.0" stroke="#b91c1c" stroke-width="2.6" stroke-linecap="round"/>
<circle cx="490.0" cy="140.0" r="100.0" fill="none" stroke="#1d4ed8" stroke-width="2.4"/>
<circle cx="490.0" cy="140.0" r="3.6" fill="#1f2937"/>
<circle cx="403.4" cy="190.0" r="3.6" fill="#1f2937"/>
<circle cx="576.6" cy="190.0" r="3.6" fill="#1f2937"/>
<text x="490.0" y="128.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">O</text>
<text x="388.4" y="202.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">A</text>
<text x="591.6" y="202.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">B</text>
<text x="490.0" y="80.0" font-size="16" font-weight="700" text-anchor="middle" fill="#1d4ed8">major segment</text>
<text x="490.0" y="181.0" font-size="15" font-weight="700" text-anchor="middle" fill="#b91c1c">chord AB</text>
<text x="490.0" y="214.0" font-size="15" font-weight="700" text-anchor="middle" fill="#15803d">minor segment</text>
<text x="490.0" y="286.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Segments: chord + arc</text>
</g>
</svg>
"""),
("method", "Area of the segment APB = area of the sector OAPB − area of triangle OAB. This works for any minor segment.", """
<svg viewBox="0 0 640 252" role="img" aria-labelledby="t-armeth" xmlns="http://www.w3.org/2000/svg">
<title id="t-armeth">Area of segment APB equals area of sector OAPB minus area of triangle OAB</title>
<g font-family="Inter,Segoe UI,sans-serif" stroke-linejoin="round">
<g transform="translate(0 -125)"><path d="M110.0 160.0 L47.5 268.3 A125.0 125.0 0 0 0 172.5 268.3 Z" fill="#fde68a" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/><path d="M97.0 182.5 A26.0 26.0 0 0 0 123.0 182.5" fill="none" stroke="#8a6500" stroke-width="2"/><text x="110.0" y="204.0" font-size="16" font-weight="700" text-anchor="middle" fill="#8a6500">θ</text><circle cx="110.0" cy="160.0" r="3.6" fill="#1f2937"/><circle cx="47.5" cy="268.3" r="3.6" fill="#1f2937"/><circle cx="172.5" cy="268.3" r="3.6" fill="#1f2937"/><text x="110.0" y="149.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">O</text><text x="35.5" y="284.3" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">A</text><text x="184.5" y="284.3" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">B</text><path d="M320.0 160.0 L257.5 268.3 A125.0 125.0 0 0 0 382.5 268.3 Z" fill="none" stroke="#9ca3af" stroke-width="1.4" stroke-linejoin="round"/><polygon points="320.0,160.0 257.5,268.3 382.5,268.3" fill="#dbeafe" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/><path d="M307.0 182.5 A26.0 26.0 0 0 0 333.0 182.5" fill="none" stroke="#8a6500" stroke-width="2"/><text x="320.0" y="204.0" font-size="16" font-weight="700" text-anchor="middle" fill="#8a6500">θ</text><circle cx="320.0" cy="160.0" r="3.6" fill="#1f2937"/><circle cx="257.5" cy="268.3" r="3.6" fill="#1f2937"/><circle cx="382.5" cy="268.3" r="3.6" fill="#1f2937"/><text x="320.0" y="149.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">O</text><text x="245.5" y="284.3" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">A</text><text x="394.5" y="284.3" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">B</text><polygon points="530.0,160.0 467.5,268.3 592.5,268.3" fill="none" stroke="#9ca3af" stroke-width="1.4" stroke-linejoin="round"/><path d="M467.5 268.3 A125.0 125.0 0 0 0 592.5 268.3 Z" fill="#bbf7d0" stroke="#15803d" stroke-width="2.4"/><circle cx="530.0" cy="160.0" r="3.6" fill="#1f2937"/><circle cx="467.5" cy="268.3" r="3.6" fill="#1f2937"/><circle cx="592.5" cy="268.3" r="3.6" fill="#1f2937"/><text x="530.0" y="149.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">O</text><text x="455.5" y="284.3" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">A</text><text x="604.5" y="284.3" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">B</text></g>
<text x="215.0" y="105.0" font-size="34" font-weight="700" text-anchor="middle" fill="#1f2937">−</text>
<text x="425.0" y="105.0" font-size="34" font-weight="700" text-anchor="middle" fill="#1f2937">=</text>
<text x="110.0" y="212.0" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2937">sector OAPB</text>
<text x="320.0" y="212.0" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2937">triangle OAB</text>
<text x="530.0" y="212.0" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2937">segment APB</text>
<text x="110.0" y="236.0" font-size="16" font-weight="600" text-anchor="middle" fill="#8a6500">(θ/360) × πr²</text>
<text x="320.0" y="236.0" font-size="16" font-weight="600" text-anchor="middle" fill="#1d4ed8">½ × base × height</text>
<text x="530.0" y="236.0" font-size="16" font-weight="600" text-anchor="middle" fill="#15803d">the shaded part</text>
<circle cx="110.0" cy="160.0" r="3.6" fill="#1f2937"/>
<text x="110.0" y="178.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">P</text>
<circle cx="530.0" cy="160.0" r="3.6" fill="#1f2937"/>
<text x="530.0" y="178.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">P</text>
</g>
</svg>
"""),
("triangles", "Triangle OAB for the three central angles in the syllabus. For 120°, draw OM ⊥ AB to get two right triangles with 60° at O.", """
<svg viewBox="0 0 640 276" role="img" aria-labelledby="t-artri" xmlns="http://www.w3.org/2000/svg">
<title id="t-artri">Triangle OAB for central angles of 60, 90 and 120 degrees with its area and chord length</title>
<g font-family="Inter,Segoe UI,sans-serif" stroke-linejoin="round">
<path d="M52.0 151.8 A106.0 106.0 0 0 0 158.0 151.8 Z" fill="#bbf7d0" stroke="#15803d" stroke-width="1.8"/>
<polygon points="105.0,60.0 52.0,151.8 158.0,151.8" fill="#dbeafe" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/>
<path d="M95.0 77.3 A20.0 20.0 0 0 0 115.0 77.3" fill="none" stroke="#8a6500" stroke-width="2"/>
<circle cx="105.0" cy="60.0" r="3.6" fill="#1f2937"/>
<circle cx="52.0" cy="151.8" r="3.6" fill="#1f2937"/>
<circle cx="158.0" cy="151.8" r="3.6" fill="#1f2937"/>
<text x="105.0" y="48.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">O</text>
<text x="40.0" y="170.8" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">A</text>
<text x="170.0" y="170.8" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">B</text>
<text x="66.5" y="105.9" font-size="17" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<text x="143.5" y="105.9" font-size="17" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<text x="105.0" y="100.0" font-size="15" font-weight="700" text-anchor="middle" fill="#8a6500">60°</text>
<text x="105.0" y="144.8" font-size="17" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<text x="105.0" y="212.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">θ = 60°</text>
<text x="105.0" y="237.0" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2937">area = (√3/4) r²</text>
<text x="105.0" y="260.0" font-size="16" font-weight="500" text-anchor="middle" fill="#1f2937">chord AB = r</text>
<path d="M245.0 135.0 A106.0 106.0 0 0 0 395.0 135.0 Z" fill="#bbf7d0" stroke="#15803d" stroke-width="1.8"/>
<polygon points="320.0,60.0 245.0,135.0 395.0,135.0" fill="#dbeafe" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/>
<path d="M305.9 74.1 A20.0 20.0 0 0 0 334.1 74.1" fill="none" stroke="#8a6500" stroke-width="2"/>
<circle cx="320.0" cy="60.0" r="3.6" fill="#1f2937"/>
<circle cx="245.0" cy="135.0" r="3.6" fill="#1f2937"/>
<circle cx="395.0" cy="135.0" r="3.6" fill="#1f2937"/>
<text x="320.0" y="48.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">O</text>
<text x="233.0" y="154.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">A</text>
<text x="407.0" y="154.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">B</text>
<text x="270.5" y="97.5" font-size="17" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<text x="369.5" y="97.5" font-size="17" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<path d="M310.8 69.2 L320.0 78.4 L329.2 69.2" fill="none" stroke="#b91c1c" stroke-width="1.8"/>
<text x="320.0" y="101.0" font-size="15" font-weight="700" text-anchor="middle" fill="#8a6500">90°</text>
<text x="320.0" y="128.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1d4ed8">r√2</text>
<text x="320.0" y="212.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">θ = 90°</text>
<text x="320.0" y="237.0" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2937">area = ½ r²</text>
<text x="320.0" y="260.0" font-size="16" font-weight="500" text-anchor="middle" fill="#1f2937">chord AB = r√2</text>
<path d="M432.2 113.0 A106.0 106.0 0 0 0 615.8 113.0 Z" fill="#bbf7d0" stroke="#15803d" stroke-width="1.8"/>
<polygon points="524.0,60.0 432.2,113.0 615.8,113.0" fill="#dbeafe" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/>
<path d="M506.7 70.0 A20.0 20.0 0 0 0 541.3 70.0" fill="none" stroke="#8a6500" stroke-width="2"/>
<circle cx="524.0" cy="60.0" r="3.6" fill="#1f2937"/>
<circle cx="432.2" cy="113.0" r="3.6" fill="#1f2937"/>
<circle cx="615.8" cy="113.0" r="3.6" fill="#1f2937"/>
<text x="524.0" y="48.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">O</text>
<text x="424.2" y="132.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">A</text>
<text x="623.8" y="132.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">B</text>
<line x1="524.0" y1="60.0" x2="524.0" y2="113.0" stroke="#b91c1c" stroke-width="2" stroke-linecap="round" stroke-dasharray="5 4"/>
<path d="M524.0 104.0 L533.0 104.0 L533.0 113.0" fill="none" stroke="#b91c1c" stroke-width="1.8"/>
<circle cx="524.0" cy="113.0" r="3.6" fill="#1f2937"/>
<text x="524.0" y="133.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">M</text>
<text x="466.0" y="80.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<text x="582.0" y="80.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<text x="544.0" y="92.0" font-size="14" font-weight="700" text-anchor="middle" fill="#8a6500">60°</text>
<text x="509.0" y="103.0" font-size="14" font-weight="700" text-anchor="middle" fill="#b91c1c">r/2</text>
<text x="524.0" y="212.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">θ = 120°</text>
<text x="524.0" y="237.0" font-size="16" font-weight="700" text-anchor="middle" fill="#1f2937">area = (√3/4) r²</text>
<text x="524.0" y="260.0" font-size="16" font-weight="500" text-anchor="middle" fill="#1f2937">chord AB = r√3</text>
</g>
</svg>
"""),
("uses", "Reading the angle of the sector from the situation: the hand of a clock, an animal tied at the corner of a square field, and the ribs of an umbrella.", """
<svg viewBox="0 0 640 300" role="img" aria-labelledby="t-aruse" xmlns="http://www.w3.org/2000/svg">
<title id="t-aruse">Finding the sector angle for a minute hand, an animal tied at a corner and an umbrella with eight ribs</title>
<g font-family="Inter,Segoe UI,sans-serif" stroke-linejoin="round">
<circle cx="110.0" cy="120.0" r="82.0" fill="#fff" stroke="#1f2937" stroke-width="2.4"/>
<path d="M110.0 120.0 L167.2 87.0 A66.0 66.0 0 0 0 110.0 54.0 Z" fill="#fde68a" stroke="none" stroke-width="2.2" stroke-linejoin="round"/>
<line x1="192.0" y1="120.0" x2="184.0" y2="120.0" stroke="#1f2937" stroke-width="2" stroke-linecap="round"/>
<line x1="181.0" y1="79.0" x2="174.1" y2="83.0" stroke="#1f2937" stroke-width="2" stroke-linecap="round"/>
<line x1="151.0" y1="49.0" x2="147.0" y2="55.9" stroke="#1f2937" stroke-width="2" stroke-linecap="round"/>
<line x1="110.0" y1="38.0" x2="110.0" y2="46.0" stroke="#1f2937" stroke-width="2" stroke-linecap="round"/>
<line x1="69.0" y1="49.0" x2="73.0" y2="55.9" stroke="#1f2937" stroke-width="2" stroke-linecap="round"/>
<line x1="39.0" y1="79.0" x2="45.9" y2="83.0" stroke="#1f2937" stroke-width="2" stroke-linecap="round"/>
<line x1="28.0" y1="120.0" x2="36.0" y2="120.0" stroke="#1f2937" stroke-width="2" stroke-linecap="round"/>
<line x1="39.0" y1="161.0" x2="45.9" y2="157.0" stroke="#1f2937" stroke-width="2" stroke-linecap="round"/>
<line x1="69.0" y1="191.0" x2="73.0" y2="184.1" stroke="#1f2937" stroke-width="2" stroke-linecap="round"/>
<line x1="110.0" y1="202.0" x2="110.0" y2="194.0" stroke="#1f2937" stroke-width="2" stroke-linecap="round"/>
<line x1="151.0" y1="191.0" x2="147.0" y2="184.1" stroke="#1f2937" stroke-width="2" stroke-linecap="round"/>
<line x1="181.0" y1="161.0" x2="174.1" y2="157.0" stroke="#1f2937" stroke-width="2" stroke-linecap="round"/>
<line x1="110.0" y1="120.0" x2="110.0" y2="54.0" stroke="#1d4ed8" stroke-width="3" stroke-linecap="round"/>
<line x1="110.0" y1="120.0" x2="167.2" y2="87.0" stroke="#1d4ed8" stroke-width="3" stroke-linecap="round"/>
<path d="M127.3 110.0 A20.0 20.0 0 0 0 110.0 100.0" fill="none" stroke="#8a6500" stroke-width="2"/>
<circle cx="110.0" cy="120.0" r="3.6" fill="#1f2937"/>
<text x="130.0" y="84.0" font-size="15" font-weight="700" text-anchor="middle" fill="#8a6500">60°</text>
<text x="110.0" y="27.0" font-size="15" font-weight="700" text-anchor="middle" fill="#1f2937">12</text>
<text x="199.0" y="78.0" font-size="15" font-weight="700" text-anchor="middle" fill="#1f2937">2</text>
<text x="110.0" y="262.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Minute hand</text>
<text x="110.0" y="285.0" font-size="15" font-weight="500" text-anchor="middle" fill="#1f2937">10 minutes sweep 60°</text>
<rect x="245" y="45" width="155" height="155" fill="#dcfce7" stroke="#15803d" stroke-width="2.4"/>
<path d="M245.0 200.0 L333.0 200.0 A88.0 88.0 0 0 0 245.0 112.0 Z" fill="#86efac" stroke="#1f2937" stroke-width="2" stroke-linejoin="round"/>
<path d="M257.0 200.0 L257.0 188.0 L245.0 188.0" fill="none" stroke="#b91c1c" stroke-width="1.8"/>
<circle cx="245.0" cy="200.0" r="3.6" fill="#1f2937"/>
<text x="243.0" y="221.0" font-size="15" font-weight="700" text-anchor="middle" fill="#1f2937">peg</text>
<text x="289.0" y="219.0" font-size="15" font-weight="700" text-anchor="start" fill="#1d4ed8">rope r</text>
<line x1="245.0" y1="200.0" x2="333.0" y2="200.0" stroke="#1d4ed8" stroke-width="3" stroke-linecap="round"/>
<text x="281.0" y="168.0" font-size="15" font-weight="700" text-anchor="middle" fill="#15803d">grazed</text>
<text x="350.0" y="83.0" font-size="15" font-weight="700" text-anchor="middle" fill="#15803d">square field</text>
<text x="322.0" y="262.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Animal at a corner</text>
<text x="322.0" y="285.0" font-size="15" font-weight="500" text-anchor="middle" fill="#1f2937">corner of a square: 90°</text>
<circle cx="530.0" cy="120.0" r="82.0" fill="#eef4ff" stroke="#1d4ed8" stroke-width="2.4"/>
<path d="M530.0 120.0 L612.0 120.0 A82.0 82.0 0 0 0 588.0 62.0 Z" fill="#fde68a" stroke="none" stroke-width="2.2" stroke-linejoin="round"/>
<line x1="530.0" y1="120.0" x2="612.0" y2="120.0" stroke="#1f2937" stroke-width="2" stroke-linecap="round"/>
<line x1="530.0" y1="120.0" x2="588.0" y2="62.0" stroke="#1f2937" stroke-width="2" stroke-linecap="round"/>
<line x1="530.0" y1="120.0" x2="530.0" y2="38.0" stroke="#1f2937" stroke-width="2" stroke-linecap="round"/>
<line x1="530.0" y1="120.0" x2="472.0" y2="62.0" stroke="#1f2937" stroke-width="2" stroke-linecap="round"/>
<line x1="530.0" y1="120.0" x2="448.0" y2="120.0" stroke="#1f2937" stroke-width="2" stroke-linecap="round"/>
<line x1="530.0" y1="120.0" x2="472.0" y2="178.0" stroke="#1f2937" stroke-width="2" stroke-linecap="round"/>
<line x1="530.0" y1="120.0" x2="530.0" y2="202.0" stroke="#1f2937" stroke-width="2" stroke-linecap="round"/>
<line x1="530.0" y1="120.0" x2="588.0" y2="178.0" stroke="#1f2937" stroke-width="2" stroke-linecap="round"/>
<path d="M558.0 120.0 A28.0 28.0 0 0 0 549.8 100.2" fill="none" stroke="#8a6500" stroke-width="2"/>
<circle cx="530.0" cy="120.0" r="82.0" fill="none" stroke="#1d4ed8" stroke-width="2.4"/>
<circle cx="530.0" cy="120.0" r="3.6" fill="#1f2937"/>
<text x="577.0" y="112.0" font-size="15" font-weight="700" text-anchor="middle" fill="#8a6500">45°</text>
<text x="530.0" y="262.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Umbrella with 8 ribs</text>
<text x="530.0" y="285.0" font-size="15" font-weight="500" text-anchor="middle" fill="#1f2937">360° ÷ 8 = 45° each</text>
</g>
</svg>
"""),
("hexagon", "Six equal segments around a circle: their chords form a regular hexagon whose side equals the radius.", """
<svg viewBox="0 0 640 305" role="img" aria-labelledby="t-arhex" xmlns="http://www.w3.org/2000/svg">
<title id="t-arhex">A regular hexagon ABCDEF inside a circle leaves six equal segments</title>
<g font-family="Inter,Segoe UI,sans-serif" stroke-linejoin="round">
<circle cx="170.0" cy="150.0" r="122.0" fill="#bbf7d0" stroke="#15803d" stroke-width="2.4"/>
<polygon points="292.0,150.0 231.0,44.3 109.0,44.3 48.0,150.0 109.0,255.7 231.0,255.7" fill="#fff" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/>
<line x1="170.0" y1="150.0" x2="292.0" y2="150.0" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="5 4"/>
<line x1="170.0" y1="150.0" x2="231.0" y2="44.3" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="5 4"/>
<line x1="170.0" y1="150.0" x2="109.0" y2="44.3" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="5 4"/>
<line x1="170.0" y1="150.0" x2="48.0" y2="150.0" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="5 4"/>
<line x1="170.0" y1="150.0" x2="109.0" y2="255.7" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="5 4"/>
<line x1="170.0" y1="150.0" x2="231.0" y2="255.7" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="5 4"/>
<line x1="170.0" y1="150.0" x2="292.0" y2="150.0" stroke="#1d4ed8" stroke-width="2.6" stroke-linecap="round"/>
<line x1="170.0" y1="150.0" x2="231.0" y2="44.3" stroke="#1d4ed8" stroke-width="2.6" stroke-linecap="round"/>
<path d="M194.0 150.0 A24.0 24.0 0 0 0 182.0 129.2" fill="none" stroke="#8a6500" stroke-width="2"/>
<circle cx="170.0" cy="150.0" r="3.6" fill="#1f2937"/>
<circle cx="292.0" cy="150.0" r="3.6" fill="#1f2937"/>
<text x="307.0" y="156.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">A</text>
<circle cx="231.0" cy="44.3" r="3.6" fill="#1f2937"/>
<text x="238.5" y="37.4" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">B</text>
<circle cx="109.0" cy="44.3" r="3.6" fill="#1f2937"/>
<text x="101.5" y="37.4" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">C</text>
<circle cx="48.0" cy="150.0" r="3.6" fill="#1f2937"/>
<text x="33.0" y="156.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">D</text>
<circle cx="109.0" cy="255.7" r="3.6" fill="#1f2937"/>
<text x="101.5" y="274.6" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">E</text>
<circle cx="231.0" cy="255.7" r="3.6" fill="#1f2937"/>
<text x="238.5" y="274.6" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">F</text>
<text x="138.0" y="141.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1f2937">O</text>
<text x="208.6" y="135.0" font-size="15" font-weight="700" text-anchor="middle" fill="#8a6500">60°</text>
<text x="238.0" y="170.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<text x="252.0" y="105.2" font-size="17" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<line x1="268.6" y1="93.1" x2="352.0" y2="66.0" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round"/>
<text x="358.0" y="64.0" font-size="16" font-weight="700" text-anchor="start" fill="#15803d">one segment (design)</text>
<text x="358.0" y="86.0" font-size="16" font-weight="500" text-anchor="start" fill="#1f2937">= sector − ΔOAB</text>
<text x="358.0" y="136.0" font-size="16" font-weight="500" text-anchor="start" fill="#1f2937">6 equal sectors, 60° each</text>
<text x="358.0" y="162.0" font-size="16" font-weight="500" text-anchor="start" fill="#1f2937">6 equilateral triangles of side r</text>
<text x="358.0" y="206.0" font-size="16" font-weight="700" text-anchor="start" fill="#15803d">Total design area</text>
<text x="358.0" y="230.0" font-size="17" font-weight="700" text-anchor="start" fill="#1f2937">= πr² − 6 × (√3/4) r²</text>
</g>
</svg>
"""),
],
"formulas": [
("Circle", "C = 2πr, area = πr²", "r = 7 cm ⇒ C = 44 cm, area = 154 cm²"),
("Area of a sector", "(θ/360) × πr²", "r = 6 cm, θ = 60° ⇒ 132/7 cm²"),
("Length of an arc", "l = (θ/360) × 2πr", "r = 21 cm, θ = 60° ⇒ 22 cm"),
("Sector from its arc", "area = ½ × l × r", "l = 22 cm, r = 21 cm ⇒ 231 cm²"),
("Perimeter of a sector", "l + 2r", "22 + 42 = 64 cm"),
("Major sector", "πr² − minor sector", "angle = 360° − θ"),
("Minor segment", "sector − area of ΔOAB", "r = 10 cm, 90°: 78.5 − 50 = 28.5 cm²"),
("Major segment", "πr² − minor segment", "314 − 28.5 = 285.5 cm²"),
("ΔOAB for 60°", "(√3/4) r², chord = r", "r = 14 cm ⇒ 49√3 cm²"),
("ΔOAB for 90°", "½ r², chord = r√2", "r = 14 cm ⇒ 98 cm²"),
("ΔOAB for 120°", "(√3/4) r², chord = r√3", "r = 14 cm ⇒ 49√3 cm²"),
("Perimeter of a segment", "l + chord", "r = 21 cm, 60°: 22 + 21 = 43 cm"),
("Minute hand", "6° in each minute", "20 minutes ⇒ 120°"),
],
"worked": [
("The perimeter of a sector of a circle of radius 10.5 cm and central angle 60° is: (a) 11 cm (b) 21 cm (c) 32 cm (d) 57.75 cm. (1 mark)", """
<p>Arc = (60/360) × 2 × (22/7) × 10.5 = 11 cm. Perimeter = arc + 2r = 11 + 21 = 32 cm.</p>
<p class="ans"><b>(c) 32 cm.</b> Option (a) is the arc alone and option (b) is only the two radii. Option (d) is the number you get for the area, 57.75 cm².</p>
"""),
("The minute hand of a wall clock is 10.5 cm long. Find the area it sweeps between 9:00 a.m. and 9:20 a.m. (Use π = 22/7) (2 marks)", """
<ol>
<li>The minute hand turns 360° in 60 minutes, so in 20 minutes it turns (360°/60) × 20 = 120°.</li>
<li>Area swept = (θ/360) × πr² = (120/360) × (22/7) × 10.5 × 10.5 = (1/3) × 346.5 = 115.5.</li>
</ol>
<p class="ans"><b>Area swept = 115.5 cm²</b></p>
"""),
("The area of a sector of a circle of radius 14 cm is 154 cm². Find the angle of the sector and the length of its arc. (Use π = 22/7) (2 marks)", """
<ol>
<li>(θ/360) × (22/7) × 14 × 14 = 154, so (θ/360) × 616 = 154 and θ = (154 × 360)/616 = 90°.</li>
<li>Arc length = (90/360) × 2 × (22/7) × 14 = ¼ × 88 = 22 cm.</li>
</ol>
<p class="ans"><b>Angle = 90°, arc = 22 cm.</b> Check: ½ × l × r = ½ × 22 × 14 = 154 cm².</p>
"""),
("Prove that the area of a sector of radius r and arc length l is ½lr. Hence find the area and the angle of a sector of radius 10.5 cm whose perimeter is 43 cm. (Use π = 22/7) (3 marks)", """
<ol>
<li><b>Proof.</b> If the angle is θ, then l = (θ/360) × 2πr and the area is (θ/360) × πr². Now (θ/360) × πr² = ½ × [(θ/360) × 2πr] × r = ½lr.</li>
<li><b>Arc.</b> Perimeter = l + 2r, so l = 43 − 2 × 10.5 = 22 cm. Area = ½ × 22 × 10.5 = 115.5 cm².</li>
<li><b>Angle.</b> (θ/360) × 2 × (22/7) × 10.5 = 22, so (θ/360) × 66 = 22 and θ = 120°.</li>
</ol>
<p class="ans"><b>Area = 115.5 cm² and θ = 120°</b></p>
"""),
("A chord of a circle of radius 14 cm subtends a right angle at the centre. Find the areas of the corresponding minor and major segments. (Use π = 22/7) (3 marks)", """
<ol>
<li>Let the chord be AB and the centre O. Area of sector OAB = (90/360) × (22/7) × 14 × 14 = ¼ × 616 = 154 cm².</li>
<li>ΔOAB is right-angled at O with OA = OB = 14 cm, so its area = ½ × 14 × 14 = 98 cm².</li>
<li>Minor segment = 154 − 98 = 56 cm². Major segment = area of circle − minor segment = 616 − 56 = 560 cm².</li>
</ol>
<p class="ans"><b>Minor segment = 56 cm², major segment = 560 cm²</b></p>
"""),
("A goat is tied to a peg at one corner of a grassy field in the shape of an equilateral triangle of side 25 m, with a rope 10.5 m long. Find the area it can graze, and the increase in this area if the rope is replaced by one 21 m long. (Use π = 22/7, √3 = 1.73) (3 marks)", """
<ol>
<li>Each angle of an equilateral triangle is 60°, so the grazed region is a sector with θ = 60°. The distance from the corner to the opposite side is (√3/2) × 25 ≈ 21.6 m. Both ropes are shorter than this, so the complete sector lies inside the field.</li>
<li>With r = 10.5 m: area = (60/360) × (22/7) × 10.5 × 10.5 = 346.5/6 = 57.75 m².</li>
<li>With r = 21 m: area = (60/360) × (22/7) × 21 × 21 = 1386/6 = 231 m². Increase = 231 − 57.75 = 173.25 m².</li>
</ol>
<p class="ans"><b>Grazing area = 57.75 m²; increase = 173.25 m².</b> Doubling the rope makes the area four times as large, because area depends on r².</p>
"""),
("A chord AB of a circle with centre O and radius 14 cm subtends an angle of 120° at the centre. Find (i) the area of the minor segment, (ii) the area of the major segment, and (iii) the perimeter of the minor segment. (Use π = 22/7, √3 = 1.73) (5 marks)", """
<ol>
<li><b>Sector.</b> Area of sector OAB = (120/360) × (22/7) × 14 × 14 = 616/3 ≈ 205.33 cm².</li>
<li><b>Triangle.</b> Draw OM ⊥ AB. In ΔOMA and ΔOMB, OA = OB (radii), OM is common and ∠OMA = ∠OMB = 90°, so the triangles are congruent (RHS). Hence AM = BM and ∠AOM = ½ × 120° = 60°.</li>
<li>OM = 14 cos 60° = 7 cm and AM = 14 sin 60° = 7√3 cm. So AB = 14√3 cm and the area of ΔOAB = ½ × 14√3 × 7 = 49√3 = 49 × 1.73 = 84.77 cm².</li>
<li><b>(i)</b> Minor segment = 205.33 − 84.77 = 120.56 cm².</li>
<li><b>(ii)</b> Major segment = 616 − 120.56 = 495.44 cm².</li>
<li><b>(iii)</b> Arc AB = (120/360) × 2 × (22/7) × 14 = 88/3 ≈ 29.33 cm. Chord AB = 14 × 1.73 = 24.22 cm. Perimeter = 29.33 + 24.22 = 53.55 cm.</li>
</ol>
<p class="ans"><b>(i) 120.56 cm² (ii) 495.44 cm² (iii) 53.55 cm</b> (all approximate)</p>
"""),
("Case study. A circular stage of radius 7 m is partly covered by a carpet in the shape of a regular hexagon whose six vertices lie on the edge of the stage. The six equal parts left uncovered are to be painted. (i) What angle does each side of the carpet subtend at the centre? (ii) What is the length of each side of the carpet? (iii) Find the area to be painted and the cost of painting at ₹200 per m². OR Find the perimeter of one painted part. (Use π = 22/7, √3 = 1.73) (4 marks: 1 + 1 + 2)", """
<ol>
<li><b>(i)</b> The six equal sides subtend equal angles at the centre, so each angle = 360°/6 = <b>60°</b>.</li>
<li><b>(ii)</b> The triangle formed by one side and two radii has OA = OB and ∠AOB = 60°, so it is equilateral. Each side = radius = <b>7 m</b>.</li>
<li><b>(iii)</b> Area of stage = (22/7) × 49 = 154 m². Area of carpet = 6 × (√3/4) × 49 = 6 × (1.73/4) × 49 = 127.155 m². Area to be painted = 154 − 127.155 = 26.845 m². Cost = 26.845 × 200 = ₹5,369.</li>
<li><b>OR</b> Arc = (60/360) × 2 × (22/7) × 7 = 22/3 m. Perimeter of one part = arc + chord = 22/3 + 7 = 43/3 ≈ 14.33 m.</li>
</ol>
<p class="ans"><b>(i) 60° (ii) 7 m (iii) 26.845 m² and ₹5,369 OR 43/3 m ≈ 14.33 m</b></p>
"""),
],
"mistakes": [
("Using the diameter as the radius", "Diameter 35 mm, so area = π × 35².", "Halve it first: r = 35/2 mm, then area = π × (35/2)²."),
("Leaving the radii out of the perimeter", "Perimeter of sector = (θ/360) × 2πr.", "That is only the arc. Perimeter of sector = arc + 2r."),
("Adding radii to a segment", "Perimeter of segment = arc + 2r.", "A segment is bounded by a chord: perimeter = arc + chord AB."),
("Stopping at the sector", "Giving (θ/360) × πr² as the area of the segment.", "Subtract the triangle: segment = sector − area of ΔOAB."),
("Treating every triangle as equilateral", "For θ = 120°, the triangle is equilateral, so AB = r.", "Only θ = 60° gives an equilateral triangle. For 120°, draw OM ⊥ AB and get AB = r√3."),
("Confusing major sector and major segment", "Major segment = πr² − area of minor sector.", "Major segment = πr² − area of minor segment."),
("Wrong angle for the minute hand", "In 5 minutes the hand turns 5°.", "It turns 6° in each minute, so 5 minutes is 30°."),
],
"revision": [
"Sector = two radii + arc; segment = chord + arc.",
"“Sector” or “segment” without any other word means the minor one.",
"Area of sector = (θ/360) × πr²; length of arc = (θ/360) × 2πr.",
"Area of sector = ½ × arc × radius: use it when the arc or perimeter is given.",
"Perimeter of sector = arc + 2r; perimeter of segment = arc + chord.",
"Angle of the major sector = 360° − θ.",
"Minor segment = sector − triangle OAB; major segment = circle − minor segment.",
"Segment questions use only 60°, 90° and 120°; a sector can have any angle.",
"60°: triangle is equilateral, area (√3/4)r², chord r.",
"90°: triangle is right-angled, area ½r², chord r√2.",
"120°: draw OM ⊥ AB; OM = r/2, chord r√3, area (√3/4)r².",
"Minute hand: 6° per minute. Hour hand: 30° per hour.",
"n equal sectors have 360°/n each: 8 ribs give 45°, 10 parts give 36°.",
"Six equal segments: the chords form a regular hexagon of side r.",
"If the radius is doubled with the same angle, the arc doubles but the area becomes four times.",
"Use the given π and √3, keep fractions, and round off only at the end.",
],
"practice": [
("cbse-class-10-maths-standard-mock-tests.html", "Class 10 Mathematics Standard mock tests"),
("cbse-class-10-maths-basic-mock-tests.html", "Class 10 Mathematics Basic mock tests"),
("virtual-labs/mathematics/index.html", "Mathematics virtual labs"),
("formula-board/", "Formula Board revision cards"),
],
}
