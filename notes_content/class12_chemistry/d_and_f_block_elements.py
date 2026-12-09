"""Class 12 Chemistry — Chapter 4: The d- and f-Block Elements (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "the-d-and-f-block-elements",
"class": "12", "subject": "Chemistry", "subject_slug": "chemistry", "number": 4,
"title": "The d- and f-Block Elements",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-09",
"unit": "Unit 4 · d- and f-Block Elements",
"description": "CBSE Class 12 Chemistry Chapter 4 notes: electronic configuration and general properties of transition elements, trends in size, ionisation enthalpy, oxidation states and E° values, magnetic moment, colour, catalysis, interstitial compounds, K₂Cr₂O₇ and KMnO₄, lanthanoids, lanthanoid contraction and actinoids — with diagrams, worked answers and common mistakes.",
"glance": """
<p>The <b>d-block</b> (groups 3–12) holds the transition metals, whose partly filled d orbitals explain almost everything about them: variable oxidation states, coloured and paramagnetic ions, catalytic power and complex formation. The <b>f-block</b> holds the lanthanoids and actinoids. Board questions in this chapter are mostly <b>“give reasons”</b> answers built on electronic configurations, plus a few equations for K₂Cr₂O₇ and KMnO₄ and one spin-only magnetic moment.</p>
<ul>
  <li>Reasoning from configuration: Cr 3d⁵4s¹, Cu 3d¹⁰4s¹; half-filled (d⁵) and full (d¹⁰) stability; why Zn, Cd, Hg are not transition elements.</li>
  <li>Trends in E°(M²⁺/M) and E°(M³⁺/M²⁺): why Cu is positive, why Mn³⁺ oxidises and Cr²⁺ reduces.</li>
  <li>Spin-only magnetic moment μ = √[n(n+2)] BM, and why ions are coloured (d–d transitions).</li>
  <li>Preparation and oxidising reactions of <b>K₂Cr₂O₇</b> and <b>KMnO₄</b>; structures of chromate, dichromate, manganate and permanganate.</li>
  <li><b>Lanthanoid contraction</b> — cause and consequences; lanthanoids vs actinoids.</li>
</ul>
""",
"concepts": [
("Position in the periodic table", """
<p>The <b>d-block</b> occupies the middle of the periodic table, groups 3 to 12, where the d orbitals of the penultimate shell are being filled. There are four transition series: <b>3d</b> (Sc–Zn), <b>4d</b> (Y–Cd), <b>5d</b> (La, Hf–Hg) and <b>6d</b> (Ac, Rf–Cn). The <b>f-block</b>, placed separately at the bottom, fills the 4f orbitals (<b>lanthanoids</b>, Ce–Lu) and 5f orbitals (<b>actinoids</b>, Th–Lr); these are the <b>inner transition elements</b>.</p>
<p>A <b>transition element</b> is one with an <b>incompletely filled d subshell</b> in its ground state or in any of its common oxidation states. Zn, Cd and Hg have a full d¹⁰ configuration both as atoms and in their usual +2 state, so they are <b>not regarded as transition elements</b>, although they are studied with them. Copper (3d¹⁰4s¹) <i>is</i> a transition element because Cu²⁺ is 3d⁹.</p>
"""),
("Electronic configuration of the d-block elements", """
<p>The general configuration is <b>(n−1)d¹⁻¹⁰ ns¹⁻²</b> (Pd is an exception, 4d¹⁰5s⁰). The (n−1)d and ns orbitals are so close in energy that small changes in stability decide which fills. Two 3d exceptions are always asked:</p>
<table>
<tr><th>Element</th><th>Sc</th><th>Ti</th><th>V</th><th>Cr</th><th>Mn</th><th>Fe</th><th>Co</th><th>Ni</th><th>Cu</th><th>Zn</th></tr>
<tr><td>3d, 4s</td><td>3d¹4s²</td><td>3d²4s²</td><td>3d³4s²</td><td><b>3d⁵4s¹</b></td><td>3d⁵4s²</td><td>3d⁶4s²</td><td>3d⁷4s²</td><td>3d⁸4s²</td><td><b>3d¹⁰4s¹</b></td><td>3d¹⁰4s²</td></tr>
</table>
<p>Chromium and copper take one electron from 4s to reach the extra stability of a <b>half-filled (d⁵)</b> or <b>completely filled (d¹⁰)</b> d subshell (greater exchange energy, symmetrical distribution). When a transition metal forms a cation, the <b>4s electrons are lost first</b>: Fe [Ar]3d⁶4s² → Fe²⁺ [Ar]3d⁶ → Fe³⁺ [Ar]3d⁵.</p>
"""),
("General properties — physical properties and enthalpy of atomisation", """
<p>Transition elements are hard, lustrous, conducting metals with high melting points (Zn, Cd, Hg excepted), because <b>(n−1)d as well as ns electrons</b> take part in metallic bonding. Melting points rise to a maximum at d⁵ (Cr, Mo, W — about the middle of each series) and then fall as d electrons pair up; Mn and Tc are anomalously low.</p>
<p>High <b>enthalpies of atomisation</b> follow the same reasoning (more unpaired electrons, stronger bonding); they are higher still for the 4d and 5d series, which form more metal–metal bonds.</p>
"""),
("Variation in atomic and ionic sizes", """
<p>Across a series, ions of the same charge become <b>smaller</b> as nuclear charge increases while the added electron enters an inner d orbital, which shields poorly.</p>
<p>Going down a group, the 4d element is larger than the 3d one, but the <b>5d element has almost the same radius as the 4d</b> (Zr 160 pm, Hf 159 pm). The 4f orbitals filled before the 5d series shield very poorly, so the steady shrinkage across the lanthanoids — the <b>lanthanoid contraction</b> — cancels the expected increase in size. As size falls and mass rises, <b>density increases</b> from Ti (4.43 g cm⁻³) to Cu (8.92 g cm⁻³).</p>
"""),
("Ionisation enthalpies", """
<p>Ionisation enthalpy rises along each series because nuclear charge increases, but less steeply than in the p-block, since the extra electron enters the inner (n−1)d shell and shields the outer ns electrons. The trend is irregular because removing an electron changes the relative energies of 4s and 3d:</p>
<ul>
  <li>Cr and Cu have unusually <b>high second ionisation enthalpies</b> — the second electron is taken from the stable d⁵ or d¹⁰ set.</li>
  <li>The very high <b>third ionisation enthalpies</b> of Cu, Ni and Zn explain why these metals rarely go beyond the +2 state.</li>
  <li>The <b>third ionisation enthalpy of Mn</b> is high because Mn²⁺ is d⁵; that of Fe is lower because Fe²⁺ (d⁶) becomes d⁵ on losing an electron.</li>
