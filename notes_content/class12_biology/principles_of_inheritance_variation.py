"""Class 12 Biology — Chapter 4: Principles of Inheritance and Variation (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "principles-of-inheritance-and-variation",
"class": "12", "subject": "Biology", "subject_slug": "biology", "number": 4,
"title": "Principles of Inheritance and Variation",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-09",
"unit": "Unit VII · Genetics and Evolution",
"description": "CBSE Class 12 Biology Chapter 4 notes: Mendel's laws, monohybrid and dihybrid crosses, test cross, incomplete dominance, co-dominance and ABO blood groups, pleiotropy, polygenic inheritance, chromosomal theory, linkage, sex determination, mutation, pedigree analysis and genetic disorders — with Punnett squares, board answers and common mistakes.",
"glance": """
<p><b>Inheritance</b> is how characters pass from parents to offspring; <b>variation</b> is how offspring differ from their parents. This chapter starts with Mendel's pea experiments and his three laws, moves to the cases that do not follow simple dominance, then links genes to chromosomes, linkage and sex determination. It ends with mutation, pedigree analysis and human genetic disorders. Unit VII (Genetics and Evolution) carries 20 marks, the heaviest unit in the paper.</p>
<ul>
  <li>Work <b>monohybrid, dihybrid and test crosses</b> with Punnett squares and give the phenotypic and genotypic ratios.</li>
  <li>Explain <b>incomplete dominance</b> (snapdragon), <b>co-dominance</b> and <b>multiple alleles</b> (ABO blood groups).</li>
  <li>Describe <b>linkage and recombination</b> from Morgan's Drosophila crosses.</li>
  <li>Explain <b>sex determination</b> in humans, birds and honey bees.</li>
  <li>Solve <b>X-linked crosses</b> (haemophilia, colour blindness) and compare Down's, Klinefelter's and Turner's syndromes.</li>
</ul>
""",
"concepts": [
("Heredity, variation and Mendel's experiments", """
<p><b>Genetics</b> studies inheritance and variation. Humans exploited variation in selective breeding long before it was understood (e.g. the Sahiwal cow of Punjab).</p>
<p><b>Gregor Mendel</b> carried out hybridisation experiments on the garden pea (<i>Pisum sativum</i>) for seven years (1856–1863). His work succeeded because he:</p>
<ul>
  <li>used <b>true-breeding lines</b> — plants that give the same trait over many generations of self-pollination (he picked 14 such varieties);</li>
  <li>studied <b>seven pairs of contrasting traits</b>, one pair at a time: stem height (tall/dwarf), flower colour (violet/white), flower position (axial/terminal), pod shape (inflated/constricted), pod colour (green/yellow), seed shape (round/wrinkled) and seed colour (yellow/green);</li>
  <li>used large samples and applied <b>statistics</b> to his counts.</li>
