"""Class 12 Physics — Chapter 9: Ray Optics and Optical Instruments (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "ray-optics-and-optical-instruments",
"class": "12", "subject": "Physics", "subject_slug": "physics", "number": 9,
"title": "Ray Optics and Optical Instruments",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit VI · Optics",
"description": "CBSE Class 12 Physics Chapter 9 notes: sign convention, mirror equation, refraction and Snell's law, total internal reflection and optical fibres, refraction at a spherical surface, lens maker's formula, power and combination of lenses, refraction through a prism and minimum deviation, microscopes and telescopes — with ray diagrams, derivations, solved numericals and common mistakes.",
"glance": """
<p>Ray optics treats light as rays that travel in straight lines and obey two simple laws, reflection and refraction. From these laws and one sign convention you can derive almost every formula in the chapter: the mirror equation, the refraction formula for a curved surface, the lens maker's formula, the thin lens formula and the prism formula. The chapter ends by putting lenses and mirrors together into microscopes and telescopes. It carries heavy weight in the board paper, mostly as derivations, ray diagrams and two- or three-step numericals.</p>
<ul>
  <li>Apply the Cartesian sign convention without slips: 1/v + 1/u = 1/f for mirrors, 1/v − 1/u = 1/f for lenses.</li>
  <li>Derivations: refraction at a convex spherical surface, the lens maker's formula and the prism formula n = sin[(A + Dₘ)/2]/sin(A/2).</li>
  <li>Critical angle, total internal reflection and its uses: mirage, diamond, totally reflecting prisms and optical fibres.</li>
  <li>Power P = 1/f (in dioptre) and lenses in contact: P = P₁ + P₂.</li>
  <li>Ray diagrams and magnifying power of the compound microscope and the astronomical telescope; why reflecting telescopes are preferred.</li>
</ul>
""",
"concepts": [
("Reflection and the sign convention", """
<p>The angle of reflection equals the angle of incidence (both measured <b>from the normal</b>), and the incident ray, reflected ray and normal lie in one plane. For a spherical mirror the normal at any point lies along the radius, through the centre of curvature C.</p>
<p>The centre of the reflecting surface is the <b>pole</b> P, and the line through P and C is the <b>principal axis</b>. Every formula in this chapter uses the <b>Cartesian sign convention</b>:</p>
<ul>
  <li>All distances are measured from the pole (or the optical centre of a lens).</li>
  <li>Distances along the direction of the incident light are <b>positive</b>; distances against it are <b>negative</b>. With light coming from the left, a real object has a negative u.</li>
  <li>Heights above the principal axis are positive and heights below it are negative.</li>
</ul>
<p>So a concave mirror has negative f and a convex mirror positive f. All results assume <b>paraxial rays</b> (close to the axis, at small angles).</p>
"""),
("Spherical mirrors: focal length and the mirror equation", """
<p><b>f = R/2.</b> Let a ray parallel to the axis strike a concave mirror at M, making an angle θ with the normal CM. It reflects at angle θ and crosses the axis at the focus F, so ∠MCP = θ and ∠MFP = 2θ. If D is the foot of the perpendicular from M to the axis, tan θ = MD/CD and tan 2θ = MD/FD. For small θ, tan 2θ ≈ 2 tan θ, so MD/FD = 2MD/CD, giving FD = CD/2. For a small aperture D is very close to P, so</p>
<p class="eq">f = R/2</p>
<p><b>Mirror equation.</b> For an object AB and its image A′B′ in a concave mirror, paraxial rays give two pairs of similar triangles:</p>
<ul>
  <li>Triangles A′B′F and MPF: B′A′/BA = B′F/FP = (PB′ − PF)/PF.</li>
  <li>Triangles A′B′P and ABP: B′A′/BA = B′P/BP.</li>
