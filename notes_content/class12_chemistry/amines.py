"""Class 12 Chemistry — Chapter 9: Amines (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "amines",
"class": "12", "subject": "Chemistry", "subject_slug": "chemistry", "number": 9,
"title": "Amines",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit 9 · Amines",
"description": "CBSE Class 12 Chemistry Chapter 9 notes: structure, classification and nomenclature of amines, preparation (reduction, ammonolysis, Gabriel phthalimide synthesis, Hoffmann bromamide degradation), basic strength and pKb, carbylamine and Hinsberg tests, electrophilic substitution in aniline, and diazonium salts — Sandmeyer, Gatterman and coupling reactions — with diagrams, worked board answers and common mistakes.",
"glance": """
<p>Amines are derivatives of ammonia in which one, two or three hydrogen atoms are replaced by alkyl or aryl groups. Like ammonia, they carry an <b>unshared electron pair on nitrogen</b>, and almost everything in this chapter follows from it: amines are <b>bases</b> and <b>nucleophiles</b>, and in aniline the same pair makes the ring very reactive towards electrophiles. The second half covers <b>diazonium salts</b>, the key route for putting F, Cl, Br, I, CN, OH and NO₂ on a benzene ring. The unit carries <b>6 marks</b> and is a favourite for conversions and identifying unknown compounds.</p>
<ul>
  <li>Name reactions with equations: Gabriel phthalimide synthesis, Hoffmann bromamide degradation, carbylamine reaction, Sandmeyer, Gatterman and coupling reactions.</li>
  <li>Order of basic strength (aqueous vs gas phase; aliphatic vs aromatic) with reasons and pKb values.</li>
  <li>Tests that tell 1°, 2° and 3° amines apart: Hinsberg's reagent, carbylamine test, nitrous acid / azo dye test.</li>
  <li>Why aniline gives 2,4,6-tribromoaniline, why nitration gives m-nitroaniline, and how acetylation controls both.</li>
  <li>Two- and three-step conversions through benzenediazonium chloride, and identify-the-compound problems.</li>
</ul>
""",
"concepts": [
("Structure of amines", """
<p>Nitrogen in an amine is <b>sp³ hybridised</b>. Three of its sp³ orbitals overlap with orbitals of hydrogen or carbon, and the fourth holds the <b>unshared electron pair</b>. The shape is therefore <b>pyramidal</b>, like ammonia. Because the lone pair repels the bond pairs more strongly than they repel each other, the C–N–E angle (E = C or H) is a little less than the tetrahedral 109.5°; in trimethylamine it is <b>108°</b>.</p>
"""),
("Classification and occurrence", """
<p>Replacing one, two or three H atoms of NH₃ gives <b>primary (1°) RNH₂</b>, <b>secondary (2°) R₂NH</b> and <b>tertiary (3°) R₃N</b> amines. If all the groups on N are the same the amine is <b>simple</b>; if they differ it is <b>mixed</b> (e.g. CH₃NHC₂H₅). An amine is <b>aromatic (arylamine)</b> only when N is attached directly to the ring, as in aniline, C₆H₅NH₂. Benzylamine, C₆H₅CH₂NH₂, has N on a CH₂ group, so it behaves as an <b>aliphatic</b> amine.</p>
<p>Amines are widespread in nature, in proteins, vitamins, alkaloids and hormones. Synthetic amines are used to make polymers, dyes and drugs. <b>Adrenaline</b> and <b>ephedrine</b> (both containing a secondary amino group) raise blood pressure. <b>Novocain</b> is a local anaesthetic used in dentistry. <b>Benadryl</b>, an antihistamine, contains a tertiary amino group. Quaternary ammonium salts are used as surfactants, and diazonium salts are intermediates for aromatic compounds, including dyes.</p>
"""),
("Nomenclature", """
<p><b>Common system:</b> name the alkyl group(s) and add “amine” as one word: methylamine, ethylmethylamine, trimethylamine. <b>IUPAC system:</b> replace the final ‘e’ of the alkane by <b>‘amine’</b> (alkanamine): CH₃NH₂ is methanamine; CH₃CH(NH₂)CH₃ is propan-2-amine. For 2° and 3° amines, the largest alkyl group is the parent and the others are prefixed with <b>N</b>: CH₃NHC₂H₅ is <b>N-methylethanamine</b>; (CH₃)₃N is <b>N,N-dimethylmethanamine</b>. When there are two amino groups, the ‘e’ is kept: H₂N(CH₂)₆NH₂ is <b>hexane-1,6-diamine</b>. CH₂=CHCH₂NH₂ is prop-2-en-1-amine (allylamine).</p>
<p>The simplest arylamine, C₆H₅NH₂, is <b>aniline</b>, also accepted by IUPAC (benzenamine). Substituted examples: 4-bromoaniline (4-bromobenzenamine), 2-methylaniline (o-toluidine), N,N-dimethylaniline.</p>
"""),
("Preparation of amines", """
<ul>
  <li><b>Reduction of nitro compounds:</b> H₂ with finely divided Ni, Pd or Pt, or a metal in acid (Sn/HCl or Fe/HCl). <b>Iron scrap with HCl</b> is preferred industrially: the FeCl₂ formed is hydrolysed and releases HCl, so only a small amount of acid is needed to start the reaction.</li>
</ul>
<p class="eq">C₆H₅NO₂ + 3H₂ —(Ni/Pd/Pt)→ C₆H₅NH₂ + 2H₂O</p>
<ul>
  <li><b>Ammonolysis of alkyl halides:</b> an alkyl halide is heated with an ethanolic solution of ammonia in a sealed tube at 373 K. NH₃ is the nucleophile, and the product is a <b>substituted ammonium salt</b>, RNH₃⁺X⁻. The free amine is released by a strong base: RNH₃⁺X⁻ + NaOH → RNH₂ + H₂O + NaX. The 1° amine is itself a nucleophile and reacts further, so a <b>mixture of 1°, 2°, 3° amines and the quaternary salt R₄N⁺X⁻</b> forms. A large excess of ammonia makes the 1° amine the main product. Reactivity of halides: RI &gt; RBr &gt; RCl.</li>
  <li><b>Reduction of nitriles:</b> LiAlH₄ or H₂/Ni gives a 1° amine with <b>one carbon more</b> (ascent of the series): R–C≡N + 4[H] → R–CH₂–NH₂.</li>
  <li><b>Reduction of amides:</b> LiAlH₄, then water: R–CONH₂ → R–CH₂–NH₂.</li>
  <li><b>Gabriel phthalimide synthesis</b> (pure <b>1° aliphatic</b> amines only): phthalimide + ethanolic KOH → potassium phthalimide; heating with an alkyl halide gives N-alkylphthalimide; alkaline hydrolysis releases the 1° amine and sodium phthalate. <b>Aromatic 1° amines cannot be made this way</b>, because aryl halides do not undergo nucleophilic substitution with the phthalimide anion.</li>
  <li><b>Hoffmann bromamide degradation:</b> an amide heated with Br₂ and aqueous or ethanolic NaOH gives a 1° amine with <b>one carbon fewer</b>. An alkyl or aryl group migrates from the carbonyl carbon to nitrogen.</li>
