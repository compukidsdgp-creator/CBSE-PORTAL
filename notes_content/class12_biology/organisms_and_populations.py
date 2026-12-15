"""Class 12 Biology — Chapter 11: Organisms and Populations (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "organisms-and-populations",
"class": "12", "subject": "Biology", "subject_slug": "biology", "number": 11,
"title": "Organisms and Populations",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit X · Ecology and Environment",
"description": "CBSE Class 12 Biology Chapter 11 notes: population attributes (birth rate, death rate, sex ratio, age pyramids, density), exponential and logistic growth, life history variation, and population interactions — predation, competition, parasitism, commensalism and mutualism — with diagrams, solved numericals and common mistakes.",
"glance": """
<p>This chapter moves from the single organism to the <b>population</b>. It first asks what a population has that an individual does not — birth rate, death rate, sex ratio, age distribution and density. It then shows how populations grow, without limits (<b>exponential</b>) and with limits (<b>logistic</b>), and ends with the ways two species living together affect each other. It belongs to Unit X (Ecology and Environment, 10 marks).</p>
<ul>
  <li>Calculate <b>birth rate, death rate</b> and change in <b>population density</b>.</li>
  <li>Draw and interpret the three <b>age pyramids</b>.</li>
  <li>Compare <b>J-shaped and S-shaped</b> growth curves, with equations and the meaning of r and K.</li>
  <li>Identify an <b>interaction</b> from a given pair of species and write its signs (+, −, 0).</li>
  <li>Explain <b>Gause's principle</b>, resource partitioning, plant defences, parasitic adaptations and co-evolution with NCERT examples.</li>
</ul>
""",
"concepts": [
("What is a population?", """
<p><b>Ecology</b> studies the interactions among organisms and with their physical environment, at four levels: <b>organisms → populations → communities → biomes</b>.</p>
<p>A <b>population</b> is a group of individuals of the <b>same species</b> living in a well-defined geographical area, sharing or competing for similar resources, and potentially interbreeding. Examples: cormorants in a wetland, teak trees in a forest tract, lotus plants in a pond. A <b>community</b> is made of populations of <b>different species</b> interacting in the same area.</p>
<p>An individual copes with a changing environment, but <b>natural selection operates at the population level</b>.</p>
"""),
("Birth rate, death rate and sex ratio", """
<p>An individual is born and dies; a population has a birth <b>rate</b> and a death <b>rate</b>. These are <b>per capita</b> rates: the change in numbers <b>with respect to the members of the population</b>.</p>
<ul>
  <li><b>Birth rate.</b> A pond had 20 lotus plants last year and reproduction added 8 new plants. Birth rate = 8 ÷ 20 = <b>0.4 offspring per lotus per year</b>.</li>
  <li><b>Death rate.</b> In a laboratory population of 40 fruit flies, 4 died in a week. Death rate = 4 ÷ 40 = <b>0.1 individuals per fruit fly per week</b>.</li>
  <li><b>Sex ratio.</b> An individual is either male or female, but a population has a sex ratio — for example, 60 per cent females and 40 per cent males.</li>
</ul>
<p>Always divide by the number present at the <b>start</b> of the period, and always write the unit with the time.</p>
"""),
("Age distribution and age pyramids", """
<p>At any time a population contains individuals of different ages. Plotting the percentage of individuals in each age group gives an <b>age pyramid</b>. For humans, males and females are usually shown together. The age groups are <b>pre-reproductive, reproductive and post-reproductive</b>.</p>
<p>The <b>shape</b> tells us the growth status of the population:</p>
<table><tr><th>Population</th><th>Shape</th><th>What it means</th></tr>
<tr><td>Expanding (growing)</td><td>Triangular, broad base</td><td>Many young will soon reproduce</td></tr>
<tr><td>Stable</td><td>Bell-shaped</td><td>Young and reproductive groups nearly equal</td></tr>
<tr><td>Declining</td><td>Urn-shaped, narrow base</td><td>Fewer young than reproductive individuals</td></tr></table>
"""),
("Population size and how it is measured", """
<p>Population size can be very low (fewer than 10 <b>Siberian cranes</b> at Bharatpur) or run into millions (<i>Chlamydomonas</i> in a pond). The effect of a competitor, a predator or a pesticide is always judged by the change in population size. Size is technically called <b>population density</b>, written <b>N</b>, although it need not always be measured as a number.</p>
<ul>
  <li><b>Total number</b> is usually the best measure, but not always. If an area has 200 <i>Parthenium</i> (carrot grass) plants and one huge <b>banyan</b>, calling the banyan's density low understates its enormous role. <b>Per cent cover or biomass</b> is more meaningful here.</li>
  <li><b>Relative density</b> is often enough when counting is difficult or slow: the number of fish caught <b>per trap</b> is a good measure of the fish population of a lake.</li>
  <li><b>Indirect estimates</b> avoid having to see the animals. The <b>tiger census</b> is often based on <b>pug marks and faecal pellets</b>.</li>
</ul>
"""),
("Population growth: four processes change density", """
<p>Population size changes with food availability, predation pressure and weather, through four basic processes.</p>
<ul>
  <li><b>Natality (B)</b> — births added to the initial density in a given period. <b>(+)</b></li>
  <li><b>Immigration (I)</b> — individuals of the same species that came into the habitat from elsewhere. <b>(+)</b></li>
  <li><b>Mortality (D)</b> — deaths in the population in that period. <b>(−)</b></li>
  <li><b>Emigration (E)</b> — individuals that left the habitat. <b>(−)</b></li>