</ul>
<p>So (PB′ − PF)/PF = PB′/BP. Put in signs: PB′ = −v, PF = −f, BP = −u. Then (v − f)/f = v/u, i.e. v/f − 1 = v/u. Dividing by v:</p>
<p class="eq">1/v + 1/u = 1/f</p>
<p><b>Linear magnification</b> is the ratio of image height to object height. From the triangles A′B′P and ABP, with h′ negative for an inverted image,</p>
<p class="eq">m = h′/h = −v/u</p>
<p>A negative m means a real, inverted image; a positive m a virtual, erect one.</p>
"""),
("Refraction and Snell's law", """
<p>When light passes obliquely from one medium into another, its direction changes. The incident ray, the refracted ray and the normal lie in one plane, and (<b>Snell's law</b>)</p>
<p class="eq">sin i / sin r = n₂₁</p>
<p>where n₂₁ is the refractive index of medium 2 with respect to medium 1. If n₂₁ &gt; 1 the ray bends <b>towards</b> the normal (medium 2 is optically denser); if n₂₁ &lt; 1 it bends away. Two useful results: n₁₂ = 1/n₂₁, and n₃₂ = n₃₁ × n₂₁.</p>
<p><b>Glass slab.</b> The emergent ray is <b>parallel</b> to the incident ray but displaced sideways (lateral shift).</p>
<p><b>Apparent depth.</b> Seen from directly above, a coin at the bottom of a tank of water looks raised. For near-normal viewing,</p>
<p class="eq">apparent depth h₁ = real depth h₂ / n</p>
<p>so the bottom appears raised by h₂(1 − 1/n). Atmospheric refraction similarly makes the Sun visible about two minutes before actual sunrise and after actual sunset.</p>
"""),
("Total internal reflection", """
<p>When light goes from a denser to a rarer medium, it bends away from the normal, so the angle of refraction is larger than the angle of incidence. As i increases, r reaches 90°; that angle of incidence is the <b>critical angle</b> i_c. Putting r = 90° in Snell's law (denser medium 1, rarer medium 2):</p>
<p class="eq">sin i_c = n₂/n₁; &nbsp; for a medium of index n in air, sin i_c = 1/n</p>
<p>For i &gt; i_c no refracted ray exists and all the light is reflected back into the denser medium. This is <b>total internal reflection</b> (TIR). Two conditions are needed: light must travel from denser to rarer, and the angle of incidence must exceed the critical angle. For crown glass (n = 1.5), i_c ≈ 41.8°; for water about 48.8°; for diamond (n ≈ 2.42) only about 24.4°.</p>
<ul>
  <li><b>Mirage.</b> On a hot day the air just above a road is hotter and optically rarer than the air above it. Light from a distant tree bends away from the normal through successive layers and is finally totally reflected upwards, so the observer sees an inverted image of the tree, as if reflected from a pool of water.</li>
  <li><b>Diamond.</b> Its very small critical angle and carefully cut faces make light undergo many total internal reflections inside, so it sparkles.</li>
  <li><b>Totally reflecting prisms.</b> A right-angled isosceles glass prism has 45° angles. Because 45° &gt; 41.8°, light striking its faces at 45° from inside is totally reflected. Such prisms can bend rays by 90° or by 180°, or invert an image without changing its size, and are used in periscopes and binoculars.</li>
  <li><b>Optical fibres.</b> A thin strand of high-quality glass or quartz (the <b>core</b>) is coated with a <b>cladding</b> of lower refractive index. Light inside strikes the core–cladding boundary at more than the critical angle and is totally reflected again and again, travelling along the fibre, even round bends, with very little loss. Uses: long-distance transmission of audio and video signals, light pipes for viewing internal organs (endoscopy), decorative lamps.</li>
</ul>
"""),
("Refraction at a spherical surface", """
<p>Consider a convex spherical surface of radius R separating a rarer medium (index n₁) from a denser one (n₂). A ray from a point object O on the axis meets the surface at N, and is refracted towards the image I (Fig. 1). NC is the normal, and NM is perpendicular to the axis. For paraxial rays the angles are small, so each angle equals its tangent:</p>
<p class="eq">∠NOM ≈ MN/OM, &nbsp; ∠NCM ≈ MN/MC, &nbsp; ∠NIM ≈ MN/MI</p>
<p>In triangle NOC, the angle of incidence i is an exterior angle: i = ∠NOM + ∠NCM. In triangle NCI, ∠NCM is the exterior angle, so r = ∠NCM − ∠NIM. Snell's law for small angles is n₁i = n₂r, so</p>
<p class="eq">n₁(MN/OM + MN/MC) = n₂(MN/MC − MN/MI) &nbsp;⇒&nbsp; n₁/OM + n₂/MI = (n₂ − n₁)/MC</p>
<p>For a small aperture M coincides with P. With signs OM = −u, MI = +v and MC = +R:</p>
<p class="eq">n₂/v − n₁/u = (n₂ − n₁)/R</p>
<p>This single relation applies to any spherical refracting surface when the signs of u, v and R are put in correctly; it is the starting point for the lens formulas.</p>
"""),
("Thin lenses: the lens maker's formula and the lens formula", """
<p>A thin lens has two refracting surfaces with radii R₁ and R₂. Let the lens (index n₂) be in a medium of index n₁, and apply the surface formula twice.</p>
<ol>
  <li><b>First surface:</b> the object O forms an image I₁ at distance v₁: n₂/v₁ − n₁/u = (n₂ − n₁)/R₁.</li>
  <li><b>Second surface:</b> I₁ acts as the object (the lens is thin, so its distance from the second surface is also v₁) and the final image I is formed in medium n₁: n₁/v − n₂/v₁ = (n₁ − n₂)/R₂.</li>
  <li>Add the two equations: n₁/v − n₁/u = (n₂ − n₁)(1/R₁ − 1/R₂).</li>
</ol>
<p>When the object is at infinity, the image is at the focus, so v = f:</p>
<p class="eq">1/f = (n₂₁ − 1)(1/R₁ − 1/R₂) &nbsp;&nbsp; (lens maker's formula), &nbsp; n₂₁ = n₂/n₁</p>
<p>Comparing the two results gives the <b>thin lens formula</b> and the magnification:</p>
<p class="eq">1/v − 1/u = 1/f, &nbsp;&nbsp; m = h′/h = v/u</p>
<p>For a double-convex lens R₁ is positive and R₂ negative, so f is positive. A convex glass lens in water has a <b>longer</b> focal length because n₂₁ = n_glass/n_water is closer to 1; in a medium denser than the lens, (n₂₁ − 1) is negative and a convex lens <b>diverges</b> light.</p>
"""),
("Power of a lens and lenses in contact", """
<p>The <b>power</b> of a lens measures how strongly it converges or diverges light:</p>
<p class="eq">P = 1/f &nbsp;&nbsp; (f in metres; unit dioptre, D = m⁻¹)</p>
<p>Converging lenses have positive power, diverging lenses negative: f = 50 cm gives P = +2 D.</p>
<p><b>Two thin lenses in contact.</b> Let lens A (f₁) form an image I₁ of an object; I₁ acts as the object for lens B (f₂), which forms the final image I. For A: 1/v₁ − 1/u = 1/f₁. For B: 1/v − 1/v₁ = 1/f₂. Adding,</p>
<p class="eq">1/v − 1/u = 1/f₁ + 1/f₂ &nbsp;⇒&nbsp; 1/f = 1/f₁ + 1/f₂ &nbsp;and&nbsp; P = P₁ + P₂ + …</p>
<p>The total magnification is the product of the individual magnifications: m = m₁m₂m₃ …</p>
"""),
("Refraction through a prism", """
<p>A ray strikes the first face of a prism of angle A at incidence i, refracts at r₁, meets the second face at r₂ and emerges at angle e (Fig. 2). The angle between the incident ray produced and the emergent ray is the <b>angle of deviation</b> δ.</p>
<ul>
  <li>In the quadrilateral formed by the two faces and the two normals, the angles at Q and R are 90°, so the angle between the normals is 180° − A. In the triangle formed by the normals and the ray inside the prism, r₁ + r₂ + (180° − A) = 180°, so <b>A = r₁ + r₂</b>.</li>
  <li>The deviation at the two faces is (i − r₁) + (e − r₂), so <b>δ = i + e − A</b>.</li>
</ul>
<p>As i increases from a small value, δ first decreases, reaches a minimum value Dₘ and then increases (graph in Fig. 2). At <b>minimum deviation</b> the ray passes symmetrically: i = e, r₁ = r₂ = r, and the ray inside is parallel to the base. Then 2r = A and Dₘ = 2i − A, so r = A/2 and i = (A + Dₘ)/2. Snell's law at the first face gives</p>
<p class="eq">n₂₁ = sin[(A + Dₘ)/2] / sin(A/2)</p>
<p>For a <b>thin prism</b> (small A), Dₘ is also small and the sines can be replaced by the angles: n₂₁ = (A + Dₘ)/A, so</p>
<p class="eq">Dₘ = (n₂₁ − 1)A</p>
"""),
("Simple microscope (magnifying glass)", """
<p>Unaided, an object looks largest at the <b>near point</b>, D = 25 cm, where it subtends θ₀ = h/D. A converging lens of short focal length lets us bring it much closer and still see it clearly. The <b>magnifying power</b> (angular magnification) is the ratio of the angle subtended by the image at the eye to the angle subtended by the object placed at the near point.</p>
<ul>
  <li><b>Image at the near point:</b> putting v = −D in the lens formula gives m = v/u = 1 − v/f, so <b>m = 1 + D/f</b>.</li>
  <li><b>Image at infinity (relaxed eye):</b> the object is at the focus, the image subtends θᵢ = h/f, so <b>m = θᵢ/θ₀ = D/f</b>.</li>
</ul>
<p>A lens of f = 5 cm gives m = 6 at the near point and 5 at infinity. Very short focal lengths distort the image, so a single lens cannot give large magnification.</p>
"""),
("Compound microscope", """
<p>A compound microscope uses two converging lenses: an <b>objective</b> of very short focal length and small aperture near the object, and an <b>eyepiece</b> of somewhat larger focal length (Fig. 3). The object is placed just beyond the focus of the objective, which forms a <b>real, inverted, magnified</b> image A′B′. The eyepiece, acting as a simple microscope, forms the final <b>virtual, magnified</b> image A″B″, inverted with respect to the object.</p>
<p><b>Magnification by the objective.</b> The image is formed at distance L beyond the second focus of the objective, where L, the distance between the second focal point of the objective and the first focal point of the eyepiece, is called the <b>tube length</b>. From similar triangles, tan β = h/fₒ = h′/L, so</p>
<p class="eq">mₒ = h′/h = L/fₒ</p>
<p><b>Eyepiece:</b> mₑ = 1 + D/fₑ (final image at D) or mₑ = D/fₑ (final image at infinity, normal adjustment). The total magnifying power is the product, m = mₒmₑ. In normal adjustment</p>
<p class="eq">m = (L/fₒ)(D/fₑ)</p>
<p>For large magnification <b>both</b> focal lengths must be small. In numericals with given distances, use mₒ = vₒ/uₒ.</p>
"""),
("Telescopes: refracting and reflecting", """
<p>A telescope gives angular magnification of distant objects. The <b>astronomical refracting telescope</b> has an objective of <b>large focal length</b> and large aperture, and an eyepiece of short focal length (Fig. 4). Parallel rays from a distant object, inclined at α to the axis, form a real, inverted image at the focus of the objective. In <b>normal adjustment</b> this image lies at the focus of the eyepiece too, so the final image is at infinity and the rays leave at angle β.</p>
<p class="eq">m = β/α ≈ tan β / tan α = (h/fₑ)/(h/fₒ) = fₒ/fₑ, &nbsp;&nbsp; tube length L = fₒ + fₑ</p>
<p>If the final image is instead formed at the near point, m = (fₒ/fₑ)(1 + fₑ/D).</p>
<p>Light-gathering and resolving power both grow with the diameter of the objective, so research telescopes need very large objectives. Large lenses are heavy, hard to make, sag under their own weight and suffer from chromatic aberration. <b>Reflecting telescopes</b> use a concave (parabolic) mirror as the objective instead: a mirror has <b>no chromatic aberration</b>, a parabolic mirror removes spherical aberration, and a mirror weighs much less than a lens of the same optical quality and can be supported over its <b>entire back</b>.</p>
<p>Because the image would form inside the tube, the <b>Cassegrain</b> design (Fig. 5) uses a small convex <b>secondary mirror</b> to reflect the converging light back through a hole in the primary to an eyepiece behind it, giving a long effective focal length in a short tube.</p>
"""),
],
"diagrams": [
("spherical", "Refraction at a convex spherical surface (n₂ > n₁). For paraxial rays, n₂/v − n₁/u = (n₂ − n₁)/R; the figure exaggerates the angles for clarity.", """<svg viewBox="0 0 680 340" role="img" aria-labelledby="t-sp" xmlns="http://www.w3.org/2000/svg">
<title id="t-sp">Refraction at a convex spherical surface separating a rarer medium from a denser medium, forming a real image I of a point object O</title>
<defs><marker id="ak-sp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="ar-sp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker><marker id="ab-sp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="ag-sp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker><marker id="as-sp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#475569"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<path d="M250.0 40 L660 40 L660 330 L250.0 330 Z" fill="none"/>
<path d="M308.4 102.9 A110 110 0 0 0 308.4 297.1 L660 297.1 L660 102.9 Z" fill="#dbeafe" fill-opacity=".7" stroke="none"/>
<path d="M308.4 102.9 A110 110 0 0 0 308.4 297.1" fill="none" stroke="#2563eb" stroke-width="2.2"/>
<line x1="20.0" y1="200.0" x2="665.0" y2="200.0" stroke="#94a3b8" stroke-width="1.2"/>
<line x1="360.0" y1="200.0" x2="217.0" y2="107.1" stroke="#475569" stroke-width="1.3" stroke-dasharray="5 4"/>
<line x1="267.7" y1="140.1" x2="267.7" y2="200.0" stroke="#64748b" stroke-width="1.1" stroke-dasharray="3 3"/>
<line x1="40.0" y1="200.0" x2="267.7" y2="140.1" stroke="#dc2626" stroke-width="2"/><path d="M160.6 168.3 L152.2 174.8 L150.1 166.7Z" fill="#dc2626"/>
<line x1="267.7" y1="140.1" x2="490.7" y2="200.0" stroke="#dc2626" stroke-width="2"/><path d="M397.1 174.9 L386.6 176.4 L388.8 168.3Z" fill="#dc2626"/>
<path d="M236.8 148.2 A32 32 0 0 1 240.9 122.7" fill="none" stroke="#475569" stroke-width="1.3"/>
<text x="222.3" y="137.7" text-anchor="middle" font-weight="700" font-size="14" fill="#475569" font-style="italic">i</text>
<path d="M310.2 151.5 A44 44 0 0 1 304.6 164.1" fill="none" stroke="#475569" stroke-width="1.3"/>
<text x="320.7" y="168.6" text-anchor="middle" font-weight="700" font-size="14" fill="#475569" font-style="italic">r</text>
<circle cx="40.0" cy="200" r="3" fill="#1f2937"/>
<circle cx="250.0" cy="200" r="3" fill="#1f2937"/>
<circle cx="360.0" cy="200" r="3" fill="#1f2937"/>
<circle cx="490.7" cy="200" r="3" fill="#1f2937"/>
<circle cx="267.7" cy="200" r="3" fill="#1f2937"/>
<text x="40.0" y="222.0" text-anchor="middle" font-weight="700">O</text>
<text x="241.0" y="222.0" text-anchor="middle" font-weight="700">P</text>
<text x="277.7" y="222.0" text-anchor="middle" font-weight="700">M</text>
<text x="360.0" y="222.0" text-anchor="middle" font-weight="700">C</text>
<text x="490.7" y="222.0" text-anchor="middle" font-weight="700">I</text>
<circle cx="267.7" cy="140.1" r="3" fill="#1f2937"/>
<text x="261.7" y="130.1" text-anchor="end" font-weight="700">N</text>
<text x="30.0" y="40.0" font-weight="700">Medium 1 (rarer)</text>
<text x="30.0" y="58.0">refractive index n₁</text>
<text x="470.0" y="40.0" font-weight="700">Medium 2 (denser)</text>
<text x="470.0" y="58.0">refractive index n₂ &gt; n₁</text>
<text x="211.0" y="111.1" text-anchor="end" font-size="12" fill="#475569">normal</text>
<line x1="40.0" y1="262.0" x2="250.0" y2="262.0" stroke="#475569" stroke-width="1.1" marker-end="url(#as-sp)"/><line x1="250.0" y1="262.0" x2="40.0" y2="262.0" stroke="#475569" stroke-width="1.1" marker-end="url(#as-sp)"/><text x="145.0" y="256.0" text-anchor="middle" font-size="12.5" fill="#334155">object distance u (negative)</text>
<line x1="250.0" y1="292.0" x2="360.0" y2="292.0" stroke="#475569" stroke-width="1.1" marker-end="url(#as-sp)"/><line x1="360.0" y1="292.0" x2="250.0" y2="292.0" stroke="#475569" stroke-width="1.1" marker-end="url(#as-sp)"/><text x="305.0" y="286.0" text-anchor="middle" font-size="12.5" fill="#334155">R</text>
<line x1="250.0" y1="320.0" x2="490.7" y2="320.0" stroke="#475569" stroke-width="1.1" marker-end="url(#as-sp)"/><line x1="490.7" y1="320.0" x2="250.0" y2="320.0" stroke="#475569" stroke-width="1.1" marker-end="url(#as-sp)"/><text x="370.4" y="314.0" text-anchor="middle" font-size="12.5" fill="#334155">image distance v (positive)</text>
<line x1="40.0" y1="230.0" x2="40.0" y2="324.0" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="2 3"/>
<line x1="250.0" y1="230.0" x2="250.0" y2="324.0" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="2 3"/>
<line x1="360.0" y1="230.0" x2="360.0" y2="324.0" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="2 3"/>
<line x1="490.7" y1="230.0" x2="490.7" y2="324.0" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="2 3"/>
</g></svg>"""),
("prism", "Left: a ray through a prism showing i, r₁, r₂, e, the prism angle A and the deviation δ. Right: δ first falls, reaches a minimum Dₘ when i = e, then rises.", """<svg viewBox="0 0 680 336" role="img" aria-labelledby="t-pr" xmlns="http://www.w3.org/2000/svg">
<title id="t-pr">Refraction of a ray through a triangular glass prism, and the graph of angle of deviation against angle of incidence showing minimum deviation</title>
<defs><marker id="ak-pr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="ar-pr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker><marker id="ab-pr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="ag-pr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker><marker id="as-pr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#475569"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<path d="M200.0 30.0 L44.1 300.0 L355.9 300.0Z" fill="#dbeafe" fill-opacity=".8" stroke="#2563eb" stroke-width="2"/>
<line x1="174.4" y1="166.4" x2="94.7" y2="120.4" stroke="#475569" stroke-width="1.2" stroke-dasharray="5 4"/>
<line x1="223.4" y1="162.6" x2="303.1" y2="116.6" stroke="#475569" stroke-width="1.2" stroke-dasharray="5 4"/>
<line x1="23.3" y1="188.4" x2="134.5" y2="143.4" stroke="#dc2626" stroke-width="2"/><path d="M85.4 163.3 L77.9 170.8 L74.7 163.0Z" fill="#dc2626"/>
<line x1="134.5" y1="143.4" x2="263.3" y2="139.6" stroke="#dc2626" stroke-width="2"/><path d="M205.9 141.3 L196.2 145.8 L196.0 137.4Z" fill="#dc2626"/>
<line x1="263.3" y1="139.6" x2="379.0" y2="171.4" stroke="#dc2626" stroke-width="2"/><path d="M327.9 157.3 L317.3 158.8 L319.5 150.7Z" fill="#dc2626"/>
<line x1="134.5" y1="143.4" x2="247.8" y2="97.6" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="263.3" y1="139.6" x2="192.2" y2="120.1" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4 4"/>
<path d="M234.9 102.9 A46 46 0 0 1 236.6 132.3" fill="none" stroke="#b45309" stroke-width="1.6"/>
<text x="252.1" y="121.9" text-anchor="middle" font-weight="700" font-size="15" fill="#b45309">δ</text>
<path d="M110.4 153.1 A26 26 0 0 1 112.0 130.4" fill="none" stroke="#475569" stroke-width="1.3"/>
<text x="96.6" y="145.3" text-anchor="middle" font-weight="700" font-size="13" fill="#475569" font-style="italic">i</text>
<path d="M164.5 142.5 A30 30 0 0 1 160.5 158.4" fill="none" stroke="#475569" stroke-width="1.3"/>
<text x="177.2" y="158.5" text-anchor="middle" font-weight="700" font-size="12.5" fill="#475569" font-style="italic">r₁</text>
<path d="M237.3 154.6 A30 30 0 0 1 233.3 140.5" fill="none" stroke="#475569" stroke-width="1.3"/>
<text x="220.9" y="156.0" text-anchor="middle" font-weight="700" font-size="12.5" fill="#475569" font-style="italic">r₂</text>
<path d="M285.8 126.6 A26 26 0 0 1 288.4 146.5" fill="none" stroke="#475569" stroke-width="1.3"/>
<text x="301.0" y="139.3" text-anchor="middle" font-weight="700" font-size="13" fill="#475569" font-style="italic">e</text>
<path d="M213.0 52.5 A26 26 0 0 1 187.0 52.5" fill="none" stroke="#1d4ed8" stroke-width="1.3"/>
<text x="200.0" y="74.0" text-anchor="middle" font-weight="700" font-size="13" fill="#1d4ed8">A</text>
<text x="130.5" y="131.4" text-anchor="end" font-weight="700">Q</text>
<text x="269.3" y="127.6" font-weight="700">R</text>
<text x="192.2" y="110.1" text-anchor="middle" font-weight="700">D</text>
<text x="200.0" y="322.0" text-anchor="middle" font-size="12.5" fill="#334155">glass prism (refractive index n)</text>
<text x="25.3" y="206.4" font-size="12.5" fill="#dc2626">incident ray</text>
<text x="375.0" y="189.4" text-anchor="end" font-size="12.5" fill="#dc2626">emergent ray</text>
<line x1="450.0" y1="280.0" x2="660.0" y2="280.0" stroke="#1f2937" stroke-width="1.4" marker-end="url(#ak-pr)"/>
<line x1="450.0" y1="280.0" x2="450.0" y2="60.0" stroke="#1f2937" stroke-width="1.4" marker-end="url(#ak-pr)"/>
<text x="654.0" y="298.0" text-anchor="middle" font-weight="700" font-size="13" font-style="italic">i</text>
<text x="442.0" y="64.0" text-anchor="end" font-weight="700" font-size="14">δ</text>
<text x="444.0" y="296.0" text-anchor="end" font-size="12" fill="#475569">0</text>
<polyline points="471.1,107.2 472.5,130.4 473.8,140.2 475.1,147.3 476.5,152.9 477.8,157.5 479.1,161.6 480.5,165.1 481.8,168.2 483.1,171.0 484.5,173.6 485.8,175.9 487.1,178.0 488.5,180.0 489.8,181.8 491.1,183.4 492.5,185.0 493.8,186.4 495.1,187.7 496.5,188.9 497.8,190.0 499.1,191.0 500.5,192.0 501.8,192.9 503.1,193.7 504.5,194.5 505.8,195.2 507.1,195.8 508.5,196.4 509.8,196.9 511.1,197.4 512.5,197.8 513.8,198.2 515.1,198.6 516.5,198.8 517.8,199.1 519.1,199.3 520.5,199.5 521.8,199.6 523.1,199.7 524.5,199.8 525.8,199.8 527.1,199.8 528.5,199.8 529.8,199.7 531.1,199.6 532.5,199.5 533.8,199.3 535.1,199.1 536.5,198.9 537.8,198.6 539.1,198.3 540.5,198.0 541.8,197.7 543.1,197.3 544.5,196.9 545.8,196.4 547.1,196.0 548.5,195.5 549.8,195.0 551.1,194.4 552.5,193.9 553.8,193.3 555.1,192.7 556.5,192.0 557.8,191.3 559.1,190.6 560.5,189.9 561.8,189.1 563.1,188.4 564.5,187.5 565.8,186.7 567.1,185.9 568.5,185.0 569.8,184.1 571.1,183.1 572.5,182.1 573.8,181.2 575.1,180.1 576.5,179.1 577.8,178.0 579.1,176.9 580.5,175.8 581.8,174.6 583.1,173.5 584.5,172.2 585.8,171.0 587.1,169.8 588.5,168.5 589.8,167.1 591.1,165.8 592.5,164.4 593.8,163.0 595.1,161.6 596.5,160.2 597.8,158.7 599.1,157.2 600.5,155.6 601.8,154.1 603.1,152.5 604.5,150.9 605.8,149.2 607.1,147.5 608.5,145.8 609.8,144.1 611.1,142.3 612.5,140.5 613.8,138.7 615.1,136.9 616.5,135.0 617.8,133.1 619.1,131.2 620.5,129.2 621.8,127.2 623.1,125.2 624.5,123.1 625.8,121.1 627.1,118.9 628.5,116.8 629.8,114.6 631.1,112.4 632.5,110.2 633.8,108.0 635.1,105.7 636.5,103.4" fill="none" stroke="#dc2626" stroke-width="2.4"/>
<line x1="450.0" y1="199.8" x2="526.2" y2="199.8" stroke="#475569" stroke-width="1.1" stroke-dasharray="4 3"/>
<line x1="526.2" y1="199.8" x2="526.2" y2="280.0" stroke="#475569" stroke-width="1.1" stroke-dasharray="4 3"/>
<circle cx="526.2" cy="199.8" r="3.5" fill="#dc2626"/>
<text x="445.0" y="203.8" text-anchor="end" font-weight="700" font-size="12.5">Dₘ</text>
<text x="526.2" y="298.0" text-anchor="middle" font-size="12" fill="#475569">i = e</text>
<text x="555.0" y="52.0" text-anchor="middle" font-weight="700" font-size="13">Angle of deviation δ</text>
<text x="555.0" y="68.0" text-anchor="middle" font-size="12.5">against angle of incidence i</text>
</g></svg>"""),
("microscope", "Compound microscope: the objective forms a real, inverted, magnified image A′B′ just inside the focus of the eyepiece; the eyepiece forms the final virtual image A″B″ at the near point.", """<svg viewBox="0 0 680 467" role="img" aria-labelledby="t-cm" xmlns="http://www.w3.org/2000/svg">
<title id="t-cm">Ray diagram of a compound microscope forming the final image at the near point</title>
<defs><marker id="ak-cm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="ar-cm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker><marker id="ab-cm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="ag-cm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker><marker id="as-cm" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#475569"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" transform="translate(0 52)">
<line x1="20.0" y1="92.0" x2="665.0" y2="92.0" stroke="#94a3b8" stroke-width="1.2"/>
<path d="M200.0 58.0 Q212.0 92.0 200.0 126.0 Q188.0 92.0 200.0 58.0Z" fill="#dbeafe" fill-opacity=".85" stroke="#2563eb" stroke-width="1.8"/>
<path d="M452.0 14.0 Q470.7 92.0 452.0 170.0 Q433.3 92.0 452.0 14.0Z" fill="#dbeafe" fill-opacity=".85" stroke="#2563eb" stroke-width="1.8"/>
<circle cx="164.0" cy="92" r="2.6" fill="#1f2937"/>
<text x="170.0" y="110.0" text-anchor="middle" font-size="12" fill="#334155">Fₒ</text>
<circle cx="236.0" cy="92" r="2.6" fill="#1f2937"/>
<text x="236.0" y="84.0" text-anchor="middle" font-size="12" fill="#334155">Fₒ</text>
<circle cx="363.8" cy="92" r="2.6" fill="#1f2937"/>
<text x="363.8" y="84.0" text-anchor="middle" font-size="12" fill="#334155">Fₑ</text>
<circle cx="540.2" cy="92" r="2.6" fill="#1f2937"/>
<text x="546.2" y="110.0" text-anchor="middle" font-size="12" fill="#334155">Fₑ</text>
<line x1="155.0" y1="92.0" x2="155.0" y2="84.0" stroke="#1f2937" stroke-width="2.4"/><path d="M155.0 81.0 L158.6 89.4 L151.4 89.4Z" fill="#1f2937"/>
<line x1="380.0" y1="92.0" x2="380.0" y2="144.0" stroke="#1f2937" stroke-width="2.4" marker-end="url(#ak-cm)"/>
<line x1="60.0" y1="92.0" x2="60.0" y2="375.1" stroke="#64748b" stroke-width="2.2" stroke-dasharray="6 4" marker-end="url(#as-cm)"/>
<line x1="155.0" y1="79.0" x2="200.0" y2="79.0" stroke="#dc2626" stroke-width="2"/><path d="M180.0 79.0 L170.2 83.2 L170.2 74.8Z" fill="#dc2626"/>
<line x1="200.0" y1="79.0" x2="380.0" y2="144.0" stroke="#dc2626" stroke-width="2"/><path d="M269.6 104.1 L258.9 104.7 L261.8 96.8Z" fill="#dc2626"/>
<line x1="155.0" y1="79.0" x2="380.0" y2="144.0" stroke="#dc2626" stroke-width="2"/><path d="M188.7 88.7 L178.1 90.1 L180.5 82.0Z" fill="#dc2626"/>
<line x1="380.0" y1="144.0" x2="452.0" y2="92.0" stroke="#dc2626" stroke-width="2"/><path d="M421.7 113.9 L416.2 123.0 L411.3 116.2Z" fill="#dc2626"/>
<line x1="452.0" y1="92.0" x2="541.2" y2="27.6" stroke="#dc2626" stroke-width="2"/><path d="M511.2 49.3 L505.7 58.4 L500.8 51.6Z" fill="#dc2626"/>
<line x1="452.0" y1="92.0" x2="60.0" y2="375.1" stroke="#64748b" stroke-width="1.2" stroke-dasharray="5 4"/>
<line x1="380.0" y1="144.0" x2="452.0" y2="144.0" stroke="#dc2626" stroke-width="2"/><path d="M423.0 144.0 L413.2 148.2 L413.2 139.8Z" fill="#dc2626"/>
<line x1="452.0" y1="144.0" x2="546.8" y2="88.1" stroke="#dc2626" stroke-width="2"/><path d="M514.9 106.9 L508.6 115.5 L504.3 108.3Z" fill="#dc2626"/>
<line x1="452.0" y1="144.0" x2="60.0" y2="375.1" stroke="#64748b" stroke-width="1.2" stroke-dasharray="5 4"/>
<path d="M598.0 58.0 Q626.0 78.0 598.0 98.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<circle cx="607.0" cy="78.0" r="4.5" fill="#1f2937"/>
<text x="628.0" y="82.0" font-size="12.5">eye</text>
<text x="151.0" y="73.0" text-anchor="end" font-weight="700">B</text>
<text x="149.0" y="108.0" text-anchor="end" font-weight="700">A</text>
<text x="386.0" y="84.0" font-weight="700">A′</text>
<text x="388.0" y="148.0" font-weight="700">B′</text>
<text x="52.0" y="84.0" text-anchor="end" font-weight="700">A″</text>
<text x="68.0" y="375.1" font-weight="700">B″</text>
<text x="200.0" y="44.0" text-anchor="middle" font-weight="700">Objective</text>
<text x="452.0" y="0.0" text-anchor="middle" font-weight="700">Eyepiece</text>
<text x="72.0" y="174.0" font-size="12.5" fill="#475569">final image A″B″: virtual, inverted,</text>
<text x="72.0" y="190.0" font-size="12.5" fill="#475569">highly magnified, at distance D from the eye</text>
<text x="386.0" y="50.0" text-anchor="middle" font-size="12" fill="#334155">A′B′: real, inverted,</text>
<text x="386.0" y="65.0" text-anchor="middle" font-size="12" fill="#334155">magnified</text>
<line x1="236.0" y1="-26.0" x2="363.8" y2="-26.0" stroke="#475569" stroke-width="1.1" marker-end="url(#as-cm)"/><line x1="363.8" y1="-26.0" x2="236.0" y2="-26.0" stroke="#475569" stroke-width="1.1" marker-end="url(#as-cm)"/>
<text x="299.9" y="-32.0" text-anchor="middle" font-size="12.5" fill="#334155">L (tube length)</text>
<line x1="236.0" y1="-22.0" x2="236.0" y2="80.0" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="2 3"/>
<line x1="363.8" y1="-22.0" x2="363.8" y2="80.0" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="2 3"/>
</g></svg>"""),
("telescope", "Astronomical (refracting) telescope in normal adjustment: the image formed by the objective lies at the common focus, and the final image is at infinity. Magnifying power m = β/α = fₒ/fₑ.", """<svg viewBox="0 0 680 320" role="img" aria-labelledby="t-te" xmlns="http://www.w3.org/2000/svg">
<title id="t-te">Ray diagram of an astronomical refracting telescope in normal adjustment, with the final image at infinity</title>
<defs><marker id="ak-te" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="ar-te" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker><marker id="ab-te" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="ag-te" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker><marker id="as-te" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#475569"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<line x1="15.0" y1="170.0" x2="665.0" y2="170.0" stroke="#94a3b8" stroke-width="1.2"/>
<path d="M70.0 100.0 Q86.8 170.0 70.0 240.0 Q53.2 170.0 70.0 100.0Z" fill="#dbeafe" fill-opacity=".85" stroke="#2563eb" stroke-width="1.8"/>
<path d="M488.0 100.0 Q504.8 170.0 488.0 240.0 Q471.2 170.0 488.0 100.0Z" fill="#dbeafe" fill-opacity=".85" stroke="#2563eb" stroke-width="1.8"/>
<line x1="15.4" y1="115.3" x2="70.0" y2="122.0" stroke="#dc2626" stroke-width="2"/><path d="M46.9 119.2 L36.7 122.1 L37.7 113.8Z" fill="#dc2626"/>
<line x1="70.0" y1="122.0" x2="488.0" y2="234.1" stroke="#dc2626" stroke-width="2"/><path d="M244.0 168.7 L233.4 170.2 L235.6 162.1Z" fill="#dc2626"/>
<line x1="488.0" y1="234.1" x2="587.9" y2="188.1" stroke="#dc2626" stroke-width="2"/><path d="M554.3 203.6 L547.2 211.5 L543.7 203.9Z" fill="#dc2626"/>
<line x1="15.4" y1="163.3" x2="70.0" y2="170.0" stroke="#dc2626" stroke-width="2"/><path d="M46.9 167.2 L36.7 170.1 L37.7 161.8Z" fill="#dc2626"/>
<line x1="70.0" y1="170.0" x2="488.0" y2="221.3" stroke="#dc2626" stroke-width="2"/><path d="M244.1 191.4 L233.9 194.4 L234.9 186.0Z" fill="#dc2626"/>
<line x1="488.0" y1="221.3" x2="587.9" y2="175.3" stroke="#dc2626" stroke-width="2"/><path d="M554.3 190.8 L547.2 198.7 L543.7 191.1Z" fill="#dc2626"/>
<line x1="15.4" y1="211.3" x2="70.0" y2="218.0" stroke="#dc2626" stroke-width="2"/><path d="M46.9 215.2 L36.7 218.1 L37.7 209.8Z" fill="#dc2626"/>
<line x1="70.0" y1="218.0" x2="488.0" y2="208.5" stroke="#dc2626" stroke-width="2"/><path d="M244.2 214.1 L234.5 218.5 L234.3 210.1Z" fill="#dc2626"/>
<line x1="488.0" y1="208.5" x2="587.9" y2="162.5" stroke="#dc2626" stroke-width="2"/><path d="M554.3 178.0 L547.2 185.9 L543.7 178.3Z" fill="#dc2626"/>
<line x1="400.0" y1="170.0" x2="400.0" y2="210.5" stroke="#1f2937" stroke-width="2.4" marker-end="url(#ak-te)"/>
<circle cx="400.0" cy="170" r="3" fill="#1f2937"/>
<path d="M130.0 170.0 A60 60 0 0 1 129.6 177.3" fill="none" stroke="#b45309" stroke-width="1.6"/>
<text x="140.0" y="186.0" font-weight="700" font-size="14" fill="#b45309">α</text>
<path d="M529.8 150.8 A46 46 0 0 1 534.0 170.0" fill="none" stroke="#b45309" stroke-width="1.6"/>
<text x="544.0" y="160.0" font-weight="700" font-size="14" fill="#b45309">β</text>
<path d="M604.0 84.0 Q642.0 112.0 604.0 140.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<circle cx="615.0" cy="112.0" r="6" fill="#1f2937"/>
<text x="612.0" y="74.0" text-anchor="middle" font-size="12.5">eye</text>
<text x="74.0" y="88.0" text-anchor="middle" font-weight="700">Objective (fₒ large)</text>
<text x="488.0" y="90.0" text-anchor="middle" font-weight="700">Eyepiece (fₑ small)</text>
<text x="404.0" y="162.0" text-anchor="middle" font-size="12" fill="#334155">Fₒ, Fₑ</text>
<text x="390.0" y="232.5" text-anchor="end" font-weight="700">B′</text>
<text x="14.0" y="24.0" font-size="12.5" fill="#dc2626">parallel rays from the top of a distant object</text>
<line x1="70.0" y1="278.0" x2="400.0" y2="278.0" stroke="#475569" stroke-width="1.1" marker-end="url(#as-te)"/><line x1="400.0" y1="278.0" x2="70.0" y2="278.0" stroke="#475569" stroke-width="1.1" marker-end="url(#as-te)"/><text x="235.0" y="272.0" text-anchor="middle" font-size="12.5" fill="#334155">fₒ</text>
<line x1="400.0" y1="278.0" x2="488.0" y2="278.0" stroke="#475569" stroke-width="1.1" marker-end="url(#as-te)"/><line x1="488.0" y1="278.0" x2="400.0" y2="278.0" stroke="#475569" stroke-width="1.1" marker-end="url(#as-te)"/><text x="444.0" y="272.0" text-anchor="middle" font-size="12.5" fill="#334155">fₑ</text>
<line x1="70.0" y1="310.0" x2="488.0" y2="310.0" stroke="#475569" stroke-width="1.1" marker-end="url(#as-te)"/><line x1="488.0" y1="310.0" x2="70.0" y2="310.0" stroke="#475569" stroke-width="1.1" marker-end="url(#as-te)"/><text x="279.0" y="304.0" text-anchor="middle" font-size="12.5" fill="#334155">L = fₒ + fₑ</text>
<line x1="70.0" y1="244.0" x2="70.0" y2="314.0" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="2 3"/>
<line x1="400.0" y1="244.0" x2="400.0" y2="314.0" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="2 3"/>
<line x1="488.0" y1="244.0" x2="488.0" y2="314.0" stroke="#cbd5e1" stroke-width="1" stroke-dasharray="2 3"/>
</g></svg>"""),
("cassegrain", "Cassegrain reflecting telescope: the convex secondary mirror sends the light converging from the concave primary mirror back through a hole in the primary to the eyepiece.", """<svg viewBox="0 0 680 290" role="img" aria-labelledby="t-ca" xmlns="http://www.w3.org/2000/svg">
<title id="t-ca">Cassegrain reflecting telescope: a large concave primary mirror, a small convex secondary mirror and an eyepiece behind a hole in the primary</title>
<defs><marker id="ak-ca" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="ar-ca" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker><marker id="ab-ca" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="ag-ca" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker><marker id="as-ca" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#475569"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<line x1="15.0" y1="150.0" x2="665.0" y2="150.0" stroke="#94a3b8" stroke-width="1.1" stroke-dasharray="6 4"/>
<polyline points="469.9,138.0 469.7,134.0 469.6,130.0 469.4,126.0 469.2,122.0 468.9,118.0 468.6,114.0 468.3,110.0 468.0,106.0 467.6,102.0 467.2,98.0 466.7,94.0 466.2,90.0 465.7,86.0 465.2,82.0 464.6,78.0 464.0,74.0 463.3,70.0 462.6,66.0 461.9,62.0 461.2,58.0 460.4,54.0 459.6,50.0 458.7,46.0 457.9,42.0 456.9,38.0" fill="none" stroke="#1f2937" stroke-width="4"/>
<line x1="471.7" y1="134.0" x2="479.7" y2="140.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="471.3" y1="125.0" x2="479.3" y2="131.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="470.8" y1="116.0" x2="478.8" y2="122.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="470.1" y1="107.0" x2="478.1" y2="113.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="469.2" y1="98.0" x2="477.2" y2="104.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="468.1" y1="89.0" x2="476.1" y2="95.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="466.9" y1="80.0" x2="474.9" y2="86.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="465.5" y1="71.0" x2="473.5" y2="77.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="463.9" y1="62.0" x2="471.9" y2="68.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="462.2" y1="53.0" x2="470.2" y2="59.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="460.3" y1="44.0" x2="468.3" y2="50.0" stroke="#94a3b8" stroke-width="1"/>
<polyline points="469.9,162.0 469.7,166.0 469.6,170.0 469.4,174.0 469.2,178.0 468.9,182.0 468.6,186.0 468.3,190.0 468.0,194.0 467.6,198.0 467.2,202.0 466.7,206.0 466.2,210.0 465.7,214.0 465.2,218.0 464.6,222.0 464.0,226.0 463.3,230.0 462.6,234.0 461.9,238.0 461.2,242.0 460.4,246.0 459.6,250.0 458.7,254.0 457.9,258.0 456.9,262.0" fill="none" stroke="#1f2937" stroke-width="4"/>
<line x1="471.7" y1="166.0" x2="479.7" y2="160.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="471.3" y1="175.0" x2="479.3" y2="169.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="470.8" y1="184.0" x2="478.8" y2="178.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="470.1" y1="193.0" x2="478.1" y2="187.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="469.2" y1="202.0" x2="477.2" y2="196.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="468.1" y1="211.0" x2="476.1" y2="205.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="466.9" y1="220.0" x2="474.9" y2="214.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="465.5" y1="229.0" x2="473.5" y2="223.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="463.9" y1="238.0" x2="471.9" y2="232.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="462.2" y1="247.0" x2="470.2" y2="241.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="460.3" y1="256.0" x2="468.3" y2="250.0" stroke="#94a3b8" stroke-width="1"/>
<polyline points="296.2,180.0 297.0,177.0 297.6,174.0 298.2,171.0 298.6,168.0 299.1,165.0 299.4,162.0 299.7,159.0 299.9,156.0 300.0,153.0 300.0,150.0 300.0,147.0 299.9,144.0 299.7,141.0 299.4,138.0 299.1,135.0 298.6,132.0 298.2,129.0 297.6,126.0 297.0,123.0 296.2,120.0" fill="none" stroke="#1f2937" stroke-width="4"/>
<line x1="295.2" y1="176.0" x2="288.2" y2="182.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="296.6" y1="168.0" x2="289.6" y2="174.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="297.6" y1="160.0" x2="290.6" y2="166.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="298.0" y1="152.0" x2="291.0" y2="158.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="297.9" y1="144.0" x2="290.9" y2="150.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="297.2" y1="136.0" x2="290.2" y2="142.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="296.0" y1="128.0" x2="289.0" y2="134.0" stroke="#94a3b8" stroke-width="1"/>
<line x1="30.0" y1="58.0" x2="461.2" y2="58.0" stroke="#dc2626" stroke-width="2"/><path d="M166.4 58.0 L156.6 62.2 L156.6 53.8Z" fill="#dc2626"/>
<line x1="461.2" y1="58.0" x2="297.0" y2="123.3" stroke="#dc2626" stroke-width="2"/><path d="M372.6 93.2 L380.2 85.7 L383.3 93.5Z" fill="#dc2626"/>
<line x1="297.0" y1="123.3" x2="590.0" y2="150.0" stroke="#dc2626" stroke-width="2"/><path d="M465.1 138.6 L455.0 141.9 L455.8 133.6Z" fill="#dc2626"/>
<line x1="30.0" y1="90.0" x2="466.2" y2="90.0" stroke="#dc2626" stroke-width="2"/><path d="M167.9 90.0 L158.1 94.2 L158.1 85.8Z" fill="#dc2626"/>
<line x1="466.2" y1="90.0" x2="298.7" y2="132.5" stroke="#dc2626" stroke-width="2"/><path d="M375.7 113.0 L384.2 106.5 L386.2 114.7Z" fill="#dc2626"/>
<line x1="298.7" y1="132.5" x2="590.0" y2="150.0" stroke="#dc2626" stroke-width="2"/><path d="M465.9 142.6 L455.9 146.2 L456.4 137.8Z" fill="#dc2626"/>
<line x1="30.0" y1="210.0" x2="466.2" y2="210.0" stroke="#dc2626" stroke-width="2"/><path d="M167.9 210.0 L158.1 214.2 L158.1 205.8Z" fill="#dc2626"/>
<line x1="466.2" y1="210.0" x2="298.7" y2="167.5" stroke="#dc2626" stroke-width="2"/><path d="M375.7 187.0 L386.2 185.3 L384.2 193.5Z" fill="#dc2626"/>
<line x1="298.7" y1="167.5" x2="590.0" y2="150.0" stroke="#dc2626" stroke-width="2"/><path d="M465.9 157.4 L456.4 162.2 L455.9 153.8Z" fill="#dc2626"/>
<line x1="30.0" y1="242.0" x2="461.2" y2="242.0" stroke="#dc2626" stroke-width="2"/><path d="M166.4 242.0 L156.6 246.2 L156.6 237.8Z" fill="#dc2626"/>
<line x1="461.2" y1="242.0" x2="297.0" y2="176.7" stroke="#dc2626" stroke-width="2"/><path d="M372.6 206.8 L383.3 206.5 L380.2 214.3Z" fill="#dc2626"/>
<line x1="297.0" y1="176.7" x2="590.0" y2="150.0" stroke="#dc2626" stroke-width="2"/><path d="M465.1 161.4 L455.8 166.4 L455.0 158.1Z" fill="#dc2626"/>
<path d="M624.0 120.0 Q636.0 150.0 624.0 180.0 Q612.0 150.0 624.0 120.0Z" fill="#dbeafe" fill-opacity=".85" stroke="#2563eb" stroke-width="1.8"/>
<circle cx="590" cy="150" r="2.6" fill="#1f2937"/>
<path d="M650 126 Q682 150 650 174" fill="none" stroke="#1f2937" stroke-width="2"/>
<circle cx="658" cy="150" r="5" fill="#1f2937"/>
<line x1="465.6" y1="50.0" x2="530.0" y2="28.0" stroke="#6b7280" stroke-width="1"/>
<text x="536.0" y="26.0" font-weight="700">Primary mirror</text>
<text x="536.0" y="42.0" font-size="12.5">(concave, large)</text>
<line x1="293.2" y1="176.0" x2="250.0" y2="250.0" stroke="#6b7280" stroke-width="1"/>
<text x="250.0" y="266.0" text-anchor="middle" font-weight="700">Secondary mirror (convex, small)</text>
<line x1="474.0" y1="156.0" x2="520.0" y2="252.0" stroke="#6b7280" stroke-width="1"/>
<text x="520.0" y="268.0" text-anchor="middle" font-size="12.5">hole in primary</text>
<line x1="624.0" y1="180.0" x2="644.0" y2="214.0" stroke="#6b7280" stroke-width="1"/>
<text x="644.0" y="230.0" text-anchor="middle" font-weight="700">Eyepiece</text>
<text x="30.0" y="44.0" font-size="12.5" fill="#dc2626">light from a distant star</text>
</g></svg>"""),
],
"formulas": [
("Focal length of spherical mirror", "f = R/2", "R = −30 cm ⇒ f = −15 cm (concave)"),
("Mirror equation", "1/v + 1/u = 1/f; m = −v/u", "f = −15, u = −25 ⇒ v = −37.5 cm, m = −1.5"),
("Snell's law", "sin i / sin r = n₂₁; n₁₂ = 1/n₂₁", "air → glass, n = 1.5: i = 30° ⇒ r ≈ 19.5°"),
("Apparent depth", "h₁ = h₂/n (normal viewing)", "20 cm of water (n = 4/3) looks 15 cm deep"),
("Critical angle", "sin i_c = 1/n (denser medium to air)", "glass n = 1.5 ⇒ i_c ≈ 41.8°"),
("Refraction at spherical surface", "n₂/v − n₁/u = (n₂ − n₁)/R", "basis of all lens formulas"),
("Lens maker's formula", "1/f = (n₂₁ − 1)(1/R₁ − 1/R₂)", "R₁ = 20, R₂ = −30, n = 1.5 ⇒ f = 24 cm"),
("Thin lens formula", "1/v − 1/u = 1/f; m = v/u", "f = 10, u = −15 ⇒ v = 30 cm, m = −2"),
("Power", "P = 1/f (f in m), unit dioptre", "f = −25 cm ⇒ P = −4 D"),
("Lenses in contact", "1/f = 1/f₁ + 1/f₂; P = P₁ + P₂; m = m₁m₂", "+5 D and −3 D ⇒ +2 D, f = 50 cm"),
("Prism", "A = r₁ + r₂; δ = i + e − A", "at Dₘ: i = e, r = A/2"),
("Prism formula", "n = sin[(A + Dₘ)/2] / sin(A/2)", "A = 60°, Dₘ = 30° ⇒ n = √2"),
("Thin prism", "Dₘ = (n − 1)A", "A = 4°, n = 1.5 ⇒ Dₘ = 2°"),
("Simple microscope", "m = 1 + D/f (near point); m = D/f (infinity)", "f = 5 cm ⇒ m = 6 or 5"),
("Compound microscope", "m = mₒmₑ = (L/fₒ)(D/fₑ) (normal adjustment)", "L = 16, fₒ = 2, fₑ = 5 cm ⇒ m = 40"),
("Astronomical telescope", "m = fₒ/fₑ; L = fₒ + fₑ (normal adjustment)", "fₒ = 150, fₑ = 5 cm ⇒ m = 30, L = 155 cm"),
],
"worked": [
("An object is placed 25 cm in front of a concave mirror of focal length 15 cm. Find the position, nature and magnification of the image. (2 marks)", """
<ol>
<li>Signs: u = −25 cm, f = −15 cm.</li>
<li>1/v = 1/f − 1/u = −1/15 + 1/25 = (−5 + 3)/75 = −2/75, so <b>v = −37.5 cm</b>.</li>
<li>m = −v/u = −(−37.5)/(−25) = <b>−1.5</b>.</li>
</ol>
<p class="ans">The image is 37.5 cm in front of the mirror; it is real, inverted and 1.5 times the size of the object.</p>
"""),
("A tank is filled with water (n = 4/3) to a depth of 20 cm. A coin lies at the bottom. By how much does the coin appear to be raised when viewed from directly above? (2 marks)", """
<ol>
<li>Apparent depth = real depth/n = 20/(4/3) = <b>15 cm</b>.</li>
<li>Apparent rise = 20 − 15 = <b>5 cm</b> (equivalently h(1 − 1/n) = 20 × 1/4).</li>
</ol>
<p class="ans">The coin appears raised by 5 cm.</p>
"""),
("(a) Calculate the critical angle for a glass–air interface (n_glass = 1.5) and for a glass–water interface (n_water = 1.33). (b) State the two conditions for total internal reflection. (3 marks)", """
<ol>
<li>(a) Glass–air: sin i_c = 1/1.5 = 0.667 ⇒ <b>i_c ≈ 41.8°</b>.</li>
<li>Glass–water: sin i_c = n_water/n_glass = 1.33/1.5 = 0.887 ⇒ <b>i_c ≈ 62.5°</b>.</li>
<li>(b) Light must travel from the optically <b>denser</b> to the <b>rarer</b> medium, and the angle of incidence in the denser medium must be <b>greater than the critical angle</b>.</li>
</ol>
<p class="ans">i_c ≈ 41.8° (glass–air) and ≈ 62.5° (glass–water). The critical angle is larger when the second medium is denser, so TIR is harder at a glass–water boundary.</p>
"""),
("A double-convex lens of glass (n = 1.5) has radii of curvature 20 cm and 30 cm. Find its focal length in air. What is its focal length when it is immersed in water (n = 4/3)? (3 marks)", """
<ol>
<li>Signs for a double-convex lens: R₁ = +20 cm, R₂ = −30 cm, so 1/R₁ − 1/R₂ = 1/20 + 1/30 = 1/12 cm⁻¹.</li>
<li>In air: 1/f = (1.5 − 1) × 1/12 = 1/24 ⇒ <b>f = 24 cm</b>.</li>
<li>In water: n₂₁ = 1.5/(4/3) = 9/8, so 1/f′ = (9/8 − 1) × 1/12 = 1/96 ⇒ <b>f′ = 96 cm</b>.</li>
</ol>
<p class="ans">f = 24 cm in air; in water it becomes 96 cm — four times longer, and still converging because n_glass &gt; n_water.</p>
"""),
("Two thin lenses of focal lengths +20 cm and −30 cm are placed in contact. Find the power and focal length of the combination. Is it converging or diverging? (2 marks)", """
<ol>
<li>P₁ = 100/20 = +5 D; P₂ = 100/(−30) = −3.33 D.</li>
<li>P = P₁ + P₂ = <b>+1.67 D</b>.</li>
<li>f = 1/P = 100/1.67 cm = <b>60 cm</b> (check: 1/f = 1/20 − 1/30 = 1/60).</li>
</ol>
<p class="ans">P ≈ +1.67 D, f = +60 cm: the combination is converging.</p>
"""),
("The angle of minimum deviation for a prism of angle 60° is found to be 30°. Find (a) the refractive index of the prism material, (b) the angle of incidence at minimum deviation, (c) the angle of refraction at the first face. (3 marks)", """
<ol>
<li>(a) n = sin[(A + Dₘ)/2]/sin(A/2) = sin 45°/sin 30° = 0.7071/0.5 = <b>√2 ≈ 1.414</b>.</li>
<li>(b) At minimum deviation i = (A + Dₘ)/2 = <b>45°</b> (and e = i = 45°).</li>
<li>(c) r₁ = r₂ = A/2 = <b>30°</b>; check: sin 45°/sin 30° = 1.414 ✓.</li>
</ol>
<p class="ans">n = 1.414; i = e = 45°; r = 30°. The ray inside the prism runs parallel to its base.</p>
"""),
("(a) Draw a labelled ray diagram of a compound microscope forming the final image at the near point, and write the expression for its magnifying power. (b) A compound microscope has an objective of focal length 2.0 cm and an eyepiece of focal length 6.25 cm, 15 cm apart. Where must an object be placed so that the final image is at the least distance of distinct vision (25 cm)? Find the magnifying power. (5 marks)", """
<ol>
<li>(a) Diagram as in Fig. 3: object just beyond Fₒ; objective forms real, inverted, magnified A′B′ inside the focus of the eyepiece; eyepiece forms the virtual final image A″B″ at D. m = mₒmₑ = (vₒ/uₒ)(1 + D/fₑ); in normal adjustment m ≈ (L/fₒ)(D/fₑ).</li>
<li>(b) <b>Eyepiece:</b> vₑ = −25 cm, fₑ = 6.25 cm. 1/uₑ = 1/vₑ − 1/fₑ = −1/25 − 1/6.25 = −0.04 − 0.16 = −0.20 ⇒ <b>uₑ = −5 cm</b>.</li>
<li><b>Objective:</b> the image A′B′ is 15 − 5 = 10 cm from the objective, so vₒ = +10 cm, fₒ = 2.0 cm. 1/uₒ = 1/vₒ − 1/fₒ = 1/10 − 1/2 = −0.4 ⇒ <b>uₒ = −2.5 cm</b>.</li>
<li>mₒ = vₒ/uₒ = 10/(−2.5) = −4; mₑ = 1 + D/fₑ = 1 + 25/6.25 = 5.</li>
<li>m = mₒ × mₑ = −4 × 5 = <b>−20</b>.</li>
</ol>
<p class="ans">The object must be 2.5 cm in front of the objective; the magnifying power is 20 (the minus sign shows the final image is inverted).</p>
"""),
("A small telescope has an objective of focal length 150 cm and an eyepiece of focal length 5.0 cm. Find (a) the magnifying power and the separation of the lenses in normal adjustment, (b) the magnifying power when the final image is formed at 25 cm. (3 marks)", """
<ol>
<li>(a) m = fₒ/fₑ = 150/5 = <b>30</b>; L = fₒ + fₑ = 150 + 5 = <b>155 cm</b>.</li>
<li>(b) m = (fₒ/fₑ)(1 + fₑ/D) = 30 × (1 + 5/25) = 30 × 1.2 = <b>36</b>.</li>
<li>(For (b) the eyepiece is moved in: 1/uₑ = −1/25 − 1/5 ⇒ uₑ = −4.17 cm, so the separation becomes 150 + 4.17 ≈ 154.2 cm.)</li>
</ol>
<p class="ans">m = 30 with L = 155 cm in normal adjustment; m = 36 with the final image at the near point.</p>
"""),
],
"mistakes": [
("Wrong signs in the mirror or lens formula", "Taking u = +25 cm for a real object, or f = +15 cm for a concave mirror.", "Distances against the incident light are negative: a real object has u negative; a concave mirror has f negative, a convex lens f positive."),
("Mixing up the two formulas", "Using 1/v + 1/u = 1/f for a lens, or m = v/u for a mirror.", "Mirror: 1/v + 1/u = 1/f and m = −v/u. Lens: 1/v − 1/u = 1/f and m = v/u."),
("Sign of R₂ in the lens maker's formula", "Writing 1/f = (n − 1)(1/20 − 1/30) for a double-convex lens.", "For a double-convex lens R₂ is negative: 1/f = (n − 1)(1/20 + 1/30)."),
("Forgetting the relative index", "Using n = 1.5 in the lens maker's formula for a lens in water.", "Use n₂₁ = n_lens/n_medium, e.g. 1.5/1.33. The focal length increases in water."),
("Power with f in centimetres", "f = 25 cm ⇒ P = 1/25 = 0.04 D.", "Convert f to metres: P = 1/0.25 m = 4 D, or P = 100/f(cm)."),
("Incomplete TIR condition", "“TIR happens when the angle of incidence is large.”", "Light must go from denser to rarer medium AND the angle of incidence must exceed the critical angle."),
("Wrong telescope requirements", "Saying the objective of a telescope should have a small focal length, like a microscope.", "Telescope: large fₒ and large aperture, small fₑ. Microscope: both fₒ and fₑ small, fₒ the smaller."),
],
"revision": [
"Sign convention: distances from the pole; along incident light +, against it −; heights above axis +.",
"f = R/2; concave mirror f negative, convex mirror f positive.",
"Mirror: 1/v + 1/u = 1/f, m = −v/u. Lens: 1/v − 1/u = 1/f, m = v/u.",
"Snell's law: sin i/sin r = n₂₁; n₁₂ = 1/n₂₁; apparent depth = real depth/n.",
"Critical angle: sin i_c = 1/n; glass ≈ 41.8°, water ≈ 48.8°, diamond ≈ 24.4°.",
"TIR needs denser → rarer and i > i_c; uses: mirage, diamond sparkle, reflecting prisms, optical fibres.",
"Optical fibre: core of higher n, cladding of lower n; repeated TIR with little loss.",
"Spherical surface: n₂/v − n₁/u = (n₂ − n₁)/R.",
"Lens maker: 1/f = (n₂₁ − 1)(1/R₁ − 1/R₂); a convex lens in water has a longer f.",
"Power P = 1/f (metres), unit dioptre; lenses in contact: P = P₁ + P₂, m = m₁m₂.",
"Prism: A = r₁ + r₂, δ = i + e − A; at Dₘ, i = e and r = A/2.",
"n = sin[(A + Dₘ)/2]/sin(A/2); thin prism Dₘ = (n − 1)A.",
"Simple microscope: m = 1 + D/f (near point) or D/f (infinity), D = 25 cm.",
"Compound microscope: m = (L/fₒ)(D/fₑ); intermediate image real and inverted; final image inverted.",
"Telescope: m = fₒ/fₑ, L = fₒ + fₑ in normal adjustment; at near point m = (fₒ/fₑ)(1 + fₑ/D).",
"Reflecting telescope: no chromatic aberration, lighter, supported over whole back; Cassegrain uses a convex secondary.",
],
"practice": [
("chapters/ray-optics-12.html", "Ray Optics chapter quiz"),
("cbse-class-12-physics-mock-papers.html", "Class 12 Physics mock papers"),
("virtual-labs/physics/convex-lens-focal-length.html", "Virtual lab: focal length of a convex lens"),
("virtual-labs/physics/19-refraction-through-a-prism.html", "Virtual lab: refraction through a prism"),
("virtual-labs/physics/21-total-internal-reflection.html", "Virtual lab: total internal reflection"),
("formula-board/", "Formula Board revision cards"),
],
}
