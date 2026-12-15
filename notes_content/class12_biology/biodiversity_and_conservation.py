"""Class 12 Biology — Chapter 13: Biodiversity and Conservation (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "biodiversity-and-conservation",
"class": "12", "subject": "Biology", "subject_slug": "biology", "number": 13,
"title": "Biodiversity and Conservation",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit X · Ecology and Environment",
"description": "CBSE Class 12 Biology Chapter 13 notes: genetic, species and ecological diversity, latitudinal gradients, the species–area relationship, Tilman and the rivet popper hypothesis, the Evil Quartet, reasons for conservation, hotspots, sacred groves, Ramsar sites, in situ and ex situ methods — with labelled diagrams and solved questions.",
"glance": """
<p><b>Biodiversity</b> is the variety of life at every level, from genes to ecosystems. This chapter asks four questions: how much diversity is there, how is it <b>distributed</b> over the Earth, why is it being <b>lost</b>, and how can we <b>conserve</b> it? Answers here depend on exact names, figures and examples, so learn each idea together with its example. The chapter belongs to Unit X (Ecology and Environment, 10 marks).</p>
<ul>
  <li>Explain the <b>three levels</b> of biodiversity, with an Indian example of each.</li>
  <li>Give three reasons why the <b>tropics</b> are richer in species.</li>
  <li>Draw and interpret the <b>species–area graph</b>, including the meaning of Z.</li>
  <li>Describe the <b>Evil Quartet</b> and the <b>rivet popper hypothesis</b>.</li>
  <li>Compare <b>in situ</b> and <b>ex situ</b> conservation; explain <b>hotspots</b> and sacred groves.</li>
</ul>
""",
"concepts": [
("What is biodiversity? The three levels", """
<p>There are more than <b>20,000</b> species of ants, <b>3,00,000</b> species of beetles, <b>28,000</b> species of fishes and nearly <b>20,000</b> species of orchids. But diversity exists at all levels of biological organisation, from macromolecules within cells to biomes. <b>Biodiversity</b>, a term popularised by the sociobiologist <b>Edward Wilson</b>, describes this <b>combined diversity at all levels</b>. Three levels matter most:</p>
<table><tr><th>Level</th><th>Meaning</th><th>Examples</th></tr>
<tr><td><b>Genetic diversity</b></td><td>Variation in genes <b>within a single species</b> over its distributional range</td><td><i>Rauwolfia vomitoria</i> growing in different Himalayan ranges varies in the potency and concentration of its active chemical, <b>reserpine</b>. India has more than <b>50,000</b> genetically different strains of rice and <b>1,000</b> varieties of mango.</td></tr>
<tr><td><b>Species diversity</b></td><td>Variety <b>at the species level</b></td><td>The <b>Western Ghats</b> have a greater amphibian species diversity than the Eastern Ghats.</td></tr>
<tr><td><b>Ecological diversity</b></td><td>Variety <b>at the ecosystem level</b></td><td>India (deserts, rain forests, mangroves, coral reefs, wetlands, estuaries, alpine meadows) has greater ecosystem diversity than Norway.</td></tr></table>
<p>This diversity took <b>millions of years</b> to accumulate. At present rates of loss, it could go in less than two centuries.</p>
"""),
("How many species are there?", """
<p>According to the <b>IUCN (2004)</b>, slightly more than <b>1.5 million</b> species of plants and animals have been described. Inventories are more complete for temperate than for tropical countries, so biologists compare the temperate and tropical richness of a well-studied group, the <b>insects</b>, and extrapolate the ratio to other groups. Extreme estimates range from 20 to 50 million; <b>Robert May</b>'s more conservative and scientifically sound estimate is about <b>7 million</b>.</p>
<p><b>What the recorded species show:</b></p>
<ul>
  <li>More than <b>70%</b> are <b>animals</b>; plants (here including algae, fungi, bryophytes, gymnosperms and angiosperms) are no more than <b>22%</b>.</li>
  <li><b>Insects</b> are the most species-rich group: more than 70% of all animals. <b>Out of every 10 animals on the planet, 7 are insects.</b></li>
  <li>The number of <b>fungi</b> species is more than the combined total of fishes, amphibians, reptiles and mammals.</li>
