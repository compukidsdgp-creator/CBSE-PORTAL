"""Class 12 Chemistry — Chapter 6: Haloalkanes and Haloarenes (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "haloalkanes-and-haloarenes",
"class": "12", "subject": "Chemistry", "subject_slug": "chemistry", "number": 6,
"title": "Haloalkanes and Haloarenes",
"status": "draft",
"updated": "2026-12-09",
"unit": "Unit 6 · Haloalkanes and Haloarenes",
"description": "CBSE Class 12 Chemistry Chapter 6 notes: classification and IUPAC names, nature of the C–X bond, preparation, physical properties, SN1 and SN2 mechanisms, optical activity, elimination, reactions of haloarenes and uses of polyhalogen compounds — with diagrams, worked board answers and common mistakes.",

"glance": """
<p>Haloalkanes (alkyl halides) have a halogen on an sp³ carbon; haloarenes (aryl halides) have it on an sp² carbon of a benzene ring. Because the C–X bond is polar, haloalkanes are attacked by nucleophiles, and the chapter (6 marks, with frequent reasoning questions) is built around <b>how</b> and <b>why</b> that happens: the SN1 and SN2 mechanisms, their stereochemistry, elimination versus substitution, and why haloarenes resist nucleophilic substitution but still give ortho/para products with electrophiles.</p>
<ul>
<li>SN1 vs SN2: order, rate law, effect of structure, inversion vs racemisation.</li>
<li>Why aryl halides are less reactive than alkyl halides (resonance, sp² carbon).</li>
<li>Name reactions: Finkelstein, Swarts, Sandmeyer, Wurtz, Wurtz–Fittig, Fittig.</li>
<li>Saytzeff rule in dehydrohalogenation; Grignard reagent and moisture.</li>
<li>Conversions (2–3 steps) and arranging compounds by boiling point or reactivity.</li>
</ul>
""",

"concepts": [
("Classification and nomenclature", """
<p>Halogen derivatives are classed by the <b>number</b> of halogen atoms (mono-, di-, tri-, poly-) and by the <b>hybridisation of the carbon</b> carrying the halogen.</p>
<ul>
<li><b>sp³ C–X:</b> alkyl halides (primary 1°, secondary 2°, tertiary 3° by the carbon bearing X); <b>allylic</b> halides (X on the carbon next to a C=C, e.g. CH₂=CH–CH₂Cl); <b>benzylic</b> halides (X on a carbon attached to a benzene ring, e.g. C₆H₅CH₂Cl).</li>
<li><b>sp² C–X:</b> <b>vinylic</b> halides (X on a doubly bonded carbon, CH₂=CHCl) and <b>aryl</b> halides (X directly on the ring, C₆H₅Cl).</li>
</ul>
<p>Dihalides with both X on the same carbon are <b>geminal</b> (alkylidene halides, CH₃CHCl₂); on adjacent carbons they are <b>vicinal</b> (alkylene dihalides, ClCH₂CH₂Cl). In IUPAC names the halogen is a prefix (fluoro, chloro, bromo, iodo) with the lowest locant: (CH₃)₂CHCl is 2-chloropropane, (CH₃)₃CBr is 2-bromo-2-methylpropane. For disubstituted benzenes use 1,2-/1,3-/1,4- (common names ortho/meta/para).</p>
"""),
("Nature of the C–X bond", """
<p>Halogens are more electronegative than carbon, so the bond is polarised Cᵟ⁺–Xᵟ⁻ and the carbon becomes a target for nucleophiles. Going down the group the halogen atom grows, so <b>bond length increases</b> (C–F &lt; C–Cl &lt; C–Br &lt; C–I) and <b>bond enthalpy decreases</b>. This is why the reactivity order of R–X towards substitution is <b>R–I &gt; R–Br &gt; R–Cl &gt; R–F</b>: the weakest bond breaks most easily. Dipole moments are CH₃Cl &gt; CH₃F &gt; CH₃Br &gt; CH₃I; CH₃F is below CH₃Cl because its very short bond outweighs the larger charge separation.</p>
"""),
("Preparation of haloalkanes", """
<p><b>From alcohols</b> (the best route): the –OH is replaced by X.</p>
<p class="eq">R–OH + HCl (ZnCl₂, Lucas reagent) → R–Cl + H₂O</p>
<p class="eq">3R–OH + PCl₃ → 3R–Cl + H₃PO₃ ; R–OH + PCl₅ → R–Cl + POCl₃ + HCl</p>
<p class="eq">R–OH + SOCl₂ → R–Cl + SO₂↑ + HCl↑</p>
<p>Thionyl chloride is preferred because both by-products are gases that escape, leaving pure alkyl chloride. The reactivity of alcohols with HX is 3° &gt; 2° &gt; 1°, so 3° alcohols react with conc. HCl even without ZnCl₂. Bromides are made with PBr₃ formed in situ from red P + Br₂; iodides with red P + I₂. These methods do not work for phenols (to make aryl halides) because the C–O bond in phenol has partial double-bond character.</p>
<p><b>From hydrocarbons:</b> free-radical halogenation of alkanes gives a mixture of isomers, so it is of little preparative use. Addition of HX to alkenes follows <b>Markovnikov's rule</b> (H goes to the carbon that already has more H): propene + HBr → 2-bromopropane. Addition of Br₂ in CCl₄ gives a vicinal dibromide; the brown colour of bromine disappears, which is the test for unsaturation.</p>
<p><b>Halogen exchange:</b></p>
<p class="eq">Finkelstein: R–Cl / R–Br + NaI (dry acetone) → R–I + NaCl/NaBr↓</p>
<p class="eq">Swarts: CH₃Br + AgF → CH₃F + AgBr (also Hg₂F₂, CoF₂, SbF₃)</p>
<p>In the Finkelstein reaction NaCl and NaBr are insoluble in dry acetone and precipitate, which drives the equilibrium forward (Le Chatelier).</p>
"""),
("Preparation of haloarenes", """
<p><b>Electrophilic substitution:</b> benzene or toluene with Cl₂/Br₂ in the presence of a Lewis acid (FeCl₃, FeBr₃ or Fe) in the dark gives aryl halides; toluene gives a mixture of o- and p-chlorotoluene that is easily separated because their melting points differ. Iodination needs an oxidising agent (HNO₃ or HIO₄) to remove the HI formed, because the reaction is reversible. Direct fluorination is too violent.</p>
<p><b>Sandmeyer reaction:</b> an arenediazonium salt (from a primary aromatic amine with NaNO₂ + HCl at 273–278 K) is treated with Cu₂Cl₂/HCl or Cu₂Br₂/HBr.</p>
<p class="eq">C₆H₅NH₂ → (NaNO₂ + HCl, 273–278 K) → C₆H₅N₂⁺Cl⁻ → (Cu₂Cl₂/HCl) → C₆H₅Cl + N₂</p>
<p>For iodobenzene, simply warming the diazonium salt with KI is enough.</p>
"""),
("Physical properties", """
<p>Haloalkanes are polar, so dipole–dipole and van der Waals forces are stronger than in the parent alkanes and <b>boiling points are higher</b>. Boiling point rises with molecular mass: RI &gt; RBr &gt; RCl &gt; RF, and increases with the size of R. Among isomers, more branching means a more compact, nearly spherical molecule with less surface area, so boiling point falls: 1-bromobutane &gt; 2-bromobutane &gt; 2-bromo-2-methylpropane. Among dichlorobenzene isomers the boiling points are close, but the <b>para isomer has the highest melting point</b> because its symmetrical shape packs better in the crystal lattice.</p>
<p>Haloalkanes are only slightly soluble in water: energy is needed to break the hydrogen bonds between water molecules, and the new attractions between haloalkane and water are weaker, so little energy is returned. They dissolve well in organic solvents. Bromo, iodo and polychloro derivatives are denser than water.</p>
"""),
("Nucleophilic substitution: SN2", """
<p>In a nucleophilic substitution, a nucleophile (Nu⁻, an electron-rich species) replaces the halide, which leaves as X⁻. Examples: R–X + KOH(aq) → R–OH; + NaOR' → ether (Williamson); + KCN → R–CN (nitrile); + AgCN → R–NC (isocyanide); + KNO₂ → R–ONO (alkyl nitrite); + AgNO₂ → R–NO₂ (nitroalkane); + NH₃ → amine. CN⁻ and NO₂⁻ are <b>ambident</b> nucleophiles: KCN is ionic and attacks through the more nucleophilic C, while AgCN is mainly covalent, so only N has a free lone pair to attack.</p>
<p><b>SN2 (substitution nucleophilic bimolecular)</b> takes place in one step. The nucleophile attacks the carbon from the side opposite to the halogen (back-side attack). In the transition state the carbon is bonded partly to both Nu and X, with the other three groups in one plane. As the C–X bond breaks, the molecule turns inside out like an umbrella in the wind — <b>Walden inversion</b> — so the configuration is inverted.</p>
<p class="eq">Rate = k[R–X][Nu⁻]  (second order)</p>
<p>Bulky groups crowd the back side, so the reactivity order is <b>CH₃X &gt; 1° &gt; 2° &gt; 3°</b>. Example: CH₃Cl + OH⁻ → CH₃OH + Cl⁻.</p>
"""),
("Nucleophilic substitution: SN1", """
<p><b>SN1 (substitution nucleophilic unimolecular)</b> takes place in two steps, usually in polar protic solvents (water, alcohols, acetic acid). Step 1, slow: the C–X bond ionises to give a planar <b>carbocation</b> and X⁻. Step 2, fast: the nucleophile attacks the carbocation.</p>
<p class="eq">Rate = k[R–X]  (first order; does not depend on [Nu⁻])</p>
<p>The more stable the carbocation, the faster the reaction, so the order is <b>3° &gt; 2° &gt; 1° &gt; CH₃X</b>. (CH₃)₃CBr + OH⁻ → (CH₃)₃COH reacts by SN1. Allylic and benzylic halides are very reactive in SN1 because their carbocations are stabilised by resonance; they also react quickly by SN2 when primary.</p>
<p>For the same alkyl group, reactivity in both mechanisms is R–I &gt; R–Br &gt; R–Cl &gt; R–F.</p>
"""),
("Stereochemistry: optical activity, retention, inversion, racemisation", """
<p>Plane-polarised light (light whose vibrations are in one plane, obtained with a Nicol prism) is rotated by <b>optically active</b> compounds, measured with a polarimeter. Clockwise rotation: dextrorotatory, (+) or d; anticlockwise: laevorotatory, (–) or l. Optical activity arises from <b>chirality</b>: a molecule that is not superimposable on its mirror image is chiral. The usual cause is an <b>asymmetric (chiral, stereogenic) carbon</b> carrying four different groups, e.g. C-2 of 2-bromobutane or butan-2-ol. The non-superimposable mirror-image pair are <b>enantiomers</b>; they have identical physical properties except the direction of rotation. An equimolar mixture of enantiomers, the <b>racemic mixture</b> (±), shows zero rotation because the rotations cancel.</p>
<ul>
<li><b>Retention:</b> the spatial arrangement of bonds at the chiral centre is the same in product and reactant (no bond to the stereocentre is broken).</li>
<li><b>Inversion:</b> SN2 on an optically active halide gives a product of opposite configuration, e.g. (–)-2-bromooctane + OH⁻ → (+)-octan-2-ol.</li>
<li><b>Racemisation:</b> in SN1 the planar carbocation can be attacked from either face equally, giving roughly 50% of each enantiomer — a racemic product.</li>
</ul>
"""),
("Elimination and reaction with metals", """
<p>A haloalkane with a β-hydrogen, heated with <b>alcoholic KOH</b>, loses HX (β-elimination or dehydrohalogenation) to give an alkene. <b>Zaitsev (Saytzeff) rule:</b> when more than one alkene can form, the major product is the more highly substituted alkene (fewer H on the double-bond carbons). 2-Bromobutane gives but-2-ene (major, 81%) and but-1-ene (minor). Substitution and elimination compete: a strong, bulky base and a 3° halide favour elimination; aqueous KOH (OH⁻ acting as nucleophile) favours substitution with 1° halides.</p>
<p><b>Grignard reagent:</b> R–X + Mg (dry ether) → RMgX. The C–Mg bond is highly polar, carbon carries the negative end, so RMgX is a strong base and nucleophile; with water (or any compound with acidic H) it gives the hydrocarbon: RMgX + H₂O → RH + Mg(OH)X. It must therefore be prepared and kept under anhydrous conditions.</p>
<p class="eq">Wurtz: 2R–X + 2Na (dry ether) → R–R + 2NaX</p>
"""),
("Haloarenes: low reactivity towards nucleophiles", """
<p>Aryl halides are much less reactive than alkyl halides in nucleophilic substitution, for four reasons a board answer should give:</p>
<ol>
<li><b>Resonance:</b> a lone pair of Cl is delocalised into the ring, giving the C–Cl bond partial double-bond character; it is shorter and stronger and harder to break.</li>
<li><b>Hybridisation:</b> the carbon is sp² (more s-character, more electronegative), so it holds the bonding pair more tightly and the C–X bond is shorter (169 pm vs 177 pm in CH₃Cl).</li>
<li><b>Unstable phenyl cation:</b> self-ionisation would give C₆H₅⁺, which is not resonance-stabilised, so SN1 does not occur.</li>
<li><b>Repulsion and no back-side attack:</b> the electron-rich ring repels an incoming nucleophile, and the ring blocks back-side approach, so SN2 does not occur.</li>
</ol>
<p>Chlorobenzene gives phenol only under drastic conditions — aqueous NaOH at 623 K and 300 atm (Dow's process), then acidification. <b>Electron-withdrawing –NO₂ groups at ortho/para positions</b> make substitution much easier: 4-chloronitrobenzene reacts at 443 K, 2,4-dinitrochlorobenzene at 368 K, and 2,4,6-trinitrochlorobenzene with warm water. The –NO₂ group stabilises the negatively charged intermediate (carbanion) by resonance; a meta –NO₂ cannot do this.</p>
"""),
("Haloarenes: electrophilic substitution and reactions with sodium", """
<p>Halogen is <b>deactivating but ortho/para directing</b>. Its –I effect withdraws electron density from the whole ring, so reactions are slower than with benzene; but resonance (+R) places extra electron density at the ortho and para positions, so the electrophile enters there. The para product is usually major because the ortho position is crowded.</p>
<ul>
<li>Halogenation: C₆H₅Cl + Cl₂ (anhyd. FeCl₃) → 1,2- and 1,4-dichlorobenzene.</li>
<li>Nitration: conc. HNO₃ + conc. H₂SO₄ → 1-chloro-2-nitro- and 1-chloro-4-nitrobenzene (major).</li>
<li>Sulphonation: conc. H₂SO₄ → 2- and 4-chlorobenzenesulphonic acid.</li>
<li>Friedel–Crafts alkylation (CH₃Cl, anhyd. AlCl₃) → 2- and 4-chlorotoluene; acylation (CH₃COCl) → 2- and 4-chloroacetophenone.</li>
</ul>
<p class="eq">Wurtz–Fittig: Ar–X + Na + R–X (dry ether) → Ar–R + 2NaX</p>
<p class="eq">Fittig: 2Ar–X + 2Na (dry ether) → Ar–Ar + 2NaX</p>
"""),
("Polyhalogen compounds", """
<ul>
<li><b>Dichloromethane (CH₂Cl₂):</b> solvent and paint remover, metal cleaner; harms the central nervous system (dizziness, impaired hearing and vision) and burns skin and eyes.</li>
<li><b>Trichloromethane (chloroform, CHCl₃):</b> solvent for fats and alkaloids, earlier an anaesthetic; in air and light it is slowly oxidised to poisonous <b>phosgene</b> (COCl₂), so it is stored in closed dark bottles filled to the brim. 2CHCl₃ + O₂ → 2COCl₂ + 2HCl.</li>
<li><b>Triiodomethane (iodoform, CHI₃):</b> earlier an antiseptic; the effect comes from liberated iodine, and its objectionable smell led to its replacement.</li>
<li><b>Tetrachloromethane (CCl₄):</b> used to make refrigerants and aerosol propellants and as a solvent; can damage the liver and nervous system, and in the stratosphere helps deplete the ozone layer.</li>
<li><b>Freons</b> (chlorofluorocarbons, e.g. CCl₂F₂, freon-12): unreactive, non-toxic, easily liquefied — used in refrigerators, air-conditioners and aerosols; in the stratosphere UV light breaks them into Cl radicals that destroy ozone.</li>
<li><b>DDT</b> (p,p'-dichlorodiphenyltrichloroethane): an insecticide against malaria-carrying mosquitoes; it is not easily metabolised, is stored in fatty tissue and builds up along food chains, and many insects became resistant, so its use is banned in many countries.</li>
</ul>
"""),
],

"diagrams": [
("sn2", "SN2: back-side attack by OH⁻ through a single transition state, with inversion of configuration (Walden inversion). Rate = k[RX][OH⁻].", """
<svg viewBox="0 0 640 250" role="img" aria-labelledby="t-sn2" xmlns="http://www.w3.org/2000/svg">
<title id="t-sn2">SN2 mechanism of hydroxide ion with chloromethane showing the transition state and inversion</title>
<defs><marker id="ah-sn2" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker>
<marker id="cu-sn2" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#b45309"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<text x="320" y="24" text-anchor="middle" font-weight="700">SN2 — one step, back-side attack</text>
<!-- reactant -->
<text x="6" y="125" font-weight="700" fill="#1d4ed8">HO⁻</text>
<path d="M30 132 Q 60 156 92 130" fill="none" stroke="#b45309" stroke-width="1.8" marker-end="url(#cu-sn2)"/>
<text x="98" y="125" font-weight="700">C</text>
<line x1="112" y1="120" x2="146" y2="120" stroke="#1f2937" stroke-width="2"/>
<text x="150" y="125" font-weight="700" fill="#15803d">Cl</text>
<line x1="104" y1="108" x2="104" y2="80" stroke="#1f2937" stroke-width="2"/><text x="98" y="74">H</text>
<line x1="96" y1="112" x2="78" y2="96" stroke="#1f2937" stroke-width="2"/><text x="64" y="94">H</text>
<line x1="98" y1="130" x2="84" y2="150" stroke="#1f2937" stroke-width="2"/><text x="74" y="168">H</text>
<text x="90" y="205" text-anchor="middle" font-size="12" fill="#4b5563">CH₃Cl + OH⁻</text>
<line x1="186" y1="120" x2="222" y2="120" stroke="#1f2937" stroke-width="1.8" marker-end="url(#ah-sn2)"/>
<!-- TS -->
<text x="232" y="125" font-weight="700" fill="#1d4ed8">HO</text>
<line x1="260" y1="120" x2="300" y2="120" stroke="#1f2937" stroke-width="2" stroke-dasharray="4 3"/>
<text x="304" y="125" font-weight="700">C</text>
<line x1="318" y1="120" x2="358" y2="120" stroke="#1f2937" stroke-width="2" stroke-dasharray="4 3"/>
<text x="362" y="125" font-weight="700" fill="#15803d">Cl</text>
<line x1="310" y1="108" x2="310" y2="80" stroke="#1f2937" stroke-width="2"/><text x="304" y="74">H</text>
<line x1="304" y1="130" x2="288" y2="152" stroke="#1f2937" stroke-width="2"/><text x="276" y="168">H</text>
<line x1="316" y1="130" x2="332" y2="152" stroke="#1f2937" stroke-width="2"/><text x="330" y="168">H</text>
<text x="388" y="96" font-size="18">‡</text>
<text x="310" y="205" text-anchor="middle" font-size="12" fill="#4b5563">transition state: C partly bonded to OH and Cl,</text>
<text x="310" y="221" text-anchor="middle" font-size="12" fill="#4b5563">three H in one plane</text>
<line x1="404" y1="120" x2="440" y2="120" stroke="#1f2937" stroke-width="1.8" marker-end="url(#ah-sn2)"/>
<!-- product -->
<text x="450" y="125" font-weight="700" fill="#1d4ed8">HO</text>
<line x1="476" y1="120" x2="510" y2="120" stroke="#1f2937" stroke-width="2"/>
<text x="514" y="125" font-weight="700">C</text>
<line x1="520" y1="108" x2="520" y2="80" stroke="#1f2937" stroke-width="2"/><text x="514" y="74">H</text>
<line x1="530" y1="128" x2="548" y2="150" stroke="#1f2937" stroke-width="2"/><text x="548" y="166">H</text>
<line x1="530" y1="113" x2="548" y2="96" stroke="#1f2937" stroke-width="2"/><text x="550" y="94">H</text>
<text x="580" y="125" font-weight="700" fill="#15803d">+ Cl⁻</text>
<text x="540" y="205" text-anchor="middle" font-size="12" fill="#4b5563">CH₃OH: configuration</text>
<text x="540" y="221" text-anchor="middle" font-size="12" fill="#4b5563">inverted (umbrella flips)</text>
</g>
</svg>
"""),
("sn1", "SN1: slow ionisation to a planar carbocation, then fast attack from either face — an optically active halide gives a racemic product. Rate = k[RX].", """
<svg viewBox="0 0 640 290" role="img" aria-labelledby="t-sn1" xmlns="http://www.w3.org/2000/svg">
<title id="t-sn1">SN1 mechanism of 2-bromo-2-methylpropane with hydroxide showing the carbocation intermediate</title>
<defs><marker id="ah-sn1" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<text x="320" y="24" text-anchor="middle" font-weight="700">SN1 — two steps through a carbocation</text>
<!-- reactant -->
<text x="40" y="135" font-weight="700">(CH₃)₃C–Br</text>
<text x="85" y="160" text-anchor="middle" font-size="12" fill="#4b5563">3° alkyl bromide</text>
<line x1="150" y1="130" x2="230" y2="130" stroke="#1f2937" stroke-width="1.8" marker-end="url(#ah-sn1)"/>
<text x="190" y="118" text-anchor="middle" font-size="12" fill="#b45309" font-weight="700">Step 1: slow</text>
<text x="190" y="150" text-anchor="middle" font-size="12" fill="#4b5563">(rate-determining)</text>
<!-- carbocation planar -->
<text x="300" y="135" font-weight="700" font-size="16">C⁺</text>
<line x1="306" y1="117" x2="306" y2="88" stroke="#1f2937" stroke-width="2"/><text x="294" y="80">CH₃</text>
<line x1="298" y1="140" x2="272" y2="162" stroke="#1f2937" stroke-width="2"/><text x="240" y="178">CH₃</text>
<line x1="318" y1="140" x2="344" y2="162" stroke="#1f2937" stroke-width="2"/><text x="340" y="178">H₃C</text>
<text x="306" y="210" text-anchor="middle" font-size="12" fill="#4b5563">planar (sp²) carbocation</text>
<text x="306" y="226" text-anchor="middle" font-size="12" fill="#15803d">+ Br⁻</text>
<line x1="380" y1="130" x2="460" y2="130" stroke="#1f2937" stroke-width="1.8" marker-end="url(#ah-sn1)"/>
<text x="420" y="118" text-anchor="middle" font-size="12" fill="#b45309" font-weight="700">Step 2: fast</text>
<text x="420" y="150" text-anchor="middle" font-size="12" fill="#4b5563">+ OH⁻</text>
<text x="472" y="135" font-weight="700">(CH₃)₃C–OH</text>
<text x="520" y="160" text-anchor="middle" font-size="12" fill="#4b5563">2-methylpropan-2-ol</text>
<rect x="60" y="246" width="520" height="30" rx="6" fill="#fef3c7"/>
<text x="320" y="266" text-anchor="middle" font-size="12">OH⁻ can attack either face of the flat ion → both enantiomers → racemisation</text>
</g>
</svg>
"""),
("resonance-chlorobenzene", "Resonance in chlorobenzene: the Cl lone pair is delocalised into the ring, giving C–Cl partial double-bond character and negative charge at the ortho and para positions.", """
<svg viewBox="0 0 540 230" role="img" aria-labelledby="t-res" xmlns="http://www.w3.org/2000/svg">
<title id="t-res">Resonance structures of chlorobenzene with negative charge at ortho and para positions</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" stroke-linejoin="round">
<!-- structure I: Kekule -->
<g transform="translate(70,130)">
<polygon points="0,-34 29,-17 29,17 0,34 -29,17 -29,-17" fill="none" stroke="#1f2937" stroke-width="2"/>
<line x1="5" y1="-26" x2="24" y2="-15" stroke="#1f2937" stroke-width="2"/><line x1="23" y1="12" x2="4" y2="23" stroke="#1f2937" stroke-width="2"/><line x1="-23" y1="12" x2="-23" y2="-12" stroke="#1f2937" stroke-width="2"/>
<line x1="0" y1="-34" x2="0" y2="-60" stroke="#1f2937" stroke-width="2"/><text x="-8" y="-66" font-weight="700" fill="#15803d">Cl:</text>
<text x="0" y="66" text-anchor="middle">I</text>
</g>
<text x="137" y="134" text-anchor="middle" font-size="16">↔</text>
<!-- II: C=Cl+, ortho - -->
<g transform="translate(200,130)">
<polygon points="0,-34 29,-17 29,17 0,34 -29,17 -29,-17" fill="none" stroke="#1f2937" stroke-width="2"/>
<line x1="23" y1="12" x2="4" y2="23" stroke="#1f2937" stroke-width="2"/><line x1="-23" y1="12" x2="-23" y2="-12" stroke="#1f2937" stroke-width="2"/>
<line x1="-4" y1="-34" x2="-4" y2="-58" stroke="#1f2937" stroke-width="2"/><line x1="4" y1="-34" x2="4" y2="-58" stroke="#1f2937" stroke-width="2"/>
<text x="-8" y="-64" font-weight="700" fill="#15803d">Cl⁺</text>
<text x="34" y="-18" font-weight="700" font-size="20" fill="#1d4ed8">−</text>
<text x="0" y="66" text-anchor="middle">II (ortho⁻)</text>
</g>
<text x="267" y="134" text-anchor="middle" font-size="16">↔</text>
<!-- III: para - -->
<g transform="translate(330,130)">
<polygon points="0,-34 29,-17 29,17 0,34 -29,17 -29,-17" fill="none" stroke="#1f2937" stroke-width="2"/>
<line x1="23" y1="-12" x2="23" y2="12" stroke="#1f2937" stroke-width="2"/><line x1="-23" y1="12" x2="-23" y2="-12" stroke="#1f2937" stroke-width="2"/>
<line x1="-4" y1="-34" x2="-4" y2="-58" stroke="#1f2937" stroke-width="2"/><line x1="4" y1="-34" x2="4" y2="-58" stroke="#1f2937" stroke-width="2"/>
<text x="-8" y="-64" font-weight="700" fill="#15803d">Cl⁺</text>
<text x="-4" y="50" font-weight="700" font-size="20" fill="#1d4ed8">−</text>
<text x="0" y="66" text-anchor="middle">III (para⁻)</text>
</g>
<text x="397" y="134" text-anchor="middle" font-size="16">↔</text>
<!-- IV: other ortho - -->
<g transform="translate(460,130)">
<polygon points="0,-34 29,-17 29,17 0,34 -29,17 -29,-17" fill="none" stroke="#1f2937" stroke-width="2"/>
<line x1="23" y1="-12" x2="23" y2="12" stroke="#1f2937" stroke-width="2"/><line x1="-4" y1="23" x2="-23" y2="12" stroke="#1f2937" stroke-width="2"/>
<line x1="-4" y1="-34" x2="-4" y2="-58" stroke="#1f2937" stroke-width="2"/><line x1="4" y1="-34" x2="4" y2="-58" stroke="#1f2937" stroke-width="2"/>
<text x="-8" y="-64" font-weight="700" fill="#15803d">Cl⁺</text>
<text x="-42" y="-18" font-weight="700" font-size="20" fill="#1d4ed8">−</text>
<text x="0" y="66" text-anchor="middle">IV (ortho⁻)</text>
</g>

<text x="270" y="222" text-anchor="middle" font-size="12" fill="#4b5563">C–Cl gains double-bond character (harder to break); ring is electron-rich at ortho and para.</text>
</g>
</svg>
"""),
],

"formulas": [
("Reactivity by halogen (substitution)", "R–I > R–Br > R–Cl > R–F", "Bond enthalpy falls down the group, so C–I breaks most easily."),
("SN2 rate law and order", "Rate = k[RX][Nu⁻]; CH₃X > 1° > 2° > 3°", "CH₃Br reacts fastest with OH⁻ in acetone."),
("SN1 rate law and order", "Rate = k[RX]; 3° > 2° > 1° > CH₃X", "(CH₃)₃CBr hydrolyses fastest in water."),
("Finkelstein", "R–X + NaI → R–I + NaX (dry acetone)", "C₂H₅Br + NaI → C₂H₅I + NaBr↓"),
("Swarts", "R–X + AgF / Hg₂F₂ / SbF₃ → R–F", "CH₃Br + AgF → CH₃F + AgBr"),
("Sandmeyer", "ArN₂⁺X⁻ + Cu₂X₂/HX → ArX + N₂", "C₆H₅N₂⁺Cl⁻ → C₆H₅Cl"),
("Wurtz / Wurtz–Fittig / Fittig", "2RX + 2Na → R–R ; ArX + RX + 2Na → Ar–R ; 2ArX + 2Na → Ar–Ar", "2CH₃Br → C₂H₆; C₆H₅Br + CH₃Br → toluene; 2C₆H₅Cl → biphenyl"),
("Grignard reagent", "RX + Mg (dry ether) → RMgX ; RMgX + H₂O → RH", "CH₃MgBr + H₂O → CH₄ + Mg(OH)Br"),
("Dehydrohalogenation (Saytzeff)", "R–CH₂–CHX–R' + alc. KOH → alkene (more substituted major)", "2-bromobutane → but-2-ene (major)"),
("Boiling point trends", "RI > RBr > RCl > RF; less branching → higher b.p.", "1-bromobutane > 2-bromo-2-methylpropane"),
],

"worked": [
("Write the IUPAC names and classify each as 1°, 2°, 3°, allylic, benzylic, vinylic or aryl: (a) (CH₃)₂CHCH(Cl)CH₃ (b) CH₂=CHCH₂Br (c) C₆H₅CH₂Cl (d) (CH₃)₃CCl (2 marks)", """
<ol>
<li>(a) Longest chain of 4 C, Cl on C-2, methyl on C-3: <b>2-chloro-3-methylbutane</b>; Cl on a carbon bonded to two carbons → <b>2° alkyl halide</b>.</li>
<li>(b) <b>3-bromoprop-1-ene</b>; Br on the carbon next to C=C → <b>allylic</b>.</li>
<li>(c) <b>(chloromethyl)benzene</b> (benzyl chloride) → <b>benzylic</b> (1°).</li>
<li>(d) <b>2-chloro-2-methylpropane</b> → <b>3° alkyl halide</b>.</li>
</ol>
"""),
("Give reasons: (a) Haloalkanes react with KCN to form alkyl cyanides as the main product, while AgCN gives isocyanides. (b) Thionyl chloride is preferred for making alkyl chlorides from alcohols. (2 marks)", """
<ol>
<li>(a) CN⁻ is ambident. KCN is ionic, giving free CN⁻ that attacks through carbon (C–C bond is stronger than C–N) → R–CN. AgCN is mainly covalent (Ag–C bond); only the lone pair on N is free to attack → R–NC.</li>
<li>(b) R–OH + SOCl₂ → R–Cl + SO₂ + HCl. Both by-products are gases that escape, so pure alkyl chloride is left without separation.</li>
</ol>
"""),
("Distinguish between SN1 and SN2 reactions on four points. Which of 1-bromobutane and 2-bromo-2-methylpropane reacts faster by each mechanism? (3 marks)", """
<table>
<tr><th>Point</th><th>SN1</th><th>SN2</th></tr>
<tr><td>Steps</td><td>Two; carbocation intermediate</td><td>One; single transition state</td></tr>
<tr><td>Rate law / order</td><td>k[RX], first order</td><td>k[RX][Nu⁻], second order</td></tr>
<tr><td>Structure order</td><td>3° &gt; 2° &gt; 1°</td><td>1° &gt; 2° &gt; 3°</td></tr>
<tr><td>Stereochemistry</td><td>Racemisation</td><td>Inversion</td></tr>
</table>
<p>SN1: <b>2-bromo-2-methylpropane</b> (stable 3° carbocation). SN2: <b>1-bromobutane</b> (least crowded for back-side attack).</p>
"""),
("Why is chlorobenzene much less reactive than chloromethane towards nucleophilic substitution? Why does the presence of –NO₂ at the para position increase its reactivity? (3 marks)", """
<ol>
<li><b>Resonance:</b> the Cl lone pair is delocalised into the ring, so C–Cl has partial double-bond character and is harder to break.</li>
<li><b>sp² carbon:</b> greater s-character holds the bond pair more tightly; C–Cl is shorter (169 pm vs 177 pm) and stronger.</li>
<li><b>No SN1/SN2 path:</b> the phenyl cation is not resonance-stabilised, and the electron-rich ring repels the nucleophile and blocks back-side attack.</li>
<li>A para (or ortho) –NO₂ group withdraws electrons and delocalises the negative charge of the intermediate carbanion onto its own oxygen atoms by resonance, stabilising it and lowering the activation energy. (A meta –NO₂ cannot take part in this resonance.)</li>
</ol>
"""),
("Arrange in order: (a) increasing boiling point — bromomethane, bromoform, chloromethane, dibromomethane; (b) increasing SN2 reactivity — 1-bromo-3-methylbutane, 2-bromo-2-methylbutane, 2-bromo-3-methylbutane. (2 marks)", """
<ol>
<li>(a) Boiling point rises with molar mass: CH₃Cl (50.5) &lt; CH₃Br (94.9) &lt; CH₂Br₂ (173.8) &lt; CHBr₃ (252.7 g mol⁻¹). <b>Chloromethane &lt; bromomethane &lt; dibromomethane &lt; bromoform.</b></li>
<li>(b) SN2 is fastest for the least hindered carbon: 3° &lt; 2° &lt; 1°. <b>2-bromo-2-methylbutane &lt; 2-bromo-3-methylbutane &lt; 1-bromo-3-methylbutane.</b></li>
</ol>
"""),
("How will you bring about these conversions? (a) Propene to propan-1-ol (b) Ethanol to but-1-yne (c) Benzene to 4-bromonitrobenzene (3 marks)", """
<ol>
<li>(a) CH₃CH=CH₂ + HBr (peroxide, anti-Markovnikov) → CH₃CH₂CH₂Br; + KOH(aq) → <b>CH₃CH₂CH₂OH</b>.</li>
<li>(b) C₂H₅OH + SOCl₂ → C₂H₅Cl; HC≡CH + NaNH₂ (liq. NH₃) → HC≡C⁻Na⁺; HC≡C⁻Na⁺ + C₂H₅Cl → <b>HC≡C–CH₂CH₃</b> + NaCl.</li>
<li>(c) Brominate first so that Br directs para: C₆H₆ + Br₂ (FeBr₃) → C₆H₅Br; then conc. HNO₃ + conc. H₂SO₄ → <b>4-bromonitrobenzene</b> (major) + 2-bromonitrobenzene. (Nitrating first would give mainly the meta product, because –NO₂ is meta directing.)</li>
</ol>
"""),
("(a) Explain the mechanism of SN1 hydrolysis of 2-bromo-2-methylpropane and why an optically active 2° halide gives a racemic product by this path. (b) Identify the products and name the reaction: (i) 2-bromobutane + alcoholic KOH (ii) chlorobenzene + CH₃Cl + Na/dry ether (iii) CH₃Br + Mg/dry ether, then H₂O. (5 marks)", """
<ol>
<li>(a) Step 1 (slow): (CH₃)₃C–Br → (CH₃)₃C⁺ + Br⁻; the 3° carbocation is stabilised by the +I effect and hyperconjugation of three CH₃ groups. Step 2 (fast): (CH₃)₃C⁺ + OH⁻ → (CH₃)₃C–OH. Rate = k[RX], independent of [OH⁻].</li>
<li>The carbocation is sp² and planar, so the nucleophile attacks from the front or the back face with equal probability. From an optically active halide, the two attacks give the two enantiomers in nearly equal amounts → a racemic mixture with no net rotation.</li>
<li>(b)(i) Dehydrohalogenation (β-elimination): <b>but-2-ene (major)</b> + but-1-ene (minor), by Saytzeff rule.</li>
<li>(ii) Wurtz–Fittig reaction: C₆H₅Cl + CH₃Cl + 2Na → <b>C₆H₅CH₃ (toluene)</b> + 2NaCl.</li>
<li>(iii) Grignard reagent CH₃MgBr is formed; with water it gives <b>CH₄</b> + Mg(OH)Br.</li>
</ol>
"""),
("Why is chloroform stored in closed, dark coloured bottles filled to the brim? Name one harmful effect each of DDT and freons. (2 marks)", """
<ol>
<li>In air and light chloroform is slowly oxidised to poisonous phosgene: 2CHCl₃ + O₂ → 2COCl₂ + 2HCl. Dark bottles cut out light; filling to the brim keeps out air.</li>
<li>DDT is not metabolised quickly, accumulates in fatty tissue and builds up along food chains. Freons release Cl radicals in the stratosphere that destroy the ozone layer.</li>
</ol>
"""),
],

"mistakes": [
("Mixing up SN1 and SN2 orders", "“3° halides react fastest by SN2.”", "SN2: CH₃X &gt; 1° &gt; 2° &gt; 3° (steric hindrance). SN1: 3° &gt; 2° &gt; 1° (carbocation stability)."),
("Aqueous vs alcoholic KOH", "R–X + alc. KOH → alcohol.", "Aqueous KOH → substitution (alcohol); <b>alcoholic</b> KOH → elimination (alkene)."),
("Saytzeff product", "2-bromobutane gives but-1-ene as major product.", "The more substituted alkene, <b>but-2-ene</b>, is major."),
("Ambident nucleophiles", "AgCN gives nitrile; AgNO₂ gives nitrite.", "KCN → R–CN, AgCN → R–NC; KNO₂ → R–O–N=O, AgNO₂ → R–NO₂."),
("Halogen as a director", "“Cl is activating because it is o/p directing.”", "Cl is <b>deactivating</b> (–I) yet <b>ortho/para directing</b> (+R)."),
("Order of conversion steps", "Benzene → nitrate → brominate to get p-bromonitrobenzene.", "Brominate first (o/p director), then nitrate; –NO₂ first gives the meta product."),
("Grignard conditions", "Writing RMgX formation without “dry ether”.", "Always write <b>dry ether</b>; any water destroys RMgX to give RH."),
],

"revision": [
"C–X bond: Cᵟ⁺–Xᵟ⁻; bond length rises and bond enthalpy falls from C–F to C–I.",
"Reactivity of R–X: RI > RBr > RCl > RF.",
"SOCl₂ is the best reagent for R–OH → R–Cl (SO₂ and HCl escape as gases).",
"Markovnikov: propene + HBr → 2-bromopropane; with peroxide → 1-bromopropane.",
"Finkelstein: NaI in dry acetone (NaCl/NaBr precipitate). Swarts: AgF, Hg₂F₂, CoF₂, SbF₃ → alkyl fluoride.",
"Sandmeyer: ArN₂⁺ + Cu₂Cl₂/HCl → ArCl; iodobenzene with KI, no Cu needed.",
"B.p.: rises with mass, falls with branching; p-dichlorobenzene has the highest m.p. (symmetry).",
"SN2: one step, rate = k[RX][Nu⁻], inversion, CH₃X > 1° > 2° > 3°.",
"SN1: two steps via carbocation, rate = k[RX], racemisation, 3° > 2° > 1°; favoured by polar protic solvents.",
"Chiral carbon = four different groups; enantiomers are non-superimposable mirror images; racemic mixture has zero rotation.",
"Alcoholic KOH → elimination; Saytzeff: more substituted alkene is major.",
"RMgX needs dry ether; reacts with water to give alkane.",
"Aryl halides resist nucleophiles: resonance, sp² carbon, unstable phenyl cation, ring repulsion. Dow's process: 623 K, 300 atm.",
"o/p –NO₂ groups make aryl halides more reactive to nucleophiles; meta –NO₂ has little effect.",
"Halogen on ring: deactivating but ortho/para directing; para product major.",
"CHCl₃ + O₂ (light) → COCl₂ (phosgene); freons deplete ozone; DDT accumulates in food chains.",
],

"practice": [
("cbse-class-12-chemistry-mock-papers.html", "Class 12 Chemistry mock papers"),
("virtual-labs/chemistry/40-organic-functional-group-identifier.html", "Organic functional group identifier virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