</ul>
"""),
("Oxidation states", """
<p>Transition elements show <b>variable oxidation states</b> because (n−1)d and ns electrons have similar energies. The states usually <b>differ by one</b> (Fe²⁺/Fe³⁺, Cu⁺/Cu²⁺), unlike the p-block where they differ by two.</p>
<ul>
  <li>The number of states is greatest near the middle: <b>Mn shows +2 to +7</b>. Sc shows only +3 and Zn only +2.</li>
  <li>In a group, higher oxidation states are <b>more stable for heavier elements</b>: Mo(VI) and W(VI) are stable, whereas Cr(VI) in dichromate is a strong oxidising agent.</li>
  <li>Low oxidation states (even zero) occur with π-acceptor ligands such as CO: Ni(CO)₄, Fe(CO)₅.</li>
  <li>The highest oxidation states appear in <b>fluorides and oxides</b>, since F and O are small and very electronegative: TiX₄, VF₅, CrF₆. Oxygen goes further than fluorine because it can form multiple bonds — Mn’s highest fluoride is MnF₄, but its highest oxide is Mn₂O₇. Cu(II) forms all halides except the iodide, because Cu²⁺ oxidises I⁻ to I₂ (2Cu²⁺ + 4I⁻ → Cu₂I₂ + I₂).</li>
</ul>
"""),
("Trends in standard electrode potentials", """
<p>E°(M²⁺/M) depends on enthalpy of atomisation, ionisation enthalpies (1st + 2nd) and hydration enthalpy of M²⁺. Values become less negative across the series (Ti −1.63 V … Ni −0.25 V), but:</p>
<ul>
  <li><b>Copper is the only 3d metal with a positive E°</b> (+0.34 V), so it does not liberate H₂ from dilute acids. Its high enthalpy of atomisation and ionisation are not compensated by the hydration enthalpy of Cu²⁺. Only oxidising acids (HNO₃, hot conc. H₂SO₄) dissolve it.</li>
  <li>Mn (−1.18 V) and Zn (−0.76 V) are more negative than the trend predicts, because Mn²⁺ (d⁵) and Zn²⁺ (d¹⁰) are especially stable; Ni is more negative because of the very high hydration enthalpy of Ni²⁺.</li>
</ul>
<p>The E°(M³⁺/M²⁺) values explain the stability of ions:</p>
<ul>
  <li>Mn³⁺/Mn²⁺ is <b>+1.57 V</b> — very high, because Mn²⁺ is the stable d⁵. So Mn³⁺ is a strong oxidising agent.</li>
  <li>Fe³⁺/Fe²⁺ is only +0.77 V, because Fe³⁺ is itself d⁵.</li>
  <li>Cr³⁺/Cr²⁺ is −0.41 V: Cr³⁺ (stable half-filled t₂g³ level) is favoured, so Cr²⁺ is a strong <b>reducing</b> agent; Co³⁺/Co²⁺ (+1.97 V) makes Co³⁺ a strong oxidant in water.</li>
  <li>Sc³⁺ (noble-gas configuration) and Zn²⁺ (d¹⁰) are the only stable ions of those elements.</li>