</ul>
<p><b>Prokaryotes are left out of these estimates.</b> Conventional taxonomic methods are not suitable for identifying microbial species, and many species simply cannot be cultured in the laboratory. With biochemical or molecular criteria, their diversity alone might run into <b>millions</b>.</p>
"""),
("India's share of biodiversity", """
<p>India has only <b>2.4%</b> of the world's land area, but <b>8.1%</b> of global species diversity. It is one of the <b>12 mega diversity countries</b> of the world. Nearly <b>45,000</b> species of plants and <b>twice as many animals</b> have been recorded here.</p>
<p>If May's global estimate is right, only about <b>22%</b> of all species have been recorded so far. Applying this proportion to India suggests that more than <b>1,00,000</b> plant species and more than <b>3,00,000</b> animal species are still waiting to be discovered and described. Many may become extinct before we even find them.</p>
"""),
("Pattern 1: latitudinal gradients", """
<p>In general, <b>species diversity decreases as we move from the equator towards the poles</b>. The tropics (<b>23.5° N to 23.5° S</b>) generally harbour more species than temperate or polar areas.</p>
<table><tr><th>Place</th><th>Latitude</th><th>Bird species</th></tr>
<tr><td>Colombia</td><td>near the equator</td><td>nearly 1,400</td></tr>
<tr><td>India</td><td>about 8° N to 37° N; much of it tropical</td><td>more than 1,200</td></tr>
<tr><td>New York</td><td>41° N</td><td>105</td></tr>
<tr><td>Greenland</td><td>71° N</td><td>56</td></tr></table>
<p>A forest in a tropical region such as <b>Ecuador</b> has up to <b>10 times</b> as many species of vascular plants as a temperate forest of equal area in the Midwest of the USA. The largely tropical <b>Amazonian rain forest</b> has the <b>greatest biodiversity on Earth</b>: more than 40,000 species of plants, 3,000 of fishes, 1,300 of birds, 427 of mammals, 427 of amphibians, 378 of reptiles and more than 1,25,000 of invertebrates.</p>
"""),
("Why are the tropics so rich in species?", """
<p>Three main hypotheses have been proposed:</p>
<ol>
  <li><b>More time for speciation.</b> Speciation is generally a function of time. Temperate regions had frequent glaciations in the past, whereas tropical latitudes remained <b>relatively undisturbed for millions of years</b>, giving a long evolutionary time for species to diversify.</li>
  <li><b>A constant environment.</b> Tropical environments are <b>less seasonal, relatively more constant and predictable</b>. Such environments promote <b>niche specialisation</b>, which leads to greater species diversity.</li>
  <li><b>More solar energy.</b> The tropics receive more solar energy, which contributes to <b>higher productivity</b>; this might in turn contribute indirectly to greater diversity.</li>
</ol>
"""),
("Pattern 2: the species–area relationship", """
<p>While exploring South America, the German naturalist and geographer <b>Alexander von Humboldt</b> observed that within a region <b>species richness increased with increasing explored area, but only up to a limit</b>. For a wide variety of taxa (angiosperm plants, birds, bats, freshwater fishes) the graph of species richness against area is a <b>rectangular hyperbola</b>. On a <b>logarithmic scale</b> it becomes a <b>straight line</b>:</p>
<p class="eq">log S = log C + Z log A</p>
<p>Here <b>S</b> = species richness, <b>A</b> = area, <b>Z</b> = slope of the line (regression coefficient) and <b>C</b> = Y-intercept (the log–log line cuts the axis at log C). In the ordinary form the equation is S = CAᶻ.</p>
<ul>
  <li><b>Small areas within a region:</b> Z lies between <b>0.1 and 0.2</b>, whatever the taxonomic group or region. Plants in Britain, birds in California and molluscs in New York state give very similar slopes.</li>
  <li><b>Very large areas such as entire continents:</b> the line is much steeper, with Z from <b>0.6 to 1.2</b>. For fruit-eating (<b>frugivorous</b>) birds and mammals in the tropical forests of different continents, Z = <b>1.15</b>.</li>
</ul>
<p><b>Meaning of a steeper slope:</b> species richness rises faster for the same proportionate increase in area.</p>
"""),
("Does species diversity matter to an ecosystem?", """
<p>Ecologists long believed that communities with more species are more <b>stable</b>. A stable community</p>
<ul>
  <li>does not show too much variation in <b>productivity</b> from year to year;</li>
  <li>is <b>resistant or resilient</b> to occasional natural or man-made disturbances; and</li>
  <li>is <b>resistant to invasion</b> by alien species.</li>
</ul>
<p><b>David Tilman's</b> long-term experiments on <b>outdoor plots</b> gave evidence: plots with <b>more species</b> showed <b>less year-to-year variation in total biomass</b>, and increased diversity contributed to <b>higher productivity</b>.</p>
<p><b>The rivet popper hypothesis.</b> Stanford ecologist <b>Paul Ehrlich</b> used an analogy for the loss of species. In an aeroplane (the <b>ecosystem</b>) all parts are joined by thousands of rivets (<b>species</b>). If every passenger pops a rivet to take home (<b>causing a species to become extinct</b>), flight safety (<b>proper ecosystem functioning</b>) may not be affected at first, but over time the plane becomes dangerously weak. It also matters <b>which</b> rivet is removed. Losing rivets on the <b>wings</b> (<b>key species</b> that drive major ecosystem functions) is a far more serious threat than losing a few rivets on the seats or windows inside.</p>
"""),
("Loss of biodiversity: the record", """
<p>The colonisation of tropical Pacific islands by humans is said to have led to the extinction of more than <b>2,000</b> species of native birds. The <b>IUCN Red List (2004)</b> documents the extinction of <b>784 species in the last 500 years</b>: 338 vertebrates, 359 invertebrates and 87 plants. In the twenty years before that record alone, 27 species disappeared.</p>
<p><b>Recent extinctions to remember:</b> the <b>dodo</b> (Mauritius), <b>quagga</b> (Africa), <b>thylacine</b> (Australia), <b>Steller's sea cow</b> (Russia) and three subspecies of tiger, <b>Bali, Javan and Caspian</b>.</p>
<p>More than <b>15,500</b> species worldwide face the threat of extinction, including <b>12%</b> of all bird species, <b>23%</b> of mammals, <b>32%</b> of amphibians and <b>31%</b> of gymnosperms.</p>
<p><b>The sixth extinction.</b> Since life began, the Earth has seen <b>five</b> episodes of mass extinction. The sixth, now in progress, differs in its <b>rate</b>: current extinctions are <b>100 to 1,000 times faster</b> than in pre-human times, and <b>our activities</b> are responsible. If the trend continues, nearly half of all species might be wiped out within the next 100 years.</p>
<p><b>Effects of losing biodiversity in a region:</b></p>
<ol>
  <li>decline in <b>plant production</b>;</li>
  <li>lowered <b>resistance</b> to environmental perturbations such as drought;</li>
  <li>increased <b>variability</b> in ecosystem processes such as plant productivity, water use, and pest and disease cycles.</li>
