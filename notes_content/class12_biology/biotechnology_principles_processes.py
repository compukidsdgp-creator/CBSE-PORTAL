"""Class 12 Biology — Chapter 9: Biotechnology: Principles and Processes (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "biotechnology-principles-and-processes",
"class": "12", "subject": "Biology", "subject_slug": "biology", "number": 9,
"title": "Biotechnology: Principles and Processes",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit IX · Biotechnology and its Applications",
"description": "CBSE Class 12 Biology Chapter 9 notes: principles of biotechnology, restriction enzymes and sticky ends, gel electrophoresis, pBR322 and other cloning vectors, competent hosts, PCR, bioreactors and downstream processing — with labelled diagrams, board answers and common mistakes.",
"glance": """
<p>Biotechnology uses living organisms, or enzymes from them, to make products useful to humans. This chapter explains how a chosen gene is <b>cut</b> out with a restriction enzyme, <b>joined</b> to a vector, <b>put into</b> a host, <b>copied</b> there, and finally <b>expressed</b> on a large scale in a bioreactor. Learn it as one story with three tools (enzymes, vector, host) and seven steps. Unit IX carries 12 marks, shared with Chapter 10.</p>
<ul>
  <li>Show how <b><i>Eco</i>RI</b> cuts a palindrome to give <b>sticky ends</b>, and why the same enzyme cuts vector and foreign DNA.</li>
  <li>Label <b>pBR322</b> and explain the role of ori, selectable markers and cloning sites.</li>
  <li>Explain the selection of recombinants by <b>insertional inactivation</b>.</li>
  <li>Describe <b>gel electrophoresis</b> and the three steps of <b>PCR</b>, with <i>Taq</i> polymerase.</li>
  <li>Draw a <b>stirred-tank bioreactor</b> and define <b>downstream processing</b>.</li>
</ul>
""",
"concepts": [
("What biotechnology means", """
<p>Making curd, bread or wine with microbes is, in a broad sense, biotechnology. Today the word is mostly used for processes that use <b>genetically modified organisms</b> on a larger scale, along with techniques such as <i>in vitro</i> fertilisation (a “test-tube” baby), synthesising and using a gene, making a DNA vaccine, or correcting a defective gene.</p>
<p>The <b>European Federation of Biotechnology (EFB)</b> gives a definition that covers both the traditional and the modern view: biotechnology is <b>the integration of natural science and organisms, cells, parts thereof, and molecular analogues for products and services</b>.</p>
"""),
("The two core principles", """
<ul>
  <li><b>Genetic engineering</b> — techniques that alter the chemistry of the genetic material (DNA and RNA), introduce it into a host organism, and so change the host's <b>phenotype</b>.</li>
  <li><b>Bioprocess engineering</b> — keeping the process <b>sterile</b> (free of microbial contamination) so that only the desired microbe or eukaryotic cell grows in large quantities, to manufacture products such as antibiotics, vaccines and enzymes.</li>
</ul>
<p><b>Why not simply use hybridisation?</b> Sexual reproduction creates useful variation, but traditional hybridisation often brings in <b>undesirable genes along with the desired ones</b>. Genetic engineering — making <b>recombinant DNA</b>, <b>gene cloning</b> and <b>gene transfer</b> — lets us introduce only the desired gene or genes.</p>
<p><b>Why does the gene need an origin of replication?</b> A piece of foreign DNA floating in a host cell would most likely not multiply. A chromosome contains a specific sequence called the <b>origin of replication (ori)</b>, where replication starts. Once the foreign DNA is linked to an ori, it replicates with it. Making many identical copies of a template DNA in this way is <b>cloning</b>.</p>
<p><b>The first recombinant DNA (1972).</b> <b>Stanley Cohen and Herbert Boyer</b> linked an antibiotic-resistance gene to a native <b>plasmid</b> (an autonomously replicating, circular, extra-chromosomal DNA) of <b><i>Salmonella typhimurium</i></b>. Restriction enzymes cut the DNA, <b>DNA ligase</b> joined the pieces, and the new plasmid was transferred to <b><i>Escherichia coli</i></b>, where the host's DNA polymerase copied it.</p>
<p>Genetically modifying an organism therefore has <b>three basic steps</b>:</p>
<ol>
  <li>identification of DNA with desirable genes;</li>
  <li>introduction of the identified DNA into the host;</li>
  <li>maintenance of the introduced DNA in the host and its transfer to the progeny.</li>
</ol>
"""),
("Tool 1: restriction enzymes", """
<p>In <b>1963</b> two enzymes that restricted the growth of bacteriophages in <i>E. coli</i> were isolated. One <b>added methyl groups to DNA</b>; the other <b>cut DNA</b> and was named restriction endonuclease. The first one whose action depended on a specific sequence, <b><i>Hin</i>d II</b>, was characterised five years later. It always cuts at a particular point after recognising a specific sequence of <b>six base pairs</b>, its <b>recognition sequence</b>. More than <b>900</b> restriction enzymes are now known, from over <b>230</b> strains of bacteria.</p>
<p><b>Naming.</b> In <b><i>Eco</i>RI</b>, <b>E</b> comes from the genus <i>Escherichia</i>, <b>co</b> from the species <i>coli</i>, <b>R</b> from the strain <b>RY 13</b>, and <b>I</b> shows it was the first enzyme isolated from that strain.</p>
<p>Restriction enzymes are <b>nucleases</b>, of which there are two kinds. <b>Exonucleases</b> remove nucleotides from the <b>ends</b> of DNA; <b>endonucleases</b> cut at specific positions <b>within</b> it.</p>
<p><b>Palindromes.</b> A restriction endonuclease inspects the length of a DNA molecule until it finds its recognition sequence, binds there and cuts each strand of the double helix in the <b>sugar–phosphate backbone</b>. The sequence is <b>palindromic</b>: both strands read the same when each is read in the <b>same direction</b> (5′ → 3′).</p>
<p class="eq">5′ — G↓AATTC — 3′<br>3′ — CTTAA↑G — 5′</p>
<p><b>Sticky ends.</b> The enzyme cuts a little away from the centre of the palindrome, but between the <b>same two bases</b> on the opposite strands. Each end is left with a single-stranded overhang. These ends are called “sticky” because they form <b>hydrogen bonds</b> with their complementary cut counterparts, which makes it easy for DNA ligase to act (Fig. 1). When vector and source DNA are cut with the <b>same</b> enzyme they have the <b>same kind of sticky ends</b> and can be joined end-to-end by ligase.</p>
"""),
("Separating and isolating DNA fragments", """
<p>The fragments produced by a restriction enzyme are separated by <b>gel electrophoresis</b>. DNA is <b>negatively charged</b>, so in an electric field it moves towards the <b>anode (+)</b>. The usual matrix is <b>agarose</b>, a natural polymer extracted from <b>seaweeds</b>. The gel acts as a <b>sieve</b>: the <b>smaller the fragment, the farther it moves</b> (Fig. 3).</p>
<p>Pure DNA cannot be seen in visible light. The gel is stained with <b>ethidium bromide</b> and exposed to <b>UV radiation</b>; the DNA appears as <b>bright orange bands</b>. The required band is cut out and the DNA is extracted from the gel piece — this step is <b>elution</b>. The purified fragments are then joined to a cloning vector.</p>
"""),
("Tool 2: cloning vectors and pBR322", """
<p>A <b>vector</b> carries foreign DNA into a host and multiplies it there. <b>Plasmids</b> and <b>bacteriophages</b> are used because they replicate inside bacterial cells <b>independently of the chromosomal DNA</b>. Bacteriophages have very high genome copy numbers in the cell. Some plasmids have only one or two copies per cell; others have 15–100 or more. DNA linked to a vector is multiplied to the same copy number. A good cloning vector needs these features:</p>
<ol>
  <li><b>Origin of replication (ori).</b> Replication starts here, so any DNA linked to it can replicate in the host. It also <b>controls the copy number</b>: to recover many copies of the target DNA, choose a vector whose ori supports a high copy number.</li>
  <li><b>Selectable marker.</b> It helps to identify and eliminate <b>non-transformants</b> and lets the transformants grow. <b>Transformation</b> is the process by which a piece of DNA is introduced into a host bacterium. Genes for resistance to <b>ampicillin, chloramphenicol, tetracycline or kanamycin</b> are useful markers for <i>E. coli</i>, because normal <i>E. coli</i> cells are not resistant to any of them.</li>
  <li><b>Cloning sites.</b> The vector should have very few, preferably <b>single</b>, recognition sites for the commonly used restriction enzymes. Several sites would cut it into several fragments and complicate cloning.</li>