</ul>
"""),
("Chemical reactivity", """
<p>Most 3d metals (except Cu) dissolve in dilute mineral acids, though some are protected by an oxide film. Ti²⁺, V²⁺ and Cr²⁺ are strong reducing agents that liberate hydrogen from dilute acid: 2Cr²⁺ + 2H⁺ → 2Cr³⁺ + H₂.</p>
"""),
("Magnetic properties", """
<p>Ions with <b>unpaired electrons are paramagnetic</b> (attracted into a magnetic field); with all electrons paired they are diamagnetic. The magnetic moment arises mainly from electron spin, and the <b>spin-only formula</b> is</p>
<p class="eq">μ = √[n(n + 2)] BM &nbsp;&nbsp; (n = number of unpaired electrons)</p>
<table>
<tr><th>n</th><td>1</td><td>2</td><td>3</td><td>4</td><td>5</td></tr>
<tr><th>μ / BM</th><td>1.73</td><td>2.83</td><td>3.87</td><td>4.90</td><td>5.92</td></tr>
</table>
<p>Write the ion’s d configuration, count unpaired electrons by Hund’s rule, then substitute: Cr³⁺ is 3d³, n = 3, μ = √15 = 3.87 BM.</p>
"""),
("Formation of coloured ions", """
<p>In a compound the five d orbitals split into groups of slightly different energy. An electron can jump from a lower to a higher d level (a <b>d–d transition</b>) by absorbing light of a particular visible wavelength; the ion shows the <b>complementary colour</b>. The colour depends on the ligand, which decides the size of the splitting. Ions with <b>d⁰ or d¹⁰</b> configurations cannot have d–d transitions and are <b>colourless</b>: Sc³⁺, Ti⁴⁺, Cu⁺, Zn²⁺. Typical aqueous colours: Ti³⁺ purple, V³⁺ green, Cr³⁺ violet, Mn²⁺ pale pink, Fe²⁺ pale green, Fe³⁺ yellow, Co²⁺ pink, Ni²⁺ green, Cu²⁺ blue.</p>
"""),
("Complex formation, catalytic properties, interstitial compounds and alloys", """
<p><b>Complexes.</b> Transition-metal ions form many complexes, e.g. [Fe(CN)₆]³⁻, [Cu(NH₃)₄]²⁺, [Ni(CN)₄]²⁻, because of their <b>small size, high ionic charge</b> and <b>vacant d orbitals</b> that accept lone pairs from ligands.</p>
<p><b>Catalysts.</b> Transition metals and their compounds catalyse many reactions because they can <b>use variable oxidation states</b> and can <b>adsorb</b> reactants on their surface (using 3d and 4s electrons), raising local concentration and weakening bonds. Examples: V₂O₅ in the Contact process, finely divided Fe in the Haber process, Ni in hydrogenation. Iron(III) catalyses the slow reaction between iodide and persulphate by shuttling between two states:</p>
<p class="eq">2Fe³⁺ + 2I⁻ → 2Fe²⁺ + I₂ &nbsp;;&nbsp; 2Fe²⁺ + S₂O₈²⁻ → 2Fe³⁺ + 2SO₄²⁻</p>
<p><b>Interstitial compounds</b> form when small atoms (H, C, N) are trapped in the holes of the metal lattice: TiC, Mn₄N, Fe₃H, VH₀.₅₆, TiH₁.₇. They are usually <b>non-stoichiometric</b>, very hard, higher-melting than the metal, metallically conducting and chemically inert.</p>
<p><b>Alloys</b> form easily because transition metals have similar radii (within about 15 %): steels, brass (Cu–Zn), bronze (Cu–Sn).</p>
"""),
("Some important compounds: oxides, K₂Cr₂O₇ and KMnO₄", """
<p><b>Oxides.</b> Up to group 7 the highest oxide matches the group number (Sc₂O₃ … Mn₂O₇). Acidity rises with oxidation state: Mn₂O₇ (a covalent green oil) gives HMnO₄; CrO₃ gives H₂CrO₄ and H₂Cr₂O₇; V₂O₅ is amphoteric; CrO is basic, Cr₂O₃ amphoteric.</p>
<p><b>Potassium dichromate</b> is made from chromite ore. Fusion with sodium carbonate in air gives sodium chromate, which is acidified to dichromate and converted to the less soluble potassium salt:</p>
<p class="eq">4FeCr₂O₄ + 8Na₂CO₃ + 7O₂ → 8Na₂CrO₄ + 2Fe₂O₃ + 8CO₂</p>
<p class="eq">2Na₂CrO₄ + 2H⁺ → Na₂Cr₂O₇ + 2Na⁺ + H₂O &nbsp;;&nbsp; Na₂Cr₂O₇ + 2KCl → K₂Cr₂O₇ + 2NaCl</p>
<p>Chromate (yellow) and dichromate (orange) interconvert with pH: 2CrO₄²⁻ + 2H⁺ ⇌ Cr₂O₇²⁻ + H₂O. In acid, dichromate is a strong oxidising agent:</p>
<p class="eq">Cr₂O₇²⁻ + 14H⁺ + 6e⁻ → 2Cr³⁺ + 7H₂O &nbsp;&nbsp; (E° = 1.33 V)</p>
<p>It oxidises iodide to iodine, Fe²⁺ to Fe³⁺, H₂S to S and Sn²⁺ to Sn⁴⁺. Full ionic form: Cr₂O₇²⁻ + 14H⁺ + 6Fe²⁺ → 2Cr³⁺ + 6Fe³⁺ + 7H₂O.</p>
<p><b>Potassium permanganate</b> is made by fusing MnO₂ with KOH and an oxidant (KNO₃) to give green manganate, which disproportionates in neutral or acid solution:</p>
<p class="eq">2MnO₂ + 4KOH + O₂ → 2K₂MnO₄ + 2H₂O &nbsp;;&nbsp; 3MnO₄²⁻ + 4H⁺ → 2MnO₄⁻ + MnO₂ + 2H₂O</p>
<p>Commercially, the manganate is oxidised <b>electrolytically</b> in alkaline solution; in the laboratory, Mn²⁺ is oxidised by peroxodisulphate. KMnO₄ forms dark purple crystals; on heating to 513 K it decomposes: 2KMnO₄ → K₂MnO₄ + MnO₂ + O₂. Its oxidising action depends on the medium:</p>
<p class="eq">acidic: MnO₄⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H₂O &nbsp;(E° = 1.52 V)</p>
<p class="eq">neutral / faintly alkaline: MnO₄⁻ + 2H₂O + 3e⁻ → MnO₂ + 4OH⁻</p>
<ul>
  <li>Acidic: I⁻ → I₂; Fe²⁺ → Fe³⁺; oxalate → CO₂ at 333 K (5C₂O₄²⁻ + 2MnO₄⁻ + 16H⁺ → 2Mn²⁺ + 8H₂O + 10CO₂); H₂S → S; SO₃²⁻ → SO₄²⁻; NO₂⁻ → NO₃⁻.</li>
  <li>Neutral/faintly alkaline: I⁻ → IO₃⁻; thiosulphate → sulphate; Mn²⁺ → MnO₂ (in the presence of Zn²⁺).</li>
  <li>HCl is not used to acidify it, because KMnO₄ oxidises HCl to Cl₂. Uses: volumetric analysis, bleaching wool, cotton and silk.</li>
</ul>
"""),
("The lanthanoids", """
<p>The fourteen elements after lanthanum (Ce–Lu) fill the 4f orbitals; La is studied with them. Configurations are [Xe]4f¹⁻¹⁴ 5d⁰⁻¹ 6s², and the Ln³⁺ ions are [Xe]4fⁿ.</p>
<p><b>Lanthanoid contraction</b> is the steady decrease in atomic and ionic (Ln³⁺) radii from La to Lu. The cause is the <b>imperfect shielding</b> of one 4f electron by another, owing to the diffuse shape of f orbitals: nuclear charge rises by one each step, but shielding does not keep pace, so the whole electron cloud is pulled in. Consequences:</p>
<ul>
  <li>The 4d and 5d elements of a group have <b>almost identical radii</b> (Zr/Hf, Nb/Ta, Mo/W), so they have similar properties, occur together in nature and are hard to separate.</li>
  <li>Lanthanoids themselves are very similar and difficult to separate.</li>
  <li>Basic strength of Ln(OH)₃ decreases from La(OH)₃ to Lu(OH)₃.</li>
