"""Batch 07 — Class 10 Science: one more paper's worth (plus spares), weighted to thinner chapters. Run once."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2]))
from mock_bank_add import Batch

b = Batch("science10")
LP, CC, RP, HE, EN = "Life Processes", "Control and Coordination", "How do Organisms Reproduce?", "Heredity", "Our Environment"
CR, AB, MN, CA = "Chemical Reactions and Equations", "Acids, Bases and Salts", "Metals and Non-metals", "Carbon and its Compounds"
LI, HU, EL, MG = "Light - Reflection and Refraction", "The Human Eye and the Colourful World", "Electricity", "Magnetic Effects of Electric Current"

# ───────────────────────── SECTION A — BIOLOGY ─────────────────────────
b.m("A", CC, "A gymnast walking along a narrow balance beam depends mainly on which part of her brain to keep her body steady and balanced?", "Cerebrum", "Medulla", "Cerebellum", "Hypothalamus", "C")
b.m("A", RP, "After fertilisation in a flower, the part that develops into the fruit is the:", "ovary", "ovule", "stigma", "anther", "A")
b.m("A", HE, "A pea plant has the genotype TtRr, where the two genes are inherited independently. The number of different kinds of gametes it can produce is:", "1", "2", "3", "4", "D")
b.m("A", LP, "In human beings, most of the oxygen carried by the blood is transported by the:", "plasma", "red blood cells", "platelets", "white blood cells", "B")

b.ar("A", CC, "Thyroxine regulates the metabolism of carbohydrates, proteins and fats in the body.", "Iodine is needed by the thyroid gland to make thyroxine.", "B")
b.ar("A", HE, "A child receives its Y chromosome from its mother.", "A human female has two X chromosomes in her body cells.", "D")

b.q("VSA", "A", HE, "Two pea plants that both breed true for wrinkled seeds always give offspring with wrinkled seeds, but two plants with round seeds sometimes give a few offspring with wrinkled seeds. Explain why.")
b.q("VSA", "A", CC, "How does the tendril of a pea plant coil around a support? Name the type of plant movement shown.")
b.q("VSA", "A", RP, "What is vegetative propagation? State two advantages of raising plants such as banana and rose by this method.")
b.q("VSA", "A", LP, "State two differences between the transport of water through xylem and the transport of food through phloem in plants.")

b.q("SA", "A", RP, "(a) Name the male and the female reproductive parts of a flower.\n(b) Distinguish between self-pollination and cross-pollination.\n(c) What do the ovule and the ovary develop into after fertilisation?")
b.q("SA", "A", CC, "(a) Name the plant hormone that (i) promotes cell division, (ii) makes a shoot bend towards light and (iii) inhibits growth and causes wilting of leaves.\n(b) The leaves of a touch-me-not plant fold up when touched. How is this movement different from the bending of a shoot towards light?")

b.q("CBQ", "A", HE, "The gardening club of a school crossed a pea plant that breeds true for green pods with one that breeds true for yellow pods. All the plants of the F₁ generation had green pods. The F₁ plants were then self-pollinated, and the club raised 360 plants in the F₂ generation.\n(a) Which pod colour is dominant? Give a reason from the passage.\n(b) Using the symbols G and g, show the F₂ cross and find how many of the 360 plants are expected to have yellow pods.\n(c) How could the club find out whether a particular green-pod plant of the F₂ generation is GG or Gg?\nOR\n(c) What fraction of the green-pod plants in the F₂ generation are expected to breed true? Explain.")

# ───────────────────────── SECTION B — CHEMISTRY ─────────────────────────
b.m("B", AB, "When baking soda is heated strongly, the products formed are:", "sodium hydroxide and carbon dioxide", "sodium carbonate, water and carbon dioxide", "sodium chloride and water", "sodium oxide and carbon monoxide", "B")
b.m("B", CA, "Which of the following compounds belongs to the same homologous series as propane (C₃H₈)?", "C₃H₆", "C₂H₂", "C₄H₆", "C₄H₁₀", "D")
b.m("B", AB, "A dilute aqueous solution of an acid conducts electricity because it contains:", "H⁺(aq) ions", "only OH⁻ ions", "free electrons", "only neutral molecules", "A")
b.m("B", MN, "Which of the following metals is kept immersed in kerosene to stop it from catching fire in air?", "Iron", "Copper", "Sodium", "Aluminium", "C")

b.ar("B", AB, "An aqueous solution of sodium chloride has a pH of 7.", "Sodium chloride is a salt of a weak acid and a strong base.", "C")
b.ar("B", AB, "Plaster of Paris should be stored in a moisture-proof container.", "Plaster of Paris combines with water and sets into a hard mass of gypsum.", "A")

b.q("CBQ", "B", CA, "Vinegar, used for pickling vegetables, is a dilute solution (about 5–8%) of ethanoic acid in water. Pure ethanoic acid freezes at about 290 K, so in cold weather it often turns into ice-like crystals; this is why it is called glacial acetic acid. Ethanoic acid reacts with sodium hydrogencarbonate and also with alcohols.\n(a) Write the molecular formula of ethanoic acid and name its functional group.\n(b) Write the balanced chemical equation for the reaction of ethanoic acid with sodium hydrogencarbonate. How would you test the gas given off?\n(c) Write the equation for the reaction of ethanoic acid with ethanol in the presence of an acid catalyst. Name the type of reaction and give one use of the product.\nOR\n(c) Describe a simple chemical test to tell ethanol and ethanoic acid apart.")

# ───────────────────────── SECTION C — PHYSICS ─────────────────────────
b.m("C", LI, "A ray of light passing through the optical centre of a thin lens:", "passes through the principal focus after refraction", "becomes parallel to the principal axis", "emerges without any deviation", "is reflected back along its path", "C")
b.m("C", EL, "An electric appliance draws a current of 0.5 A from a 220 V supply. The power of the appliance is:", "110 W", "440 W", "220.5 W", "55 W", "A")

b.q("SA", "C", LI, "An object 2 cm tall is placed 12 cm in front of a concave mirror whose radius of curvature is 36 cm. Using the mirror formula, find (a) the position of the image, (b) the magnification and (c) the height of the image. State the nature of the image.")
b.q("SA", "C", EL, "Resistors of 6 Ω and 3 Ω are connected in parallel, and this combination is joined in series with a 4 Ω resistor across an 18 V battery. Calculate (a) the total resistance of the circuit, (b) the current drawn from the battery and (c) the current through the 6 Ω resistor.")
b.q("SA", "C", MG, "(a) State two differences between an electromagnet and a permanent bar magnet.\n(b) Why does a magnetic compass needle placed near a wire deflect when a current is switched on in the wire?\n(c) Why is soft iron preferred to steel as the core of an electromagnet?")
b.q("SA", "C", HU, "A student can read her book clearly but cannot read the writing on the blackboard from the last bench of the class.\n(a) Name the defect of vision she is suffering from.\n(b) Give two possible causes of this defect.\n(c) If her far point is 4 m, find the nature and power of the lens she needs.")

b.q("CBQ", "C", LI, "A dentist uses a small concave mirror of focal length 4 cm fixed to a thin handle. To examine a tooth, she holds the mirror so that the tooth is 3 cm in front of it, and sees a large, clear image of the tooth.\n(a) Why does a dentist use a concave mirror rather than a plane mirror?\n(b) Using the mirror formula, find the position of the image of the tooth.\n(c) Find the magnification and state the nature of the image.\nOR\n(c) Why are convex mirrors, and not concave mirrors, used as rear-view mirrors in vehicles? State the nature of the image they form.")

b.q("LA", "C", EL, "(a) Show that the electric power consumed by a resistor of resistance R can be written as P = I²R = V²/R.\n(b) An electric room heater is rated 880 W, 220 V. Find the current it draws and its resistance.\n(c) The heater is used for 3 hours every day for 30 days. Find the electrical energy consumed in kWh and its cost at ₹6 per unit.\nOR\n(a) Give two reasons why appliances in a house are connected in parallel and not in series.\n(b) Resistors of 20 Ω and 30 Ω are connected in series across a 12 V battery. Find the current in the circuit and the potential difference across each resistor.\n(c) The same two resistors are now connected in parallel across the same battery. Find the equivalent resistance and the total current drawn.")

b.save()