</ul>
<p>If N is the density at time t, then its density at time t + 1 is</p>
<p class="eq">Nₜ₊₁ = Nₜ + [(B + I) − (D + E)]</p>
<p>Density increases when (B + I) is <b>more</b> than (D + E). Normally births and deaths matter most, but when a <b>new habitat is being colonised</b>, immigration may contribute more to growth than births do.</p>
"""),
("Exponential growth: when resources are unlimited", """
<p>When food and space are <b>unlimited</b>, a species can fully realise its inborn potential to grow in number, and growth is exponential (geometric). If N is the population size, b the per capita birth rate and d the per capita death rate, then</p>
<p class="eq">dN/dt = (b − d) × N</p>
<p>Put <b>(b − d) = r</b>:</p>
<p class="eq">dN/dt = rN</p>
<p><b>r</b> is the <b>intrinsic rate of natural increase</b>, used to judge the effect of any biotic or abiotic factor on population growth. Its value is 0.015 for the Norway rat, 0.12 for the flour beetle and 0.0205 for the human population of India in 1981. Plotting N against time gives a <b>J-shaped curve</b>. The integral form is</p>
<p class="eq">Nₜ = N₀ eʳᵗ</p>
<p>where Nₜ = density after time t, N₀ = density at time zero, r = intrinsic rate of natural increase and e = base of natural logarithms (2.71828).</p>
<p>Any species growing exponentially can reach enormous densities in a short time. Darwin showed that even the slow-breeding <b>elephant</b> could do so if nothing checked it.</p>
"""),
("Logistic growth: when resources are limited", """
<p>No population in nature has unlimited resources for long. Individuals <b>compete for limited resources</b>, and the fittest survive and reproduce. A habitat can support only a <b>maximum possible number</b>, its <b>carrying capacity (K)</b> for that species, beyond which no further growth is possible.</p>
<p>A population growing with limited resources shows a <b>lag phase</b>, then phases of <b>acceleration</b> and <b>deceleration</b>, and finally an <b>asymptote</b>, when the density reaches K. The curve is <b>sigmoid (S-shaped)</b>, and this is <b>Verhulst–Pearl logistic growth</b>:</p>
<p class="eq">dN/dt = rN × (K − N)/K</p>
<p>where N = density at time t, r = intrinsic rate of natural increase and K = carrying capacity. The term (K − N)/K explains the curve:</p>
<ul>
  <li>N is very small → (K − N)/K is nearly 1 → growth is almost exponential.</li>
  <li>N = K/2 → dN/dt is at its maximum.</li>
  <li>N = K → (K − N)/K = 0 → dN/dt = 0, and the population stops growing.</li>
</ul>
<p>Resources are finite and become limiting sooner or later, so the <b>logistic model is more realistic</b>.</p>
<table><tr><th>Point</th><th>Exponential growth</th><th>Logistic growth</th></tr>
<tr><td>Resources</td><td>Unlimited</td><td>Limited</td></tr>
<tr><td>Curve</td><td>J-shaped</td><td>S-shaped (sigmoid)</td></tr>
<tr><td>Equation</td><td>dN/dt = rN</td><td>dN/dt = rN (K − N)/K</td></tr>
<tr><td>Carrying capacity</td><td>Not considered</td><td>Growth stops at K</td></tr></table>
"""),
("Life history variation", """
<p>Populations evolve to maximise their <b>reproductive fitness</b>, also called <b>Darwinian fitness</b> (a high r value) in their habitat.</p>
<ul>
  <li><b>How often?</b> Some breed only <b>once</b> in their lifetime (Pacific salmon, bamboo); others breed <b>many times</b> (most birds and mammals).</li>
  <li><b>How many?</b> Some produce a <b>large number of small offspring</b> (oysters, pelagic fishes); others a <b>small number of large offspring</b> (birds, mammals).</li>
</ul>
<p>These life history traits are thought to have evolved in relation to the constraints imposed by the <b>abiotic and biotic components</b> of the habitat.</p>
"""),
("Population interactions: the six types", """
<p>No natural habitat holds just one species. Even a plant, which makes its own food, needs soil microbes and often animal pollinators. Interactions between populations of <b>two different species</b> are <b>interspecific interactions</b>. Use + for a beneficial effect, − for a harmful effect and 0 for a neutral one.</p>
<table><tr><th>Species A</th><th>Species B</th><th>Interaction</th></tr>
<tr><td>+</td><td>+</td><td>Mutualism</td></tr>
<tr><td>−</td><td>−</td><td>Competition</td></tr>
<tr><td>+</td><td>−</td><td>Predation</td></tr>
<tr><td>+</td><td>−</td><td>Parasitism</td></tr>
<tr><td>+</td><td>0</td><td>Commensalism</td></tr>
<tr><td>−</td><td>0</td><td>Amensalism</td></tr></table>
<p>Predation, parasitism and commensalism share one feature: the interacting species <b>live closely together</b>.</p>
"""),
("Predation (+/−)", """
<p>A tiger eating a deer is a predator, but in the broad ecological sense so are a seed-eating sparrow and <b>herbivores</b> generally. Predators matter for four reasons:</p>
<ol>
  <li><b>Energy transfer.</b> They pass the energy fixed by plants to higher trophic levels.</li>
  <li><b>Keeping prey under control.</b> Without predators, prey could reach very high densities and destabilise the ecosystem. Exotic species become <b>invasive</b> where their natural predators are absent. The <b>prickly pear cactus</b>, brought to Australia in the early 1920s, spread over millions of hectares until a <b>cactus-feeding moth</b> from its natural habitat was introduced. This is the basis of <b>biological control</b> of pests.</li>
  <li><b>Maintaining species diversity.</b> Predators reduce the intensity of competition among competing prey. When the starfish <b><i>Pisaster</i></b> was removed from an enclosed rocky intertidal area of the American Pacific coast, <b>more than 10 species of invertebrates</b> became extinct within a year because of interspecific competition.</li>
  <li><b>Being prudent.</b> If a predator over-exploits its prey, the prey may become extinct and the predator will then starve.</li>
</ol>
<p><b>Prey defences.</b> Some insects and frogs are <b>cryptically coloured (camouflaged)</b> to avoid detection. Some are poisonous. The <b>monarch butterfly</b> is highly distasteful to birds because of a chemical it acquires as a <b>caterpillar</b> by feeding on a poisonous weed.</p>
<p><b>Plant defences.</b> Plants cannot run away, and nearly <b>25 per cent of all insects are phytophagous</b> (feed on plants).</p>
<ul>
  <li><b>Morphological:</b> <b>thorns</b>, as in <i>Acacia</i> and cactus, are the commonest.</li>
  <li><b>Chemical:</b> substances that make the herbivore sick, inhibit its feeding, digestion or reproduction, or even kill it. <b><i>Calotropis</i></b> produces poisonous <b>cardiac glycosides</b>, so cattle and goats never browse on it. Nicotine, caffeine, quinine, strychnine and opium are also plant defences against grazers.</li>
</ul>
"""),
("Competition (−/−)", """
<p>Darwin saw interspecific competition as a potent force in evolution. It is <b>not limited to closely related species</b>: in some shallow South American lakes, visiting <b>flamingoes</b> and resident <b>fishes</b> compete for the same zooplankton. In <b>interference competition</b>, one species feeds less efficiently in the inhibitory presence of the other, even when food and space are abundant.</p>
<p>Competition is best defined as a process in which the <b>fitness of one species (measured by its r) is significantly lower in the presence of another species</b>.</p>
<ul>
  <li>The <b>Abingdon tortoise</b> of the Galapagos Islands became extinct within a decade after <b>goats</b> were introduced, apparently because goats browsed more efficiently.</li>
  <li><b>Competitive release:</b> a species restricted to a small area by a superior competitor expands its range dramatically when that competitor is removed.</li>
  <li><b>Connell's field experiments</b> on the rocky coasts of Scotland: the larger, superior barnacle <b><i>Balanus</i></b> dominates the intertidal area and excludes the smaller barnacle <b><i>Chathamalus</i></b>.</li>