</ul>
<p><b>Oxidation states.</b> +3 is the principal state. Some show +2 or +4 when this gives an empty, half-filled or full f subshell: <b>Ce⁴⁺</b> (f⁰) is a good oxidising agent (E° = +1.74 V) that reverts to +3; Tb⁴⁺ (f⁷) is also an oxidant; <b>Eu²⁺</b> (f⁷) and <b>Yb²⁺</b> (f¹⁴) are strong reducing agents.</p>
<p><b>General characteristics.</b> Lanthanoids are silvery-white, soft metals that tarnish in air; hardness rises with atomic number. Many Ln³⁺ ions are coloured because of f–f transitions, but La³⁺ and Lu³⁺ are colourless; all are paramagnetic except the f⁰ (La³⁺, Ce⁴⁺) and f¹⁴ (Yb²⁺, Lu³⁺) ions. E°(Ln³⁺/Ln) is about −2.2 to −2.4 V (Eu −2.0 V), so they are reactive like calcium: they liberate H₂ from dilute acids and water and form Ln₂O₃, LnN, LnX₃, Ln₂S₃ and carbides with C at 2773 K. Uses: <b>mischmetall</b> (about 95 % lanthanoid metals, 5 % iron, traces of S, C, Ca, Al) in Mg-based alloys for bullets, shells and lighter flints; lanthanoid oxides as phosphors in television screens.</p>
"""),
("The actinoids", """
<p>The actinoids (Th–Lr, Z = 90–103) fill the 5f orbitals; all are <b>radioactive</b>, and those after uranium are made artificially, many with very short half-lives. Configurations are [Rn]5f¹⁻¹⁴ 6d⁰⁻¹ 7s²; 5f and 6d are so close that configurations are irregular.</p>
<ul>
  <li><b>Actinoid contraction</b>: a gradual decrease in size, <b>greater than the lanthanoid contraction</b> from element to element, because 5f electrons shield even more poorly than 4f.</li>
  <li><b>Oxidation states</b>: a much wider range than the lanthanoids, because 5f, 6d and 7s are close in energy. +3 is common, but Th shows +4, Pa +5, U +6 and Np +7; the maximum is reached in the middle (U to Am).</li>
  <li>The metals are highly reactive when finely divided: boiling water gives oxide and hydride, and HCl attacks most of them; nitric acid has little effect because of a protective oxide layer.</li>
  <li>Early actinoids have <b>lower ionisation enthalpies</b> than early lanthanoids: the 5f electrons penetrate the inner core less and are more effectively shielded from the nucleus, so they are more readily available for bonding.</li>
