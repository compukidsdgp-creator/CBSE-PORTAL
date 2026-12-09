"""Class 12 Chemistry — Chapter 5: Coordination Compounds (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "coordination-compounds",
"class": "12", "subject": "Chemistry", "subject_slug": "chemistry", "number": 5,
"title": "Coordination Compounds",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-09",
"unit": "Unit 5 · Coordination Compounds",
"description": "CBSE Class 12 Chemistry Chapter 5 notes: Werner's theory, ligands and coordination number, IUPAC nomenclature, structural and stereoisomerism, valence bond theory, magnetic moment, crystal field theory and colour, bonding in metal carbonyls and uses of coordination compounds — with diagrams, worked answers and common mistakes.",
"glance": """
<p>A coordination compound has a central metal atom or ion bonded to a fixed number of <b>ligands</b> that donate electron pairs to it, written inside square brackets, e.g. [Co(NH₃)₆]Cl₃. This chapter (7 marks) asks you to <b>name</b> complexes by IUPAC rules, draw their <b>isomers</b>, and explain their shape, magnetism and colour using <b>valence bond theory</b> and <b>crystal field theory</b>.</p>
<ul>
  <li>IUPAC names and formulae — almost certain in every paper.</li>
  <li>Hybridisation, shape and magnetic behaviour by VBT: [Co(NH₃)₆]³⁺ vs [CoF₆]³⁻, [Ni(CN)₄]²⁻ vs [NiCl₄]²⁻.</li>
  <li>Crystal field splitting diagrams, high-spin vs low-spin, the spectrochemical series and colour.</li>
  <li>Geometrical (cis/trans, fac/mer) and optical isomers — be ready to draw them.</li>
  <li>Spin-only magnetic moment, Werner's AgCl experiment, synergic bonding in carbonyls.</li>