</ul>
<p class="eq">R–CONH₂ + Br₂ + 4NaOH → R–NH₂ + Na₂CO₃ + 2NaBr + 2H₂O</p>
"""),
("Physical properties", """
<p>Lower aliphatic amines are gases with a <b>fishy smell</b>; 1° amines with three or more carbons are liquids, and higher ones are solids. Aniline is colourless when pure but <b>darkens on storage</b> because of atmospheric oxidation.</p>
<p>Lower aliphatic amines dissolve in water because they form <b>hydrogen bonds</b> with it; solubility falls as the hydrophobic alkyl part grows. Amines dissolve in organic solvents such as alcohol, ether and benzene.</p>
<p>1° and 2° amines are associated by intermolecular hydrogen bonding; 3° amines have no H on nitrogen and cannot be. For isomeric amines the boiling points are therefore <b>1° &gt; 2° &gt; 3°</b>. Alcohols are more polar than amines (O is more electronegative than N) and form stronger intermolecular hydrogen bonds, so amines boil lower than alcohols of comparable mass.</p>
"""),
("Basic character of amines", """
<p>The lone pair on N accepts a proton, so amines are <b>Lewis and Brønsted bases</b> and form salts with acids: R–NH₂ + HX → R–NH₃⁺X⁻. The salts are soluble in water but not in ether; NaOH regenerates the amine. This is used to separate amines from non-basic organic compounds. In water:</p>
<p class="eq">R–NH₂ + H₂O ⇌ R–NH₃⁺ + OH⁻ &nbsp;&nbsp; Kb = [RNH₃⁺][OH⁻]/[RNH₂] &nbsp;&nbsp; pKb = −log Kb</p>
<p>A <b>larger Kb, or a smaller pKb, means a stronger base</b>. Some NCERT values: NH₃ 4.75; CH₃NH₂ 3.38; (CH₃)₂NH 3.27; (CH₃)₃N 4.22; C₂H₅NH₂ 3.29; (C₂H₅)₂NH 3.00; (C₂H₅)₃N 3.25; C₆H₅CH₂NH₂ 4.70; C₆H₅NH₂ 9.38.</p>
<ul>
  <li><b>Aliphatic amines are stronger bases than ammonia</b>: alkyl groups release electrons (+I effect), making the lone pair more available and stabilising the substituted ammonium cation by dispersing its positive charge.</li>
  <li><b>In the gas phase</b> only the inductive effect matters: 3° &gt; 2° &gt; 1° &gt; NH₃.</li>
  <li><b>In water</b>, the cation is also stabilised by <b>hydrogen bonding with water</b> (solvation). The more H atoms on N⁺, the greater this is: 1° &gt; 2° &gt; 3°. Bulky groups also crowd nitrogen (<b>steric hindrance</b>). The balance of +I effect, solvation and steric effects gives (C₂H₅)₂NH &gt; (C₂H₅)₃N &gt; C₂H₅NH₂ &gt; NH₃ and (CH₃)₂NH &gt; CH₃NH₂ &gt; (CH₃)₃N &gt; NH₃.</li>
  <li><b>Arylamines are much weaker bases than ammonia.</b> In aniline the lone pair is <b>delocalised into the ring</b> (five resonance structures). The anilinium ion has only two (Kekulé) structures. Protonation therefore loses resonance stabilisation, and aniline holds its pair less readily.</li>
  <li>Ring substituents: electron-releasing groups (–OCH₃, –CH₃) increase the basic strength of aniline; electron-withdrawing groups (–NO₂, –SO₃H, –COOH, –X) decrease it.</li>
</ul>
"""),
("Alkylation, acylation and the carbylamine reaction", """
<p><b>Alkylation:</b> amines react with alkyl halides as nucleophiles, giving 2° and 3° amines and finally quaternary ammonium salts.</p>
<p><b>Acylation:</b> 1° and 2° amines react with acid chlorides, anhydrides and esters by nucleophilic substitution, replacing an H on N by an acyl group to give <b>amides</b>. A base stronger than the amine, such as <b>pyridine</b>, removes the HCl formed and shifts the equilibrium to the right. 3° amines have no H on N and are not acylated.</p>
<p class="eq">C₂H₅NH₂ + CH₃COCl —(pyridine)→ C₂H₅NHCOCH₃ + HCl</p>
<p>With benzoyl chloride the reaction is <b>benzoylation</b>: CH₃NH₂ + C₆H₅COCl → CH₃NHCOC₆H₅ (N-methylbenzamide) + HCl.</p>
<p><b>Carbylamine reaction (isocyanide test):</b> aliphatic and aromatic <b>primary</b> amines heated with chloroform and ethanolic KOH give <b>isocyanides (carbylamines)</b>, which have a foul smell. 2° and 3° amines do not react, so this is a test for 1° amines.</p>
<p class="eq">R–NH₂ + CHCl₃ + 3KOH —(heat)→ R–NC + 3KCl + 3H₂O</p>
"""),
("Reaction with nitrous acid and with benzenesulphonyl chloride", """
<p>Nitrous acid is made in the mixture from NaNO₂ and a mineral acid. <b>1° aliphatic amines</b> form unstable aliphatic diazonium salts that break down at once, giving an alcohol and <b>nitrogen gas quantitatively</b> (used to estimate amino acids and proteins):</p>
<p class="eq">R–NH₂ + NaNO₂ + HCl → [R–N₂⁺Cl⁻] → R–OH + N₂↑ + NaCl + H₂O</p>
<p><b>1° aromatic amines</b> react with nitrous acid in the cold (273–278 K) to give <b>arenediazonium salts</b> such as benzenediazonium chloride. 2° and 3° amines react with nitrous acid in a different manner.</p>
<p><b>Hinsberg's reagent</b> (benzenesulphonyl chloride, C₆H₅SO₂Cl) distinguishes 1°, 2° and 3° amines:</p>
<ul>
  <li><b>1° amine</b> → N-alkylbenzenesulphonamide, C₆H₅SO₂NHR. The H left on N is <b>strongly acidic</b> because of the strongly electron-withdrawing sulphonyl group, so the product <b>dissolves in alkali</b>.</li>
  <li><b>2° amine</b> → N,N-dialkylbenzenesulphonamide, C₆H₅SO₂NR₂. There is no H on N, so it is <b>insoluble in alkali</b>.</li>
  <li><b>3° amine</b> → <b>no reaction</b>.</li>
</ul>
<p>p-Toluenesulphonyl chloride is now often used in place of benzenesulphonyl chloride.</p>
"""),
("Electrophilic substitution in aniline", """
<p>The –NH₂ group is <b>ortho/para directing</b> and <b>strongly activating</b>: its lone pair raises the electron density at the ortho and para positions (see the resonance structures).</p>
<ul>
  <li><b>Bromination:</b> aniline with <b>bromine water</b> at room temperature gives a <b>white precipitate of 2,4,6-tribromoaniline</b>: C₆H₅NH₂ + 3Br₂ → C₆H₂Br₃NH₂ + 3HBr. To get a <b>monosubstituted</b> product, the –NH₂ group is first <b>acetylated</b> to acetanilide. In –NHCOCH₃, the lone pair on N is also shared with the C=O group by resonance, so it is less available to the ring and the group is only moderately activating. Bromination now gives mainly p-bromoacetanilide, and hydrolysis of the amide gives <b>p-bromoaniline</b>.</li>
  <li><b>Nitration:</b> direct nitration gives tarry oxidation products as well as nitro derivatives. In the strongly acidic mixture much of the aniline is protonated to the <b>anilinium ion</b>, which is <b>meta directing</b>, so a large amount of the meta product forms: about 51% p-, 47% m- and 2% o-nitroaniline. Protecting –NH₂ by acetylation, nitrating, then hydrolysing gives <b>p-nitroaniline</b> as the major product.</li>
  <li><b>Sulphonation:</b> aniline with conc. H₂SO₄ forms anilinium hydrogensulphate, which on heating at 453–473 K gives <b>sulphanilic acid</b> (p-aminobenzenesulphonic acid), mainly present as a <b>zwitterion</b>.</li>
  <li><b>No Friedel–Crafts reaction:</b> aniline is a base and forms a salt with the Lewis acid AlCl₃. Nitrogen gains a positive charge, which strongly deactivates the ring.</li>
