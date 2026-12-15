"""Class 10 Mathematics — Chapter 12: Surface Areas and Volumes (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "surface-areas-and-volumes",
"class": "10", "subject": "Mathematics", "subject_slug": "maths", "number": 12,
"title": "Surface Areas and Volumes",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit VI · Mensuration",
"description": "CBSE Class 10 Maths Chapter 12 Surface Areas and Volumes notes: surface area and volume of combinations of cubes, cuboids, cylinders, cones, spheres and hemispheres, with labelled figures, solved board questions and common mistakes.",
"glance": """
<p>A tent, a medicine capsule and an ice-cream cone are all made by joining two simple solids. This chapter finds the surface area and volume of such combinations. Two ideas carry it. For <b>surface area</b>, add only the surfaces you can still see and touch, because the joined faces disappear. For <b>volume</b>, simply add the parts, or subtract what has been scooped out.</p>
<ul>
  <li>Cone on a hemisphere or cylinder: toys, tents, rockets.</li>
  <li>Cubes joined end to end, and a hemisphere on or inside a cube.</li>
  <li>Solids with a conical or hemispherical cavity.</li>
  <li>Finding a missing height from a given volume or total length.</li>
  <li>Cost of canvas, paint or polish; mass, capacity and water displaced.</li>
</ul>
""",
"concepts": [
("The solids you must know first", """
<p>The syllabus asks for combinations of <b>any two</b> of these: cubes, cuboids, spheres, hemispheres, right circular cylinders and right circular cones. Every answer is built from their formulas, which you met in earlier classes (Fig. 1).</p>
<ul>
  <li><b>Curved surface area (CSA)</b> leaves out the flat ends. <b>Total surface area (TSA)</b> includes them.</li>
  <li>A cone has two heights. The <b>height h</b> is used for volume and the <b>slant height l</b> for surface area. They are linked by Pythagoras theorem:</li>
</ul>
<p class="eq">l = √(r² + h²)</p>
<p>Watch for the triples 3-4-5, 5-12-13, 7-24-25, 8-15-17 and 20-21-29: they give l without a long square root.</p>
"""),
("Surface area of a combination: count only what you can touch", """
<p>When two solids are joined, the faces that meet are hidden inside. So the surface area of the new solid is <b>not</b> the sum of the two total surface areas.</p>
<p class="eq">TSA of new solid = sum of the areas of all exposed surfaces</p>
<p><b>Two cubes joined.</b> Two cubes of volume 64 cm³ have edge 4 cm. Joined end to end they form a cuboid 8 cm × 4 cm × 4 cm, whose surface area is 2(32 + 16 + 32) = 160 cm². The separate cubes had 2 × 96 = 192 cm². The missing 32 cm² is the <b>two</b> faces of 16 cm² that were pressed together.</p>
"""),
("Solids joined at equal bases", """
<p>If both solids have the same radius, the circles at the joint cover each other completely. Both vanish and only curved surfaces are left (Fig. 2).</p>
<p class="eq">Cone on hemisphere: TSA = πrl + 2πr² = πr(l + 2r)</p>
<p><b>NCERT example: the playing top (lattu).</b> A top is a cone surmounted by a hemisphere. Its whole height is 5 cm and its diameter is 3.5 cm. So r = 1.75 cm, the height of the cone is 5 − 1.75 = 3.25 cm, and l = √(1.75² + 3.25²) ≈ 3.7 cm. The area to colour is (22/7) × 1.75 × (3.7 + 3.5) = 39.6 cm² (approx.).</p>
<p>The same thinking gives these three:</p>
<ul>
  <li><b>Capsule</b> (cylinder with a hemisphere at each end): TSA = 2πrh + 4πr². For total length 14 mm and diameter 5 mm, h = 14 − 5 = 9 mm and the area is 220 mm².</li>
  <li><b>Tent</b> (cylinder with a conical top): canvas = 2πrh + πrl. The floor is not covered with canvas. For a cylinder of height 2.1 m and diameter 4 m with slant height 2.8 m, the canvas is 44 m², which costs ₹22,000 at ₹500 per m².</li>
  <li><b>Vessel</b> (hollow hemisphere with a hollow cylinder above it): inner surface = 2πrh + 2πr². For diameter 14 cm and total height 13 cm, h = 13 − 7 = 6 cm and the area is 572 cm².</li>
</ul>
"""),
("When one face is bigger than the other", """
<p>Now only <b>part</b> of the larger face is covered. Take away the covered circle and add the new curved surface (Fig. 3, left).</p>
<p class="eq">Hemisphere on a cube: TSA = 6a² − πr² + 2πr² = 6a² + πr²</p>
<p>For a decorative block with a cube of edge 5 cm and a hemisphere of diameter 4.2 cm on top, TSA = 150 + (22/7) × 2.1² = 150 + 13.86 = 163.86 cm². If a hemisphere sits on a cube of side 7 cm, its <b>greatest</b> diameter is 7 cm, and then TSA = 294 + 38.5 = 332.5 cm².</p>
<p><b>The exposed ring.</b> In NCERT’s toy rocket, a cone of base diameter 5 cm is mounted on a cylinder of base diameter 3 cm. The base of the cone is wider, so a ring is left uncovered (Fig. 4). The rocket is 26 cm tall and the cone is 6 cm high, so l = √(2.5² + 6²) = 6.5 cm and the cylinder is 20 cm high. With π = 3.14:</p>
<ul>
  <li>Orange (cone) = πRl + πR² − πr² = 3.14 × (16.25 + 6.25 − 2.25) = 63.585 cm²</li>
  <li>Yellow (cylinder) = 2πrh + πr² = 3.14 × (60 + 2.25) = 195.465 cm². Here the one base at the bottom <b>is</b> exposed, so it is included.</li>