</ul>
"""),
("Inheritance of one gene — the monohybrid cross", """
<p>Mendel crossed true-breeding <b>tall</b> and <b>dwarf</b> plants. All the first-generation (<b>F₁</b>) plants were tall — none were intermediate. When F₁ plants were self-pollinated, the <b>F₂</b> had both tall and dwarf plants in about <b>3 : 1</b> (787 tall : 277 dwarf). The dwarf trait had not been lost; it was hidden in F₁ and reappeared in F₂.</p>
<p>Mendel concluded that something stable — a <b>factor</b> (now called a <b>gene</b>) — is passed unchanged from parent to offspring. Factors occur in <b>pairs</b>; the two forms of a gene that code for a pair of contrasting traits are <b>alleles</b>. Using T for tall and t for dwarf: TT and tt are <b>homozygous</b> (true-breeding), Tt is <b>heterozygous</b>. TT, Tt and tt are <b>genotypes</b>; tall and dwarf are <b>phenotypes</b>.</p>
<p>Each gamete carries only one allele. In F₁ (Tt), half the gametes carry T and half carry t, and they fuse at random. A <b>Punnett square</b> (devised by Reginald C. Punnett) shows the result:</p>
<p class="eq">F₂ phenotypes 3 tall : 1 dwarf · F₂ genotypes 1 TT : 2 Tt : 1 tt</p>
<p><b>Test cross:</b> a tall plant may be TT or Tt. Crossing it with the <b>recessive parent</b> (tt) reveals its genotype — all tall offspring mean TT; tall and dwarf in <b>1 : 1</b> mean Tt.</p>
"""),
("Mendel's first two laws", """
<p><b>Law of dominance.</b> (i) Characters are controlled by discrete units called factors; (ii) factors occur in pairs; (iii) in a dissimilar pair, one member (the <b>dominant</b>) expresses itself and the other (the <b>recessive</b>) does not. This explains why only one parental form appears in a monohybrid F₁ and why both appear in F₂.</p>
<p><b>Law of segregation.</b> The two alleles of a pair do not blend; they separate (segregate) during gamete formation so that each gamete receives only one of them. A homozygote makes one kind of gamete; a heterozygote makes two kinds in equal proportion.</p>
"""),
("Incomplete dominance", """
<p>Sometimes the F₁ is <b>intermediate</b> between the parents. In snapdragon (dog flower, <i>Antirrhinum</i> sp.), red-flowered (RR) × white-flowered (rr) gives <b>pink</b> F₁ (Rr). Selfing F₁ gives 1 red : 2 pink : 1 white — here the <b>phenotypic and genotypic ratios are the same, 1 : 2 : 1</b>. The alleles did not blend: red and white reappear unchanged in F₂.</p>
<p><b>What dominance really means.</b> Every gene carries information for a product, usually an enzyme. A normal allele makes a working enzyme; a modified allele may make a normal, less efficient or non-functional product. If the modified allele makes a non-functional product, the phenotype depends on the normal allele alone, so the normal allele is dominant and the modified one recessive. In pea seeds, one gene controls starch synthesis: BB seeds make large starch grains and are round; bb seeds have small grains and are wrinkled; Bb seeds are round but have <b>intermediate-sized</b> grains. So, judged by seed shape B is dominant, but judged by grain size the dominance is incomplete — dominance is not a property of the gene itself but depends on the phenotype we examine.</p>
"""),
("Co-dominance and multiple alleles — ABO blood groups", """
<p>In <b>co-dominance</b> the F₁ shows <b>both</b> parental characters fully. ABO blood groups are the standard example. A single gene <b>I</b> has three alleles, Iᴬ, Iᴮ and i. Iᴬ and Iᴮ make slightly different sugar polymers on the surface of red blood cells; i makes none. Iᴬ and Iᴮ are <b>completely dominant over i</b>, but when Iᴬ and Iᴮ are together <b>both are expressed</b> — co-dominance — giving group AB.</p>
<table><tr><th>Genotype</th><th>Blood group</th></tr>
<tr><td>IᴬIᴬ, Iᴬi</td><td>A</td></tr><tr><td>IᴮIᴮ, Iᴮi</td><td>B</td></tr><tr><td>IᴬIᴮ</td><td>AB</td></tr><tr><td>ii</td><td>O</td></tr></table>
<p>With three alleles there are <b>six genotypes</b> but only <b>four phenotypes</b>. ABO also shows <b>multiple alleles</b>: more than two alleles of a gene exist in a <b>population</b>, though any one person carries only two.</p>
"""),
("Inheritance of two genes — the law of independent assortment", """
<p>Mendel crossed plants differing in two characters: <b>round yellow</b> seeds (RRYY) × <b>wrinkled green</b> seeds (rryy). All F₁ seeds were round yellow (RrYy), showing round and yellow are dominant. On selfing, F₁ formed four kinds of gametes — RY, Ry, rY and ry — in equal numbers, and the F₂ appeared in the ratio</p>
<p class="eq">9 round yellow : 3 round green : 3 wrinkled yellow : 1 wrinkled green</p>
<p>Taken one character at a time, round : wrinkled = 12 : 4 = 3 : 1 and yellow : green = 3 : 1, so each gene still segregates as in a monohybrid cross. The 9 : 3 : 3 : 1 ratio is just (3 : 1) × (3 : 1).</p>
<p><b>Law of independent assortment:</b> when two pairs of traits are combined in a hybrid, the segregation of one pair of characters is independent of the other pair. A dihybrid test cross (RrYy × rryy) gives 1 : 1 : 1 : 1.</p>
"""),
("Chromosomal theory of inheritance", """
<p>Mendel's work (1865) was ignored until 1900, when de Vries, Correns and von Tschermak independently rediscovered it. Reasons for the neglect: poor communication, the idea of discrete factors that did not blend was new, mathematics in biology was unfamiliar, and Mendel could not show what factors physically were.</p>
<p>By 1900 microscopy had revealed chromosomes and their behaviour in meiosis. Chromosomes, like genes, occur in pairs, and the two members of each pair separate at meiosis — so <b>Sutton and Boveri</b> (1902) proposed that genes are located on chromosomes. Sutton united chromosomal segregation with Mendel's principles as the <b>chromosomal theory of inheritance</b>: the pairing and separation of homologous chromosomes leads to the segregation of the alleles they carry, and the independent orientation of different pairs at metaphase I explains independent assortment.</p>
<p><b>Thomas Hunt Morgan</b> proved the theory experimentally using the fruit fly <i>Drosophila melanogaster</i>, which can be grown on a simple synthetic medium, completes its life cycle in about <b>two weeks</b>, produces many progeny from one mating, shows clear differences between males and females, and has many hereditary variations visible under a low-power microscope.</p>
"""),
("Linkage and recombination", """
<p>Morgan made dihybrid crosses in Drosophila using <b>X-linked genes</b> — e.g. yellow body × white eyes, and white eyes × miniature wings. The F₂ ratios departed sharply from 9 : 3 : 3 : 1: parental combinations were far more frequent than new combinations, because the two genes did not assort independently.</p>
<p>Morgan called the physical association of genes on the same chromosome <b>linkage</b>, and the generation of non-parental gene combinations <b>recombination</b>. Genes are linked tightly and show little recombination when they are close together; distant genes show much more. For yellow body and white eye, recombination was only <b>1.3%</b>; for white eye and miniature wing it was <b>37.2%</b>.</p>
<p><b>Alfred Sturtevant</b>, Morgan's student, used the <b>frequency of recombination</b> between gene pairs on the same chromosome as a measure of the distance between them and so “mapped” gene positions — the basis of <b>genetic maps</b>, used today in genome sequencing.</p>
"""),
("Polygenic inheritance and pleiotropy", """
<p><b>Polygenic inheritance:</b> a trait controlled by <b>three or more genes</b>, usually showing a continuous range of phenotypes and also influenced by the environment — human height and <b>skin colour</b>. If skin colour is controlled by three genes A, B and C with dominant alleles adding dark pigment, AABBCC is darkest, aabbcc lightest, and AaBbCc intermediate. Each dominant allele adds an equal effect, so the phenotype reflects the <b>number</b> of dominant alleles, not which gene they are on.</p>
<p><b>Pleiotropy:</b> a <b>single gene affects several phenotypic traits</b>, usually because its product acts in a metabolic pathway that affects many characters. Example: <b>phenylketonuria</b> — one gene mutation causes mental retardation and reduced hair and skin pigmentation.</p>
"""),
("Sex determination", """
<p><b>Henking</b> (1891) saw that, during spermatogenesis in some insects, a nuclear structure he named the <b>X body</b> went to only half the sperms. It was later identified as the <b>X chromosome</b>; chromosomes involved in sex determination are <b>sex chromosomes</b>, the rest are <b>autosomes</b>.</p>
<ul>
  <li><b>XX–XO type</b> (grasshopper and many insects): females XX; males have one X and no other sex chromosome (XO), so males have one chromosome fewer.</li>
  <li><b>XX–XY type</b> (humans, Drosophila): females XX; males XY. The male produces two kinds of sperm (X or Y) — <b>male heterogamety</b>.</li>
  <li><b>ZW–ZZ type</b> (birds): females ZW produce two kinds of eggs; males are ZZ — <b>female heterogamety</b>.</li>
</ul>
<p><b>Humans:</b> 23 pairs of chromosomes — 22 pairs of autosomes plus XX (female) or XY (male). A man makes 50% sperms with 22 + X and 50% with 22 + Y; every egg is 22 + X. If an X-sperm fertilises the egg the child is a girl (44 + XX); if a Y-sperm does, a boy (44 + XY). So <b>the sperm decides the sex</b> of the child, and each pregnancy has a 50% chance of either sex — blaming the mother for the sex of a baby has no scientific basis.</p>
<p><b>Honey bee (haplodiploid system):</b> a fertilised egg (2n = 32) develops into a female — a queen or a worker. An unfertilised egg develops by <b>parthenogenesis</b> into a male drone (n = 16). Drones produce sperm by <b>mitosis</b>. Hence a drone has <b>no father</b> and cannot have sons, but has a grandfather and can have grandsons.</p>
"""),
("Mutation", """
<p><b>Mutation</b> is a change in the DNA sequence that alters the genotype and phenotype. Along with recombination it is a source of variation.</p>
<ul>
  <li><b>Chromosomal aberrations</b> — loss (deletion) or gain (insertion/duplication) of a segment of DNA; commonly seen in cancer cells.</li>
  <li><b>Point mutation</b> — change in a single base pair, e.g. sickle-cell anaemia.</li>
  <li><b>Frameshift mutation</b> — deletion or insertion of bases that shifts the reading frame.</li>
