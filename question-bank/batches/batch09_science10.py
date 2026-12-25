"""Batch 09 — Class 10 Science: one more paper's worth (plus spares) in each section. Run once."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2]))
from mock_bank_add import Batch

b = Batch("science10")
LP, CC, RP, HE, EN = "Life Processes", "Control and Coordination", "How do Organisms Reproduce?", "Heredity", "Our Environment"
CR, AB, MN, CA = "Chemical Reactions and Equations", "Acids, Bases and Salts", "Metals and Non-metals", "Carbon and its Compounds"
LI, HU, EL, MG = "Light - Reflection and Refraction", "The Human Eye and the Colourful World", "Electricity", "Magnetic Effects of Electric Current"

# ───────────────────────── SECTION A — BIOLOGY ─────────────────────────
b.m("A", RP, "In the bread mould Rhizopus, the tiny spores that grow into new individuals are produced inside the:", "sporangia", "rhizoids", "nodes of the hyphae", "cell walls of the hyphae", "A")
b.m("A", HE, "A newborn baby has received an X chromosome from its father. The baby is:", "a girl", "a boy", "equally likely to be a boy or a girl", "impossible to tell from this information", "A")
b.m("A", HE, "Pure-breeding pea plants with round yellow seeds are crossed with plants having wrinkled green seeds. If 1600 plants are raised in the F₂ generation, the expected number of plants with wrinkled yellow seeds is about:", "900", "300", "100", "600", "B")
b.m("A", EN, "Which of the following can be broken down by the action of bacteria and fungi?", "Aluminium foil", "Cotton cloth", "Polythene bag", "Glass bottle", "B")
b.m("A", LP, "In human beings, the blood vessel that brings oxygen-rich blood from the lungs back to the heart is the:", "pulmonary artery", "vena cava", "pulmonary vein", "aorta", "C")
b.m("A", RP, "In a pregnant woman, the disc-like placenta that links the embryo with the mother is embedded in the wall of the:", "ovary", "oviduct", "uterus", "vagina", "C")
b.m("A", CC, "Keeping one's balance while walking along a narrow wall is mainly controlled by the:", "medulla", "cerebrum", "hypothalamus", "cerebellum", "D")
b.m("A", CC, "Abscisic acid is a plant hormone that:", "promotes cell division in fruits", "promotes elongation of the stem", "makes the shoot bend towards light", "inhibits growth and causes leaves to wilt", "D")

b.ar("A", EN, "If all the decomposers in a pond disappeared, the nutrients in the pond would stop being recycled.", "Decomposers break down the complex organic substances in dead organisms into simple inorganic substances.", "A")
b.ar("A", LP, "Veins have valves along their length.", "Blood flows through the veins under very high pressure.", "C")

b.q("VSA", "A", LP, "Why do herbivores such as cows have a much longer small intestine than carnivores such as tigers?")
b.q("VSA", "A", CC, "What is a synapse? How does a nerve impulse pass from one neuron to the next across it?")
b.q("VSA", "A", HE, "In pea plants, the allele for tall stem (T) is dominant over the allele for dwarf stem (t). Two tall plants were crossed and about one-fourth of their offspring were dwarf. Write the genotypes of the two parent plants and show the cross.")
b.q("VSA", "A", RP, "A gardener grows roses and bananas from cuttings and suckers instead of seeds. Give two advantages of this vegetative propagation.")

b.q("SA", "A", LP, "State the role of each of the following in excretion in human beings:\n(a) the glomerulus\n(b) the tubular part of the nephron\n(c) the urinary bladder")
b.q("SA", "A", RP, "(a) What is pollination? Distinguish between self-pollination and cross-pollination.\n(b) After a pollen grain lands on a suitable stigma, how does the male germ cell reach the ovule?")
b.q("SA", "A", CC, "A potted plant is kept near a window. Describe how its shoot responds to light and its root to gravity. Name the plant hormone mainly responsible for the bending of the shoot and explain how it brings about the bending.")

b.q("CBQ", "A", HE, "For a school project, Rina crossed pure-breeding pea plants having purple flowers with pure-breeding plants having white flowers. All the F₁ plants had purple flowers. When the F₁ plants were self-pollinated, the F₂ generation had 312 plants with purple flowers and 104 plants with white flowers.\n(a) Which flower colour is dominant? Give a reason.\n(b) Write the ratio of purple to white plants in the F₂ generation and the genotypes of the F₂ plants, using P and p.\n(c) If an F₁ plant is crossed with a white-flowered plant, what fraction of the offspring will have white flowers? Show the cross.\nOR\n(c) How can Rina find out whether a purple-flowered F₂ plant is PP or Pp? Explain.")
b.q("CBQ", "A", EN, "A housing society started separating its kitchen waste from other waste. Vegetable peels, tea leaves and leftover food are put into a compost pit, while plastic wrappers, glass jars and metal cans are sent for recycling. After a few weeks the compost pit gives dark, crumbly manure that is used in the society garden.\n(a) Which of the wastes mentioned are biodegradable?\n(b) Which organisms convert the kitchen waste into manure? What is their role in an ecosystem?\n(c) Give two harmful effects of throwing non-biodegradable waste into open land.\nOR\n(c) Why is it said that the society has reduced the load on the landfill? Suggest one more step it could take.")

b.q("LA", "A", LP, "(a) Describe the double circulation of blood in human beings.\n(b) Why is it necessary to keep oxygenated and deoxygenated blood separate in mammals and birds?\n(c) Draw a labelled diagram of a section of the human heart showing its four chambers.\nOR\n(a) Write the balanced chemical equation for photosynthesis and list the three main events that take place during the process.\n(b) Describe an experiment to show that carbon dioxide is necessary for photosynthesis.")
b.q("LA", "A", RP, "(a) Describe, with one example each, the following modes of asexual reproduction: (i) binary fission, (ii) budding, (iii) regeneration.\n(b) Why is variation greater in organisms produced by sexual reproduction than in those produced by asexual reproduction?\nOR\n(a) Describe the human female reproductive system, stating the function of the ovaries, the oviducts and the uterus.\n(b) What happens to the lining of the uterus if the egg is not fertilised?")

# ───────────────────────── SECTION B — CHEMISTRY ─────────────────────────
b.m("B", MN, "A student drops strips of four metals separately into dilute hydrochloric acid. No bubbles of gas form around the strip of:", "copper", "zinc", "magnesium", "iron", "A")
b.m("B", CA, "The number of covalent bonds in one molecule of ethane (C₂H₆) is:", "7", "6", "8", "9", "A")
b.m("B", AB, "Solution X turns blue litmus red and solution Y turns red litmus blue. Which of the following could be the pH values of X and Y respectively?", "9 and 4", "4 and 9", "7 and 7", "12 and 2", "B")
b.m("B", CA, "The next higher member of the homologous series of C₃H₈ is:", "C₄H₈", "C₄H₁₀", "C₃H₆", "C₅H₁₂", "B")
b.m("B", CR, "Zinc granules are added to blue copper sulphate solution. The blue colour fades and a reddish-brown deposit forms. This is a:", "combination reaction", "decomposition reaction", "displacement reaction", "double displacement reaction", "C")
b.m("B", CR, "For which of the following reactions must energy be supplied continuously to keep it going?", "Burning of a magnesium ribbon", "Reaction of sodium with water", "Electrolysis of water", "Neutralisation of sodium hydroxide by hydrochloric acid", "C")
b.m("B", MN, "An element burns in oxygen to give an oxide that dissolves in water and turns red litmus blue. The element is most likely:", "sulphur", "carbon", "phosphorus", "calcium", "D")
b.m("B", AB, "Bleaching powder is manufactured by passing chlorine gas over:", "calcium carbonate", "calcium oxide", "calcium sulphate", "dry slaked lime", "D")

b.ar("B", AB, "Dilute hydrochloric acid conducts electricity.", "Hydrochloric acid is a compound of hydrogen and chlorine.", "B")
b.ar("B", MN, "Ionic compounds generally have high melting points.", "Ionic compounds dissolve readily in kerosene and petrol.", "C")

b.q("VSA", "B", CR, "Write the balanced chemical equation for the reaction of aluminium powder with iron(III) oxide. State one practical use of this reaction.")
b.q("VSA", "B", CA, "Draw the electron-dot structure of ethene (C₂H₄). How many single bonds and how many double bonds are present in it?")

b.q("SA", "B", AB, "Three test tubes P, Q and R contain colourless solutions with pH values 2, 7 and 12 respectively.\n(a) Which solution is acidic and which is basic?\n(b) What colour would universal indicator show in P and in R?\n(c) In which test tube will a piece of magnesium ribbon give off a gas? Name the gas and write the equation if the solution is dilute hydrochloric acid.")
b.q("SA", "B", MN, "Show the formation of magnesium chloride by the transfer of electrons. (Atomic numbers: Mg = 12, Cl = 17.) Name the ions present in the compound and give two properties of this compound.")
b.q("SA", "B", CA, "Distinguish between saturated and unsaturated hydrocarbons, giving one example of each. Name the process by which vegetable oils are converted into vegetable ghee and state the catalyst used. Why are vegetable oils considered healthier than animal fats?")

b.q("CBQ", "B", CR, "Mrs Rao noticed that her old silver anklets had turned black, the copper water pot in her kitchen had a green coating, and a packet of chips left open for a week smelt and tasted bad. Her son explained that all three changes were caused by substances in the air reacting with the materials.\n(a) Name the black coating formed on silver and the substance in air responsible for it.\n(b) What is the green coating on copper? Name two substances in air involved in its formation.\n(c) What is rancidity? Give two ways in which chip manufacturers prevent it.\nOR\n(c) Why is the rusting of iron called an oxidation reaction? Give two methods of preventing rusting.")
b.q("CBQ", "B", AB, "While playing in the garden, Arjun was stung by a red ant and felt a burning pain. His grandmother washed the spot and rubbed a paste of baking soda on it, and the pain soon reduced.\n(a) Name the acid injected by the ant sting.\n(b) Why did the baking soda paste reduce the pain? Name the type of reaction involved.\n(c) Write the chemical name and formula of baking soda and give one more use of it.\nOR\n(c) Name a natural indicator that Arjun could use at home to test whether a solution is acidic or basic, and state its colour change.")

b.q("LA", "B", MN, "(a) Arrange the metals sodium, iron, copper, zinc and magnesium in decreasing order of reactivity.\n(b) Describe the steps involved in obtaining zinc metal from zinc blende, writing the chemical equations involved.\n(c) Draw a labelled diagram of the electrolytic refining of copper.\nOR\n(a) What is corrosion? Describe an activity to show that both air and water are needed for iron to rust.\n(b) What is an alloy? Why is iron mixed with nickel and chromium to make stainless steel?")
b.q("LA", "B", CA, "(a) What is a homologous series? Give two characteristics of a homologous series.\n(b) What happens when ethanol is heated with alkaline potassium permanganate? Write the name of the product.\n(c) Explain, with a labelled diagram, how soap removes oily dirt from cloth by forming micelles.\nOR\n(a) Write the chemical equations for (i) the combustion of methane and (ii) the reaction of ethanoic acid with sodium hydrogencarbonate.\n(b) Why do soaps not work well with hard water? How do detergents overcome this problem?")

# ───────────────────────── SECTION C — PHYSICS ─────────────────────────
b.m("C", MG, "Inside a long straight solenoid carrying a steady current, the magnetic field lines are:", "parallel straight lines", "concentric circles", "absent, the field being zero", "lines spreading out from the centre", "A")
b.m("C", EL, "Three resistors of 4 Ω, 6 Ω and 12 Ω are connected in parallel. Their equivalent resistance is:", "22 Ω", "2 Ω", "4 Ω", "0.5 Ω", "B")
b.m("C", LI, "A diverging lens has a focal length of magnitude 25 cm. Its power is:", "+4 D", "−0.04 D", "−4 D", "+25 D", "C")
b.m("C", HU, "The Sun looks white at noon but reddish at sunrise, because at sunrise its light:", "is refracted less by the atmosphere", "is reflected towards us by clouds", "contains no blue component at all", "passes through a thicker layer of air, which scatters away most of the blue light", "D")
b.m("C", EL, "A 1000 W room heater is used for 2 hours every day. The electrical energy it uses in 30 days is:", "30 kWh", "2 kWh", "600 kWh", "60 kWh", "D")

b.q("SA", "C", LI, "An object 2 cm tall is placed 20 cm in front of a concave mirror of focal length 15 cm. Find the position, size and nature of the image formed.")
b.q("SA", "C", EL, "Resistors of 2 Ω and 4 Ω are connected in series across a 6 V battery. Find\n(a) the current in the circuit,\n(b) the potential difference across each resistor,\n(c) the power dissipated in the 4 Ω resistor.")
b.q("SA", "C", HU, "A student cannot see clearly objects that are more than 2 m away from her eyes. Name the defect of vision she has and give one cause of it. Find the nature and the power of the lens she needs to see distant objects clearly.")
b.q("SA", "C", MG, "Describe an activity to show that a current-carrying conductor placed in a magnetic field experiences a force. State Fleming's left-hand rule. When is the force on the conductor the largest?")

b.q("CBQ", "C", EL, "In a home, a 1100 W electric iron and four 55 W bulbs are all connected in parallel to the 220 V mains supply. The family uses the iron for 30 minutes every day.\n(a) Why are household appliances connected in parallel and not in series?\n(b) Find the current drawn by the electric iron.\n(c) Find the total current drawn from the mains when the iron and all four bulbs are on together.\nOR\n(c) Find the electrical energy, in kWh, used by the iron in 30 days.")
b.q("CBQ", "C", LI, "An optician checks lenses before fitting them in spectacles. One lens has a power of −2.5 D. Another lens is convex with a focal length of 20 cm; she places an object 60 cm in front of it to check the image.\n(a) Is the first lens converging or diverging? Find its focal length.\n(b) Find the position of the image formed by the convex lens.\n(c) Find the magnification and state the nature of this image.\nOR\n(c) If a lens of power +2 D is placed in contact with a lens of power −0.5 D, find the power and the focal length of the combination.")

b.q("LA", "C", LI, "(a) Draw ray diagrams to show the image formed by a convex lens when the object is placed (i) between F and 2F, (ii) beyond 2F. State the nature and relative size of the image in each case.\n(b) An object is placed 15 cm from a convex lens of focal length 10 cm. Find the position of the image and the magnification.\nOR\n(a) State the two laws of refraction of light. What is meant by the absolute refractive index of a medium?\n(b) The speed of light in a glass is 2 × 10⁸ m/s. Find the refractive index of the glass. (Speed of light in air = 3 × 10⁸ m/s)")
b.q("LA", "C", EL, "(a) State Ohm's law. Describe an experiment, with a circuit diagram, to verify it.\n(b) Resistors of 5 Ω, 10 Ω and 15 Ω are connected in series to a 12 V battery. Find the current in the circuit, the potential difference across the 10 Ω resistor and the heat produced in the 15 Ω resistor in 1 minute.\nOR\n(a) On what factors does the resistance of a wire depend?\n(b) A copper wire is 2 m long and has a cross-sectional area of 1 × 10⁻⁶ m². The resistivity of copper is 1.7 × 10⁻⁸ Ω m. Find the resistance of the wire. How would the resistance change if the same volume of copper were drawn into a wire of double the length?")

b.save()