</ol>
"""),
("Causes of loss: the Evil Quartet", """
<p>The four major causes of the accelerated, human-made loss of species are nicknamed <b>“The Evil Quartet”</b>.</p>
<ol>
  <li><b>Habitat loss and fragmentation</b> — the <b>most important</b> cause. Tropical rain forests once covered more than <b>14%</b> of the Earth's land surface; they now cover no more than <b>6%</b>. The Amazon forest, called the “lungs of the planet”, is being cut and cleared to grow <b>soya beans</b> or to make <b>grasslands for beef cattle</b>. Pollution also degrades habitats. When a large habitat is broken into small fragments, mammals and birds that need <b>large territories</b> and animals with <b>migratory habits</b> decline.</li>
  <li><b>Over-exploitation</b> — when need turns into greed, nature is over-used. <b>Steller's sea cow</b> and the <b>passenger pigeon</b> became extinct in the last 500 years because of this. Many <b>marine fish</b> populations are over-harvested today.</li>
  <li><b>Alien species invasions</b> — some species introduced into a new area, by accident or on purpose, turn <b>invasive</b> and cause the decline or extinction of indigenous species.
    <ul>
      <li><b>Nile perch</b>, introduced into <b>Lake Victoria</b> in East Africa, led to the extinction of more than <b>200 species of cichlid fish</b>.</li>
      <li><b>Carrot grass (<i>Parthenium</i>)</b>, <b><i>Lantana</i></b> and <b>water hyacinth (<i>Eichhornia</i>)</b> are invasive weeds in India.</li>
      <li>The African catfish <b><i>Clarias gariepinus</i></b>, introduced illegally for aquaculture, threatens the indigenous catfishes in our rivers.</li>
    </ul></li>
  <li><b>Co-extinctions</b> — when a species becomes extinct, the species associated with it in an <b>obligatory</b> way also become extinct. If a host fish dies out, its unique assemblage of <b>parasites</b> meets the same fate. In a coevolved <b>plant–pollinator mutualism</b>, the loss of one partner invariably leads to the loss of the other.</li>
</ol>
"""),
("Why should we conserve biodiversity?", """
<table><tr><th>Argument</th><th>Reasoning</th><th>Examples</th></tr>
<tr><td><b>Narrowly utilitarian</b></td><td><b>Direct economic benefits</b> to humans.</td><td>Food (cereals, pulses, fruits), firewood, fibre, construction material; industrial products (tannins, lubricants, dyes, resins, perfumes); medicines. More than <b>25%</b> of drugs sold worldwide are derived from plants, and <b>25,000</b> plant species contribute to traditional medicines.</td></tr>
<tr><td><b>Broadly utilitarian</b></td><td>Biodiversity plays a major role in <b>ecosystem services</b>, which have no easy price tag.</td><td><b>Oxygen</b> from photosynthesis (NCERT quotes an estimate of 20% of atmospheric oxygen for the Amazon); <b>pollination</b> by bees, bumblebees, birds and bats; <b>aesthetic pleasure</b>, such as a walk through thick woods.</td></tr>
<tr><td><b>Ethical</b></td><td>We share the planet with millions of species, and <b>every species has an intrinsic value</b>, even if it has no economic value to us.</td><td>Our moral duty to pass on this biological legacy in good order to future generations.</td></tr></table>
<p><b>Bioprospecting</b> means exploring molecular, genetic and species-level diversity for products of economic importance.</p>
"""),
("In situ conservation: hotspots and protected areas", """
<p><b>In situ (on-site)</b> conservation protects a threatened species <b>in its natural habitat</b>. The whole ecosystem is protected, and so biodiversity at all levels: <b>we save the entire forest to save the tiger</b>.</p>
<p><b>Biodiversity hotspots.</b> Resources are limited, so conservationists identified regions for maximum protection. A hotspot has</p>
<ul>
  <li>very high levels of <b>species richness</b>;</li>
  <li>a high degree of <b>endemism</b> (species confined to that region and found nowhere else);</li>
  <li><b>accelerated habitat loss</b>.</li>