</ul>
"""),
("Diazonium salts: preparation, stability and properties", """
<p>Diazonium salts have the general formula <b>R–N₂⁺X⁻</b> (X⁻ = Cl⁻, Br⁻, HSO₄⁻, BF₄⁻ …); the –N₂⁺ group is the <b>diazonium group</b>. C₆H₅N₂⁺Cl⁻ is <b>benzenediazonium chloride</b>. Aliphatic diazonium salts are highly unstable. <b>Arenediazonium salts</b> are stable for a short time in solution at low temperature. They are stabilised by <b>resonance</b>, because the positive charge is spread over the benzene ring.</p>
<p><b>Diazotisation:</b> aniline is treated with sodium nitrite and hydrochloric acid at <b>273–278 K</b>. Because the salt is unstable, it is not stored; it is <b>used immediately</b>.</p>
<p class="eq">C₆H₅NH₂ + NaNO₂ + 2HCl —(273–278 K)→ C₆H₅N₂⁺Cl⁻ + NaCl + 2H₂O</p>
<p>Benzenediazonium chloride is a <b>colourless crystalline solid</b>, readily soluble in water. It is stable in the cold but reacts with water when warmed, and decomposes easily when dry. <b>Benzenediazonium fluoroborate</b> is insoluble in water and stable at room temperature.</p>
"""),
("Reactions of diazonium salts: replacement of nitrogen", """
<p>N₂ is a very good leaving group (it escapes as a stable gas), so the diazonium group can be replaced by many atoms or groups (see the reaction map):</p>
<ul>
  <li><b>By Cl⁻, Br⁻, CN⁻:</b> with Cu(I) salts, CuCl/HCl, CuBr/HBr or CuCN/KCN — the <b>Sandmeyer reaction</b>. With <b>copper powder</b> and HCl or HBr, Cl or Br is introduced — the <b>Gatterman reaction</b>. Yields are usually better in the Sandmeyer reaction.</li>
  <li><b>By iodide:</b> treating the diazonium salt solution with <b>KI</b> gives iodobenzene. Direct iodination of benzene is difficult, so this is the usual method.</li>
  <li><b>By fluoride:</b> fluoroboric acid (HBF₄) precipitates the diazonium fluoroborate; heating it gives the aryl fluoride: Ar–N₂⁺BF₄⁻ → Ar–F + BF₃ + N₂.</li>
  <li><b>By H:</b> mild reducing agents, hypophosphorous acid (H₃PO₂) or ethanol, reduce the salt to the arene: ArN₂⁺Cl⁻ + H₃PO₂ + H₂O → ArH + N₂ + H₃PO₃ + HCl; ArN₂⁺Cl⁻ + CH₃CH₂OH → ArH + N₂ + CH₃CHO + HCl.</li>
  <li><b>By –OH:</b> when the solution is allowed to warm to about 283 K, the salt hydrolyses to <b>phenol</b>: ArN₂⁺Cl⁻ + H₂O → ArOH + N₂ + HCl.</li>
  <li><b>By –NO₂:</b> the diazonium fluoroborate heated with aqueous NaNO₂ in the presence of copper gives nitrobenzene: ArN₂⁺BF₄⁻ + NaNO₂ —(Cu, heat)→ ArNO₂ + NaBF₄ + N₂.</li>