</ul>
<p><b>Gause's competitive exclusion principle:</b> two <b>closely related</b> species competing for the <b>same resources cannot co-exist indefinitely</b>, and the competitively inferior one is eventually eliminated. This holds only when resources are <b>limiting</b>.</p>
<p><b>Resource partitioning</b> allows competitors to co-exist: they feed at different times or forage in different patterns. <b>MacArthur</b> showed that <b>five closely related species of warblers</b> living on the same tree co-existed because their foraging behaviour differed.</p>
"""),
("Parasitism (+/−)", """
<p>A parasite gets lodging and food from its host. Many parasites are <b>host-specific</b>, and host and parasite <b>co-evolve</b>: if the host evolves a way to reject the parasite, the parasite must evolve a way to counter it. Adaptations of parasites include:</p>
<ul>
  <li>loss of unnecessary sense organs</li>
  <li>adhesive organs or suckers to cling to the host</li>
  <li>loss of the digestive system</li>
  <li>high reproductive capacity</li>
</ul>
<p>Life cycles are often complex, with one or two <b>intermediate hosts or vectors</b>. The <b>human liver fluke</b> needs two intermediate hosts, <b>a snail and a fish</b>; the <b>malarial parasite</b> needs a mosquito vector.</p>
<p>Most parasites reduce the host's survival, growth and reproduction, lower its population density and make it more vulnerable to predation.</p>
<ul>
  <li><b>Ectoparasites</b> feed on the external surface of the host: lice on humans, ticks on dogs, copepods on many marine fish. <b><i>Cuscuta</i></b>, commonly found on hedge plants, has lost its chlorophyll and leaves and draws its nutrition from the host plant.</li>
  <li><b>Endoparasites</b> live inside the host's body (liver, kidney, lungs, red blood cells). Their life cycles are more complex and their structure simpler, but their reproductive potential is high.</li>
  <li><b>Brood parasitism:</b> a parasitic bird lays its eggs in its host's nest and lets the host incubate them. Its eggs have evolved to resemble the host's in size and colour, so the host is less likely to eject them. Example: the <b>cuckoo (koel)</b> and the <b>crow</b>.</li>
</ul>
"""),
("Commensalism (+/0)", """
<p>One species benefits and the other is neither harmed nor benefited.</p>
<ul>
  <li>An <b>orchid</b> growing as an <b>epiphyte</b> on a mango branch gets support; the mango tree is unaffected.</li>
  <li><b>Barnacles</b> growing on the back of a <b>whale</b>.</li>
  <li>The <b>cattle egret</b> forages close to grazing <b>cattle</b>. Moving cattle flush out insects that the egret would otherwise find hard to catch.</li>
  <li>The <b>clown fish</b> lives among the stinging tentacles of a <b>sea anemone</b>. It is protected from predators; the anemone does not appear to benefit.</li>
</ul>
"""),
("Mutualism (+/+)", """
<p>Both interacting species benefit.</p>
<ul>
  <li><b>Lichens</b> — an intimate association between a <b>fungus</b> and photosynthesising <b>algae or cyanobacteria</b>.</li>
  <li><b>Mycorrhizae</b> — <b>fungi</b> with the <b>roots of higher plants</b>. The fungus helps the plant absorb soil nutrients; the plant gives the fungus carbohydrates.</li>
  <li><b>Plants and animals</b> — plants need animals for pollination and seed dispersal, and pay them with pollen, nectar and nutritious fruits. Because “cheaters” may steal nectar without pollinating, these mutualisms often involve <b>co-evolution</b>.</li>