</ul>
"""),
("Solids with a part hollowed out", """
<p>Scooping out a piece removes material but <b>adds</b> a new inside surface. The volume falls, while the surface area usually rises.</p>
<ul>
  <li><b>Hemispherical depression in a cube</b> (Fig. 3, right). If the diameter equals the edge l, then r = l/2 and TSA = 6l² + π(l/2)² = ¼l²(π + 24).</li>
  <li><b>Bird-bath.</b> A cylinder of height 1.45 m and radius 30 cm has a hemispherical depression at one end. TSA = 2πrh + 2πr² = 2πr(h + r) = 2 × (22/7) × 30 × 175 = 33,000 cm² = 3.3 m². NCERT counts the curved surface and the depression.</li>
  <li><b>Conical cavity.</b> A cylinder has height 2.4 cm and diameter 1.4 cm. A cone of the same height and diameter is hollowed out. The exposed parts are the cylinder’s curved surface, <b>one</b> base and the inside of the cone: 2πrh + πr² + πrl. Here l = 2.5 cm and TSA = 17.6 cm², which is 18 cm² to the nearest cm².</li>
  <li><b>Both ends scooped.</b> A cylinder of height 10 cm and radius 3.5 cm with a hemisphere scooped out of each end has no flat face left: TSA = 2πrh + 4πr² = 374 cm².</li>
</ul>
<p>Fig. 5 compares these shapes. Notice that the capsule and the cylinder scooped at both ends have the same area formula, although h means something different in each.</p>
"""),
("Volume of a combination", """
<p>Joining two solids hides surfaces but destroys no space. So volumes are simply added, and a removed piece is subtracted.</p>
<p class="eq">Volume = V₁ + V₂  (joined)      Volume = V₁ − V₂  (hollowed out)</p>
<p><b>Solid toy in a cylinder.</b> A hemisphere is surmounted by a cone of height 2 cm and base diameter 4 cm. With π = 3.14, its volume is (2/3)πr³ + (1/3)πr²h = (2/3)π(8) + (1/3)π(8) = 8π = 25.12 cm³. The cylinder that just encloses the toy has radius 2 cm and height 2 + 2 = 4 cm, so its volume is 16π. The difference is 8π = 25.12 cm³.</p>
<p><b>Apparent and actual capacity.</b> A juice glass of inner diameter 5 cm and height 10 cm has a hemispherical raised bottom. It appears to hold πr²h = 196.25 cm³. The bump takes up (2/3)πr³ = 32.71 cm³, so it really holds 163.54 cm³ (π = 3.14).</p>
<p><b>Shed.</b> A cuboid 15 m × 7 m × 8 m is topped by a <b>half</b> cylinder of diameter 7 m and length 15 m. Its volume is 840 + ½ × (22/7) × 3.5² × 15 = 1128.75 m³. Machinery of 300 m³ and 20 workers taking 0.08 m³ each leave 1128.75 − 300 − 1.6 = 827.15 m³ of air.</p>
"""),
("NCERT volume problems: what to add and what to subtract", """
<p>Try each one yourself and compare your result with the last column.</p>
<table>
<tr><th>Situation</th><th>Plan</th><th>Result</th></tr>
<tr><td>Cone on a hemisphere, both of radius 1 cm, height of cone equal to its radius</td><td>(1/3)π + (2/3)π</td><td>π cm³</td></tr>
<tr><td>Model: cylinder with a cone at each end; length 12 cm, diameter 3 cm, each cone 2 cm high</td><td>cylinder is 12 − 4 = 8 cm long; add two cones</td><td>66 cm³</td></tr>
<tr><td>45 gulab jamuns shaped like capsules, length 5 cm, diameter 2.8 cm, with 30% syrup</td><td>h = 2.2 cm; 30% of 45 × one volume</td><td>about 338 cm³</td></tr>
<tr><td>Pen stand: cuboid 15 × 10 × 3.5 cm with 4 conical holes, radius 0.5 cm, depth 1.4 cm</td><td>cuboid − 4 cones</td><td>523.53 cm³</td></tr>
<tr><td>Inverted cone (height 8 cm, radius 5 cm) full of water; lead shots of radius 0.5 cm push out one-fourth</td><td>¼ of cone ÷ one sphere</td><td>100 shots</td></tr>
<tr><td>Iron pole: cylinder 220 cm high, diameter 24 cm, with a cylinder 60 cm high, radius 8 cm on top</td><td>add volumes; × 8 g per cm³ (π = 3.14)</td><td>892.26 kg</td></tr>
<tr><td>Cone (height 120 cm) on a hemisphere, both of radius 60 cm, placed in a cylinder full of water, radius 60 cm, height 180 cm</td><td>cylinder − (cone + hemisphere)</td><td>1.131 m³ of water left</td></tr>
<tr><td>Spherical vessel of diameter 8.5 cm with a cylindrical neck 8 cm long, 2 cm wide</td><td>sphere + cylinder (π = 3.14)</td><td>346.51 cm³, so a reading of 345 cm³ is not correct</td></tr>
</table>
<p>A solid that is completely under water pushes out a volume of water <b>equal to its own volume</b>. Useful units: 1 cm³ = 1 mL, 1000 cm³ = 1 litre and 1 m³ = 1000 litres = 10⁶ cm³.</p>
"""),
("Writing the answer for full marks", """
<ol>
  <li><b>Sketch</b> the solid and mark r, h and l. Halve any diameter first.</li>
  <li>Get the missing height from the total: subtract r for each hemisphere and h for each cone.</li>
  <li>Write the plan in words: “TSA = CSA of cone + CSA of hemisphere”. Then write the formula and substitute.</li>
  <li><b>Take out the common factor</b> πr before putting in 22/7. It saves time and avoids slips.</li>
  <li>Use the π you are given, or 22/7 if none is given. Round off only at the end, and write cm² for area and cm³ for volume.</li>
