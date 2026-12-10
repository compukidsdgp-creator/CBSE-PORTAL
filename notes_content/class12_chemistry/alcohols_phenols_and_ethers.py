"""Class 12 Chemistry — Chapter 7: Alcohols, Phenols and Ethers (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "alcohols-phenols-and-ethers",
"class": "12", "subject": "Chemistry", "subject_slug": "chemistry", "number": 7,
"title": "Alcohols, Phenols and Ethers",
"status": "draft",
"updated": "2026-12-10",
"unit": "Unit 7 · Alcohols, Phenols and Ethers",
"description": "CBSE Class 12 Chemistry Chapter 7 notes: classification, IUPAC names, structure, preparation and properties of alcohols, phenols and ethers — acidity of phenol, Lucas test, dehydration mechanism, Kolbe and Reimer–Tiemann reactions, Williamson synthesis and cleavage of ethers — with diagrams, worked board answers and common mistakes.",

"glance": """
<p>Alcohols and phenols carry an –OH group, on an sp³ carbon in alcohols and directly on a benzene ring in phenols; ethers have an oxygen joining two carbon groups (R–O–R′). The chapter carries about 6 marks and examiners love the <b>why</b> questions: why phenol is acidic but ethanol hardly is, why alcohols boil so much higher than ethers, why anisole with HI gives phenol and not iodobenzene. Expect name reactions, mechanisms and two- or three-step conversions.</p>
<ul>
<li>Mechanisms: acid-catalysed hydration of alkenes, dehydration of ethanol, and the SN2/SN1 cleavage of ethers by HI.</li>
<li>Acidity order of phenols with –NO₂ / –CH₃ groups, explained by resonance of the phenoxide ion.</li>
<li>Name reactions: Kolbe, Reimer–Tiemann, Williamson synthesis, cumene process, hydroboration–oxidation.</li>
<li>Distinguishing tests: Lucas test (1°/2°/3° alcohols), FeCl₃ and bromine water for phenol.</li>
<li>Products of oxidation (PCC, CrO₃, hot Cu) and of Grignard reagents with HCHO, RCHO and ketones.</li>
</ul>
""",

"concepts": [
("Classification", """
<p>Compounds are first sorted by the number of –OH groups: <b>monohydric</b> (one –OH, e.g. ethanol), <b>dihydric</b> (two, e.g. ethane-1,2-diol) and <b>trihydric</b> (three, e.g. glycerol). Monohydric alcohols are then classed by the hybridisation of the carbon that carries the –OH.</p>
<ul>
<li><b>C(sp³)–OH:</b> <b>primary (1°)</b>, <b>secondary (2°)</b> or <b>tertiary (3°)</b> according to whether the carbinol carbon is bonded to one, two or three other carbons; <b>allylic</b> alcohols have –OH on the carbon next to a C=C (CH₂=CH–CH₂OH); <b>benzylic</b> alcohols have –OH on a carbon next to a benzene ring (C₆H₅CH₂OH).</li>
<li><b>C(sp²)–OH:</b> <b>vinylic</b> alcohols (–OH on a doubly bonded carbon, CH₂=CH–OH) and <b>phenols</b> (–OH directly on an aromatic ring).</li>
</ul>
<p>Ethers are <b>symmetrical</b> (C₂H₅OC₂H₅) or <b>unsymmetrical</b> (CH₃OC₂H₅, C₆H₅OCH₃).</p>
"""),
("Nomenclature", """
<p><b>Alcohols:</b> the IUPAC name replaces the final ‘e’ of the parent alkane by <b>‘ol’</b>, and the chain is numbered so that the carbon bearing –OH gets the lowest locant. CH₃CH₂CH₂OH is propan-1-ol, (CH₃)₂CHOH is propan-2-ol (isopropyl alcohol), (CH₃)₃COH is 2-methylpropan-2-ol (tert-butyl alcohol). With more than one –OH the ‘e’ is kept and di-/tri- added: HOCH₂CH₂OH is ethane-1,2-diol (glycol), HOCH₂CH(OH)CH₂OH is propane-1,2,3-triol (glycerol).</p>
<p><b>Phenols:</b> C₆H₅OH is phenol; methylphenols are cresols. The benzenediols are <b>catechol</b> (benzene-1,2-diol), <b>resorcinol</b> (benzene-1,3-diol) and <b>hydroquinone</b> or quinol (benzene-1,4-diol).</p>
<p><b>Ethers:</b> common names list the two groups alphabetically plus ‘ether’ (ethyl methyl ether); IUPAC treats the <b>smaller group with its oxygen as an alkoxy substituent</b> on the larger hydrocarbon. CH₃OCH₃ is methoxymethane, C₂H₅OC₂H₅ ethoxyethane, CH₃OCH₂CH₂CH₃ 1-methoxypropane, C₆H₅OCH₃ methoxybenzene (anisole) and C₆H₅OC₂H₅ ethoxybenzene (phenetole).</p>
"""),
("Structures of the functional groups", """
<p>In all three classes the oxygen is <b>sp³ hybridised</b> and carries two lone pairs, so the molecules are bent at oxygen. In <b>methanol</b> the C–O–H angle is <b>108.9°</b>, slightly below the tetrahedral 109.5° because the lone pairs repel the bond pairs more strongly. In <b>phenol</b> the C–O bond (<b>136 pm</b>) is shorter than in methanol (<b>142 pm</b>) because the ring carbon is sp² and an oxygen lone pair is conjugated with the ring, giving partial double-bond character. In <b>ethers</b> the C–O–C angle is <b>111.7°</b> in methoxymethane, <i>larger</i> than tetrahedral, because the two bulky alkyl groups repel each other; the C–O bond length (141 pm) is close to that in alcohols.</p>
"""),
("Preparation of alcohols", """
<p><b>1. From alkenes — acid-catalysed hydration.</b> Alkenes add water in the presence of an acid catalyst; with unsymmetrical alkenes the addition follows <b>Markovnikov's rule</b>.</p>
<p class="eq">CH₃–CH=CH₂ + H₂O (H⁺) → CH₃–CH(OH)–CH₃ (propan-2-ol)</p>
<p><i>Mechanism:</i> (i) H₃O⁺ protonates the alkene to give the more stable carbocation; (ii) water attacks the carbocation, giving a protonated alcohol; (iii) water removes a proton, regenerating H₃O⁺.</p>
<p><b>2. Hydroboration–oxidation.</b> Diborane (B₂H₆, written (BH₃)₂) adds across the double bond, boron going to the carbon with more hydrogen atoms; the trialkylborane is then oxidised by H₂O₂ in aqueous NaOH.</p>
<p class="eq">CH₃CH=CH₂ + (H–BH₂)₂ (in ether) → CH₃CH₂CH₂–BH₂ → … → (CH₃CH₂CH₂)₃B</p>
<p class="eq">(CH₃CH₂CH₂)₃B + 3H₂O₂ (aq NaOH) → 3CH₃CH₂CH₂OH + B(OH)₃</p>
<p>The –OH ends up on the less substituted carbon: the product looks like <b>anti-Markovnikov</b> addition of water.</p>
<p><b>3. Reduction of aldehydes and ketones.</b> With H₂ over finely divided Pt, Pd or Ni, or with sodium borohydride (NaBH₄) or lithium aluminium hydride (LiAlH₄): <b>aldehydes give 1° alcohols, ketones give 2° alcohols</b> (RCHO → RCH₂OH; RCOR′ → RCH(OH)R′).</p>
<p><b>4. Reduction of carboxylic acids and esters.</b> LiAlH₄ reduces acids to 1° alcohols (RCOOH → RCH₂OH); being expensive, industry instead hydrogenates the esters catalytically.</p>
<p><b>5. From Grignard reagents.</b> RMgX adds to the C=O of an aldehyde or ketone; the adduct is hydrolysed with dilute acid.</p>
<p class="eq">&gt;C=O + RMgX → &gt;C(R)–OMgX → (H₂O) → &gt;C(R)–OH + Mg(OH)X</p>
<p><b>Methanal gives a 1° alcohol</b>, any other aldehyde gives a <b>2° alcohol</b>, and a ketone gives a <b>3° alcohol</b>. Example: HCHO + CH₃MgBr → CH₃CH₂OH; CH₃CHO + CH₃MgBr → (CH₃)₂CHOH; (CH₃)₂CO + CH₃MgBr → (CH₃)₃COH.</p>
"""),
("Preparation of phenols", """
<ul>
<li><b>From haloarenes:</b> chlorobenzene fused with NaOH at <b>623 K and 320 atm</b> gives sodium phenoxide, which is acidified to phenol.</li>
<li><b>From benzenesulphonic acid:</b> benzene is sulphonated with oleum; the sulphonic acid is fused with molten NaOH to give sodium phenoxide, then acidified.</li>
<li><b>From diazonium salts:</b> aniline is diazotised with NaNO₂ + HCl at 273–278 K; the benzenediazonium chloride is warmed with water (or treated with dilute acid) to give phenol and N₂.</li>
<li><b>From cumene (the main industrial method):</b> cumene (isopropylbenzene) is oxidised by air to <b>cumene hydroperoxide</b>, which is decomposed by dilute acid to phenol and <b>acetone</b> — a valuable by-product.</li>
</ul>
<p class="eq">C₆H₅CH(CH₃)₂ + O₂ → C₆H₅C(CH₃)₂–O–OH → (H⁺, H₂O) → C₆H₅OH + CH₃COCH₃</p>
"""),
("Physical properties of alcohols and phenols", """
<p><b>Boiling points</b> rise with chain length and fall with branching. Above all, alcohols and phenols boil far higher than hydrocarbons, ethers and haloalkanes of similar molar mass because their molecules are linked by <b>intermolecular hydrogen bonds</b>, which must be broken on boiling. Ethanol (46 g mol⁻¹) boils at 351 K but methoxymethane (46) at 248 K.</p>
<p><b>Solubility</b> in water comes from hydrogen bonding with water molecules. Solubility falls as the hydrophobic alkyl part grows.</p>
"""),
("Reactions involving cleavage of the O–H bond: acidity", """
<p>Alcohols and phenols react with active metals such as Na, K and Al to give alkoxides/phenoxides and hydrogen: 2R–OH + 2Na → 2R–ONa + H₂. Phenol, being more acidic, also dissolves in aqueous <b>NaOH</b> to give sodium phenoxide; alcohols do not.</p>
<p><b>Acidity of alcohols.</b> The O–H bond is polar, so alcohols can release H⁺, but alkyl groups push electron density towards oxygen (+I effect), lowering the polarity. Hence the order is <b>1° &gt; 2° &gt; 3°</b>. Alcohols are weaker acids than water: an alkoxide ion is a stronger base than OH⁻ and pulls a proton from water (RO⁻ + H₂O → ROH + OH⁻). Their lone pairs also let alcohols act as <b>Brønsted bases</b>.</p>
<p><b>Acidity of phenol.</b> Phenol (pKₐ 10.0) is about a million times more acidic than ethanol (pKₐ 15.9). The –OH is on an sp² carbon, which is more electronegative, so electron density on oxygen falls and the O–H bond is more polar. More importantly, the <b>phenoxide ion is stabilised by resonance</b>: its negative charge is spread over the oxygen and the ortho and para carbons. Phenol's own resonance structures involve charge separation and contribute less, so ionisation gains stability.</p>
<p><b>Effect of substituents.</b> Electron-withdrawing groups (–NO₂) at the <b>ortho or para</b> position increase acidity by delocalising the negative charge further; at the meta position the effect is weaker (inductive only). Electron-releasing groups (–CH₃, –OCH₃) decrease acidity. Order: 2,4,6-trinitrophenol (pKₐ 0.5) &gt; p-nitrophenol (7.1) ≈ o-nitrophenol (7.2) &gt; m-nitrophenol (8.3) &gt; phenol (10.0) &gt; cresols (≈10.1–10.2) &gt; ethanol (15.9).</p>
<p><b>Esterification.</b> Alcohols and phenols give esters with carboxylic acids (conc. H₂SO₄, reversible), acid chlorides or anhydrides; with acid chlorides <b>pyridine</b> neutralises the HCl and drives the reaction forward. Acetylation of salicylic acid with acetic anhydride gives <b>aspirin</b> (acetylsalicylic acid), an analgesic and antipyretic.</p>
"""),
("Reactions involving cleavage of the C–O bond in alcohols", """
<p><b>With hydrogen halides:</b> ROH + HX → RX + H₂O. Reactivity of alcohols is <b>3° &gt; 2° &gt; 1°</b> (carbocation stability). This is the basis of the <b>Lucas test</b>: with Lucas reagent (conc. HCl + anhydrous ZnCl₂) at room temperature, a <b>3° alcohol</b> gives turbidity (insoluble alkyl chloride) <b>immediately</b>, a <b>2° alcohol within about 5 minutes</b>, and a <b>1° alcohol none</b> at room temperature (only on heating).</p>
<p><b>Dehydration:</b> heating with conc. H₂SO₄ or H₃PO₄, or passing the vapour over heated alumina, removes water to give an alkene. Ethanol needs <b>conc. H₂SO₄ at 443 K</b>; a 2° alcohol dehydrates with 85% H₃PO₄ at 440 K; a 3° alcohol with 20% H₃PO₄ at 358 K — so the ease is <b>3° &gt; 2° &gt; 1°</b>.</p>
<p class="eq">C₂H₅OH (conc. H₂SO₄, 443 K) → CH₂=CH₂ + H₂O</p>
<p><i>Mechanism:</i> (i) fast protonation of the –OH to form protonated ethanol (ethyl oxonium ion), which turns OH into a good leaving group (H₂O); (ii) <b>slow, rate-determining</b> loss of water to form the ethyl carbocation; (iii) loss of H⁺ from the neighbouring carbon to form the double bond. The acid used in step (i) is released in step (iii), so it is a catalyst.</p>
<p><b>Oxidation:</b> a 1° alcohol is oxidised to an <b>aldehyde</b> and then to a <b>carboxylic acid</b> with strong oxidants (acidified KMnO₄ or K₂Cr₂O₇). To stop at the aldehyde, use CrO₃ in an anhydrous medium or, better, <b>pyridinium chlorochromate (PCC)</b>. A 2° alcohol gives a <b>ketone</b> (CrO₃). 3° alcohols resist mild oxidation; strong oxidants break C–C bonds, giving a mixture of acids with fewer carbon atoms. When vapours are passed over <b>heated copper at 573 K</b>, 1° alcohols are dehydrogenated to aldehydes, 2° to ketones, while 3° alcohols are <b>dehydrated</b> to alkenes (2-methylpropan-2-ol → 2-methylpropene).</p>
<p><i>Biological oxidation:</i> methanol is oxidised in the liver to methanal and then methanoic acid, which can cause blindness and death. Treatment: dilute ethanol given intravenously competes for the enzyme, so methanol is excreted unchanged.</p>
"""),
("Reactions of phenols", """
<p>The –OH group releases electrons into the ring by resonance, so it <b>activates</b> the ring towards electrophilic substitution and directs the electrophile to the <b>ortho and para</b> positions.</p>
<ul>
<li><b>Nitration:</b> dilute HNO₃ at 298 K gives a mixture of o- and p-nitrophenol, separated by <b>steam distillation</b>: o-nitrophenol is steam volatile because of <b>intramolecular</b> hydrogen bonding, whereas p-nitrophenol molecules associate through <b>intermolecular</b> hydrogen bonds. Concentrated HNO₃ gives <b>2,4,6-trinitrophenol (picric acid)</b>, but in poor yield; nowadays phenol is first sulphonated to phenol-2,4-disulphonic acid and then treated with conc. HNO₃.</li>
<li><b>Halogenation:</b> because the ring is so activated, no Lewis acid is needed. With bromine in a solvent of low polarity such as CHCl₃ or CS₂ at low temperature, monobromophenols (o- and p-) form. With <b>bromine water</b> a <b>white precipitate of 2,4,6-tribromophenol</b> forms at once.</li>
<li><b>Kolbe's reaction:</b> sodium phenoxide (a stronger nucleophile than phenol) reacts with CO₂ under pressure (4–7 atm, about 400 K); acidification gives <b>salicylic acid</b> (2-hydroxybenzoic acid) as the main product.</li>
<li><b>Reimer–Tiemann reaction:</b> phenol heated with chloroform and aqueous NaOH gives an intermediate substituted benzal chloride, which is hydrolysed in the alkali; acidification gives <b>salicylaldehyde</b> (2-hydroxybenzaldehyde).</li>
<li><b>With zinc dust:</b> phenol is reduced to <b>benzene</b> (C₆H₅OH + Zn → C₆H₆ + ZnO).</li>
<li><b>Oxidation:</b> chromic acid oxidises phenol to <b>benzoquinone</b>, a conjugated diketone.</li>
</ul>
<p><b>Tests:</b> phenol gives a <b>violet colour with neutral FeCl₃</b> and a white precipitate with bromine water; alcohols give neither.</p>
"""),
("Some commercially important alcohols", """
<p><b>Methanol (wood spirit)</b>, once made from wood, is now made by catalytic hydrogenation of carbon monoxide:</p>
<p class="eq">CO + 2H₂ → (ZnO–Cr₂O₃, 200–300 atm, 573–673 K) → CH₃OH</p>
<p>It boils at 337 K and is <b>highly poisonous</b> (blindness, even death); it is a solvent for paints and varnishes and is used to make methanal.</p>
<p><b>Ethanol</b> is obtained commercially by <b>fermentation</b> of sugars in molasses, sugarcane or fruits such as grapes. Yeast enzymes hydrolyse sucrose (invertase) and convert the sugars to ethanol (zymase):</p>
<p class="eq">C₁₂H₂₂O₁₁ + H₂O → C₆H₁₂O₆ (glucose) + C₆H₁₂O₆ (fructose) ; C₆H₁₂O₆ → 2C₂H₅OH + 2CO₂</p>
<p>Air is kept out, or ethanol is oxidised to ethanoic acid. Ethanol (b.p. 351 K) is an industrial solvent. Commercial ethanol is made unfit for drinking by adding copper sulphate (colour) and pyridine (foul smell) — this is called <b>denaturation</b>.</p>
"""),
("Ethers: preparation", """
<p><b>By dehydration of alcohols:</b> with conc. H₂SO₄ at <b>413 K</b>, ethanol gives ethoxyethane (at 443 K the main product is ethene, so temperature decides the product).</p>
<p class="eq">2C₂H₅OH (H₂SO₄, 413 K) → C₂H₅–O–C₂H₅ + H₂O</p>
<p>It is an SN2 reaction: a second alcohol molecule attacks the protonated alcohol. The method suits <b>primary</b> alcohols giving symmetrical ethers; 2° and 3° alcohols give alkenes instead.</p>
<p><b>Williamson synthesis:</b> an alkyl halide reacts with a sodium alkoxide (or phenoxide) — an SN2 attack by the alkoxide ion. It makes both symmetrical and unsymmetrical ethers.</p>
<p class="eq">R–X + R′–O⁻Na⁺ → R–O–R′ + NaX</p>
<p>The <b>alkyl halide must be primary</b>. With a 3° halide the strongly basic alkoxide causes <b>elimination</b>: (CH₃)₃C–Br + CH₃ONa gives 2-methylpropene, so tert-butyl methyl ether is made from CH₃Br + (CH₃)₃C–ONa. Phenoxide with an alkyl halide gives alkyl aryl ethers: C₆H₅ONa + CH₃I → C₆H₅OCH₃ (anisole) + NaI.</p>
"""),
("Ethers: physical and chemical properties", """
<p>Ethers are bent and weakly polar; their boiling points are close to those of alkanes of similar mass and far below alcohols, which are hydrogen-bonded (n-pentane 309 K, ethoxyethane 308 K, butan-1-ol 390 K). Yet ethoxyethane and butan-1-ol are about <b>equally soluble in water</b> (7.5 and 9 g per 100 g), because the ether oxygen can still accept hydrogen bonds from water.</p>
<p><b>Cleavage of C–O bond by HX:</b> ethers are fairly unreactive, but hot conc. HI or HBr cleaves them: R–O–R + HX → R–X + R–OH (with excess HX the alcohol also gives RX). The order is <b>HI &gt; HBr &gt; HCl</b>. The ether is first protonated; then:</p>
<ul>
<li>with methyl or 1° groups, I⁻ attacks the <b>smaller alkyl group</b> by SN2: CH₃–O–CH₂CH₃ + HI → CH₃I + CH₃CH₂OH;</li>
<li>if one group is <b>tertiary</b>, the reaction goes by SN1 and the halide joins the <b>3° carbon</b>: (CH₃)₃C–O–CH₃ + HI → (CH₃)₃C–I + CH₃OH;</li>
<li><b>alkyl aryl ethers</b> always break at the alkyl–oxygen bond, giving <b>phenol</b> and an alkyl halide: C₆H₅OCH₃ + HI → C₆H₅OH + CH₃I. The aryl C–O bond has partial double-bond character and the sp² carbon resists nucleophilic attack, so iodobenzene is not formed.</li>
</ul>
<p><b>Electrophilic substitution in anisole:</b> the –OCH₃ group activates the ring (less strongly than –OH) and directs ortho/para. Bromine in ethanoic acid, even without FeBr₃, gives mainly <b>p-bromoanisole</b>; Friedel–Crafts alkylation/acylation (CH₃Cl or CH₃COCl, anhydrous AlCl₃) gives 2- and 4-substituted products; nitration (conc. H₂SO₄ + HNO₃) gives o- and p-nitroanisole, the para isomer predominating.</p>
"""),
],

"diagrams": [
("structures", "Structures of the functional groups: oxygen is sp³ with two lone pairs in all three. Note the bond angles and the shorter C–O bond in phenol.", """
<svg viewBox="0 0 680 262" role="img" aria-labelledby="t-str" xmlns="http://www.w3.org/2000/svg">
<title id="t-str">Bond angles and C–O bond lengths in methanol, phenol and methoxymethane</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="110.0" y="110.0" font-size="16" text-anchor="middle" font-weight="700" fill="#b91c1c" >O</text>
<circle cx="98.0" cy="93.0" r="1.7" fill="#1f2937"/><circle cx="104.0" cy="93.0" r="1.7" fill="#1f2937"/>
<circle cx="116.0" cy="93.0" r="1.7" fill="#1f2937"/><circle cx="122.0" cy="93.0" r="1.7" fill="#1f2937"/>
<line x1="101.9" y1="110.8" x2="79.1" y2="127.1" stroke="#1f2937" stroke-width="2" />
<line x1="118.1" y1="110.8" x2="145.0" y2="130.0" stroke="#1f2937" stroke-width="2" />
<text x="61.7" y="145.2" font-size="15" text-anchor="middle" font-weight="700" fill="#1f2937" >H₃C</text>
<text x="156.3" y="145.2" font-size="15" text-anchor="middle" font-weight="700" fill="#1f2937" >H</text>
<path d="M92.1 117.8 A22 22 0 0 0 127.9 117.8" fill="none" stroke="#b45309" stroke-width="1.6"/>
<text x="110.0" y="149.0" font-size="13" text-anchor="middle" font-weight="700" fill="#b45309" >108.9°</text>
<text x="80.8" y="114.1" font-size="12" text-anchor="end" fill="#4b5563" >142 pm</text>
<text x="110.0" y="215.0" font-size="14" text-anchor="middle" font-weight="700" fill="#1f2937" >Methanol</text>
<text x="110.0" y="233.0" font-size="11.5" text-anchor="middle" fill="#4b5563" >C–O–H angle a little below 109.5°</text>
<text x="110.0" y="249.0" font-size="11.5" text-anchor="middle" fill="#4b5563" >(lone-pair repulsion)</text>
<text x="335.0" y="100.0" font-size="16" text-anchor="middle" font-weight="700" fill="#b91c1c" >O</text>
<circle cx="323.0" cy="83.0" r="1.7" fill="#1f2937"/><circle cx="329.0" cy="83.0" r="1.7" fill="#1f2937"/>
<circle cx="341.0" cy="83.0" r="1.7" fill="#1f2937"/><circle cx="347.0" cy="83.0" r="1.7" fill="#1f2937"/>
<line x1="326.9" y1="100.8" x2="292.7" y2="125.2" stroke="#1f2937" stroke-width="2" />
<line x1="343.1" y1="100.8" x2="370.0" y2="120.0" stroke="#1f2937" stroke-width="2" />
<text x="381.3" y="135.2" font-size="15" text-anchor="middle" font-weight="700" fill="#1f2937" >H</text>
<polygon points="292.7,125.2 295.3,153.1 272.6,169.3 247.1,157.7 244.4,129.8 267.2,113.6" fill="none" stroke="#1f2937" stroke-width="2"/>
<circle cx="269.9" cy="141.5" r="16.2" fill="none" stroke="#1f2937" stroke-width="1.6"/>
<path d="M317.1 107.8 A22 22 0 0 0 352.9 107.8" fill="none" stroke="#b45309" stroke-width="1.6"/>
<text x="337.0" y="139.0" font-size="13" text-anchor="middle" font-weight="700" fill="#b45309" >109°</text>
<text x="291.0" y="93.0" font-size="12" text-anchor="end" fill="#4b5563" >136 pm</text>
<line x1="289.0" y1="89.0" x2="307.8" y2="108.1" stroke="#6b7280" stroke-width="1" />
<text x="330.0" y="215.0" font-size="14" text-anchor="middle" font-weight="700" fill="#1f2937" >Phenol</text>
<text x="330.0" y="233.0" font-size="11.5" text-anchor="middle" fill="#4b5563" >shorter C–O: sp² carbon and partial</text>
<text x="330.0" y="249.0" font-size="11.5" text-anchor="middle" fill="#4b5563" >double-bond character (resonance)</text>
<text x="555.0" y="110.0" font-size="16" text-anchor="middle" font-weight="700" fill="#b91c1c" >O</text>
<circle cx="543.0" cy="93.0" r="1.7" fill="#1f2937"/><circle cx="549.0" cy="93.0" r="1.7" fill="#1f2937"/>
<circle cx="561.0" cy="93.0" r="1.7" fill="#1f2937"/><circle cx="567.0" cy="93.0" r="1.7" fill="#1f2937"/>
<line x1="546.7" y1="110.6" x2="523.6" y2="126.3" stroke="#1f2937" stroke-width="2" />
<line x1="563.3" y1="110.6" x2="586.4" y2="126.3" stroke="#1f2937" stroke-width="2" />
<text x="506.0" y="144.2" font-size="15" text-anchor="middle" font-weight="700" fill="#1f2937" >H₃C</text>
<text x="604.0" y="144.2" font-size="15" text-anchor="middle" font-weight="700" fill="#1f2937" >CH₃</text>
<path d="M536.8 117.3 A22 22 0 0 0 573.2 117.3" fill="none" stroke="#b45309" stroke-width="1.6"/>
<text x="555.0" y="149.0" font-size="13" text-anchor="middle" font-weight="700" fill="#b45309" >111.7°</text>
<text x="525.5" y="113.6" font-size="12" text-anchor="end" fill="#4b5563" >141 pm</text>
<text x="555.0" y="215.0" font-size="14" text-anchor="middle" font-weight="700" fill="#1f2937" >Methoxymethane</text>
<text x="555.0" y="233.0" font-size="11.5" text-anchor="middle" fill="#4b5563" >C–O–C angle above 109.5°</text>
<text x="555.0" y="249.0" font-size="11.5" text-anchor="middle" fill="#4b5563" >(two bulky CH₃ groups repel)</text>
<text x="340.0" y="26.0" font-size="13" text-anchor="middle" font-weight="700" fill="#1f2937" >All three have an sp³ oxygen with two lone pairs — the molecules are bent</text>
</g>
</svg>
"""),
("dehydration", "Mechanism of dehydration of ethanol to ethene: protonation, slow loss of water to give a carbocation, then loss of H⁺. The acid is regenerated.", """
<svg viewBox="0 0 660 352" role="img" aria-labelledby="t-dh" xmlns="http://www.w3.org/2000/svg">
<title id="t-dh">Mechanism of acid-catalysed dehydration of ethanol to ethene in three steps</title>
<defs><marker id="ah-dh" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="cu-dh" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#b45309"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="330.0" y="24.0" font-size="14" text-anchor="middle" font-weight="700" fill="#1f2937" >Dehydration of ethanol by conc. H₂SO₄ at 443 K — three steps</text>
<text x="20.0" y="60.0" font-size="13" text-anchor="start" font-weight="700" fill="#1d4ed8" >Step 1</text>
<text x="20.0" y="76.0" font-size="11.5" text-anchor="start" fill="#4b5563" >protonation</text>
<text x="197.0" y="92.0" font-size="15" text-anchor="end" font-weight="700" fill="#1f2937" >CH₃–CH₂–</text>
<text x="204.0" y="92.0" font-size="15" text-anchor="middle" font-weight="700" fill="#b91c1c" >O</text>
<circle cx="201.0" cy="75.0" r="1.7" fill="#1f2937"/><circle cx="207.0" cy="75.0" r="1.7" fill="#1f2937"/>
<text x="211.0" y="92.0" font-size="15" text-anchor="start" font-weight="700" fill="#1f2937" >–H</text>
<text x="260.0" y="92.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1f2937" >+</text>
<text x="284.0" y="92.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1d4ed8" >H⁺</text>
<path d="M205 68 Q245 42 280 74" fill="none" stroke="#b45309" stroke-width="1.8" marker-end="url(#cu-dh)"/>
<line x1="310.0" y1="84.0" x2="380.0" y2="84.0" stroke="#1f2937" stroke-width="1.6" />
<line x1="310.0" y1="90.0" x2="380.0" y2="90.0" stroke="#1f2937" stroke-width="1.6" />
<path d="M372 79 L380 84" stroke="#1f2937" stroke-width="1.6" fill="none"/>
<path d="M318 95 L310 90" stroke="#1f2937" stroke-width="1.6" fill="none"/>
<text x="345.0" y="75.0" font-size="12" text-anchor="middle" font-weight="700" fill="#1f2937" >fast</text>
<text x="487.0" y="92.0" font-size="15" text-anchor="end" font-weight="700" fill="#1f2937" >CH₃–CH₂–</text>
<text x="496.0" y="92.0" font-size="15" text-anchor="middle" font-weight="700" fill="#b91c1c" >O⁺</text>
<text x="505.0" y="92.0" font-size="15" text-anchor="start" font-weight="700" fill="#1f2937" >–H</text>
<line x1="494.0" y1="97.0" x2="494.0" y2="112.0" stroke="#1f2937" stroke-width="2" />
<text x="494.0" y="128.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1f2937" >H</text>
<text x="530.0" y="116.0" font-size="11.5" text-anchor="start" fill="#4b5563" >protonated ethanol</text>
<text x="530.0" y="132.0" font-size="11.5" text-anchor="start" fill="#4b5563" >(ethyl oxonium ion)</text>
<text x="20.0" y="168.0" font-size="13" text-anchor="start" font-weight="700" fill="#1d4ed8" >Step 2</text>
<text x="20.0" y="184.0" font-size="11.5" text-anchor="start" fill="#4b5563" >carbocation forms</text>
<text x="197.0" y="200.0" font-size="15" text-anchor="end" font-weight="700" fill="#1f2937" >CH₃–CH₂–</text>
<text x="206.0" y="200.0" font-size="15" text-anchor="middle" font-weight="700" fill="#b91c1c" >O⁺</text>
<text x="215.0" y="200.0" font-size="15" text-anchor="start" font-weight="700" fill="#1f2937" >–H</text>
<line x1="204.0" y1="205.0" x2="204.0" y2="220.0" stroke="#1f2937" stroke-width="2" />
<text x="204.0" y="236.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1f2937" >H</text>
<path d="M193 186 Q192 158 204 178" fill="none" stroke="#b45309" stroke-width="1.8" marker-end="url(#cu-dh)"/>
<line x1="310.0" y1="192.0" x2="380.0" y2="192.0" stroke="#1f2937" stroke-width="1.6" />
<line x1="310.0" y1="198.0" x2="380.0" y2="198.0" stroke="#1f2937" stroke-width="1.6" />
<path d="M372 187 L380 192" stroke="#1f2937" stroke-width="1.6" fill="none"/>
<path d="M318 203 L310 198" stroke="#1f2937" stroke-width="1.6" fill="none"/>
<text x="345.0" y="183.0" font-size="12" text-anchor="middle" font-weight="700" fill="#b45309" >slow</text>
<text x="345.0" y="217.0" font-size="11.5" text-anchor="middle" fill="#4b5563" >rate-determining</text>
<text x="480.0" y="200.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1f2937" >CH₃–C⁺H₂</text>
<text x="532.0" y="200.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1f2937" >+</text>
<text x="564.0" y="200.0" font-size="15" text-anchor="middle" font-weight="700" fill="#b91c1c" >H₂O</text>
<text x="480.0" y="224.0" font-size="11.5" text-anchor="middle" fill="#4b5563" >ethyl carbocation</text>
<text x="20.0" y="286.0" font-size="13" text-anchor="start" font-weight="700" fill="#1d4ed8" >Step 3</text>
<text x="20.0" y="302.0" font-size="11.5" text-anchor="start" fill="#4b5563" >H⁺ lost</text>
<text x="160.0" y="318.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1f2937" >CH₂</text>
<text x="176.0" y="318.0" font-size="15" text-anchor="start" font-weight="700" fill="#1f2937" >–C⁺H₂</text>
<line x1="160.0" y1="301.0" x2="160.0" y2="284.0" stroke="#1f2937" stroke-width="2" />
<text x="160.0" y="278.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1f2937" >H</text>
<path d="M165 292 Q186 278 182 300" fill="none" stroke="#b45309" stroke-width="1.8" marker-end="url(#cu-dh)"/>
<line x1="310.0" y1="310.0" x2="380.0" y2="310.0" stroke="#1f2937" stroke-width="1.6" />
<line x1="310.0" y1="316.0" x2="380.0" y2="316.0" stroke="#1f2937" stroke-width="1.6" />
<path d="M372 305 L380 310" stroke="#1f2937" stroke-width="1.6" fill="none"/>
<path d="M318 321 L310 316" stroke="#1f2937" stroke-width="1.6" fill="none"/>
<text x="345.0" y="301.0" font-size="12" text-anchor="middle" font-weight="700" fill="#1f2937" >fast</text>
<text x="450.0" y="318.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1f2937" >CH₂=CH₂</text>
<text x="502.0" y="318.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1f2937" >+</text>
<text x="526.0" y="318.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1d4ed8" >H⁺</text>
<text x="450.0" y="342.0" font-size="11.5" text-anchor="middle" fill="#4b5563" >ethene</text>
<text x="526.0" y="342.0" font-size="11.5" text-anchor="middle" fill="#4b5563" >acid regenerated</text>
</g>
</svg>
"""),
("phenoxide", "Resonance structures of the phenoxide ion — the reason phenol is far more acidic than alcohols, and why –NO₂ at ortho/para raises acidity further.", """
<svg viewBox="0 0 660 266" role="img" aria-labelledby="t-ph" xmlns="http://www.w3.org/2000/svg">
<title id="t-ph">Four resonance structures of the phenoxide ion with the negative charge on oxygen and on the ortho and para carbons</title>
<defs><marker id="ah-ph" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="330.0" y="24.0" font-size="13" text-anchor="middle" font-weight="700" fill="#1f2937" >Resonance in the phenoxide ion — the negative charge is spread over O and the o- and p-carbons</text>
<polygon points="80.0,114.0 102.5,127.0 102.5,153.0 80.0,166.0 57.5,153.0 57.5,127.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<line x1="82.1" y1="120.9" x2="95.5" y2="128.6" stroke="#1f2937" stroke-width="2"/>
<line x1="95.5" y1="151.4" x2="82.1" y2="159.1" stroke="#1f2937" stroke-width="2"/>
<line x1="62.4" y1="147.7" x2="62.4" y2="132.3" stroke="#1f2937" stroke-width="2"/>
<line x1="80.0" y1="114.0" x2="80.0" y2="92.0" stroke="#1f2937" stroke-width="2" />
<text x="80.0" y="85.0" font-size="15" text-anchor="middle" font-weight="700" fill="#b91c1c" >O</text>
<text x="93.0" y="77.0" font-size="15" text-anchor="middle" font-weight="700" fill="#b91c1c" >−</text>
<text x="80.0" y="202.0" font-size="13" text-anchor="middle" font-weight="700" fill="#4b5563" >I</text>
<polygon points="245.0,114.0 267.5,127.0 267.5,153.0 245.0,166.0 222.5,153.0 222.5,127.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<line x1="260.5" y1="151.4" x2="247.1" y2="159.1" stroke="#1f2937" stroke-width="2"/>
<line x1="227.4" y1="147.7" x2="227.4" y2="132.3" stroke="#1f2937" stroke-width="2"/>
<line x1="241.5" y1="114.0" x2="241.5" y2="92.0" stroke="#1f2937" stroke-width="2" />
<line x1="248.5" y1="114.0" x2="248.5" y2="92.0" stroke="#1f2937" stroke-width="2" />
<text x="245.0" y="85.0" font-size="15" text-anchor="middle" font-weight="700" fill="#b91c1c" >O</text>
<text x="279.9" y="125.8" font-size="18" text-anchor="middle" font-weight="700" fill="#b91c1c" >−</text>
<circle cx="267.5" cy="127.0" r="4" fill="#b91c1c" fill-opacity=".85"/>
<text x="245.0" y="202.0" font-size="13" text-anchor="middle" font-weight="700" fill="#4b5563" >II</text>
<polygon points="410.0,114.0 432.5,127.0 432.5,153.0 410.0,166.0 387.5,153.0 387.5,127.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<line x1="427.6" y1="132.3" x2="427.6" y2="147.7" stroke="#1f2937" stroke-width="2"/>
<line x1="392.4" y1="147.7" x2="392.4" y2="132.3" stroke="#1f2937" stroke-width="2"/>
<line x1="406.5" y1="114.0" x2="406.5" y2="92.0" stroke="#1f2937" stroke-width="2" />
<line x1="413.5" y1="114.0" x2="413.5" y2="92.0" stroke="#1f2937" stroke-width="2" />
<text x="410.0" y="85.0" font-size="15" text-anchor="middle" font-weight="700" fill="#b91c1c" >O</text>
<text x="410.0" y="186.3" font-size="18" text-anchor="middle" font-weight="700" fill="#b91c1c" >−</text>
<circle cx="410.0" cy="166.0" r="4" fill="#b91c1c" fill-opacity=".85"/>
<text x="410.0" y="202.0" font-size="13" text-anchor="middle" font-weight="700" fill="#4b5563" >III</text>
<polygon points="575.0,114.0 597.5,127.0 597.5,153.0 575.0,166.0 552.5,153.0 552.5,127.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<line x1="592.6" y1="132.3" x2="592.6" y2="147.7" stroke="#1f2937" stroke-width="2"/>
<line x1="572.9" y1="159.1" x2="559.5" y2="151.4" stroke="#1f2937" stroke-width="2"/>
<line x1="571.5" y1="114.0" x2="571.5" y2="92.0" stroke="#1f2937" stroke-width="2" />
<line x1="578.5" y1="114.0" x2="578.5" y2="92.0" stroke="#1f2937" stroke-width="2" />
<text x="575.0" y="85.0" font-size="15" text-anchor="middle" font-weight="700" fill="#b91c1c" >O</text>
<text x="540.1" y="125.8" font-size="18" text-anchor="middle" font-weight="700" fill="#b91c1c" >−</text>
<circle cx="552.5" cy="127.0" r="4" fill="#b91c1c" fill-opacity=".85"/>
<text x="575.0" y="202.0" font-size="13" text-anchor="middle" font-weight="700" fill="#4b5563" >IV</text>
<line x1="132.0" y1="140.0" x2="193.0" y2="140.0" stroke="#1f2937" stroke-width="1.6" marker-start="url(#ah-ph)" marker-end="url(#ah-ph)"/>
<line x1="297.0" y1="140.0" x2="358.0" y2="140.0" stroke="#1f2937" stroke-width="1.6" marker-start="url(#ah-ph)" marker-end="url(#ah-ph)"/>
<line x1="462.0" y1="140.0" x2="523.0" y2="140.0" stroke="#1f2937" stroke-width="1.6" marker-start="url(#ah-ph)" marker-end="url(#ah-ph)"/>
<text x="330.0" y="232.0" font-size="12" text-anchor="middle" fill="#4b5563" >II, III and IV put the charge on ortho, para, ortho carbons (red dots).</text>
<text x="330.0" y="250.0" font-size="12" text-anchor="middle" fill="#4b5563" >No charge separation is needed, so phenoxide is well stabilised and phenol gives up H⁺ readily.</text>
</g>
</svg>
"""),
("nitrophenol", "Hydrogen bonding in o- and p-nitrophenol: intramolecular in the ortho isomer (steam volatile), intermolecular in the para isomer.", """
<svg viewBox="0 0 700 280" role="img" aria-labelledby="t-np" xmlns="http://www.w3.org/2000/svg">
<title id="t-np">Intramolecular hydrogen bond in o-nitrophenol and intermolecular hydrogen bonds in p-nitrophenol</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="125.0" y="24.0" font-size="14" text-anchor="middle" font-weight="700" fill="#1f2937" >o-Nitrophenol</text>
<text x="470.0" y="24.0" font-size="14" text-anchor="middle" font-weight="700" fill="#1f2937" >p-Nitrophenol</text>
<polygon points="105.0,139.0 127.5,152.0 127.5,178.0 105.0,191.0 82.5,178.0 82.5,152.0" fill="none" stroke="#1f2937" stroke-width="2"/>
<line x1="107.1" y1="145.9" x2="120.5" y2="153.6" stroke="#1f2937" stroke-width="2"/>
<line x1="120.5" y1="176.4" x2="107.1" y2="184.1" stroke="#1f2937" stroke-width="2"/>
<line x1="87.4" y1="172.7" x2="87.4" y2="157.3" stroke="#1f2937" stroke-width="2"/>
<line x1="105.0" y1="139.0" x2="105.0" y2="114.0" stroke="#1f2937" stroke-width="2" />
<text x="105.0" y="110.0" font-size="15" text-anchor="middle" font-weight="700" fill="#b91c1c" >O</text>
<line x1="111.4" y1="98.6" x2="122.1" y2="87.9" stroke="#1f2937" stroke-width="2" />
<text x="129.0" y="88.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1f2937" >H</text>
<line x1="127.5" y1="152.0" x2="150.9" y2="138.5" stroke="#1f2937" stroke-width="2" />
<text x="162.7" y="139.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1d4ed8" >N⁺</text>
<line x1="158.7" y1="125.0" x2="158.7" y2="103.0" stroke="#1f2937" stroke-width="2" />
<text x="158.7" y="99.0" font-size="15" text-anchor="middle" font-weight="700" fill="#b91c1c" >O</text>
<text x="171.7" y="88.0" font-size="13" text-anchor="middle" font-weight="700" fill="#b91c1c" >−</text>
<line x1="167.3" y1="139.1" x2="184.9" y2="149.4" stroke="#1f2937" stroke-width="2" />
<line x1="166.5" y1="143.1" x2="181.6" y2="151.9" stroke="#1f2937" stroke-width="2" />
<text x="196.7" y="159.0" font-size="15" text-anchor="middle" font-weight="700" fill="#b91c1c" >O</text>
<line x1="135.5" y1="86.0" x2="150.2" y2="91.0" stroke="#15803d" stroke-width="2" stroke-dasharray="3 3"/>
<line x1="135.0" y1="60.0" x2="144.8" y2="86.5" stroke="#6b7280" stroke-width="1" />
<text x="20.0" y="52.0" font-size="12" text-anchor="start" font-weight="700" fill="#15803d" >intramolecular H-bond</text>
<text x="125.0" y="232.0" font-size="12" text-anchor="middle" fill="#4b5563" >H-bond inside one molecule:</text>
<text x="125.0" y="248.0" font-size="12" text-anchor="middle" fill="#4b5563" >no association → lower b.p.,</text>
<text x="125.0" y="264.0" font-size="12" text-anchor="middle" font-weight="700" fill="#4b5563" >steam volatile</text>
<polygon points="371.0,140.0 358.0,162.5 332.0,162.5 319.0,140.0 332.0,117.5 358.0,117.5" fill="none" stroke="#1f2937" stroke-width="2"/>
<line x1="364.1" y1="142.1" x2="356.4" y2="155.5" stroke="#1f2937" stroke-width="2"/>
<line x1="333.6" y1="155.5" x2="325.9" y2="142.1" stroke="#1f2937" stroke-width="2"/>
<line x1="337.3" y1="122.4" x2="352.7" y2="122.4" stroke="#1f2937" stroke-width="2"/>
<line x1="371.0" y1="140.0" x2="389.0" y2="140.0" stroke="#1f2937" stroke-width="2" />
<text x="397.0" y="145.0" font-size="15" text-anchor="middle" font-weight="700" fill="#b91c1c" >O</text>
<line x1="405.0" y1="140.0" x2="414.0" y2="140.0" stroke="#1f2937" stroke-width="2" />
<text x="421.0" y="145.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1f2937" >H</text>
<line x1="319.0" y1="140.0" x2="302.0" y2="140.0" stroke="#1f2937" stroke-width="2" />
<text x="291.0" y="145.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1d4ed8" >N⁺</text>
<line x1="287.4" y1="132.9" x2="276.6" y2="119.1" stroke="#1f2937" stroke-width="2" />
<line x1="287.4" y1="147.1" x2="276.6" y2="160.9" stroke="#1f2937" stroke-width="2" />
<line x1="289.2" y1="149.6" x2="279.6" y2="161.9" stroke="#1f2937" stroke-width="2" />
<text x="271.0" y="117.0" font-size="15" text-anchor="middle" font-weight="700" fill="#b91c1c" >O</text>
<text x="283.0" y="106.0" font-size="13" text-anchor="middle" font-weight="700" fill="#b91c1c" >−</text>
<text x="271.0" y="173.0" font-size="15" text-anchor="middle" font-weight="700" fill="#b91c1c" >O</text>
<polygon points="555.0,168.0 542.0,190.5 516.0,190.5 503.0,168.0 516.0,145.5 542.0,145.5" fill="none" stroke="#1f2937" stroke-width="2"/>
<line x1="548.1" y1="170.1" x2="540.4" y2="183.5" stroke="#1f2937" stroke-width="2"/>
<line x1="517.6" y1="183.5" x2="509.9" y2="170.1" stroke="#1f2937" stroke-width="2"/>
<line x1="521.3" y1="150.4" x2="536.7" y2="150.4" stroke="#1f2937" stroke-width="2"/>
<line x1="555.0" y1="168.0" x2="573.0" y2="168.0" stroke="#1f2937" stroke-width="2" />
<text x="581.0" y="173.0" font-size="15" text-anchor="middle" font-weight="700" fill="#b91c1c" >O</text>
<line x1="589.0" y1="168.0" x2="598.0" y2="168.0" stroke="#1f2937" stroke-width="2" />
<text x="605.0" y="173.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1f2937" >H</text>
<line x1="503.0" y1="168.0" x2="486.0" y2="168.0" stroke="#1f2937" stroke-width="2" />
<text x="475.0" y="173.0" font-size="15" text-anchor="middle" font-weight="700" fill="#1d4ed8" >N⁺</text>
<line x1="471.4" y1="160.9" x2="460.6" y2="147.1" stroke="#1f2937" stroke-width="2" />
<line x1="471.4" y1="175.1" x2="460.6" y2="188.9" stroke="#1f2937" stroke-width="2" />
<line x1="473.2" y1="177.6" x2="463.6" y2="189.9" stroke="#1f2937" stroke-width="2" />
<text x="455.0" y="145.0" font-size="15" text-anchor="middle" font-weight="700" fill="#b91c1c" >O</text>
<text x="467.0" y="134.0" font-size="13" text-anchor="middle" font-weight="700" fill="#b91c1c" >−</text>
<text x="455.0" y="201.0" font-size="15" text-anchor="middle" font-weight="700" fill="#b91c1c" >O</text>
<line x1="429.0" y1="140.0" x2="446.0" y2="140.0" stroke="#15803d" stroke-width="2" stroke-dasharray="3 3"/>
<text x="615.0" y="173.0" font-size="15" text-anchor="start" font-weight="700" fill="#15803d" >···</text>
<line x1="438.0" y1="136.0" x2="470.0" y2="64.0" stroke="#6b7280" stroke-width="1" />
<text x="470.0" y="56.0" font-size="12" text-anchor="middle" font-weight="700" fill="#15803d" >intermolecular H-bonds link many molecules</text>
<text x="470.0" y="232.0" font-size="12" text-anchor="middle" fill="#4b5563" >Molecules associate into chains:</text>
<text x="470.0" y="248.0" font-size="12" text-anchor="middle" fill="#4b5563" >higher b.p., not steam volatile —</text>
<text x="470.0" y="264.0" font-size="12" text-anchor="middle" font-weight="700" fill="#4b5563" >so steam distillation separates the two</text>
</g>
</svg>
"""),
],

"formulas": [
("Acid-catalysed hydration", "alkene + H₂O (H⁺) → alcohol (Markovnikov)", "CH₃CH=CH₂ → CH₃CH(OH)CH₃"),
("Hydroboration–oxidation", "alkene + B₂H₆, then H₂O₂/OH⁻ → alcohol (anti-Markovnikov)", "CH₃CH=CH₂ → CH₃CH₂CH₂OH"),
("Grignard route", "HCHO → 1°; RCHO → 2°; R₂CO → 3° alcohol", "(CH₃)₂CO + CH₃MgBr → (CH₃)₃COH"),
("Reduction", "aldehyde → 1°, ketone → 2° (H₂/Pd, NaBH₄, LiAlH₄)", "CH₃COCH₃ → CH₃CH(OH)CH₃"),
("Cumene process", "cumene + O₂ → hydroperoxide → (H⁺) phenol + acetone", "C₆H₅CH(CH₃)₂ → C₆H₅OH + CH₃COCH₃"),
("Lucas test", "conc. HCl + ZnCl₂: turbidity 3° at once, 2° ~5 min, 1° none", "(CH₃)₃COH → (CH₃)₃CCl (cloudy at once)"),
("Dehydration", "ethanol, conc. H₂SO₄: 443 K → alkene; 413 K → ether", "C₂H₅OH → CH₂=CH₂ ; 2C₂H₅OH → C₂H₅OC₂H₅"),
("Oxidation", "1° → aldehyde (PCC) → acid (KMnO₄); 2° → ketone", "CH₃CH₂OH → CH₃CHO → CH₃COOH"),
("Hot Cu, 573 K", "1° → aldehyde; 2° → ketone; 3° → alkene", "(CH₃)₃COH → (CH₃)₂C=CH₂"),
("Kolbe's reaction", "C₆H₅ONa + CO₂ (4–7 atm, 400 K), then H⁺", "→ salicylic acid"),
("Reimer–Tiemann", "C₆H₅OH + CHCl₃ + aq NaOH, then H⁺", "→ salicylaldehyde"),
("Williamson synthesis", "R–X (1°) + R′O⁻Na⁺ → R–O–R′ + NaX", "C₆H₅ONa + CH₃I → C₆H₅OCH₃"),
("Ether cleavage", "R–O–R′ + HI → RI + R′OH (order HI > HBr > HCl)", "C₆H₅OCH₃ + HI → C₆H₅OH + CH₃I"),
("Acidity (pKₐ)", "picric acid 0.5 < p-nitrophenol 7.1 < phenol 10.0 < ethanol 15.9", "lower pKₐ = stronger acid"),
],

"worked": [
("Write the mechanism of acid-catalysed hydration of ethene to ethanol. (3 marks)", """
<ol>
<li><b>Protonation of the alkene</b> (electrophilic attack of H₃O⁺): H₂C=CH₂ + H₃O⁺ → CH₃–C⁺H₂ + H₂O. The π electrons form a C–H bond and a carbocation results.</li>
<li><b>Nucleophilic attack of water</b> on the carbocation: CH₃–C⁺H₂ + H₂O → CH₃–CH₂–O⁺H₂ (protonated ethanol).</li>
<li><b>Deprotonation</b> by water: CH₃–CH₂–O⁺H₂ + H₂O → CH₃–CH₂–OH + H₃O⁺.</li>
</ol>
<p class="ans">Overall: CH₂=CH₂ + H₂O (H⁺) → CH₃CH₂OH. H₃O⁺ is used in step 1 and regenerated in step 3, so the acid acts as a catalyst. (One mark per correctly shown step.)</p>
"""),
("Phenol (pKₐ = 10.0) and ethanol (pKₐ = 15.9). (a) How many times stronger an acid is phenol? (b) Give two reasons for the difference. (3 marks)", """
<ol>
<li>pKₐ = −log Kₐ, so Kₐ(phenol) = 10⁻¹⁰ and Kₐ(ethanol) = 10⁻¹⁵·⁹ ≈ 1.26 × 10⁻¹⁶.</li>
<li>Ratio = 10⁻¹⁰ ÷ 10⁻¹⁵·⁹ = 10⁵·⁹ ≈ <b>7.9 × 10⁵</b> — almost a million times.</li>
<li><b>Reason 1:</b> in phenol the –OH is on an sp² carbon, which is more electronegative than the sp³ carbon in ethanol; electron density on oxygen falls and the O–H bond becomes more polar.</li>
<li><b>Reason 2:</b> the phenoxide ion is stabilised by resonance (negative charge spread over O and the o- and p-carbons), whereas in the ethoxide ion the charge stays on oxygen and is even intensified by the +I effect of the ethyl group.</li>
</ol>
<p class="ans">Phenol is ≈ 7.9 × 10⁵ times stronger; sp² carbon + resonance-stabilised phenoxide ion.</p>
"""),
("Arrange in increasing order of acidic strength and justify: phenol, p-nitrophenol, p-cresol, ethanol. (2 marks)", """
<p class="ans"><b>Ethanol &lt; p-cresol &lt; phenol &lt; p-nitrophenol.</b> Ethanol's alkoxide ion has no resonance. In p-cresol the electron-releasing –CH₃ group intensifies the negative charge on the phenoxide ion and destabilises it, so it is slightly weaker than phenol. In p-nitrophenol the electron-withdrawing –NO₂ group at the para position delocalises the negative charge further (–R and –I effects), stabilising the ion most.</p>
"""),
("Give the major products: (a) C₆H₅OCH₃ + HI → ? (b) (CH₃)₃C–O–CH₃ + HI → ? (c) CH₃CH₂CH₂OH + PCC → ? Explain (a). (3 marks)", """
<ol>
<li>(a) <b>C₆H₅OH + CH₃I</b>. After protonation, I⁻ attacks the methyl carbon by SN2. The O–aryl bond is not broken because it has partial double-bond character (resonance) and the sp² ring carbon does not undergo SN2, so iodobenzene is not formed.</li>
<li>(b) <b>(CH₃)₃C–I + CH₃OH</b>. The protonated ether loses CH₃OH to give the stable 3° carbocation (SN1), which combines with I⁻.</li>
<li>(c) <b>CH₃CH₂CHO</b> (propanal). PCC is a mild oxidant that stops a 1° alcohol at the aldehyde stage.</li>
</ol>
"""),
("How will you prepare 2-methoxy-2-methylpropane by Williamson synthesis? Why can the other combination of reactants not be used? (2 marks)", """
<p class="ans">Use <b>sodium tert-butoxide and bromomethane</b> (a 1° halide): (CH₃)₃C–ONa + CH₃Br → (CH₃)₃C–O–CH₃ + NaBr. The other pair, (CH₃)₃C–Br + CH₃ONa, fails because a 3° halide with a strong base undergoes <b>elimination</b> rather than SN2, giving 2-methylpropene: (CH₃)₃C–Br + CH₃ONa → (CH₃)₂C=CH₂ + CH₃OH + NaBr.</p>
"""),
("Convert: (a) propene to propan-1-ol (b) phenol to salicylic acid (c) ethanal to propan-2-ol. (3 marks)", """
<ol>
<li>(a) Hydroboration–oxidation: CH₃CH=CH₂ + (BH₃)₂ → (CH₃CH₂CH₂)₃B → (H₂O₂ / aq NaOH) → <b>CH₃CH₂CH₂OH</b>.</li>
<li>(b) Kolbe's reaction: C₆H₅OH + NaOH → C₆H₅ONa; C₆H₅ONa + CO₂ (4–7 atm, 400 K) → sodium salicylate → (H⁺) → <b>2-hydroxybenzoic acid</b>.</li>
<li>(c) Grignard reaction: CH₃CHO + CH₃MgBr (dry ether) → (CH₃)₂CH–OMgBr → (H₂O/H⁺) → <b>(CH₃)₂CHOH</b> + Mg(OH)Br.</li>
</ol>
"""),
("Fermentation: 34.2 g of sucrose is completely fermented by yeast. Write the equations and calculate the mass of ethanol and of CO₂ formed. (C = 12, H = 1, O = 16) (3 marks)", """
<ol>
<li>C₁₂H₂₂O₁₁ + H₂O → (invertase) C₆H₁₂O₆ + C₆H₁₂O₆; each C₆H₁₂O₆ → (zymase) 2C₂H₅OH + 2CO₂. So 1 mol sucrose → <b>4 mol ethanol + 4 mol CO₂</b>.</li>
<li>M(sucrose) = 12×12 + 22×1 + 11×16 = 342 g mol⁻¹; moles = 34.2 ÷ 342 = 0.100 mol.</li>
<li>Ethanol: 0.400 mol × 46 g mol⁻¹ = <b>18.4 g</b>. CO₂: 0.400 mol × 44 g mol⁻¹ = <b>17.6 g</b>.</li>
</ol>
<p class="ans">Ethanol 18.4 g, CO₂ 17.6 g. Check: 34.2 g sucrose + 1.8 g water used (0.1 mol) = 36.0 g = 18.4 + 17.6 g ✓.</p>
"""),
("(a) Write the mechanism of dehydration of ethanol to ethene. (b) Give one chemical test to distinguish (i) phenol and ethanol (ii) propan-2-ol and 2-methylpropan-2-ol. (c) Why is o-nitrophenol steam volatile but p-nitrophenol is not? (5 marks)", """
<ol>
<li>(a) Step 1 (fast): CH₃CH₂–OH + H⁺ → CH₃CH₂–O⁺H₂ (protonated ethanol). Step 2 (slow, rate-determining): CH₃CH₂–O⁺H₂ → CH₃–C⁺H₂ + H₂O. Step 3 (fast): the carbocation loses H⁺ from the adjacent carbon → CH₂=CH₂ + H⁺. Conditions: conc. H₂SO₄, 443 K. <i>(2 marks)</i></li>
<li>(b)(i) Add neutral FeCl₃ solution: phenol gives a <b>violet colour</b>; ethanol does not. (Or bromine water: white precipitate with phenol only.) (ii) <b>Lucas test</b>: 2-methylpropan-2-ol (3°) gives turbidity immediately; propan-2-ol (2°) takes about 5 minutes. <i>(2 marks)</i></li>
<li>(c) In o-nitrophenol the –OH and –NO₂ are close enough to form an <b>intramolecular</b> hydrogen bond, so molecules do not associate and the compound is volatile. In p-nitrophenol the groups are far apart and form <b>intermolecular</b> hydrogen bonds; associated molecules have a higher boiling point and are not steam volatile. <i>(1 mark)</i></li>
</ol>
"""),
],

"mistakes": [
("Wrong product of hydroboration", "Propene + B₂H₆/H₂O₂ → propan-2-ol.", "Hydroboration–oxidation gives anti-Markovnikov product: propan-1-ol. Acid-catalysed hydration gives propan-2-ol."),
("Ether cleavage of anisole", "C₆H₅OCH₃ + HI → C₆H₅I + CH₃OH.", "The O–aryl bond does not break: products are C₆H₅OH + CH₃I."),
("Williamson with a 3° halide", "(CH₃)₃CBr + CH₃ONa → (CH₃)₃COCH₃.", "3° halide gives elimination (2-methylpropene). Use (CH₃)₃CONa + CH₃Br."),
("Acidity order of alcohols", "Writing 3° > 2° > 1° because 3° reacts fastest in the Lucas test.", "Acidity is 1° > 2° > 3° (+I effect). Reactivity with HX (C–O cleavage) is 3° > 2° > 1°."),
("Explaining phenol's acidity", "“Phenol is acidic because it has an –OH group.”", "Say: sp² carbon makes O–H more polar, and the phenoxide ion is resonance-stabilised (charge on o-, p-carbons)."),
("Temperature for ethanol + conc. H₂SO₄", "Ethene at 413 K, ether at 443 K.", "443 K → ethene (elimination); 413 K → ethoxyethane (substitution). Excess alcohol favours ether."),
("Grignard product class", "Saying CH₃CHO + RMgX gives a 1° alcohol.", "Only HCHO gives 1°; other aldehydes give 2°; ketones give 3° alcohols."),
],

"revision": [
"Phenol: –OH on an sp² ring carbon; alcohols: –OH on sp³ carbon; ethers: R–O–R′.",
"Bond angles: C–O–H 108.9° (methanol), C–O–C 111.7° (methoxymethane); C–O 136 pm in phenol vs 142 pm in methanol.",
"Acid-catalysed hydration → Markovnikov alcohol; hydroboration–oxidation → anti-Markovnikov (propene → propan-1-ol).",
"Grignard: HCHO → 1°, RCHO → 2°, ketone → 3° alcohol. Reduction: aldehyde → 1°, ketone → 2°.",
"Phenol from chlorobenzene (NaOH, 623 K, 320 atm), benzenesulphonic acid, diazonium salt (warm water), cumene (by-product acetone).",
"Alcohols boil higher than ethers/alkanes of similar mass because of intermolecular H-bonding.",
"Acidity of alcohols 1° > 2° > 3°; alcohols are weaker acids than water.",
"Phenol (pKₐ 10) ≫ ethanol (15.9): resonance-stabilised phenoxide. –NO₂ at o/p raises acidity; –CH₃ lowers it.",
"Lucas test (conc. HCl + ZnCl₂): 3° turbid at once, 2° ~5 min, 1° no turbidity at room temperature.",
"Dehydration of ethanol: conc. H₂SO₄, 443 K; step 2 (carbocation formation) is rate-determining. Ease 3° > 2° > 1°.",
"PCC oxidises 1° alcohol to aldehyde only; hot Cu (573 K): 1° → aldehyde, 2° → ketone, 3° → alkene.",
"Phenol + bromine water → white ppt of 2,4,6-tribromophenol; Br₂ in CS₂ (low temp) → o-/p-bromophenol.",
"Kolbe: phenoxide + CO₂ → salicylic acid. Reimer–Tiemann: phenol + CHCl₃ + NaOH → salicylaldehyde.",
"o-Nitrophenol (intramolecular H-bond) is steam volatile; p-nitrophenol (intermolecular) is not.",
"Williamson: 1° alkyl halide + alkoxide (SN2); 3° halide gives alkene. Ethanol + H₂SO₄ at 413 K → ethoxyethane.",
"Ether + HI: I⁻ goes to smaller (SN2) or 3° (SN1) group; anisole + HI → phenol + CH₃I. Methanol is poisonous; denatured spirit has CuSO₄ + pyridine.",
],

"practice": [
("cbse-class-12-chemistry-mock-papers.html", "Class 12 Chemistry mock papers"),
("virtual-labs/chemistry/40-organic-functional-group-identifier.html", "Organic functional group identifier virtual lab (alcoholic and phenolic –OH tests)"),
("formula-board/", "Formula Board revision cards"),
],
}