</ul>
""",
"concepts": [
("Double salts, complexes and Werner's theory", """
<p>When salts such as KCl and MgCl₂ crystallise together they may form a <b>double salt</b> (carnallite, KCl·MgCl₂·6H₂O; Mohr's salt, FeSO₄·(NH₄)₂SO₄·6H₂O). In water a double salt breaks up completely into its simple ions. A <b>complex</b> keeps part of its identity: a solution of K₄[Fe(CN)₆] gives no test for Fe²⁺, because the iron stays locked inside the [Fe(CN)₆]⁴⁻ ion.</p>
<p>Alfred Werner (1898) studied the compounds of cobalt(III) chloride with ammonia. Adding excess AgNO₃ to one mole of each precipitated a different amount of AgCl, and their molar conductivities matched different numbers of ions:</p>
<table>
<tr><th>Compound (colour)</th><th>mol AgCl</th><th>Werner formula</th><th>Ions</th></tr>
<tr><td>CoCl₃·6NH₃ (yellow)</td><td>3</td><td>[Co(NH₃)₆]³⁺ 3Cl⁻</td><td>4 (1 : 3)</td></tr>
<tr><td>CoCl₃·5NH₃ (purple)</td><td>2</td><td>[CoCl(NH₃)₅]²⁺ 2Cl⁻</td><td>3 (1 : 2)</td></tr>
<tr><td>CoCl₃·4NH₃ (green / violet)</td><td>1</td><td>[CoCl₂(NH₃)₄]⁺ Cl⁻</td><td>2 (1 : 1)</td></tr>
</table>
<p>Only chloride outside the bracket is free to precipitate. Werner explained this with two kinds of valence:</p>
<ul>
  <li><b>Primary valence</b> — ionisable, equal to the oxidation state of the metal, satisfied by negative ions (3 for Co³⁺).</li>
  <li><b>Secondary valence</b> — non-ionisable, equal to the <b>coordination number</b>, fixed for a metal (6 for Co³⁺), satisfied by neutral molecules or negative ions.</li>
  <li>Secondary valences point in definite directions in space, giving the complex a definite shape (octahedral, tetrahedral, square planar). The two forms of CoCl₃·4NH₃ are cis and trans isomers, which Werner's directional bonds could explain.</li>
</ul>
"""),
("Key terms", """
<ul>
  <li><b>Coordination entity</b> — a central atom/ion bonded to a fixed number of ions or molecules, e.g. [CoCl₃(NH₃)₃], [Fe(CN)₆]⁴⁻.</li>
  <li><b>Central atom/ion</b> — the atom that accepts electron pairs; it acts as a <b>Lewis acid</b> (Ni in [NiCl₂(H₂O)₄], Fe³⁺ in [Fe(CN)₆]³⁻).</li>
  <li><b>Ligands</b> — ions or molecules bound to the central atom through a donor atom (Lewis bases). By the number of donor atoms: <b>unidentate</b> (Cl⁻, H₂O, NH₃), <b>didentate</b> (ethane-1,2-diamine, H₂NCH₂CH₂NH₂ = en; oxalate C₂O₄²⁻), <b>polydentate</b> (EDTA⁴⁻ is hexadentate).</li>
  <li><b>Chelate</b> — a di- or polydentate ligand that binds through two or more atoms forms a ring; such complexes are more stable than similar complexes of unidentate ligands.</li>
  <li><b>Ambidentate ligand</b> — can bind through either of two different atoms: NO₂⁻ (through N, nitrito-N; through O, nitrito-O) and SCN⁻ (through S, thiocyanato-S; through N, thiocyanato-N).</li>
  <li><b>Coordination number (CN)</b> — the number of donor atoms directly bonded to the central atom: 6 in [PtCl₆]²⁻, 4 in [Ni(NH₃)₄]²⁺, and 6 in [Co(en)₃]³⁺ (three ligands, two donor atoms each). Only σ bonds count.</li>
  <li><b>Coordination sphere</b> — the central atom with its ligands, in square brackets; ions outside are <b>counter ions</b> (Cl⁻ in [Co(NH₃)₆]Cl₃; K⁺ in K₄[Fe(CN)₆]).</li>
  <li><b>Coordination polyhedron</b> — the shape formed by the donor atoms: octahedral, square planar, tetrahedral, etc.</li>
  <li><b>Oxidation number</b> of the central atom — the charge it would carry if all ligands were removed with their electron pairs: in [Cu(CN)₄]³⁻, x − 4 = −3, so x = +1.</li>
  <li><b>Homoleptic</b> complexes have one kind of ligand ([Co(NH₃)₆]³⁺); <b>heteroleptic</b> complexes have more than one ([Co(NH₃)₄Cl₂]⁺).</li>
</ul>
"""),
("Writing formulas and IUPAC names", """
<p><b>Formula rules.</b> Write the central atom first, then the ligands in alphabetical order (polydentate ligands too), enclose the whole entity in square brackets, put abbreviations and polyatomic ligands in parentheses, leave no space between ligands and metal, and show the charge of a charged entity outside the bracket as a superscript, e.g. [Co(CN)₆]³⁻, [Cr(H₂O)₆]³⁺. Charges of the cation and anion must balance.</p>
<p><b>Naming rules.</b></p>
<ol>
  <li>Name the cation first, then the anion, whether or not the complex is the cation.</li>
  <li>Inside the entity, name the <b>ligands first in alphabetical order</b>, then the metal.</li>
  <li>Anionic ligands end in <b>-o</b>: chlorido (Cl⁻), cyanido (CN⁻), hydroxido (OH⁻), oxalato (C₂O₄²⁻), nitrito-N (NO₂⁻ via N), sulphato. Neutral ligands keep their names except <b>aqua</b> (H₂O), <b>ammine</b> (NH₃), <b>carbonyl</b> (CO) and <b>nitrosyl</b> (NO).</li>
  <li>Use di-, tri-, tetra- for simple ligands; for ligands whose names already contain a number (ethane-1,2-diamine) use <b>bis-, tris-, tetrakis-</b> with the name in brackets. These prefixes are ignored when alphabetising.</li>
  <li>Give the metal's oxidation state in Roman numerals in brackets, with no space: cobalt(III).</li>
  <li>If the complex is an <b>anion</b>, the metal name ends in <b>-ate</b>: cobaltate, nickelate, and Latin roots for some — ferrate (Fe), cuprate (Cu), argentate (Ag), aurate (Au), plumbate (Pb), stannate (Sn).</li>
  <li>A neutral complex is named like a complex cation.</li>
</ol>
<p>Examples: [Cr(NH₃)₃(H₂O)₃]Cl₃ — triamminetriaquachromium(III) chloride; [Co(H₂NCH₂CH₂NH₂)₃]₂(SO₄)₃ — tris(ethane-1,2-diamine)cobalt(III) sulphate; [Ag(NH₃)₂][Ag(CN)₂] — diamminesilver(I) dicyanidoargentate(I); K₄[Fe(CN)₆] — potassium hexacyanidoferrate(II).</p>
"""),
("Isomerism in coordination compounds", """
<p>Isomers have the same formula but a different arrangement of atoms. <b>Structural isomers</b> have different bonds; <b>stereoisomers</b> have the same bonds but different spatial arrangement.</p>
<p><b>Structural isomerism</b></p>
<ul>
  <li><b>Linkage</b> — an ambidentate ligand binds through different atoms: [Co(NH₃)₅(NO₂)]Cl₂ exists as a red form (nitrite bound through O) and a yellow form (bound through N).</li>
  <li><b>Coordination</b> — ligands are exchanged between a complex cation and a complex anion: [Co(NH₃)₆][Cr(CN)₆] and [Cr(NH₃)₆][Co(CN)₆].</li>
  <li><b>Ionisation</b> — a counter ion is itself a possible ligand and swaps with a ligand, so the compounds give different ions in solution: [Co(NH₃)₅(SO₄)]Br and [Co(NH₃)₅Br]SO₄.</li>
  <li><b>Solvate (hydrate)</b> — water is either a ligand or lattice water: [Cr(H₂O)₆]Cl₃ (violet) and [CrCl(H₂O)₅]Cl₂·H₂O (grey-green).</li>
</ul>
<p><b>Geometrical isomerism</b> occurs in heteroleptic complexes because ligands can occupy different relative positions.</p>
<ul>
  <li>Square planar [MX₂L₂], e.g. [Pt(NH₃)₂Cl₂]: <b>cis</b> (like groups adjacent) and <b>trans</b> (opposite). [MABXL] type gives three isomers.</li>
  <li>Octahedral [MX₂L₄], e.g. [Co(NH₃)₄Cl₂]⁺: cis (violet) and trans (green). Also [MX₂(L–L)₂], e.g. [CoCl₂(en)₂]⁺.</li>
  <li>Octahedral [MA₃B₃], e.g. [Co(NH₃)₃(NO₂)₃]: <b>fac</b> (three identical donors on one face of the octahedron) and <b>mer</b> (around a meridian).</li>
  <li><b>Tetrahedral complexes do not show geometrical isomerism</b>: all four positions are adjacent to one another, so every arrangement is the same.</li>
</ul>
<p><b>Optical isomerism.</b> Optical isomers (<b>enantiomers</b>) are mirror images that cannot be superimposed. They rotate plane-polarised light equally in opposite directions: <b>dextro (d)</b> to the right, <b>laevo (l)</b> to the left. It is common in octahedral complexes with didentate ligands: [Co(en)₃]³⁺ and cis-[PtCl₂(en)₂]²⁺ are optically active; the trans isomer of [PtCl₂(en)₂]²⁺ has a plane of symmetry and is optically inactive. Likewise cis-[Co(NH₃)Cl(en)₂]²⁺ is optically active.</p>
"""),
("Valence bond theory (VBT)", """
<p>VBT says the metal uses hybridised (n−1)d, ns, np or ns, np, nd orbitals, and each ligand donates an electron pair into one empty hybrid orbital. The type of hybridisation fixes the shape:</p>
<table>
<tr><th>CN</th><th>Hybridisation</th><th>Shape</th></tr>
<tr><td>4</td><td>sp³</td><td>tetrahedral</td></tr>
<tr><td>4</td><td>dsp²</td><td>square planar</td></tr>
<tr><td>5</td><td>sp³d</td><td>trigonal bipyramidal</td></tr>
<tr><td>6</td><td>d²sp³ (inner orbital) or sp³d² (outer orbital)</td><td>octahedral</td></tr>
</table>
<ul>
  <li><b>[Co(NH₃)₆]³⁺</b>: Co³⁺ is 3d⁶. The six d electrons pair up in three 3d orbitals, leaving two 3d orbitals empty for d²sp³ hybridisation. Octahedral, <b>inner orbital</b> (low-spin) complex, no unpaired electron — <b>diamagnetic</b>.</li>
  <li><b>[CoF₆]³⁻</b>: F⁻ does not cause pairing, so 4s, 4p and two 4d orbitals hybridise (sp³d²). Octahedral, <b>outer orbital</b> (high-spin) complex with four unpaired electrons — <b>paramagnetic</b>.</li>
  <li><b>[NiCl₄]²⁻</b>: Ni²⁺ is 3d⁸ with two unpaired electrons; sp³ hybridisation, tetrahedral, paramagnetic.</li>
  <li><b>[Ni(CN)₄]²⁻</b>: CN⁻ pairs the two 3d electrons, freeing one 3d orbital; dsp² hybridisation, square planar, diamagnetic.</li>
</ul>
<p><b>Magnetic properties.</b> The number of unpaired electrons (n) follows from the measured magnetic moment, using the spin-only formula:</p>
<p class="eq">μ = √[n(n + 2)] BM</p>
<p>For d⁴–d⁷ ions in octahedral complexes, magnetic data decide between inner and outer orbital complexes. [Mn(CN)₆]³⁻ has two unpaired electrons and [Fe(CN)₆]³⁻ has one (both d²sp³), while [MnCl₆]³⁻ and [FeF₆]³⁻ have four and five (both sp³d²). Cr³⁺ (d³) always leaves two 3d orbitals empty, so [Cr(NH₃)₆]³⁺ is d²sp³ with three unpaired electrons whatever the ligand.</p>
<p><b>Limitations of VBT:</b> it involves assumptions; it gives no quantitative account of magnetic data; it does not explain colour; it does not distinguish weak and strong ligands; it cannot predict whether a 4-coordinate complex is tetrahedral or square planar; and it does not explain thermodynamic or kinetic stabilities.</p>
"""),
("Crystal field theory (CFT)", """
<p>CFT treats the metal–ligand bond as purely <b>ionic</b>: ligands are point charges (anions) or point dipoles (neutral molecules) that repel the metal's d electrons. In a free ion the five d orbitals are <b>degenerate</b> (equal in energy). An unsymmetrical field of ligands removes this degeneracy — <b>crystal field splitting</b>.</p>
<p><b>Octahedral field.</b> Six ligands approach along the x, y and z axes. The dx²−y² and dz² orbitals point straight at them and are raised in energy (<b>eg</b> set); dxy, dyz and dzx point between the axes and are lowered (<b>t₂g</b> set). The gap is the crystal field splitting energy:</p>
<p class="eq">eg : +0.6 Δₒ   ·   t₂g : −0.4 Δₒ</p>
<p>Δₒ depends on the ligand. Arranging ligands in increasing order of field strength gives the <b>spectrochemical series</b>:</p>
<p class="eq">I⁻ &lt; Br⁻ &lt; SCN⁻ &lt; Cl⁻ &lt; S²⁻ &lt; F⁻ &lt; OH⁻ &lt; C₂O₄²⁻ &lt; H₂O &lt; NCS⁻ &lt; edta⁴⁻ &lt; NH₃ &lt; en &lt; CN⁻ &lt; CO</p>
<p>Electrons d¹–d³ go singly into t₂g. For d⁴ there are two choices, decided by comparing Δₒ with the <b>pairing energy P</b>:</p>
<ul>
  <li><b>Δₒ &lt; P</b> (weak field ligand): the fourth electron enters eg → t₂g³eg¹, a <b>high-spin</b> complex.</li>
  <li><b>Δₒ &gt; P</b> (strong field ligand): it pairs in t₂g → t₂g⁴eg⁰, a <b>low-spin</b> complex.</li>
</ul>
<p>The same choice arises for d⁵, d⁶ and d⁷. For d⁸–d¹⁰ the configuration is the same either way.</p>
<p><b>Tetrahedral field.</b> No ligand points directly at any d orbital; the orbitals between the axes (t₂) are closer to the ligands than those along the axes (e), so the order is <b>reversed</b>: e lower, t₂ higher. With only four ligands and no direct approach,</p>
<p class="eq">Δₜ = (4/9) Δₒ</p>
<p>Δₜ is almost never larger than P, so low-spin tetrahedral complexes are rarely observed.</p>
<p><b>Colour.</b> When white light falls on a complex, an electron is promoted from t₂g to eg by absorbing light of energy Δₒ — a <b>d–d transition</b>. The complex shows the <b>complementary colour</b> of the light absorbed. [Ti(H₂O)₆]³⁺ (d¹) absorbs blue-green light (about 498 nm) and looks <b>violet</b>. Without ligands there is no splitting and no colour: anhydrous CuSO₄ is white but CuSO₄·5H₂O is blue, and [Ti(H₂O)₆]Cl₃ loses its colour when heated to remove water. A change of ligand changes Δₒ and hence the colour: adding en step by step to green [Ni(H₂O)₆]²⁺ turns it pale blue, then blue/purple, then violet. Gemstones owe their colour to the same effect — ruby is Al₂O₃ with a little Cr³⁺ and emerald is beryl with Cr³⁺ in a different field.</p>
<p><b>Limitations of CFT:</b> anionic ligands should give the largest splitting, yet they sit at the weak end of the series; and treating bonds as purely ionic ignores their covalent character.</p>
"""),
("Bonding in metal carbonyls", """
<p>Homoleptic carbonyls contain only CO ligands: <b>Ni(CO)₄</b> is tetrahedral, <b>Fe(CO)₅</b> trigonal bipyramidal and <b>Cr(CO)₆</b> octahedral. <b>Mn₂(CO)₁₀</b> is two square-pyramidal Mn(CO)₅ units joined by an Mn–Mn bond, and <b>Co₂(CO)₈</b> has a Co–Co bond bridged by two CO groups.</p>
<p>The M–C bond has both σ and π character:</p>
<ul>
  <li><b>σ bond</b> — the carbon of CO donates its lone pair into an empty orbital of the metal.</li>
  <li><b>π bond</b> — a filled d orbital of the metal donates electrons back into the empty antibonding π* orbital of CO (<b>back bonding</b>).</li>
</ul>
<p>Each effect strengthens the other — the more σ donation, the more electron density the metal can push back — so the bonding is called <b>synergic</b>. It makes the M–C bond strong and weakens the C≡O bond slightly.</p>
"""),
("Importance and applications", """
<ul>
  <li><b>Analytical chemistry:</b> colour reactions and precipitates of complexes identify metal ions — Ni²⁺ gives a red precipitate with dimethylglyoxime (DMG). <b>Hardness of water</b> is estimated by titration with Na₂EDTA, which forms stable complexes with Ca²⁺ and Mg²⁺.</li>
  <li><b>Metallurgy:</b> silver and gold are extracted as soluble cyanide complexes [Ag(CN)₂]⁻ and [Au(CN)₂]⁻ and then recovered by adding zinc. Impure nickel is converted to volatile [Ni(CO)₄], which is decomposed to give pure nickel (Mond process).</li>
  <li><b>Biology:</b> chlorophyll is a Mg complex, haemoglobin an Fe complex and vitamin B₁₂ (cyanocobalamin) a Co complex.</li>
  <li><b>Catalysis:</b> Wilkinson's catalyst, [(Ph₃P)₃RhCl], is used for hydrogenation of alkenes.</li>
  <li><b>Electroplating</b> of silver and gold uses [Ag(CN)₂]⁻ and [Au(CN)₂]⁻, which give a smoother, more even coating than simple ions.</li>
  <li><b>Photography:</b> the developed film is fixed with hypo, which dissolves unexposed AgBr as [Ag(S₂O₃)₂]³⁻.</li>
  <li><b>Medicine:</b> EDTA removes excess lead (lead poisoning), D-penicillamine and desferrioxamine B remove excess copper and iron, and <b>cisplatin</b> (cis-[Pt(NH₃)₂Cl₂]) inhibits the growth of tumours.</li>
</ul>
"""),
],
"diagrams": [
("crystal-field", "Crystal field splitting: in an octahedral field eg rises by 0.6 Δₒ and t₂g falls by 0.4 Δₒ; in a tetrahedral field the order is reversed and Δₜ = 4/9 Δₒ.", """
<svg viewBox="0 0 600 330" role="img" aria-labelledby="t-cf" xmlns="http://www.w3.org/2000/svg">
<title id="t-cf">Splitting of d orbitals in an octahedral and a tetrahedral crystal field</title>
<defs><marker id="ah-cf" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#b45309"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="150" y="30" text-anchor="middle" font-weight="700">Octahedral field</text>
<text x="455" y="30" text-anchor="middle" font-weight="700">Tetrahedral field</text>
<line x1="302" y1="18" x2="302" y2="262" stroke="#e5e7eb" stroke-width="1.5"/>
<line x1="24" y1="185" x2="42" y2="185" stroke="#3a4a63" stroke-width="3" stroke-linecap="round"/><line x1="46" y1="185" x2="64" y2="185" stroke="#3a4a63" stroke-width="3" stroke-linecap="round"/><line x1="68" y1="185" x2="86" y2="185" stroke="#3a4a63" stroke-width="3" stroke-linecap="round"/><line x1="90" y1="185" x2="108" y2="185" stroke="#3a4a63" stroke-width="3" stroke-linecap="round"/><line x1="112" y1="185" x2="130" y2="185" stroke="#3a4a63" stroke-width="3" stroke-linecap="round"/>
<text x="76" y="210" text-anchor="middle" font-size="12">free ion</text>
<text x="76" y="225" text-anchor="middle" font-size="11" fill="#4b5563">(5 equal d orbitals)</text>
<line x1="136" y1="165" x2="250" y2="165" stroke="#9ca3af" stroke-dasharray="5 4"/>
<text x="193" y="160" text-anchor="middle" font-size="10" fill="#6b7280">barycentre</text>
<path d="M132 185 L162 110 M132 185 L156 205" stroke="#cbd5e1" fill="none"/>
<line x1="166" y1="110" x2="190" y2="110" stroke="#3a4a63" stroke-width="3" stroke-linecap="round"/><line x1="196" y1="110" x2="220" y2="110" stroke="#3a4a63" stroke-width="3" stroke-linecap="round"/>
<line x1="156" y1="205" x2="180" y2="205" stroke="#3a4a63" stroke-width="3" stroke-linecap="round"/><line x1="186" y1="205" x2="210" y2="205" stroke="#3a4a63" stroke-width="3" stroke-linecap="round"/><line x1="216" y1="205" x2="240" y2="205" stroke="#3a4a63" stroke-width="3" stroke-linecap="round"/>
<text x="166" y="92" font-weight="700">e<tspan dy="4" font-size="10">g</tspan><tspan dy="-4" font-weight="400"> (+0.6 Δ<tspan dy="4" font-size="10">o</tspan><tspan dy="-4">)</tspan></tspan></text>
<text x="150" y="232" font-weight="700">t<tspan dy="4" font-size="10">2g</tspan><tspan dy="-4" font-weight="400"> (−0.4 Δ<tspan dy="4" font-size="10">o</tspan><tspan dy="-4">)</tspan></tspan></text>
<text x="150" y="250" font-size="11" fill="#4b5563">d<tspan dy="3" font-size="9">xy</tspan><tspan dy="-3">, d</tspan><tspan dy="3" font-size="9">yz</tspan><tspan dy="-3">, d</tspan><tspan dy="3" font-size="9">zx</tspan></text>
<text x="166" y="76" font-size="11" fill="#4b5563">d<tspan dy="3" font-size="9">x²−y²</tspan><tspan dy="-3">, d</tspan><tspan dy="3" font-size="9">z²</tspan></text>
<line x1="262" y1="113" x2="262" y2="202" stroke="#b45309" stroke-width="2" marker-start="url(#ah-cf)" marker-end="url(#ah-cf)"/>
<text x="270" y="162" font-weight="700" fill="#b45309">Δ<tspan dy="4" font-size="10">o</tspan></text>
<line x1="318" y1="185" x2="336" y2="185" stroke="#3a4a63" stroke-width="3" stroke-linecap="round"/><line x1="340" y1="185" x2="358" y2="185" stroke="#3a4a63" stroke-width="3" stroke-linecap="round"/><line x1="362" y1="185" x2="380" y2="185" stroke="#3a4a63" stroke-width="3" stroke-linecap="round"/><line x1="384" y1="185" x2="402" y2="185" stroke="#3a4a63" stroke-width="3" stroke-linecap="round"/><line x1="406" y1="185" x2="424" y2="185" stroke="#3a4a63" stroke-width="3" stroke-linecap="round"/>
<text x="370" y="210" text-anchor="middle" font-size="12">free ion</text>
<line x1="430" y1="165" x2="540" y2="165" stroke="#9ca3af" stroke-dasharray="5 4"/>
<path d="M426 185 L452 149 M426 185 L466 189" stroke="#cbd5e1" fill="none"/>
<line x1="456" y1="149" x2="480" y2="149" stroke="#3a4a63" stroke-width="3" stroke-linecap="round"/><line x1="486" y1="149" x2="510" y2="149" stroke="#3a4a63" stroke-width="3" stroke-linecap="round"/><line x1="516" y1="149" x2="540" y2="149" stroke="#3a4a63" stroke-width="3" stroke-linecap="round"/>
<line x1="470" y1="189" x2="494" y2="189" stroke="#3a4a63" stroke-width="3" stroke-linecap="round"/><line x1="500" y1="189" x2="524" y2="189" stroke="#3a4a63" stroke-width="3" stroke-linecap="round"/>
<text x="440" y="118" font-weight="700">t<tspan dy="4" font-size="10">2</tspan><tspan dy="-4" font-weight="400"> (+0.4 Δ<tspan dy="4" font-size="10">t</tspan><tspan dy="-4">)</tspan></tspan></text>
<text x="440" y="135" font-size="11" fill="#4b5563">d<tspan dy="3" font-size="9">xy</tspan><tspan dy="-3">, d</tspan><tspan dy="3" font-size="9">yz</tspan><tspan dy="-3">, d</tspan><tspan dy="3" font-size="9">zx</tspan></text>
<text x="452" y="214" font-weight="700">e<tspan dy="4" font-size="10"> </tspan><tspan dy="-4" font-weight="400">(−0.6 Δ<tspan dy="4" font-size="10">t</tspan><tspan dy="-4">)</tspan></tspan></text>
<text x="452" y="231" font-size="11" fill="#4b5563">d<tspan dy="3" font-size="9">x²−y²</tspan><tspan dy="-3">, d</tspan><tspan dy="3" font-size="9">z²</tspan></text>
<line x1="560" y1="152" x2="560" y2="186" stroke="#b45309" stroke-width="2" marker-start="url(#ah-cf)" marker-end="url(#ah-cf)"/>
<text x="568" y="174" font-weight="700" fill="#b45309">Δ<tspan dy="4" font-size="10">t</tspan></text>
<rect x="60" y="276" width="480" height="40" rx="8" fill="#fef3c7" stroke="#f59e0b"/>
<text x="300" y="301" text-anchor="middle">Δ<tspan dy="4" font-size="10">t</tspan><tspan dy="-4"> = (4/9) Δ</tspan><tspan dy="4" font-size="10">o</tspan><tspan dy="-4"> — too small to force pairing, so tetrahedral complexes are high-spin</tspan></text>
</g></svg>
"""),
("vbt-cobalt", "Valence bond picture: NH₃ pairs the 3d electrons of Co³⁺ (d²sp³, inner orbital, diamagnetic); F⁻ does not (sp³d², outer orbital, four unpaired electrons).", """
<svg viewBox="0 0 600 330" role="img" aria-labelledby="t-vb" xmlns="http://www.w3.org/2000/svg">
<title id="t-vb">Valence bond orbital diagrams of Co3+, hexaamminecobalt(III) and hexafluoridocobaltate(III)</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="215" y="28" text-anchor="middle" font-weight="700" fill="#4b5563">3d</text>
<text x="305" y="28" text-anchor="middle" font-weight="700" fill="#4b5563">4s</text>
<text x="369" y="28" text-anchor="middle" font-weight="700" fill="#4b5563">4p</text>
<text x="485" y="28" text-anchor="middle" font-weight="700" fill="#4b5563">4d</text>
<text x="12" y="57" font-weight="700">Co³⁺ (3d⁶)</text>
<text x="12" y="73" font-size="11" fill="#4b5563">free ion</text>
<rect x="150" y="40" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><path d="M159 61 L159 46 M155.5 50 L159 45 L162.5 50" stroke="#1d4ed8" stroke-width="1.8" fill="none"/><path d="M167 45 L167 60 M163.5 56 L167 61 L170.5 56" stroke="#1d4ed8" stroke-width="1.8" fill="none"/><rect x="176" y="40" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><path d="M189 61 L189 46 M185.5 50 L189 45 L192.5 50" stroke="#1d4ed8" stroke-width="1.8" fill="none"/><rect x="202" y="40" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><path d="M215 61 L215 46 M211.5 50 L215 45 L218.5 50" stroke="#1d4ed8" stroke-width="1.8" fill="none"/><rect x="228" y="40" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><path d="M241 61 L241 46 M237.5 50 L241 45 L244.5 50" stroke="#1d4ed8" stroke-width="1.8" fill="none"/><rect x="254" y="40" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><path d="M267 61 L267 46 M263.5 50 L267 45 L270.5 50" stroke="#1d4ed8" stroke-width="1.8" fill="none"/><rect x="292" y="40" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><rect x="330" y="40" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><rect x="356" y="40" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><rect x="382" y="40" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><rect x="420" y="40" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><rect x="446" y="40" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><rect x="472" y="40" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><rect x="498" y="40" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><rect x="524" y="40" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/>
<text x="12" y="137" font-weight="700">[Co(NH₃)₆]³⁺</text>
<text x="12" y="153" font-size="11" fill="#4b5563">NH₃ pairs the</text>
<text x="12" y="167" font-size="11" fill="#4b5563">3d electrons</text>
<rect x="150" y="120" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><path d="M159 141 L159 126 M155.5 130 L159 125 L162.5 130" stroke="#1d4ed8" stroke-width="1.8" fill="none"/><path d="M167 125 L167 140 M163.5 136 L167 141 L170.5 136" stroke="#1d4ed8" stroke-width="1.8" fill="none"/><rect x="176" y="120" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><path d="M185 141 L185 126 M181.5 130 L185 125 L188.5 130" stroke="#1d4ed8" stroke-width="1.8" fill="none"/><path d="M193 125 L193 140 M189.5 136 L193 141 L196.5 136" stroke="#1d4ed8" stroke-width="1.8" fill="none"/><rect x="202" y="120" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><path d="M211 141 L211 126 M207.5 130 L211 125 L214.5 130" stroke="#1d4ed8" stroke-width="1.8" fill="none"/><path d="M219 125 L219 140 M215.5 136 L219 141 L222.5 136" stroke="#1d4ed8" stroke-width="1.8" fill="none"/><rect x="228" y="120" width="26" height="26" fill="#fde7c7" stroke="#3a4a63" stroke-width="1.5"/><text x="241" y="138" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">××</text><rect x="254" y="120" width="26" height="26" fill="#fde7c7" stroke="#3a4a63" stroke-width="1.5"/><text x="267" y="138" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">××</text><rect x="292" y="120" width="26" height="26" fill="#fde7c7" stroke="#3a4a63" stroke-width="1.5"/><text x="305" y="138" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">××</text><rect x="330" y="120" width="26" height="26" fill="#fde7c7" stroke="#3a4a63" stroke-width="1.5"/><text x="343" y="138" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">××</text><rect x="356" y="120" width="26" height="26" fill="#fde7c7" stroke="#3a4a63" stroke-width="1.5"/><text x="369" y="138" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">××</text><rect x="382" y="120" width="26" height="26" fill="#fde7c7" stroke="#3a4a63" stroke-width="1.5"/><text x="395" y="138" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">××</text><rect x="420" y="120" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><rect x="446" y="120" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><rect x="472" y="120" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><rect x="498" y="120" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><rect x="524" y="120" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/>
<path d="M202 150 L202 157 L408 157 L408 150" fill="none" stroke="#b45309" stroke-width="1.5"/><text x="305.0" y="173" text-anchor="middle" font-size="12" fill="#92400e">d²sp³ · inner orbital · octahedral · diamagnetic</text>
<text x="12" y="227" font-weight="700">[CoF₆]³⁻</text>
<text x="12" y="243" font-size="11" fill="#4b5563">F⁻ does not</text>
<text x="12" y="257" font-size="11" fill="#4b5563">pair electrons</text>
<rect x="150" y="210" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><path d="M159 231 L159 216 M155.5 220 L159 215 L162.5 220" stroke="#1d4ed8" stroke-width="1.8" fill="none"/><path d="M167 215 L167 230 M163.5 226 L167 231 L170.5 226" stroke="#1d4ed8" stroke-width="1.8" fill="none"/><rect x="176" y="210" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><path d="M189 231 L189 216 M185.5 220 L189 215 L192.5 220" stroke="#1d4ed8" stroke-width="1.8" fill="none"/><rect x="202" y="210" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><path d="M215 231 L215 216 M211.5 220 L215 215 L218.5 220" stroke="#1d4ed8" stroke-width="1.8" fill="none"/><rect x="228" y="210" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><path d="M241 231 L241 216 M237.5 220 L241 215 L244.5 220" stroke="#1d4ed8" stroke-width="1.8" fill="none"/><rect x="254" y="210" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><path d="M267 231 L267 216 M263.5 220 L267 215 L270.5 220" stroke="#1d4ed8" stroke-width="1.8" fill="none"/><rect x="292" y="210" width="26" height="26" fill="#fde7c7" stroke="#3a4a63" stroke-width="1.5"/><text x="305" y="228" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">××</text><rect x="330" y="210" width="26" height="26" fill="#fde7c7" stroke="#3a4a63" stroke-width="1.5"/><text x="343" y="228" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">××</text><rect x="356" y="210" width="26" height="26" fill="#fde7c7" stroke="#3a4a63" stroke-width="1.5"/><text x="369" y="228" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">××</text><rect x="382" y="210" width="26" height="26" fill="#fde7c7" stroke="#3a4a63" stroke-width="1.5"/><text x="395" y="228" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">××</text><rect x="420" y="210" width="26" height="26" fill="#fde7c7" stroke="#3a4a63" stroke-width="1.5"/><text x="433" y="228" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">××</text><rect x="446" y="210" width="26" height="26" fill="#fde7c7" stroke="#3a4a63" stroke-width="1.5"/><text x="459" y="228" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">××</text><rect x="472" y="210" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><rect x="498" y="210" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><rect x="524" y="210" width="26" height="26" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/>
<path d="M292 240 L292 247 L472 247 L472 240" fill="none" stroke="#b45309" stroke-width="1.5"/><text x="382.0" y="263" text-anchor="middle" font-size="12" fill="#92400e">sp³d² · outer orbital · octahedral</text>
<text x="382" y="282" text-anchor="middle" font-size="12" fill="#92400e">4 unpaired e⁻ · paramagnetic</text>
<rect x="150" y="300" width="18" height="18" fill="#fde7c7" stroke="#3a4a63"/><text x="174" y="314" font-size="11">×× = electron pair donated by a ligand</text>
<path d="M405 316 L405 303 M402 306 L405 302 L408 306" stroke="#1d4ed8" stroke-width="1.8" fill="none"/><text x="414" y="314" font-size="11">= metal electron</text>
</g></svg>
"""),
("geometrical-isomers", "Geometrical isomers: cis and trans forms of square planar [Pt(NH₃)₂Cl₂] and octahedral [Co(NH₃)₄Cl₂]⁺.", """
<svg viewBox="0 0 580 396" role="img" aria-labelledby="t-gi" xmlns="http://www.w3.org/2000/svg">
<title id="t-gi">Cis and trans isomers of diamminedichloridoplatinum(II) and tetraamminedichloridocobalt(III) ion</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<path d="M150 40 L202 90 L150 140 L98 90Z" fill="#f1f5f9" stroke="#cbd5e1" stroke-dasharray="4 3"/><line x1="150" y1="90" x2="150" y2="40" stroke="#3a4a63" stroke-width="2"/><line x1="150" y1="90" x2="150" y2="140" stroke="#3a4a63" stroke-width="2"/><line x1="150" y1="90" x2="98" y2="90" stroke="#3a4a63" stroke-width="2"/><line x1="150" y1="90" x2="202" y2="90" stroke="#3a4a63" stroke-width="2"/><circle cx="150" cy="90" r="15" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><text x="150" y="95" text-anchor="middle" font-weight="700" font-size="12">Pt</text><text x="150" y="31" text-anchor="middle" fill="#b91c1c" font-weight="600">Cl</text><text x="92" y="95" text-anchor="end" fill="#b91c1c" font-weight="600">Cl</text><text x="208" y="95" text-anchor="start" fill="#1f2937" font-weight="600">NH₃</text><text x="150" y="159" text-anchor="middle" fill="#1f2937" font-weight="600">NH₃</text>
<path d="M430 40 L482 90 L430 140 L378 90Z" fill="#f1f5f9" stroke="#cbd5e1" stroke-dasharray="4 3"/><line x1="430" y1="90" x2="430" y2="40" stroke="#3a4a63" stroke-width="2"/><line x1="430" y1="90" x2="430" y2="140" stroke="#3a4a63" stroke-width="2"/><line x1="430" y1="90" x2="378" y2="90" stroke="#3a4a63" stroke-width="2"/><line x1="430" y1="90" x2="482" y2="90" stroke="#3a4a63" stroke-width="2"/><circle cx="430" cy="90" r="15" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><text x="430" y="95" text-anchor="middle" font-weight="700" font-size="12">Pt</text><text x="430" y="31" text-anchor="middle" fill="#b91c1c" font-weight="600">Cl</text><text x="430" y="159" text-anchor="middle" fill="#b91c1c" font-weight="600">Cl</text><text x="372" y="95" text-anchor="end" fill="#1f2937" font-weight="600">NH₃</text><text x="488" y="95" text-anchor="start" fill="#1f2937" font-weight="600">NH₃</text>
<text x="150" y="176" text-anchor="middle" font-weight="700">cis-[Pt(NH₃)₂Cl₂]</text>
<text x="430" y="176" text-anchor="middle" font-weight="700">trans-[Pt(NH₃)₂Cl₂]</text>
<line x1="20" y1="192" x2="560" y2="192" stroke="#e5e7eb"/>
<path d="M88 284 L126 310 L212 284 L174 258Z" fill="#eef2ff" fill-opacity=".6" stroke="#a5b4fc" stroke-dasharray="4 3"/><line x1="150" y1="284" x2="174" y2="258" stroke="#3a4a63" stroke-width="2" stroke-dasharray="4 3"/><line x1="150" y1="284" x2="150" y2="220" stroke="#3a4a63" stroke-width="2"/><line x1="150" y1="284" x2="88" y2="284" stroke="#3a4a63" stroke-width="2"/><line x1="150" y1="284" x2="212" y2="284" stroke="#3a4a63" stroke-width="2"/><line x1="150" y1="284" x2="150" y2="348" stroke="#3a4a63" stroke-width="2"/><line x1="150" y1="284" x2="126" y2="310" stroke="#3a4a63" stroke-width="2"/><circle cx="150" cy="284" r="15" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><text x="150" y="289" text-anchor="middle" font-weight="700" font-size="12">Co</text><text x="150" y="210" text-anchor="middle" fill="#b91c1c" font-weight="600">Cl</text><text x="218" y="289" text-anchor="start" fill="#b91c1c" font-weight="600">Cl</text><text x="150" y="368" text-anchor="middle" fill="#1f2937" font-weight="600">NH₃</text><text x="82" y="289" text-anchor="end" fill="#1f2937" font-weight="600">NH₃</text><text x="120" y="326" text-anchor="end" fill="#1f2937" font-weight="600">NH₃</text><text x="180" y="252" text-anchor="start" fill="#1f2937" font-weight="600">NH₃</text>
<path d="M368 284 L406 310 L492 284 L454 258Z" fill="#eef2ff" fill-opacity=".6" stroke="#a5b4fc" stroke-dasharray="4 3"/><line x1="430" y1="284" x2="454" y2="258" stroke="#3a4a63" stroke-width="2" stroke-dasharray="4 3"/><line x1="430" y1="284" x2="430" y2="220" stroke="#3a4a63" stroke-width="2"/><line x1="430" y1="284" x2="368" y2="284" stroke="#3a4a63" stroke-width="2"/><line x1="430" y1="284" x2="492" y2="284" stroke="#3a4a63" stroke-width="2"/><line x1="430" y1="284" x2="430" y2="348" stroke="#3a4a63" stroke-width="2"/><line x1="430" y1="284" x2="406" y2="310" stroke="#3a4a63" stroke-width="2"/><circle cx="430" cy="284" r="15" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><text x="430" y="289" text-anchor="middle" font-weight="700" font-size="12">Co</text><text x="430" y="210" text-anchor="middle" fill="#b91c1c" font-weight="600">Cl</text><text x="430" y="368" text-anchor="middle" fill="#b91c1c" font-weight="600">Cl</text><text x="498" y="289" text-anchor="start" fill="#1f2937" font-weight="600">NH₃</text><text x="362" y="289" text-anchor="end" fill="#1f2937" font-weight="600">NH₃</text><text x="400" y="326" text-anchor="end" fill="#1f2937" font-weight="600">NH₃</text><text x="460" y="252" text-anchor="start" fill="#1f2937" font-weight="600">NH₃</text>
<text x="150" y="388" text-anchor="middle" font-weight="700">cis-[Co(NH₃)₄Cl₂]⁺ (violet)</text>
<text x="430" y="388" text-anchor="middle" font-weight="700">trans-[Co(NH₃)₄Cl₂]⁺ (green)</text>
</g></svg>
"""),
("fac-mer", "fac and mer isomers of [Co(NH₃)₃(NO₂)₃]: the three NO₂ groups lie on one face or along a meridian of the octahedron.", """
<svg viewBox="0 0 580 250" role="img" aria-labelledby="t-fm" xmlns="http://www.w3.org/2000/svg">
<title id="t-fm">Facial and meridional isomers of triamminetrinitrito-N-cobalt(III)</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<path d="M150 36 L212 100 L174 74Z" fill="#fecaca" fill-opacity=".55" stroke="#ef4444" stroke-width="1.5"/><path d="M88 100 L126 126 L212 100 L174 74Z" fill="#eef2ff" fill-opacity=".6" stroke="#a5b4fc" stroke-dasharray="4 3"/><line x1="150" y1="100" x2="174" y2="74" stroke="#3a4a63" stroke-width="2" stroke-dasharray="4 3"/><line x1="150" y1="100" x2="150" y2="36" stroke="#3a4a63" stroke-width="2"/><line x1="150" y1="100" x2="88" y2="100" stroke="#3a4a63" stroke-width="2"/><line x1="150" y1="100" x2="212" y2="100" stroke="#3a4a63" stroke-width="2"/><line x1="150" y1="100" x2="150" y2="164" stroke="#3a4a63" stroke-width="2"/><line x1="150" y1="100" x2="126" y2="126" stroke="#3a4a63" stroke-width="2"/><circle cx="150" cy="100" r="15" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><text x="150" y="105" text-anchor="middle" font-weight="700" font-size="12">Co</text><text x="150" y="26" text-anchor="middle" fill="#b91c1c" font-weight="600">NO₂</text><text x="218" y="105" text-anchor="start" fill="#b91c1c" font-weight="600">NO₂</text><text x="180" y="68" text-anchor="start" fill="#b91c1c" font-weight="600">NO₂</text><text x="150" y="184" text-anchor="middle" fill="#1f2937" font-weight="600">NH₃</text><text x="82" y="105" text-anchor="end" fill="#1f2937" font-weight="600">NH₃</text><text x="120" y="142" text-anchor="end" fill="#1f2937" font-weight="600">NH₃</text>
<path d="M430 36 L492 100 L430 164" fill="none" stroke="#ef4444" stroke-width="5" stroke-opacity=".35" stroke-linejoin="round"/><path d="M368 100 L406 126 L492 100 L454 74Z" fill="#eef2ff" fill-opacity=".6" stroke="#a5b4fc" stroke-dasharray="4 3"/><line x1="430" y1="100" x2="454" y2="74" stroke="#3a4a63" stroke-width="2" stroke-dasharray="4 3"/><line x1="430" y1="100" x2="430" y2="36" stroke="#3a4a63" stroke-width="2"/><line x1="430" y1="100" x2="368" y2="100" stroke="#3a4a63" stroke-width="2"/><line x1="430" y1="100" x2="492" y2="100" stroke="#3a4a63" stroke-width="2"/><line x1="430" y1="100" x2="430" y2="164" stroke="#3a4a63" stroke-width="2"/><line x1="430" y1="100" x2="406" y2="126" stroke="#3a4a63" stroke-width="2"/><circle cx="430" cy="100" r="15" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><text x="430" y="105" text-anchor="middle" font-weight="700" font-size="12">Co</text><text x="430" y="26" text-anchor="middle" fill="#b91c1c" font-weight="600">NO₂</text><text x="498" y="105" text-anchor="start" fill="#b91c1c" font-weight="600">NO₂</text><text x="430" y="184" text-anchor="middle" fill="#b91c1c" font-weight="600">NO₂</text><text x="362" y="105" text-anchor="end" fill="#1f2937" font-weight="600">NH₃</text><text x="400" y="142" text-anchor="end" fill="#1f2937" font-weight="600">NH₃</text><text x="460" y="68" text-anchor="start" fill="#1f2937" font-weight="600">NH₃</text>
<text x="150" y="214" text-anchor="middle" font-weight="700">fac isomer</text>
<text x="150" y="232" text-anchor="middle" font-size="12" fill="#4b5563">three NO₂ on one face</text>
<text x="430" y="214" text-anchor="middle" font-weight="700">mer isomer</text>
<text x="430" y="232" text-anchor="middle" font-size="12" fill="#4b5563">three NO₂ on a meridian</text>
</g></svg>
"""),
("optical-isomers", "Optical isomers of [Co(en)₃]³⁺: non-superimposable mirror images. cis-[PtCl₂(en)₂]²⁺ is chiral in the same way; its trans isomer is not.", """
<svg viewBox="0 0 580 270" role="img" aria-labelledby="t-op" xmlns="http://www.w3.org/2000/svg">
<title id="t-op">Optical isomers (d and l) of tris(ethane-1,2-diamine)cobalt(III) ion</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<path d="M88 118 L126 144 L212 118 L174 92Z" fill="#eef2ff" fill-opacity=".6" stroke="#a5b4fc" stroke-dasharray="4 3"/><line x1="150" y1="118" x2="174" y2="92" stroke="#3a4a63" stroke-width="2" stroke-dasharray="4 3"/><line x1="150" y1="118" x2="150" y2="54" stroke="#3a4a63" stroke-width="2"/><line x1="150" y1="118" x2="88" y2="118" stroke="#3a4a63" stroke-width="2"/><line x1="150" y1="118" x2="212" y2="118" stroke="#3a4a63" stroke-width="2"/><line x1="150" y1="118" x2="150" y2="182" stroke="#3a4a63" stroke-width="2"/><line x1="150" y1="118" x2="126" y2="144" stroke="#3a4a63" stroke-width="2"/><circle cx="150" cy="118" r="15" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><text x="150" y="123" text-anchor="middle" font-weight="700" font-size="12">Co</text><path d="M150.0 54.0 Q95.3 61.6 88.0 118.0" fill="none" stroke="#7c3aed" stroke-width="4" stroke-linecap="round"/><text x="95.3" y="65.6" text-anchor="middle" font-size="12" font-weight="700" fill="#6d28d9">en</text><path d="M174.0 92.0 Q225.5 95.2 212.0 118.0" fill="none" stroke="#7c3aed" stroke-width="4" stroke-linecap="round"/><text x="225.5" y="99.2" text-anchor="middle" font-size="12" font-weight="700" fill="#6d28d9">en</text><path d="M150.0 182.0 Q129.2 195.9 126.0 144.0" fill="none" stroke="#7c3aed" stroke-width="4" stroke-linecap="round"/><text x="129.2" y="199.9" text-anchor="middle" font-size="12" font-weight="700" fill="#6d28d9">en</text><circle cx="150" cy="54" r="4.5" fill="#2563eb"/><circle cx="150" cy="182" r="4.5" fill="#2563eb"/><circle cx="88" cy="118" r="4.5" fill="#2563eb"/><circle cx="212" cy="118" r="4.5" fill="#2563eb"/><circle cx="126" cy="144" r="4.5" fill="#2563eb"/><circle cx="174" cy="92" r="4.5" fill="#2563eb"/>
<text x="150" y="236" text-anchor="middle" font-weight="700">d-[Co(en)₃]³⁺</text>
<path d="M492 118 L454 144 L368 118 L406 92Z" fill="#eef2ff" fill-opacity=".6" stroke="#a5b4fc" stroke-dasharray="4 3"/><line x1="430" y1="118" x2="406" y2="92" stroke="#3a4a63" stroke-width="2" stroke-dasharray="4 3"/><line x1="430" y1="118" x2="430" y2="54" stroke="#3a4a63" stroke-width="2"/><line x1="430" y1="118" x2="492" y2="118" stroke="#3a4a63" stroke-width="2"/><line x1="430" y1="118" x2="368" y2="118" stroke="#3a4a63" stroke-width="2"/><line x1="430" y1="118" x2="430" y2="182" stroke="#3a4a63" stroke-width="2"/><line x1="430" y1="118" x2="454" y2="144" stroke="#3a4a63" stroke-width="2"/><circle cx="430" cy="118" r="15" fill="#fff" stroke="#3a4a63" stroke-width="1.5"/><text x="430" y="123" text-anchor="middle" font-weight="700" font-size="12">Co</text><path d="M430.0 54.0 Q484.7 61.6 492.0 118.0" fill="none" stroke="#7c3aed" stroke-width="4" stroke-linecap="round"/><text x="484.7" y="65.6" text-anchor="middle" font-size="12" font-weight="700" fill="#6d28d9">en</text><path d="M406.0 92.0 Q354.5 95.2 368.0 118.0" fill="none" stroke="#7c3aed" stroke-width="4" stroke-linecap="round"/><text x="354.5" y="99.2" text-anchor="middle" font-size="12" font-weight="700" fill="#6d28d9">en</text><path d="M430.0 182.0 Q450.8 195.9 454.0 144.0" fill="none" stroke="#7c3aed" stroke-width="4" stroke-linecap="round"/><text x="450.8" y="199.9" text-anchor="middle" font-size="12" font-weight="700" fill="#6d28d9">en</text><circle cx="430" cy="54" r="4.5" fill="#2563eb"/><circle cx="430" cy="182" r="4.5" fill="#2563eb"/><circle cx="492" cy="118" r="4.5" fill="#2563eb"/><circle cx="368" cy="118" r="4.5" fill="#2563eb"/><circle cx="454" cy="144" r="4.5" fill="#2563eb"/><circle cx="406" cy="92" r="4.5" fill="#2563eb"/>
<text x="430" y="236" text-anchor="middle" font-weight="700">l-[Co(en)₃]³⁺</text>
<line x1="290" y1="24" x2="290" y2="218" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 5"/>
<text x="290" y="16" text-anchor="middle" font-size="12" fill="#475569">mirror</text>
<circle cx="190" cy="258" r="4.5" fill="#2563eb"/><text x="200" y="262" font-size="11">= N donor atom; each arc is one en (H₂N–CH₂–CH₂–NH₂)</text>
</g></svg>
"""),
],
"formulas": [
("Oxidation number of central atom", "x + Σ(charges of ligands) = charge on the entity", "[Fe(CN)₆]⁴⁻: x − 6 = −4 → Fe = +2"),
("Coordination number", "number of donor atoms bonded to the metal", "[Co(en)₃]³⁺: 3 × 2 = 6"),
("Spin-only magnetic moment", "μ = √[n(n + 2)] BM", "n = 1, 2, 3, 4, 5 → 1.73, 2.83, 3.87, 4.90, 5.92 BM"),
("Hybridisation → shape", "sp³ tetrahedral · dsp² square planar · d²sp³ / sp³d² octahedral", "[NiCl₄]²⁻ sp³ · [Ni(CN)₄]²⁻ dsp² · [Co(NH₃)₆]³⁺ d²sp³ · [CoF₆]³⁻ sp³d²"),
("Octahedral splitting", "eg at +0.6 Δₒ, t₂g at −0.4 Δₒ", "d¹: t₂g¹ → CFSE = −0.4 Δₒ"),
("Tetrahedral splitting", "Δₜ = (4/9) Δₒ; e at −0.6 Δₜ, t₂ at +0.4 Δₜ", "always high-spin in practice"),
("High spin or low spin", "Δₒ &lt; P → high spin; Δₒ &gt; P → low spin", "d⁴: t₂g³eg¹ (weak field) or t₂g⁴eg⁰ (strong field)"),
("CFSE (octahedral)", "(−0.4 × n(t₂g) + 0.6 × n(eg)) Δₒ", "d⁶ low spin t₂g⁶: −2.4 Δₒ"),
("Energy of light absorbed", "Δₒ = Nₐ·h·c / λ", "[Ti(H₂O)₆]³⁺, λ = 498 nm → 240 kJ mol⁻¹"),
("Spectrochemical series (ends)", "I⁻ &lt; Br⁻ &lt; … &lt; H₂O &lt; … &lt; NH₃ &lt; en &lt; CN⁻ &lt; CO", "weak field → high spin; strong field → low spin"),
("Isomer counts", "[MA₂B₂] sq. planar: 2 · [MA₄B₂] oct.: 2 · [MA₃B₃]: 2 (fac, mer)", "[M(AA)₃]: a pair of enantiomers (d, l)"),
],
"worked": [
("Write the IUPAC names: (a) [Co(NH₃)₅Cl]Cl₂ (b) K₃[Fe(C₂O₄)₃] (c) [Pt(NH₃)₂Cl(NO₂)] (d) [Co(en)₃]Cl₃ (2 marks)", """
<ol>
<li>(a) Ligands alphabetically: ammine before chlorido; Co: x − 1 = +2 → +3. <b>Pentaamminechloridocobalt(III) chloride</b>.</li>
<li>(b) Anionic complex, so -ate with the Latin root; Fe: x − 6 = −3 → +3. <b>Potassium trioxalatoferrate(III)</b>.</li>
<li>(c) Neutral complex; Pt: x − 1 − 1 = 0 → +2; NO₂ bound through N. <b>Diamminechloridonitrito-N-platinum(II)</b>.</li>
<li>(d) en already has a number in its name, so use tris; Co = +3. <b>Tris(ethane-1,2-diamine)cobalt(III) chloride</b>.</li>
</ol>
"""),
("Write the formulas: (a) tetraamminediaquacobalt(III) chloride (b) potassium tetracyanidonickelate(II) (c) hexaamminecobalt(III) sulphate (d) diamminesilver(I) dicyanidoargentate(I) (2 marks)", """
<ol>
<li>(a) Charge on entity = +3 + 0 = +3, so three Cl⁻: <b>[Co(NH₃)₄(H₂O)₂]Cl₃</b>.</li>
<li>(b) +2 − 4 = −2, so two K⁺: <b>K₂[Ni(CN)₄]</b>.</li>
<li>(c) Cation +3, sulphate −2; LCM 6 → two cations, three anions: <b>[Co(NH₃)₆]₂(SO₄)₃</b>.</li>
<li>(d) Cation +1, anion −1: <b>[Ag(NH₃)₂][Ag(CN)₂]</b>.</li>
</ol>
"""),
("One mole each of CoCl₃·6NH₃, CoCl₃·5NH₃ and CoCl₃·4NH₃ gives 3, 2 and 1 mole of AgCl respectively with excess AgNO₃. Write their structural formulas and the number of ions each gives in solution. (2 marks)", """
<p>Only chloride ions outside the coordination sphere are precipitated; the coordination number of Co³⁺ stays 6.</p>
<ol>
<li>CoCl₃·6NH₃ → <b>[Co(NH₃)₆]Cl₃</b> → [Co(NH₃)₆]³⁺ + 3Cl⁻: <b>4 ions</b>.</li>
<li>CoCl₃·5NH₃ → <b>[CoCl(NH₃)₅]Cl₂</b> → [CoCl(NH₃)₅]²⁺ + 2Cl⁻: <b>3 ions</b>.</li>
<li>CoCl₃·4NH₃ → <b>[CoCl₂(NH₃)₄]Cl</b> → [CoCl₂(NH₃)₄]⁺ + Cl⁻: <b>2 ions</b>.</li>
</ol>
"""),
("Using valence bond theory, compare [Co(NH₃)₆]³⁺ and [CoF₆]³⁻ for hybridisation, shape, magnetic behaviour and type of complex. Calculate the spin-only magnetic moment of [CoF₆]³⁻. (Co, Z = 27) (3 marks)", """
<ol>
<li>Co = [Ar]3d⁷4s²; Co³⁺ = [Ar]3d⁶ with four unpaired electrons in the free ion.</li>
<li><b>[Co(NH₃)₆]³⁺</b>: NH₃ is a strong field ligand here and pairs the six 3d electrons into three orbitals. Two empty 3d + one 4s + three 4p → <b>d²sp³</b>, <b>octahedral</b>, <b>inner orbital (low-spin)</b>, no unpaired electrons → <b>diamagnetic</b>.</li>
<li><b>[CoF₆]³⁻</b>: F⁻ is a weak field ligand; no pairing. One 4s + three 4p + two 4d → <b>sp³d²</b>, <b>octahedral</b>, <b>outer orbital (high-spin)</b>, four unpaired electrons → <b>paramagnetic</b>.</li>
<li>μ = √[n(n + 2)] = √(4 × 6) = √24.</li>
</ol>
<p class="ans">μ([CoF₆]³⁻) = <b>4.90 BM</b>; μ([Co(NH₃)₆]³⁺) = 0.</p>
"""),
("[Fe(H₂O)₆]³⁺ is strongly paramagnetic whereas [Fe(CN)₆]³⁻ is weakly paramagnetic. Explain with crystal field theory and calculate the spin-only magnetic moment of each. (Fe, Z = 26) (3 marks)", """
<ol>
<li>Fe³⁺ = [Ar]3d⁵. Both complexes are octahedral.</li>
<li>CN⁻ is a strong field ligand: Δₒ &gt; P, so electrons pair in t₂g → <b>t₂g⁵eg⁰</b>, one unpaired electron (low spin).</li>
<li>H₂O is a weak field ligand: Δₒ &lt; P, so electrons spread over all five orbitals → <b>t₂g³eg²</b>, five unpaired electrons (high spin).</li>
<li>μ(CN⁻ complex) = √(1 × 3) = 1.73 BM; μ(H₂O complex) = √(5 × 7) = √35 = 5.92 BM.</li>
</ol>
<p class="ans">[Fe(CN)₆]³⁻: <b>1.73 BM</b> (weakly paramagnetic); [Fe(H₂O)₆]³⁺: <b>5.92 BM</b> (strongly paramagnetic). The difference comes from the position of the ligands in the spectrochemical series.</p>
"""),
("(a) Draw the geometrical isomers of [Co(NH₃)₄Cl₂]⁺. (b) Which isomer of [CoCl₂(en)₂]⁺ is optically active, and why? (c) Write the ionisation isomer of [Co(NH₃)₅(SO₄)]Br and give a test to tell them apart. (d) Why do tetrahedral complexes not show geometrical isomerism? (5 marks)", """
<ol>
<li>(a) <b>cis</b>: the two Cl on adjacent corners of the octahedron (90° apart, violet); <b>trans</b>: the two Cl on opposite corners (180°, green) — draw as in the geometrical isomers figure. (2)</li>
<li>(b) The <b>cis</b> isomer: it has no plane of symmetry, so it and its mirror image cannot be superimposed (a d and an l form). The trans isomer has a mirror plane and is optically inactive. (1)</li>
<li>(c) <b>[Co(NH₃)₅Br]SO₄</b>. With BaCl₂ solution, [Co(NH₃)₅Br]SO₄ gives a white precipitate of BaSO₄ (free SO₄²⁻); with AgNO₃, [Co(NH₃)₅(SO₄)]Br gives a pale yellow precipitate of AgBr (free Br⁻). (1)</li>
<li>(d) In a tetrahedron every position is adjacent to every other, so the relative positions of the ligands are the same in any arrangement — there is no cis or trans. (1)</li>
</ol>
"""),
("[Ti(H₂O)₆]³⁺ absorbs light of maximum wavelength 498 nm. Calculate the crystal field splitting energy Δₒ in kJ mol⁻¹ and explain why the solution is violet. (h = 6.626 × 10⁻³⁴ J s, c = 3.0 × 10⁸ m s⁻¹, Nₐ = 6.022 × 10²³ mol⁻¹) (3 marks)", """
<ol>
<li>Energy per photon E = hc/λ = (6.626 × 10⁻³⁴ × 3.0 × 10⁸) / (498 × 10⁻⁹) = 3.99 × 10⁻¹⁹ J.</li>
<li>Per mole: Δₒ = 3.99 × 10⁻¹⁹ × 6.022 × 10²³ = 2.40 × 10⁵ J mol⁻¹ = <b>240 kJ mol⁻¹</b>.</li>
<li>Ti³⁺ is 3d¹ (t₂g¹). The electron absorbs blue-green light (498 nm) and is promoted to eg (d–d transition).</li>
</ol>
<p class="ans">Δₒ ≈ <b>240 kJ mol⁻¹</b>. The transmitted light lacks blue-green, so the solution shows the complementary colour, <b>violet</b>.</p>
"""),
("[NiCl₄]²⁻ is paramagnetic while [Ni(CN)₄]²⁻ is diamagnetic, though both are four-coordinate. Explain, giving the shape of each. (Ni, Z = 28) (2 marks)", """
<ol>
<li>Ni²⁺ = [Ar]3d⁸, with two unpaired electrons.</li>
<li>In [NiCl₄]²⁻, Cl⁻ is a weak field ligand and cannot pair them; 4s + three 4p → <b>sp³</b>, <b>tetrahedral</b>, two unpaired electrons → <b>paramagnetic</b> (μ = 2.83 BM).</li>
<li>In [Ni(CN)₄]²⁻, strong field CN⁻ pairs the two electrons, freeing one 3d orbital; 3d + 4s + two 4p → <b>dsp²</b>, <b>square planar</b>, no unpaired electron → <b>diamagnetic</b>.</li>
</ol>
"""),
],
"mistakes": [
("Old ligand names", "chloro, cyano, hydroxo in a name.", "Use current IUPAC names as in NCERT: chlorido, cyanido, hydroxido."),
("Ammine vs amine", "“tetraamine” for four NH₃ ligands.", "NH₃ is <b>ammine</b> (double m): tetraammine. ‘Amine’ is an organic compound."),
("Forgetting -ate", "Potassium hexacyanidoiron(II) for K₄[Fe(CN)₆].", "Anionic complex → potassium hexacyanido<b>ferrate</b>(II)."),
("Alphabetising with prefixes", "Dichloridotetraamminecobalt(III) chloride.", "Ignore di/tetra when ordering: tetraamminedichloridocobalt(III) chloride (a before c)."),
("Coordination number = number of ligands", "CN of [Co(en)₃]³⁺ is 3.", "Count donor atoms: en is didentate, so CN = 6."),
("Geometrical isomers for tetrahedral complexes", "Drawing cis and trans forms of [Zn(NH₃)₂Cl₂].", "Tetrahedral complexes show no geometrical isomerism; square planar ones do."),
("VBT explains colour", "Colour is due to dsp² / sp³d² hybridisation.", "Colour comes from d–d transitions across Δₒ (CFT); VBT cannot explain it."),
],
"revision": [
"Double salts ionise completely in water; complexes keep the [ ] entity intact (K₄[Fe(CN)₆] gives no Fe²⁺ test).",
"Werner: primary valence = oxidation state (ionisable); secondary valence = coordination number (non-ionisable, directional).",
"CoCl₃·6NH₃, ·5NH₃, ·4NH₃ give 3, 2, 1 mol AgCl → [Co(NH₃)₆]Cl₃, [CoCl(NH₃)₅]Cl₂, [CoCl₂(NH₃)₄]Cl.",
"Ligand types: unidentate (NH₃), didentate (en, C₂O₄²⁻), hexadentate (EDTA⁴⁻); ambidentate: NO₂⁻, SCN⁻.",
"Coordination number = donor atoms, not ligands; chelates are more stable.",
"Naming: cation first; ligands alphabetically, then metal(ox. state); anionic complex → -ate (ferrate, cuprate, argentate, aurate).",
"Structural isomers: linkage, coordination, ionisation, solvate (hydrate).",
"Geometrical: cis/trans in [MX₂L₂] square planar and [MX₂L₄] octahedral; fac/mer in [MA₃B₃]; none in tetrahedral.",
"Optical: [Co(en)₃]³⁺ and cis-[PtCl₂(en)₂]²⁺ are optically active; trans-[PtCl₂(en)₂]²⁺ is not.",
"VBT: [Co(NH₃)₆]³⁺ d²sp³ diamagnetic; [CoF₆]³⁻ sp³d² 4 unpaired; [NiCl₄]²⁻ sp³ tetrahedral; [Ni(CN)₄]²⁻ dsp² square planar.",
"μ = √[n(n+2)] BM: 1.73, 2.83, 3.87, 4.90, 5.92 for n = 1–5.",
"Octahedral: eg +0.6 Δₒ, t₂g −0.4 Δₒ; tetrahedral: order reversed, Δₜ = 4/9 Δₒ → always high spin.",
"Δₒ &lt; P → high spin (t₂g³eg¹ for d⁴); Δₒ &gt; P → low spin (t₂g⁴).",
"Spectrochemical series: I⁻ &lt; Br⁻ &lt; SCN⁻ &lt; Cl⁻ &lt; S²⁻ &lt; F⁻ &lt; OH⁻ &lt; C₂O₄²⁻ &lt; H₂O &lt; NCS⁻ &lt; edta⁴⁻ &lt; NH₃ &lt; en &lt; CN⁻ &lt; CO.",
"Colour = complementary to light absorbed in d–d transition; [Ti(H₂O)₆]³⁺ absorbs 498 nm → violet; anhydrous CuSO₄ is white.",
"Carbonyls: Ni(CO)₄ tetrahedral, Fe(CO)₅ trigonal bipyramidal, Cr(CO)₆ octahedral; M–CO synergic bonding = σ donation + π back-donation.",
],
"practice": [
("chapters/coordination-12.html", "Coordination Compounds quiz"),
("cbse-class-12-chemistry-mock-papers.html", "Class 12 Chemistry mock papers"),
("virtual-labs/chemistry/27-electronic-configuration.html", "Electronic configuration virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