</ul>
<table>
<tr><th>Feature</th><th>Lanthanoids</th><th>Actinoids</th></tr>
<tr><td>Orbital filled</td><td>4f</td><td>5f</td></tr>
<tr><td>Oxidation states</td><td>mainly +3 (few +2, +4)</td><td>+3 to +7, wide range</td></tr>
<tr><td>Radioactivity</td><td>only Pm</td><td>all radioactive</td></tr>
<tr><td>Contraction</td><td>smaller per step</td><td>larger per step</td></tr>
<tr><td>Complex formation</td><td>less</td><td>greater</td></tr>
</table>
"""),
("Applications of d- and f-block elements", """
<p>Iron and steels are the main construction materials; TiO₂ is a white pigment; MnO₂ is used in dry cells; group 11 metals are coinage metals. Catalysts include V₂O₅ (oxidation of SO₂ in the Contact process), TiCl₄ with Al(CH₃)₃ (Ziegler catalyst for polythene), iron (Haber process), nickel (hydrogenation of fats) and PdCl₂ (Wacker process, ethene to ethanal).</p>
"""),
],
"diagrams": [
("blocks", "Where the d- and f-block elements sit: the d-block (groups 3–12) has four transition series; the f-block (lanthanoids and actinoids) is drawn below the main table.", """
<svg viewBox="0 0 600 300" role="img" aria-labelledby="t-blk" xmlns="http://www.w3.org/2000/svg">
<title id="t-blk">Outline periodic table showing the s-, p-, d- and f-blocks</title>
<defs>
<pattern id="dfb-g1" x="16" y="10" width="24" height="24" patternUnits="userSpaceOnUse"><rect width="24" height="24" fill="none" stroke="#94a3b8" stroke-width="0.8"/></pattern>
<pattern id="dfb-g2" x="4" y="0" width="24" height="24" patternUnits="userSpaceOnUse"><rect width="24" height="24" fill="none" stroke="#94a3b8" stroke-width="0.8"/></pattern>
</defs>
<g>
<rect x="40" y="34" width="24" height="168" fill="#fde2e2"/><rect x="64" y="58" width="24" height="144" fill="#fde2e2"/><rect x="448" y="34" width="24" height="24" fill="#fde2e2"/>
<rect x="88" y="106" width="240" height="96" fill="#dbeafe"/>
<rect x="328" y="58" width="144" height="144" fill="#dcfce7"/>
<rect x="100" y="216" width="336" height="48" fill="#fef3c7"/>
<rect x="40" y="34" width="24" height="168" fill="url(#dfb-g1)"/><rect x="64" y="58" width="24" height="144" fill="url(#dfb-g1)"/><rect x="448" y="34" width="24" height="24" fill="url(#dfb-g1)"/>
<rect x="88" y="106" width="240" height="96" fill="url(#dfb-g1)"/><rect x="328" y="58" width="144" height="144" fill="url(#dfb-g1)"/>
<rect x="100" y="216" width="336" height="48" fill="url(#dfb-g2)"/>
<rect x="88" y="106" width="240" height="96" fill="none" stroke="#1d4ed8" stroke-width="2"/>
<rect x="100" y="216" width="336" height="48" fill="none" stroke="#b45309" stroke-width="2"/>
</g>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<g font-size="10" fill="#6b7280" text-anchor="middle"><text x="52" y="29">1</text><text x="76" y="53">2</text><text x="100" y="101">3</text><text x="316" y="101">12</text><text x="340" y="53">13</text><text x="460" y="29">18</text></g>
<g font-size="10" fill="#6b7280" text-anchor="end"><text x="34" y="50">1</text><text x="34" y="74">2</text><text x="34" y="98">3</text><text x="34" y="122">4</text><text x="34" y="146">5</text><text x="34" y="170">6</text><text x="34" y="194">7</text></g>
<g font-size="10.5" font-weight="700" fill="#1e3a8a"><text x="114" y="122">3d series: Sc → Zn</text><text x="114" y="146">4d series: Y → Cd</text><text x="114" y="170">5d series: La, Hf → Hg</text><text x="114" y="194">6d series: Ac, Rf → Cn</text></g>
<text x="208" y="86" text-anchor="middle" font-size="13" font-weight="700" fill="#1d4ed8">d-block (groups 3–12)</text>
<text x="400" y="128" text-anchor="middle" font-size="13" font-weight="700" fill="#15803d">p-block</text>
<text x="64" y="232" text-anchor="middle" font-size="13" font-weight="700" fill="#b91c1c">s-block</text>
<line x1="64" y1="221" x2="64" y2="204" stroke="#6b7280"/>
<text x="446" y="234" font-size="11" fill="#92400e"><tspan font-weight="700">4f</tspan> lanthanoids (Ce–Lu)</text>
<text x="446" y="258" font-size="11" fill="#92400e"><tspan font-weight="700">5f</tspan> actinoids (Th–Lr)</text>
<text x="268" y="288" text-anchor="middle" font-size="12" font-weight="700" fill="#b45309">f-block: inner transition elements</text>
</g>
</svg>
"""),
("dichromate", "Chromate is tetrahedral; dichromate is two CrO₄ tetrahedra sharing one corner oxygen, with a Cr–O–Cr angle of 126°.", """
<svg viewBox="0 0 560 280" role="img" aria-labelledby="t-cr" xmlns="http://www.w3.org/2000/svg">
<title id="t-cr">Structures of the chromate and dichromate ions</title>
<g stroke="#374151" stroke-width="2.4" stroke-linecap="round">
<!-- chromate -->
<line x1="120" y1="140" x2="120" y2="78"/>
<line x1="120" y1="140" x2="66" y2="172"/><line x1="120" y1="140" x2="174" y2="172"/>
<polygon points="120,140 134,198 146,194" fill="#374151" stroke-width="1"/>
<!-- dichromate -->
<line x1="330" y1="150" x2="390" y2="119"/><line x1="450" y1="150" x2="390" y2="119"/>
<line x1="330" y1="150" x2="278" y2="118"/><line x1="330" y1="150" x2="296" y2="200"/><line x1="330" y1="150" x2="350" y2="207"/>
<line x1="450" y1="150" x2="502" y2="118"/><line x1="450" y1="150" x2="484" y2="200"/><line x1="450" y1="150" x2="430" y2="207"/>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" font-weight="700" text-anchor="middle">
<circle cx="120" cy="140" r="15" fill="#f59e0b"/><text x="120" y="145" fill="#1f2937">Cr</text>
<g fill="#ef4444"><circle cx="120" cy="70" r="11"/><circle cx="60" cy="176" r="11"/><circle cx="180" cy="176" r="11"/><circle cx="148" cy="204" r="11"/></g>
<circle cx="330" cy="150" r="15" fill="#f97316"/><text x="330" y="155" fill="#1f2937">Cr</text>
<circle cx="450" cy="150" r="15" fill="#f97316"/><text x="450" y="155" fill="#1f2937">Cr</text>
<g fill="#ef4444"><circle cx="390" cy="116" r="11"/><circle cx="272" cy="114" r="11"/><circle cx="292" cy="206" r="11"/><circle cx="352" cy="214" r="11"/><circle cx="508" cy="114" r="11"/><circle cx="488" cy="206" r="11"/><circle cx="428" cy="214" r="11"/></g>
<g fill="#fff" font-size="11"><text x="120" y="74">O</text><text x="60" y="180">O</text><text x="180" y="180">O</text><text x="148" y="208">O</text><text x="390" y="120">O</text><text x="272" y="118">O</text><text x="292" y="210">O</text><text x="352" y="218">O</text><text x="508" y="118">O</text><text x="488" y="210">O</text><text x="428" y="218">O</text></g>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<path d="M372 128 A 22 22 0 0 0 408 128" fill="none" stroke="#2563eb" stroke-width="1.6"/>
<text x="390" y="156" text-anchor="middle" fill="#2563eb" font-weight="700">126°</text>
<line x1="362" y1="131" x2="350" y2="96" stroke="#6b7280"/><text x="318" y="88" text-anchor="middle">179 pm</text>
<line x1="476" y1="133" x2="500" y2="84" stroke="#6b7280"/><text x="506" y="80" text-anchor="middle">163 pm</text>
<text x="120" y="250" text-anchor="middle" font-weight="700">Chromate, CrO₄²⁻ (yellow)</text>
<text x="120" y="268" text-anchor="middle" font-size="12" fill="#4b5563">tetrahedral</text>
<text x="390" y="250" text-anchor="middle" font-weight="700">Dichromate, Cr₂O₇²⁻ (orange)</text>
<text x="390" y="268" text-anchor="middle" font-size="12" fill="#4b5563">two tetrahedra sharing one O</text>
</g>
</svg>
"""),
("permanganate", "Manganate and permanganate ions are both tetrahedral; manganate (Mn +6, d¹) is green and paramagnetic, permanganate (Mn +7, d⁰) is purple and diamagnetic.", """
<svg viewBox="0 0 560 280" role="img" aria-labelledby="t-mn" xmlns="http://www.w3.org/2000/svg">
<title id="t-mn">Tetrahedral structures of manganate and permanganate ions</title>
<g stroke="#374151" stroke-width="2.4" stroke-linecap="round">
<line x1="140" y1="132" x2="140" y2="62"/><line x1="140" y1="132" x2="82" y2="166"/><line x1="140" y1="132" x2="198" y2="166"/>
<polygon points="140,132 154,192 166,188" fill="#374151" stroke-width="1"/>
<line x1="420" y1="132" x2="420" y2="62"/><line x1="420" y1="132" x2="362" y2="166"/><line x1="420" y1="132" x2="478" y2="166"/>
<polygon points="420,132 434,192 446,188" fill="#374151" stroke-width="1"/>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" font-weight="700" text-anchor="middle">
<circle cx="140" cy="132" r="16" fill="#16a34a"/><text x="140" y="137" fill="#fff">Mn</text>
<circle cx="420" cy="132" r="16" fill="#7e22ce"/><text x="420" y="137" fill="#fff">Mn</text>
<g fill="#ef4444"><circle cx="140" cy="54" r="11"/><circle cx="76" cy="170" r="11"/><circle cx="204" cy="170" r="11"/><circle cx="168" cy="198" r="11"/>
<circle cx="420" cy="54" r="11"/><circle cx="356" cy="170" r="11"/><circle cx="484" cy="170" r="11"/><circle cx="448" cy="198" r="11"/></g>
<g fill="#fff" font-size="11"><text x="140" y="58">O</text><text x="76" y="174">O</text><text x="204" y="174">O</text><text x="168" y="202">O</text><text x="420" y="58">O</text><text x="356" y="174">O</text><text x="484" y="174">O</text><text x="448" y="202">O</text></g>
</g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<text x="140" y="236" font-weight="700">Manganate, MnO₄²⁻</text>
<text x="140" y="254" font-size="12" fill="#4b5563">green · Mn(+6), 3d¹ · paramagnetic</text>
<text x="420" y="236" font-weight="700">Permanganate, MnO₄⁻</text>
<text x="420" y="254" font-size="12" fill="#4b5563">purple · Mn(+7), 3d⁰ · diamagnetic</text>
<text x="280" y="24" font-size="12" fill="#4b5563">both tetrahedral; π-bonding uses O p and Mn d orbitals</text>
</g>
</svg>
"""),
("contraction", "Lanthanoid contraction: the radius of Ln³⁺ ions falls steadily from La³⁺ to Lu³⁺ because 4f electrons shield the rising nuclear charge poorly.", """
<svg viewBox="0 0 560 320" role="img" aria-labelledby="t-lc" xmlns="http://www.w3.org/2000/svg">
<title id="t-lc">Graph of Ln3+ ionic radius against atomic number from lanthanum to lutetium</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="12" fill="#1f2937">
<g stroke="#e5e7eb"><line x1="80" y1="70" x2="520" y2="70"/><line x1="80" y1="120" x2="520" y2="120"/><line x1="80" y1="170" x2="520" y2="170"/><line x1="80" y1="220" x2="520" y2="220"/></g>
<line x1="80" y1="30" x2="80" y2="270" stroke="#374151" stroke-width="1.6"/>
<line x1="80" y1="270" x2="520" y2="270" stroke="#374151" stroke-width="1.6"/>
<g text-anchor="end"><text x="72" y="74">100</text><text x="72" y="124">95</text><text x="72" y="174">90</text><text x="72" y="224">85</text></g>
<text x="24" y="150" transform="rotate(-90 24 150)" text-anchor="middle">Ln³⁺ radius / pm</text>
<polyline fill="none" stroke="#2563eb" stroke-width="2.2" points="100,40 129,50 157,80 186,87 214,100 243,112 271,123 300,132 329,147 357,158 386,169 414,180 443,190 471,202 500,209"/>
<g fill="#2563eb"><circle cx="100" cy="40" r="4"/><circle cx="129" cy="50" r="4"/><circle cx="157" cy="80" r="4"/><circle cx="186" cy="87" r="4"/><circle cx="214" cy="100" r="4"/><circle cx="243" cy="112" r="4"/><circle cx="271" cy="123" r="4"/><circle cx="300" cy="132" r="4"/><circle cx="329" cy="147" r="4"/><circle cx="357" cy="158" r="4"/><circle cx="386" cy="169" r="4"/><circle cx="414" cy="180" r="4"/><circle cx="443" cy="190" r="4"/><circle cx="471" cy="202" r="4"/><circle cx="500" cy="209" r="4"/></g>
<g text-anchor="middle" font-size="10.5"><text x="100" y="286">La</text><text x="129" y="286">Ce</text><text x="157" y="286">Pr</text><text x="186" y="286">Nd</text><text x="214" y="286">Pm</text><text x="243" y="286">Sm</text><text x="271" y="286">Eu</text><text x="300" y="286">Gd</text><text x="329" y="286">Tb</text><text x="357" y="286">Dy</text><text x="386" y="286">Ho</text><text x="414" y="286">Er</text><text x="443" y="286">Tm</text><text x="471" y="286">Yb</text><text x="500" y="286">Lu</text></g>
<text x="300" y="310" text-anchor="middle">atomic number 57 → 71</text>
<text x="112" y="36" font-size="11.5">La³⁺ 103 pm</text>
<text x="500" y="230" text-anchor="middle" font-size="11.5">Lu³⁺ 86 pm</text>
<line x1="330" y1="70" x2="300" y2="122" stroke="#6b7280"/>
<text x="336" y="60" font-weight="700" fill="#1d4ed8">steady fall of about 17 pm</text>
<text x="336" y="76" font-size="11.5">poor shielding by 4f electrons</text>
</g>
</svg>
"""),
],
"formulas": [
("Transition element", "incomplete d subshell in the atom or a common ion", "Cu (Cu²⁺ is 3d⁹) — yes; Zn (d¹⁰ always) — no"),
("General configuration", "(n−1)d¹⁻¹⁰ ns¹⁻²", "Cr 3d⁵4s¹, Cu 3d¹⁰4s¹"),
("Spin-only magnetic moment", "μ = √[n(n+2)] BM", "Fe²⁺ 3d⁶, n = 4 → 4.90 BM"),
("Colour of ions", "d–d transition; d⁰ and d¹⁰ colourless", "Ti³⁺ (d¹) purple; Sc³⁺, Zn²⁺ colourless"),
("Dichromate in acid", "Cr₂O₇²⁻ + 14H⁺ + 6e⁻ → 2Cr³⁺ + 7H₂O", "oxidises 6Fe²⁺ → 6Fe³⁺"),
("Permanganate in acid", "MnO₄⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H₂O", "oxidises 5Fe²⁺, 5C₂O₄²⁻ (2 MnO₄⁻)"),
("Permanganate, neutral", "MnO₄⁻ + 2H₂O + 3e⁻ → MnO₂ + 4OH⁻", "I⁻ → IO₃⁻"),
("Chromate ⇌ dichromate", "2CrO₄²⁻ + 2H⁺ ⇌ Cr₂O₇²⁻ + H₂O", "yellow → orange in acid"),
("Manganate disproportionation", "3MnO₄²⁻ + 4H⁺ → 2MnO₄⁻ + MnO₂ + 2H₂O", "green → purple"),
("Lanthanoid configuration", "[Xe]4f¹⁻¹⁴ 5d⁰⁻¹ 6s²; Ln³⁺ = [Xe]4fⁿ", "Gd [Xe]4f⁷5d¹6s²"),
],
"worked": [
("Zn, Cd and Hg are not regarded as transition metals, but Cu is. Explain. (2 marks)", """
<p class="ans">A transition element has an incompletely filled d subshell in the atom or in a common oxidation state. Zn, Cd and Hg have a <b>full d¹⁰</b> configuration in the ground state and in their only common state (+2), so they are not transition metals. Copper is 3d¹⁰4s¹ as an atom, but its common ion <b>Cu²⁺ is 3d⁹</b> — an incomplete d subshell — so Cu is a transition element.</p>
"""),
("Calculate the spin-only magnetic moment of M²⁺(aq) where Z of M = 26. (2 marks)", """
<ol>
<li>Z = 26 is iron: Fe [Ar]3d⁶4s². Fe²⁺ loses the 4s electrons: [Ar]3d⁶.</li>
<li>3d⁶ by Hund’s rule: ↑↓ ↑ ↑ ↑ ↑ → <b>n = 4</b> unpaired electrons.</li>
<li>μ = √[n(n+2)] = √(4 × 6) = √24.</li>
</ol>
<p class="ans"><b>μ = 4.90 BM</b></p>
"""),
("E°(Mn³⁺/Mn²⁺) = +1.57 V and E°(Fe³⁺/Fe²⁺) = +0.77 V. Explain the difference. Which of Cr²⁺ and Mn³⁺ is a reducing agent? (3 marks)", """
<p class="ans">Mn²⁺ is 3d⁵ (half-filled, extra stable), so Mn³⁺ (3d⁴) readily gains an electron to become Mn²⁺ — hence the large positive E°, and Mn³⁺ is a strong oxidising agent. For iron the situation is reversed: <b>Fe³⁺ is the d⁵ ion</b>, so Fe²⁺ (3d⁶) is easily oxidised and the Fe³⁺/Fe²⁺ potential is much lower. <b>Cr²⁺ is a reducing agent</b>: Cr²⁺ (3d⁴) → Cr³⁺ (3d³) gives the stable half-filled t₂g³ level. Mn³⁺ is an oxidising agent.</p>
"""),
("Why is E°(Cu²⁺/Cu) positive, unlike the other 3d metals? (2 marks)", """
<p class="ans">E°(M²⁺/M) depends on the energy needed for atomisation and ionisation and the energy released on hydration. For copper, the <b>high enthalpy of atomisation</b> plus the high sum of first and second ionisation enthalpies is <b>not balanced by the hydration enthalpy of Cu²⁺</b>. The overall change is unfavourable, so E° is positive (+0.34 V) and Cu does not liberate H₂ from dilute acids.</p>
"""),
("What is lanthanoid contraction? Give its cause and two consequences. (3 marks)", """
<p class="ans"><b>Definition:</b> the steady decrease in atomic and ionic (Ln³⁺) radii from lanthanum to lutetium. <b>Cause:</b> with each step the nuclear charge rises by one and an electron enters a 4f orbital; 4f electrons shield one another <b>imperfectly</b> (diffuse orbitals), so the effective nuclear charge rises and the electron cloud contracts. <b>Consequences:</b> (i) the second and third transition series have almost identical radii (Zr 160 pm, Hf 159 pm), so Zr and Hf have very similar properties and are hard to separate; (ii) the lanthanoids are very similar and difficult to separate; basicity of Ln(OH)₃ falls from La to Lu.</p>
"""),
("(a) How is potassium permanganate prepared from pyrolusite? (b) Write ionic equations for its reaction in acidic medium with (i) iron(II) ions (ii) oxalate ions (iii) iodide ions. (5 marks)", """
<p><b>(a)</b> Pyrolusite (MnO₂) is fused with KOH in the presence of air or KNO₃ to give green potassium manganate:</p>
<p class="eq">2MnO₂ + 4KOH + O₂ → 2K₂MnO₄ + 2H₂O</p>
<p>The manganate disproportionates in neutral or acidic solution (commercially it is oxidised electrolytically in alkaline solution):</p>
<p class="eq">3MnO₄²⁻ + 4H⁺ → 2MnO₄⁻ + MnO₂ + 2H₂O</p>
<p><b>(b)</b> In acid, MnO₄⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H₂O; each permanganate accepts 5 electrons.</p>
<ol>
<li>MnO₄⁻ + 8H⁺ + 5Fe²⁺ → Mn²⁺ + 5Fe³⁺ + 4H₂O</li>
<li>2MnO₄⁻ + 16H⁺ + 5C₂O₄²⁻ → 2Mn²⁺ + 8H₂O + 10CO₂ (at 333 K)</li>
<li>2MnO₄⁻ + 16H⁺ + 10I⁻ → 2Mn²⁺ + 8H₂O + 5I₂</li>
</ol>
<p class="ans">Check (ii): Mn 2 = 2; C 10 = 10; O 8 + 20 = 28 = 8 + 20; H 16 = 16; charge −2 + 16 − 10 = +4 = 2 × (+2). ✔</p>
"""),
("How does the colour of a solution of K₂Cr₂O₇ change with pH? Write the equations and describe the structures of the two ions. (3 marks)", """
<p class="ans">In alkaline solution orange dichromate changes to <b>yellow chromate</b>: Cr₂O₇²⁻ + 2OH⁻ → 2CrO₄²⁻ + H₂O. On acidifying, yellow chromate changes back to <b>orange dichromate</b>: 2CrO₄²⁻ + 2H⁺ → Cr₂O₇²⁻ + H₂O. Chromium stays in the +6 state; only the ion changes. CrO₄²⁻ is <b>tetrahedral</b>; Cr₂O₇²⁻ consists of <b>two tetrahedra sharing one corner oxygen</b>, with Cr–O–Cr angle 126°.</p>
"""),
("Give three differences between lanthanoids and actinoids. Why do actinoids show a wider range of oxidation states? (3 marks)", """
<p class="ans">(i) Lanthanoids fill 4f orbitals; actinoids fill 5f. (ii) Lanthanoids show mainly +3 (occasionally +2, +4); actinoids show +3 to +7. (iii) Only promethium among the lanthanoids is radioactive; all actinoids are radioactive. (Also: actinoids form complexes more readily, and actinoid contraction is greater per element.) Actinoids show more oxidation states because the <b>5f, 6d and 7s levels are very close in energy</b>, so a variable number of electrons can be used in bonding.</p>
"""),
],
"mistakes": [
("Removing 3d electrons first", "Fe²⁺ = [Ar]3d⁴4s².", "4s electrons leave first: Fe²⁺ = [Ar]3d⁶, Fe³⁺ = [Ar]3d⁵."),
("Wrong configuration for Cr and Cu", "Cr 3d⁴4s², Cu 3d⁹4s².", "Cr 3d⁵4s¹ and Cu 3d¹⁰4s¹ — half-filled and full d subshells are more stable."),
("Counting all d electrons as unpaired", "Fe²⁺ (3d⁶): n = 6, μ = √48.", "Fill by Hund’s rule: 3d⁶ has 4 unpaired electrons, μ = √24 = 4.90 BM."),
("Calling Cu⁺ or Zn²⁺ coloured", "Cu⁺ salts are blue because copper is a transition metal.", "d¹⁰ ions have no d–d transition: Cu⁺, Zn²⁺, Sc³⁺ (d⁰) are colourless."),
("Wrong cause of lanthanoid contraction", "Writing that it is caused by increase in the number of shells.", "Caused by imperfect shielding by 4f electrons as nuclear charge rises."),
("Acidifying KMnO₄ with HCl", "MnO₄⁻ titrations “in dilute HCl”.", "Use dilute H₂SO₄; KMnO₄ oxidises HCl to Cl₂."),
("Saying chromium is reduced in CrO₄²⁻ ⇌ Cr₂O₇²⁻", "Calling the pH change a redox reaction.", "Cr is +6 in both ions; it is only an acid–base equilibrium."),
],
"revision": [
"Transition element: incomplete d subshell in the atom or a common ion — Zn, Cd, Hg are not; Cu is (Cu²⁺ 3d⁹).",
"Configuration (n−1)d¹⁻¹⁰ns¹⁻²; Cr 3d⁵4s¹, Cu 3d¹⁰4s¹; 4s electrons are lost first.",
"High melting points and enthalpies of atomisation: d and s electrons in metallic bonding; maximum near d⁵.",
"Zr ≈ Hf in size (160/159 pm) because of lanthanoid contraction.",
"Variable oxidation states differ by one; Mn shows +2 to +7; highest states in oxides and fluorides.",
"Heavier members favour higher states: Mo(VI), W(VI) stable; Cr(VI) oxidising.",
"Cu is the only 3d metal with positive E°(M²⁺/M) (+0.34 V) — no H₂ from dilute acids.",
"Mn³⁺ oxidising (Mn²⁺ d⁵); Cr²⁺ reducing (Cr³⁺ t₂g³); Fe³⁺/Fe²⁺ only +0.77 V (Fe³⁺ d⁵).",
"μ = √[n(n+2)] BM: 1.73, 2.83, 3.87, 4.90, 5.92 for n = 1 to 5.",
"Colour from d–d transitions; d⁰ and d¹⁰ ions colourless.",
"Catalysts: variable oxidation states + surface adsorption; V₂O₅, Fe, Ni; Fe³⁺ for I⁻/S₂O₈²⁻.",
"Interstitial compounds (TiC, Mn₄N, Fe₃H): non-stoichiometric, hard, high-melting, conducting, inert.",
"Dichromate in acid gains 6e⁻ (E° 1.33 V); permanganate in acid gains 5e⁻ (E° 1.52 V), in neutral 3e⁻ → MnO₂.",
"Chromate yellow ⇌ dichromate orange with pH; Cr–O–Cr 126°; MnO₄²⁻ green paramagnetic, MnO₄⁻ purple diamagnetic.",
"Lanthanoids: mainly +3; Ce⁴⁺ oxidant, Eu²⁺/Yb²⁺ reductants; mischmetall for flints.",
"Actinoids: all radioactive, +3 to +7 (5f, 6d, 7s close), larger contraction than lanthanoids.",
],
"practice": [
("cbse-class-12-chemistry-mock-papers.html", "Class 12 Chemistry mock papers"),
("virtual-labs/chemistry/27-electronic-configuration.html", "Electronic configuration virtual lab"),
("virtual-labs/chemistry/38-redox-electron-transfer.html", "Redox and electron transfer virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