</ul>
<p><b>Fig and wasp.</b> In many fig species there is a tight <b>one-to-one relationship</b>: a fig species can be pollinated only by its partner wasp species and no other. The female wasp uses the fruit as an <b>egg-laying (oviposition) site</b>, and its developing seeds nourish her larvae. While searching for egg-laying sites she pollinates the fig inflorescence.</p>
<p><b><i>Ophrys</i> and bee.</b> The Mediterranean orchid <i>Ophrys</i> uses <b>sexual deceit</b>. One petal of its flower closely resembles the <b>female bee</b> in size, colour and markings. The male bee is attracted to it, <b>pseudocopulates</b> with the flower and is dusted with pollen. It pollinates the next flower it visits in the same way. If the female bee's colour pattern changes, pollination fails more often unless the orchid <b>co-evolves</b> to keep the resemblance.</p>
"""),
],
"diagrams": [
("density-processes", "The four processes that change population density: natality and immigration increase it (+); mortality and emigration decrease it (−).", """
<svg viewBox="0 0 640 330" role="img" aria-labelledby="t-den" xmlns="http://www.w3.org/2000/svg">
<title id="t-den">Natality, immigration, mortality and emigration acting on population density</title>
<defs><marker id="dg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#237d69"/></marker><marker id="dr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#b42318"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="15" fill="#1f2937" text-anchor="middle">
<rect x="230" y="125" width="180" height="76" rx="12" fill="#fff7e0" stroke="#c9a227" stroke-width="2.4"/>
<text x="320" y="158" font-weight="700">Population density</text><text x="320" y="180">(N)</text>
<rect x="235" y="14" width="170" height="54" rx="10" fill="#e6f4ef" stroke="#237d69" stroke-width="2"/><text x="320" y="37" font-weight="700">Natality (B)</text><text x="320" y="56" font-size="13">births</text>
<rect x="14" y="136" width="150" height="54" rx="10" fill="#e6f4ef" stroke="#237d69" stroke-width="2"/><text x="89" y="159" font-weight="700">Immigration (I)</text><text x="89" y="178" font-size="13">individuals coming in</text>
<rect x="476" y="136" width="150" height="54" rx="10" fill="#fdecea" stroke="#b42318" stroke-width="2"/><text x="551" y="159" font-weight="700">Emigration (E)</text><text x="551" y="178" font-size="13">individuals leaving</text>
<rect x="235" y="258" width="170" height="54" rx="10" fill="#fdecea" stroke="#b42318" stroke-width="2"/><text x="320" y="281" font-weight="700">Mortality (D)</text><text x="320" y="300" font-size="13">deaths</text>
<g stroke-width="3" fill="none"><path d="M320 70 L320 121" stroke="#237d69" marker-end="url(#dg)"/><path d="M166 163 L226 163" stroke="#237d69" marker-end="url(#dg)"/><path d="M412 163 L472 163" stroke="#b42318" marker-end="url(#dr)"/><path d="M320 203 L320 254" stroke="#b42318" marker-end="url(#dr)"/></g>
<g font-size="22" font-weight="800"><text x="342" y="103" fill="#237d69">+</text><text x="196" y="150" fill="#237d69">+</text><text x="442" y="150" fill="#b42318">−</text><text x="342" y="236" fill="#b42318">−</text></g>
</g>
</svg>
"""),
("age-pyramids", "Age pyramids for human populations: expanding (triangular), stable (bell-shaped) and declining (urn-shaped).", """
<svg viewBox="0 0 660 344" role="img" aria-labelledby="t-pyr" xmlns="http://www.w3.org/2000/svg">
<title id="t-pyr">Age pyramids of expanding, stable and declining human populations</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="15" fill="#1f2937">
<rect x="27" y="226" width="176" height="20" fill="#7cc4b1" stroke="#3a4a63" stroke-width="1"/>
<rect x="37" y="205" width="156" height="20" fill="#7cc4b1" stroke="#3a4a63" stroke-width="1"/>
<rect x="47" y="184" width="136" height="20" fill="#7cc4b1" stroke="#3a4a63" stroke-width="1"/>
<rect x="58" y="163" width="114" height="20" fill="#f2c14e" stroke="#3a4a63" stroke-width="1"/>
<rect x="68" y="142" width="94" height="20" fill="#f2c14e" stroke="#3a4a63" stroke-width="1"/>
<rect x="78" y="121" width="74" height="20" fill="#f2c14e" stroke="#3a4a63" stroke-width="1"/>
<rect x="89" y="100" width="52" height="20" fill="#c79bd8" stroke="#3a4a63" stroke-width="1"/>
<rect x="99" y="79" width="32" height="20" fill="#c79bd8" stroke="#3a4a63" stroke-width="1"/>
<rect x="108" y="58" width="14" height="20" fill="#c79bd8" stroke="#3a4a63" stroke-width="1"/>
<line x1="115" y1="52" x2="115" y2="246" stroke="#3a4a63" stroke-width="1.6"/>
<text x="81" y="40" text-anchor="middle" font-size="13">Male</text>
<text x="151" y="40" text-anchor="middle" font-size="13">Female</text>
<text x="115" y="274" text-anchor="middle" font-weight="700">Expanding</text>
<text x="115" y="293" text-anchor="middle" font-size="13" fill="#4b5563">(triangular)</text>
<rect x="264" y="226" width="132" height="20" fill="#7cc4b1" stroke="#3a4a63" stroke-width="1"/>
<rect x="264" y="205" width="132" height="20" fill="#7cc4b1" stroke="#3a4a63" stroke-width="1"/>
<rect x="265" y="184" width="130" height="20" fill="#7cc4b1" stroke="#3a4a63" stroke-width="1"/>
<rect x="266" y="163" width="128" height="20" fill="#f2c14e" stroke="#3a4a63" stroke-width="1"/>
<rect x="268" y="142" width="124" height="20" fill="#f2c14e" stroke="#3a4a63" stroke-width="1"/>
<rect x="272" y="121" width="116" height="20" fill="#f2c14e" stroke="#3a4a63" stroke-width="1"/>
<rect x="284" y="100" width="92" height="20" fill="#c79bd8" stroke="#3a4a63" stroke-width="1"/>
<rect x="298" y="79" width="64" height="20" fill="#c79bd8" stroke="#3a4a63" stroke-width="1"/>
<rect x="315" y="58" width="30" height="20" fill="#c79bd8" stroke="#3a4a63" stroke-width="1"/>
<line x1="330" y1="52" x2="330" y2="246" stroke="#3a4a63" stroke-width="1.6"/>
<text x="296" y="40" text-anchor="middle" font-size="13">Male</text>
<text x="366" y="40" text-anchor="middle" font-size="13">Female</text>
<text x="330" y="274" text-anchor="middle" font-weight="700">Stable</text>
<text x="330" y="293" text-anchor="middle" font-size="13" fill="#4b5563">(bell-shaped)</text>
<rect x="507" y="226" width="76" height="20" fill="#7cc4b1" stroke="#3a4a63" stroke-width="1"/>
<rect x="501" y="205" width="88" height="20" fill="#7cc4b1" stroke="#3a4a63" stroke-width="1"/>
<rect x="495" y="184" width="100" height="20" fill="#7cc4b1" stroke="#3a4a63" stroke-width="1"/>
<rect x="487" y="163" width="116" height="20" fill="#f2c14e" stroke="#3a4a63" stroke-width="1"/>
<rect x="483" y="142" width="124" height="20" fill="#f2c14e" stroke="#3a4a63" stroke-width="1"/>
<rect x="484" y="121" width="122" height="20" fill="#f2c14e" stroke="#3a4a63" stroke-width="1"/>
<rect x="493" y="100" width="104" height="20" fill="#c79bd8" stroke="#3a4a63" stroke-width="1"/>
<rect x="507" y="79" width="76" height="20" fill="#c79bd8" stroke="#3a4a63" stroke-width="1"/>
<rect x="527" y="58" width="36" height="20" fill="#c79bd8" stroke="#3a4a63" stroke-width="1"/>
<line x1="545" y1="52" x2="545" y2="246" stroke="#3a4a63" stroke-width="1.6"/>
<text x="511" y="40" text-anchor="middle" font-size="13">Male</text>
<text x="581" y="40" text-anchor="middle" font-size="13">Female</text>
<text x="545" y="274" text-anchor="middle" font-weight="700">Declining</text>
<text x="545" y="293" text-anchor="middle" font-size="13" fill="#4b5563">(urn-shaped)</text>
<rect x="40" y="316" width="18" height="14" fill="#c79bd8" stroke="#3a4a63"/><text x="66" y="328">Post-reproductive</text>
<rect x="250" y="316" width="18" height="14" fill="#f2c14e" stroke="#3a4a63"/><text x="276" y="328">Reproductive</text>
<rect x="430" y="316" width="18" height="14" fill="#7cc4b1" stroke="#3a4a63"/><text x="456" y="328">Pre-reproductive</text>
</g>
</svg>
"""),
("growth-curves", "Population growth curves: (a) exponential, J-shaped, when resources are not limiting; (b) logistic, S-shaped, when resources are limiting. K is the carrying capacity.", """
<svg viewBox="0 0 620 380" role="img" aria-labelledby="t-js" xmlns="http://www.w3.org/2000/svg">
<title id="t-js">J-shaped exponential and S-shaped logistic population growth curves</title>
<defs><marker id="gj" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#3a4a63"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="15" fill="#1f2937">
<path d="M90 24 L90 330 L600 330" fill="none" stroke="#3a4a63" stroke-width="2.2"/><path d="M90 36 L90 24" stroke="#3a4a63" stroke-width="2.2" marker-end="url(#gj)"/><path d="M588 330 L600 330" stroke="#3a4a63" stroke-width="2.2" marker-end="url(#gj)"/>
<line x1="90" y1="120.0" x2="585" y2="120.0" stroke="#b42318" stroke-width="1.8" stroke-dasharray="7 5"/>
<path d="M90.0,323.7 L93.3,323.3 L96.6,322.8 L100.0,322.4 L103.3,321.9 L106.6,321.4 L109.9,320.8 L113.3,320.2 L116.6,319.5 L119.9,318.9 L123.2,318.1 L126.6,317.4 L129.9,316.5 L133.2,315.7 L136.5,314.7 L139.9,313.7 L143.2,312.6 L146.5,311.5 L149.8,310.3 L153.2,309.0 L156.5,307.6 L159.8,306.2 L163.1,304.6 L166.5,303.0 L169.8,301.2 L173.1,299.3 L176.4,297.3 L179.8,295.2 L183.1,292.9 L186.4,290.5 L189.7,287.9 L193.1,285.1 L196.4,282.2 L199.7,279.1 L203.0,275.8 L206.4,272.2 L209.7,268.4 L213.0,264.4 L216.3,260.1 L219.6,255.6 L223.0,250.7 L226.3,245.5 L229.6,240.0 L232.9,234.1 L236.3,227.8 L239.6,221.2 L242.9,214.0 L246.2,206.5 L249.6,198.4 L252.9,189.8 L256.2,180.6 L259.5,170.8 L262.9,160.4 L266.2,149.4 L269.5,137.5 L272.8,125.0 L276.2,111.6 L279.5,97.3 L282.8,82.1 L286.1,65.9 L289.5,48.6" fill="none" stroke="#1d4ed8" stroke-width="3.2" stroke-linejoin="round"/>
<path d="M90.0,323.7 L95.3,323.1 L100.6,322.3 L106.0,321.6 L111.3,320.7 L116.6,319.7 L121.9,318.7 L127.2,317.6 L132.6,316.3 L137.9,315.0 L143.2,313.5 L148.5,311.9 L153.8,310.2 L159.2,308.3 L164.5,306.2 L169.8,304.0 L175.1,301.6 L180.4,299.0 L185.8,296.2 L191.1,293.3 L196.4,290.1 L201.7,286.7 L207.0,283.1 L212.4,279.3 L217.7,275.3 L223.0,271.1 L228.3,266.7 L233.6,262.2 L239.0,257.4 L244.3,252.6 L249.6,247.5 L254.9,242.4 L260.2,237.2 L265.6,231.9 L270.9,226.6 L276.2,221.3 L281.5,216.0 L286.8,210.7 L292.2,205.6 L297.5,200.5 L302.8,195.5 L308.1,190.7 L313.4,186.0 L318.8,181.5 L324.1,177.2 L329.4,173.1 L334.7,169.2 L340.0,165.5 L345.4,161.9 L350.7,158.6 L356.0,155.6 L361.3,152.7 L366.6,150.0 L372.0,147.5 L377.3,145.1 L382.6,143.0 L387.9,141.0 L393.2,139.1 L398.6,137.4 L403.9,135.9 L409.2,134.5 L414.5,133.2 L419.8,132.0 L425.2,130.9 L430.5,129.9 L435.8,129.0 L441.1,128.1 L446.4,127.4 L451.8,126.7 L457.1,126.1 L462.4,125.5 L467.7,125.0 L473.0,124.5 L478.4,124.1 L483.7,123.7 L489.0,123.3 L494.3,123.0 L499.6,122.7 L505.0,122.5 L510.3,122.2 L515.6,122.0 L520.9,121.8 L526.2,121.7 L531.6,121.5 L536.9,121.4 L542.2,121.2 L547.5,121.1 L552.8,121.0 L558.2,120.9 L563.5,120.8 L568.8,120.7" fill="none" stroke="#237d69" stroke-width="3.2" stroke-linejoin="round"/>
<text x="72" y="125.0" text-anchor="middle" font-weight="700" fill="#b42318">K</text>
<text x="420" y="110.0" fill="#b42318">Carrying capacity (K)</text>
<text x="275.45944434234707" y="52" text-anchor="end" font-weight="700" fill="#1d4ed8">(a) Exponential</text>
<text x="271.45944434234707" y="71" text-anchor="end" fill="#1d4ed8">dN/dt = rN</text>
<text x="400" y="196" font-weight="700" fill="#237d69">(b) Logistic</text>
<text x="400" y="216" fill="#237d69">dN/dt = rN (K − N)/K</text>
<text x="340" y="364" text-anchor="middle">Time (t)</text>
<text x="34" y="190" text-anchor="middle" transform="rotate(-90 34 190)">Population density (N)</text>
</g>
</svg>
"""),
("logistic-phases", "The logistic (sigmoid) curve with its phases: lag, acceleration, deceleration and asymptote. Growth is fastest at N = K/2 and zero at N = K.", """
<svg viewBox="0 0 630 380" role="img" aria-labelledby="t-ph" xmlns="http://www.w3.org/2000/svg">
<title id="t-ph">Logistic growth curve with lag, acceleration, deceleration and asymptote</title>
<defs><marker id="gp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#3a4a63"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="15" fill="#1f2937">
<rect x="90.0" y="60" width="85.0" height="270" fill="#f1f5f9"/>
<rect x="175.0" y="60" width="119.1" height="270" fill="#e6f4ef"/>
<rect x="294.1" y="60" width="155.0" height="270" fill="#fff7e0"/>
<rect x="449.2" y="60" width="144.8" height="270" fill="#fdecea"/>
<line x1="175.0" y1="60" x2="175.0" y2="330" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="294.1" y1="60" x2="294.1" y2="330" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 4"/>
<line x1="449.2" y1="60" x2="449.2" y2="330" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="4 4"/>
<text x="132.5" y="80" text-anchor="middle" font-weight="700">Lag</text>
<text x="132.5" y="98" text-anchor="middle" font-weight="700">phase</text>
<text x="234.6" y="80" text-anchor="middle" font-weight="700">Accele-</text>
<text x="234.6" y="98" text-anchor="middle" font-weight="700">ration</text>
<text x="371.6" y="80" text-anchor="middle" font-weight="700">Decele-</text>
<text x="371.6" y="98" text-anchor="middle" font-weight="700">ration</text>
<text x="521.6" y="80" text-anchor="middle" font-weight="700">Asymptote</text>
<text x="521.6" y="98" text-anchor="middle" font-weight="700">(N = K)</text>
<line x1="90" y1="120.0" x2="594" y2="120.0" stroke="#b42318" stroke-width="1.8" stroke-dasharray="7 5"/>
<path d="M90.0,326.9 L95.0,326.5 L100.1,326.1 L105.1,325.7 L110.2,325.3 L115.2,324.8 L120.2,324.2 L125.3,323.6 L130.3,322.9 L135.4,322.2 L140.4,321.4 L145.4,320.5 L150.5,319.5 L155.5,318.4 L160.6,317.2 L165.6,315.9 L170.6,314.5 L175.7,313.0 L180.7,311.3 L185.8,309.5 L190.8,307.5 L195.8,305.3 L200.9,303.0 L205.9,300.4 L211.0,297.7 L216.0,294.8 L221.0,291.6 L226.1,288.3 L231.1,284.7 L236.2,281.0 L241.2,277.0 L246.2,272.8 L251.3,268.4 L256.3,263.8 L261.4,259.0 L266.4,254.1 L271.4,249.0 L276.5,243.8 L281.5,238.5 L286.6,233.1 L291.6,227.7 L296.6,222.3 L301.7,216.9 L306.7,211.5 L311.8,206.2 L316.8,201.0 L321.8,196.0 L326.9,191.0 L331.9,186.2 L337.0,181.7 L342.0,177.2 L347.0,173.0 L352.1,169.1 L357.1,165.3 L362.2,161.7 L367.2,158.4 L372.2,155.2 L377.3,152.3 L382.3,149.6 L387.4,147.1 L392.4,144.7 L397.4,142.5 L402.5,140.6 L407.5,138.7 L412.6,137.0 L417.6,135.5 L422.6,134.1 L427.7,132.8 L432.7,131.6 L437.8,130.5 L442.8,129.5 L447.8,128.6 L452.9,127.8 L457.9,127.1 L463.0,126.4 L468.0,125.8 L473.0,125.2 L478.1,124.7 L483.1,124.3 L488.2,123.9 L493.2,123.5 L498.2,123.2 L503.3,122.8 L508.3,122.6 L513.4,122.3 L518.4,122.1 L523.4,121.9 L528.5,121.7 L533.5,121.5 L538.6,121.4 L543.6,121.3 L548.6,121.1 L553.7,121.0 L558.7,120.9 L563.8,120.8 L568.8,120.8 L573.8,120.7 L578.9,120.6 L583.9,120.6 L589.0,120.5 L594.0,120.4" fill="none" stroke="#237d69" stroke-width="3.2" stroke-linejoin="round"/>
<line x1="90" y1="225.0" x2="294.1" y2="225.0" stroke="#1d4ed8" stroke-width="1.2" stroke-dasharray="4 4"/>
<circle cx="294.1" cy="225.0" r="5.5" fill="#1d4ed8"/>
<line x1="298.1" y1="230.0" x2="332" y2="262" stroke="#6b7280" stroke-width="1.5"/>
<text x="318" y="280" fill="#1d4ed8">fastest growth</text>
<text x="318" y="299" fill="#1d4ed8">at N = K/2</text>
<path d="M90 40 L90 330 L612 330" fill="none" stroke="#3a4a63" stroke-width="2.2"/><path d="M90 52 L90 40" stroke="#3a4a63" stroke-width="2.2" marker-end="url(#gp)"/><path d="M600 330 L612 330" stroke="#3a4a63" stroke-width="2.2" marker-end="url(#gp)"/>
<text x="72" y="125.0" text-anchor="middle" font-weight="700" fill="#b42318">K</text>
<text x="68" y="230.0" text-anchor="middle" fill="#1d4ed8">K/2</text>
<text x="345" y="364" text-anchor="middle">Time (t)</text>
<text x="28" y="190" text-anchor="middle" transform="rotate(-90 28 190)">Population density (N)</text>
</g>
</svg>
"""),
("interaction-key", "Key to population interactions: decide who gains (+), who loses (−) and who is unaffected (0), then name the interaction.", """
<svg viewBox="0 0 680 358" role="img" aria-labelledby="t-key" xmlns="http://www.w3.org/2000/svg">
<title id="t-key">Chart sorting the six population interactions by their effect on each species</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="15" fill="#1f2937">
<rect x="160" y="12" width="360" height="40" rx="10" fill="#1a3a6b"/>
<text x="340" y="38" text-anchor="middle" font-weight="700" fill="#fff">Two different species interact</text>
<path d="M340 52 L340 74 M118 92 L118 74 L562 74 L562 92 M340 74 L340 92" fill="none" stroke="#6b7280" stroke-width="2"/>
<rect x="14" y="92" width="208" height="38" rx="9" fill="#237d69"/><text x="118" y="116" text-anchor="middle" font-weight="700" font-size="14" fill="#fff">No one is harmed</text>
<line x1="118" y1="130" x2="118" y2="150" stroke="#6b7280" stroke-width="2"/>
<rect x="26" y="150" width="184" height="90" rx="10" fill="#e6f4ef" stroke="#237d69" stroke-width="2"/><text x="118" y="175" text-anchor="middle" font-weight="700">Mutualism</text><text x="118" y="201" text-anchor="middle" font-size="20" font-weight="800" fill="#237d69">+ / +</text><text x="118" y="226" text-anchor="middle" font-size="13.5">lichen, fig–wasp</text>
<line x1="118" y1="240" x2="118" y2="254" stroke="#6b7280" stroke-width="2"/>
<rect x="26" y="254" width="184" height="90" rx="10" fill="#e6f4ef" stroke="#237d69" stroke-width="2"/><text x="118" y="279" text-anchor="middle" font-weight="700">Commensalism</text><text x="118" y="305" text-anchor="middle" font-size="20" font-weight="800" fill="#237d69">+ / 0</text><text x="118" y="330" text-anchor="middle" font-size="13.5">orchid on mango</text>
<rect x="236" y="92" width="208" height="38" rx="9" fill="#b7791f"/><text x="340" y="116" text-anchor="middle" font-weight="700" font-size="14" fill="#fff">One gains, one is harmed</text>
<line x1="340" y1="130" x2="340" y2="150" stroke="#6b7280" stroke-width="2"/>
<rect x="248" y="150" width="184" height="90" rx="10" fill="#fff7e0" stroke="#b7791f" stroke-width="2"/><text x="340" y="175" text-anchor="middle" font-weight="700">Predation</text><text x="340" y="201" text-anchor="middle" font-size="20" font-weight="800" fill="#b7791f">+ / −</text><text x="340" y="226" text-anchor="middle" font-size="13.5">tiger and deer</text>
<line x1="340" y1="240" x2="340" y2="254" stroke="#6b7280" stroke-width="2"/>
<rect x="248" y="254" width="184" height="90" rx="10" fill="#fff7e0" stroke="#b7791f" stroke-width="2"/><text x="340" y="279" text-anchor="middle" font-weight="700">Parasitism</text><text x="340" y="305" text-anchor="middle" font-size="20" font-weight="800" fill="#b7791f">+ / −</text><text x="340" y="330" text-anchor="middle" font-size="13.5">Cuscuta on hedge</text>
<rect x="458" y="92" width="208" height="38" rx="9" fill="#b42318"/><text x="562" y="116" text-anchor="middle" font-weight="700" font-size="14" fill="#fff">No one gains</text>
<line x1="562" y1="130" x2="562" y2="150" stroke="#6b7280" stroke-width="2"/>
<rect x="470" y="150" width="184" height="90" rx="10" fill="#fdecea" stroke="#b42318" stroke-width="2"/><text x="562" y="175" text-anchor="middle" font-weight="700">Competition</text><text x="562" y="201" text-anchor="middle" font-size="20" font-weight="800" fill="#b42318">− / −</text><text x="562" y="226" text-anchor="middle" font-size="13.5">flamingo and fish</text>
<line x1="562" y1="240" x2="562" y2="254" stroke="#6b7280" stroke-width="2"/>
<rect x="470" y="254" width="184" height="90" rx="10" fill="#fdecea" stroke="#b42318" stroke-width="2"/><text x="562" y="279" text-anchor="middle" font-weight="700">Amensalism</text><text x="562" y="305" text-anchor="middle" font-size="20" font-weight="800" fill="#b42318">− / 0</text><text x="562" y="330" text-anchor="middle" font-size="13.5">one is unaffected</text>
</g>
</svg>
"""),
],
"formulas": [
("Birth rate (per capita)", "births in the period ÷ initial number", "8 ÷ 20 = 0.4 per lotus per year"),
("Death rate (per capita)", "deaths in the period ÷ initial number", "4 ÷ 40 = 0.1 per fruit fly per week"),
("Change in density", "Nₜ₊₁ = Nₜ + [(B + I) − (D + E)]", "500 + [(80 + 20) − (50 + 30)] = 520"),
("Intrinsic rate of increase", "r = b − d", "Norway rat 0.015; flour beetle 0.12"),
("Exponential growth", "dN/dt = rN", "J-shaped curve"),
("Exponential, integral form", "Nₜ = N₀ eʳᵗ", "doubling time t = 0.693 ÷ r"),
("Logistic growth (Verhulst–Pearl)", "dN/dt = rN (K − N)/K", "S-shaped (sigmoid) curve"),
("Carrying capacity (K)", "maximum number a habitat can support", "at N = K, dN/dt = 0"),
("Mutualism (+/+)", "both species benefit", "lichen; mycorrhiza; fig and wasp"),
("Commensalism (+/0)", "one benefits, other unaffected", "orchid on mango; egret and cattle"),
("Predation, parasitism (+/−)", "one benefits, other is harmed", "tiger and deer; Cuscuta, hedge"),
("Competition (−/−)", "both species are harmed", "flamingoes and lake fishes"),
("Amensalism (−/0)", "one is harmed, other unaffected", "see Fig. 5"),
("Gause's principle", "same limiting resource: no co-existence", "inferior species eliminated"),
],
"worked": [
("List any four attributes that a population has but an individual does not. (2 marks)", """
<p class="ans">(i) <b>Birth rate</b> (natality) (ii) <b>Death rate</b> (mortality) (iii) <b>Sex ratio</b> (iv) <b>Age distribution</b> (age pyramid). Population density and growth are also correct. An individual only has a birth, a death, a sex and an age.</p>
"""),
("A population growing exponentially doubles in size in 3 years. Calculate its intrinsic rate of increase (r). (2 marks)", """
<ol>
<li>Nₜ = N₀ eʳᵗ, with Nₜ = 2N₀ and t = 3 years.</li>
<li>2N₀ = N₀ e³ʳ, so e³ʳ = 2.</li>
<li>Take natural logarithms: 3r = ln 2 = 0.693.</li>
<li>r = 0.693 ÷ 3 = 0.231.</li>
</ol>
<p class="ans"><b>r = 0.231 per year</b></p>
"""),
("A lake has 500 fish of one species. In one year 80 are born, 50 die, 20 arrive from a connected stream and 30 leave. Find (a) the density after one year, (b) the per capita birth and death rates. (3 marks)", """
<ol>
<li>Nₜ₊₁ = Nₜ + [(B + I) − (D + E)] = 500 + [(80 + 20) − (50 + 30)]</li>
<li>= 500 + (100 − 80) = 520.</li>
<li>Birth rate = 80 ÷ 500 = 0.16; death rate = 50 ÷ 500 = 0.10.</li>
</ol>
<p class="ans">(a) <b>520 fish</b>; the population has grown because (B + I) is more than (D + E). (b) <b>0.16 births and 0.10 deaths per fish per year</b>.</p>
"""),
("With the help of a labelled graph, describe the logistic population growth curve. Write its equation and say why it is considered more realistic than the exponential curve. (5 marks)", """
<ol>
<li><b>Graph:</b> draw the S-shaped curve of Fig. 4 — N on the y-axis, time (t) on the x-axis, a dashed line at K — and label the phases.</li>
<li><b>Lag phase:</b> little increase at first. <b>Acceleration:</b> the population then grows rapidly, as resources are still plentiful. <b>Deceleration:</b> growth slows as individuals compete for limited resources.</li>
<li><b>Asymptote:</b> density reaches the <b>carrying capacity (K)</b>, the maximum number the habitat can support, and growth stops.</li>
<li><b>Equation</b> (Verhulst–Pearl): dN/dt = rN (K − N)/K, where N = population density at time t, r = intrinsic rate of natural increase, K = carrying capacity.</li>
<li><b>More realistic</b> because resources for most populations are finite and become limiting sooner or later; exponential growth assumes unlimited resources.</li>
</ol>
<p class="ans">Marks: labelled graph 1 · phases 1 · carrying capacity 1 · equation with symbols 1 · reason 1.</p>
"""),
("A population grows logistically with r = 0.1 per week and K = 500. Find dN/dt when N is 50, 250 and 500. What do the answers show? (3 marks)", """
<ol>
<li>Use dN/dt = rN (K − N)/K.</li>
<li>N = 50: 0.1 × 50 × (450/500) = <b>4.5 individuals per week</b>.</li>
<li>N = 250: 0.1 × 250 × (250/500) = <b>12.5 individuals per week</b>.</li>
<li>N = 500: 0.1 × 500 × (0/500) = <b>0</b>.</li>
</ol>
<p class="ans">Growth is slow when the population is small, fastest at half the carrying capacity (K/2 = 250), and zero at the carrying capacity.</p>
"""),
("Name the interaction in each pair and give a reason: (a) orchid on a mango branch (b) Cuscuta on a hedge plant (c) koel laying eggs in a crow's nest (d) fig and its wasp. (4 marks)", """
<ul>
<li><b>(a) Commensalism (+/0):</b> the orchid, an epiphyte, gets support; the mango tree neither benefits nor is harmed.</li>
<li><b>(b) Parasitism (+/−):</b> <i>Cuscuta</i> has no chlorophyll or leaves and draws nutrition from the host plant.</li>
<li><b>(c) Brood parasitism (+/−):</b> the crow incubates the koel's eggs, which resemble its own in size and colour.</li>
<li><b>(d) Mutualism (+/+):</b> the wasp pollinates the fig; the fig gives it an egg-laying site and seeds to nourish its larvae.</li>
</ul>
"""),
("State Gause's competitive exclusion principle. When does it apply? Explain, with an example, how competing species can still co-exist. (3 marks)", """
<ol>
<li><b>Principle:</b> two closely related species competing for the same resources cannot co-exist indefinitely; the competitively inferior one is eventually eliminated.</li>
<li><b>Condition:</b> it holds when the resources are limiting, not otherwise.</li>
<li><b>Co-existence by resource partitioning:</b> species avoid competition by choosing different feeding times or foraging patterns. MacArthur found five closely related species of warblers living on the same tree because their foraging behaviour differed.</li>
</ol>
"""),
("“Predators play a useful role in nature.” Justify with three points and examples. Describe two ways in which plants defend themselves against herbivores. (5 marks)", """
<ol>
<li><b>They transfer energy</b> from plants to higher trophic levels — for example, a deer eats grass and a tiger eats the deer.</li>
<li><b>They keep prey populations under control.</b> Prickly pear cactus spread over millions of hectares in Australia until a cactus-feeding moth from its natural habitat was introduced.</li>
<li><b>They maintain species diversity</b> by reducing competition among prey. When the starfish <i>Pisaster</i> was removed from an enclosed intertidal area, more than 10 species of invertebrates became extinct within a year.</li>
<li><b>Morphological defence in plants:</b> thorns, as in <i>Acacia</i> and cactus.</li>
<li><b>Chemical defence in plants:</b> <i>Calotropis</i> produces poisonous cardiac glycosides, so cattle and goats do not browse on it. Nicotine, caffeine and quinine are other examples.</li>
</ol>
"""),
],
"mistakes": [
("Birth rate as a plain number", "“Birth rate = 8” for 8 new lotus plants.", "Divide by the initial number and give the unit: 8 ÷ 20 = 0.4 offspring per lotus per year."),
("Immigration and emigration swapped", "“Emigration adds individuals to the habitat.”", "Immigration = coming in (+). Emigration = exit (−)."),
("r used for birth rate", "“r is the birth rate of the population.”", "r = b − d, the intrinsic rate of natural increase."),
("K misunderstood", "“At K the birth rate becomes zero.”", "At K, dN/dt = 0: the population stops growing. Births still occur; they no longer add to N."),
("Commensalism called parasitism", "“An orchid on a mango tree is a parasite.”", "The orchid is an epiphyte: it takes support, not food. It is commensalism (+/0)."),
("Gause's principle without its condition", "“Two competing species can never live together.”", "Exclusion happens when the resource is limiting; with resource partitioning competitors co-exist."),
("Age pyramids mixed up", "“A bell-shaped pyramid shows a growing population.”", "Triangular = expanding, bell = stable, urn = declining."),
],
"revision": [
"Population: same species, same area, sharing or competing for resources, potentially interbreeding.",
"Population attributes: birth rate, death rate, sex ratio, age distribution, density, growth.",
"Lotus: 8 ÷ 20 = 0.4 offspring per lotus per year. Fruit flies: 4 ÷ 40 = 0.1 per fruit fly per week.",
"Age pyramids: triangle = expanding, bell = stable, urn = declining.",
"Banyan vs Parthenium: use per cent cover or biomass. Tigers: pug marks and faecal pellets. Fish: catch per trap.",
"Nₜ₊₁ = Nₜ + [(B + I) − (D + E)].",
"Exponential: dN/dt = rN, Nₜ = N₀eʳᵗ, J-shaped, unlimited resources.",
"Logistic (Verhulst–Pearl): dN/dt = rN(K − N)/K, S-shaped, limited resources; more realistic.",
"r = b − d: Norway rat 0.015, flour beetle 0.12, India (1981) 0.0205.",
"Breed once: Pacific salmon, bamboo. Many small offspring: oysters, pelagic fishes.",
"Signs: mutualism +/+, competition −/−, predation and parasitism +/−, commensalism +/0, amensalism −/0.",
"Pisaster removed → more than 10 invertebrate species extinct within a year; predators maintain diversity.",
"Plant defences: thorns (Acacia, cactus); cardiac glycosides (Calotropis); nicotine, caffeine, quinine, strychnine, opium.",
"Competition: goats vs Abingdon tortoise; Balanus vs Chathamalus (Connell); five warblers partition resources (MacArthur).",
"Parasites: suckers, no digestive system, high reproduction; liver fluke needs a snail and a fish; brood parasite — cuckoo and crow.",
"Commensals: orchid–mango, barnacle–whale, egret–cattle, clown fish–anemone. Mutualists: lichen, mycorrhiza, fig–wasp, Ophrys–bee.",
],
"practice": [
("cbse-class-12-biology-mock-papers.html", "Class 12 Biology mock papers"),
("virtual-labs/biology/37-quadrat-sampling-population-estimate.html", "Virtual lab: population density by the quadrat method"),
("virtual-labs/biology/index.html", "Biology virtual labs"),
("formula-board/", "Formula Board revision cards"),
],
}