</ol>
<p><b>pBR322</b> (Fig. 2) has <b>ori</b>; <b><i>rop</i></b>, which codes for proteins involved in the replication of the plasmid; and two resistance genes, <b>amp<sup>R</sup></b> (sites <i>Pst</i> I, <i>Pvu</i> I) and <b>tet<sup>R</sup></b> (sites <i>Bam</i>H I, <i>Sal</i> I).</p>
"""),
("Selecting recombinants: insertional inactivation", """
<p>Not every transformed cell carries the foreign gene; some receive a vector that simply closed up again. Suppose foreign DNA is ligated at the <b><i>Bam</i>H I</b> site of pBR322. The insert <b>interrupts the tet<sup>R</sup> gene</b>, so recombinant plasmids lose tetracycline resistance but keep ampicillin resistance.</p>
<table>
<tr><th>Cell</th><th>On ampicillin</th><th>On tetracycline</th></tr>
<tr><td>Non-transformant (no plasmid)</td><td>dies</td><td>dies</td></tr>
<tr><td>Transformant, non-recombinant plasmid</td><td>grows</td><td>grows</td></tr>
<tr><td>Transformant, recombinant plasmid</td><td><b>grows</b></td><td><b>dies</b></td></tr>
</table>
<p>Transformants growing on ampicillin medium are transferred to tetracycline medium. Colonies that grow on ampicillin but <b>not</b> on tetracycline are the recombinants.</p>
<p><b>A quicker method: colour.</b> Plating on two antibiotics is cumbersome. An alternative vector lets foreign DNA be inserted into the coding sequence of the enzyme <b>β-galactosidase</b>. The enzyme is then not made: this is <b>insertional inactivation</b>. With a <b>chromogenic substrate</b>, colonies whose plasmid has <b>no insert turn blue</b>, while <b>recombinant colonies stay colourless</b>.</p>
"""),
("Vectors for plants and animals", """
<p>We have learnt gene transfer from pathogens. <b><i>Agrobacterium tumefaciens</i></b>, a pathogen of several dicot plants, delivers a piece of DNA called <b>T-DNA</b> that transforms normal plant cells into a <b>tumour</b>. Its <b>tumour-inducing (Ti) plasmid</b> has been modified into a cloning vector that is no longer pathogenic but still delivers the gene of interest into many plants. Similarly, <b>retroviruses</b>, which can turn normal animal cells cancerous, have been <b>disarmed</b> and now carry desirable genes into animal cells.</p>
"""),
("Tool 3: the competent host", """
<p>DNA is <b>hydrophilic</b>, so it cannot pass through the cell membrane. The bacterium must first be made <b>competent</b> to take up DNA:</p>
<ol>
  <li>Treat the cells with a specific concentration of a <b>divalent cation such as calcium (Ca²⁺)</b>, which increases the efficiency with which DNA enters through pores in the cell wall.</li>
  <li>Incubate the cells with the recombinant DNA <b>on ice</b>.</li>
  <li>Place them briefly at <b>42 °C (heat shock)</b>.</li>
  <li>Put them <b>back on ice</b>. The bacteria can now take up the recombinant DNA.</li>
</ol>
<p>Other ways of introducing alien DNA into host cells:</p>
<ul>
  <li><b>Micro-injection</b> — recombinant DNA is injected directly into the <b>nucleus of an animal cell</b>.</li>
  <li><b>Biolistics (gene gun)</b> — cells are bombarded with high-velocity <b>micro-particles of gold or tungsten coated with DNA</b>; suitable for <b>plants</b>.</li>
  <li><b>Disarmed pathogen vectors</b> — they infect the cell and transfer the recombinant DNA into the host.</li>
</ul>
"""),
("Processes of recombinant DNA technology: from DNA to recombinant host", """
<p>The steps always come in this order: <b>isolation of DNA → cutting with restriction enzymes → isolation of the desired fragment → ligation into a vector → transfer into the host → culture of the host at large scale → extraction of the product</b>.</p>
<p><b>1. Isolating the DNA.</b> DNA must be pure, free from other macromolecules, for restriction enzymes to cut it. The cells are broken open with <b>lysozyme (bacteria), cellulase (plant cells) or chitinase (fungi)</b>. The DNA is released along with RNA and proteins (such as the histones wound up with it): <b>ribonuclease</b> removes the RNA and <b>protease</b> removes the proteins. Adding <b>chilled ethanol</b> precipitates the purified DNA as <b>fine threads</b>, which can be wound on a glass rod (<b>spooling</b>).</p>
<p><b>2. Cutting.</b> Purified DNA is incubated with the restriction enzyme at its optimal conditions. <b>Agarose gel electrophoresis</b> checks the progress of the digestion. The vector is cut with the same enzyme.</p>
<p><b>3. Ligation.</b> The cut gene of interest and the cut vector are mixed and <b>DNA ligase</b> is added, forming <b>recombinant DNA</b>.</p>
<p><b>4. Insertion into the host.</b> Competent cells take up the DNA. If an ampicillin-resistance gene has been transferred into <i>E. coli</i>, only the transformed cells grow on agar plates containing ampicillin; untransformed cells die. Here the resistance gene is the <b>selectable marker</b>.</p>
"""),
("Amplifying the gene: PCR", """
<p>The <b>polymerase chain reaction (PCR)</b> makes many copies of the gene of interest <b><i>in vitro</i></b>. It needs the <b>template DNA</b>, <b>two sets of primers</b> (small, chemically synthesised oligonucleotides complementary to regions of the DNA), <b>DNA polymerase</b> and <b>nucleotides</b>. Each cycle has three steps (Fig. 4):</p>
<ol>
  <li><b>Denaturation</b> — heating separates the two strands.</li>
  <li><b>Annealing</b> — the primers bind to their complementary regions.</li>
  <li><b>Extension</b> — DNA polymerase extends the primers, using the nucleotides provided and the genomic DNA as template.</li>
