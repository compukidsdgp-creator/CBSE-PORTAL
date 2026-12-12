"""Class 12 Chemistry — Chapter 8: Aldehydes, Ketones and Carboxylic Acids (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "aldehydes-ketones-and-carboxylic-acids",
"class": "12", "subject": "Chemistry", "subject_slug": "chemistry", "number": 8,
"title": "Aldehydes, Ketones and Carboxylic Acids",
"status": "draft",
"updated": "2026-12-12",
"unit": "Unit 8 · Aldehydes, Ketones and Carboxylic Acids",
"description": "CBSE Class 12 Chemistry Chapter 8 notes: structure of the carbonyl group, preparation and reactions of aldehydes and ketones, nucleophilic addition mechanism, Tollens', Fehling's and iodoform tests, aldol and Cannizzaro reactions, acidity of carboxylic acids, HVZ and Kolbe electrolysis — with diagrams, worked board answers and common mistakes.",

"glance": """
<p>Aldehydes, ketones and carboxylic acids all contain the carbonyl group, &gt;C=O. In aldehydes it carries at least one hydrogen, in ketones two carbon groups, and in acids an –OH group. The unit carries <b>8 marks</b> and is the richest source of name reactions, conversions and “identify the compound” problems in the paper. Most questions come down to two ideas: the carbonyl carbon is <b>electrophilic</b> (nucleophilic addition), and the carboxylate ion is <b>resonance-stabilised</b> (acidity).</p>
<ul>
<li>Name reactions with equations: Rosenmund, Stephen, Etard, Gatterman–Koch, Clemmensen, Wolff–Kishner, aldol, Cannizzaro, HVZ, Kolbe electrolysis.</li>
<li>Mechanism of nucleophilic addition and the order of reactivity (HCHO &gt; CH₃CHO &gt; ketones; steric + electronic reasons).</li>
<li>Distinguishing tests: Tollens', Fehling's, iodoform, NaHCO₃, 2,4-DNP.</li>
<li>Acidity order of substituted acids, and why acids are stronger than phenols.</li>
<li>Identify-the-compound problems from molecular formula and test results (3–5 marks).</li>
</ul>
""",

"concepts": [
("The carbonyl group: structure and classification", """
<p>The carbonyl carbon is <b>sp² hybridised</b>: three σ bonds lie in one plane at about <b>120°</b>, and its p orbital overlaps with a p orbital of oxygen to form a <b>π bond</b>. Oxygen is more electronegative, so the bond is <b>polar</b>: carbon is δ+ (electrophilic, Lewis-acid site) and oxygen δ− (nucleophilic, Lewis-base site). The resonance pair &gt;C=O ↔ &gt;C⁺–O⁻ shows this and explains the large dipole moments.</p>
<p><b>Aldehydes</b>: –CHO on H or a carbon group. <b>Ketones</b>: &gt;C=O between two carbon groups (simple or mixed). <b>Carboxylic acids</b>: –COOH.</p>
"""),
("Nomenclature of aldehydes and ketones", """
<p><b>Common names</b> of aldehydes come from the acid they give on oxidation (formaldehyde, acetaldehyde); chain positions are α, β, γ from the carbon next to the carbonyl. Ketones are named from their two alkyl groups plus “ketone” (dimethyl ketone = acetone). C₆H₅COCH₃ is <b>acetophenone</b> and C₆H₅COC₆H₅ <b>benzophenone</b>.</p>
<p><b>IUPAC:</b> replace the final ‘e’ of the alkane by <b>‘al’</b> for aldehydes and <b>‘one’</b> for ketones. The aldehyde carbon is C-1 (no locant needed); the ketone carbon gets the lowest number. CH₃CH(CH₃)CH₂CHO is 3-methylbutanal; CH₃COCH₂CH₂CH₃ is pentan-2-one; CH₃CH=CHCHO is but-2-enal. When –CHO is attached to a ring, the suffix <b>carbaldehyde</b> is used (cyclohexanecarbaldehyde); C₆H₅CHO is benzenecarbaldehyde, though “benzaldehyde” is accepted. Acetophenone is 1-phenylethanone; benzophenone is diphenylmethanone.</p>
"""),
("Preparation of aldehydes and ketones — general methods", """
<ul>
<li><b>Oxidation of alcohols:</b> 1° alcohols give aldehydes (PCC or CrO₃ under controlled conditions) and 2° alcohols give ketones (K₂Cr₂O₇/H⁺, CrO₃).</li>
<li><b>Dehydrogenation:</b> alcohol vapours over heated Ag or Cu: 1° → aldehyde, 2° → ketone (industrial, volatile alcohols).</li>
<li><b>Ozonolysis of alkenes:</b> O₃, then Zn dust/water, cleaves C=C into aldehydes and/or ketones.</li>
<li><b>Hydration of alkynes:</b> with dilute H₂SO₄ and HgSO₄, ethyne gives <b>ethanal</b>; all other alkynes give <b>ketones</b> (propyne → propanone), via an unstable enol.</li>
</ul>
<p class="eq">HC≡CH + H₂O (HgSO₄, dil. H₂SO₄) → [CH₂=CHOH] → CH₃CHO</p>
"""),
("Methods used only for aldehydes", """
<ul>
<li><b>Rosenmund reduction:</b> an acyl chloride is hydrogenated over Pd on BaSO₄. The catalyst is partly <b>poisoned</b> so that the aldehyde is not reduced further to an alcohol: RCOCl + H₂ (Pd–BaSO₄) → RCHO + HCl.</li>
<li><b>Stephen reaction:</b> a nitrile is reduced by SnCl₂ and HCl to an imine, which hydrolyses to the aldehyde: RCN + SnCl₂ + HCl → RCH=NH → (H₃O⁺) → RCHO.</li>
<li><b>DIBAL-H:</b> diisobutylaluminium hydride, AlH(i-Bu)₂, followed by water, reduces nitriles <b>and esters</b> to aldehydes. A C=C is left untouched.</li>
<li><b>Etard reaction:</b> toluene is oxidised by <b>chromyl chloride</b> (CrO₂Cl₂) in CS₂ to a chromium complex, which is hydrolysed to benzaldehyde.</li>
<li><b>CrO₃ in acetic anhydride</b> (273–283 K) gives benzylidene diacetate, hydrolysed by aqueous acid to benzaldehyde; the diacetate stops further oxidation.</li>
<li><b>Side-chain chlorination</b> (commercial): toluene + Cl₂/light → C₆H₅CHCl₂, hydrolysed at 373 K → benzaldehyde.</li>
<li><b>Gatterman–Koch reaction:</b> benzene + CO + HCl with anhydrous AlCl₃ (or CuCl) → benzaldehyde.</li>
</ul>
"""),
("Methods used only for ketones", """
<ul>
<li><b>From acyl chlorides:</b> a dialkylcadmium (made from a Grignard reagent and CdCl₂) converts an acyl chloride to a ketone: 2RMgX + CdCl₂ → R₂Cd + 2MgXCl; then 2R′COCl + R₂Cd → 2R′COR + CdCl₂.</li>
<li><b>From nitriles:</b> a Grignard reagent adds to the C≡N, and hydrolysis gives a ketone: CH₃CH₂CN + C₆H₅MgBr (ether), then H₃O⁺ → C₆H₅COCH₂CH₃ (propiophenone).</li>
<li><b>Friedel–Crafts acylation:</b> benzene + RCOCl with anhydrous AlCl₃ → C₆H₅COR (aryl ketone).</li>
</ul>
"""),
("Physical properties of aldehydes and ketones", """
<p>Methanal is a gas, ethanal a volatile liquid, the rest liquids or solids. Boiling points are <b>higher than hydrocarbons and ethers</b> of similar mass (<b>dipole–dipole attraction</b> between C=O groups) but <b>lower than alcohols</b> (no intermolecular hydrogen bonding among themselves). Methanal, ethanal and propanone mix with water in all proportions because the carbonyl oxygen accepts hydrogen bonds from water; solubility falls as the chain grows. Larger members are often fragrant.</p>
"""),
("Nucleophilic addition: mechanism and reactivity", """
<p>A nucleophile attacks the electrophilic carbonyl carbon perpendicular to the plane of the sp² group. The π electrons move onto oxygen, the carbon becomes <b>sp³</b>, and a <b>tetrahedral alkoxide intermediate</b> forms, which takes a proton to give the product.</p>
<p class="eq">&gt;C=O + Nu⁻ → &gt;C(Nu)–O⁻ → (H⁺) → &gt;C(Nu)–OH</p>
<p><b>Aldehydes are more reactive than ketones</b> for two reasons. <i>Steric:</i> two large groups on a ketone crowd the carbonyl carbon and hinder the approach of the nucleophile. <i>Electronic:</i> two electron-releasing alkyl groups reduce the positive character of the carbonyl carbon more than one does. So HCHO &gt; CH₃CHO &gt; CH₃COCH₃. <b>Benzaldehyde is less reactive than propanal</b>: the ring releases electrons into the carbonyl group by resonance, making its carbon less electrophilic.</p>
"""),
("Nucleophilic addition reactions", """
<ul>
<li><b>HCN</b> adds to give <b>cyanohydrins</b> (useful intermediates). It is slow with pure HCN; a base catalyses it by producing the stronger nucleophile CN⁻: CH₃CHO + HCN → CH₃CH(OH)CN.</li>
<li><b>NaHSO₃</b> gives crystalline adducts; the equilibrium favours products for most aldehydes but not for most ketones (steric reasons). Dilute acid or alkali regenerates the carbonyl compound, so it is used to <b>separate and purify aldehydes</b>.</li>
<li><b>Grignard reagents</b> give alcohols after hydrolysis (HCHO → 1°, RCHO → 2°, ketones → 3°).</li>
<li><b>Alcohols:</b> in the presence of dry HCl, an aldehyde adds one molecule of a monohydric alcohol to form a <b>hemiacetal</b> and then a second to form an <b>acetal</b>, RCH(OR′)₂. Ketones with ethylene glycol give a cyclic <b>ethylene glycol ketal</b>. Dry HCl protonates the carbonyl oxygen, making the carbon more electrophilic. Aqueous mineral acid regenerates the carbonyl compound.</li>
<li><b>Ammonia derivatives (H₂N–Z):</b> addition is followed by loss of water, giving &gt;C=N–Z, in a weakly acidic medium: oximes (NH₂OH), hydrazones, phenylhydrazones, semicarbazones, and yellow-to-red <b>2,4-DNP derivatives</b> (test for &gt;C=O).</li>
</ul>
<p class="eq">&gt;C=O + H₂N–Z ⇌ &gt;C(OH)–NHZ → &gt;C=N–Z + H₂O</p>
"""),
("Reduction and oxidation", """
<p><b>Reduction to alcohols:</b> NaBH₄, LiAlH₄ or catalytic hydrogenation convert aldehydes to 1° alcohols and ketones to 2° alcohols. <b>Reduction to hydrocarbons</b> converts &gt;C=O into &gt;CH₂. <b>Clemmensen reduction</b> uses zinc amalgam and conc. HCl. <b>Wolff–Kishner reduction</b> first forms the hydrazone with NH₂NH₂, then heats it with KOH in ethylene glycol, releasing N₂.</p>
<p><b>Oxidation:</b> aldehydes (H on the carbonyl carbon) are oxidised to acids with the same number of carbons even by mild oxidants. Ketones need strong oxidants at higher temperature, and a <b>C–C bond breaks</b>, giving a mixture of acids with fewer carbons. Tests:</p>
<ul>
<li><b>Tollens' test:</b> warming an aldehyde with ammoniacal silver nitrate deposits a bright <b>silver mirror</b>: RCHO + 2[Ag(NH₃)₂]⁺ + 3OH⁻ → RCOO⁻ + 2Ag + 2H₂O + 4NH₃.</li>
<li><b>Fehling's test:</b> Fehling's solution A (aqueous CuSO₄) and B (alkaline sodium potassium tartrate, Rochelle salt) are mixed in equal amounts. On heating with an aldehyde, a <b>reddish-brown precipitate of Cu₂O</b> forms: RCHO + 2Cu²⁺ + 5OH⁻ → RCOO⁻ + Cu₂O + 3H₂O. <b>Aromatic aldehydes do not give this test.</b></li>
<li><b>Haloform reaction:</b> aldehydes and ketones with a <b>CH₃CO– group</b> (methyl ketones, and ethanal) are oxidised by sodium hypohalite (NaOX). The product is the sodium salt of an acid with one carbon fewer, plus a haloform (CHX₃). A C=C in the molecule is not attacked. With NaOI a <b>yellow precipitate of iodoform</b> appears — the <b>iodoform test</b>: R–CO–CH₃ + 3NaOI → R–COONa + CHI₃ + 2NaOH. Alcohols with a CH₃CH(OH)– group also respond, because NaOI first oxidises them to methyl carbonyl compounds.</li>
</ul>
"""),
("Reactions due to α-hydrogen; Cannizzaro; ring substitution", """
<p>An <b>α-hydrogen</b> is acidic: the carbonyl group withdraws electrons and the resulting anion is resonance-stabilised.</p>
<p><b>Aldol condensation:</b> aldehydes and ketones with at least one α-hydrogen react in <b>dilute alkali</b> to give β-hydroxy aldehydes (aldols) or β-hydroxy ketones (ketols). These lose water easily to give α,β-unsaturated carbonyl compounds, the aldol condensation products.</p>
<p class="eq">2CH₃CHO (dil. NaOH) → CH₃CH(OH)CH₂CHO (3-hydroxybutanal) → (Δ, −H₂O) → CH₃CH=CHCHO (but-2-enal)</p>
<p>Propanone gives 4-hydroxy-4-methylpentan-2-one (with Ba(OH)₂), which dehydrates to 4-methylpent-3-en-2-one. <b>Cross aldol</b> between two different carbonyl compounds both having α-H gives four products (ethanal + propanal). With one partner lacking α-H it is useful: benzaldehyde + acetophenone → 1,3-diphenylprop-2-en-1-one.</p>
<p><b>Cannizzaro reaction:</b> aldehydes with <b>no α-hydrogen</b> (HCHO, C₆H₅CHO) undergo self oxidation–reduction (disproportionation) with <b>concentrated alkali</b>. One molecule is reduced to an alcohol and another oxidised to the salt of an acid.</p>
<p class="eq">2HCHO + conc. KOH → CH₃OH + HCOOK ; 2C₆H₅CHO + conc. NaOH → C₆H₅CH₂OH + C₆H₅COONa</p>
<p><b>Ring substitution:</b> the –CHO group (and the ketone group) deactivates the benzene ring and is <b>meta-directing</b>. Nitration of benzaldehyde with conc. HNO₃ and conc. H₂SO₄ at 273–283 K gives m-nitrobenzaldehyde.</p>
"""),
("Uses of aldehydes and ketones", """
<p><b>Formalin</b> (40% methanal) preserves biological specimens; methanal also makes bakelite and urea–formaldehyde resins. Ethanal is a raw material for ethanoic acid, ethyl ethanoate, polymers and drugs. Benzaldehyde is used in perfumes and dyes; propanone and ethyl methyl ketone are industrial solvents; vanillin and camphor are natural flavours and fragrances.</p>
"""),
("Carboxylic acids: nomenclature and structure", """
<p>Common names come from natural sources: <b>formic acid</b> (HCOOH, ants — Latin <i>formica</i>), <b>acetic acid</b> (vinegar — <i>acetum</i>). In <b>IUPAC</b> names the final ‘e’ of the alkane is replaced by <b>‘oic acid’</b>, and the carboxyl carbon is C-1: CH₃CH₂COOH is propanoic acid. With more than one –COOH the ‘e’ is kept: HOOC–COOH is ethanedioic acid (oxalic acid) and HOOC(CH₂)₄COOH hexanedioic acid (adipic acid). For –COOH on a ring the suffix is <b>carboxylic acid</b>: C₆H₅COOH is benzenecarboxylic acid (benzoic acid), and o-C₆H₄(COOH)₂ is benzene-1,2-dicarboxylic acid (phthalic acid).</p>
<p>The carboxyl carbon is sp² and the group is planar, with bond angles of about 120°. Its carbonyl carbon is <b>less electrophilic</b> than in aldehydes and ketones because an –OH lone pair is delocalised onto it, so acids do not give typical carbonyl reactions (2,4-DNP, NaHSO₃).</p>
"""),
("Preparation of carboxylic acids", """
<ul>
<li><b>From 1° alcohols and aldehydes:</b> oxidation with KMnO₄ (neutral, acidic or alkaline), or with K₂Cr₂O₇ or CrO₃ in acid: CH₃(CH₂)₈CH₂OH → CH₃(CH₂)₈COOH.</li>
<li><b>From alkylbenzenes:</b> chromic acid or KMnO₄ oxidises the whole side chain, whatever its length, to –COOH (1° and 2° alkyl groups; a 3° group is not affected).</li>
<li><b>From nitriles and amides:</b> hydrolysis by H⁺ or OH⁻ gives the amide and then the acid: RCN → RCONH₂ → RCOOH. Mild conditions stop at the amide.</li>
<li><b>From Grignard reagents:</b> RMgX + <b>dry ice</b> (solid CO₂), then dilute acid → RCOOH, with <b>one carbon more</b> than the alkyl halide.</li>
<li><b>From acyl halides, anhydrides and esters:</b> hydrolysis gives the acid; with base, the salt forms and is then acidified.</li>
</ul>
"""),
("Physical properties of carboxylic acids", """
<p>Lower aliphatic acids are liquids with unpleasant odours; higher ones are waxy solids. Acids boil <b>higher than alcohols, aldehydes and ketones</b> of comparable molar mass because of more extensive hydrogen bonding. Most of them exist as <b>hydrogen-bonded dimers</b>, even in the vapour phase and in aprotic solvents. Acids up to four carbons are miscible with water (hydrogen bonding); solubility falls with chain length, and benzoic acid barely dissolves in cold water.</p>
"""),
("Acidity of carboxylic acids", """
<p>Acids react with metals (2RCOOH + 2Na → 2RCOONa + H₂) and with alkalis. Unlike phenols, they also liberate CO₂ with brisk effervescence from <b>NaHCO₃</b> — the test for –COOH: RCOOH + NaHCO₃ → RCOONa + H₂O + CO₂↑.</p>
<p>The strength of an acid is measured by pKₐ = −log Kₐ: <b>the smaller the pKₐ, the stronger the acid</b>. Carboxylic acids (pKₐ about 4–5) are weaker than mineral acids but <b>stronger than phenols (pKₐ 10) and alcohols (≈16)</b>. The <b>carboxylate ion</b> has two <b>equivalent</b> resonance structures with the negative charge on two electronegative oxygens (both C–O bonds identical); in phenoxide the charge spreads onto less electronegative carbons in non-equivalent structures. So carboxylate is far better stabilised.</p>
<p><b>Effect of substituents:</b> electron-withdrawing groups stabilise the carboxylate ion and <b>increase</b> acidity; electron-donating groups <b>decrease</b> it. The acid-strengthening effect increases in the order Ph &lt; I &lt; Br &lt; Cl &lt; F &lt; CN &lt; NO₂ &lt; CF₃. Acidity rises with the <b>number</b> of halogens (CCl₃COOH &gt; CHCl₂COOH &gt; CH₂ClCOOH) and falls as the halogen moves <b>away</b> from –COOH (2-chloro &gt; 3-chloro &gt; 4-chlorobutanoic acid). HCOOH (3.75) is stronger than CH₃COOH (4.76) because CH₃ releases electrons. A phenyl or vinyl group on –COOH raises acidity (more electronegative sp² carbon): benzoic acid (4.19) &gt; ethanoic acid.</p>
"""),
("Reactions of carboxylic acids", """
<p><b>Cleavage of the C–OH bond:</b></p>
<ul>
<li><b>Anhydride formation:</b> heating with conc. H₂SO₄ or P₂O₅ removes water from two molecules: 2CH₃COOH → (CH₃CO)₂O + H₂O.</li>
<li><b>Esterification:</b> heating with an alcohol (or phenol) and conc. H₂SO₄ or dry HCl gives an ester. It is reversible. <i>Mechanism:</i> protonation of C=O oxygen → alcohol adds (tetrahedral intermediate) → proton shift → loss of water → loss of H⁺ gives the ester.</li>
<li><b>Acyl chlorides:</b> PCl₅, PCl₃ or SOCl₂ replace –OH by –Cl. <b>SOCl₂ is preferred</b>: SO₂ and HCl escape as gases, leaving pure product: RCOOH + SOCl₂ → RCOCl + SO₂ + HCl.</li>
<li><b>Amides:</b> NH₃ first forms the ammonium salt, which loses water on strong heating: CH₃COONH₄ → (Δ) → CH₃CONH₂ + H₂O. Phthalic acid gives phthalimide.</li>
</ul>
<p><b>Reactions of the –COOH group:</b> LiAlH₄ or diborane reduces acids to <b>1° alcohols</b>; diborane does not easily reduce ester, nitro or halo groups. <b>Decarboxylation:</b> heating a sodium salt with <b>soda lime</b> (NaOH + CaO, 3 : 1) gives a hydrocarbon with <b>one carbon fewer</b>: CH₃COONa + NaOH → (CaO, Δ) → CH₄ + Na₂CO₃. <b>Kolbe electrolysis</b> of aqueous Na/K salts gives, at the anode, an alkane with <b>twice the alkyl part</b>: 2CH₃COO⁻ → C₂H₆ + 2CO₂ + 2e⁻.</p>
<p><b>Substitution in the hydrocarbon part:</b> acids with an α-hydrogen react with Cl₂ or Br₂ in the presence of a little <b>red phosphorus</b> to give α-halo acids — the <b>Hell–Volhard–Zelinsky (HVZ) reaction</b>: R–CH₂–COOH → (i) X₂/red P (ii) H₂O → R–CHX–COOH. In aromatic acids, –COOH is deactivating and <b>meta-directing</b> (nitration gives m-nitrobenzoic acid). Benzoic acid gives <b>no</b> Friedel–Crafts reaction: the ring is deactivated and AlCl₃ binds to the carboxyl group.</p>
"""),
("Uses of carboxylic acids", """
<p>Methanoic acid: rubber, textile, leather and electroplating industries. Ethanoic acid: solvent and vinegar. Hexanedioic acid: nylon-6,6. Benzoate esters: perfumery; sodium benzoate: food preservative. Higher fatty acids: soaps and detergents.</p>
"""),
],

"diagrams": [
("carbonyl", "Structure of the carbonyl group: a planar sp² carbon with 120° bond angles, one σ and one π bond to oxygen, and a polar C=O bond.", """
<svg viewBox="0 0 680 300" role="img" aria-labelledby="t-co" xmlns="http://www.w3.org/2000/svg">
<title id="t-co">Planar trigonal carbonyl group with partial charges, and its two resonance structures</title>
<defs><marker id="ah-co" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="170" y="26" font-size="14" text-anchor="middle" font-weight="700">Planar carbonyl group</text>
<line x1="166" y1="140" x2="166" y2="86" stroke="#1f2937" stroke-width="2.2"/>
<line x1="174" y1="140" x2="174" y2="86" stroke="#1f2937" stroke-width="2.2"/>
<text x="170" y="78" font-size="17" text-anchor="middle" font-weight="700" fill="#b91c1c">O</text>
<text x="193" y="66" font-size="13" text-anchor="middle" font-weight="700" fill="#b91c1c">δ−</text>
<circle cx="170" cy="148" r="5" fill="#1f2937"/>
<text x="194" y="142" font-size="13" text-anchor="middle" font-weight="700" fill="#1d4ed8">δ+</text>
<line x1="170" y1="148" x2="116" y2="180" stroke="#1f2937" stroke-width="2.2"/>
<line x1="170" y1="148" x2="224" y2="180" stroke="#1f2937" stroke-width="2.2"/>
<text x="104" y="196" font-size="16" text-anchor="middle" font-weight="700">R</text>
<text x="238" y="196" font-size="16" text-anchor="middle" font-weight="700">R′ / H</text>
<path d="M148 161 A26 26 0 0 0 192 161" fill="none" stroke="#b45309" stroke-width="1.6"/>
<text x="170" y="198" font-size="13" text-anchor="middle" font-weight="700" fill="#b45309">≈120°</text>
<line x1="174" y1="112" x2="258" y2="104" stroke="#6b7280" stroke-width="1"/>
<text x="262" y="100" font-size="12">one σ + one π bond</text>
<line x1="165" y1="150" x2="70" y2="126" stroke="#6b7280" stroke-width="1"/>
<text x="20" y="104" font-size="12" font-weight="700">sp² carbon</text>
<text x="20" y="120" font-size="12">(electrophilic)</text>
<text x="170" y="240" font-size="12" text-anchor="middle" fill="#4b5563">Three σ bonds lie in one plane;</text>
<text x="170" y="256" font-size="12" text-anchor="middle" fill="#4b5563">O is more electronegative, so the bond is polar</text>
<line x1="350" y1="40" x2="350" y2="270" stroke="#e5e7eb" stroke-width="1.5"/>
<text x="515" y="26" font-size="14" text-anchor="middle" font-weight="700">Resonance in C=O</text>
<text x="430" y="130" font-size="18" text-anchor="middle" font-weight="700">&gt;C=<tspan fill="#b91c1c">O</tspan></text>
<line x1="478" y1="124" x2="538" y2="124" stroke="#1f2937" stroke-width="1.6" marker-start="url(#ah-co)" marker-end="url(#ah-co)"/>
<text x="600" y="130" font-size="18" text-anchor="middle" font-weight="700">&gt;C<tspan fill="#1d4ed8">⁺</tspan>–<tspan fill="#b91c1c">O⁻</tspan></text>
<text x="515" y="180" font-size="12" text-anchor="middle" fill="#4b5563">The polar structure explains the large</text>
<text x="515" y="196" font-size="12" text-anchor="middle" fill="#4b5563">dipole moment and why nucleophiles</text>
<text x="515" y="212" font-size="12" text-anchor="middle" fill="#4b5563">attack carbon while H⁺ / electrophiles</text>
<text x="515" y="228" font-size="12" text-anchor="middle" fill="#4b5563">attack oxygen.</text>
</g>
</svg>
"""),
("nucleophilic-addition", "Mechanism of nucleophilic addition: the nucleophile attacks the planar carbonyl carbon, which becomes sp³ in a tetrahedral alkoxide intermediate; the intermediate then takes up a proton.", """
<svg viewBox="0 0 680 300" role="img" aria-labelledby="t-na" xmlns="http://www.w3.org/2000/svg">
<title id="t-na">Two-step mechanism of nucleophilic addition to a carbonyl group</title>
<defs><marker id="ah-na" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="cu-na" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#b45309"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="340" y="24" font-size="14" text-anchor="middle" font-weight="700">Nucleophilic addition to &gt;C=O</text>
<text x="40" y="96" font-size="16" text-anchor="middle" font-weight="700" fill="#1d4ed8">Nu⁻</text>
<path d="M56 100 Q80 140 102 140" fill="none" stroke="#b45309" stroke-width="1.8" marker-end="url(#cu-na)"/>
<circle cx="116" cy="140" r="4.5" fill="#1f2937"/>
<line x1="120" y1="137" x2="160" y2="137" stroke="#1f2937" stroke-width="2.2"/>
<line x1="120" y1="144" x2="160" y2="144" stroke="#1f2937" stroke-width="2.2"/>
<text x="172" y="148" font-size="17" text-anchor="middle" font-weight="700" fill="#b91c1c">O</text>
<path d="M140 134 Q156 108 172 126" fill="none" stroke="#b45309" stroke-width="1.8" marker-end="url(#cu-na)"/>
<line x1="116" y1="140" x2="96" y2="174" stroke="#1f2937" stroke-width="2.2"/>
<line x1="116" y1="140" x2="96" y2="106" stroke="#1f2937" stroke-width="2.2"/>
<text x="88" y="192" font-size="15" text-anchor="middle" font-weight="700">R′</text>
<text x="88" y="100" font-size="15" text-anchor="middle" font-weight="700">R</text>
<text x="116" y="232" font-size="12" text-anchor="middle" fill="#4b5563">planar, sp² carbon</text>
<line x1="210" y1="140" x2="270" y2="140" stroke="#1f2937" stroke-width="1.8" marker-end="url(#ah-na)"/>
<text x="240" y="130" font-size="12" text-anchor="middle" font-weight="700" fill="#b45309">slow</text>
<text x="240" y="160" font-size="11.5" text-anchor="middle" fill="#4b5563">step 1</text>
<circle cx="370" cy="140" r="4.5" fill="#1f2937"/>
<line x1="370" y1="140" x2="420" y2="140" stroke="#1f2937" stroke-width="2.2"/>
<text x="438" y="146" font-size="16" text-anchor="middle" font-weight="700" fill="#b91c1c">O⁻</text>
<line x1="370" y1="140" x2="370" y2="96" stroke="#1f2937" stroke-width="2.2"/>
<text x="370" y="88" font-size="15" text-anchor="middle" font-weight="700" fill="#1d4ed8">Nu</text>
<line x1="370" y1="140" x2="334" y2="170" stroke="#1f2937" stroke-width="2.2"/>
<line x1="370" y1="140" x2="350" y2="184" stroke="#1f2937" stroke-width="2.2" stroke-dasharray="4 3"/>
<text x="324" y="186" font-size="15" text-anchor="middle" font-weight="700">R</text>
<text x="352" y="204" font-size="15" text-anchor="middle" font-weight="700">R′</text>
<text x="385" y="232" font-size="12" text-anchor="middle" fill="#4b5563">tetrahedral intermediate,</text>
<text x="385" y="248" font-size="12" text-anchor="middle" fill="#4b5563">sp³ carbon (alkoxide)</text>
<line x1="476" y1="140" x2="536" y2="140" stroke="#1f2937" stroke-width="1.8" marker-end="url(#ah-na)"/>
<text x="506" y="130" font-size="13" text-anchor="middle" font-weight="700" fill="#1d4ed8">H⁺</text>
<text x="506" y="160" font-size="11.5" text-anchor="middle" fill="#4b5563">step 2 (fast)</text>
<circle cx="586" cy="140" r="4.5" fill="#1f2937"/>
<line x1="586" y1="140" x2="626" y2="140" stroke="#1f2937" stroke-width="2.2"/>
<text x="648" y="146" font-size="16" text-anchor="middle" font-weight="700" fill="#b91c1c">OH</text>
<line x1="586" y1="140" x2="586" y2="96" stroke="#1f2937" stroke-width="2.2"/>
<text x="586" y="88" font-size="15" text-anchor="middle" font-weight="700" fill="#1d4ed8">Nu</text>
<line x1="586" y1="140" x2="552" y2="170" stroke="#1f2937" stroke-width="2.2"/>
<line x1="586" y1="140" x2="568" y2="184" stroke="#1f2937" stroke-width="2.2" stroke-dasharray="4 3"/>
<text x="542" y="186" font-size="15" text-anchor="middle" font-weight="700">R</text>
<text x="570" y="204" font-size="15" text-anchor="middle" font-weight="700">R′</text>
<text x="600" y="232" font-size="12" text-anchor="middle" fill="#4b5563">addition product</text>
<text x="340" y="282" font-size="12" text-anchor="middle" fill="#4b5563">Example: with HCN (base catalysed), Nu⁻ = CN⁻ and the product is a cyanohydrin, &gt;C(OH)CN.</text>
</g>
</svg>
"""),
("dimer", "Carboxylic acids form hydrogen-bonded dimers, which is why their boiling points are higher than those of alcohols of similar molar mass.", """
<svg viewBox="0 0 680 250" role="img" aria-labelledby="t-dm" xmlns="http://www.w3.org/2000/svg">
<title id="t-dm">Two carboxylic acid molecules joined by two hydrogen bonds into a cyclic dimer</title>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="340" y="26" font-size="14" text-anchor="middle" font-weight="700">Hydrogen-bonded dimer of a carboxylic acid</text>
<text x="150" y="131" font-size="17" text-anchor="end" font-weight="700">R</text>
<line x1="156" y1="125" x2="204" y2="125" stroke="#1f2937" stroke-width="2.2"/>
<text x="214" y="131" font-size="17" text-anchor="middle" font-weight="700">C</text>
<line x1="222" y1="116" x2="256" y2="88" stroke="#1f2937" stroke-width="2.2"/>
<line x1="227" y1="121" x2="261" y2="93" stroke="#1f2937" stroke-width="2.2"/>
<text x="270" y="86" font-size="17" text-anchor="middle" font-weight="700" fill="#b91c1c">O</text>
<line x1="223" y1="134" x2="258" y2="160" stroke="#1f2937" stroke-width="2.2"/>
<text x="270" y="172" font-size="17" text-anchor="middle" font-weight="700" fill="#b91c1c">O</text>
<line x1="282" y1="166" x2="306" y2="166" stroke="#1f2937" stroke-width="2.2"/>
<text x="318" y="172" font-size="17" text-anchor="middle" font-weight="700">H</text>
<line x1="330" y1="166" x2="398" y2="166" stroke="#15803d" stroke-width="2.4" stroke-dasharray="5 4"/>
<text x="410" y="172" font-size="17" text-anchor="middle" font-weight="700" fill="#b91c1c">O</text>
<line x1="419" y1="158" x2="453" y2="130" stroke="#1f2937" stroke-width="2.2"/>
<line x1="424" y1="163" x2="458" y2="135" stroke="#1f2937" stroke-width="2.2"/>
<text x="466" y="131" font-size="17" text-anchor="middle" font-weight="700">C</text>
<line x1="457" y1="116" x2="422" y2="92" stroke="#1f2937" stroke-width="2.2"/>
<text x="410" y="86" font-size="17" text-anchor="middle" font-weight="700" fill="#b91c1c">O</text>
<line x1="398" y1="80" x2="374" y2="80" stroke="#1f2937" stroke-width="2.2"/>
<text x="362" y="86" font-size="17" text-anchor="middle" font-weight="700">H</text>
<line x1="350" y1="80" x2="282" y2="80" stroke="#15803d" stroke-width="2.4" stroke-dasharray="5 4"/>
<line x1="476" y1="125" x2="524" y2="125" stroke="#1f2937" stroke-width="2.2"/>
<text x="530" y="131" font-size="17" text-anchor="start" font-weight="700">R</text>
<line x1="340" y1="168" x2="340" y2="200" stroke="#6b7280" stroke-width="1"/>
<line x1="316" y1="78" x2="300" y2="50" stroke="#6b7280" stroke-width="1"/>
<text x="296" y="46" font-size="12" text-anchor="end" font-weight="700" fill="#15803d">hydrogen bond</text>
<text x="340" y="216" font-size="12" text-anchor="middle" font-weight="700" fill="#15803d">hydrogen bond</text>
<text x="340" y="238" font-size="12" text-anchor="middle" fill="#4b5563">Each molecule's O–H donates to the other's C=O. Dimers persist even in the vapour phase.</text>
</g>
</svg>
"""),
("carboxylate", "Resonance in the carboxylate ion: two equivalent structures put the negative charge on the two oxygen atoms, so both C–O bonds are equal. This is why carboxylic acids are stronger acids than phenols.", """
<svg viewBox="0 0 680 270" role="img" aria-labelledby="t-cx" xmlns="http://www.w3.org/2000/svg">
<title id="t-cx">Two equivalent resonance structures of the carboxylate ion and the resonance hybrid</title>
<defs><marker id="ah-cx" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" fill="#1f2937">
<text x="340" y="26" font-size="14" text-anchor="middle" font-weight="700">Resonance in the carboxylate ion, R–COO⁻</text>
<text x="56" y="131" font-size="17" text-anchor="end" font-weight="700">R</text>
<line x1="62" y1="125" x2="100" y2="125" stroke="#1f2937" stroke-width="2.2"/>
<text x="110" y="131" font-size="17" text-anchor="middle" font-weight="700">C</text>
<line x1="118" y1="116" x2="148" y2="90" stroke="#1f2937" stroke-width="2.2"/>
<line x1="123" y1="121" x2="153" y2="95" stroke="#1f2937" stroke-width="2.2"/>
<text x="162" y="88" font-size="17" text-anchor="middle" font-weight="700" fill="#b91c1c">O</text>
<line x1="119" y1="134" x2="150" y2="158" stroke="#1f2937" stroke-width="2.2"/>
<text x="162" y="172" font-size="17" text-anchor="middle" font-weight="700" fill="#b91c1c">O</text>
<text x="178" y="162" font-size="15" text-anchor="middle" font-weight="700" fill="#b91c1c">−</text>
<text x="110" y="214" font-size="13" text-anchor="middle" font-weight="700" fill="#4b5563">I</text>
<line x1="196" y1="125" x2="250" y2="125" stroke="#1f2937" stroke-width="1.6" marker-start="url(#ah-cx)" marker-end="url(#ah-cx)"/>
<text x="290" y="131" font-size="17" text-anchor="end" font-weight="700">R</text>
<line x1="296" y1="125" x2="334" y2="125" stroke="#1f2937" stroke-width="2.2"/>
<text x="344" y="131" font-size="17" text-anchor="middle" font-weight="700">C</text>
<line x1="352" y1="116" x2="382" y2="92" stroke="#1f2937" stroke-width="2.2"/>
<text x="396" y="88" font-size="17" text-anchor="middle" font-weight="700" fill="#b91c1c">O</text>
<text x="412" y="78" font-size="15" text-anchor="middle" font-weight="700" fill="#b91c1c">−</text>
<line x1="353" y1="134" x2="383" y2="160" stroke="#1f2937" stroke-width="2.2"/>
<line x1="348" y1="139" x2="378" y2="165" stroke="#1f2937" stroke-width="2.2"/>
<text x="396" y="176" font-size="17" text-anchor="middle" font-weight="700" fill="#b91c1c">O</text>
<text x="344" y="214" font-size="13" text-anchor="middle" font-weight="700" fill="#4b5563">II</text>
<text x="460" y="131" font-size="22" text-anchor="middle" fill="#4b5563">≡</text>
<text x="520" y="131" font-size="17" text-anchor="end" font-weight="700">R</text>
<line x1="526" y1="125" x2="564" y2="125" stroke="#1f2937" stroke-width="2.2"/>
<text x="574" y="131" font-size="17" text-anchor="middle" font-weight="700">C</text>
<line x1="582" y1="116" x2="612" y2="92" stroke="#1f2937" stroke-width="2.2"/>
<line x1="587" y1="122" x2="615" y2="99" stroke="#1f2937" stroke-width="1.8" stroke-dasharray="4 3"/>
<text x="626" y="88" font-size="17" text-anchor="middle" font-weight="700" fill="#b91c1c">O</text>
<text x="652" y="80" font-size="13" text-anchor="middle" font-weight="700" fill="#b91c1c">δ−</text>
<line x1="583" y1="134" x2="613" y2="160" stroke="#1f2937" stroke-width="2.2"/>
<line x1="588" y1="128" x2="616" y2="152" stroke="#1f2937" stroke-width="1.8" stroke-dasharray="4 3"/>
<text x="626" y="176" font-size="17" text-anchor="middle" font-weight="700" fill="#b91c1c">O</text>
<text x="652" y="176" font-size="13" text-anchor="middle" font-weight="700" fill="#b91c1c">δ−</text>
<text x="590" y="214" font-size="13" text-anchor="middle" font-weight="700" fill="#4b5563">hybrid</text>
<text x="340" y="242" font-size="12" text-anchor="middle" fill="#4b5563">I and II are equivalent and the charge rests on two electronegative O atoms → both C–O bonds equal.</text>
<text x="340" y="260" font-size="12" text-anchor="middle" fill="#4b5563">In phenoxide the charge moves onto ring carbons (non-equivalent forms), so it is less stabilised.</text>
</g>
</svg>
"""),
],

"formulas": [
("Rosenmund reduction", "RCOCl + H₂ (Pd–BaSO₄) → RCHO + HCl", "C₆H₅COCl → C₆H₅CHO"),
("Stephen reaction", "RCN + SnCl₂/HCl → RCH=NH → (H₃O⁺) RCHO", "CH₃CN → CH₃CHO"),
("Etard reaction", "toluene + CrO₂Cl₂ (CS₂), then H₃O⁺ → benzaldehyde", "C₆H₅CH₃ → C₆H₅CHO"),
("Gatterman–Koch", "C₆H₆ + CO + HCl (anhyd. AlCl₃/CuCl) → C₆H₅CHO", "benzene → benzaldehyde"),
("Ketone from acyl chloride", "2R′COCl + R₂Cd → 2R′COR + CdCl₂", "2CH₃COCl + (CH₃)₂Cd → 2CH₃COCH₃"),
("Clemmensen / Wolff–Kishner", ">C=O → >CH₂ (Zn–Hg/conc. HCl) or (NH₂NH₂, then KOH/glycol, Δ)", "CH₃COCH₃ → CH₃CH₂CH₃"),
("Ammonia derivatives", ">C=O + H₂N–Z → >C=N–Z + H₂O (weakly acidic)", "Z = OH oxime; NH₂ hydrazone; NHCONH₂ semicarbazone; NHC₆H₃(NO₂)₂ 2,4-DNP"),
("Tollens' / Fehling's test", "RCHO → RCOO⁻ with Ag mirror / red-brown Cu₂O", "aromatic aldehydes: Tollens' only"),
("Iodoform test", "R–CO–CH₃ + 3NaOI → RCOONa + CHI₃↓ (yellow) + 2NaOH", "CH₃COCH₃, CH₃CHO, CH₃CH(OH)R give it"),
("Aldol condensation", "α-H carbonyls, dil. NaOH → β-hydroxy carbonyl → α,β-unsaturated", "2CH₃CHO → CH₃CH(OH)CH₂CHO → CH₃CH=CHCHO"),
("Cannizzaro reaction", "no α-H, conc. alkali: 2RCHO → RCH₂OH + RCOO⁻", "2HCHO + KOH → CH₃OH + HCOOK"),
("Grignard + CO₂", "RMgX + CO₂, then H₃O⁺ → RCOOH (one C more)", "CH₃MgBr → CH₃COOH"),
("HVZ reaction", "R–CH₂–COOH + X₂ (red P), then H₂O → R–CHX–COOH", "CH₃COOH → ClCH₂COOH"),
("Decarboxylation / Kolbe electrolysis", "RCOONa + NaOH (CaO) → RH + Na₂CO₃ ; 2RCOO⁻ → R–R + 2CO₂ + 2e⁻", "CH₃COONa → CH₄ ; → C₂H₆"),
("Acidity (pKₐ)", "Cl₃CCOOH 0.65 < Cl₂CHCOOH 1.26 < ClCH₂COOH 2.86 < HCOOH 3.75 < C₆H₅COOH 4.19 < CH₃COOH 4.76", "lower pKₐ = stronger acid"),
],

"worked": [
("Arrange in increasing order of reactivity towards nucleophilic addition of HCN, and justify: ethanal, propanal, propanone, butanone. (2 marks)", """
<p class="ans"><b>Butanone &lt; propanone &lt; propanal &lt; ethanal.</b> Ketones are less reactive than aldehydes: their two alkyl groups (i) hinder the approach of CN⁻ (steric effect) and (ii) release electrons (+I), reducing the positive charge on the carbonyl carbon. Within each pair the larger alkyl group (ethyl in place of methyl) adds more crowding and a stronger +I effect, so propanal &lt; ethanal and butanone &lt; propanone.</p>
"""),
("Write the mechanism of the base-catalysed addition of HCN to propanone. Why is the reaction slow with pure HCN? (3 marks)", """
<ol>
<li><b>Generation of the nucleophile:</b> HCN + OH⁻ ⇌ CN⁻ + H₂O.</li>
<li><b>Nucleophilic attack (slow):</b> CN⁻ attacks the electrophilic carbonyl carbon; the π electrons move to oxygen, giving the tetrahedral alkoxide (CH₃)₂C(CN)–O⁻.</li>
<li><b>Protonation (fast):</b> (CH₃)₂C(CN)–O⁻ + HCN (or H₂O) → (CH₃)₂C(OH)CN + CN⁻ (or OH⁻).</li>
</ol>
<p class="ans">Product: <b>2-hydroxy-2-methylpropanenitrile</b> (acetone cyanohydrin). Pure HCN is a very weak acid, so it supplies almost no CN⁻. The base increases the concentration of the strong nucleophile CN⁻.</p>
"""),
("Write the equations for: (a) Rosenmund reduction (b) Cannizzaro reaction (c) Wolff–Kishner reduction. (3 marks)", """
<ol>
<li>(a) <b>C₆H₅COCl + H₂ → (Pd–BaSO₄) → C₆H₅CHO + HCl.</b> BaSO₄ poisons the Pd so the aldehyde is not reduced further.</li>
<li>(b) <b>2C₆H₅CHO + conc. NaOH → C₆H₅CH₂OH + C₆H₅COONa.</b> An aldehyde with no α-hydrogen is simultaneously reduced (to benzyl alcohol) and oxidised (to sodium benzoate).</li>
<li>(c) <b>CH₃COCH₃ + NH₂NH₂ → (CH₃)₂C=NNH₂ + H₂O; then (CH₃)₂C=NNH₂ → (KOH, ethylene glycol, Δ) → CH₃CH₂CH₃ + N₂.</b></li>
</ol>
"""),
("Give one chemical test to distinguish: (i) propanal and propanone (ii) acetophenone and benzophenone (iii) benzoic acid and phenol. (3 marks)", """
<ol>
<li>(i) <b>Tollens' test:</b> warm with Tollens' reagent — propanal gives a silver mirror; propanone does not. (Fehling's test also works: red-brown Cu₂O with propanal only.)</li>
<li>(ii) <b>Iodoform test:</b> warm with NaOH and I₂ — acetophenone (C₆H₅COCH₃, a methyl ketone) gives a yellow precipitate of CHI₃; benzophenone does not.</li>
<li>(iii) <b>Sodium hydrogencarbonate test:</b> benzoic acid gives brisk effervescence of CO₂; phenol (a weaker acid) does not. (Neutral FeCl₃: violet with phenol, buff precipitate with benzoic acid.)</li>
</ol>
"""),
("pKₐ of benzoic acid is 4.19 and of ethanoic acid 4.76. (a) Which is the stronger acid and by what factor? (b) Arrange CH₃COOH, ClCH₂COOH, Cl₂CHCOOH, HCOOH in increasing order of acidity and explain. (3 marks)", """
<ol>
<li>(a) Lower pKₐ means stronger acid, so <b>benzoic acid is stronger</b>. Kₐ ratio = 10^(4.76 − 4.19) = 10^0.57 ≈ <b>3.7</b>. The phenyl group's sp² carbon is more electronegative than the sp³ carbon of CH₃ and pulls electron density away, stabilising the benzoate ion.</li>
<li>(b) <b>CH₃COOH (4.76) &lt; HCOOH (3.75) &lt; ClCH₂COOH (2.86) &lt; Cl₂CHCOOH (1.26).</b> The –CH₃ group releases electrons (+I) and destabilises the carboxylate ion, so ethanoic acid is weaker than methanoic acid. Chlorine withdraws electrons (−I), spreading the negative charge of the carboxylate ion. Two chlorines withdraw more than one, so dichloroethanoic acid is the strongest.</li>
</ol>
"""),
("An organic compound contains 69.77% carbon and 11.63% hydrogen, the rest being oxygen. Its molar mass is 86 g mol⁻¹. It does not reduce Tollens' reagent but forms an addition compound with NaHSO₃ and gives a positive iodoform test. On vigorous oxidation it gives ethanoic and propanoic acids. Identify the compound. (C = 12, H = 1, O = 16) (3 marks)", """
<ol>
<li>O = 100 − 69.77 − 11.63 = 18.60%. Moles: C = 69.77 ÷ 12 = 5.814; H = 11.63 ÷ 1 = 11.63; O = 18.60 ÷ 16 = 1.163. Dividing by 1.163: C : H : O = 5 : 10 : 1.</li>
<li>Empirical formula C₅H₁₀O; its mass = 60 + 10 + 16 = 86 = molar mass, so the <b>molecular formula is C₅H₁₀O</b>.</li>
<li>NaHSO₃ adduct → a carbonyl compound; no Tollens' reaction → a <b>ketone</b>; positive iodoform → a <b>methyl ketone</b> (CH₃CO–).</li>
<li>Vigorous oxidation splits the C–C bond next to the carbonyl group: CH₃COCH₂CH₂CH₃ → CH₃COOH + CH₃CH₂COOH. This fits.</li>
</ol>
<p class="ans">The compound is <b>pentan-2-one, CH₃COCH₂CH₂CH₃</b>. Iodoform reaction: CH₃COCH₂CH₂CH₃ + 3NaOI → CH₃CH₂CH₂COONa + CHI₃ + 2NaOH.</p>
"""),
("An organic compound C₉H₁₀O forms a 2,4-DNP derivative, reduces Tollens' reagent and undergoes the Cannizzaro reaction. On vigorous oxidation it gives benzene-1,2-dicarboxylic acid. Identify the compound and write the equations for all the reactions. (5 marks)", """
<ol>
<li><b>2,4-DNP derivative</b> → a carbonyl compound. <b>Reduces Tollens' reagent</b> → an aldehyde. <b>Cannizzaro reaction</b> → no α-hydrogen, so –CHO is attached directly to the benzene ring.</li>
<li><b>Oxidation to benzene-1,2-dicarboxylic acid</b> (phthalic acid) → two side chains, <b>ortho</b> to each other.</li>
<li>C₉H₁₀O minus C₆H₄ (ring) minus CHO leaves C₂H₅. So the compound is <b>2-ethylbenzaldehyde</b>, o-C₂H₅–C₆H₄–CHO. (Check: C 6 + 1 + 2 = 9; H 4 + 1 + 5 = 10; O 1 ✓)</li>
<li>2,4-DNP: o-C₂H₅C₆H₄CHO + H₂N–NH–C₆H₃(NO₂)₂ → o-C₂H₅C₆H₄CH=N–NH–C₆H₃(NO₂)₂ + H₂O.</li>
<li>Tollens': o-C₂H₅C₆H₄CHO + 2[Ag(NH₃)₂]⁺ + 3OH⁻ → o-C₂H₅C₆H₄COO⁻ + 2Ag↓ + 2H₂O + 4NH₃.</li>
<li>Cannizzaro: 2 o-C₂H₅C₆H₄CHO + conc. NaOH → o-C₂H₅C₆H₄CH₂OH + o-C₂H₅C₆H₄COONa.</li>
<li>Oxidation (KMnO₄/H⁺, Δ): o-C₂H₅C₆H₄CHO → o-C₆H₄(COOH)₂ (the whole ethyl side chain becomes –COOH).</li>
</ol>
<p class="ans">Compound: <b>2-ethylbenzaldehyde</b>. (1 mark for the structure, 1 for the reasoning, 3 for the equations.)</p>
"""),
("How will you convert: (a) ethanol to 3-hydroxybutanal (b) ethanoic acid to 2-chloroethanoic acid (c) toluene to benzoic acid? (3 marks)", """
<ol>
<li>(a) Oxidise with PCC: CH₃CH₂OH → CH₃CHO. Aldol in dil. NaOH: 2CH₃CHO → <b>CH₃CH(OH)CH₂CHO</b> (keep it cold; heating would dehydrate it to but-2-enal).</li>
<li>(b) HVZ reaction: CH₃COOH + Cl₂ → (red P), then H₂O → <b>ClCH₂COOH</b> + HCl.</li>
<li>(c) Side-chain oxidation: C₆H₅CH₃ → (alk. KMnO₄, Δ, then dil. H₂SO₄ / H₃O⁺) → <b>C₆H₅COOH</b>.</li>
</ol>
"""),
],

"mistakes": [
("Aldol vs Cannizzaro", "“HCHO undergoes aldol condensation with dilute NaOH.”", "Aldol needs an α-hydrogen. HCHO and C₆H₅CHO have none, so they undergo Cannizzaro with concentrated alkali."),
("Fehling's test with benzaldehyde", "“Benzaldehyde gives a red precipitate with Fehling's solution.”", "Aromatic aldehydes do not respond to Fehling's test; use Tollens' test for them."),
("Iodoform test scope", "“All ketones give the iodoform test.”", "Only compounds with CH₃CO– (methyl ketones, ethanal) or CH₃CH(OH)– give it. Benzophenone and pentan-3-one do not."),
("Reactivity of carbonyl compounds", "Giving only “steric hindrance” for why ketones are less reactive.", "Give both reasons: steric crowding by two groups and the +I effect of two alkyl groups lowering the δ+ on carbon."),
("Acidity explanation", "“Acetic acid is stronger than phenol because it has a C=O group.”", "Say that the carboxylate ion has two equivalent resonance structures with the charge on two O atoms, while the phenoxide charge spreads onto less electronegative carbons."),
("Counting carbons in Kolbe electrolysis vs decarboxylation", "CH₃COONa with soda lime → C₂H₆.", "Soda lime removes CO₂: one carbon fewer (CH₄). Kolbe electrolysis joins two alkyl groups: C₂H₆."),
("Reagents in Rosenmund and Etard", "Writing Pd alone for Rosenmund, or CrO₃ for Etard.", "Rosenmund: H₂, Pd–BaSO₄ (poisoned). Etard: CrO₂Cl₂ (chromyl chloride) in CS₂, then H₃O⁺."),
],

"revision": [
"Carbonyl carbon: sp², planar, ~120°; C=O is polar (C δ+, O δ−) → nucleophilic addition.",
"Reactivity: HCHO > CH₃CHO > CH₃COCH₃ (steric + electronic); benzaldehyde < propanal (resonance).",
"Rosenmund: RCOCl + H₂/Pd–BaSO₄ → RCHO. Stephen: RCN + SnCl₂/HCl → RCHO. DIBAL-H: nitriles/esters → aldehydes.",
"Etard (CrO₂Cl₂), CrO₃/acetic anhydride, side-chain chlorination, Gatterman–Koch (CO + HCl) all give benzaldehyde.",
"Ketones: R₂Cd + R′COCl; RCN + R′MgX then H₃O⁺; Friedel–Crafts acylation.",
"Ethyne + H₂O (HgSO₄/H₂SO₄) → ethanal; other alkynes → ketones.",
"NaHSO₃ adducts purify aldehydes; acetals/ketals (dry HCl) protect >C=O; 2,4-DNP gives coloured derivatives.",
"Clemmensen (Zn–Hg/conc. HCl) and Wolff–Kishner (NH₂NH₂, KOH/glycol) turn >C=O into >CH₂.",
"Tollens' → silver mirror; Fehling's → red-brown Cu₂O (not aromatic aldehydes); ketones give neither.",
"Iodoform test: CH₃CO– or CH₃CH(OH)– → yellow CHI₃.",
"Aldol: α-H + dil. NaOH → β-hydroxy carbonyl → α,β-unsaturated. Cannizzaro: no α-H + conc. alkali → alcohol + salt.",
"–CHO and –COOH are deactivating and meta-directing; benzoic acid gives no Friedel–Crafts reaction.",
"Acids boil higher than alcohols (H-bonded dimers); they liberate CO₂ from NaHCO₃ — phenols do not.",
"Acidity: Cl₃CCOOH > Cl₂CHCOOH > ClCH₂COOH > HCOOH > C₆H₅COOH > CH₃COOH; −I raises, +I lowers acidity.",
"Grignard + dry ice → acid with one extra C; soda lime → alkane with one fewer C; Kolbe electrolysis → R–R.",
"HVZ: X₂/red P → α-halo acid. SOCl₂ is best for RCOCl (gaseous by-products). LiAlH₄/B₂H₆ reduce RCOOH → RCH₂OH.",
],

"practice": [
("chapters/aldehydes-ketones-12.html", "Aldehydes & Ketones chapter quiz"),
("cbse-class-12-chemistry-mock-papers.html", "Class 12 Chemistry mock papers"),
("virtual-labs/chemistry/40-organic-functional-group-identifier.html", "Organic functional group identifier virtual lab (Tollens', Fehling's, 2,4-DNP and carboxyl tests)"),
("formula-board/", "Formula Board revision cards"),
],
}