</ul>
<p>Chemical and physical agents that induce mutation, such as <b>UV radiation</b>, are <b>mutagens</b>.</p>
"""),
("Pedigree analysis", """
<p>Controlled crosses are impossible in humans, so inheritance is studied by tracing a trait through several generations of a family — <b>pedigree analysis</b>. Squares are males, circles females, shaded symbols affected individuals; a horizontal line joins mates (a double line for mating between relatives), and children hang from a line below in order of birth. Generations are numbered I, II, III… Pedigrees reveal whether a trait is dominant or recessive, and autosomal or sex-linked, and help genetic counselling. Traits studied this way include haemophilia, colour blindness, tongue rolling, widow's peak and free or attached ear lobes.</p>
"""),
("Mendelian disorders", """
<p>These are caused by a mutation in a <b>single gene</b> and follow Mendel's laws; they can be autosomal or sex-linked, dominant or recessive.</p>
<ul>
  <li><b>Haemophilia</b> — <b>X-linked recessive</b>. A protein of the blood-clotting cascade is affected, so a small cut bleeds non-stop. A heterozygous (carrier) female passes it to sons; females are very rarely affected, because a woman must inherit the allele from both a carrier mother and an affected father. Queen Victoria was a carrier, and several of her descendants were haemophilic.</li>
  <li><b>Sickle-cell anaemia</b> — <b>autosomal recessive</b>. A point mutation (GAG → GUG) puts <b>valine in place of glutamic acid</b> at the <b>sixth position</b> of the β-globin chain. Affected people are HbˢHbˢ; HbᴬHbˢ heterozygotes are unaffected carriers. Under low oxygen the abnormal haemoglobin polymerises and red cells become long, <b>sickle-shaped</b>.</li>
  <li><b>Phenylketonuria</b> — <b>autosomal recessive</b> inborn error of metabolism. The enzyme that converts phenylalanine to tyrosine is missing, so phenylalanine and its derivatives such as phenylpyruvic acid accumulate in the brain (mental retardation) and are excreted in urine.</li>
  <li><b>Thalassemia</b> — <b>autosomal recessive</b> blood disorder; reduced synthesis of α- or β-globin chains gives abnormal haemoglobin and anaemia. <b>α-thalassemia</b> involves genes HBA1 and HBA2 on <b>chromosome 16</b>; <b>β-thalassemia</b> involves gene HBB on <b>chromosome 11</b>. Thalassemia is a <b>quantitative</b> defect (too little globin); sickle-cell anaemia is a <b>qualitative</b> defect (wrong globin).</li>
  <li><b>Colour blindness</b> — <b>X-linked recessive</b> defect in red or green cones of the eye, so red and green cannot be told apart. About 8% of males but only 0.4% of females are affected; a carrier mother has a 50% chance of having a colour-blind son.</li>
</ul>
"""),
("Chromosomal disorders", """
<p>These arise from absence, excess or abnormal arrangement of chromosomes. Failure of chromatids to separate during cell division (<b>non-disjunction</b>) causes gain or loss of a chromosome — <b>aneuploidy</b>. Failure of cytokinesis after telophase gives a whole extra set — <b>polyploidy</b>, often seen in plants.</p>
<ul>
  <li><b>Down's syndrome</b> — <b>trisomy of chromosome 21</b> (47 chromosomes); described by Langdon Down (1866). Short stature, small round head, furrowed tongue, partially open mouth, a characteristic palm crease, and retarded physical, psychomotor and mental development.</li>
  <li><b>Klinefelter's syndrome</b> — an extra X in a male, <b>47, XXY</b>. Overall masculine development but some feminine features (development of breasts, gynaecomastia); sterile.</li>
  <li><b>Turner's syndrome</b> — absence of one X in a female, <b>45, X0</b>. Sterile, with rudimentary ovaries and lack of other secondary sexual characters.</li>
