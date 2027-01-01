"""Batch 10 — Class 10 Science: two more papers' worth (plus spares), weighted to thinner chapters. Run once."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2]))
from mock_bank_add import Batch

b = Batch("science10")
LP, CC, RP, HE, EN = "Life Processes", "Control and Coordination", "How do Organisms Reproduce?", "Heredity", "Our Environment"
CR, AB, MN, CA = "Chemical Reactions and Equations", "Acids, Bases and Salts", "Metals and Non-metals", "Carbon and its Compounds"
LI, HU, EL, MG = "Light - Reflection and Refraction", "The Human Eye and the Colourful World", "Electricity", "Magnetic Effects of Electric Current"

# ───────────────────────── SECTION A — BIOLOGY ─────────────────────────
b.m("A", LP, "In a leaf, the opening and closing of each stomatal pore is regulated by the:", "guard cells", "epidermal hairs", "xylem vessels", "phloem sieve tubes", "A")
b.m("A", LP, "After a 400 m sprint, an athlete feels painful cramps in the legs. This is due to the accumulation in the muscles of:", "ethanol", "lactic acid", "glucose", "carbon dioxide", "B")
b.m("A", LP, "A single-celled organism engulfs a food particle by pushing out finger-like extensions of its cell surface. The organism is most likely:", "Paramecium", "Cuscuta", "Amoeba", "yeast", "C")
b.m("A", CC, "The thyroid gland needs iodine in the diet to make a hormone that regulates carbohydrate, protein and fat metabolism. This hormone is:", "adrenaline", "insulin", "growth hormone", "thyroxin", "D")
b.m("A", CC, "The roots of a plant growing in dry soil bend towards a leaking water pipe buried nearby. This response is called:", "hydrotropism", "phototropism", "chemotropism", "thigmotropism", "A")
b.m("A", CC, "Which plant hormone helps a seed come out of dormancy and promotes the elongation of the stem?", "Auxin", "Gibberellin", "Cytokinin", "Abscisic acid", "B")
b.m("A", RP, "After fertilisation in a flowering plant, the part of the flower that ripens into the fruit is the:", "ovule", "stamen", "ovary", "sepal", "C")
b.m("A", RP, "A Planaria worm is cut into several pieces and each piece grows into a complete worm. This process is called:", "regeneration", "spore formation", "budding", "binary fission", "A")
b.m("A", RP, "In human males, the hormone testosterone is secreted by the:", "prostate gland", "seminal vesicles", "vas deferens", "testes", "D")
b.m("A", HE, "Which one of the following pea-plant traits was found by Mendel to be recessive?", "Round seed", "Violet flower", "Tall stem", "Green seed colour", "D")
b.m("A", HE, "A human body cell contains 23 pairs of chromosomes. The number of chromosomes in a normal human egg cell is:", "46", "23", "22", "44", "B")
b.m("A", EN, "A pesticide that is not broken down in nature is sprayed on a crop field. Which of the following will finally carry the highest concentration of it per kilogram of body weight?", "The crop plants", "Insects feeding on the crop", "Frogs feeding on the insects", "Hawks feeding on snakes that eat the frogs", "D")
b.m("A", EN, "The producers of a grassland trap 20,000 J of energy. Following the ten per cent law, the energy available to the secondary consumers is about:", "2000 J", "20 J", "200 J", "2 J", "C")

b.ar("A", RP, "Self-pollination can take place in a flower that has both stamens and carpels.", "Cross-pollination needs an agent such as wind, water or an insect to carry the pollen.", "B")
b.ar("A", CC, "The cerebellum controls voluntary actions such as writing and talking.", "The cerebellum helps to maintain the posture and balance of the body.", "D")
b.ar("A", LP, "Fishes obtain oxygen from the water through their gills.", "Aquatic animals breathe much more slowly than land animals because water contains more dissolved oxygen than air.", "C")

b.q("VSA", "A", LP, "Name the two conducting tissues that make up the transport system of a plant and state what each one carries.")
b.q("VSA", "A", HE, "Distinguish between an inherited trait and an acquired trait, giving one example of each. Which of the two can be passed on to the next generation?")
b.q("VSA", "A", EN, "Why is the flow of energy through an ecosystem said to be in one direction only?")
b.q("VSA", "A", CC, "State the function of the hormone insulin. Name the gland that secretes it and the disorder caused when it is not secreted in proper amounts.")
b.q("VSA", "A", RP, "Why is the copying of DNA an essential part of reproduction? Why is a small amount of variation in the copies useful to a species?")

b.q("SA", "A", EN, "(a) Where is the ozone layer found and how is ozone formed there?\n(b) Why is the ozone layer important for living organisms?\n(c) Which chemicals were mainly responsible for its depletion, and what step did the United Nations Environment Programme take about them in 1987?")
b.q("SA", "A", LP, "Describe, with the help of a labelled diagram, how Amoeba obtains and digests its food.")
b.q("SA", "A", CC, "Give three differences between the way the nervous system and the hormonal (endocrine) system bring about coordination in animals.")

b.q("CBQ", "A", CC, "At a health camp in a hilly village, a doctor noticed that several adults had a swelling in the front of the neck, and she advised every family to cook with iodised salt. She also examined a child who was much shorter than others of his age, and a man whose blood sugar level was found to be very high.\n(a) Name the gland that was swollen in the adults and the hormone for which iodine is needed.\n(b) Which hormone, and which gland, is most likely involved in the child's short height?\n(c) Why did the man have a high sugar level in his blood? Name the hormone involved.\nOR\n(c) Explain, taking the example of blood sugar, how a feedback mechanism controls the amount of a hormone released.")

b.q("LA", "A", HE, "(a) Mendel crossed pea plants having round yellow seeds (RRYY) with plants having wrinkled green seeds (rryy). Show the cross up to the F₂ generation and write the phenotypic ratio obtained.\n(b) What did this experiment show about the way two different traits are inherited?\nOR\n(a) Explain, with the help of a flow chart, how the sex of a child is determined in human beings.\n(b) Why is it wrong to blame the mother for the birth of a girl child?\n(c) In some animals sex is not determined genetically. Give one example.")

# ───────────────────────── SECTION B — CHEMISTRY ─────────────────────────
b.m("B", CR, "On strongly heating lead nitrate in a dry test tube, brown fumes are seen. These fumes are of:", "nitrogen dioxide", "oxygen", "nitric oxide", "lead oxide", "A")
b.m("B", CR, "Colourless solutions of potassium iodide and lead nitrate are mixed in a test tube and a yellow solid settles down. The yellow solid is:", "potassium nitrate", "lead iodide", "lead oxide", "potassium oxide", "B")
b.m("B", CR, "In the reaction ZnO + C → Zn + CO, the substance that gets oxidised is:", "ZnO", "Zn", "C", "CO", "C")
b.m("B", AB, "A salt such as ammonium chloride, formed from a strong acid and a weak base, dissolves in water to give a solution that is:", "neutral", "basic", "amphoteric", "acidic", "D")
b.m("B", AB, "The enamel of the teeth begins to get corroded when the pH in the mouth falls below about:", "5.5", "7.5", "8.5", "9.0", "A")
b.m("B", AB, "Dilute hydrochloric acid is added to sodium carbonate. The gas given off turns lime water milky. The gas is:", "hydrogen", "chlorine", "carbon dioxide", "oxygen", "C")
b.m("B", MN, "Which of the following metals is kept immersed in kerosene because it catches fire if left in the open?", "Magnesium", "Sodium", "Aluminium", "Zinc", "B")
b.m("B", MN, "Which of the following oxides reacts with both acids and bases to form salt and water?", "Na₂O", "CaO", "SO₂", "Al₂O₃", "D")
b.m("B", CA, "The functional group present in propanal is:", "–OH", "–COOH", "–CHO", "–CO– (ketone)", "C")
b.m("B", CA, "Which of the following hydrocarbons will decolourise bromine water?", "C₂H₆", "C₃H₆", "CH₄", "C₄H₁₀", "B")

b.ar("B", CR, "Respiration is an exothermic process.", "During respiration, glucose combines with oxygen in the cells of our body and energy is released.", "A")
b.ar("B", MN, "Gold reacts with dilute hydrochloric acid and gives off hydrogen gas.", "Gold is placed below hydrogen in the reactivity series.", "D")
b.ar("B", CA, "Diamond and graphite are two allotropes of carbon.", "Graphite is a good conductor of electricity.", "B")

b.q("VSA", "B", AB, "What is the chlor-alkali process? Write the balanced chemical equation for it and name the gas produced at the anode and the one produced at the cathode.")

b.q("SA", "B", CR, "(a) Write the balanced chemical equation for the reaction of iron with steam to form iron(II, III) oxide and hydrogen.\n(b) Identify the type of each reaction:\n(i) CaO + H₂O → Ca(OH)₂\n(ii) 2AgCl → 2Ag + Cl₂ (in sunlight)\n(c) Why is silver chloride kept in dark-coloured bottles?")
b.q("SA", "B", MN, "Give reasons:\n(a) Ionic compounds conduct electricity when molten but not in the solid state.\n(b) Sodium and potassium are never found free in nature.\n(c) Hydrogen gas is usually not given off when a metal reacts with nitric acid.")
b.q("SA", "B", CA, "(a) What is esterification? Write the chemical equation for the reaction between ethanol and ethanoic acid, naming the catalyst.\n(b) What is saponification?\n(c) Give one chemical test to distinguish between ethanol and ethanoic acid.")

b.q("CBQ", "B", MN, "In the school laboratory, Neha set up four test tubes: an iron nail in copper sulphate solution (tube 1), a copper strip in iron sulphate solution (tube 2), a zinc strip in iron sulphate solution (tube 3) and a copper strip in silver nitrate solution (tube 4). She left them for half an hour and then observed them.\n(a) In which test tubes will a change be seen?\n(b) Arrange zinc, iron, copper and silver in decreasing order of reactivity, using these results.\n(c) Write the equation for the reaction in tube 1 and state the colour changes seen.\nOR\n(c) Why does copper not displace zinc from zinc sulphate solution? What does this tell us about the two metals?")

b.q("LA", "B", AB, "(a) How is washing soda obtained from sodium carbonate? Write its chemical formula.\n(b) What is meant by water of crystallisation? Name the salt that contains five molecules of it per formula unit, and describe what is seen when crystals of this salt are heated in a dry test tube.\n(c) Give two uses of washing soda.\nOR\n(a) Describe an activity to show that dry hydrogen chloride gas does not change the colour of dry blue litmus paper but turns moist blue litmus red. What does this show about acids?\n(b) Why should water never be added to concentrated sulphuric acid to dilute it?")

# ───────────────────────── SECTION C — PHYSICS ─────────────────────────
b.m("C", LI, "A ray of light travelling parallel to the principal axis strikes a convex mirror. After reflection, the ray:", "passes through the principal focus in front of the mirror", "appears to diverge from the principal focus behind the mirror", "retraces its own path", "passes through the centre of curvature in front of the mirror", "B")
b.m("C", HU, "On a clear night, the stars appear to twinkle. This is due to:", "dispersion of light", "scattering of light", "total internal reflection", "atmospheric refraction", "D")
b.m("C", EL, "A uniform wire of resistance 20 Ω is bent into a closed square. The resistance between two diagonally opposite corners of the square is:", "20 Ω", "10 Ω", "5 Ω", "2.5 Ω", "C")
b.m("C", MG, "A compass needle placed near a straight wire deflects when a current flows in the wire. The deflection increases if:", "the current in the wire is increased", "the compass is moved farther from the wire", "the current is switched off", "the wire is made of a thicker metal carrying the same current", "A")

b.ar("C", LI, "The refractive index of diamond is 2.42, which means that light travels 2.42 times faster in diamond than in air.", "The refractive index of a medium is the ratio of the speed of light in vacuum to the speed of light in that medium.", "D")
b.ar("C", EL, "An electric fuse is connected in series with the live wire of a circuit.", "A fuse wire has a low melting point.", "B")

b.q("SA", "C", LI, "An object is placed 30 cm in front of a convex mirror of focal length 15 cm. Find the position of the image and the magnification. State the nature of the image and give one reason why convex mirrors are used as rear-view mirrors in vehicles.")
b.q("SA", "C", LI, "An object placed in front of a diverging lens of focal length 30 cm produces a virtual image 20 cm from the lens. Calculate how far the object is from the lens and the magnification produced. Draw a ray diagram for this situation.")
b.q("SA", "C", LI, "Light travels through medium X at 2.25 × 10⁸ m/s and through medium Y at 1.5 × 10⁸ m/s. (Speed of light in vacuum = 3 × 10⁸ m/s)\n(a) Find the absolute refractive index of each medium.\n(b) Which of the two is optically denser?\n(c) Find the refractive index of Y with respect to X, and state whether a ray going from X into Y bends towards or away from the normal.")
b.q("SA", "C", HU, "With the help of a labelled diagram, explain how a glass prism splits a beam of white light into its colours. Which colour is deviated the least, and why?")
b.q("SA", "C", HU, "A person with a defect of vision can read comfortably only when the book is held at least 50 cm from the eyes. Name the defect. Find the focal length and power of the lens he needs to read a book held at 25 cm, and state the type of lens.")
b.q("SA", "C", EL, "An electric bulb is rated 110 W, 220 V.\n(a) Find its resistance and the current it draws when working normally.\n(b) Two such bulbs are joined in series across a 220 V supply. Find the total power consumed.")
b.q("SA", "C", MG, "(a) Describe the pattern of magnetic field lines produced by a current flowing in a circular loop of wire.\n(b) How does the magnetic field at the centre of the loop change if (i) the current is doubled, (ii) the loop is replaced by a coil of n turns carrying the same current?\n(c) State the right-hand thumb rule.")

b.q("CBQ", "C", LI, "A dentist uses a small concave mirror of focal length 4 cm to look at a patient's tooth. She holds the mirror 3 cm away from the tooth so that she sees an enlarged image of it.\n(a) Why does the dentist use a concave mirror and not a convex mirror?\n(b) Find the position of the image of the tooth.\n(c) Find the magnification and state whether the image is real or virtual, erect or inverted.\nOR\n(c) Concave mirrors are also used in car headlights. Where is the bulb placed with respect to the mirror, and why?")

b.q("LA", "C", HU, "(a) Draw a labelled diagram of the human eye. State the function of the cornea, iris, pupil and ciliary muscles.\n(b) What is meant by the power of accommodation of the eye? Give the near point and the far point of a normal eye.\nOR\n(a) What is scattering of light? Use it to explain why the clear sky appears blue.\n(b) Why are danger signal lights red in colour?\n(c) Why does the sky appear dark to an astronaut in space?")

b.save()
