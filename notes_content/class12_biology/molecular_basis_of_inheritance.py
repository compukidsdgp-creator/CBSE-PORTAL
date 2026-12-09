"""Class 12 Biology — Chapter 5: Molecular Basis of Inheritance (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "molecular-basis-of-inheritance",
"class": "12", "subject": "Biology", "subject_slug": "biology", "number": 5,
"title": "Molecular Basis of Inheritance",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-09",
"unit": "Unit VII · Genetics and Evolution",
"description": "CBSE Class 12 Biology Chapter 5 notes: structure and packaging of DNA, search for the genetic material (Griffith, Avery, Hershey–Chase), RNA world, semi-conservative replication (Meselson–Stahl), transcription, genetic code, translation, lac operon, Human Genome Project and DNA fingerprinting — with labelled diagrams, board answers and common mistakes.",
"glance": """
<p>This chapter explains inheritance at the level of molecules. It begins with the chemistry of DNA and the double helix, shows how 2 m of human DNA is packed into a nucleus, and retraces the experiments that proved DNA is the genetic material. It then follows the flow of information set out in the <b>central dogma</b> — replication, transcription and translation — and shows how bacteria switch genes on and off through the <b>lac operon</b>. It closes with the <b>Human Genome Project</b> and <b>DNA fingerprinting</b>. Unit VII (Genetics and Evolution) carries 20 marks, and this chapter supplies most of its long answers.</p>
<ul>
  <li>Draw and label a <b>DNA double helix</b> segment; apply <b>Chargaff's rules</b> and the 0.34 nm rise per base pair in numericals.</li>
  <li>Describe <b>Hershey–Chase</b> and <b>Meselson–Stahl</b> experiments with their conclusions.</li>
  <li>Draw a <b>replication fork</b> (leading and lagging strands) and a <b>transcription unit</b>.</li>
  <li>Explain the <b>lac operon</b> with a diagram — the most frequent 5-mark question.</li>
  <li>List the steps of <b>DNA fingerprinting</b> and the salient features of the <b>Human Genome Project</b>.</li>
</ul>
""",
"concepts": [
("Structure of a polynucleotide chain", """
<p>DNA is a long polymer of <b>deoxyribonucleotides</b>; RNA is a polymer of ribonucleotides. Genome sizes: phage φ×174 — 5386 nucleotides; phage lambda — 48,502 bp; <i>E. coli</i> — 4.6 × 10⁶ bp; haploid human — 3.3 × 10⁹ bp.</p>
<p>A <b>nucleotide</b> = nitrogenous base + pentose sugar (deoxyribose in DNA, ribose in RNA) + phosphate. Bases are <b>purines</b> (adenine, guanine) or <b>pyrimidines</b> (cytosine; thymine in DNA, uracil in RNA).</p>
<ul>
  <li>Base + sugar via an <b>N-glycosidic linkage</b> = <b>nucleoside</b>; + phosphate at 5′-OH via a <b>phosphoester linkage</b> = <b>nucleotide</b>.</li>
  <li>Nucleotides join by <b>3′–5′ phosphodiester linkages</b>; a chain has a free phosphate at the <b>5′ end</b> and a free 3′-OH at the <b>3′ end</b>. Sugar–phosphate forms the backbone; bases project from it.</li>
  <li>RNA ribose has an extra <b>2′-OH</b>; uracil replaces thymine (5-methyl uracil).</li>
</ul>
<p>Friedrich Meischer (1869) first isolated DNA (“nuclein”). From X-ray diffraction data of Wilkins and Franklin, <b>Watson and Crick</b> (1953) proposed the <b>double helix</b>; a key clue was <b>Chargaff's</b> rule that in dsDNA A : T and G : C are each 1.</p>
<ul>
  <li>Two chains, backbone outside, bases inside; the chains are <b>antiparallel</b> (5′→3′ and 3′→5′).</li>
  <li><b>A = T (two H-bonds)</b>, <b>G ≡ C (three H-bonds)</b>; a purine always faces a pyrimidine, giving a uniform width of about 2 nm.</li>
  <li><b>Right-handed</b> coil; pitch <b>3.4 nm</b>, about <b>10 bp per turn</b>, so <b>0.34 nm</b> between base pairs. Stacking of base pairs adds stability.</li>
</ul>
<p class="eq">Length of DNA = number of bp × 0.34 nm  ·  in dsDNA: A = T, G = C, (A + G) = (C + T)</p>
<p>Crick's <b>central dogma</b>: DNA → RNA → protein. In retroviruses, information flows from RNA to DNA (reverse transcription).</p>
"""),
("Packaging of the DNA helix", """
<p>Human diploid DNA (6.6 × 10⁹ bp × 0.34 nm) is about <b>2.2 m</b> long but must fit a nucleus about 10⁻⁶ m across.</p>
<ul>
  <li><b>Prokaryotes:</b> negatively charged DNA is held with positively charged proteins in the <b>nucleoid</b>, as large loops.</li>
  <li><b>Eukaryotes:</b> positively charged <b>histones</b> (rich in <b>lysine and arginine</b>) form an <b>octamer</b>; DNA wraps around it to form a <b>nucleosome</b> holding about <b>200 bp</b>. Chromatin looks like <b>“beads-on-string”</b>, coils into <b>chromatin fibres</b> and condenses into chromosomes at metaphase, aided by <b>non-histone chromosomal (NHC) proteins</b>.</li>
</ul>
<p>Loosely packed, lightly stained <b>euchromatin</b> is transcriptionally <b>active</b>; densely packed, dark <b>heterochromatin</b> is <b>inactive</b>.</p>
"""),
("The search for genetic material — transforming principle", """
<p><b>Griffith (1928)</b> used <i>Streptococcus pneumoniae</i>: the <b>S strain</b> (smooth colonies, mucous polysaccharide coat) is virulent; the <b>R strain</b> (rough) is not.</p>
<ul>
  <li>S → mice die; R → mice live; heat-killed S → mice live.</li>
  <li>Heat-killed S + live R → <b>mice die</b>, and <b>live S bacteria</b> are recovered.</li>