</ul>
"""),
],
"diagrams": [
("monohybrid", "Monohybrid cross in pea: tall (TT) × dwarf (tt). F₁ is all tall; F₂ shows 3 tall : 1 dwarf and 1 TT : 2 Tt : 1 tt.", """
<svg viewBox="0 0 580 400" role="img" aria-labelledby="t-mono" xmlns="http://www.w3.org/2000/svg">
<title id="t-mono">Monohybrid cross between tall and dwarf pea plants with F₂ Punnett square</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<g font-weight="700" fill="#1a3a6b"><text x="16" y="45">Parents (P)</text><text x="16" y="105">Gametes</text><text x="16" y="165">F₁ generation</text><text x="16" y="315">F₂ generation</text></g>
<rect x="160" y="22" width="110" height="40" rx="8" fill="#d3f9d8" stroke="#3a4a63" stroke-width="1.6"/>
<text x="215" y="39" text-anchor="middle" font-weight="700">Tall</text><text x="215" y="55" text-anchor="middle">TT</text>
<text x="300" y="48" text-anchor="middle" font-size="18" font-weight="700">×</text>
<rect x="330" y="22" width="110" height="40" rx="8" fill="#ffe8cc" stroke="#3a4a63" stroke-width="1.6"/>
<text x="385" y="39" text-anchor="middle" font-weight="700">Dwarf</text><text x="385" y="55" text-anchor="middle">tt</text>
<line x1="215" y1="62" x2="215" y2="84" stroke="#6b7280" stroke-width="1.4"/><line x1="385" y1="62" x2="385" y2="84" stroke="#6b7280" stroke-width="1.4"/>
<circle cx="215" cy="100" r="16" fill="#fff" stroke="#3a4a63" stroke-width="1.6"/><text x="215" y="105" text-anchor="middle" font-weight="700">T</text>
<circle cx="385" cy="100" r="16" fill="#fff" stroke="#3a4a63" stroke-width="1.6"/><text x="385" y="105" text-anchor="middle" font-weight="700">t</text>
<line x1="226" y1="112" x2="276" y2="142" stroke="#6b7280" stroke-width="1.4"/><line x1="374" y1="112" x2="324" y2="142" stroke="#6b7280" stroke-width="1.4"/>
<rect x="245" y="142" width="110" height="40" rx="8" fill="#d3f9d8" stroke="#3a4a63" stroke-width="1.6"/>
<text x="300" y="159" text-anchor="middle" font-weight="700">Tall</text><text x="300" y="175" text-anchor="middle">Tt</text>
<line x1="300" y1="182" x2="300" y2="204" stroke="#6b7280" stroke-width="1.4"/>
<text x="312" y="198" fill="#4b5563" font-size="12">selfed (Tt × Tt)</text>
<text x="300" y="224" text-anchor="middle" font-size="12" fill="#4b5563">male gametes</text>
<text x="255" y="246" text-anchor="middle" font-weight="700">T</text><text x="345" y="246" text-anchor="middle" font-weight="700">t</text>
<text x="176" y="314" text-anchor="middle" font-size="12" fill="#4b5563" transform="rotate(-90 176 314)">female gametes</text>
<text x="200" y="285" text-anchor="middle" font-weight="700">T</text><text x="200" y="345" text-anchor="middle" font-weight="700">t</text>
<rect x="210" y="254" width="90" height="60" fill="#d3f9d8" stroke="#3a4a63" stroke-width="1.4"/>
<rect x="300" y="254" width="90" height="60" fill="#d3f9d8" stroke="#3a4a63" stroke-width="1.4"/>
<rect x="210" y="314" width="90" height="60" fill="#d3f9d8" stroke="#3a4a63" stroke-width="1.4"/>
<rect x="300" y="314" width="90" height="60" fill="#ffe8cc" stroke="#3a4a63" stroke-width="1.4"/>
<g text-anchor="middle"><text x="255" y="282" font-weight="700">TT</text><text x="255" y="299" font-size="12">tall</text>
<text x="345" y="282" font-weight="700">Tt</text><text x="345" y="299" font-size="12">tall</text>
<text x="255" y="342" font-weight="700">Tt</text><text x="255" y="359" font-size="12">tall</text>
<text x="345" y="342" font-weight="700">tt</text><text x="345" y="359" font-size="12">dwarf</text></g>
<text x="412" y="282" font-weight="700">Phenotypic ratio</text><text x="412" y="300">3 tall : 1 dwarf</text>
<text x="412" y="336" font-weight="700">Genotypic ratio</text><text x="412" y="354">1 TT : 2 Tt : 1 tt</text>
<text x="300" y="394" text-anchor="middle" font-size="12" fill="#4b5563">Mendel's F₂ count: 787 tall : 277 dwarf ≈ 3 : 1</text>
</g>
</svg>
"""),
("dihybrid", "Dihybrid cross: round yellow (RRYY) × wrinkled green (rryy). The F₁ (RrYy) forms four kinds of gametes, giving 9 : 3 : 3 : 1 in F₂.", """
<svg viewBox="0 0 650 460" role="img" aria-labelledby="t-di" xmlns="http://www.w3.org/2000/svg">
<title id="t-di">Dihybrid cross in pea with a 4 by 4 Punnett square for the F₂ generation</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<g font-weight="700" fill="#1a3a6b"><text x="16" y="45">Parents (P)</text><text x="16" y="100">Gametes</text><text x="16" y="146">F₁ generation</text><text x="16" y="305">F₂</text></g>
<rect x="150" y="22" width="140" height="40" rx="8" fill="#fff3bf" stroke="#3a4a63" stroke-width="1.6"/>
<text x="220" y="39" text-anchor="middle" font-weight="700">Round yellow</text><text x="220" y="55" text-anchor="middle">RRYY</text>
<text x="325" y="48" text-anchor="middle" font-size="18" font-weight="700">×</text>
<rect x="360" y="22" width="140" height="40" rx="8" fill="#b8e0c4" stroke="#3a4a63" stroke-width="1.6"/>
<text x="430" y="39" text-anchor="middle" font-weight="700">Wrinkled green</text><text x="430" y="55" text-anchor="middle">rryy</text>
<line x1="220" y1="62" x2="220" y2="78" stroke="#6b7280" stroke-width="1.4"/><line x1="430" y1="62" x2="430" y2="78" stroke="#6b7280" stroke-width="1.4"/>
<circle cx="220" cy="95" r="17" fill="#fff" stroke="#3a4a63" stroke-width="1.6"/><text x="220" y="100" text-anchor="middle" font-weight="700">RY</text>
<circle cx="430" cy="95" r="17" fill="#fff" stroke="#3a4a63" stroke-width="1.6"/><text x="430" y="100" text-anchor="middle" font-weight="700">ry</text>
<line x1="234" y1="105" x2="268" y2="124" stroke="#6b7280" stroke-width="1.4"/><line x1="416" y1="105" x2="382" y2="124" stroke="#6b7280" stroke-width="1.4"/>
<rect x="240" y="124" width="170" height="36" rx="8" fill="#fff3bf" stroke="#3a4a63" stroke-width="1.6"/>
<text x="325" y="147" text-anchor="middle"><tspan font-weight="700">RrYy</tspan> (round yellow)</text>
<text x="420" y="147" font-size="12" fill="#4b5563">→ selfed</text>
<text x="310" y="180" text-anchor="middle" font-size="12" fill="#4b5563">male gametes</text>
<g font-weight="700" text-anchor="middle"><text x="190" y="198">RY</text><text x="270" y="198">Ry</text><text x="350" y="198">rY</text><text x="430" y="198">ry</text>
<text x="128" y="235">RY</text><text x="128" y="285">Ry</text><text x="128" y="335">rY</text><text x="128" y="385">ry</text></g>
<text x="86" y="305" text-anchor="middle" font-size="12" fill="#4b5563" transform="rotate(-90 86 305)">female gametes</text>
<g text-anchor="middle">
<rect x="150" y="205" width="80" height="50" fill="#fff3bf" stroke="#3a4a63"/><text x="190" y="235">RRYY</text>
<rect x="230" y="205" width="80" height="50" fill="#fff3bf" stroke="#3a4a63"/><text x="270" y="235">RRYy</text>
<rect x="310" y="205" width="80" height="50" fill="#fff3bf" stroke="#3a4a63"/><text x="350" y="235">RrYY</text>
<rect x="390" y="205" width="80" height="50" fill="#fff3bf" stroke="#3a4a63"/><text x="430" y="235">RrYy</text>
<rect x="150" y="255" width="80" height="50" fill="#fff3bf" stroke="#3a4a63"/><text x="190" y="285">RRYy</text>
<rect x="230" y="255" width="80" height="50" fill="#d3f9d8" stroke="#3a4a63"/><text x="270" y="285">RRyy</text>
<rect x="310" y="255" width="80" height="50" fill="#fff3bf" stroke="#3a4a63"/><text x="350" y="285">RrYy</text>
<rect x="390" y="255" width="80" height="50" fill="#d3f9d8" stroke="#3a4a63"/><text x="430" y="285">Rryy</text>
<rect x="150" y="305" width="80" height="50" fill="#fff3bf" stroke="#3a4a63"/><text x="190" y="335">RrYY</text>
<rect x="230" y="305" width="80" height="50" fill="#fff3bf" stroke="#3a4a63"/><text x="270" y="335">RrYy</text>
<rect x="310" y="305" width="80" height="50" fill="#ffe0b3" stroke="#3a4a63"/><text x="350" y="335">rrYY</text>
<rect x="390" y="305" width="80" height="50" fill="#ffe0b3" stroke="#3a4a63"/><text x="430" y="335">rrYy</text>
<rect x="150" y="355" width="80" height="50" fill="#fff3bf" stroke="#3a4a63"/><text x="190" y="385">RrYy</text>
<rect x="230" y="355" width="80" height="50" fill="#d3f9d8" stroke="#3a4a63"/><text x="270" y="385">Rryy</text>
<rect x="310" y="355" width="80" height="50" fill="#ffe0b3" stroke="#3a4a63"/><text x="350" y="385">rrYy</text>
<rect x="390" y="355" width="80" height="50" fill="#b8e0c4" stroke="#3a4a63"/><text x="430" y="385">rryy</text>
</g>
<rect x="150" y="205" width="320" height="200" fill="none" stroke="#3a4a63" stroke-width="2"/>
<rect x="490" y="212" width="20" height="20" fill="#fff3bf" stroke="#3a4a63"/><text x="518" y="221" font-weight="700">Round yellow</text><text x="518" y="237">9 / 16</text>
<rect x="490" y="262" width="20" height="20" fill="#d3f9d8" stroke="#3a4a63"/><text x="518" y="271" font-weight="700">Round green</text><text x="518" y="287">3 / 16</text>
<rect x="490" y="312" width="20" height="20" fill="#ffe0b3" stroke="#3a4a63"/><text x="518" y="321" font-weight="700">Wrinkled yellow</text><text x="518" y="337">3 / 16</text>
<rect x="490" y="362" width="20" height="20" fill="#b8e0c4" stroke="#3a4a63"/><text x="518" y="371" font-weight="700">Wrinkled green</text><text x="518" y="387">1 / 16</text>
<text x="310" y="440" text-anchor="middle">F₂ phenotypic ratio <tspan font-weight="700">9 : 3 : 3 : 1</tspan> (Mendel counted 315 : 108 : 101 : 32)</text>
</g>
</svg>
"""),
("pedigree", "Symbols used in human pedigree analysis.", """
<svg viewBox="0 0 640 330" role="img" aria-labelledby="t-ped" xmlns="http://www.w3.org/2000/svg">
<title id="t-ped">Standard pedigree analysis symbols</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" stroke-width="2">
<line x1="320" y1="14" x2="320" y2="316" stroke="#e5e7eb" stroke-width="1"/>
<!-- column 1 -->
<rect x="58" y="24" width="28" height="28" fill="#fff" stroke="#1f2937"/><text x="140" y="43">Male</text>
<circle cx="72" cy="113" r="15" fill="#fff" stroke="#1f2937"/><text x="140" y="118">Female</text>
<path d="M72 168 L90 186 L72 204 L54 186 Z" fill="#fff" stroke="#1f2937"/><text x="140" y="191">Sex unspecified</text>
<rect x="38" y="250" width="28" height="28" fill="#1a3a6b" stroke="#1f2937"/><circle cx="96" cy="264" r="15" fill="#1a3a6b" stroke="#1f2937"/>
<text x="140" y="260">Affected</text><text x="140" y="276">individuals</text>
<!-- column 2 -->
<rect x="338" y="24" width="26" height="26" fill="#fff" stroke="#1f2937"/><line x1="364" y1="37" x2="402" y2="37" stroke="#1f2937"/><circle cx="415" cy="37" r="13" fill="#fff" stroke="#1f2937"/>
<text x="452" y="43">Mating</text>
<rect x="338" y="100" width="26" height="26" fill="#fff" stroke="#1f2937"/><line x1="364" y1="109" x2="402" y2="109" stroke="#1f2937"/><line x1="364" y1="117" x2="402" y2="117" stroke="#1f2937"/><circle cx="415" cy="113" r="13" fill="#fff" stroke="#1f2937"/>
<text x="452" y="110">Mating between</text><text x="452" y="126">relatives (consanguineous)</text>
<rect x="340" y="158" width="22" height="22" fill="#fff" stroke="#1f2937"/><line x1="362" y1="169" x2="402" y2="169" stroke="#1f2937"/><circle cx="413" cy="169" r="11" fill="#fff" stroke="#1f2937"/>
<line x1="382" y1="169" x2="382" y2="190" stroke="#1f2937"/><line x1="356" y1="190" x2="408" y2="190" stroke="#1f2937"/>
<line x1="356" y1="190" x2="356" y2="200" stroke="#1f2937"/><line x1="408" y1="190" x2="408" y2="200" stroke="#1f2937"/>
<rect x="346" y="200" width="20" height="20" fill="#fff" stroke="#1f2937"/><circle cx="408" cy="210" r="10" fill="#fff" stroke="#1f2937"/>
<text x="452" y="180">Parents above and</text><text x="452" y="196">children below, in order</text><text x="452" y="212">of birth (1st on the left)</text>
<path d="M382 244 L402 264 L382 284 L362 264 Z" fill="#fff" stroke="#1f2937"/><text x="382" y="269" text-anchor="middle" font-weight="700" stroke="none">5</text>
<text x="452" y="260">Five unaffected</text><text x="452" y="276">offspring</text>
</g>
</svg>
"""),
("sex-determination", "Sex determination in humans (XX–XY type): the sperm decides the sex of the child, giving a 1 : 1 ratio.", """
<svg viewBox="0 0 580 330" role="img" aria-labelledby="t-sex" xmlns="http://www.w3.org/2000/svg">
<title id="t-sex">Sex determination in humans by X and Y sperms</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<g font-weight="700" fill="#1a3a6b"><text x="16" y="47">Parents</text><text x="16" y="152">Gametes</text><text x="16" y="262">Offspring</text></g>
<rect x="110" y="22" width="140" height="44" rx="8" fill="#dbeafe" stroke="#3a4a63" stroke-width="1.6"/>
<text x="180" y="40" text-anchor="middle" font-weight="700">Father</text><text x="180" y="57" text-anchor="middle">44 + XY</text>
<text x="180" y="84" text-anchor="middle" font-size="12" fill="#4b5563">heterogametic: 2 kinds of sperm</text>
<text x="315" y="50" text-anchor="middle" font-size="18" font-weight="700">×</text>
<rect x="380" y="22" width="140" height="44" rx="8" fill="#fce7f3" stroke="#3a4a63" stroke-width="1.6"/>
<text x="450" y="40" text-anchor="middle" font-weight="700">Mother</text><text x="450" y="57" text-anchor="middle">44 + XX</text>
<text x="450" y="84" text-anchor="middle" font-size="12" fill="#4b5563">homogametic: 1 kind of egg</text>
<line x1="160" y1="92" x2="130" y2="124" stroke="#6b7280" stroke-width="1.4"/><line x1="200" y1="92" x2="230" y2="124" stroke="#6b7280" stroke-width="1.4"/>
<line x1="450" y1="92" x2="450" y2="122" stroke="#6b7280" stroke-width="1.4"/>
<circle cx="125" cy="148" r="25" fill="#fff" stroke="#3a4a63" stroke-width="1.6"/><text x="125" y="153" text-anchor="middle" font-weight="700">22 + X</text>
<circle cx="235" cy="148" r="25" fill="#fff" stroke="#3a4a63" stroke-width="1.6"/><text x="235" y="153" text-anchor="middle" font-weight="700">22 + Y</text>
<circle cx="450" cy="148" r="25" fill="#fff" stroke="#3a4a63" stroke-width="1.6"/><text x="450" y="153" text-anchor="middle" font-weight="700">22 + X</text>
<line x1="132" y1="173" x2="160" y2="236" stroke="#6b7280" stroke-width="1.4"/>
<line x1="428" y1="162" x2="214" y2="236" stroke="#6b7280" stroke-width="1.4"/>
<line x1="248" y1="171" x2="366" y2="236" stroke="#6b7280" stroke-width="1.4"/>
<line x1="456" y1="173" x2="430" y2="236" stroke="#6b7280" stroke-width="1.4"/>
<rect x="110" y="236" width="140" height="44" rx="8" fill="#fce7f3" stroke="#3a4a63" stroke-width="1.6"/>
<text x="180" y="254" text-anchor="middle" font-weight="700">44 + XX</text><text x="180" y="271" text-anchor="middle">Daughter (50%)</text>
<rect x="330" y="236" width="140" height="44" rx="8" fill="#dbeafe" stroke="#3a4a63" stroke-width="1.6"/>
<text x="400" y="254" text-anchor="middle" font-weight="700">44 + XY</text><text x="400" y="271" text-anchor="middle">Son (50%)</text>
<text x="290" y="315" text-anchor="middle">X-sperm + egg → girl · Y-sperm + egg → boy · ratio <tspan font-weight="700">1 : 1</tspan></text>
</g>
</svg>
"""),
("haemophilia", "X-linked recessive inheritance of haemophilia: carrier mother × normal father. Half the sons are haemophilic; half the daughters are carriers.", """
<svg viewBox="0 0 580 340" role="img" aria-labelledby="t-hae" xmlns="http://www.w3.org/2000/svg">
<title id="t-hae">Punnett square for a carrier mother and a normal father for haemophilia</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<rect x="70" y="18" width="180" height="44" rx="8" fill="#fce7f3" stroke="#3a4a63" stroke-width="1.6"/>
<text x="160" y="36" text-anchor="middle" font-weight="700">Carrier mother</text><text x="160" y="53" text-anchor="middle">XXʰ</text>
<text x="290" y="46" text-anchor="middle" font-size="18" font-weight="700">×</text>
<rect x="330" y="18" width="180" height="44" rx="8" fill="#dbeafe" stroke="#3a4a63" stroke-width="1.6"/>
<text x="420" y="36" text-anchor="middle" font-weight="700">Normal father</text><text x="420" y="53" text-anchor="middle">XY</text>
<text x="290" y="92" text-anchor="middle" font-size="12" fill="#4b5563">father's sperms</text>
<g font-weight="700" text-anchor="middle"><text x="230" y="114">X</text><text x="370" y="114">Y</text>
<text x="146" y="158">X</text><text x="146" y="228">Xʰ</text></g>
<text x="104" y="193" text-anchor="middle" font-size="12" fill="#4b5563" transform="rotate(-90 104 193)">mother's eggs</text>
<rect x="160" y="122" width="140" height="70" fill="#fce7f3" stroke="#3a4a63" stroke-width="1.4"/>
<rect x="300" y="122" width="140" height="70" fill="#dbeafe" stroke="#3a4a63" stroke-width="1.4"/>
<rect x="160" y="192" width="140" height="70" fill="#fbcfe8" stroke="#3a4a63" stroke-width="1.4"/>
<rect x="300" y="192" width="140" height="70" fill="#fecaca" stroke="#b91c1c" stroke-width="2"/>
<g text-anchor="middle"><text x="230" y="152" font-weight="700">XX</text><text x="230" y="170" font-size="12">normal daughter</text>
<text x="370" y="152" font-weight="700">XY</text><text x="370" y="170" font-size="12">normal son</text>
<text x="230" y="222" font-weight="700">XXʰ</text><text x="230" y="240" font-size="12">carrier daughter</text>
<text x="370" y="222" font-weight="700">XʰY</text><text x="370" y="240" font-size="12" fill="#b91c1c" font-weight="700">haemophilic son</text></g>
<text x="460" y="150" font-size="12" fill="#4b5563">X = normal allele</text>
<text x="460" y="168" font-size="12" fill="#4b5563">Xʰ = haemophilia</text>
<text x="460" y="186" font-size="12" fill="#4b5563">allele (recessive)</text>
<text x="290" y="292" text-anchor="middle">Daughters: 50% normal, 50% carriers · Sons: 50% normal, 50% haemophilic</text>
<text x="290" y="314" text-anchor="middle" font-size="12" fill="#4b5563">The Y chromosome carries no allele for this gene, so one Xʰ is enough to affect a son.</text>
</g>
</svg>
"""),
],
"formulas": [
("Monohybrid F₂ (complete dominance)", "Tt × Tt → 3 : 1 phenotypes; 1 : 2 : 1 genotypes", "tall × dwarf → 787 : 277 ≈ 3 : 1"),
("Monohybrid test cross", "Tt × tt → 1 : 1", "TT × tt → all tall"),
("Dihybrid F₂", "RrYy × RrYy → 9 : 3 : 3 : 1", "(3 : 1) × (3 : 1); 16 combinations, 9 genotypes"),
("Dihybrid test cross", "RrYy × rryy → 1 : 1 : 1 : 1", "RY : Ry : rY : ry"),
("Incomplete dominance F₂", "Rr × Rr → 1 : 2 : 1 (phenotype = genotype)", "snapdragon: red : pink : white"),
("Co-dominance", "both alleles expressed in heterozygote", "IᴬIᴮ → blood group AB"),
("Multiple alleles (ABO)", "3 alleles → 6 genotypes, 4 phenotypes", "Iᴬ, Iᴮ, i"),
("Polygenic inheritance", "3 or more genes, additive effect", "skin colour AaBbCc (intermediate)"),
("Pleiotropy", "one gene → many traits", "phenylketonuria"),
("Recombination frequency", "% recombinants ∝ distance between linked genes", "y–w 1.3%; w–m 37.2%"),
("Sex determination", "XX–XO · XX–XY · ZW–ZZ · haplodiploidy", "grasshopper · humans · birds · honey bee"),
("X-linked recessive cross", "XXʰ × XY → ½ sons affected, ½ daughters carriers", "haemophilia, colour blindness"),
("Aneuploidy", "2n ± 1 by non-disjunction", "47 (trisomy 21); 47, XXY; 45, X0"),
],
"worked": [
("A tall pea plant crossed with a dwarf plant gives 52 tall and 49 dwarf offspring. What is the genotype of the tall parent? Name this kind of cross and state its use. (2 marks)", """
<ol>
<li>Offspring are in about 1 : 1 (52 : 49). A dwarf parent (tt) gives only t gametes, so the tall parent must give T and t gametes equally — its genotype is <b>Tt</b>.</li>
<li>Tt × tt → 1 Tt (tall) : 1 tt (dwarf). Crossing an organism of dominant phenotype with the recessive parent is a <b>test cross</b>; it is used to find out whether the dominant-looking organism is homozygous or heterozygous.</li>
</ol>
"""),
("In snapdragon, a red-flowered plant (RR) is crossed with a white-flowered plant (rr). Work out the F₁ and F₂ and explain why the phenotypic and genotypic ratios in F₂ are the same. (3 marks)", """
<ol>
<li>P: RR (red) × rr (white) → gametes R and r → F₁: <b>Rr, pink</b> (intermediate, because neither allele is completely dominant).</li>
<li>F₁ selfed: Rr × Rr → gametes R, r from each parent → F₂: 1 RR : 2 Rr : 1 rr.</li>
<li>Phenotypes: <b>1 red : 2 pink : 1 white</b>. Since the heterozygote has its own (pink) phenotype, each genotype has a distinct phenotype, so the two ratios coincide at <b>1 : 2 : 1</b>. Red and white reappear unchanged in F₂, showing the alleles did not blend.</li>
</ol>
"""),
("A man with blood group A marries a woman with blood group B. Their first child has blood group O. Give the genotypes of the parents and the possible blood groups of their other children, with the probability of each. (3 marks)", """
<ol>
<li>A group O child is ii, so it received an i allele from each parent. The father must be <b>Iᴬi</b> and the mother <b>Iᴮi</b>.</li>
<li>Gametes: father Iᴬ, i; mother Iᴮ, i.</li>
<li>Offspring: IᴬIᴮ (AB), Iᴬi (A), Iᴮi (B), ii (O).</li>
</ol>
<p class="ans">Each child has a <b>¼ (25%)</b> chance of being group <b>A, B, AB or O</b>. Group AB shows co-dominance of Iᴬ and Iᴮ; the existence of three alleles of gene I shows multiple allelism.</p>
"""),
("A woman whose father was haemophilic marries a normal man. Work out the chance that (a) a son, (b) a daughter will be haemophilic, and (c) a daughter will be a carrier. (3 marks)", """
<ol>
<li>The woman received her father's only X, which carried the allele, so she is a <b>carrier, XXʰ</b> (she is normal because she has one normal X). The man is <b>XY</b>.</li>
<li>Cross: XXʰ × XY → XX (normal daughter), XXʰ (carrier daughter), XY (normal son), XʰY (haemophilic son).</li>
<li>(a) Among sons: <b>50%</b> haemophilic. (b) Among daughters: <b>0%</b> haemophilic — each receives the father's normal X. (c) Among daughters: <b>50%</b> carriers.</li>
</ol>
"""),
("Explain sex determination in the honey bee. Why is it said that a drone has a grandfather but no father? (2 marks)", """
<ol>
<li>A queen's <b>fertilised</b> eggs (2n = 32) develop into females — queens or workers. <b>Unfertilised</b> eggs develop by parthenogenesis into males (drones, n = 16). This is the <b>haplodiploid</b> system.</li>
<li>A drone develops from an unfertilised egg, so it has a mother (the queen) but no father. The queen herself came from a fertilised egg, so she had a father — the drone's grandfather. (Drones form sperm by mitosis and so cannot have sons, only grandsons.)</li>
</ol>
"""),
("Name the disorder and give two symptoms: (a) trisomy of chromosome 21, (b) karyotype 47, XXY, (c) karyotype 45, X0. State how such conditions arise. (3 marks)", """
<ol>
<li>(a) <b>Down's syndrome</b> — short stature with a small round head; furrowed tongue and partially open mouth; broad palm with a characteristic crease; retarded physical, psychomotor and mental development.</li>
<li>(b) <b>Klinefelter's syndrome</b> (male) — overall masculine build but development of breasts (gynaecomastia); sterile.</li>
<li>(c) <b>Turner's syndrome</b> (female) — sterile with rudimentary ovaries; lack of other secondary sexual characters.</li>
<li>All three are <b>aneuploidies</b>: chromatids or homologous chromosomes fail to separate during meiosis (<b>non-disjunction</b>), so a gamete carries one chromosome too many or too few.</li>
</ol>
"""),
("With a Punnett square, explain the dihybrid cross between pea plants with round yellow and wrinkled green seeds up to F₂. State the law it establishes, and give the result of a test cross of the F₁. (5 marks)", """
<ol>
<li>P: <b>RRYY</b> (round yellow) × <b>rryy</b> (wrinkled green). Gametes: RY and ry.</li>
<li>F₁: <b>RrYy</b> — all round yellow, so round (R) and yellow (Y) are dominant.</li>
<li>F₁ selfed: each F₁ plant forms four kinds of gametes in equal numbers — RY, Ry, rY, ry — because the R/r and Y/y pairs separate independently.</li>
<li>Random fusion gives 4 × 4 = 16 combinations (see Fig. 2): <b>9 round yellow : 3 round green : 3 wrinkled yellow : 1 wrinkled green</b>. Mendel's counts were 315 : 108 : 101 : 32 out of 556, close to the expected 312.75 : 104.25 : 104.25 : 34.75.</li>
<li>Each character alone still gives 3 : 1 (round 12 : wrinkled 4; yellow 12 : green 4), so the two genes behave independently: <b>Law of independent assortment</b> — when two pairs of traits are combined in a hybrid, segregation of one pair is independent of the other.</li>
<li>Test cross: RrYy × rryy → RrYy : Rryy : rrYy : rryy = <b>1 round yellow : 1 round green : 1 wrinkled yellow : 1 wrinkled green</b>.</li>
</ol>
"""),
("What are linkage and recombination? Describe how Morgan's dihybrid crosses in Drosophila led to these ideas, and how recombination frequency was used to map genes. (5 marks)", """
<ol>
<li><b>Linkage:</b> the physical association of two or more genes on the same chromosome, so that they tend to be inherited together. <b>Recombination:</b> the generation of non-parental combinations of genes (by crossing over between homologous chromosomes in meiosis).</li>
<li>Morgan crossed Drosophila differing in two X-linked characters, e.g. yellow-bodied, white-eyed females × wild-type (brown-bodied, red-eyed) males, and intercrossed the F₁.</li>
<li>The F₂ did not show 9 : 3 : 3 : 1. Parental combinations were much more frequent than recombinants, so the two genes were not assorting independently — they lay on the same chromosome.</li>
<li>The amount of recombination depended on the gene pair: yellow body and white eye gave only <b>1.3%</b> recombinants (tightly linked); white eye and miniature wing gave <b>37.2%</b> (loosely linked). Genes close together recombine less because crossing over between them is less likely.</li>
<li><b>Sturtevant</b> used recombination frequency as a measure of the distance between genes on a chromosome and placed genes in order on <b>genetic maps</b>; such maps were later a starting point for genome sequencing projects.</li>
</ol>
"""),
],
"mistakes": [
("Mixing up the two ratios", "“Monohybrid F₂ genotypic ratio is 3 : 1.”", "Phenotypic 3 : 1; genotypic 1 : 2 : 1 (TT : Tt : tt)."),
("Confusing incomplete and co-dominance", "“AB blood group is incomplete dominance; pink snapdragon is co-dominance.”", "Pink = intermediate = incomplete dominance; AB = both expressed fully = co-dominance."),
("Writing ABO genotypes wrongly", "“Group O is OO” or “AB has genotype AB.”", "Use the gene I: O = ii, AB = IᴬIᴮ, A = IᴬIᴬ or Iᴬi."),
("Saying the mother decides the child's sex", "“The child's sex depends on the egg.”", "All eggs are 22 + X; the sperm (22 + X or 22 + Y) decides the sex."),
("Giving the wrong sex the heterogamety", "“In birds males are heterogametic (ZW).”", "Birds: females ZW (heterogametic), males ZZ."),
("Calling haemophilia common in women", "“A carrier mother has haemophilic daughters.”", "Daughters of a carrier mother and normal father are normal or carriers; only sons are affected."),
("Mixing up the chromosomal syndromes", "“Turner's syndrome is 47, XXY” or “Down's is a sex-chromosome defect.”", "Down's = trisomy 21 (autosome); Klinefelter's = 47, XXY; Turner's = 45, X0."),
],
"revision": [
"Mendel: garden pea, 1856–63, 7 pairs of contrasting traits, true-breeding lines, statistics.",
"Monohybrid F₂: 3 : 1 phenotype, 1 : 2 : 1 genotype; test cross Tt × tt → 1 : 1.",
"Law of dominance and law of segregation (one allele per gamete) come from the monohybrid cross.",
"Dihybrid F₂: 9 : 3 : 3 : 1; dihybrid test cross 1 : 1 : 1 : 1 → law of independent assortment.",
"Incomplete dominance: snapdragon red × white → pink F₁; F₂ 1 red : 2 pink : 1 white.",
"Co-dominance + multiple alleles: ABO, alleles Iᴬ, Iᴮ, i → 6 genotypes, 4 blood groups.",
"Pleiotropy: one gene, many effects (phenylketonuria). Polygenic: many genes, one trait (skin colour, height).",
"Chromosomal theory: Sutton and Boveri; proved by Morgan with Drosophila (2-week life cycle).",
"Linkage: genes on the same chromosome; y–w 1.3%, w–m 37.2% recombination; Sturtevant made gene maps.",
"Henking (1891) named the X body. XO: grasshopper; XY: humans, Drosophila; ZW female: birds.",
"Humans: sperm decides sex (22 + X or 22 + Y); every egg is 22 + X; 50% chance of a boy each time.",
"Honey bee: fertilised egg → female (2n = 32); unfertilised egg → drone (n = 16) by parthenogenesis.",
"Mutation: chromosomal aberration, point (sickle-cell) or frameshift; UV is a mutagen.",
"X-linked recessive: haemophilia, colour blindness (8% males, 0.4% females). Autosomal recessive: sickle-cell, PKU, thalassemia.",
"Sickle-cell: Glu → Val at 6th position of β-globin (GAG → GUG). Thalassemia: α (chr 16), β (chr 11) — quantitative defect.",
"Down's = trisomy 21; Klinefelter's = 47, XXY (sterile male); Turner's = 45, X0 (sterile female).",
],
"practice": [
("chapters/genetics-evolution-12.html", "Genetics and Evolution quiz"),
("cbse-class-12-biology-mock-papers.html", "Class 12 Biology mock papers"),
("virtual-labs/biology/35-monohybrid-inheritance-simulator.html", "Monohybrid inheritance simulator"),
("virtual-labs/biology/36-human-karyotype-explorer.html", "Human karyotype explorer"),
("formula-board/", "Formula Board revision cards"),
],
}