</ul>
"""),
("Coupling reactions and importance in synthesis", """
<p>In <b>coupling reactions</b> the nitrogen atoms are <b>retained</b>. The diazonium ion is a weak electrophile and attacks the para position of a strongly activated ring, giving an <b>azo compound</b> (Ar–N=N–Ar′) with an extended conjugated system. These compounds are <b>coloured</b> and used as dyes. This is an electrophilic substitution.</p>
<p class="eq">C₆H₅N₂⁺Cl⁻ + C₆H₅OH —(OH⁻)→ p-HO–C₆H₄–N=N–C₆H₅ (orange) + Cl⁻ + H₂O</p>
<p class="eq">C₆H₅N₂⁺Cl⁻ + C₆H₅NH₂ —(H⁺)→ p-H₂N–C₆H₄–N=N–C₆H₅ (yellow) + HCl</p>
<p>The products are <b>p-hydroxyazobenzene</b> and <b>p-aminoazobenzene</b> (aniline yellow). Coupling with phenol is done in mildly alkaline solution and with aniline in mildly acidic solution.</p>
<p><b>Importance in synthesis:</b> diazonium salts are good intermediates for putting –F, –Cl, –Br, –I, –CN, –OH and –NO₂ on an aromatic ring. Aryl fluorides and iodides cannot be made by direct halogenation, and cyanobenzene cannot be made from chlorobenzene by nucleophilic substitution, but all of these are made easily from diazonium salts. Replacement by H also lets a –NH₂ group be used to direct substitution and then be removed.</p>
"""),
],
"diagrams": [
("structure", "Pyramidal structure of trimethylamine: an sp³ nitrogen with three C–N bonds and one unshared pair; the lone pair compresses the C–N–C angle to 108°.", """
<svg viewBox="0 0 600 290" role="img" aria-labelledby="t-am1" xmlns="http://www.w3.org/2000/svg">
<title id="t-am1">Pyramidal shape of trimethylamine with the lone pair on nitrogen</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="300" y="24" font-size="14" text-anchor="middle" font-weight="700">Pyramidal shape of an amine: trimethylamine, (CH₃)₃N</text>
<ellipse cx="200" cy="108" rx="15" ry="28" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.6"/>
<circle cx="195" cy="104" r="2.6" fill="#1d4ed8"/><circle cx="205" cy="104" r="2.6" fill="#1d4ed8"/>
<line x1="200" y1="150" x2="125" y2="205" stroke="#1f2937" stroke-width="2.4"/>
<line x1="200" y1="150" x2="275" y2="205" stroke="#1f2937" stroke-width="2.4"/>
<line x1="200" y1="150" x2="232" y2="232" stroke="#1f2937" stroke-width="2.2" stroke-dasharray="5 4"/>
<circle cx="200" cy="150" r="13" fill="#eef2ff" stroke="#1d4ed8" stroke-width="2"/>
<text x="200" y="155.5" font-size="15" text-anchor="middle" font-weight="700" fill="#1d4ed8">N</text>
<text x="118" y="222" font-size="15" text-anchor="end" font-weight="700">CH₃</text>
<text x="282" y="222" font-size="15" font-weight="700">CH₃</text>
<text x="240" y="250" font-size="15" font-weight="700">CH₃</text>
<path d="M175.8 167.7 A30 30 0 0 0 224.2 167.7" fill="none" stroke="#b45309" stroke-width="1.6"/>
<text x="190" y="198" font-size="13" text-anchor="middle" font-weight="700" fill="#b45309">108°</text>
<line x1="186" y1="96" x2="126" y2="74" stroke="#6b7280"/>
<text x="122" y="70" font-size="12.5" text-anchor="end">unshared</text>
<text x="122" y="85" font-size="12.5" text-anchor="end">electron pair</text>
<text x="340" y="94" font-size="13" font-weight="700">Key points</text>
<text x="340" y="118" font-size="12.5">• N is sp³ hybridised</text>
<text x="340" y="140" font-size="12.5">• three σ bonds + one lone pair</text>
<text x="340" y="162" font-size="12.5">• shape: pyramidal (like NH₃)</text>
<text x="340" y="184" font-size="12.5">• C–N–C angle 108°, less than</text>
<text x="352" y="202" font-size="12.5">109.5°: lone pair repels the</text>
<text x="352" y="220" font-size="12.5">bond pairs more strongly</text>
<text x="300" y="278" font-size="12" text-anchor="middle" fill="#4b5563">The dashed bond points away from the viewer.</text>
</g>
</svg>
"""),
("aniline-resonance", "Resonance in aniline: the lone pair on N is delocalised into the ring (structures III–V put negative charge at the ortho and para positions). This makes aniline a weak base and makes –NH₂ an ortho/para-directing, activating group.", """
<svg viewBox="0 0 600 430" role="img" aria-labelledby="t-am2" xmlns="http://www.w3.org/2000/svg">
<title id="t-am2">Five resonance structures of aniline</title>
<defs><marker id="ar-an" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="300" y="22" font-size="14" text-anchor="middle" font-weight="700">Resonance structures of aniline</text>
<polygon points="100.0,86.0 129.4,103.0 129.4,137.0 100.0,154.0 70.6,137.0 70.6,103.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<line x1="102.8" y1="95.1" x2="120.2" y2="105.1" stroke="#1f2937" stroke-width="2"/>
<line x1="120.2" y1="134.9" x2="102.8" y2="144.9" stroke="#1f2937" stroke-width="2"/>
<line x1="77.0" y1="130.1" x2="77.0" y2="109.9" stroke="#1f2937" stroke-width="2"/>
<line x1="100.0" y1="86.0" x2="100.0" y2="60.0" stroke="#1f2937" stroke-width="2"/>
<text x="100.0" y="55.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1d4ed8">N</text><text x="107.0" y="55.0" font-size="15" font-weight="700" fill="#1d4ed8">H₂</text><circle cx="97.0" cy="37.0" r="1.8" fill="#1d4ed8"/><circle cx="103.0" cy="37.0" r="1.8" fill="#1d4ed8"/>
<text x="100" y="184" font-size="13" text-anchor="middle" font-weight="700" fill="#4b5563">I</text>
<line x1="178" y1="120" x2="222" y2="120" stroke="#1f2937" stroke-width="1.6" marker-start="url(#ar-an)" marker-end="url(#ar-an)"/>
<polygon points="300.0,86.0 329.4,103.0 329.4,137.0 300.0,154.0 270.6,137.0 270.6,103.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<line x1="323.0" y1="109.9" x2="323.0" y2="130.1" stroke="#1f2937" stroke-width="2"/>
<line x1="297.2" y1="144.9" x2="279.8" y2="134.9" stroke="#1f2937" stroke-width="2"/>
<line x1="279.8" y1="105.1" x2="297.2" y2="95.1" stroke="#1f2937" stroke-width="2"/>
<line x1="300.0" y1="86.0" x2="300.0" y2="60.0" stroke="#1f2937" stroke-width="2"/>
<text x="300.0" y="55.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1d4ed8">N</text><text x="307.0" y="55.0" font-size="15" font-weight="700" fill="#1d4ed8">H₂</text><circle cx="297.0" cy="37.0" r="1.8" fill="#1d4ed8"/><circle cx="303.0" cy="37.0" r="1.8" fill="#1d4ed8"/>
<text x="300" y="184" font-size="13" text-anchor="middle" font-weight="700" fill="#4b5563">II</text>
<line x1="378" y1="120" x2="422" y2="120" stroke="#1f2937" stroke-width="1.6" marker-start="url(#ar-an)" marker-end="url(#ar-an)"/>
<polygon points="500.0,86.0 529.4,103.0 529.4,137.0 500.0,154.0 470.6,137.0 470.6,103.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<line x1="520.2" y1="134.9" x2="502.8" y2="144.9" stroke="#1f2937" stroke-width="2"/>
<line x1="477.0" y1="130.1" x2="477.0" y2="109.9" stroke="#1f2937" stroke-width="2"/>
<line x1="497.0" y1="86.0" x2="497.0" y2="60.0" stroke="#1f2937" stroke-width="2"/>
<line x1="503.0" y1="86.0" x2="503.0" y2="60.0" stroke="#1f2937" stroke-width="2"/>
<text x="500.0" y="55.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1d4ed8">N</text><text x="507.0" y="55.0" font-size="15" font-weight="700" fill="#1d4ed8">H₂</text><text x="490.0" y="44.0" font-size="14" text-anchor="middle" font-weight="700" fill="#b91c1c">+</text>
<text x="541.6" y="101.0" font-size="17" text-anchor="middle" font-weight="700" fill="#b91c1c">−</text>
<text x="500" y="184" font-size="13" text-anchor="middle" font-weight="700" fill="#4b5563">III</text>
<line x1="108" y1="290" x2="152" y2="290" stroke="#1f2937" stroke-width="1.6" marker-start="url(#ar-an)" marker-end="url(#ar-an)"/>
<polygon points="230.0,256.0 259.4,273.0 259.4,307.0 230.0,324.0 200.6,307.0 200.6,273.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<line x1="253.0" y1="279.9" x2="253.0" y2="300.1" stroke="#1f2937" stroke-width="2"/>
<line x1="207.0" y1="300.1" x2="207.0" y2="279.9" stroke="#1f2937" stroke-width="2"/>
<line x1="227.0" y1="256.0" x2="227.0" y2="230.0" stroke="#1f2937" stroke-width="2"/>
<line x1="233.0" y1="256.0" x2="233.0" y2="230.0" stroke="#1f2937" stroke-width="2"/>
<text x="230.0" y="225.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1d4ed8">N</text><text x="237.0" y="225.0" font-size="15" font-weight="700" fill="#1d4ed8">H₂</text><text x="220.0" y="214.0" font-size="14" text-anchor="middle" font-weight="700" fill="#b91c1c">+</text>
<text x="230.0" y="343.0" font-size="17" text-anchor="middle" font-weight="700" fill="#b91c1c">−</text>
<text x="230" y="368" font-size="13" text-anchor="middle" font-weight="700" fill="#4b5563">IV</text>
<line x1="308" y1="290" x2="352" y2="290" stroke="#1f2937" stroke-width="1.6" marker-start="url(#ar-an)" marker-end="url(#ar-an)"/>
<polygon points="430.0,256.0 459.4,273.0 459.4,307.0 430.0,324.0 400.6,307.0 400.6,273.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<line x1="453.0" y1="279.9" x2="453.0" y2="300.1" stroke="#1f2937" stroke-width="2"/>
<line x1="427.2" y1="314.9" x2="409.8" y2="304.9" stroke="#1f2937" stroke-width="2"/>
<line x1="427.0" y1="256.0" x2="427.0" y2="230.0" stroke="#1f2937" stroke-width="2"/>
<line x1="433.0" y1="256.0" x2="433.0" y2="230.0" stroke="#1f2937" stroke-width="2"/>
<text x="430.0" y="225.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1d4ed8">N</text><text x="437.0" y="225.0" font-size="15" font-weight="700" fill="#1d4ed8">H₂</text><text x="420.0" y="214.0" font-size="14" text-anchor="middle" font-weight="700" fill="#b91c1c">+</text>
<text x="388.4" y="271.0" font-size="17" text-anchor="middle" font-weight="700" fill="#b91c1c">−</text>
<text x="430" y="368" font-size="13" text-anchor="middle" font-weight="700" fill="#4b5563">V</text>
<text x="530" y="270" font-size="12" text-anchor="middle" fill="#b91c1c" font-weight="700">− charge at</text>
<text x="530" y="286" font-size="12" text-anchor="middle" fill="#b91c1c" font-weight="700">ortho / para</text>
<text x="530" y="302" font-size="12" text-anchor="middle" fill="#b91c1c" font-weight="700">positions</text>
<text x="300" y="398" font-size="12" text-anchor="middle" fill="#4b5563">Anilinium ion, C₆H₅NH₃⁺: no lone pair left, so only the two Kekulé structures (I, II).</text>
<text x="300" y="418" font-size="12" text-anchor="middle" fill="#4b5563">Protonation loses resonance stabilisation, so aniline (pKb 9.38) is a weaker base than NH₃ (4.75).</text>
</g>
</svg>
"""),
("hinsberg", "Hinsberg's test: benzenesulphonyl chloride separates 1°, 2° and 3° amines by whether a product forms and whether it dissolves in alkali.", """
<svg viewBox="0 0 680 370" role="img" aria-labelledby="t-am3" xmlns="http://www.w3.org/2000/svg">
<title id="t-am3">Flowchart of Hinsberg's test for primary, secondary and tertiary amines</title>
<defs><marker id="ar-hb" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937" text-anchor="middle">
<rect x="130" y="14" width="420" height="54" rx="8" fill="#eef2ff" stroke="#1d4ed8" stroke-width="1.8"/>
<text x="340" y="37" font-size="13.5" font-weight="700">Amine + benzenesulphonyl chloride, C₆H₅SO₂Cl</text>
<text x="340" y="56" font-size="12" fill="#4b5563">(Hinsberg's reagent)</text>
<path d="M340 68 L340 84 M120 84 L560 84" fill="none" stroke="#1f2937" stroke-width="1.6"/>
<line x1="120" y1="84" x2="120" y2="110" stroke="#1f2937" stroke-width="1.6" marker-end="url(#ar-hb)"/>
<line x1="340" y1="84" x2="340" y2="110" stroke="#1f2937" stroke-width="1.6" marker-end="url(#ar-hb)"/>
<line x1="560" y1="84" x2="560" y2="110" stroke="#1f2937" stroke-width="1.6" marker-end="url(#ar-hb)"/>
<rect x="20" y="112" width="200" height="88" rx="8" fill="#f8fafc" stroke="#3a4a63" stroke-width="1.5"/>
<text x="120" y="136" font-size="13" font-weight="700">Primary amine, RNH₂</text>
<text x="120" y="160" font-size="13" font-weight="700" fill="#1d4ed8">C₆H₅SO₂NHR</text>
<text x="120" y="182" font-size="11" fill="#4b5563">N-alkylbenzenesulphonamide</text>
<rect x="240" y="112" width="200" height="88" rx="8" fill="#f8fafc" stroke="#3a4a63" stroke-width="1.5"/>
<text x="340" y="136" font-size="13" font-weight="700">Secondary amine, R₂NH</text>
<text x="340" y="160" font-size="13" font-weight="700" fill="#1d4ed8">C₆H₅SO₂NR₂</text>
<text x="340" y="182" font-size="11" fill="#4b5563">N,N-dialkylbenzenesulphonamide</text>
<rect x="460" y="112" width="200" height="88" rx="8" fill="#f8fafc" stroke="#3a4a63" stroke-width="1.5"/>
<text x="560" y="136" font-size="13" font-weight="700">Tertiary amine, R₃N</text>
<text x="560" y="160" font-size="13" font-weight="700" fill="#b91c1c">no reaction</text>
<text x="560" y="182" font-size="11" fill="#4b5563">(no H on nitrogen)</text>
<line x1="120" y1="200" x2="120" y2="232" stroke="#1f2937" stroke-width="1.6" marker-end="url(#ar-hb)"/>
<line x1="340" y1="200" x2="340" y2="232" stroke="#1f2937" stroke-width="1.6" marker-end="url(#ar-hb)"/>
<line x1="560" y1="200" x2="560" y2="232" stroke="#1f2937" stroke-width="1.6" marker-end="url(#ar-hb)"/>
<text x="132" y="222" font-size="11" text-anchor="start" fill="#4b5563">+ KOH</text>
<text x="352" y="222" font-size="11" text-anchor="start" fill="#4b5563">+ KOH</text>
<rect x="20" y="234" width="200" height="86" rx="8" fill="#ecfdf5" stroke="#047857" stroke-width="1.6"/>
<text x="120" y="258" font-size="12.5" font-weight="700" fill="#047857">Dissolves in alkali</text>
<text x="120" y="280" font-size="11.5">H on N is acidic: the –SO₂–</text>
<text x="120" y="298" font-size="11.5">group pulls electrons strongly</text>
<rect x="240" y="234" width="200" height="86" rx="8" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.6"/>
<text x="340" y="258" font-size="12.5" font-weight="700" fill="#b91c1c">Insoluble in alkali</text>
<text x="340" y="280" font-size="11.5">no H on N, so the product</text>
<text x="340" y="298" font-size="11.5">has no acidic hydrogen</text>
<rect x="460" y="234" width="200" height="86" rx="8" fill="#f3f4f6" stroke="#6b7280" stroke-width="1.6"/>
<text x="560" y="258" font-size="12.5" font-weight="700" fill="#4b5563">Amine unchanged</text>
<text x="560" y="280" font-size="11.5">no sulphonamide forms</text>
<text x="560" y="298" font-size="11.5">(3° amines are not acylated)</text>
<text x="340" y="354" font-size="12" fill="#4b5563">p-Toluenesulphonyl chloride is now often used in place of benzenesulphonyl chloride.</text>
</g>
</svg>
"""),
("diazonium-map", "Reaction map of benzenediazonium chloride: made from aniline at 273–278 K, it gives aryl halides, nitrile, phenol, benzene and nitrobenzene with loss of N₂, and azo dyes by coupling, where N₂ is kept.", """
<svg viewBox="0 0 720 540" role="img" aria-labelledby="t-am4" xmlns="http://www.w3.org/2000/svg">
<title id="t-am4">Preparation and reactions of benzenediazonium chloride</title>
<defs><marker id="ar-dz" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<rect x="270" y="12" width="180" height="40" rx="8" fill="#f8fafc" stroke="#3a4a63" stroke-width="1.5"/>
<text x="360" y="37" font-size="14" text-anchor="middle" font-weight="700">C₆H₅NH₂ (aniline)</text>
<line x1="360" y1="52" x2="360" y2="94" stroke="#1f2937" stroke-width="1.8" marker-end="url(#ar-dz)"/>
<text x="372" y="70" font-size="12" font-weight="700" fill="#b45309">NaNO₂ + HCl</text>
<text x="372" y="86" font-size="12" fill="#b45309">273–278 K (diazotisation)</text>
<rect x="225" y="96" width="270" height="52" rx="10" fill="#eef2ff" stroke="#1d4ed8" stroke-width="2.2"/>
<text x="360" y="119" font-size="15" text-anchor="middle" font-weight="700" fill="#1d4ed8">C₆H₅N₂⁺Cl⁻</text>
<text x="360" y="139" font-size="12" text-anchor="middle">benzenediazonium chloride</text>
<line x1="360" y1="148" x2="360" y2="452" stroke="#1f2937" stroke-width="1.8"/>
<!-- left column -->
<g font-size="11.5">
<rect x="20" y="170" width="310" height="52" rx="7" fill="#fff" stroke="#3a4a63" stroke-width="1.3"/>
<text x="32" y="190" fill="#b45309">CuCl/HCl (Sandmeyer) or Cu/HCl (Gatterman)</text>
<text x="32" y="211" font-size="13.5" font-weight="700">C₆H₅Cl  chlorobenzene</text>
<rect x="20" y="234" width="310" height="52" rx="7" fill="#fff" stroke="#3a4a63" stroke-width="1.3"/>
<text x="32" y="254" fill="#b45309">CuBr/HBr (Sandmeyer) or Cu/HBr (Gatterman)</text>
<text x="32" y="275" font-size="13.5" font-weight="700">C₆H₅Br  bromobenzene</text>
<rect x="20" y="298" width="310" height="52" rx="7" fill="#fff" stroke="#3a4a63" stroke-width="1.3"/>
<text x="32" y="318" fill="#b45309">CuCN/KCN (Sandmeyer)</text>
<text x="32" y="339" font-size="13.5" font-weight="700">C₆H₅CN  benzonitrile</text>
<rect x="20" y="362" width="310" height="52" rx="7" fill="#fff" stroke="#3a4a63" stroke-width="1.3"/>
<text x="32" y="382" fill="#b45309">KI (aq)</text>
<text x="32" y="403" font-size="13.5" font-weight="700">C₆H₅I  iodobenzene</text>
<rect x="20" y="426" width="310" height="52" rx="7" fill="#fff" stroke="#3a4a63" stroke-width="1.3"/>
<text x="32" y="446" fill="#b45309">HBF₄ → C₆H₅N₂⁺BF₄⁻, then heat</text>
<text x="32" y="467" font-size="13.5" font-weight="700">C₆H₅F  fluorobenzene (+ BF₃ + N₂)</text>
</g>
<!-- right column -->
<g font-size="11.5">
<rect x="390" y="170" width="310" height="52" rx="7" fill="#fff" stroke="#3a4a63" stroke-width="1.3"/>
<text x="402" y="190" fill="#b45309">H₃PO₂ + H₂O, or CH₃CH₂OH (mild reduction)</text>
<text x="402" y="211" font-size="13.5" font-weight="700">C₆H₆  benzene</text>
<rect x="390" y="234" width="310" height="52" rx="7" fill="#fff" stroke="#3a4a63" stroke-width="1.3"/>
<text x="402" y="254" fill="#b45309">H₂O, warmed to about 283 K</text>
<text x="402" y="275" font-size="13.5" font-weight="700">C₆H₅OH  phenol</text>
<rect x="390" y="298" width="310" height="52" rx="7" fill="#fff" stroke="#3a4a63" stroke-width="1.3"/>
<text x="402" y="318" fill="#b45309">via C₆H₅N₂⁺BF₄⁻ + aq. NaNO₂, Cu, heat</text>
<text x="402" y="339" font-size="13.5" font-weight="700">C₆H₅NO₂  nitrobenzene</text>
<rect x="390" y="362" width="310" height="52" rx="7" fill="#f0fdf4" stroke="#047857" stroke-width="1.8"/>
<text x="402" y="382" fill="#047857">phenol, mildly alkaline (OH⁻) — coupling</text>
<text x="402" y="403" font-size="13.5" font-weight="700">p-hydroxyazobenzene (orange)</text>
<rect x="390" y="426" width="310" height="52" rx="7" fill="#f0fdf4" stroke="#047857" stroke-width="1.8"/>
<text x="402" y="446" fill="#047857">aniline, mildly acidic (H⁺) — coupling</text>
<text x="402" y="467" font-size="13.5" font-weight="700">p-aminoazobenzene (yellow)</text>
</g>
<!-- connectors -->
<g stroke="#1f2937" stroke-width="1.6">
<line x1="360" y1="196" x2="332" y2="196" marker-end="url(#ar-dz)"/><line x1="360" y1="196" x2="388" y2="196" marker-end="url(#ar-dz)"/>
<line x1="360" y1="260" x2="332" y2="260" marker-end="url(#ar-dz)"/><line x1="360" y1="260" x2="388" y2="260" marker-end="url(#ar-dz)"/>
<line x1="360" y1="324" x2="332" y2="324" marker-end="url(#ar-dz)"/><line x1="360" y1="324" x2="388" y2="324" marker-end="url(#ar-dz)"/>
<line x1="360" y1="388" x2="332" y2="388" marker-end="url(#ar-dz)"/><line x1="360" y1="388" x2="388" y2="388" marker-end="url(#ar-dz)"/>
<line x1="360" y1="452" x2="332" y2="452" marker-end="url(#ar-dz)"/><line x1="360" y1="452" x2="388" y2="452" marker-end="url(#ar-dz)"/>
</g>
<circle cx="360" cy="196" r="4" fill="#1f2937"/><circle cx="360" cy="260" r="4" fill="#1f2937"/><circle cx="360" cy="324" r="4" fill="#1f2937"/><circle cx="360" cy="388" r="4" fill="#1f2937"/><circle cx="360" cy="452" r="4" fill="#1f2937"/>
<text x="360" y="506" font-size="12" text-anchor="middle" fill="#4b5563">Black boxes: –N₂⁺ is replaced and N₂ gas escapes.</text>
<text x="360" y="526" font-size="12" text-anchor="middle" fill="#047857">Green boxes: coupling — both N atoms are kept as –N=N– (azo dyes).</text>
</g>
</svg>
"""),
("acetylation", "Controlling the reactivity of aniline: bromine water gives 2,4,6-tribromoaniline at once, but acetylation first gives the monosubstituted p-bromoaniline. The same route gives p-nitroaniline.", """
<svg viewBox="0 0 710 280" role="img" aria-labelledby="t-am5" xmlns="http://www.w3.org/2000/svg">
<title id="t-am5">Direct bromination of aniline compared with bromination after protecting the amino group by acetylation</title>
<defs><marker id="ar-ac" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937" text-anchor="middle">
<rect x="20" y="40" width="150" height="56" rx="8" fill="#eef2ff" stroke="#1d4ed8" stroke-width="1.8"/>
<text x="95" y="64" font-size="13.5" font-weight="700">C₆H₅NH₂</text><text x="95" y="83" font-size="12">aniline</text>
<rect x="280" y="40" width="150" height="56" rx="8" fill="#f8fafc" stroke="#3a4a63" stroke-width="1.5"/>
<text x="355" y="64" font-size="13.5" font-weight="700">C₆H₅NHCOCH₃</text><text x="355" y="83" font-size="12">acetanilide</text>
<rect x="540" y="40" width="150" height="56" rx="8" fill="#f8fafc" stroke="#3a4a63" stroke-width="1.5"/>
<text x="615" y="64" font-size="13" font-weight="700">p-bromoacetanilide</text><text x="615" y="83" font-size="12">(major product)</text>
<line x1="170" y1="68" x2="278" y2="68" stroke="#1f2937" stroke-width="1.8" marker-end="url(#ar-ac)"/>
<text x="224" y="50" font-size="11.5" fill="#b45309" font-weight="700">(CH₃CO)₂O</text><text x="224" y="86" font-size="11.5" fill="#b45309">pyridine</text>
<line x1="430" y1="68" x2="538" y2="68" stroke="#1f2937" stroke-width="1.8" marker-end="url(#ar-ac)"/>
<text x="484" y="50" font-size="11.5" fill="#b45309" font-weight="700">Br₂</text><text x="484" y="86" font-size="11.5" fill="#b45309">CH₃COOH</text>
<line x1="95" y1="96" x2="95" y2="178" stroke="#1f2937" stroke-width="1.8" marker-end="url(#ar-ac)"/>
<text x="103" y="132" font-size="11.5" fill="#b45309" text-anchor="start" font-weight="700">Br₂ water</text><text x="103" y="148" font-size="11.5" fill="#b45309" text-anchor="start">room temp.</text>
<line x1="615" y1="96" x2="615" y2="178" stroke="#1f2937" stroke-width="1.8" marker-end="url(#ar-ac)"/>
<text x="607" y="132" font-size="11.5" fill="#b45309" text-anchor="end" font-weight="700">hydrolysis</text><text x="607" y="148" font-size="11.5" fill="#b45309" text-anchor="end">(H⁺ or OH⁻)</text>
<rect x="10" y="180" width="170" height="56" rx="8" fill="#fef2f2" stroke="#b91c1c" stroke-width="1.6"/>
<text x="95" y="204" font-size="13" font-weight="700">2,4,6-tribromoaniline</text><text x="95" y="223" font-size="12">white precipitate</text>
<rect x="540" y="180" width="150" height="56" rx="8" fill="#ecfdf5" stroke="#047857" stroke-width="1.8"/>
<text x="615" y="204" font-size="13.5" font-weight="700">p-bromoaniline</text><text x="615" y="223" font-size="12">monosubstituted</text>
<text x="355" y="22" font-size="14" font-weight="700">Protecting –NH₂ by acetylation</text>
<text x="355" y="168" font-size="12" fill="#4b5563">In –NHCOCH₃ the N lone pair is also</text>
<text x="355" y="185" font-size="12" fill="#4b5563">shared with C=O, so the ring is less</text>
<text x="355" y="202" font-size="12" fill="#4b5563">activated and only one Br enters (para).</text>
<text x="355" y="266" font-size="12" fill="#4b5563">Nitration by the same route (acetylate → HNO₃/H₂SO₄ → hydrolyse) gives p-nitroaniline.</text>
</g>
</svg>
"""),
],
"formulas": [
("Reduction of nitro compounds", "ArNO₂ + H₂ (Ni/Pd/Pt) or Sn/HCl, Fe/HCl → ArNH₂", "C₆H₅NO₂ → C₆H₅NH₂ (Fe scrap + HCl industrially)"),
("Ammonolysis", "RX + NH₃ (ethanolic, sealed tube, 373 K) → RNH₃⁺X⁻ → 1°, 2°, 3°, R₄N⁺X⁻", "excess NH₃ favours RNH₂; RI > RBr > RCl"),
("Reduction of nitriles / amides", "R–CN or R–CONH₂ + LiAlH₄ (then H₂O) → R–CH₂NH₂", "CH₃Br → CH₃CN → CH₃CH₂NH₂ (ascent by one carbon)"),
("Gabriel phthalimide synthesis", "phthalimide → (KOH) → (RX) → N-alkylphthalimide → (NaOH, aq) → RNH₂", "pure 1° aliphatic amines only; not aniline"),
("Hoffmann bromamide degradation", "RCONH₂ + Br₂ + 4NaOH → RNH₂ + Na₂CO₃ + 2NaBr + 2H₂O", "CH₃CONH₂ → CH₃NH₂ (one C fewer)"),
("Basic strength", "R–NH₂ + H₂O ⇌ R–NH₃⁺ + OH⁻; smaller pKb = stronger base", "aqueous: (C₂H₅)₂NH > (C₂H₅)₃N > C₂H₅NH₂ > NH₃ > C₆H₅NH₂"),
("Carbylamine test (1° amines)", "RNH₂ + CHCl₃ + 3KOH (heat) → RNC + 3KCl + 3H₂O", "C₆H₅NH₂ → C₆H₅NC (foul smell)"),
("1° aliphatic amine + HNO₂", "RNH₂ + NaNO₂ + HCl → ROH + N₂↑ + NaCl + H₂O", "C₂H₅NH₂ → C₂H₅OH, effervescence of N₂"),
("Hinsberg test", "C₆H₅SO₂Cl + 1° → soluble in alkali; + 2° → insoluble; 3° no reaction", "C₆H₅SO₂NHC₂H₅ dissolves in KOH"),
("Acylation", "RNH₂ + R′COCl (pyridine) → RNHCOR′ + HCl", "C₆H₅NH₂ + (CH₃CO)₂O → acetanilide"),
("Bromination of aniline", "C₆H₅NH₂ + 3Br₂ (aq) → 2,4,6-Br₃C₆H₂NH₂ + 3HBr", "white precipitate; acetylate first for p-bromoaniline"),
("Diazotisation", "ArNH₂ + NaNO₂ + 2HCl (273–278 K) → ArN₂⁺Cl⁻ + NaCl + 2H₂O", "C₆H₅NH₂ → C₆H₅N₂⁺Cl⁻"),
("Sandmeyer / Gatterman", "ArN₂⁺Cl⁻ + CuX/HX → ArX + N₂ (X = Cl, Br; CuCN/KCN for CN) / Cu + HX → ArX", "→ C₆H₅Cl, C₆H₅Br, C₆H₅CN"),
("Other replacements", "KI → ArI; HBF₄ then heat → ArF; H₃PO₂ or C₂H₅OH → ArH; H₂O (283 K) → ArOH", "C₆H₅N₂⁺Cl⁻ + KI → C₆H₅I + KCl + N₂"),
("Coupling reactions", "ArN₂⁺ + phenol (OH⁻) or aniline (H⁺) → para azo compound", "p-hydroxyazobenzene (orange), p-aminoazobenzene (yellow)"),
],
"worked": [
("Arrange in increasing order of basic strength in aqueous solution and justify: C₆H₅NH₂, C₂H₅NH₂, (C₂H₅)₂NH, NH₃. (2 marks)", """
<ol>
<li>pKb values: C₆H₅NH₂ 9.38, NH₃ 4.75, C₂H₅NH₂ 3.29, (C₂H₅)₂NH 3.00. A smaller pKb means a stronger base.</li>
<li>Order: <b>C₆H₅NH₂ &lt; NH₃ &lt; C₂H₅NH₂ &lt; (C₂H₅)₂NH</b>.</li>
<li>Ethyl groups release electrons (+I), so the ethylamines are stronger than NH₃. In water, the diethylammonium ion is still well solvated and has a greater +I effect, so the 2° amine is the strongest here. In aniline the lone pair is delocalised into the ring, so it is the weakest base.</li>
</ol>
"""),
("Methylamine in water reacts with ferric chloride to give a precipitate of ferric hydroxide. Explain with equations. (2 marks)", """
<ol>
<li>Methylamine is a stronger base than water. It accepts a proton from water and releases OH⁻ ions: CH₃NH₂ + H₂O ⇌ CH₃NH₃⁺ + OH⁻.</li>
<li>The OH⁻ ions precipitate Fe³⁺ as brown hydrated ferric oxide: <b>FeCl₃ + 3OH⁻ → Fe(OH)₃↓ + 3Cl⁻</b>.</li>
</ol>
"""),
("Give one chemical test to distinguish between each pair: (i) methanamine and N-methylmethanamine (ii) ethanamine and aniline (iii) aniline and N-methylaniline. (3 marks)", """
<ol>
<li>(i) <b>Carbylamine test:</b> heat with CHCl₃ and ethanolic KOH. Methanamine (1°) gives a foul-smelling isocyanide, CH₃NC; N-methylmethanamine (2°) does not.</li>
<li>(ii) <b>Azo dye test:</b> treat with NaNO₂ + HCl at 273–278 K, then add alkaline 2-naphthol (β-naphthol). Aniline forms benzenediazonium chloride, which couples to give an <b>orange-red dye</b>. Ethanamine gives an unstable diazonium salt that decomposes at once with effervescence of N₂ (forming ethanol), so no dye forms.</li>
<li>(iii) <b>Carbylamine test:</b> aniline (1°) gives foul-smelling phenyl isocyanide, C₆H₅NC; N-methylaniline (2°) does not. (Hinsberg's test also works: aniline's sulphonamide dissolves in KOH, but N-methylaniline's does not.)</li>
</ol>
"""),
("How will you convert: (i) nitrobenzene into benzoic acid (ii) aniline into 2,4,6-tribromofluorobenzene (iii) benzene into m-bromophenol? (3 marks)", """
<ol>
<li>(i) C₆H₅NO₂ —(Sn/HCl)→ C₆H₅NH₂ —(NaNO₂ + HCl, 273–278 K)→ C₆H₅N₂⁺Cl⁻ —(CuCN/KCN)→ C₆H₅CN —(H₃O⁺, heat)→ <b>C₆H₅COOH</b>.</li>
<li>(ii) C₆H₅NH₂ —(Br₂ water)→ 2,4,6-tribromoaniline —(NaNO₂ + HCl, 273–278 K)→ 2,4,6-tribromobenzenediazonium chloride —(HBF₄)→ diazonium fluoroborate —(heat)→ <b>2,4,6-tribromofluorobenzene</b> + BF₃ + N₂.</li>
<li>(iii) C₆H₆ —(conc. HNO₃ + conc. H₂SO₄)→ C₆H₅NO₂ —(Br₂/FeBr₃; –NO₂ is meta directing)→ m-bromonitrobenzene —(Sn/HCl)→ m-bromoaniline —(NaNO₂ + HCl, 273–278 K)→ diazonium salt —(H₂O, warm)→ <b>m-bromophenol</b>.</li>
</ol>
"""),
("Account for the following: (i) Aniline does not undergo the Friedel–Crafts reaction. (ii) Arenediazonium salts are more stable than alkanediazonium salts. (iii) Aniline cannot be prepared by Gabriel phthalimide synthesis. (3 marks)", """
<ol>
<li>(i) Aniline is a Lewis base and forms a salt with the Lewis acid AlCl₃ used as catalyst. Nitrogen then carries a positive charge, which strongly deactivates the ring towards electrophiles.</li>
<li>(ii) In the arenediazonium ion the positive charge is delocalised over the benzene ring by <b>resonance</b>. An alkanediazonium ion has no such stabilisation and loses N₂ at once.</li>
<li>(iii) Gabriel synthesis needs the phthalimide anion to displace a halide by nucleophilic substitution. Aryl halides do not undergo this substitution (partial double-bond character of C–X), so aniline cannot be made this way.</li>
</ol>
"""),
("An aromatic compound A (C₇H₇NO), on heating with Br₂ and NaOH, gives B (C₆H₇N). B reacts with NaNO₂ and HCl at 273–278 K to give C. On warming in water, C gives D (C₆H₆O), and with KI it gives E. B, heated with chloroform and ethanolic KOH, gives a foul-smelling compound F. Identify A to F and write the equations. (5 marks)", """
<ol>
<li>A loses one carbon with Br₂/NaOH, so this is the <b>Hoffmann bromamide degradation</b> of an amide: <b>A = benzamide, C₆H₅CONH₂</b> (C₇H₇NO). C₆H₅CONH₂ + Br₂ + 4NaOH → C₆H₅NH₂ + Na₂CO₃ + 2NaBr + 2H₂O.</li>
<li><b>B = aniline, C₆H₅NH₂</b> (C₆H₇N).</li>
<li>Diazotisation: C₆H₅NH₂ + NaNO₂ + 2HCl → C₆H₅N₂⁺Cl⁻ + NaCl + 2H₂O; <b>C = benzenediazonium chloride</b>.</li>
<li>C₆H₅N₂⁺Cl⁻ + H₂O (warm) → C₆H₅OH + N₂ + HCl; <b>D = phenol</b> (C₆H₆O).</li>
<li>C₆H₅N₂⁺Cl⁻ + KI → C₆H₅I + KCl + N₂; <b>E = iodobenzene</b>.</li>
<li>Carbylamine reaction: C₆H₅NH₂ + CHCl₃ + 3KOH → C₆H₅NC + 3KCl + 3H₂O; <b>F = phenyl isocyanide</b> (foul smell).</li>
</ol>
"""),
("(a) Describe Hinsberg's test to distinguish primary, secondary and tertiary amines, with equations. (b) Although –NH₂ is an ortho/para-directing group, nitration of aniline gives a substantial amount of m-nitroaniline. Explain, and state how p-nitroaniline is obtained as the major product. (5 marks)", """
<ol>
<li>(a) Shake the amine with benzenesulphonyl chloride, C₆H₅SO₂Cl (Hinsberg's reagent), then add KOH solution.</li>
<li>1° amine: C₆H₅SO₂Cl + H–NHR → C₆H₅SO₂NHR + HCl. The H on N is acidic because the sulphonyl group strongly withdraws electrons, so the sulphonamide <b>dissolves in alkali</b>.</li>
<li>2° amine: C₆H₅SO₂Cl + H–NR₂ → C₆H₅SO₂NR₂ + HCl. There is no H on N, so the product is <b>insoluble in alkali</b>.</li>
<li>3° amine: no H on N, so <b>no reaction</b> takes place.</li>
<li>(b) The nitrating mixture is strongly acidic, so much of the aniline is protonated to the <b>anilinium ion, C₆H₅NH₃⁺</b>. This group has no lone pair, withdraws electrons and is <b>meta directing</b>. The products are about 51% para, 47% meta and 2% ortho, together with tarry oxidation products.</li>
<li>To get p-nitroaniline, protect –NH₂ by acetylation with (CH₃CO)₂O/pyridine to give acetanilide. Nitrate it with HNO₃/H₂SO₄ to give mainly p-nitroacetanilide, then hydrolyse with acid or alkali to give <b>p-nitroaniline</b>.</li>
</ol>
"""),
("Arrange in increasing order of boiling point and explain: C₂H₅OH, (CH₃)₂NH, C₂H₅NH₂. (2 marks)", """
<ol>
<li>All three have similar molar mass (45–46 g mol⁻¹), so hydrogen bonding decides the order.</li>
<li>(CH₃)₂NH (2°) has one H on N and forms fewer hydrogen bonds than C₂H₅NH₂ (1°, two H on N). O is more electronegative than N, so O–H···O hydrogen bonds in ethanol are the strongest.</li>
<li>Order: <b>(CH₃)₂NH &lt; C₂H₅NH₂ &lt; C₂H₅OH</b>.</li>
</ol>
"""),
],
"mistakes": [
("Using the gas-phase order in water", "“In water, (CH₃)₃N is the strongest base because it has the most +I groups.”", "In water, solvation and steric effects also count: (CH₃)₂NH > CH₃NH₂ > (CH₃)₃N > NH₃ and (C₂H₅)₂NH > (C₂H₅)₃N > C₂H₅NH₂ > NH₃."),
("Calling benzylamine an arylamine", "“C₆H₅CH₂NH₂ is weaker than NH₃ like aniline.”", "N is on CH₂, not on the ring: benzylamine is aliphatic (pKb 4.70), much stronger than aniline (9.38)."),
("Wrong carbon count", "“Hoffmann degradation of CH₃CONH₂ gives C₂H₅NH₂.”", "Hoffmann removes one carbon: CH₃CONH₂ → CH₃NH₂. Nitrile reduction adds one: CH₃CN → CH₃CH₂NH₂."),
("Gabriel synthesis for aniline", "“C₆H₅Cl + potassium phthalimide → aniline.”", "Aryl halides do not undergo this nucleophilic substitution; Gabriel gives only 1° aliphatic amines."),
("Carbylamine test for all amines", "“(CH₃)₂NH gives an isocyanide with CHCl₃/KOH.”", "Only primary amines (aliphatic or aromatic) give isocyanides; 2° and 3° amines do not."),
("Expecting monobromination", "“Aniline + Br₂ water → p-bromoaniline.”", "It gives 2,4,6-tribromoaniline at once; acetylate first, brominate, then hydrolyse to get p-bromoaniline."),
("Mixing up Sandmeyer and Gatterman", "“Sandmeyer: Cu powder/HCl.”", "Sandmeyer uses Cu(I) salts (CuCl/HCl, CuBr/HBr, CuCN/KCN); Gatterman uses copper powder with HCl or HBr."),
],
"revision": [
"Amine N is sp³ with one lone pair; shape pyramidal; C–N–C angle in (CH₃)₃N is 108°.",
"1° RNH₂, 2° R₂NH, 3° R₃N; arylamine only if N is on the ring (benzylamine is aliphatic).",
"IUPAC: alkanamine; N-prefix for groups on N — CH₃NHC₂H₅ = N-methylethanamine; aniline = benzenamine.",
"Nitro → amine: H₂/Ni, Sn/HCl, Fe/HCl (Fe scrap + HCl industrially, little acid needed).",
"Ammonolysis gives a mixture (1°, 2°, 3°, quaternary salt); excess NH₃ favours 1°.",
"Gabriel: pure 1° aliphatic amines only. Hoffmann bromamide: one carbon fewer. Nitrile reduction: one carbon more.",
"Isomeric amines: boiling point 1° > 2° > 3°; amines boil lower than comparable alcohols.",
"Smaller pKb = stronger base; aniline 9.38, NH₃ 4.75, (C₂H₅)₂NH 3.00.",
"Gas phase: 3° > 2° > 1° > NH₃. Water: (C₂H₅)₂NH > (C₂H₅)₃N > C₂H₅NH₂; (CH₃)₂NH > CH₃NH₂ > (CH₃)₃N.",
"Aniline is a weak base: lone pair delocalised (5 resonance forms vs 2 for anilinium).",
"Carbylamine test (CHCl₃ + alc. KOH, foul isocyanide) = 1° amines only.",
"Hinsberg: 1° product soluble in alkali, 2° insoluble, 3° no reaction.",
"Aniline + Br₂ water → 2,4,6-tribromoaniline (white ppt); nitration gives ~47% meta (anilinium ion); no Friedel–Crafts.",
"Diazotisation: NaNO₂ + HCl at 273–278 K; arenediazonium ion stabilised by resonance; use at once.",
"Sandmeyer CuCl/CuBr/CuCN; Gatterman Cu + HX; KI → ArI; HBF₄/heat → ArF; H₃PO₂ or ethanol → ArH; warm water → phenol.",
"Coupling: phenol (alkaline) → p-hydroxyazobenzene, orange; aniline (acidic) → p-aminoazobenzene, yellow.",
],
"practice": [
("cbse-class-12-chemistry-mock-papers.html", "Class 12 Chemistry mock papers"),
("virtual-labs/chemistry/40-organic-functional-group-identifier.html", "Organic functional group identifier virtual lab (carbylamine and azo dye tests for amines)"),
("formula-board/", "Formula Board revision cards"),
],
}