</ol>
<p>Melting one solid into another shape and the frustum of a cone are no longer in the syllabus.</p>
"""),
],
"diagrams": [
("solids", "The building blocks of every question in this chapter, with their dimensions. CSA = curved surface area, TSA = total surface area, V = volume.", """
<svg viewBox="0 28 640 288" role="img" aria-labelledby="t-svsol" xmlns="http://www.w3.org/2000/svg">
<title id="t-svsol">Cuboid, cylinder, cone, sphere and hemisphere with dimensions and formulas</title>
<g font-family="Inter,Segoe UI,sans-serif" stroke-linejoin="round">
<path d="M22 86 h66 v64 h-66 Z" fill="#dbeafe" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/>
<path d="M22 86 l26 -20 h66 l-26 20 Z" fill="#eff6ff" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/>
<path d="M88 86 l26 -20 v64 l-26 20 Z" fill="#bfdbfe" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/>
<text font-family="Cambria Math,Georgia,serif" font-style="italic" x="55.0" y="169.0" font-size="20" font-weight="700" text-anchor="middle" fill="#1d4ed8">l</text>
<text x="12.0" y="123.0" font-size="17" font-weight="700" text-anchor="middle" fill="#b91c1c">h</text>
<text x="110.0" y="152.0" font-size="17" font-weight="700" text-anchor="middle" fill="#15803d">b</text>
<path d="M160.0 62.0 L160.0 150.0 A38.0 16.1 0 0 0 236.0 150.0 L236.0 62.0" fill="#bbf7d0" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/><path d="M160.0 150.0 A38.0 16.1 0 0 1 236.0 150.0" fill="none" stroke="#6b7280" stroke-width="1.6" stroke-linejoin="round" stroke-dasharray="5 4"/><ellipse cx="198.0" cy="62.0" rx="38.0" ry="16.1" fill="#f0fdf4" stroke="#1f2937" stroke-width="2.2"/>
<circle cx="198.0" cy="62.0" r="3" fill="#1f2937"/>
<line x1="198.0" y1="62.0" x2="236.0" y2="62.0" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/>
<text x="216.0" y="75.0" font-size="15" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<line x1="198.0" y1="62.0" x2="198.0" y2="150.0" stroke="#b91c1c" stroke-width="2" stroke-linecap="round" stroke-dasharray="5 4"/>
<text x="187.0" y="112.0" font-size="17" font-weight="700" text-anchor="middle" fill="#b91c1c">h</text>
<path d="M325.0 46.0 L283.6 147.0 A42.0 17.7 0 1 0 366.4 147.0 Z" fill="#fde68a" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/><path d="M283.0 150.0 A42.0 17.7 0 0 1 367.0 150.0" fill="none" stroke="#6b7280" stroke-width="1.6" stroke-linejoin="round" stroke-dasharray="5 4"/>
<circle cx="325.0" cy="150.0" r="3" fill="#1f2937"/>
<line x1="325.0" y1="150.0" x2="367.0" y2="150.0" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/>
<text x="343.0" y="163.0" font-size="15" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<line x1="325.0" y1="46.0" x2="325.0" y2="150.0" stroke="#b91c1c" stroke-width="2" stroke-linecap="round" stroke-dasharray="5 4"/>
<text x="315.0" y="118.0" font-size="17" font-weight="700" text-anchor="middle" fill="#b91c1c">h</text>
<text font-family="Cambria Math,Georgia,serif" font-style="italic" x="355.0" y="94.0" font-size="20" font-weight="700" text-anchor="middle" fill="#8a6500">l</text>
<circle cx="450" cy="106" r="46" fill="#fed7aa" stroke="#1f2937" stroke-width="2.2"/>
<path d="M404.0 106.0 A46.0 19.4 0 0 0 496.0 106.0" fill="none" stroke="#6b7280" stroke-width="1.6" stroke-linejoin="round"/>
<path d="M404.0 106.0 A46.0 19.4 0 0 1 496.0 106.0" fill="none" stroke="#6b7280" stroke-width="1.6" stroke-linejoin="round" stroke-dasharray="5 4"/>
<circle cx="450.0" cy="106.0" r="3" fill="#1f2937"/>
<line x1="450.0" y1="106.0" x2="496.0" y2="106.0" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/>
<text x="471.0" y="119.0" font-size="15" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<path d="M527.0 88.0 A48.0 48.0 0 0 0 623.0 88.0" fill="#e9d5ff" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/><ellipse cx="575.0" cy="88.0" rx="48.0" ry="20.3" fill="#faf5ff" stroke="#1f2937" stroke-width="2.2"/>
<circle cx="575.0" cy="88.0" r="3" fill="#1f2937"/>
<line x1="575.0" y1="88.0" x2="623.0" y2="88.0" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/>
<text x="596.0" y="102.0" font-size="15" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<text x="68.0" y="200.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Cuboid</text>
<text x="68.0" y="226.0" font-size="14.5" font-weight="600" text-anchor="middle" fill="#1f2937">TSA</text>
<text x="68.0" y="249.0" font-size="14.5" font-weight="600" text-anchor="middle" fill="#1f2937">2(lb + bh + hl)</text>
<text x="68.0" y="272.0" font-size="14.5" font-weight="700" text-anchor="middle" fill="#15803d">V = lbh</text>
<text x="198.0" y="200.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Cylinder</text>
<text x="198.0" y="226.0" font-size="14.5" font-weight="600" text-anchor="middle" fill="#1f2937">CSA 2πrh</text>
<text x="198.0" y="249.0" font-size="14.5" font-weight="600" text-anchor="middle" fill="#1f2937">TSA 2πr(h + r)</text>
<text x="198.0" y="272.0" font-size="14.5" font-weight="700" text-anchor="middle" fill="#15803d">V = πr²h</text>
<text x="325.0" y="200.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Cone</text>
<text x="325.0" y="226.0" font-size="14.5" font-weight="600" text-anchor="middle" fill="#1f2937">CSA πrl</text>
<text x="325.0" y="249.0" font-size="14.5" font-weight="600" text-anchor="middle" fill="#1f2937">TSA πr(l + r)</text>
<text x="325.0" y="272.0" font-size="14.5" font-weight="700" text-anchor="middle" fill="#15803d">V = (1/3)πr²h</text>
<text x="450.0" y="200.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Sphere</text>
<text x="450.0" y="226.0" font-size="14.5" font-weight="600" text-anchor="middle" fill="#1f2937">CSA 4πr²</text>
<text x="450.0" y="249.0" font-size="14.5" font-weight="600" text-anchor="middle" fill="#1f2937">TSA 4πr²</text>
<text x="450.0" y="272.0" font-size="14.5" font-weight="700" text-anchor="middle" fill="#15803d">V = (4/3)πr³</text>
<text x="575.0" y="200.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Hemisphere</text>
<text x="575.0" y="226.0" font-size="14.5" font-weight="600" text-anchor="middle" fill="#1f2937">CSA 2πr²</text>
<text x="575.0" y="249.0" font-size="14.5" font-weight="600" text-anchor="middle" fill="#1f2937">TSA 3πr²</text>
<text x="575.0" y="272.0" font-size="14.5" font-weight="700" text-anchor="middle" fill="#15803d">V = (2/3)πr³</text>
<text x="325.0" y="302.0" font-size="15" font-weight="600" text-anchor="middle" fill="#8a6500">Cone: slant height l = √(r² + h²), found from the right triangle inside it</text>
</g>
</svg>
"""),
("join", "A cone joined to a hemisphere of the same radius. Only the two curved surfaces can be seen and touched.", """
<svg viewBox="0 0 640 314" role="img" aria-labelledby="t-svjoin" xmlns="http://www.w3.org/2000/svg">
<title id="t-svjoin">Cone plus hemisphere makes a toy whose surface is the two curved surfaces</title>
<g font-family="Inter,Segoe UI,sans-serif" stroke-linejoin="round">
<path d="M105.0 40.0 L48.3 152.9 A58.0 24.5 0 1 0 161.7 152.9 Z" fill="#fde68a" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/><path d="M47.0 158.0 A58.0 24.5 0 0 1 163.0 158.0" fill="none" stroke="#6b7280" stroke-width="1.6" stroke-linejoin="round" stroke-dasharray="5 4"/>
<circle cx="105.0" cy="158.0" r="3" fill="#1f2937"/>
<line x1="105.0" y1="158.0" x2="163.0" y2="158.0" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/>
<text x="132.0" y="173.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<text font-family="Cambria Math,Georgia,serif" font-style="italic" x="144.0" y="96.0" font-size="21" font-weight="700" text-anchor="middle" fill="#8a6500">l</text>
<text x="200.0" y="165.0" font-size="32" font-weight="700" text-anchor="middle" fill="#1f2937">+</text>
<path d="M237.0 125.0 A58.0 58.0 0 0 0 353.0 125.0" fill="#dbeafe" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/><ellipse cx="295.0" cy="125.0" rx="58.0" ry="24.5" fill="#eff6ff" stroke="#1f2937" stroke-width="2.2"/>
<circle cx="295.0" cy="125.0" r="3" fill="#1f2937"/>
<line x1="295.0" y1="125.0" x2="353.0" y2="125.0" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/>
<text x="322.0" y="140.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<text x="395.0" y="165.0" font-size="32" font-weight="700" text-anchor="middle" fill="#1f2937">=</text>
<path d="M437.0 150.0 A58.0 58.0 0 0 0 553.0 150.0 A58.0 24.5 0 0 0 437.0 150.0" fill="#dbeafe" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/>
<path d="M495.0 32.0 L438.3 144.9 A58.0 24.5 0 1 0 551.7 144.9 Z" fill="#fde68a" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/><path d="M437.0 150.0 A58.0 24.5 0 0 1 553.0 150.0" fill="none" stroke="#6b7280" stroke-width="1.6" stroke-linejoin="round" stroke-dasharray="5 4"/>
<circle cx="495.0" cy="150.0" r="3" fill="#1f2937"/>
<line x1="495.0" y1="150.0" x2="553.0" y2="150.0" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/>
<text x="522.0" y="165.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<line x1="571.0" y1="32.0" x2="571.0" y2="208.0" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round"/>
<line x1="565.0" y1="32.0" x2="577.0" y2="32.0" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round"/>
<line x1="565.0" y1="208.0" x2="577.0" y2="208.0" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round"/>
<text x="581.0" y="112.0" font-size="14.5" font-weight="600" text-anchor="start" fill="#1f2937">total</text>
<text x="581.0" y="130.0" font-size="14.5" font-weight="600" text-anchor="start" fill="#1f2937">height</text>
<text x="581.0" y="150.0" font-size="14.5" font-weight="700" text-anchor="start" fill="#1f2937">= h + r</text>
<text x="105.0" y="240.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Cone</text>
<text x="105.0" y="264.0" font-size="15.5" font-weight="700" text-anchor="middle" fill="#8a6500">use CSA = πrl</text>
<text x="295.0" y="240.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Hemisphere</text>
<text x="295.0" y="264.0" font-size="15.5" font-weight="700" text-anchor="middle" fill="#1d4ed8">use CSA = 2πr²</text>
<text x="495.0" y="240.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Solid toy</text>
<text x="495.0" y="264.0" font-size="15.5" font-weight="700" text-anchor="middle" fill="#15803d">πrl + 2πr² = πr(l + 2r)</text>
<text x="320.0" y="298.0" font-size="15" font-weight="600" text-anchor="middle" fill="#b91c1c">The two flat circles of area πr² are pressed together and hidden: do not count them.</text>
</g>
</svg>
"""),
("cube", "A hemisphere added to a cube, and the same hemisphere removed from it. The surface area is the same; the volumes differ.", """
<svg viewBox="0 42 640 324" role="img" aria-labelledby="t-svcube" xmlns="http://www.w3.org/2000/svg">
<title id="t-svcube">Cube with a hemisphere on top and cube with a hemispherical hollow</title>
<g font-family="Inter,Segoe UI,sans-serif" stroke-linejoin="round">
<polygon points="77.3,108.1 179.1,134.9 179.1,243.7 77.3,216.8" fill="#dbeafe" stroke="#1f2937" stroke-width="2.2"/><polygon points="242.7,91.9 179.1,134.9 179.1,243.7 242.7,200.7" fill="#bfdbfe" stroke="#1f2937" stroke-width="2.2"/><polygon points="140.9,65.1 242.7,91.9 179.1,134.9 77.3,108.1" fill="#eff6ff" stroke="#1f2937" stroke-width="2.2"/>
<ellipse cx="160.0" cy="100.0" rx="44.0" ry="18.6" fill="#fff" stroke="#6b7280" stroke-width="1.4"/>
<path d="M116.0 100.0 A44.0 44.0 0 0 1 204.0 100.0 A44.0 18.6 0 0 1 116.0 100.0 Z" fill="#fed7aa" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/><path d="M116.0 100.0 A44.0 18.6 0 0 1 204.0 100.0" fill="none" stroke="#6b7280" stroke-width="1.6" stroke-linejoin="round" stroke-dasharray="5 4"/>
<circle cx="160.0" cy="100.0" r="3" fill="#1f2937"/>
<line x1="160.0" y1="100.0" x2="204.0" y2="100.0" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/>
<text x="179.0" y="113.0" font-size="15" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<text x="64.3" y="167.4" font-size="18" font-weight="700" text-anchor="middle" fill="#b91c1c">a</text>
<polygon points="397.3,108.1 499.1,134.9 499.1,243.7 397.3,216.8" fill="#dbeafe" stroke="#1f2937" stroke-width="2.2"/><polygon points="562.7,91.9 499.1,134.9 499.1,243.7 562.7,200.7" fill="#bfdbfe" stroke="#1f2937" stroke-width="2.2"/><polygon points="460.9,65.1 562.7,91.9 499.1,134.9 397.3,108.1" fill="#eff6ff" stroke="#1f2937" stroke-width="2.2"/>
<ellipse cx="480.0" cy="100.0" rx="44.0" ry="18.6" fill="#fb923c" stroke="#1f2937" stroke-width="2.2"/>
<path d="M436.0 100 A44 44 0 0 0 524.0 100" fill="none" stroke="#8a6500" stroke-width="1.8" stroke-linejoin="round" stroke-dasharray="5 4"/>
<circle cx="480.0" cy="100.0" r="3" fill="#1f2937"/>
<line x1="480.0" y1="100.0" x2="524.0" y2="100.0" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/>
<text x="499.0" y="113.0" font-size="15" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<text x="384.3" y="167.4" font-size="18" font-weight="700" text-anchor="middle" fill="#b91c1c">a</text>
<text x="160.0" y="270.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Hemisphere fixed on a face</text>
<text x="480.0" y="270.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Hemisphere hollowed out</text>
<text x="160.0" y="294.0" font-size="16" font-weight="600" text-anchor="middle" fill="#1f2937">Volume = a³ + (2/3)πr³</text>
<text x="480.0" y="294.0" font-size="16" font-weight="600" text-anchor="middle" fill="#1f2937">Volume = a³ − (2/3)πr³</text>
<text x="320.0" y="328.0" font-size="17" font-weight="700" text-anchor="middle" fill="#15803d">Both: TSA = 6a² − πr² + 2πr² = 6a² + πr²</text>
<text x="320.0" y="352.0" font-size="14.5" font-weight="500" text-anchor="middle" fill="#1f2937">(six faces, less the circle that is lost, plus the new curved surface)</text>
</g>
</svg>
"""),
("ring", "A toy rocket whose cone is wider than its cylinder. A ring of the cone’s base stays exposed and must be painted.", """
<svg viewBox="0 0 640 332" role="img" aria-labelledby="t-svring" xmlns="http://www.w3.org/2000/svg">
<title id="t-svring">Toy rocket in side view and from below showing the exposed ring</title>
<g font-family="Inter,Segoe UI,sans-serif" stroke-linejoin="round">
<path d="M135.6 91.6 L135.6 283.6 A14.4 2.9 0 0 0 164.4 283.6 L164.4 91.6" fill="#fde68a" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/><path d="M135.6 283.6 A14.4 2.9 0 0 1 164.4 283.6" fill="none" stroke="#6b7280" stroke-width="1.6" stroke-linejoin="round" stroke-dasharray="5 4"/>
<path d="M150.0 34.0 L126.1 91.2 A24.0 4.8 0 1 0 173.9 91.2 Z" fill="#fdba74" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/><path d="M126.0 91.6 A24.0 4.8 0 0 1 174.0 91.6" fill="none" stroke="#6b7280" stroke-width="1.6" stroke-linejoin="round" stroke-dasharray="5 4"/>
<line x1="92.0" y1="34.0" x2="92.0" y2="283.6" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round"/>
<line x1="86.0" y1="34.0" x2="98.0" y2="34.0" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round"/>
<line x1="86.0" y1="283.6" x2="98.0" y2="283.6" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round"/>
<text x="84.0" y="150.0" font-size="15.5" font-weight="700" text-anchor="end" fill="#1f2937">26 cm</text>
<line x1="190.0" y1="34.0" x2="190.0" y2="91.6" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round"/>
<line x1="184.0" y1="34.0" x2="196.0" y2="34.0" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round"/>
<line x1="184.0" y1="91.6" x2="196.0" y2="91.6" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round"/>
<text x="200.0" y="68.0" font-size="15.5" font-weight="700" text-anchor="start" fill="#1f2937">6 cm</text>
<line x1="190.0" y1="91.6" x2="190.0" y2="283.6" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round"/>
<line x1="184.0" y1="91.6" x2="196.0" y2="91.6" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round"/>
<line x1="184.0" y1="283.6" x2="196.0" y2="283.6" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round"/>
<text x="200.0" y="196.0" font-size="15.5" font-weight="700" text-anchor="start" fill="#1f2937">20 cm</text>
<text x="150.0" y="318.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Side view</text>
<circle cx="430" cy="150" r="105" fill="#fdba74" stroke="#1f2937" stroke-width="2.2"/><circle cx="430" cy="150" r="63" fill="#fde68a" stroke="#1f2937" stroke-width="2.2"/>
<circle cx="430.0" cy="150.0" r="3" fill="#1f2937"/>
<line x1="430.0" y1="150.0" x2="493.0" y2="150.0" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/>
<text x="461.0" y="168.0" font-size="15" font-weight="700" text-anchor="middle" fill="#1d4ed8">r = 1.5</text>
<line x1="430.0" y1="150.0" x2="344.0" y2="210.2" stroke="#b91c1c" stroke-width="2.2" stroke-linecap="round"/>
<text x="401.0" y="200.0" font-size="15" font-weight="700" text-anchor="start" fill="#b91c1c">R = 2.5</text>
<text x="430.0" y="76.0" font-size="15" font-weight="700" text-anchor="middle" fill="#1f2937">exposed ring</text>
<text x="430.0" y="114.0" font-size="14.5" font-weight="700" text-anchor="middle" fill="#8a6500">base of</text>
<text x="430.0" y="131.0" font-size="14.5" font-weight="700" text-anchor="middle" fill="#8a6500">cylinder</text>
<text x="430.0" y="282.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Seen from below</text>
<text x="430.0" y="306.0" font-size="16" font-weight="700" text-anchor="middle" fill="#15803d">ring = πR² − πr² = π(R² − r²)</text>
</g>
</svg>
"""),
("hollow", "Read h before using a formula, then count every surface that can be touched, including the inside of a hollow.", """
<svg viewBox="0 0 640 318" role="img" aria-labelledby="t-svhol" xmlns="http://www.w3.org/2000/svg">
<title id="t-svhol">Capsule, cylinder with a conical cavity and cylinder with hemispheres scooped from both ends</title>
<g font-family="Inter,Segoe UI,sans-serif" stroke-linejoin="round">
<path d="M72 84 L148 84 A36 36 0 0 1 148 156 L72 156 A36 36 0 0 1 72 84 Z" fill="#dbeafe" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/>
<line x1="72.0" y1="84.0" x2="72.0" y2="156.0" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="5 4"/>
<line x1="148.0" y1="84.0" x2="148.0" y2="156.0" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="5 4"/>
<circle cx="148.0" cy="120.0" r="3" fill="#1f2937"/>
<line x1="148.0" y1="120.0" x2="184.0" y2="120.0" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/>
<text x="164.0" y="114.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<circle cx="72.0" cy="120.0" r="3" fill="#1f2937"/>
<line x1="36.0" y1="120.0" x2="72.0" y2="120.0" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/>
<text x="56.0" y="114.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<line x1="72.0" y1="120.0" x2="148.0" y2="120.0" stroke="#b91c1c" stroke-width="2" stroke-linecap="round" stroke-dasharray="5 4"/>
<text x="110.0" y="112.0" font-size="18" font-weight="700" text-anchor="middle" fill="#b91c1c">h</text>
<line x1="36.0" y1="182.0" x2="184.0" y2="182.0" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round"/>
<line x1="36.0" y1="176.0" x2="36.0" y2="188.0" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round"/>
<line x1="184.0" y1="176.0" x2="184.0" y2="188.0" stroke="#6b7280" stroke-width="1.6" stroke-linecap="round"/>
<text x="110.0" y="203.0" font-size="15" font-weight="700" text-anchor="middle" fill="#1f2937">whole length L</text>
<path d="M273.0 62.0 L273.0 200.0 A52.0 22.0 0 0 0 377.0 200.0 L377.0 62.0" fill="#bbf7d0" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/><path d="M273.0 200.0 A52.0 22.0 0 0 1 377.0 200.0" fill="none" stroke="#6b7280" stroke-width="1.6" stroke-linejoin="round" stroke-dasharray="5 4"/>
<ellipse cx="325.0" cy="62.0" rx="52.0" ry="22.0" fill="#fde68a" stroke="#1f2937" stroke-width="2.2"/>
<path d="M273 62 L325 200 L377 62" fill="none" stroke="#8a6500" stroke-width="2" stroke-linejoin="round" stroke-dasharray="5 4"/>
<line x1="325.0" y1="62.0" x2="325.0" y2="200.0" stroke="#b91c1c" stroke-width="2" stroke-linecap="round" stroke-dasharray="5 4"/>
<circle cx="325.0" cy="62.0" r="3" fill="#1f2937"/>
<line x1="325.0" y1="62.0" x2="377.0" y2="62.0" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/>
<text x="348.0" y="77.0" font-size="15" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<text x="316.0" y="118.0" font-size="17" font-weight="700" text-anchor="middle" fill="#b91c1c">h</text>
<text font-family="Cambria Math,Georgia,serif" font-style="italic" x="362.0" y="134.0" font-size="21" font-weight="700" text-anchor="middle" fill="#8a6500">l</text>
<path d="M489.0 50.0 L489.0 202.0 A46.0 19.4 0 0 0 581.0 202.0 L581.0 50.0" fill="#fed7aa" stroke="#1f2937" stroke-width="2.2" stroke-linejoin="round"/><path d="M489.0 202.0 A46.0 19.4 0 0 1 581.0 202.0" fill="none" stroke="#6b7280" stroke-width="1.6" stroke-linejoin="round" stroke-dasharray="5 4"/>
<ellipse cx="535.0" cy="50.0" rx="46.0" ry="19.4" fill="#fb923c" stroke="#1f2937" stroke-width="2.2"/>
<path d="M489 50 A46 46 0 0 0 581 50" fill="none" stroke="#8a6500" stroke-width="2" stroke-linejoin="round" stroke-dasharray="5 4"/>
<path d="M489 202 A46 46 0 0 1 581 202" fill="none" stroke="#8a6500" stroke-width="2" stroke-linejoin="round" stroke-dasharray="5 4"/>
<circle cx="535.0" cy="50.0" r="3" fill="#1f2937"/>
<line x1="535.0" y1="50.0" x2="581.0" y2="50.0" stroke="#1d4ed8" stroke-width="2.2" stroke-linecap="round"/>
<text x="556.0" y="65.0" font-size="15" font-weight="700" text-anchor="middle" fill="#1d4ed8">r</text>
<circle cx="535.0" cy="202.0" r="3" fill="#1f2937"/>
<line x1="535.0" y1="50.0" x2="535.0" y2="202.0" stroke="#b91c1c" stroke-width="2" stroke-linecap="round" stroke-dasharray="5 4"/>
<text x="525.0" y="132.0" font-size="17" font-weight="700" text-anchor="middle" fill="#b91c1c">h</text>
<text x="110.0" y="254.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Capsule</text>
<text x="110.0" y="278.0" font-size="15.5" font-weight="600" text-anchor="middle" fill="#1f2937">h = L − 2r</text>
<text x="110.0" y="302.0" font-size="15" font-weight="700" text-anchor="middle" fill="#15803d">TSA = 2πrh + 4πr²</text>
<text x="325.0" y="254.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Conical cavity</text>
<text x="325.0" y="278.0" font-size="15.5" font-weight="600" text-anchor="middle" fill="#1f2937">l = √(r² + h²)</text>
<text x="325.0" y="302.0" font-size="15" font-weight="700" text-anchor="middle" fill="#15803d">TSA = 2πrh + πr² + πrl</text>
<text x="535.0" y="254.0" font-size="17" font-weight="700" text-anchor="middle" fill="#1a3a6b">Both ends scooped</text>
<text x="535.0" y="278.0" font-size="15.5" font-weight="600" text-anchor="middle" fill="#1f2937">two hemispheres</text>
<text x="535.0" y="302.0" font-size="15" font-weight="700" text-anchor="middle" fill="#15803d">TSA = 2πrh + 4πr²</text>
</g>
</svg>
"""),
],
"formulas": [
("Cuboid", "TSA = 2(lb + bh + hl), V = lbh", "10 × 5 × 5 cm: 250 cm², 250 cm³"),
("Cube", "TSA = 6a², V = a³", "a = 4 cm: 96 cm², 64 cm³"),
("Cylinder", "CSA = 2πrh, TSA = 2πr(r + h), V = πr²h", "r = 7, h = 10 cm: CSA 440 cm², V 1540 cm³"),
("Cone", "CSA = πrl, TSA = πr(l + r), V = ⅓πr²h", "r = 7, h = 24, l = 25 cm: CSA 550 cm², V 1232 cm³"),
("Sphere", "TSA = 4πr², V = (4/3)πr³", "r = 21 cm: 5544 cm², 38808 cm³"),
("Hemisphere", "CSA = 2πr², TSA = 3πr², V = ⅔πr³", "r = 21 cm: CSA 2772 cm², V 19404 cm³"),
("Slant height", "l = √(r² + h²)", "r = 5, h = 12 cm ⇒ l = 13 cm"),
("Cone + hemisphere", "TSA = πr(l + 2r), V = ⅓πr²(h + 2r)", "r = 3.5, h = 12 cm: 214.5 cm², 243.83 cm³"),
("Tent (no floor)", "canvas = 2πrh + πrl", "r = 2, h = 2.1, l = 2.8 m: 44 m²"),
("Capsule", "TSA = 2πr(h + 2r), where h = L − 2r", "L = 14, r = 2.5 mm: 220 mm²"),
("Hemisphere on or in a cube", "TSA = 6a² + πr²", "a = 7, r = 3.5 cm: 332.5 cm²"),
("Cylinder − cone of same r, h", "TSA = πr(2h + r + l), V = ⅔πr²h", "r = 5, h = 12 cm: 660 cm²"),
("Exposed ring", "π(R² − r²)", "R = 2.5, r = 1.5 cm: 4π cm²"),
],
"worked": [
("Two cubes, each of volume 125 cm³, are joined end to end. The surface area of the resulting cuboid is: (a) 225 cm² (b) 250 cm² (c) 275 cm² (d) 300 cm². (1 mark)", """
<p>Edge of each cube = 5 cm, because 5³ = 125. The cuboid measures 10 cm × 5 cm × 5 cm, so its surface area = 2(50 + 25 + 50) = 250 cm².</p>
<p class="ans"><b>(b) 250 cm².</b> Option (d) adds both cubes without removing the joined faces; option (c) removes only one of the two hidden faces.</p>
"""),
("A hemisphere of the greatest possible diameter is fixed on one face of a wooden cube of edge 14 cm. Find the total surface area of the solid. (Use π = 22/7) (2 marks)", """
<ol>
<li>The greatest diameter equals the edge of the cube, 14 cm, so r = 7 cm.</li>
<li>TSA = TSA of cube − area of the base of the hemisphere + CSA of hemisphere = 6a² − πr² + 2πr² = 6a² + πr².</li>
<li>TSA = 6 × 196 + (22/7) × 49 = 1176 + 154 = 1330.</li>
</ol>
<p class="ans"><b>Total surface area = 1330 cm²</b></p>
"""),
("A gas tank is a cylinder closed by a hemisphere at each end. Its total length is 35 cm and its diameter is 14 cm. Find its outer surface area and its volume, ignoring the thickness of the metal. (Use π = 22/7) (3 marks)", """
<ol>
<li>r = 7 cm. Length of the cylindrical part, h = 35 − 2 × 7 = 21 cm.</li>
<li>Surface area = 2πrh + 2 × 2πr² = 2πr(h + 2r) = 2 × (22/7) × 7 × (21 + 14) = 44 × 35 = 1540 cm².</li>
<li>Volume = πr²h + 2 × (2/3)πr³ = πr²(h + 4r/3) = 154 × (21 + 28/3) = 154 × 91/3 = 14014/3 ≈ 4671.33 cm³.</li>
</ol>
<p class="ans"><b>Surface area = 1540 cm²; volume ≈ 4671.33 cm³</b></p>
"""),
("From a solid cylinder of height 12 cm and base radius 5 cm, a conical cavity of the same height and the same base radius is hollowed out. Find the total surface area and the volume of the remaining solid. (Use π = 22/7) (3 marks)", """
<ol>
<li>Slant height of the cavity, l = √(5² + 12²) = √169 = 13 cm.</li>
<li>Exposed surfaces: CSA of cylinder, one circular base and the CSA of the cone. TSA = 2πrh + πr² + πrl = πr(2h + r + l) = (22/7) × 5 × (24 + 5 + 13) = (22/7) × 5 × 42 = 660 cm².</li>
<li>Volume left = πr²h − (1/3)πr²h = (2/3)πr²h = (2/3) × (22/7) × 25 × 12 = 4400/7 ≈ 628.57 cm³.</li>
</ol>
<p class="ans"><b>Total surface area = 660 cm²; volume ≈ 628.57 cm³</b></p>
"""),
("A wooden toy is a hemisphere surmounted by a cone of the same radius, 7 cm. The volume of wood in the toy is 5852/3 cm³. Find the height of the cone and the total surface area of the toy. (Use π = 22/7) (3 marks)", """
<ol>
<li>Let the height of the cone be h cm. Volume = (1/3)πr²h + (2/3)πr³ = (1/3)πr²(h + 2r).</li>
<li>So (1/3) × (22/7) × 49 × (h + 14) = 5852/3. This gives 154(h + 14) = 5852, h + 14 = 38 and h = 24 cm.</li>
<li>l = √(7² + 24²) = √625 = 25 cm. TSA = πrl + 2πr² = πr(l + 2r) = 22 × (25 + 14) = 858 cm².</li>
</ol>
<p class="ans"><b>Height of cone = 24 cm; total surface area = 858 cm²</b></p>
"""),
("A cylindrical tub of radius 5 cm and height 9.8 cm is full of water. A solid made of a cone of height 5 cm mounted on a hemisphere, both of radius 3.5 cm, is lowered into it until it is completely under water. Find the volume of water left in the tub. What percentage of the water overflows? (Use π = 22/7) (3 marks)", """
<ol>
<li>Volume of water at first = πr²h = (22/7) × 25 × 9.8 = 770 cm³.</li>
<li>Volume of solid = (1/3)πr²(h + 2r) = (1/3) × (22/7) × 3.5 × 3.5 × (5 + 7) = (1/3) × 38.5 × 12 = 154 cm³.</li>
<li>Water that overflows = volume of solid = 154 cm³. Water left = 770 − 154 = 616 cm³. Percentage = (154/770) × 100 = 20%.</li>
</ol>
<p class="ans"><b>Water left = 616 cm³; 20% of the water overflows.</b> The solid is 5 + 3.5 = 8.5 cm tall, which is less than 9.8 cm, so it does fit under the water.</p>
"""),
("A circus tent is a cylinder of radius 21 m and height 4 m with a conical top of the same radius. The total height of the tent is 24 m. Find (i) the area of canvas needed, (ii) its cost at ₹150 per m², and (iii) how many people the tent can hold if each person needs 24 m³ of air. (Use π = 22/7) (5 marks)", """
<ol>
<li>Height of the cone = 24 − 4 = 20 m. Slant height l = √(21² + 20²) = √841 = 29 m.</li>
<li>Canvas covers the curved surfaces only, not the floor. Canvas = 2πrh + πrl = πr(2h + l).</li>
<li><b>(i)</b> Canvas = (22/7) × 21 × (8 + 29) = 66 × 37 = 2442 m².</li>
<li><b>(ii)</b> Cost = 2442 × 150 = ₹3,66,300.</li>
<li><b>(iii)</b> Volume of air = πr²h + (1/3)πr²H, where H = 20 m is the height of the cone. Volume = (22/7) × 441 × (4 + 20/3) = 1386 × 32/3 = 14784 m³. Number of people = 14784 ÷ 24 = 616.</li>
</ol>
<p class="ans"><b>(i) 2442 m² (ii) ₹3,66,300 (iii) 616 people</b></p>
"""),
("Case study. A school greenhouse is a cuboid 20 m long, 7 m wide and 4 m high, with a half-cylinder roof of diameter 7 m running along its length. (i) What is the greatest height of the greenhouse? (ii) Write the formula for the area of the curved roof alone and find it. (iii) Find the volume of air inside. OR Find the area of plastic sheet needed for the curved roof, its two semicircular ends and the four walls of the cuboid. (Use π = 22/7) (4 marks: 1 + 1 + 2)", """
<ol>
<li><b>(i)</b> Radius of the roof = 7/2 = 3.5 m. Greatest height = 4 + 3.5 = <b>7.5 m</b>.</li>
<li><b>(ii)</b> The roof is half the curved surface of a cylinder of length 20 m: ½ × 2πrh = πrh = (22/7) × 3.5 × 20 = <b>220 m²</b>.</li>
<li><b>(iii)</b> Volume = lbh + ½πr²(length) = 20 × 7 × 4 + ½ × (22/7) × 3.5 × 3.5 × 20 = 560 + 385 = <b>945 m³</b>.</li>
<li><b>OR</b> Two semicircular ends = πr² = 38.5 m². Four walls = 2(20 + 7) × 4 = 216 m². Sheet needed = 220 + 38.5 + 216 = <b>474.5 m²</b>.</li>
</ol>
<p class="ans"><b>(i) 7.5 m (ii) πrh = 220 m² (iii) 945 m³ OR 474.5 m²</b></p>
"""),
],
"mistakes": [
("Adding two total surface areas", "TSA of toy = TSA of cone + TSA of hemisphere.", "The joined circles are hidden: TSA = CSA of cone + CSA of hemisphere."),
("Using h in place of l", "CSA of cone = πrh.", "Find l = √(r² + h²) first, then CSA = πrl. Use h only for volume."),
("Taking the total height as the cone’s height", "Toy of height 15.5 cm, so h = 15.5 cm.", "Subtract the radius of the hemisphere: h = 15.5 − 3.5 = 12 cm."),
("Subtracting area for a cavity", "TSA = TSA of cylinder − CSA of cone.", "Hollowing adds a surface: TSA = CSA of cylinder + one base + CSA of cone."),
("Forgetting the exposed ring", "Orange area of the rocket = πRl only.", "Add the uncovered part of the cone’s base: πRl + π(R² − r²)."),
("Covering the floor of a tent", "Canvas = 2πrh + πrl + πr².", "Canvas covers only the curved surfaces: 2πrh + πrl."),
("Wrong unit conversion", "1 m² = 100 cm² and 1 m³ = 100 cm³.", "1 m² = 10⁴ cm² and 1 m³ = 10⁶ cm³ = 1000 litres."),
],
"revision": [
"Surface area: add only the exposed surfaces. Volume: add the parts, subtract the hollows.",
"Cone: l = √(r² + h²); l is for area, h is for volume.",
"Hemisphere: CSA = 2πr², TSA = 3πr², V = ⅔πr³.",
"Cone on hemisphere of the same radius: TSA = πr(l + 2r), V = ⅓πr²(h + 2r).",
"Two cubes joined end to end: two faces are hidden, so TSA = 10a².",
"Hemisphere on a cube, or hollowed out of it: TSA = 6a² + πr² in both cases.",
"Largest hemisphere on a cube of edge a has diameter a.",
"Capsule of total length L: h = L − 2r, TSA = 2πrh + 4πr².",
"Toy with one hemisphere: height of cone = total height − r.",
"Tent: canvas = 2πrh + πrl; the floor is not included.",
"Cone wider than the cylinder below it: include the ring π(R² − r²).",
"Cylinder with a conical cavity: TSA = 2πrh + πr² + πrl.",
"A cone is one-third of the cylinder with the same r and h, so two-thirds is left after hollowing it out.",
"Solid fully under water: water displaced = volume of the solid.",
"1000 cm³ = 1 litre; 1 m³ = 1000 litres; mass = volume × mass per cm³.",
"Take πr common, use the given π, and write cm² for area and cm³ for volume.",
],
"practice": [
("cbse-class-10-maths-standard-mock-tests.html", "Class 10 Mathematics Standard mock tests"),
("cbse-class-10-maths-basic-mock-tests.html", "Class 10 Mathematics Basic mock tests"),
("virtual-labs/mathematics/10-cone-slant-height-explorer.html", "Virtual lab: cone slant height explorer"),
("virtual-labs/mathematics/09-surface-area-of-cylinder-lab.html", "Virtual lab: surface area of a cylinder"),
("formula-board/", "Formula Board revision cards"),
],
}