</ul>
<p>Initially 25 hotspots were identified and nine were added, giving <b>34</b> in NCERT. They cover <b>less than 2%</b> of the Earth's land area, yet their strict protection could reduce the ongoing mass extinctions by almost <b>30%</b>. Three cover parts of India: <b>Western Ghats and Sri Lanka, Indo-Burma</b> and <b>Himalaya</b>.</p>
<p><b>Legally protected areas.</b> NCERT gives the Indian figures as <b>14 biosphere reserves, 90 national parks</b> and <b>448 wildlife sanctuaries</b>. Actual numbers have grown since; quote the textbook figures unless the question gives others.</p>
<p><b>Sacred groves</b> are tracts of forest set aside by tradition, in which all the trees and wildlife within are venerated and given <b>total protection</b>. They are found in the <b>Khasi and Jaintia Hills</b> of Meghalaya, the <b>Aravalli Hills</b> of Rajasthan, the <b>Western Ghats</b> of Karnataka and Maharashtra, and the <b>Sarguja, Chanda and Bastar</b> areas of central India. In Meghalaya they are the last refuges for many rare and threatened plants.</p>
"""),
("Ramsar sites, endangered organisms and the Red Data Book", """
<p>The CBSE syllabus names these terms; learn a one-line definition of each.</p>
<ul>
  <li><b>Ramsar sites</b> — <b>wetlands of international importance</b>, listed under the Ramsar Convention, signed in <b>1971</b> at <b>Ramsar, Iran</b>. Indian examples: <b>Chilika Lake</b> (Odisha) and <b>Keoladeo National Park</b> (Rajasthan).</li>
  <li><b>Endangered organism</b> — a species facing a <b>very high risk of extinction in the wild</b>, for example the <b>tiger</b>.</li>
  <li><b>Extinct species</b> — one of which <b>no living individual</b> remains, for example the dodo.</li>
  <li><b>Red Data Book</b> — a record of species <b>threatened with extinction</b>, with their conservation status. The worldwide list is the <b>IUCN Red List</b>.</li>
</ul>
"""),
("Ex situ conservation", """
<p><b>Ex situ (off-site)</b> conservation takes threatened animals and plants <b>out of their natural habitat</b> and gives them protection and special care. It is the desirable approach when a species needs <b>urgent</b> measures to save it from extinction.</p>
<ul>
  <li><b>Zoological parks, botanical gardens and wildlife safari parks.</b> Many animals that are extinct in the wild continue to be maintained in zoological parks.</li>
  <li><b>Cryopreservation</b> — gametes of threatened species are kept viable and fertile for long periods at very low temperature (liquid nitrogen, −196 °C).</li>
  <li><b>In vitro fertilisation</b> of eggs, and propagation of plants by <b>tissue culture</b>.</li>
  <li><b>Seed banks</b> — seeds of different genetic strains of commercially important plants are kept for long periods.</li>
</ul>
"""),
("International efforts", """
<p>Conservation is a <b>collective responsibility of all nations</b>.</p>
<ul>
  <li><b>The Earth Summit, Rio de Janeiro, 1992</b> — the <b>Convention on Biological Diversity</b> called upon all nations to take appropriate measures for the <b>conservation</b> of biodiversity and the <b>sustainable utilisation</b> of its benefits.</li>
  <li><b>The World Summit on Sustainable Development, Johannesburg (South Africa), 2002</b> — <b>190 countries</b> pledged to achieve, <b>by 2010</b>, a significant reduction in the rate of biodiversity loss.</li>