</ul>
<p>Some “<b>transforming principle</b>” from dead S cells had <b>transformed</b> R cells, so genetic material had been transferred; its chemical nature was unknown.</p>
<p><b>Avery, MacLeod and McCarty (1933–44)</b> found that only DNA from S cells transformed R cells: <b>proteases and RNases did not</b> affect transformation, but <b>DNase stopped it</b>.</p>
"""),
("The genetic material is DNA — Hershey–Chase experiment", """
<p><b>Hershey and Chase (1952)</b> grew bacteriophages with radioactive <b>³²P</b> (labels <b>DNA</b>; protein has no phosphorus) or <b>³⁵S</b> (labels <b>protein</b>; DNA has no sulphur). The phages infected <i>E. coli</i>; <b>blending</b> removed viral coats and <b>centrifugation</b> pelleted the bacteria, leaving viruses in the supernatant.</p>
<p><b>Observation:</b> bacteria infected with ³²P phages were radioactive; with ³⁵S phages they were not. <b>Conclusion:</b> DNA enters the bacterium, so <b>DNA is the genetic material</b>.</p>
"""),
("Properties of genetic material and the RNA world", """
<p>A genetic material must <b>replicate</b>, be chemically and structurally <b>stable</b>, allow slow <b>mutation</b> for evolution, and <b>express</b> itself as Mendelian characters. Proteins cannot replicate, so they are ruled out.</p>
<ul>
  <li><b>DNA is more stable:</b> the 2′-OH makes RNA reactive and labile, and RNA is also catalytic; thymine in place of uracil adds stability. Heat-separated DNA strands re-join (Griffith's heat-killed S still transformed).</li>
  <li>RNA mutates faster, so RNA viruses evolve faster. RNA can directly code for proteins; DNA needs RNA for this.</li>
</ul>
<p>So DNA is better for <b>storing</b> information and RNA for <b>transmitting</b> it. <b>RNA world:</b> RNA was the first genetic material and catalyst (<b>ribozyme</b>); DNA evolved from RNA with changes that made it more stable.</p>
"""),
("Replication", """
<p>Watson and Crick proposed <b>semi-conservative replication</b>: each strand templates a new one, so each daughter DNA has one parental and one new strand.</p>
<p><b>Meselson and Stahl (1958)</b> grew <i>E. coli</i> on <b>¹⁵NH₄Cl</b> (heavy DNA), moved it to <b>¹⁴NH₄Cl</b>, and separated DNA by <b>CsCl density gradient centrifugation</b> (generation time 20 min). After 20 min all DNA was <b>hybrid</b>; after 40 min, <b>equal hybrid and light</b>.</p>
<p class="eq">After n generations: hybrid fraction = 2/2ⁿ; the rest is light</p>
<p><b>Taylor</b> (1958) showed the same in <i>Vicia faba</i> chromosomes with radioactive thymidine.</p>
<ul>
  <li><b>DNA-dependent DNA polymerase</b> copies 4.6 × 10⁶ bp of <i>E. coli</i> DNA in about 18 minutes (≈ 2000 bp per second) with high accuracy. <b>Deoxyribonucleoside triphosphates</b> are both substrates and energy source.</li>
  <li>Replication starts at an <b>origin of replication</b> and proceeds at a small opening, the <b>replication fork</b>.</li>
  <li>Polymerase works <b>only 5′→3′</b>: on the 3′→5′ template synthesis is <b>continuous</b> (<b>leading strand</b>); on the 5′→3′ template it is <b>discontinuous</b> (<b>lagging strand</b>, <b>Okazaki fragments</b>) joined by <b>DNA ligase</b>.</li>
  <li>In eukaryotes replication occurs in the <b>S phase</b>.</li>
</ul>
"""),
("Transcription", """
<p><b>Transcription</b> copies information from <b>one strand</b> of DNA into RNA. If both strands were copied, the two complementary RNAs would pair into dsRNA and block translation, and one segment would code two proteins.</p>
<p><b>Transcription unit:</b> a <b>promoter</b> (RNA polymerase binding site) <b>upstream</b>, the <b>structural gene</b>, and a <b>terminator</b> <b>downstream</b> (with respect to the coding strand). The <b>template strand</b> (3′→5′) is copied; the <b>coding strand</b> (5′→3′) has the same sequence as the RNA, except T in place of U, and is only a reference.</p>
<p>A <b>cistron</b> codes one polypeptide; eukaryotic genes are <b>monocistronic</b>, bacterial ones mostly <b>polycistronic</b>. Eukaryotic genes are <b>split</b>: <b>exons</b> (in mature RNA) are interrupted by <b>introns</b>.</p>
<p><b>Bacteria</b> have three RNAs — <b>mRNA</b> (template), <b>tRNA</b> (brings amino acids, reads code), <b>rRNA</b> (structural and catalytic) — all made by a <b>single RNA polymerase</b>. It binds the promoter with the <b>σ factor</b> (initiation), adds nucleotides (elongation) and stops at the terminator with the <b>ρ factor</b> (termination). With no processing and no nuclear membrane, transcription and translation are <b>coupled</b>.</p>
<p><b>Eukaryotes</b> have three nuclear RNA polymerases: <b>I</b> → rRNAs (28S, 18S, 5.8S); <b>II</b> → <b>hnRNA</b> (mRNA precursor); <b>III</b> → tRNA, 5S rRNA, snRNAs. hnRNA undergoes <b>splicing</b> (introns removed, exons joined), <b>capping</b> (methyl guanosine triphosphate at the 5′ end) and <b>tailing</b> (200–300 adenylates at the 3′ end) before export. Split genes and splicing reflect the ancient RNA world.</p>
"""),
("Genetic code", """
<p>The <b>genetic code</b> relates the base sequence of mRNA to the amino acid sequence of a protein. <b>Gamow</b> reasoned that 4 bases coding 20 amino acids need triplets (4³ = 64). <b>Khorana</b>'s chemical synthesis of RNA, <b>Nirenberg</b>'s cell-free system and <b>Ochoa</b>'s enzyme (polynucleotide phosphorylase) deciphered it.</p>
<ul>
  <li><b>Triplet</b>: 61 codons code amino acids; <b>UAA, UAG, UGA</b> are stop codons.</li>
  <li><b>Unambiguous</b> (one codon → one amino acid) and <b>degenerate</b> (an amino acid may have several codons).</li>
  <li>Read <b>contiguously, without punctuation</b>; <b>nearly universal</b> (UUU = Phe from bacteria to humans).</li>
  <li><b>AUG</b> codes methionine and is the <b>initiator codon</b>.</li>
</ul>
<p><b>Mutations:</b> in sickle-cell anaemia one base change replaces glutamate with valine in β-globin (<b>point mutation</b>). Inserting or deleting one or two bases shifts the reading frame (<b>frameshift</b>, as in RAM HAS RED CAP); three bases add or remove one codon and keep the frame — supporting a triplet, contiguous code.</p>
<p><b>tRNA — the adapter:</b> an <b>anticodon loop</b> pairs with the codon and the <b>amino acid acceptor end</b> carries the amino acid. Each tRNA is specific for one amino acid; there is an initiator tRNA and none for stop codons. Shape: <b>clover leaf</b> (2-D), <b>inverted L</b> (3-D).</p>
"""),
("Translation", """
<p><b>Translation</b> joins amino acids by <b>peptide bonds</b> in the order of mRNA codons.</p>
<ul>
  <li><b>Charging (aminoacylation):</b> amino acids are activated with ATP and linked to their tRNA.</li>
  <li><b>Ribosome:</b> rRNAs and about 80 proteins in two subunits; the small subunit binds mRNA, the large one has two sites for adjacent tRNAs. In bacteria <b>23S rRNA is the ribozyme</b> forming peptide bonds.</li>
  <li>The translational unit runs from <b>AUG</b> to a stop codon, flanked by <b>untranslated regions (UTRs)</b> at 5′ and 3′ ends that aid efficiency.</li>
  <li><b>Initiation</b> at AUG with the initiator tRNA; <b>elongation</b> as charged tRNAs pair codon–anticodon and the ribosome moves codon by codon; <b>termination</b> when a <b>release factor</b> binds the stop codon and frees the polypeptide.</li>
</ul>
"""),
("Regulation of gene expression — the lac operon", """
<p>Expression can be regulated at transcription, processing (splicing), mRNA transport or translation; in prokaryotes mainly at <b>transcription initiation</b>, through <b>operators</b> bound by <b>activators</b> (positive) or <b>repressors</b> (negative). Genes with related functions are grouped into <b>operons</b> (lac, trp, ara, his, val).</p>
<p>The <b>lac operon</b> of <i>E. coli</i> (<b>Jacob and Monod</b>) has a regulator gene <b>i</b> (codes the <b>repressor</b>, constitutively), a <b>promoter</b>, an <b>operator</b>, and structural genes <b>z</b> (<b>β-galactosidase</b>: lactose → galactose + glucose), <b>y</b> (<b>permease</b>: lets β-galactosides in) and <b>a</b> (<b>transacetylase</b>), transcribed as one polycistronic mRNA.</p>
<ul>
  <li><b>Lactose absent:</b> the repressor binds the operator, blocking RNA polymerase — operon <b>off</b>.</li>
  <li><b>Lactose present:</b> a low level of permease lets lactose in. Lactose, the <b>inducer</b>, binds and inactivates the repressor; RNA polymerase transcribes z, y, a — operon <b>on</b>. When lactose is used up, the repressor is active again.</li>
</ul>
<p>Control by a repressor is <b>negative regulation</b>.</p>
"""),
("Human Genome Project", """
<p>The <b>HGP</b> (<b>1990–2003</b>) sequenced about 3 × 10⁹ bp and spurred <b>bioinformatics</b>. Goals: identify all genes (estimated 20,000–25,000), sequence all bases, store data, develop analysis tools, transfer technology to industry, and address <b>ethical, legal and social issues (ELSI)</b>. Genomes of bacteria, yeast, <i>C. elegans</i>, <i>Drosophila</i>, rice and <i>Arabidopsis</i> were also sequenced.</p>
<p><b>Methods:</b> <b>Expressed Sequence Tags (ESTs)</b> — genes expressed as RNA; <b>sequence annotation</b> — the whole genome, coding and non-coding, with functions assigned later. DNA fragments were cloned in <b>BAC</b> and <b>YAC</b> vectors, sequenced by automated sequencers using <b>Sanger's</b> method, and overlaps aligned by computer. Chromosome 1 was completed last (May 2006).</p>
<ul>
  <li><b>3164.7 million bp</b>; average gene 3000 bases; largest gene <b>dystrophin</b> (2.4 million bases).</li>
  <li>About <b>30,000 genes</b>; <b>99.9%</b> of bases identical in all people; functions unknown for over 50% of genes.</li>
  <li><b>Less than 2%</b> codes for proteins; much of the genome is <b>repeated sequences</b>, which reveal chromosome structure and evolution.</li>
  <li><b>Chromosome 1</b> has most genes (2968), <b>Y</b> the fewest (231); about <b>1.4 million SNPs</b> identified.</li>
</ul>
"""),
("DNA fingerprinting", """
<p>Individuals differ in only 0.1% of their DNA. <b>DNA fingerprinting</b> compares <b>repetitive DNA</b>, where a short stretch is repeated many times. In density gradient centrifugation it forms minor peaks — <b>satellite DNA</b> (micro-, mini-satellites), which does not code for proteins and shows high <b>polymorphism</b> (a heritable variant at a frequency above 0.01). Such variation passes from parents to children, so it is used in paternity tests.</p>
<p><b>Alec Jeffreys</b> used <b>VNTRs</b> (variable number of tandem repeats, a mini-satellite) as the probe; repeat numbers vary between people, so fragment sizes range from 0.1 to 20 kb. <b>Steps:</b></p>
<ol>
  <li><b>Isolation</b> of DNA;</li>
  <li><b>Digestion</b> by <b>restriction endonucleases</b>;</li>
  <li><b>Separation</b> by <b>gel electrophoresis</b>;</li>
  <li><b>Transfer</b> to nitrocellulose or nylon membrane (<b>Southern blotting</b>);</li>
  <li><b>Hybridisation</b> with a labelled VNTR probe;</li>
  <li><b>Detection</b> by <b>autoradiography</b>.</li>
</ol>
<p>The band pattern is unique to each person (except identical twins); with <b>PCR</b> a single cell's DNA suffices. <b>Uses:</b> forensics (blood, hair, skin, saliva, semen), paternity disputes, population diversity studies.</p>
"""),
],
"diagrams": [
("dna-structure", "A segment of double-stranded DNA drawn as a ladder: two antiparallel sugar–phosphate backbones, complementary base pairs A = T and G ≡ C joined by hydrogen bonds.", """
<svg viewBox="0 0 680 420" role="img" aria-labelledby="t-dna" xmlns="http://www.w3.org/2000/svg">
<title id="t-dna">Labelled diagram of a double-stranded DNA segment showing antiparallel strands and base pairing</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<line x1="150" y1="56" x2="150" y2="346" stroke="#3a4a63" stroke-width="2.4"/>
<line x1="430" y1="56" x2="430" y2="346" stroke="#3a4a63" stroke-width="2.4"/>
<g font-weight="700" font-size="15" fill="#1a3a6b" text-anchor="middle"><text x="150" y="44">5′</text><text x="150" y="366">3′</text><text x="430" y="44">3′</text><text x="430" y="366">5′</text></g>
<g fill="#fde68a" stroke="#3a4a63" stroke-width="1.4">
<circle cx="150" cy="56" r="9"/><circle cx="150" cy="110" r="9"/><circle cx="150" cy="170" r="9"/><circle cx="150" cy="230" r="9"/><circle cx="150" cy="290" r="9"/>
<circle cx="430" cy="110" r="9"/><circle cx="430" cy="170" r="9"/><circle cx="430" cy="230" r="9"/><circle cx="430" cy="290" r="9"/><circle cx="430" cy="346" r="9"/>
</g>
<g font-size="10" font-weight="700" text-anchor="middle"><text x="150" y="60">P</text><text x="150" y="114">P</text><text x="150" y="174">P</text><text x="150" y="234">P</text><text x="150" y="294">P</text>
<text x="430" y="114">P</text><text x="430" y="174">P</text><text x="430" y="234">P</text><text x="430" y="294">P</text><text x="430" y="350">P</text></g>
<g fill="#fecaca" stroke="#3a4a63" stroke-width="1.4">
<path d="M150 66 l12 9 -5 14 h-14 l-5 -14 z"/><path d="M150 126 l12 9 -5 14 h-14 l-5 -14 z"/><path d="M150 186 l12 9 -5 14 h-14 l-5 -14 z"/><path d="M150 246 l12 9 -5 14 h-14 l-5 -14 z"/><path d="M150 306 l12 9 -5 14 h-14 l-5 -14 z"/>
<path d="M430 66 l12 9 -5 14 h-14 l-5 -14 z"/><path d="M430 126 l12 9 -5 14 h-14 l-5 -14 z"/><path d="M430 186 l12 9 -5 14 h-14 l-5 -14 z"/><path d="M430 246 l12 9 -5 14 h-14 l-5 -14 z"/><path d="M430 306 l12 9 -5 14 h-14 l-5 -14 z"/>
</g>
<g stroke="#3a4a63" stroke-width="1.4">
<line x1="162" y1="80" x2="172" y2="80"/><line x1="162" y1="140" x2="172" y2="140"/><line x1="162" y1="200" x2="172" y2="200"/><line x1="162" y1="260" x2="172" y2="260"/><line x1="162" y1="320" x2="172" y2="320"/>
<line x1="408" y1="80" x2="418" y2="80"/><line x1="408" y1="140" x2="418" y2="140"/><line x1="408" y1="200" x2="418" y2="200"/><line x1="408" y1="260" x2="418" y2="260"/><line x1="408" y1="320" x2="418" y2="320"/>
</g>
<g stroke="#3a4a63" stroke-width="1.4">
<rect x="172" y="67" width="100" height="26" rx="4" fill="#bfdbfe"/><rect x="308" y="67" width="100" height="26" rx="4" fill="#d3f9d8"/>
<rect x="172" y="127" width="100" height="26" rx="4" fill="#e9d5ff"/><rect x="308" y="127" width="100" height="26" rx="4" fill="#ffe8cc"/>
<rect x="172" y="187" width="100" height="26" rx="4" fill="#d3f9d8"/><rect x="308" y="187" width="100" height="26" rx="4" fill="#bfdbfe"/>
<rect x="172" y="247" width="100" height="26" rx="4" fill="#ffe8cc"/><rect x="308" y="247" width="100" height="26" rx="4" fill="#e9d5ff"/>
<rect x="172" y="307" width="100" height="26" rx="4" fill="#bfdbfe"/><rect x="308" y="307" width="100" height="26" rx="4" fill="#d3f9d8"/>
</g>
<g text-anchor="middle" font-weight="700"><text x="222" y="85">A</text><text x="358" y="85">T</text>
<text x="222" y="145">G</text><text x="358" y="145">C</text>
<text x="222" y="205">T</text><text x="358" y="205">A</text>
<text x="222" y="265">C</text><text x="358" y="265">G</text>
<text x="222" y="325">A</text><text x="358" y="325">T</text></g>
<g stroke="#1f2937" stroke-width="1.3" stroke-dasharray="3 2">
<line x1="274" y1="76" x2="306" y2="76"/><line x1="274" y1="84" x2="306" y2="84"/>
<line x1="274" y1="133" x2="306" y2="133"/><line x1="274" y1="140" x2="306" y2="140"/><line x1="274" y1="147" x2="306" y2="147"/>
<line x1="274" y1="196" x2="306" y2="196"/><line x1="274" y1="204" x2="306" y2="204"/>
<line x1="274" y1="253" x2="306" y2="253"/><line x1="274" y1="260" x2="306" y2="260"/><line x1="274" y1="267" x2="306" y2="267"/>
<line x1="274" y1="316" x2="306" y2="316"/><line x1="274" y1="324" x2="306" y2="324"/>
</g>
<text x="290" y="34" text-anchor="middle" font-size="12" fill="#4b5563">hydrogen bonds</text>
<line x1="290" y1="39" x2="290" y2="72" stroke="#6b7280" stroke-width="1"/>
<g stroke="#6b7280" stroke-width="1">
<line x1="441" y1="110" x2="486" y2="110"/><line x1="444" y1="140" x2="486" y2="140"/><line x1="433" y1="200" x2="486" y2="190"/><line x1="413" y1="257" x2="486" y2="240"/><line x1="438" y1="283" x2="486" y2="290"/>
</g>
<g font-size="12.5"><text x="492" y="114">Phosphate group</text><text x="492" y="144">Deoxyribose sugar</text><text x="492" y="194">Sugar–phosphate</text><text x="492" y="209">backbone</text><text x="492" y="244">N-glycosidic bond</text><text x="492" y="294">3′–5′ phosphodiester</text><text x="492" y="309">bond</text></g>
<g stroke="#1a3a6b" stroke-width="1.3"><line x1="98" y1="200" x2="98" y2="260"/><line x1="92" y1="200" x2="104" y2="200"/><line x1="92" y1="260" x2="104" y2="260"/></g>
<text x="88" y="234" text-anchor="end" font-size="12" fill="#1a3a6b">0.34 nm</text>
<g stroke="#1a3a6b" stroke-width="1.3"><line x1="150" y1="386" x2="430" y2="386"/><line x1="150" y1="380" x2="150" y2="392"/><line x1="430" y1="380" x2="430" y2="392"/></g>
<text x="290" y="406" text-anchor="middle" font-size="12" fill="#1a3a6b">≈ 2 nm between backbones · A = T (2 H-bonds) · G ≡ C (3 H-bonds)</text>
</g>
</svg>
"""),
("replication-fork", "Replication fork: the leading strand is made continuously towards the fork; the lagging strand is made away from the fork as Okazaki fragments that DNA ligase joins.", """
<svg viewBox="0 0 740 340" role="img" aria-labelledby="t-fork" xmlns="http://www.w3.org/2000/svg">
<title id="t-fork">Replication fork with leading strand, lagging strand and Okazaki fragments</title>
<defs><marker id="rf-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#b91c1c"/></marker>
<marker id="rf-arr2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#1a3a6b"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<g stroke="#9ca3af" stroke-width="1.2"><line x1="45" y1="170" x2="45" y2="190"/><line x1="65" y1="170" x2="65" y2="190"/><line x1="85" y1="170" x2="85" y2="190"/><line x1="105" y1="170" x2="105" y2="190"/><line x1="125" y1="170" x2="125" y2="190"/><line x1="145" y1="170" x2="145" y2="190"/><line x1="165" y1="170" x2="165" y2="190"/><line x1="185" y1="170" x2="185" y2="190"/><line x1="205" y1="170" x2="205" y2="190"/></g>
<g stroke="#3a4a63" stroke-width="3" fill="none"><path d="M30 170 H230 L500 95"/><path d="M30 190 H230 L500 265"/></g>
<g font-weight="700" fill="#1a3a6b"><text x="12" y="175">5′</text><text x="12" y="195">3′</text><text x="510" y="99">3′</text><text x="510" y="125">5′</text><text x="510" y="252">3′</text><text x="510" y="276">5′</text></g>
<line x1="492" y1="110.8" x2="294" y2="165.8" stroke="#b91c1c" stroke-width="3" marker-end="url(#rf-arr)"/>
<g stroke="#b91c1c" stroke-width="3"><line x1="262" y1="185.9" x2="316" y2="200.9" marker-end="url(#rf-arr)"/><line x1="338" y1="207" x2="396" y2="223.1" marker-end="url(#rf-arr)"/><line x1="420" y1="229.8" x2="488" y2="248.7" marker-end="url(#rf-arr)"/></g>
<circle cx="236" cy="180" r="12" fill="#fde68a" stroke="#3a4a63" stroke-width="1.6"/>
<ellipse cx="268" cy="171" rx="14" ry="9" fill="#bbf7d0" stroke="#3a4a63" stroke-width="1.4"/>
<circle cx="409" cy="226.5" r="6" fill="#c4b5fd" stroke="#3a4a63" stroke-width="1.4"/>
<g stroke="#6b7280" stroke-width="1"><line x1="150" y1="222" x2="230" y2="190"/><line x1="290" y1="130" x2="272" y2="162"/><line x1="300" y1="276" x2="300" y2="205"/><line x1="411" y1="233" x2="428" y2="282"/></g>
<text x="120" y="236" text-anchor="middle">Helicase</text><text x="120" y="252" text-anchor="middle" font-size="12" fill="#4b5563">(unwinds DNA)</text>
<text x="300" y="124" text-anchor="middle">DNA polymerase</text>
<text x="300" y="292" text-anchor="middle">Okazaki fragments</text>
<text x="428" y="298" text-anchor="middle">DNA ligase joins</text><text x="428" y="314" text-anchor="middle">the fragments</text>
<g font-size="12.5"><text x="538" y="99">template strand</text><text x="538" y="125" fill="#b91c1c" font-weight="700">leading strand</text><text x="538" y="140" fill="#b91c1c">(continuous, 5′→3′)</text>
<text x="538" y="244" fill="#b91c1c" font-weight="700">lagging strand</text><text x="538" y="259" fill="#b91c1c">(discontinuous)</text><text x="538" y="280">template strand</text></g>
<line x1="210" y1="60" x2="90" y2="60" stroke="#1a3a6b" stroke-width="1.6" marker-end="url(#rf-arr2)"/>
<text x="150" y="50" text-anchor="middle" font-size="12" fill="#1a3a6b">fork moves this way</text>
<text x="370" y="332" text-anchor="middle" font-size="12" fill="#4b5563">New strands (red) always grow 5′→3′; parental strands (blue-grey) are the templates.</text>
</g>
</svg>
"""),
("transcription-unit", "A transcription unit: promoter upstream and terminator downstream of the structural gene. The template strand (3′→5′) is copied; mRNA has the same sequence as the coding strand, with U in place of T.", """
<svg viewBox="0 0 700 270" role="img" aria-labelledby="t-tu" xmlns="http://www.w3.org/2000/svg">
<title id="t-tu">Schematic structure of a transcription unit</title>
<defs><marker id="tu-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#1a3a6b"/></marker>
<marker id="tu-arr3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#b91c1c"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<line x1="250" y1="24" x2="70" y2="24" stroke="#1a3a6b" stroke-width="1.4" marker-end="url(#tu-arr)"/><text x="160" y="17" text-anchor="middle" font-size="12" fill="#1a3a6b">upstream</text>
<line x1="390" y1="24" x2="570" y2="24" stroke="#1a3a6b" stroke-width="1.4" marker-end="url(#tu-arr)"/><text x="480" y="17" text-anchor="middle" font-size="12" fill="#1a3a6b">downstream</text>
<rect x="90" y="80" width="110" height="60" fill="#fde68a" stroke="#3a4a63" stroke-width="1.4"/>
<rect x="200" y="80" width="250" height="60" fill="#bfdbfe" stroke="#3a4a63" stroke-width="1.4"/>
<rect x="450" y="80" width="90" height="60" fill="#fecaca" stroke="#3a4a63" stroke-width="1.4"/>
<g text-anchor="middle" font-weight="700"><text x="145" y="68">Promoter</text><text x="325" y="68">Structural gene</text><text x="495" y="68">Terminator</text></g>
<line x1="40" y1="95" x2="580" y2="95" stroke="#1f2937" stroke-width="2.4"/>
<line x1="40" y1="125" x2="580" y2="125" stroke="#1f2937" stroke-width="2.4"/>
<g font-weight="700" fill="#1a3a6b"><text x="16" y="100">5′</text><text x="16" y="130">3′</text><text x="588" y="100">3′</text><text x="588" y="130">5′</text></g>
<g font-size="12"><text x="612" y="92">coding</text><text x="612" y="106">strand</text><text x="612" y="122">template</text><text x="612" y="136">strand</text></g>
<path d="M200 125 V160 H232" fill="none" stroke="#b91c1c" stroke-width="1.8" marker-end="url(#tu-arr3)"/>
<text x="206" y="178" font-size="12" fill="#b91c1c">transcription start site</text>
<line x1="205" y1="212" x2="440" y2="212" stroke="#b91c1c" stroke-width="3" marker-end="url(#tu-arr3)"/>
<g font-weight="700" fill="#b91c1c"><text x="184" y="217">5′</text><text x="450" y="217">3′</text></g>
<text x="472" y="208" font-weight="700">mRNA</text>
<text x="350" y="250" text-anchor="middle" font-size="12" fill="#4b5563">Template strand is read 3′→5′; mRNA is made 5′→3′ and matches the coding strand (U for T).</text>
</g>
</svg>
"""),
("lac-operon", "The lac operon of E. coli. (a) Without lactose the repressor sits on the operator and the operon is off. (b) Lactose (inducer) inactivates the repressor, so z, y and a are transcribed as one polycistronic mRNA.", """
<svg viewBox="0 0 700 410" role="img" aria-labelledby="t-lac" xmlns="http://www.w3.org/2000/svg">
<title id="t-lac">Lac operon in the switched-off and switched-on states</title>
<defs><marker id="lac-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="#4b5563"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="16" y="20" font-weight="700" fill="#1a3a6b">(a) Lactose absent — operon OFF</text>
<line x1="20" y1="90" x2="560" y2="90" stroke="#1f2937" stroke-width="2"/>
<g stroke="#3a4a63" stroke-width="1.4"><rect x="40" y="76" width="60" height="28" fill="#e5e7eb"/><rect x="150" y="76" width="50" height="28" fill="#fde68a"/><rect x="200" y="76" width="45" height="28" fill="#fecaca"/><rect x="245" y="76" width="130" height="28" fill="#bfdbfe"/><rect x="375" y="76" width="90" height="28" fill="#bfdbfe"/><rect x="465" y="76" width="80" height="28" fill="#bfdbfe"/></g>
<g text-anchor="middle" font-weight="700"><text x="70" y="95">i</text><text x="175" y="95">p</text><text x="222" y="95">o</text><text x="310" y="95">z</text><text x="420" y="95">y</text><text x="505" y="95">a</text></g>
<path d="M70 76 V46 H192" fill="none" stroke="#4b5563" stroke-width="1.3" stroke-dasharray="4 3" marker-end="url(#lac-arr)"/>
<text x="76" y="40" font-size="12" fill="#4b5563">repressor made by i</text>
<path d="M200 74 V58 q0 -14 14 -14 h17 q14 0 14 14 V74 z" fill="#f87171" stroke="#3a4a63" stroke-width="1.4"/>
<text x="222" y="64" text-anchor="middle" font-size="11" font-weight="700">R</text>
<text x="256" y="52" font-size="12">active repressor bound to operator</text>
<ellipse cx="165" cy="124" rx="30" ry="12" fill="#bbf7d0" stroke="#3a4a63" stroke-width="1.4"/>
<text x="165" y="128" text-anchor="middle" font-size="10.5" font-weight="700">RNA pol</text>
<text x="165" y="152" text-anchor="middle" font-size="12" fill="#b91c1c">blocked</text>
<text x="420" y="128" text-anchor="middle" font-size="12" fill="#4b5563">z, y, a not transcribed</text>
<line x1="16" y1="176" x2="684" y2="176" stroke="#e5e7eb" stroke-width="1"/>
<text x="16" y="202" font-weight="700" fill="#1a3a6b">(b) Lactose present — operon ON</text>
<line x1="20" y1="280" x2="560" y2="280" stroke="#1f2937" stroke-width="2"/>
<g stroke="#3a4a63" stroke-width="1.4"><rect x="40" y="266" width="60" height="28" fill="#e5e7eb"/><rect x="150" y="266" width="50" height="28" fill="#fde68a"/><rect x="200" y="266" width="45" height="28" fill="#fecaca"/><rect x="245" y="266" width="130" height="28" fill="#bfdbfe"/><rect x="375" y="266" width="90" height="28" fill="#bfdbfe"/><rect x="465" y="266" width="80" height="28" fill="#bfdbfe"/></g>
<g text-anchor="middle" font-weight="700"><text x="70" y="285">i</text><text x="175" y="285">p</text><text x="222" y="285">o</text><text x="310" y="285">z</text><text x="420" y="285">y</text><text x="505" y="285">a</text></g>
<path d="M70 266 V236 H112" fill="none" stroke="#4b5563" stroke-width="1.3" stroke-dasharray="4 3" marker-end="url(#lac-arr)"/>
<path d="M116 248 V232 q0 -10 10 -10 h20 q10 0 10 10 v16 l-8 -6 l-8 6 l-8 -6 l-8 6 z" fill="#fca5a5" stroke="#3a4a63" stroke-width="1.4"/>
<circle cx="164" cy="230" r="7" fill="#facc15" stroke="#3a4a63" stroke-width="1.2"/>
<text x="180" y="226" font-size="12">inducer (lactose) binds repressor →</text><text x="180" y="242" font-size="12">inactive; cannot bind operator</text>
<ellipse cx="275" cy="312" rx="30" ry="12" fill="#bbf7d0" stroke="#3a4a63" stroke-width="1.4"/>
<text x="275" y="316" text-anchor="middle" font-size="10.5" font-weight="700">RNA pol</text>
<line x1="310" y1="312" x2="350" y2="312" stroke="#4b5563" stroke-width="1.4" marker-end="url(#lac-arr)"/>
<path d="M250 336 q15 -6 30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0 t30 0" fill="none" stroke="#b91c1c" stroke-width="2.4"/>
<text x="560" y="340" font-size="12" fill="#b91c1c">polycistronic mRNA</text>
<g stroke="#4b5563" stroke-width="1.2"><line x1="310" y1="344" x2="310" y2="362" marker-end="url(#lac-arr)"/><line x1="420" y1="344" x2="420" y2="362" marker-end="url(#lac-arr)"/><line x1="505" y1="344" x2="505" y2="362" marker-end="url(#lac-arr)"/></g>
<g text-anchor="middle" font-size="12" font-weight="700"><text x="310" y="380">β-galactosidase</text><text x="420" y="380">permease</text><text x="505" y="380">transacetylase</text></g>
<text x="350" y="402" text-anchor="middle" font-size="12" fill="#4b5563">i = regulator gene · p = promoter · o = operator · z, y, a = structural genes</text>
</g>
</svg>
"""),
],
"formulas": [
("Length of DNA", "number of bp × 0.34 nm", "6.6 × 10⁹ bp × 0.34 nm ≈ 2.2 m"),
("Chargaff's rules (dsDNA)", "A = T, G = C; A + G = C + T (purines = pyrimidines)", "20% T → 20% A, 30% G, 30% C"),
("Helix dimensions", "pitch 3.4 nm, 10 bp per turn, diameter ≈ 2 nm", "right-handed double helix"),
("Hydrogen bonds", "A = T two; G ≡ C three", "GC-rich DNA is more stable"),
("Nucleosome", "histone octamer + ≈ 200 bp of DNA", "6.6 × 10⁹ bp ÷ 200 = 3.3 × 10⁷ nucleosomes"),
("Meselson–Stahl", "hybrid fraction after n generations = 2/2ⁿ", "n = 2 → 50% hybrid, 50% light"),
("Central dogma", "DNA → (transcription) mRNA → (translation) protein", "reverse transcription in retroviruses"),
("Template vs coding strand", "template 3′→5′ is copied; mRNA = coding strand with U for T", "coding 5′-ATG…-3′ → mRNA 5′-AUG…-3′"),
("Genetic code", "4³ = 64 codons: 61 sense, 3 stop", "start AUG (Met); stop UAA, UAG, UGA"),
("Eukaryotic RNA polymerases", "I → rRNA (28S, 18S, 5.8S); II → hnRNA; III → tRNA, 5S rRNA, snRNA", "hnRNA → splicing, capping, tailing → mRNA"),
("Lac operon genes", "i → repressor; z → β-galactosidase; y → permease; a → transacetylase", "lactose = inducer; negative regulation"),
("DNA fingerprinting", "isolation → restriction digestion → electrophoresis → Southern blotting → hybridisation with VNTR probe → autoradiography", "VNTR fragments 0.1–20 kb"),
],
"worked": [
("A double-stranded DNA molecule of 1000 base pairs contains 20% thymine. Find the number of each base and the length of the molecule. (2 marks)", """
<ol>
<li>Total bases = 2 × 1000 = 2000. By Chargaff's rule A = T, so A = 20% and T = 20%; G + C = 60%, so G = C = 30%.</li>
<li>Number of bases: A = T = 20% of 2000 = <b>400 each</b>; G = C = 30% of 2000 = <b>600 each</b> (check: 400 + 400 + 600 + 600 = 2000).</li>
<li>Length = 1000 bp × 0.34 nm = <b>340 nm</b>.</li>
</ol>
"""),
("The template strand of a short gene segment reads 3′-TACGGATCGATT-5′. Write (a) the coding strand, (b) the mRNA with polarity, and (c) the number of amino acids in the peptide formed. (3 marks)", """
<ol>
<li>(a) Coding strand (complementary to the template, antiparallel): <b>5′-ATGCCTAGCTAA-3′</b>.</li>
<li>(b) mRNA is complementary to the template and has the same sequence as the coding strand, with U for T: <b>5′-AUGCCUAGCUAA-3′</b>.</li>
<li>(c) Codons: AUG | CCU | AGC | UAA. AUG is the start codon (methionine), CCU codes proline, AGC codes serine and UAA is a stop codon with no amino acid. The peptide has <b>3 amino acids</b> (Met–Pro–Ser).</li>
</ol>
"""),
("In the Meselson–Stahl experiment, E. coli grown in ¹⁵N medium was transferred to ¹⁴N medium. Give the composition of DNA after 20, 40 and 80 minutes, and state what the experiment proved. (3 marks)", """
<ol>
<li>E. coli divides every 20 min, so 20, 40 and 80 min are 1, 2 and 4 generations. The hybrid fraction after n generations is 2/2ⁿ.</li>
<li>20 min (n = 1): <b>100% hybrid</b> (¹⁵N/¹⁴N). 40 min (n = 2): <b>50% hybrid, 50% light</b>. 80 min (n = 4): 2/16 = <b>12.5% hybrid, 87.5% light</b>. No band of fully heavy DNA appears after transfer.</li>
<li>Separated by CsCl density gradient centrifugation, these bands show that each daughter DNA has one old and one new strand — DNA replicates <b>semi-conservatively</b>.</li>
</ol>
"""),
("Describe the Hershey–Chase experiment. Why were ³²P and ³⁵S chosen, and what was concluded? (3 marks)", """
<ol>
<li>Bacteriophages were grown on media containing <b>³²P</b> (one batch) or <b>³⁵S</b> (another batch). DNA contains phosphorus but no sulphur; protein contains sulphur but no phosphorus — so ³²P labelled only DNA and ³⁵S labelled only the protein coat.</li>
<li>Labelled phages infected <i>E. coli</i>; the cultures were <b>blended</b> to detach viral coats and <b>centrifuged</b> to pellet the bacteria.</li>
<li>Bacteria infected with ³²P phages were radioactive; with ³⁵S phages, radioactivity stayed in the supernatant. Hence DNA, not protein, entered the bacteria — <b>DNA is the genetic material</b>.</li>
</ol>
"""),
("A diploid human cell has 6.6 × 10⁹ bp. If the distance between two consecutive base pairs is 0.34 nm and a nucleosome holds about 200 bp, find the length of DNA and the number of nucleosomes. Why is DNA in a nucleosome wound around histones? (2 marks)", """
<ol>
<li>Length = 6.6 × 10⁹ × 0.34 × 10⁻⁹ m = <b>2.2 m</b> (approximately).</li>
<li>Nucleosomes = 6.6 × 10⁹ ÷ 200 = <b>3.3 × 10⁷</b>.</li>
<li>Histones are rich in the basic amino acids lysine and arginine, so they are <b>positively charged</b>; DNA is <b>negatively charged</b> (phosphate groups), so it wraps tightly around the histone octamer.</li>
</ol>
"""),
("How is hnRNA processed into functional mRNA in eukaryotes? Why is bacterial mRNA not processed in this way? (3 marks)", """
<ol>
<li><b>Splicing:</b> the hnRNA made by RNA polymerase II contains exons and introns; introns are removed and exons joined in a defined order.</li>
<li><b>Capping:</b> an unusual nucleotide, methyl guanosine triphosphate, is added at the 5′ end. <b>Tailing:</b> 200–300 adenylate residues are added at the 3′ end in a template-independent way. The processed mRNA is then transported to the cytoplasm.</li>
<li>Bacterial genes have no introns, and there is no nuclear membrane, so mRNA needs no processing and its translation can begin even before transcription ends (<b>coupled transcription and translation</b>).</li>
</ol>
"""),
("What is an operon? Explain the lac operon of E. coli with a diagram, showing how it is switched off and on. Why is this called negative regulation? (5 marks)", """
<ol>
<li>An <b>operon</b> is a group of structural genes with related functions, regulated together by a common promoter and operator (proposed by Jacob and Monod).</li>
<li><b>Components</b> (see Fig. 4): regulator gene <b>i</b> codes the repressor (constitutive); promoter <b>p</b>; operator <b>o</b>; structural genes <b>z</b> (β-galactosidase — hydrolyses lactose into glucose and galactose), <b>y</b> (permease — increases permeability of the cell to β-galactosides) and <b>a</b> (transacetylase), transcribed as one polycistronic mRNA.</li>
<li><b>Lactose absent:</b> the active repressor binds the operator, blocking RNA polymerase; the structural genes are not transcribed.</li>
<li><b>Lactose present:</b> a little permease is always present, so some lactose enters. Lactose acts as the <b>inducer</b>: it binds the repressor and makes it inactive, so the repressor leaves/cannot bind the operator. RNA polymerase transcribes z, y and a, and the enzymes are made. When lactose is used up, the repressor becomes active again and the operon is switched off.</li>
<li>Control is exerted by a <b>repressor</b> that turns transcription off — hence <b>negative regulation</b>. The operon is an <b>inducible</b> system because the substrate itself turns it on.</li>
</ol>
"""),
("What is DNA fingerprinting? Explain the basis of the technique, list its steps, and give two applications. (5 marks)", """
<ol>
<li><b>DNA fingerprinting</b> identifies differences in specific regions of DNA sequence, called <b>repetitive DNA</b>, between individuals. 99.9% of the human genome is identical; the differences lie largely in repetitive (satellite) DNA.</li>
<li><b>Basis:</b> satellite DNA, separated as minor peaks in density gradient centrifugation, does not code for proteins and shows high <b>polymorphism</b>. Alec Jeffreys used <b>VNTRs</b> (variable number tandem repeats) as probes; the number of repeats differs between individuals, so fragment sizes (0.1–20 kb) differ. VNTR patterns are inherited from parents.</li>
<li><b>Steps:</b> (i) isolation of DNA; (ii) digestion with restriction endonucleases; (iii) separation of fragments by gel electrophoresis; (iv) transfer of fragments to nitrocellulose or nylon membrane (Southern blotting); (v) hybridisation with a labelled VNTR probe; (vi) detection by autoradiography — giving a band pattern unique to the individual (identical twins excepted).</li>
<li><b>Applications:</b> forensic identification of criminals from blood, hair, saliva or semen; settling paternity disputes; studying genetic diversity in populations.</li>
</ol>
"""),
],
"mistakes": [
("Wrong strand copied", "“The coding strand is transcribed into mRNA.”", "The template strand (3′→5′) is copied; mRNA matches the coding strand with U for T."),
("Mixing up leading and lagging strands", "“The leading strand is made on the 5′→3′ template.”", "Continuous (leading) synthesis is on the template with polarity 3′→5′; discontinuous (lagging) on the 5′→3′ template."),
("Wrong labels in Hershey–Chase", "“³⁵S labelled DNA and ³²P labelled protein.”", "³²P labels DNA (phosphorus); ³⁵S labels protein (sulphur)."),
("Calling Griffith's experiment the proof of DNA", "“Griffith proved DNA is the genetic material.”", "Griffith showed transformation; Avery–MacLeod–McCarty identified DNA; Hershey–Chase gave the final proof."),
("Mixing lac operon gene products", "“z codes permease and y codes β-galactosidase.”", "z → β-galactosidase, y → permease, a → transacetylase; i → repressor."),
("Saying glucose is the inducer", "“Glucose switches on the lac operon.”", "Lactose (its derivative) is the inducer; glucose/galactose cannot induce it."),
("Wrong RNA polymerase products", "“RNA polymerase III makes rRNA 28S.”", "Pol I → 28S, 18S, 5.8S rRNA; Pol II → hnRNA; Pol III → tRNA, 5S rRNA, snRNA."),
],
"revision": [
"Nucleoside = base + sugar (N-glycosidic); nucleotide = nucleoside + phosphate (phosphoester); chain joined by 3′–5′ phosphodiester bonds.",
"Watson and Crick (1953), based on Wilkins and Franklin's X-ray data; Chargaff: A = T, G = C.",
"Right-handed, antiparallel double helix; pitch 3.4 nm, 10 bp per turn, 0.34 nm per bp, ≈ 2 nm wide.",
"Nucleosome = histone octamer + ≈ 200 bp; euchromatin active, heterochromatin inactive.",
"Griffith: S + R strains of Streptococcus pneumoniae, transforming principle; Avery–MacLeod–McCarty: DNase stops transformation.",
"Hershey–Chase (1952): ³²P DNA entered bacteria, ³⁵S protein did not → DNA is the genetic material.",
"DNA is stable (no 2′-OH, thymine) → storage; RNA is reactive, catalytic → transmission; RNA was first (RNA world).",
"Meselson–Stahl (1958): ¹⁵N → ¹⁴N, CsCl gradient; 20 min all hybrid, 40 min half hybrid, half light → semi-conservative.",
"DNA polymerase works only 5′→3′; leading strand continuous, lagging strand as Okazaki fragments joined by DNA ligase.",
"Transcription unit: promoter (upstream) – structural gene – terminator (downstream); template 3′→5′.",
"Bacteria: one RNA polymerase, σ factor for initiation, ρ factor for termination; eukaryotes: Pol I, II, III.",
"hnRNA → splicing (remove introns), capping (5′ methyl guanosine triphosphate), tailing (3′ poly-A) → mRNA.",
"Code: triplet, 64 codons, 3 stop (UAA, UAG, UGA), AUG start = Met; unambiguous, degenerate, comma-less, nearly universal.",
"Lac operon (Jacob & Monod): i, p, o, z, y, a; lactose = inducer; negative regulation by repressor.",
"HGP 1990–2003: 3164.7 million bp, ≈ 30,000 genes, 99.9% identical, < 2% codes protein, dystrophin largest gene, chromosome 1 most genes, Y fewest, 1.4 million SNPs.",
"DNA fingerprinting (Alec Jeffreys): VNTR probe; isolation → digestion → electrophoresis → blotting → hybridisation → autoradiography.",
],
"practice": [
("chapters/molecular-basis-12.html", "Molecular Basis of Inheritance quiz"),
("cbse-class-12-biology-mock-papers.html", "Class 12 Biology mock papers"),
("virtual-labs/biology/34-dna-extraction-from-fruit.html", "DNA extraction virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