</ol>
<p class="eq">copies after n cycles = N₀ × 2ⁿ → 2³⁰ ≈ 1.07 × 10⁹</p>
<p>Repeated many times, this can amplify a segment about a <b>billion times</b>. It is possible because of a <b>thermostable DNA polymerase</b> from the bacterium <b><i>Thermus aquaticus</i></b> (<i>Taq</i> polymerase), which <b>stays active during the high-temperature denaturation</b> of double-stranded DNA, so it need not be added afresh in each cycle. The amplified fragment can be ligated with a vector for further cloning.</p>
"""),
("Obtaining the foreign gene product: bioreactors", """
<p>The aim of almost all recombinant technology is to produce a desirable <b>protein</b>. A protein-coding gene expressed in a <b>heterologous host</b> (a different organism) gives a <b>recombinant protein</b>. Cells may be grown on a small scale in the laboratory and the protein extracted and purified. In a <b>continuous culture system</b>, used medium is drained from one side while fresh medium is added from the other, keeping the cells in their most active <b>log (exponential) phase</b>. This gives a larger biomass and a higher yield.</p>
<p>Small volumes cannot give large quantities, so <b>bioreactors</b> of <b>100–1000 litres</b> are used. They are vessels in which raw materials are biologically converted into specific products by microbial, plant, animal or human cells. They provide optimal <b>temperature, pH, substrate, salts, vitamins and oxygen</b>.</p>
<p>The common type is the <b>stirred-tank bioreactor</b> (Fig. 5): usually cylindrical, or with a <b>curved base</b> that helps mixing. The stirrer mixes the contents evenly and makes oxygen available throughout. In the <b>sparged</b> type, air is <b>bubbled</b> through the reactor. Its parts are an <b>agitator system, oxygen delivery system, foam control system, temperature control system, pH control system</b> and <b>sampling ports</b>, through which small volumes are withdrawn periodically.</p>
"""),
("Downstream processing", """
<p>After the biosynthetic stage, the product must be made ready for the market. The <b>separation and purification</b> processes are collectively called <b>downstream processing</b>. The product is then <b>formulated with suitable preservatives</b>. A drug formulation must undergo thorough <b>clinical trials</b>, and every product needs <b>strict quality-control testing</b>. Downstream processing and quality control vary from product to product.</p>
"""),
],
"diagrams": [
("ecori", "Action of EcoRI: both DNAs are cut between G and A, leaving AATT sticky ends that DNA ligase can join into recombinant DNA.", """
<svg viewBox="0 0 600 560" role="img" aria-labelledby="t-ec" xmlns="http://www.w3.org/2000/svg">
<title id="t-ec">Action of EcoRI on vector DNA and foreign DNA, giving sticky ends that are joined by DNA ligase</title>
<rect x="0" y="0" width="600" height="560" fill="#ffffff"/>
<defs><marker id="ec-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<text x="300" y="24" text-anchor="middle" font-weight="700" fill="#1a3a6b" font-size="15">1 · EcoRI cuts both DNAs between G and A</text>
<text x="146" y="52" text-anchor="middle" font-weight="700" fill="#1d4ed8">Vector DNA</text>
<rect x="51" y="69" width="169" height="23" rx="3" fill="#dbeafe" stroke="none" stroke-width="1" />
<text x="62" y="86" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="83" y="86" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="104" y="86" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">G</text>
<text x="125" y="86" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">A</text>
<text x="146" y="86" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">A</text>
<text x="167" y="86" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">T</text>
<text x="188" y="86" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">T</text>
<text x="209" y="86" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">C</text>
<rect x="51" y="99" width="169" height="23" rx="3" fill="#dbeafe" stroke="none" stroke-width="1" />
<text x="62" y="116" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="83" y="116" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="104" y="116" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">C</text>
<text x="125" y="116" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">T</text>
<text x="146" y="116" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">T</text>
<text x="167" y="116" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">A</text>
<text x="188" y="116" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">A</text>
<text x="209" y="116" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">G</text>
<rect x="219" y="69" width="22" height="23" rx="3" fill="#dbeafe" stroke="none" stroke-width="1" />
<text x="230" y="86" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<rect x="219" y="99" width="22" height="23" rx="3" fill="#dbeafe" stroke="none" stroke-width="1" />
<text x="230" y="116" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="48" y="86" text-anchor="end" font-size="12">5′</text>
<text x="245" y="86" font-size="12">3′</text>
<text x="48" y="116" text-anchor="end" font-size="12">3′</text>
<text x="245" y="116" font-size="12">5′</text>
<path d="M114.5 66 L114.5 96 L198.5 96 L198.5 126" fill="none" stroke="#b91c1c" stroke-width="2.4" stroke-dasharray="5 3"/>
<text x="436" y="52" text-anchor="middle" font-weight="700" fill="#15803d">Foreign DNA</text>
<rect x="341" y="69" width="169" height="23" rx="3" fill="#dcfce7" stroke="none" stroke-width="1" />
<text x="352" y="86" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="373" y="86" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="394" y="86" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">G</text>
<text x="415" y="86" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">A</text>
<text x="436" y="86" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">A</text>
<text x="457" y="86" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">T</text>
<text x="478" y="86" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">T</text>
<text x="499" y="86" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">C</text>
<rect x="341" y="99" width="169" height="23" rx="3" fill="#dcfce7" stroke="none" stroke-width="1" />
<text x="352" y="116" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="373" y="116" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="394" y="116" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">C</text>
<text x="415" y="116" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">T</text>
<text x="436" y="116" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">T</text>
<text x="457" y="116" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">A</text>
<text x="478" y="116" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">A</text>
<text x="499" y="116" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">G</text>
<rect x="509" y="69" width="22" height="23" rx="3" fill="#dcfce7" stroke="none" stroke-width="1" />
<text x="520" y="86" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<rect x="509" y="99" width="22" height="23" rx="3" fill="#dcfce7" stroke="none" stroke-width="1" />
<text x="520" y="116" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="338" y="86" text-anchor="end" font-size="12">5′</text>
<text x="535" y="86" font-size="12">3′</text>
<text x="338" y="116" text-anchor="end" font-size="12">3′</text>
<text x="535" y="116" font-size="12">5′</text>
<path d="M404.5 66 L404.5 96 L488.5 96 L488.5 126" fill="none" stroke="#b91c1c" stroke-width="2.4" stroke-dasharray="5 3"/>
<line x1="300" y1="132" x2="300" y2="168" stroke="#374151" stroke-width="2" marker-end="url(#ec-a)"/>
<text x="312" y="154">cut ends separate</text>
<text x="300" y="194" text-anchor="middle" font-weight="700" fill="#1a3a6b" font-size="15">2 · Sticky ends: single-stranded AATT overhangs</text>
<rect x="99" y="215" width="64" height="23" rx="3" fill="#dbeafe" stroke="none" stroke-width="1" />
<text x="110" y="232" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="131" y="232" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="152" y="232" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">G</text>
<rect x="99" y="245" width="148" height="23" rx="3" fill="#dbeafe" stroke="none" stroke-width="1" />
<text x="110" y="262" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="131" y="262" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="152" y="262" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">C</text>
<text x="173" y="262" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">T</text>
<text x="194" y="262" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">T</text>
<text x="215" y="262" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">A</text>
<text x="236" y="262" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">A</text>
<text x="96" y="232" text-anchor="end" font-size="12">5′</text>
<text x="96" y="262" text-anchor="end" font-size="12">3′</text>
<rect x="319" y="215" width="148" height="23" rx="3" fill="#dcfce7" stroke="none" stroke-width="1" />
<text x="330" y="232" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">A</text>
<text x="351" y="232" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">A</text>
<text x="372" y="232" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">T</text>
<text x="393" y="232" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">T</text>
<text x="414" y="232" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">C</text>
<text x="435" y="232" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="456" y="232" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<rect x="403" y="245" width="64" height="23" rx="3" fill="#dcfce7" stroke="none" stroke-width="1" />
<text x="414" y="262" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">G</text>
<text x="435" y="262" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="456" y="262" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="471" y="232" font-size="12">3′</text>
<text x="471" y="262" font-size="12">5′</text>
<text x="165" y="292" text-anchor="middle" font-weight="700" fill="#1d4ed8">vector end</text>
<text x="420" y="292" text-anchor="middle" font-weight="700" fill="#15803d">end of foreign fragment</text>
<text x="300" y="316" text-anchor="middle">Both were cut by the same enzyme, so the ends are complementary.</text>
<line x1="300" y1="328" x2="300" y2="366" stroke="#374151" stroke-width="2" marker-end="url(#ec-a)"/>
<text x="312" y="352">ends pair; DNA ligase joins them</text>
<text x="300" y="394" text-anchor="middle" font-weight="700" fill="#1a3a6b" font-size="15">3 · Recombinant DNA</text>
<rect x="195" y="415" width="64" height="23" rx="3" fill="#dbeafe" stroke="none" stroke-width="1" />
<text x="206" y="432" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="227" y="432" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="248" y="432" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">G</text>
<rect x="258" y="415" width="148" height="23" rx="3" fill="#dcfce7" stroke="none" stroke-width="1" />
<text x="269" y="432" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">A</text>
<text x="290" y="432" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">A</text>
<text x="311" y="432" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">T</text>
<text x="332" y="432" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">T</text>
<text x="353" y="432" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">C</text>
<text x="374" y="432" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="395" y="432" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<rect x="195" y="445" width="148" height="23" rx="3" fill="#dbeafe" stroke="none" stroke-width="1" />
<text x="206" y="462" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="227" y="462" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="248" y="462" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">C</text>
<text x="269" y="462" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">T</text>
<text x="290" y="462" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">T</text>
<text x="311" y="462" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">A</text>
<text x="332" y="462" text-anchor="middle" font-weight="700" fill="#1d4ed8" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">A</text>
<rect x="342" y="445" width="64" height="23" rx="3" fill="#dcfce7" stroke="none" stroke-width="1" />
<text x="353" y="462" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">G</text>
<text x="374" y="462" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="395" y="462" text-anchor="middle" font-weight="700" fill="#15803d" font-family="ui-monospace,Menlo,Consolas,monospace" font-size="16">•</text>
<text x="192" y="432" text-anchor="end" font-size="12">5′</text>
<text x="410" y="432" font-size="12">3′</text>
<text x="192" y="462" text-anchor="end" font-size="12">3′</text>
<text x="410" y="462" font-size="12">5′</text>
<circle cx="258.5" cy="412" r="4" fill="#b91c1c"/><circle cx="342.5" cy="472" r="4" fill="#b91c1c"/>
<text x="300" y="500" text-anchor="middle" fill="#b91c1c">● bonds sealed by DNA ligase</text>
<text x="300" y="532" text-anchor="middle" font-size="13">Dashed line = cut. Each dot (•) in a strand stands for the rest of that DNA.</text>
</g>
</svg>
"""),
("pbr322", "The cloning vector pBR322 with ori, rop, the two antibiotic resistance genes and its restriction sites.", """
<svg viewBox="0 0 600 470" role="img" aria-labelledby="t-pb" xmlns="http://www.w3.org/2000/svg">
<title id="t-pb">Map of the cloning vector pBR322 with ori, rop, antibiotic resistance genes and restriction sites</title>
<rect x="0" y="0" width="600" height="470" fill="#ffffff"/>
<defs><marker id="pb-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#be123c"/></marker><marker id="pb-t" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#0f766e"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<circle cx="300" cy="235" r="130" fill="none" stroke="#94a3b8" stroke-width="8"/>
<path d="M316.1 106.0 A130 130 0 0 1 425.4 269.4" fill="none" stroke="#0f766e" stroke-width="18" />
<path d="M261.6 110.8 A130 130 0 0 0 170.1 230.8" fill="none" stroke="#be123c" stroke-width="18" />
<path d="M348.5 355.6 A130 130 0 0 1 313.9 364.3" fill="none" stroke="#7c3aed" stroke-width="18" />
<path d="M249.1 354.6 A130 130 0 0 1 224.6 340.9" fill="none" stroke="#d97706" stroke-width="18" />
<text x="300" y="237" text-anchor="middle" font-weight="700" fill="#1a3a6b" font-size="24">pBR322</text>
<text x="300" y="259" text-anchor="middle" font-size="13">E. coli cloning vector</text>
<text x="370.124" y="186.834" text-anchor="middle" font-weight="700" fill="#0f766e" font-size="17">tetᴿ</text>
<text x="233.21" y="189.058" text-anchor="middle" font-weight="700" fill="#be123c" font-size="17">ampᴿ</text>
<text x="324.805" y="338.938" text-anchor="middle" font-weight="700" fill="#7c3aed" font-size="17">rop</text>
<text x="249.499" y="328.621" text-anchor="middle" font-weight="700" fill="#b45309" font-size="17">ori</text>
<line x1="299.657" y1="116" x2="299.585" y2="91.0006" stroke="#111827" stroke-width="2" />
<line x1="299.585" y1="91.0006" x2="267" y2="47" stroke="#6b7280" stroke-width="1.2" />
<text x="262" y="52" text-anchor="end" font-weight="700">EcoR I</text>
<line x1="303.943" y1="116.065" x2="304.771" y2="91.0791" stroke="#111827" stroke-width="2" />
<line x1="304.771" y1="91.0791" x2="317" y2="37" stroke="#6b7280" stroke-width="1.2" />
<text x="322" y="42" font-weight="700">Cla I</text>
<line x1="304.971" y1="116.104" x2="306.015" y2="91.1257" stroke="#111827" stroke-width="2" />
<line x1="306.015" y1="91.1257" x2="347" y2="71" stroke="#6b7280" stroke-width="1.2" />
<text x="352" y="76" font-weight="700">Hind III</text>
<line x1="361.212" y1="132.95" x2="374.071" y2="111.511" stroke="#111827" stroke-width="2" />
<line x1="374.071" y1="111.511" x2="427" y2="115" stroke="#6b7280" stroke-width="1.2" />
<text x="432" y="120" font-weight="700">BamH I</text>
<text x="432" y="136" font-size="12">(inside tetᴿ)</text>
<line x1="395.955" y1="164.617" x2="416.113" y2="149.831" stroke="#111827" stroke-width="2" />
<line x1="416.113" y1="149.831" x2="451" y2="181" stroke="#6b7280" stroke-width="1.2" />
<text x="456" y="186" font-weight="700">Sal I</text>
<text x="456" y="202" font-size="12">(inside tetᴿ)</text>
<line x1="319.542" y1="352.384" x2="323.648" y2="377.045" stroke="#111827" stroke-width="2" />
<line x1="323.648" y1="377.045" x2="367" y2="401" stroke="#6b7280" stroke-width="1.2" />
<text x="372" y="406" font-weight="700">Pvu II</text>
<text x="372" y="422" font-size="12">(inside rop)</text>
<line x1="194.694" y1="179.578" x2="172.57" y2="167.935" stroke="#111827" stroke-width="2" />
<line x1="172.57" y1="167.935" x2="147" y2="201" stroke="#6b7280" stroke-width="1.2" />
<text x="142" y="206" text-anchor="end" font-weight="700">Pst I</text>
<text x="142" y="222" text-anchor="end" font-size="12">(inside ampᴿ)</text>
<line x1="206.43" y1="161.477" x2="186.772" y2="146.031" stroke="#111827" stroke-width="2" />
<line x1="186.772" y1="146.031" x2="157" y2="137" stroke="#6b7280" stroke-width="1.2" />
<text x="152" y="142" text-anchor="end" font-weight="700">Pvu I</text>
<text x="152" y="158" text-anchor="end" font-size="12">(inside ampᴿ)</text>
<rect x="14" y="435" width="12" height="12" rx="0" fill="#d97706" stroke="none" stroke-width="1" />
<text x="32" y="446" font-size="13">ori: replication starts</text>
<rect x="206" y="435" width="12" height="12" rx="0" fill="#7c3aed" stroke="none" stroke-width="1" />
<text x="224" y="446" font-size="13">rop: replication proteins</text>
<rect x="424" y="435" width="12" height="12" rx="0" fill="#be123c" stroke="none" stroke-width="1" />
<text x="442" y="446" font-size="13">genes for resistance</text>
<rect x="408" y="435" width="12" height="12" rx="0" fill="#0f766e" stroke="none" stroke-width="1" />
</g>
</svg>
"""),
("gel", "Agarose gel electrophoresis: DNA moves from the wells at the cathode end towards the anode; small fragments travel farthest.", """
<svg viewBox="0 0 600 430" role="img" aria-labelledby="t-ge" xmlns="http://www.w3.org/2000/svg">
<title id="t-ge">Agarose gel electrophoresis showing separation of DNA fragments by size</title>
<rect x="0" y="0" width="600" height="430" fill="#ffffff"/>
<defs><marker id="ge-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<rect x="170" y="58" width="260" height="310" rx="6" fill="#312e5c" stroke="#1f2937" stroke-width="2.5" />
<rect x="196" y="74" width="48" height="11" rx="0" fill="#0b0a1f" stroke="#c7d2fe" stroke-width="1.4" />
<rect x="197" y="106" width="46" height="8" rx="3" fill="#fb923c" stroke="none" stroke-width="1" />
<rect x="276" y="74" width="48" height="11" rx="0" fill="#0b0a1f" stroke="#c7d2fe" stroke-width="1.4" />
<rect x="277" y="166.584" width="46" height="8" rx="3" fill="#fb923c" stroke="none" stroke-width="1" />
<rect x="277" y="214.673" width="46" height="8" rx="3" fill="#fb923c" stroke="none" stroke-width="1" />
<rect x="356" y="74" width="48" height="11" rx="0" fill="#0b0a1f" stroke="#c7d2fe" stroke-width="1.4" />
<rect x="357" y="200.704" width="46" height="8" rx="3" fill="#fb923c" stroke="none" stroke-width="1" />
<rect x="357" y="230.51" width="46" height="8" rx="3" fill="#fb923c" stroke="none" stroke-width="1" />
<rect x="357" y="296.881" width="46" height="8" rx="3" fill="#fb923c" stroke="none" stroke-width="1" />
<text x="220" y="50" text-anchor="middle" font-weight="700">Lane 1</text>
<text x="300" y="50" text-anchor="middle" font-weight="700">Lane 2</text>
<text x="380" y="50" text-anchor="middle" font-weight="700">Lane 3</text>
<rect x="164" y="24" width="272" height="8" rx="0" fill="#111827" stroke="none" stroke-width="1" />
<rect x="164" y="378" width="272" height="8" rx="0" fill="#b91c1c" stroke="none" stroke-width="1" />
<text x="156" y="34" text-anchor="end" font-weight="700">Cathode (−)</text>
<text x="156" y="388" text-anchor="end" font-weight="700" fill="#b91c1c">Anode (+)</text>
<line x1="404" y1="80" x2="452" y2="66" stroke="#6b7280" stroke-width="1.2" />
<text x="456" y="64" font-weight="700">Wells (DNA</text>
<text x="456" y="80" font-weight="700">loaded here)</text>
<line x1="403" y1="204.704" x2="452" y2="180" stroke="#6b7280" stroke-width="1.2" />
<text x="456" y="172" font-weight="700">Larger fragments</text>
<text x="456" y="188">stay near the wells</text>
<line x1="403" y1="300.881" x2="452" y2="302.881" stroke="#6b7280" stroke-width="1.2" />
<text x="456" y="298.881" font-weight="700">Smallest fragment</text>
<text x="456" y="314.881">moves farthest</text>
<line x1="120" y1="120" x2="120" y2="330" stroke="#374151" stroke-width="3" marker-end="url(#ge-a)"/>
<text x="106" y="200" text-anchor="end" font-weight="700">DNA (−)</text>
<text x="106" y="218" text-anchor="end">moves to</text>
<text x="106" y="236" text-anchor="end">the anode</text>
<line x1="432" y1="352" x2="452" y2="352" stroke="#6b7280" stroke-width="1.2" />
<text x="456" y="350" font-weight="700">Agarose gel</text>
<text x="456" y="366">(sieving effect)</text>
<text x="300" y="412" text-anchor="middle" font-size="13">Lane 1: undigested DNA · Lanes 2 and 3: DNA cut into two and three fragments</text>
</g>
</svg>
"""),
("pcr", "One PCR cycle — denaturation, annealing, extension — doubles the DNA; thirty cycles give about a billion copies.", """
<svg viewBox="0 0 600 610" role="img" aria-labelledby="t-pc" xmlns="http://www.w3.org/2000/svg">
<title id="t-pc">One cycle of the polymerase chain reaction: denaturation, annealing and extension</title>
<rect x="0" y="0" width="600" height="610" fill="#ffffff"/>
<defs><marker id="pc-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#374151"/></marker><marker id="pc-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#15803d"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<line x1="202" y1="44" x2="202" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="216" y1="44" x2="216" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="230" y1="44" x2="230" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="244" y1="44" x2="244" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="258" y1="44" x2="258" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="272" y1="44" x2="272" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="286" y1="44" x2="286" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="300" y1="44" x2="300" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="314" y1="44" x2="314" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="328" y1="44" x2="328" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="342" y1="44" x2="342" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="356" y1="44" x2="356" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="370" y1="44" x2="370" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="384" y1="44" x2="384" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="398" y1="44" x2="398" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="412" y1="44" x2="412" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="426" y1="44" x2="426" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="440" y1="44" x2="440" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="454" y1="44" x2="454" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="468" y1="44" x2="468" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="482" y1="44" x2="482" y2="66" stroke="#cbd5e1" stroke-width="1.5" />
<rect x="190" y="37.5" width="300" height="9" rx="3" fill="#1d4ed8" stroke="none" stroke-width="1" />
<text x="182" y="47" text-anchor="end" font-size="13">5′</text>
<text x="498" y="47" font-size="13">3′</text>
<rect x="190" y="63.5" width="300" height="9" rx="3" fill="#7c3aed" stroke="none" stroke-width="1" />
<text x="182" y="73" text-anchor="end" font-size="13">3′</text>
<text x="498" y="73" font-size="13">5′</text>
<text x="14" y="50" font-weight="700">Double-stranded</text>
<text x="14" y="66" font-weight="700">target DNA</text>
<line x1="340" y1="82" x2="340" y2="112" stroke="#374151" stroke-width="2" marker-end="url(#pc-a)"/>
<text x="352" y="102">high temperature (heat)</text>
<text x="14" y="146" font-weight="700" fill="#1a3a6b" font-size="15">1 Denaturation</text>
<text x="14" y="164">strands separate</text>
<rect x="190" y="127.5" width="300" height="9" rx="3" fill="#1d4ed8" stroke="none" stroke-width="1" />
<text x="182" y="137" text-anchor="end" font-size="13">5′</text>
<text x="498" y="137" font-size="13">3′</text>
<rect x="190" y="173.5" width="300" height="9" rx="3" fill="#7c3aed" stroke="none" stroke-width="1" />
<text x="182" y="183" text-anchor="end" font-size="13">3′</text>
<text x="498" y="183" font-size="13">5′</text>
<line x1="340" y1="194" x2="340" y2="224" stroke="#374151" stroke-width="2" marker-end="url(#pc-a)"/>
<text x="352" y="214">cooled; two sets of primers added</text>
<text x="14" y="262" font-weight="700" fill="#1a3a6b" font-size="15">2 Annealing</text>
<text x="14" y="280">primers bind</text>
<line x1="440" y1="246" x2="440" y2="264" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="454" y1="246" x2="454" y2="264" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="468" y1="246" x2="468" y2="264" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="482" y1="246" x2="482" y2="264" stroke="#cbd5e1" stroke-width="1.5" />
<rect x="190" y="239.5" width="300" height="9" rx="3" fill="#1d4ed8" stroke="none" stroke-width="1" />
<text x="182" y="249" text-anchor="end" font-size="13">5′</text>
<text x="498" y="249" font-size="13">3′</text>
<rect x="428" y="261.5" width="62" height="9" rx="3" fill="#ea580c" stroke="none" stroke-width="1" />
<text x="420" y="271" text-anchor="end" font-size="13">3′</text>
<text x="498" y="271" font-size="13">5′</text>
<line x1="202" y1="300" x2="202" y2="318" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="216" y1="300" x2="216" y2="318" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="230" y1="300" x2="230" y2="318" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="244" y1="300" x2="244" y2="318" stroke="#cbd5e1" stroke-width="1.5" />
<rect x="190" y="293.5" width="62" height="9" rx="3" fill="#ea580c" stroke="none" stroke-width="1" />
<text x="182" y="303" text-anchor="end" font-size="13">5′</text>
<text x="260" y="303" font-size="13">3′</text>
<rect x="190" y="315.5" width="300" height="9" rx="3" fill="#7c3aed" stroke="none" stroke-width="1" />
<text x="182" y="325" text-anchor="end" font-size="13">3′</text>
<text x="498" y="325" font-size="13">5′</text>
<text x="398" y="271" text-anchor="end" font-weight="700" fill="#c2410c">primer</text>
<text x="282" y="303" font-weight="700" fill="#c2410c">primer</text>
<line x1="340" y1="338" x2="340" y2="368" stroke="#374151" stroke-width="2" marker-end="url(#pc-a)"/>
<text x="352" y="358">Taq polymerase + nucleotides</text>
<text x="14" y="406" font-weight="700" fill="#1a3a6b" font-size="15">3 Extension</text>
<text x="14" y="424">new strands</text>
<text x="14" y="440">grow 5′→3′</text>
<line x1="202" y1="392" x2="202" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="216" y1="392" x2="216" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="230" y1="392" x2="230" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="244" y1="392" x2="244" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="258" y1="392" x2="258" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="272" y1="392" x2="272" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="286" y1="392" x2="286" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="300" y1="392" x2="300" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="314" y1="392" x2="314" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="328" y1="392" x2="328" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="342" y1="392" x2="342" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="356" y1="392" x2="356" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="370" y1="392" x2="370" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="384" y1="392" x2="384" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="398" y1="392" x2="398" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="412" y1="392" x2="412" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="426" y1="392" x2="426" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="440" y1="392" x2="440" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="454" y1="392" x2="454" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="468" y1="392" x2="468" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="482" y1="392" x2="482" y2="412" stroke="#cbd5e1" stroke-width="1.5" />
<rect x="190" y="385.5" width="300" height="9" rx="3" fill="#1d4ed8" stroke="none" stroke-width="1" />
<text x="182" y="395" text-anchor="end" font-size="13">5′</text>
<text x="498" y="395" font-size="13">3′</text>
<rect x="190" y="409.5" width="238" height="9" rx="3" fill="#22c55e" stroke="none" stroke-width="1" />
<text x="182" y="419" text-anchor="end" font-size="13">3′</text>
<rect x="428" y="409.5" width="62" height="9" rx="3" fill="#ea580c" stroke="none" stroke-width="1" />
<text x="498" y="419" font-size="13">5′</text>
<line x1="202" y1="450" x2="202" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="216" y1="450" x2="216" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="230" y1="450" x2="230" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="244" y1="450" x2="244" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="258" y1="450" x2="258" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="272" y1="450" x2="272" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="286" y1="450" x2="286" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="300" y1="450" x2="300" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="314" y1="450" x2="314" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="328" y1="450" x2="328" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="342" y1="450" x2="342" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="356" y1="450" x2="356" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="370" y1="450" x2="370" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="384" y1="450" x2="384" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="398" y1="450" x2="398" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="412" y1="450" x2="412" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="426" y1="450" x2="426" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="440" y1="450" x2="440" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="454" y1="450" x2="454" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="468" y1="450" x2="468" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<line x1="482" y1="450" x2="482" y2="470" stroke="#cbd5e1" stroke-width="1.5" />
<rect x="252" y="443.5" width="238" height="9" rx="3" fill="#22c55e" stroke="none" stroke-width="1" />
<text x="498" y="453" font-size="13">3′</text>
<rect x="190" y="443.5" width="62" height="9" rx="3" fill="#ea580c" stroke="none" stroke-width="1" />
<text x="182" y="453" text-anchor="end" font-size="13">5′</text>
<rect x="190" y="467.5" width="300" height="9" rx="3" fill="#7c3aed" stroke="none" stroke-width="1" />
<text x="182" y="477" text-anchor="end" font-size="13">3′</text>
<text x="498" y="477" font-size="13">5′</text>
<line x1="400" y1="426" x2="300" y2="426" stroke="#15803d" stroke-width="2" marker-end="url(#pc-g)"/>
<line x1="280" y1="436" x2="380" y2="436" stroke="#15803d" stroke-width="2" marker-end="url(#pc-g)"/>
<line x1="340" y1="488" x2="340" y2="516" stroke="#374151" stroke-width="2" marker-end="url(#pc-a)"/>
<text x="352" y="507">cycle repeated about 30 times</text>
<rect x="90" y="524" width="420" height="36" rx="10" fill="#fffbeb" stroke="#c9a227" stroke-width="2" />
<text x="300" y="547" text-anchor="middle" font-weight="700">1 → 2 → 4 → 8 → … → 2³⁰ ≈ 1 billion copies</text>
<rect x="70" y="580" width="14" height="10" rx="2" fill="#1d4ed8" stroke="none" stroke-width="1" />
<rect x="52" y="580" width="14" height="10" rx="2" fill="#7c3aed" stroke="none" stroke-width="1" />
<text x="90" y="590" font-size="13">template strands</text>
<rect x="252" y="580" width="14" height="10" rx="2" fill="#ea580c" stroke="none" stroke-width="1" />
<text x="272" y="590" font-size="13">primers</text>
<rect x="372" y="580" width="14" height="10" rx="2" fill="#22c55e" stroke="none" stroke-width="1" />
<text x="392" y="590" font-size="13">newly made DNA</text>
</g>
</svg>
"""),
("bioreactor", "Stirred-tank bioreactors: (a) simple and (b) sparged, in which sterile air is bubbled through the broth.", """
<svg viewBox="0 0 680 500" role="img" aria-labelledby="t-br" xmlns="http://www.w3.org/2000/svg">
<title id="t-br">Simple stirred-tank bioreactor and sparged stirred-tank bioreactor</title>
<rect x="0" y="0" width="680" height="500" fill="#ffffff"/>
<defs><marker id="br-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#0369a1"/></marker><marker id="br-r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="#b45309"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<path d="M130 200 L130 360 Q130 390 200.0 390 Q270 390 270 360 L270 200 Z" fill="#fde9b8" stroke="none" stroke-width="0" />
<path d="M130 120 L130 360 Q130 390 200.0 390 Q270 390 270 360 L270 120" fill="none" stroke="#374151" stroke-width="3" />
<line x1="130" y1="200" x2="270" y2="200" stroke="#b45309" stroke-width="1.5" />
<rect x="122" y="112" width="156" height="9" rx="2" fill="#9ca3af" stroke="#374151" stroke-width="1.5" />
<rect x="182" y="74" width="36" height="30" rx="4" fill="#64748b" stroke="#1f2937" stroke-width="1.5" />
<rect x="197" y="104" width="6" height="242" rx="0" fill="#4b5563" stroke="none" stroke-width="1" />
<rect x="174" y="261" width="14" height="18" rx="0" fill="#4b5563" stroke="none" stroke-width="1" />
<rect x="212" y="261" width="14" height="18" rx="0" fill="#4b5563" stroke="none" stroke-width="1" />
<rect x="186" y="268" width="28" height="4" rx="0" fill="#4b5563" stroke="none" stroke-width="1" />
<rect x="174" y="331" width="14" height="18" rx="0" fill="#4b5563" stroke="none" stroke-width="1" />
<rect x="212" y="331" width="14" height="18" rx="0" fill="#4b5563" stroke="none" stroke-width="1" />
<rect x="186" y="338" width="28" height="4" rx="0" fill="#4b5563" stroke="none" stroke-width="1" />
<rect x="166" y="166" width="68" height="5" rx="0" fill="#0f766e" stroke="none" stroke-width="1" />
<path d="M60 78 L152 78 L152 130" fill="none" stroke="#b45309" stroke-width="3" marker-end="url(#br-r)"/>
<path d="M250 136 L250 78" fill="none" stroke="#0369a1" stroke-width="3" />
<path d="M300 78 L250 78 L250 134" fill="none" stroke="#0369a1" stroke-width="3" marker-end="url(#br-a)"/>
<text x="200" y="54" text-anchor="middle" font-weight="700">motor</text>
<text x="4" y="46" font-weight="700">Acid / base for</text>
<text x="4" y="62" font-weight="700">pH control</text>
<text x="304" y="74" font-weight="700">Sterile air</text>
<line x1="234" y1="168" x2="296" y2="150" stroke="#6b7280" stroke-width="1.2" />
<text x="300" y="146" font-weight="700">Foam breaker</text>
<line x1="226" y1="270" x2="296" y2="262" stroke="#6b7280" stroke-width="1.2" />
<text x="300" y="258" font-weight="700">Flat-bladed</text>
<text x="300" y="274" font-weight="700">impeller</text>
<line x1="250" y1="372" x2="296" y2="352" stroke="#6b7280" stroke-width="1.2" />
<text x="300" y="348" font-weight="700">Culture</text>
<text x="300" y="364" font-weight="700">broth</text>
<path d="M28 318 L126 318" fill="none" stroke="#b91c1c" stroke-width="3" />
<path d="M118 312 L128 318 L118 324 Z" fill="#b91c1c" stroke="#b91c1c" stroke-width="1" />
<text x="4" y="292" font-weight="700">Steam for</text>
<text x="4" y="308" font-weight="700">sterilisation</text>
<text x="200" y="424" text-anchor="middle" font-weight="700" fill="#1a3a6b">(a) Simple stirred-tank bioreactor</text>
<path d="M440 200 L440 360 Q440 390 510.0 390 Q580 390 580 360 L580 200 Z" fill="#fde9b8" stroke="none" stroke-width="0" />
<path d="M440 120 L440 360 Q440 390 510.0 390 Q580 390 580 360 L580 120" fill="none" stroke="#374151" stroke-width="3" />
<line x1="440" y1="200" x2="580" y2="200" stroke="#b45309" stroke-width="1.5" />
<rect x="432" y="112" width="156" height="9" rx="2" fill="#9ca3af" stroke="#374151" stroke-width="1.5" />
<rect x="492" y="74" width="36" height="30" rx="4" fill="#64748b" stroke="#1f2937" stroke-width="1.5" />
<rect x="507" y="104" width="6" height="216" rx="0" fill="#4b5563" stroke="none" stroke-width="1" />
<rect x="484" y="241" width="14" height="18" rx="0" fill="#4b5563" stroke="none" stroke-width="1" />
<rect x="522" y="241" width="14" height="18" rx="0" fill="#4b5563" stroke="none" stroke-width="1" />
<rect x="496" y="248" width="28" height="4" rx="0" fill="#4b5563" stroke="none" stroke-width="1" />
<rect x="484" y="301" width="14" height="18" rx="0" fill="#4b5563" stroke="none" stroke-width="1" />
<rect x="522" y="301" width="14" height="18" rx="0" fill="#4b5563" stroke="none" stroke-width="1" />
<rect x="496" y="308" width="28" height="4" rx="0" fill="#4b5563" stroke="none" stroke-width="1" />
<path d="M604 78 L566 78 L566 352 L462 352" fill="none" stroke="#0369a1" stroke-width="4" />
<g fill="#ffffff" stroke="#0369a1" stroke-width="1.2"><circle cx="472" cy="334" r="5"/><circle cx="490" cy="340" r="4"/><circle cx="508" cy="336" r="5"/><circle cx="528" cy="341" r="4"/><circle cx="546" cy="334" r="5"/><circle cx="466" cy="300" r="4"/><circle cx="552" cy="296" r="4"/><circle cx="478" cy="272" r="5"/><circle cx="545" cy="262" r="5"/><circle cx="462" cy="236" r="4"/><circle cx="495" cy="222" r="5"/><circle cx="530" cy="226" r="4"/><circle cx="553" cy="222" r="5"/><circle cx="474" cy="214" r="3.5"/><circle cx="520" cy="282" r="4"/><circle cx="499" cy="288" r="3.5"/></g>
<text x="510" y="54" text-anchor="middle" font-weight="700">motor</text>
<text x="610" y="74" font-weight="700">Sterile</text>
<text x="610" y="90" font-weight="700">air</text>
<line x1="546" y1="337" x2="592" y2="322" stroke="#6b7280" stroke-width="1.2" />
<text x="592" y="296" font-weight="700">Air</text>
<text x="592" y="312" font-weight="700">bubbles</text>
<line x1="554" y1="354" x2="592" y2="372" stroke="#6b7280" stroke-width="1.2" />
<text x="592" y="380" font-weight="700">Sparger</text>
<text x="510" y="424" text-anchor="middle" font-weight="700" fill="#1a3a6b">(b) Sparged stirred-tank bioreactor</text>
<text x="340" y="456" text-anchor="middle">In (b) sterile air is bubbled through the broth: the bubbles greatly</text>
<text x="340" y="474" text-anchor="middle">increase the surface area for oxygen transfer.</text>
</g>
</svg>
"""),
],
"formulas": [
("Biotechnology (EFB)", "natural science + organisms, cells, parts, molecular analogues", "for products and services"),
("Recombinant DNA", "vector DNA + foreign DNA, joined by DNA ligase", "Cohen and Boyer, 1972"),
("Restriction endonuclease", "cuts within DNA at a specific palindromic sequence", "EcoRI: 5′ G↓AATTC 3′"),
("Exonuclease", "removes nucleotides from the ends of DNA", "does not cut inside the strand"),
("Plasmid", "circular, self-replicating, extra-chromosomal DNA", "pBR322, Ti plasmid"),
("ori", "sequence where replication starts; sets copy number", "in every cloning vector"),
("Selectable marker", "identifies transformants, eliminates non-transformants", "ampᴿ, tetᴿ"),
("Insertional inactivation", "insert interrupts a gene, so its product is not made", "blue = no insert; colourless = recombinant"),
("Transformation", "introducing a piece of DNA into a host bacterium", "Ca²⁺, ice → 42 °C → ice"),
("Elution", "extracting DNA from a cut-out piece of gel", "after gel electrophoresis"),
("PCR", "copies = N₀ × 2ⁿ", "1 molecule, 30 cycles ≈ 1.07 × 10⁹"),
("Cell-breaking enzymes", "lysozyme · cellulase · chitinase", "bacteria · plant cells · fungi"),
("Bioreactor", "vessel of 100–1000 L with controlled conditions", "stirred-tank; sparged"),
("Downstream processing", "separation and purification of the product", "then formulation, trials, quality control"),
],
"worked": [
("The recognition sequence of EcoRI is 5′-GAATTC-3′. (a) Why is it called palindromic? (b) Show the ends formed after cutting. (c) Why must the vector and the foreign DNA be cut with the same enzyme? (3 marks)", """
<ol>
<li>(a) The complementary strand is 3′-CTTAAG-5′. Read in the 5′ → 3′ direction it is also <b>GAATTC</b>, so both strands read the same in the same direction: a palindrome.</li>
<li>(b) <i>Eco</i>RI cuts between <b>G and A</b> on both strands, leaving <b>AATT</b> overhangs:
<table><tr><th>Left piece</th><th>Right piece</th></tr><tr><td>5′ —G 3′<br>3′ —CTTAA 5′</td><td>5′ AATTC— 3′<br>3′ G— 5′</td></tr></table></li>
<li>(c) The same enzyme gives the <b>same kind of sticky ends</b>. The overhangs are complementary, form <b>hydrogen bonds</b>, and are then joined by <b>DNA ligase</b> (Fig. 1).</li>
</ol>
"""),
("A foreign gene is inserted at the BamH I site of pBR322 and the mixture is used to transform E. coli. Explain how you would identify the recombinant colonies. State one advantage of using the β-galactosidase gene instead. (3 marks)", """
<ol>
<li>The <i>Bam</i>H I site lies inside the <b>tet<sup>R</sup></b> gene, so the insert destroys tetracycline resistance. Ampicillin resistance remains.</li>
<li>Plate the cells on <b>ampicillin</b> medium: only transformants grow. Transfer these colonies to <b>tetracycline</b> medium. Those that grow on ampicillin but <b>fail to grow on tetracycline</b> are recombinants.</li>
<li>With <b>β-galactosidase</b>, one plate containing a chromogenic substrate is enough: non-recombinants are <b>blue</b> and recombinants are <b>colourless</b>. There is no need to plate on two antibiotics.</li>
</ol>
"""),
("Describe, in the correct sequence, the steps of recombinant DNA technology used to produce a protein from a desired gene. (5 marks)", """
<ol>
<li><b>Isolation of DNA:</b> break the cells with lysozyme, cellulase or chitinase; remove RNA with ribonuclease and proteins with protease; precipitate the DNA with <b>chilled ethanol</b>.</li>
<li><b>Cutting:</b> digest the source DNA and the vector with the <b>same restriction enzyme</b>. Separate the fragments by <b>agarose gel electrophoresis</b> and elute the required one. It may be amplified by <b>PCR</b>.</li>
<li><b>Ligation:</b> join the gene and the vector with <b>DNA ligase</b> to form recombinant DNA.</li>
<li><b>Transfer and selection:</b> introduce it into <b>competent</b> host cells (Ca²⁺ and heat shock) and select the transformants with a <b>selectable marker</b> such as ampicillin resistance.</li>
<li><b>Expression and extraction:</b> grow the host in a <b>bioreactor</b> under optimal conditions so that the gene is expressed. Separate and purify the protein by <b>downstream processing</b>, then formulate and test it.</li>
</ol>
"""),
("(a) Name the three steps of a PCR cycle. (b) Starting with 5 double-stranded DNA molecules, how many copies are present after 10 cycles? (c) Why is the polymerase from Thermus aquaticus used? (3 marks)", """
<ol>
<li>(a) <b>Denaturation</b> (strands separated by heat), <b>annealing</b> (primers bind) and <b>extension</b> (polymerase adds nucleotides to the primers).</li>
<li>(b) The number doubles in every cycle: N = N₀ × 2ⁿ = 5 × 2¹⁰ = 5 × 1024 = <b>5120 molecules</b>.</li>
<li>(c) It is <b>thermostable</b>: it stays active at the high temperature that denatures the DNA, so fresh enzyme is not needed in every cycle.</li>
</ol>
"""),
("Case study: A circular plasmid of 5000 base pairs was digested in three tubes and run on an agarose gel. Tube 1 (EcoR I) gave one band of 5000 bp. Tube 2 (BamH I) gave one band of 5000 bp. Tube 3 (both enzymes) gave two bands, one of which was 3200 bp. (a) How many sites does each enzyme have on this plasmid? (b) Find the size of the other band in tube 3. (c) Which fragment in tube 3 is nearer the anode, and why? (d) How are the bands made visible? (4 marks)", """
<ol>
<li>(a) <b>One site each.</b> Cutting a circle once gives one linear piece of the full length, 5000 bp.</li>
<li>(b) The two pieces add up to the whole plasmid: 5000 − 3200 = <b>1800 bp</b>.</li>
<li>(c) The <b>1800 bp</b> fragment. DNA is negatively charged and moves towards the anode, and the gel acts as a sieve, so the smaller fragment moves farther.</li>
<li>(d) The gel is stained with <b>ethidium bromide</b> and viewed under <b>UV radiation</b>; the DNA shows as bright orange bands.</li>
</ol>
"""),
("Why does a bacterial cell not take up DNA readily? Describe how it is made competent, and name one method each for introducing DNA into an animal cell and a plant cell. (3 marks)", """
<ol>
<li>DNA is a <b>hydrophilic</b> molecule, so it cannot pass through the cell membrane.</li>
<li>The cells are treated with a <b>divalent cation such as Ca²⁺</b>, incubated with the recombinant DNA <b>on ice</b>, placed briefly at <b>42 °C</b> (heat shock) and returned to <b>ice</b>.</li>
<li>Animal cell: <b>micro-injection</b> into the nucleus. Plant cell: <b>biolistics (gene gun)</b>, using gold or tungsten micro-particles coated with DNA.</li>
</ol>
"""),
("(a) Draw a labelled diagram of a simple stirred-tank bioreactor. (b) Mention the function of its stirrer and of its sampling ports. (c) What is downstream processing? Name two stages a drug must pass after it. (5 marks)", """
<ol>
<li>(a) See Fig. 5(a). Label the <b>motor, stirrer with flat-bladed impeller, foam breaker, culture broth, sterile air inlet, acid/base inlet for pH control</b> and <b>steam for sterilisation</b>.</li>
<li>(b) The <b>stirrer</b> mixes the contents evenly and makes <b>oxygen available</b> throughout the vessel. The <b>sampling ports</b> allow small volumes of the culture to be withdrawn periodically for testing.</li>
<li>(c) <b>Downstream processing</b> is the set of processes, mainly <b>separation and purification</b>, that a product goes through after the biosynthetic stage and before it is marketed.</li>
<li>A drug is then <b>formulated</b> with suitable preservatives and must pass <b>clinical trials</b>; strict quality-control testing is also needed.</li>
</ol>
"""),
("Assertion (A): A cloning vector should preferably have a single recognition site for a commonly used restriction enzyme. Reason (R): If the vector has several sites for the enzyme, it is cut into several fragments, which complicates gene cloning. (1 mark)", """
<p class="ans"><b>Both A and R are true, and R is the correct explanation of A.</b> With a single site the circular vector is simply opened at one known place, ready to receive the foreign DNA.</p>
"""),
],
"mistakes": [
("Direction of DNA in the gel", "DNA moves to the cathode because it is positive.", "DNA is negatively charged and moves towards the anode (+)."),
("Blue and colourless colonies reversed", "Blue colonies are the recombinants.", "Recombinants are colourless: the insert inactivates β-galactosidase. Blue means no insert."),
("Transformant = recombinant", "All colonies on ampicillin carry the foreign gene.", "They carry a plasmid. Only those that also fail to grow on tetracycline (insert at BamH I) are recombinants."),
("Sticky ends joined by hydrogen bonds only", "Hydrogen bonds seal the gene into the vector.", "Hydrogen bonds only hold the ends together; DNA ligase joins the backbones."),
("Palindrome read wrongly", "The two strands read the same from left to right.", "They read the same when both are read in the 5′ → 3′ direction."),
("Order of PCR steps", "Annealing, denaturation, extension.", "Denaturation → annealing → extension."),
("Cell-wall enzymes mixed up", "Cellulase for fungi and chitinase for bacteria.", "Lysozyme for bacteria, cellulase for plant cells, chitinase for fungi."),
],
"revision": [
"Two core principles: genetic engineering and bioprocess engineering (sterile conditions).",
"First recombinant DNA: Cohen and Boyer, 1972; plasmid of Salmonella typhimurium, cloned in E. coli.",
"Three steps to a GMO: identify the DNA, introduce it into the host, maintain it and pass it to the progeny.",
"EcoRI = Escherichia coli, strain RY 13, first enzyme; it cuts between G and A in GAATTC.",
"Hind II was the first sequence-specific restriction endonuclease: it recognises six base pairs.",
"Exonucleases cut from the ends; endonucleases cut within the DNA.",
"Gel electrophoresis: agarose from seaweed; DNA moves to the anode; smallest fragment goes farthest.",
"Ethidium bromide + UV = bright orange bands; taking DNA out of the gel = elution.",
"A vector needs ori, a selectable marker and preferably single cloning sites.",
"pBR322: BamH I and Sal I in tetᴿ; Pst I and Pvu I in ampᴿ; Pvu II in rop.",
"Insertional inactivation of β-galactosidase: recombinants colourless, non-recombinants blue.",
"Plants: Ti plasmid of Agrobacterium tumefaciens, gene gun. Animals: disarmed retroviruses, micro-injection.",
"Competent cells: Ca²⁺ → ice → 42 °C heat shock → ice.",
"DNA isolation: lysozyme / cellulase / chitinase, then ribonuclease, protease and chilled ethanol.",
"PCR: denaturation, annealing, extension; Taq polymerase is thermostable; 2³⁰ ≈ 1 billion copies.",
"Bioreactor: 100–1000 L, stirred tank; downstream processing = separation and purification.",
],
"practice": [
("chapters/biotechnology-12.html", "Biotechnology quiz"),
("cbse-class-12-biology-mock-papers.html", "Class 12 Biology mock papers"),
("virtual-labs/biology/34-dna-extraction-from-fruit.html", "DNA extraction from fruit virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