</ul>
"""),
],
"diagrams": [
("global-species", "Proportions of recorded species (angles approximate). Animals dominate, and insects dominate the animals.", """
<svg viewBox="0 0 600 350" role="img" aria-labelledby="t-gs" xmlns="http://www.w3.org/2000/svg">
<title id="t-gs">Pie charts of the share of animals and plants among recorded species, and of insects among animals</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="15" fill="#1f2937" text-anchor="middle">
<text x="150" y="28" font-weight="700" font-size="16">(a) All recorded species</text><text x="450" y="28" font-weight="700" font-size="16">(b) All recorded animals</text>
<path d="M150 175 L150.0 63.0 A112 112 0 1 1 40.0 196.0Z" fill="#fbe6a3" stroke="#3a4a63" stroke-width="1.6"/>
<path d="M150 175 L40.0 196.0 A112 112 0 0 1 108.8 70.9Z" fill="#b9e0c8" stroke="#3a4a63" stroke-width="1.6"/>
<path d="M150 175 L108.8 70.9 A112 112 0 0 1 150.0 63.0Z" fill="#d5dbe5" stroke="#3a4a63" stroke-width="1.6"/>
<path d="M450 175 L450.0 63.0 A112 112 0 1 1 340.0 196.0Z" fill="#f7c6bf" stroke="#3a4a63" stroke-width="1.6"/>
<path d="M450 175 L340.0 196.0 A112 112 0 0 1 450.0 63.0Z" fill="#fbe6a3" stroke="#3a4a63" stroke-width="1.6"/>
<text x="180" y="205" font-weight="700">Animals</text><text x="180" y="225">more than 70%</text>
<text x="90" y="134" font-weight="700">Plants*</text><text x="90" y="153">≤ 22%</text>
<line x1="132" y1="78" x2="112" y2="50" stroke="#6b7280" stroke-width="1.3"/><text x="106" y="50" text-anchor="end">others</text>
<text x="475" y="205" font-weight="700">Insects</text><text x="475" y="225">more than 70%</text>
<text x="405" y="122" font-weight="700">Other</text><text x="405" y="141">animals</text>
<text x="300" y="312" font-size="14">* “Plants” here includes algae, fungi, bryophytes,</text><text x="300" y="331" font-size="14">gymnosperms and angiosperms. Prokaryotes are not counted.</text>
</g>
</svg>
"""),
("latitude", "Latitudinal gradient in bird species: the number falls from the equator towards the poles.", """
<svg viewBox="0 -30 600 430" role="img" aria-labelledby="t-lat" xmlns="http://www.w3.org/2000/svg">
<title id="t-lat">Bar chart of bird species in Colombia, India, New York and Greenland</title>
<defs><marker id="la" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="13" markerHeight="13" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#1a3a6b"/></marker></defs>
<g stroke="#e5e7eb"><line x1="80" y1="257.1" x2="580" y2="257.1"/><line x1="80" y1="214.3" x2="580" y2="214.3"/><line x1="80" y1="171.4" x2="580" y2="171.4"/><line x1="80" y1="128.6" x2="580" y2="128.6"/><line x1="80" y1="85.7" x2="580" y2="85.7"/><line x1="80" y1="42.9" x2="580" y2="42.9"/></g>
<g stroke="#3a4a63" stroke-width="1.4"><rect x="110" y="0" width="70" height="300" fill="#2b9a80"/><rect x="232" y="42.9" width="70" height="257.1" fill="#7cc4a4"/><rect x="354" y="277.5" width="70" height="22.5" fill="#f3c969"/><rect x="476" y="288" width="70" height="12" fill="#a9c9ec"/></g>
<path d="M80 -18 L80 300 L585 300" fill="none" stroke="#1f2937" stroke-width="2"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="15" fill="#1f2937">
<g text-anchor="end" font-size="14"><text x="74" y="305">0</text><text x="74" y="262">200</text><text x="74" y="219">400</text><text x="74" y="176">600</text><text x="74" y="133">800</text><text x="74" y="91">1,000</text><text x="74" y="48">1,200</text><text x="74" y="5">1,400</text></g>
<text x="20" y="160" transform="rotate(-90 20 160)" text-anchor="middle" font-weight="700">Number of bird species</text>
<g text-anchor="middle"><text x="145" y="-8" font-weight="700">≈ 1,400</text><text x="267" y="35" font-weight="700">&gt; 1,200</text><text x="389" y="270" font-weight="700">105</text><text x="511" y="281" font-weight="700">56</text>
<text x="145" y="322" font-weight="700">Colombia</text><text x="267" y="322" font-weight="700">India</text><text x="389" y="322" font-weight="700">New York</text><text x="511" y="322" font-weight="700">Greenland</text>
<text x="145" y="341" font-size="14">near equator</text><text x="267" y="341" font-size="14">8°–37° N</text><text x="389" y="341" font-size="14">41° N</text><text x="511" y="341" font-size="14">71° N</text></g>
<text x="328" y="386" text-anchor="middle" font-weight="700" fill="#1a3a6b">Distance from the equator increases</text></g>
<path d="M110 360 L546 360" stroke="#1a3a6b" stroke-width="2.2" marker-end="url(#la)"/>
</svg>
"""),
("species-area", "The species–area relationship: a rectangular hyperbola on ordinary axes, and a straight line when both axes are on a log scale.", """
<svg viewBox="0 0 600 420" role="img" aria-labelledby="t-sa" xmlns="http://www.w3.org/2000/svg">
<title id="t-sa">Species richness plotted against area, with the curve S equals C A to the power Z and its log-log straight line</title>
<defs><marker id="sa" viewBox="0 0 10 10" refX="8" refY="5" markerUnits="userSpaceOnUse" markerWidth="14" markerHeight="14" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker></defs>
<path d="M90 350 L90 24" stroke="#1f2937" stroke-width="2.2" marker-end="url(#sa)"/><path d="M90 350 L575 350" stroke="#1f2937" stroke-width="2.2" marker-end="url(#sa)"/>
<path d="M90 350 L90.2 318.5 L90.9 303.5 L92.2 289.9 L94.5 277.0 L99.0 261.4 L105.8 246.3 L114.8 232.4 L126.0 219.3 L139.5 207.2 L157.5 194.2 L180.0 181.1 L207.0 168.3 L238.5 155.7 L274.5 143.5 L315.0 131.7 L360.0 120.3 L405.0 110.2 L450.0 101.1 L495.0 92.7 L540.0 85.0" fill="none" stroke="#237d69" stroke-width="3.5"/>
<path d="M90 300 L540 165" stroke="#b42318" stroke-width="3" stroke-dasharray="9 5"/>
<path d="M330 228 L430 228 L430 198" fill="none" stroke="#6b7280" stroke-width="1.5"/>
<circle cx="90" cy="300" r="5" fill="#b42318"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="16" fill="#1f2937">
<text x="32" y="190" transform="rotate(-90 32 190)" text-anchor="middle" font-weight="700">Species richness (S)</text>
<text x="330" y="384" text-anchor="middle" font-weight="700">Area (A)</text>
<text x="300" y="60" font-weight="700" fill="#237d69" font-size="18">S = CAᶻ</text><text x="384" y="60" font-size="14" fill="#237d69">(rectangular hyperbola)</text>
<text x="180" y="326" font-weight="700" fill="#b42318" font-size="17">log S = log C + Z log A</text><text x="390" y="326" font-size="14" fill="#b42318">(log–log scale)</text>
<text x="438" y="222" font-size="14">slope = Z</text>
<text x="84" y="305" text-anchor="end" font-size="14">log C</text>
<text x="330" y="408" text-anchor="middle" font-size="14">solid curve: ordinary scale · dashed line: both axes logarithmic</text>
</g>
</svg>
"""),
("evil-quartet", "The Evil Quartet: the four major causes of biodiversity loss, each with the examples to quote.", """
<svg viewBox="0 0 600 430" role="img" aria-labelledby="t-eq" xmlns="http://www.w3.org/2000/svg">
<title id="t-eq">Four causes of biodiversity loss with examples</title>
<defs><marker id="qa" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="14" markerHeight="14" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#3a4a63"/></marker></defs>
<g stroke="#3a4a63" stroke-width="2.4"><path d="M210 150 L238 182" marker-end="url(#qa)"/><path d="M390 150 L362 182" marker-end="url(#qa)"/><path d="M210 280 L238 248" marker-end="url(#qa)"/><path d="M390 280 L362 248" marker-end="url(#qa)"/></g>
<g stroke-width="2.2"><rect x="12" y="14" width="280" height="134" rx="12" fill="#fdecea" stroke="#b42318"/><rect x="308" y="14" width="280" height="134" rx="12" fill="#fff7e0" stroke="#c9a227"/><rect x="12" y="282" width="280" height="134" rx="12" fill="#e6f4ef" stroke="#237d69"/><rect x="308" y="282" width="280" height="134" rx="12" fill="#efe8fa" stroke="#6b4fa0"/><rect x="190" y="184" width="220" height="62" rx="31" fill="#1a3a6b" stroke="#0f2347"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14.5" fill="#1f2937" text-anchor="middle">
<text x="300" y="210" font-weight="700" font-size="17" fill="#fff">Loss of biodiversity</text><text x="300" y="231" fill="#e8cc6a">“The Evil Quartet”</text>
<text x="152" y="38" font-weight="700" font-size="15">1. Habitat loss and</text><text x="152" y="57" font-weight="700" font-size="15">fragmentation</text><text x="152" y="82">rain forests: 14% → 6% of land</text><text x="152" y="103">Amazon cleared for soya, cattle</text><text x="152" y="131" font-weight="700" fill="#b42318">most important cause</text>
<text x="448" y="38" font-weight="700" font-size="15">2. Over-exploitation</text><text x="448" y="68">Steller's sea cow,</text><text x="448" y="88">passenger pigeon (extinct)</text><text x="448" y="116">over-harvested marine fish</text>
<text x="152" y="306" font-weight="700" font-size="15">3. Alien species invasions</text><text x="152" y="332">Nile perch in Lake Victoria:</text><text x="152" y="352">over 200 cichlid species lost</text><text x="152" y="379"><tspan font-style="italic">Parthenium, Lantana, Eichhornia,</tspan></text><text x="152" y="399" font-style="italic">Clarias gariepinus</text>
<text x="448" y="306" font-weight="700" font-size="15">4. Co-extinctions</text><text x="448" y="336">host fish and its parasites</text><text x="448" y="364">plant and its coevolved</text><text x="448" y="384">pollinator</text>
</g>
</svg>
"""),
("conservation", "Ways of conserving biodiversity: in situ (on-site) and ex situ (off-site).", """
<svg viewBox="0 0 600 470" role="img" aria-labelledby="t-con" xmlns="http://www.w3.org/2000/svg">
<title id="t-con">Flow chart of in situ and ex situ conservation methods</title>
<defs><marker id="ca" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" markerWidth="14" markerHeight="14" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#3a4a63"/></marker></defs>
<g stroke="#3a4a63" stroke-width="2.2" fill="none"><path d="M300 56 L300 78 L152 78 L152 96" marker-end="url(#ca)"/><path d="M300 78 L448 78 L448 96" marker-end="url(#ca)"/>
<path d="M28 176 L28 440 M28 210 H46 M28 256 H46 M28 302 H46 M28 348 H46 M28 394 H46 M28 440 H46"/><path d="M324 176 L324 394 M324 210 H342 M324 256 H342 M324 302 H342 M324 348 H342 M324 394 H342"/></g>
<rect x="130" y="12" width="340" height="44" rx="12" fill="#1a3a6b"/>
<g stroke-width="2.2"><rect x="12" y="98" width="280" height="78" rx="12" fill="#e6f4ef" stroke="#237d69"/><rect x="308" y="98" width="280" height="78" rx="12" fill="#fff7e0" stroke="#c9a227"/></g>
<g fill="#f5fbf8" stroke="#237d69" stroke-width="1.5"><rect x="46" y="192" width="246" height="36" rx="8"/><rect x="46" y="238" width="246" height="36" rx="8"/><rect x="46" y="284" width="246" height="36" rx="8"/><rect x="46" y="330" width="246" height="36" rx="8"/><rect x="46" y="376" width="246" height="36" rx="8"/><rect x="46" y="422" width="246" height="36" rx="8"/></g>
<g fill="#fffcf3" stroke="#c9a227" stroke-width="1.5"><rect x="342" y="192" width="246" height="36" rx="8"/><rect x="342" y="238" width="246" height="36" rx="8"/><rect x="342" y="284" width="246" height="36" rx="8"/><rect x="342" y="330" width="246" height="36" rx="8"/><rect x="342" y="376" width="246" height="36" rx="8"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14.5" fill="#1f2937" text-anchor="middle">
<text x="300" y="40" font-weight="700" font-size="17" fill="#fff">Conservation of biodiversity</text>
<text x="152" y="122" font-weight="700" font-size="16">In situ (on-site)</text><text x="152" y="143">in the natural habitat;</text><text x="152" y="163">whole ecosystem is protected</text>
<text x="448" y="122" font-weight="700" font-size="16">Ex situ (off-site)</text><text x="448" y="143">outside the natural habitat;</text><text x="448" y="163">special care for threatened species</text>
<text x="169" y="215">Biodiversity hotspots</text><text x="169" y="261">Biosphere reserves</text><text x="169" y="307">National parks</text><text x="169" y="353">Wildlife sanctuaries</text><text x="169" y="399">Sacred groves</text><text x="169" y="445">Ramsar sites (wetlands)</text>
<text x="465" y="215">Zoological parks</text><text x="465" y="261">Botanical gardens</text><text x="465" y="307">Wildlife safari parks</text><text x="465" y="353">Cryopreservation, seed banks</text><text x="465" y="399">IVF, tissue culture</text>
</g>
</svg>
"""),
],
"formulas": [
("Species–area relationship", "S = CAᶻ", "rectangular hyperbola"),
("Log form", "log S = log C + Z log A", "straight line; slope Z, Y-intercept log C"),
("Z for small areas", "0.1 to 0.2", "plants in Britain, birds in California"),
("Z for continents", "0.6 to 1.2", "frugivorous birds and mammals: 1.15"),
("Biodiversity", "combined diversity at all levels of organisation", "genetic, species, ecological"),
("Genetic diversity", "gene variation within one species", "over 50,000 rice strains in India"),
("Endemism", "species confined to a region, found nowhere else", "a criterion for hotspots"),
("Hotspot", "high richness + high endemism + habitat loss", "Himalaya; 34 in the world"),
("Co-extinction", "obligate associates die out with a species", "parasites of a host fish"),
("Bioprospecting", "search of biodiversity for useful products", "new plant-based drugs"),
("In situ", "protection in the natural habitat", "national parks, sacred groves"),
("Ex situ", "protection outside the natural habitat", "zoos, seed banks, cryopreservation"),
],
"worked": [
("Name the three levels of biodiversity and give one Indian example of each. (3 marks)", """
<ul>
<li><b>Genetic diversity</b> (within a species): more than 50,000 genetically different strains of rice in India.</li>
<li><b>Species diversity</b> (at the species level): the Western Ghats have more amphibian species than the Eastern Ghats.</li>
<li><b>Ecological diversity</b> (at the ecosystem level): India's deserts, rain forests, mangroves, coral reefs, wetlands, estuaries and alpine meadows.</li>
</ul>
<p class="ans">One mark for each level with its example.</p>
"""),
("Why do tropical regions have greater species diversity than temperate regions? Give three reasons. (3 marks)", """
<ol>
<li><b>Time:</b> temperate regions had frequent glaciations, but the tropics stayed relatively undisturbed for millions of years, so species had a long time to diversify.</li>
<li><b>Environment:</b> tropical environments are less seasonal, more constant and predictable. This promotes niche specialisation and hence greater diversity.</li>
<li><b>Energy:</b> more solar energy is available, which raises productivity and may indirectly raise diversity.</li>
</ol>
"""),
("Draw the graph of species richness against area. Write its equation on a logarithmic scale, name the terms, and state what the value of Z tells us. (5 marks)", """
<ol>
<li><b>Graph</b> (as in Fig. 3): S on the Y-axis and A on the X-axis, showing a rectangular hyperbola for S = CAᶻ and a straight line for the log–log plot. (2 marks)</li>
<li><b>Equation:</b> log S = log C + Z log A. (1 mark)</li>
<li><b>Terms:</b> S = species richness, A = area, Z = slope of the line (regression coefficient), C = Y-intercept. (1 mark)</li>
<li><b>Z:</b> it shows how fast richness rises with area. For small areas within a region Z is 0.1 to 0.2, whatever the taxon. For entire continents the slope is steeper, 0.6 to 1.2; for example, 1.15 for frugivorous birds and mammals of tropical forests. (1 mark)</li>
</ol>
<p class="ans">Alexander von Humboldt first observed that richness increases with explored area, but only up to a limit.</p>
"""),
("For the plants of a region, log S = 1.0 + 0.2 log A, with A in km². (a) Find the number of species expected in 100 km² and in 10,000 km². (b) Does a 100-fold rise in area give a 100-fold rise in species? Explain. [antilog 1.4 ≈ 25; antilog 1.8 ≈ 63] (3 marks)", """
<ol>
<li>For A = 100: log A = 2, so log S = 1.0 + 0.2 × 2 = 1.4 and S ≈ <b>25 species</b>.</li>
<li>For A = 10,000: log A = 4, so log S = 1.0 + 0.2 × 4 = 1.8 and S ≈ <b>63 species</b>.</li>
<li>(b) <b>No.</b> The area rose 100 times but the species only about 2.5 times (63 ÷ 25 ≈ 2.5), because the slope Z is small (0.2), as is usual for small areas within a region.</li>
</ol>
"""),
("Explain the rivet popper hypothesis. Who proposed it? (3 marks)", """
<ol>
<li><b>Paul Ehrlich</b>, a Stanford ecologist, proposed it to explain how the loss of species affects an ecosystem.</li>
<li>The <b>aeroplane</b> stands for the ecosystem and its thousands of <b>rivets</b> for the species. Popping a rivet means causing a species to become extinct. The loss of a few rivets may not affect flight safety (ecosystem functioning) at first, but as more are removed the plane becomes dangerously weak.</li>
<li><b>Which</b> rivet is lost also matters. Rivets on the wings are like <b>key species</b> that drive major ecosystem functions, so their loss is far more serious than the loss of rivets on seats or windows.</li>
</ol>
"""),
("What is the ‘Evil Quartet’? Explain its four components with one example each. (5 marks)", """
<p>The <b>Evil Quartet</b> is the name given to the four major causes of the accelerated loss of biodiversity. (1 mark)</p>
<ol>
<li><b>Habitat loss and fragmentation</b> — the most important cause. Tropical rain forests have shrunk from over 14% to no more than 6% of the land surface. Fragmentation harms animals that need large territories or migrate.</li>
<li><b>Over-exploitation</b> — excessive use of a species by humans, as with Steller's sea cow and the passenger pigeon, both now extinct.</li>
<li><b>Alien species invasions</b> — introduced species turn invasive. The Nile perch in Lake Victoria caused the extinction of more than 200 species of cichlid fish.</li>
<li><b>Co-extinctions</b> — when a species dies out, those obligately associated with it also die out, such as the parasites of an extinct host fish.</li>
</ol>
<p class="ans">One mark for the meaning and one for each cause with its example.</p>
"""),
("Distinguish between in situ and ex situ conservation, giving two examples of each. Why is in situ said to protect biodiversity at all levels? (3 marks)", """
<table><tr><th>In situ</th><th>Ex situ</th></tr>
<tr><td>Species are protected <b>in</b> their natural habitat.</td><td>Species are taken <b>out of</b> their natural habitat and given special care.</td></tr>
<tr><td>National parks, sacred groves</td><td>Zoological parks, seed banks</td></tr></table>
<p class="ans">In situ methods protect the <b>whole ecosystem</b>, so genetic, species and ecological diversity are all conserved together: we save the entire forest to save the tiger.</p>
"""),
("Case study. A region has 1,500 plant species that occur nowhere else on Earth, and it has lost most of its original forest to farming. An ornamental water weed brought in from another continent now covers its lakes, and native fish are declining. (a) Give two reasons why the region may qualify as a hotspot. (b) Which component of the Evil Quartet does the weed represent? Name one such weed in India. (c) Suggest one in situ and one ex situ step to save the endemic plants. (4 marks)", """
<ol>
<li>(a) It has a <b>high degree of endemism</b> (1,500 species found nowhere else) and shows <b>accelerated habitat loss</b>. (1 mark)</li>
<li>(b) <b>Alien species invasion</b>. Example: water hyacinth (<i>Eichhornia</i>). (1 mark)</li>
<li>(c) <b>In situ:</b> declare the remaining forest a protected area, such as a national park or biosphere reserve. <b>Ex situ:</b> store seeds in a seed bank, or propagate the plants by tissue culture or in a botanical garden. (2 marks)</li>
</ol>
"""),
],
"mistakes": [
("Biodiversity limited to species", "“Biodiversity is the number of species in an area.”", "It is the combined diversity at all levels of organisation: genetic, species and ecological."),
("Genetic and species diversity mixed", "“50,000 strains of rice show species diversity.”", "All these strains belong to one species, so they show genetic diversity."),
("Wrong curve for species–area", "“The graph of S against A is a straight line.”", "It is a rectangular hyperbola on ordinary axes; only the log–log plot is a straight line."),
("Z values swapped", "“Z is 0.6 to 1.2 for small areas.”", "Small areas within a region: 0.1 to 0.2. Entire continents: 0.6 to 1.2."),
("Alien species and co-extinction confused", "“Nile perch killing cichlids is co-extinction.”", "That is alien species invasion. Co-extinction needs an obligatory link, such as host and parasite."),
("Hotspot half defined", "“A hotspot is a place with many species.”", "Very high species richness, a high degree of endemism, and accelerated habitat loss."),
("In situ and ex situ swapped", "“Botanical gardens and seed banks are in situ methods.”", "They are ex situ (off-site). National parks, sanctuaries, biosphere reserves and sacred groves are in situ."),
],
"revision": [
"Edward Wilson popularised the term biodiversity; levels: genetic, species, ecological.",
"Rauwolfia vomitoria: reserpine varies across Himalayan ranges — genetic diversity.",
"Described species: slightly more than 1.5 million (IUCN 2004); Robert May's estimate: about 7 million.",
"Animals over 70% of recorded species, plants no more than 22%; 7 of every 10 animals are insects.",
"India: 2.4% of land area, 8.1% of species; one of 12 mega diversity countries.",
"Birds: Colombia about 1,400, India over 1,200, New York 105, Greenland 56.",
"Tropics are richer because of more time, a constant environment and more solar energy.",
"Humboldt: log S = log C + Z log A; Z = 0.1–0.2 for small areas, 0.6–1.2 for continents.",
"Tilman: more species → less year-to-year variation in biomass and higher productivity.",
"Ehrlich's rivet popper: aeroplane = ecosystem, rivets = species, wing rivets = key species.",
"784 species extinct in 500 years; the sixth extinction is 100–1,000 times faster than pre-human rates.",
"Evil Quartet: habitat loss and fragmentation, over-exploitation, alien species, co-extinctions.",
"Why conserve: narrowly utilitarian, broadly utilitarian and ethical reasons.",
"34 hotspots, under 2% of land. India: Western Ghats and Sri Lanka, Indo-Burma, Himalaya.",
"NCERT figures for India: 14 biosphere reserves, 90 national parks, 448 wildlife sanctuaries.",
"Earth Summit, Rio 1992; World Summit, Johannesburg 2002 (190 countries, target 2010).",
],
"practice": [
("cbse-class-12-biology-mock-papers.html", "Class 12 Biology mock papers"),
("virtual-labs/biology/38-biodiversity-transect.html", "Virtual lab: biodiversity transect"),
("virtual-labs/biology/37-quadrat-sampling-population-estimate.html", "Virtual lab: quadrat method"),
("formula-board/", "Formula Board revision cards"),
],
}
