"""Batch 09 — Class 12 Biology: one more paper's worth (plus spares), spread over all chapters. Run once."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2]))
from mock_bank_add import Batch

b = Batch("biology12")
SR, HR, RH, PI, MB, EV = "Sexual Reproduction in Flowering Plants", "Human Reproduction", "Reproductive Health", "Principles of Inheritance and Variation", "Molecular Basis of Inheritance", "Evolution"
HH, MW, BP, BA = "Human Health and Disease", "Microbes in Human Welfare", "Biotechnology: Principles and Processes", "Biotechnology and its Applications"
OP, EC, BC = "Organisms and Populations", "Ecosystem", "Biodiversity and Conservation"

# ── SECTION A — MCQ ──
b.m("A", HR, "In the human female, ovulation is triggered by a sudden surge in the level of:", "luteinising hormone (LH)", "follicle-stimulating hormone (FSH)", "progesterone", "oxytocin", "A")
b.m("A", EV, "The forelimbs of a whale, a bat and a cheetah have the same basic bone structure but perform different functions. Such organs indicate:", "divergent evolution", "convergent evolution", "analogous evolution", "spontaneous generation", "A")
b.m("A", BP, "The restriction enzyme EcoRI recognises the sequence 5'-GAATTC-3' and cuts each strand between:", "G and A", "A and A", "A and T", "T and C", "A")
b.m("A", EC, "In a sea ecosystem, the pyramid of biomass is generally:", "inverted", "upright", "spindle-shaped", "impossible to construct", "A")
b.m("A", SR, "A typical mature embryo sac of an angiosperm is:", "8-celled and 8-nucleate", "7-celled and 8-nucleate", "7-celled and 7-nucleate", "8-celled and 7-nucleate", "B")
b.m("A", PI, "The inheritance of the ABO blood groups in human beings shows:", "incomplete dominance only", "codominance and multiple alleles", "polygenic inheritance", "pleiotropy", "B")
b.m("A", BA, "The Bt toxin genes cryIAc and cryIIAb, introduced into cotton plants, protect them against:", "corn borers", "cotton bollworms", "aphids", "root-knot nematodes", "B")
b.m("A", RH, "Which of the following is a barrier method of contraception?", "Copper-T", "Oral pills", "Diaphragm", "Vasectomy", "C")
b.m("A", MB, "A double-stranded DNA molecule contains 20% adenine. The percentage of cytosine in it is:", "20%", "40%", "30%", "60%", "C")
b.m("A", MW, "Statins, used to lower blood cholesterol, are obtained from the yeast:", "Saccharomyces cerevisiae", "Trichoderma polysporum", "Monascus purpureus", "Streptococcus", "C")
b.m("A", BC, "Which of the following is an example of ex situ conservation?", "A national park", "A sacred grove", "A seed bank", "A biosphere reserve", "C")
b.m("A", PI, "When a heterozygous tall pea plant (Tt) is test-crossed, the ratio of tall to dwarf plants in the progeny is:", "3 : 1", "1 : 2 : 1", "9 : 3 : 3 : 1", "1 : 1", "D")
b.m("A", MB, "During DNA replication, the Okazaki fragments on the lagging strand are joined together by:", "helicase", "primase", "topoisomerase", "DNA ligase", "D")
b.m("A", HH, "The human immunodeficiency virus (HIV) mainly attacks and destroys the:", "B-lymphocytes", "red blood cells", "neutrophils", "helper T-lymphocytes", "D")
b.m("A", OP, "An interaction between two species in which one species benefits and the other is neither harmed nor benefited is called:", "mutualism", "parasitism", "amensalism", "commensalism", "D")

b.ar("A", MB, "In a DNA molecule, adenine pairs with thymine through two hydrogen bonds.", "In DNA, a purine always pairs with a pyrimidine.", "B")
b.ar("A", BP, "Plasmids are widely used as cloning vectors.", "Plasmids can replicate on their own, independently of the chromosomal DNA.", "A")
b.ar("A", EC, "Decomposition of detritus is faster in cold and dry conditions.", "A warm and moist environment favours decomposition.", "D")

# ── SECTION B — VSA ──
b.q("VSA", "B", HR, "Name the cells of the human testis that (a) secrete testosterone and (b) provide nourishment to the developing sperms. Where is each type of cell located?")
b.q("VSA", "B", PI, "In snapdragon, a cross between a pure red-flowered plant and a pure white-flowered plant gives pink-flowered F₁ plants. Write the phenotypic and genotypic ratios of the F₂ generation. Why are the two ratios the same?")
b.q("VSA", "B", BA, "What is RNA interference? How has it been used to make tobacco plants resistant to the nematode Meloidogyne incognita?")
b.q("VSA", "B", OP, "Distinguish between exponential (J-shaped) and logistic (S-shaped) population growth. Which of the two is more realistic, and why?")
b.q("VSA", "B", MW, "Name the microbe responsible for (a) the large holes in Swiss cheese and (b) the production of the immunosuppressive drug cyclosporin A.")

# ── SECTION C — SA ──
b.q("SA", "C", SR, "What is double fertilisation in flowering plants? Describe the two fusions involved and name the products formed. Why is it called 'double' fertilisation?")
b.q("SA", "C", HR, "Describe the events of the follicular phase, ovulation and the luteal phase of the human menstrual cycle, naming the hormones that control each phase.")
b.q("SA", "C", MB, "Describe the three steps of transcription in bacteria, stating the roles of the sigma (σ) factor and the rho (ρ) factor. How does the primary transcript of a eukaryotic gene differ from the mature mRNA?")
b.q("SA", "C", EV, "State the Hardy–Weinberg principle. List the five factors that disturb Hardy–Weinberg equilibrium in a population. What does a disturbance of this equilibrium indicate?")
b.q("SA", "C", HH, "Distinguish between active and passive immunity, giving one example of each. Why is the colostrum secreted in the first few days of breastfeeding important for a newborn baby?")
b.q("SA", "C", BP, "Describe the three steps of one cycle of the polymerase chain reaction (PCR). Why is a thermostable DNA polymerase used, and from which organism is it obtained?")
b.q("SA", "C", BC, "What are biodiversity hotspots? Explain any three of the four main causes of the loss of biodiversity, called the 'evil quartet'.")

# ── SECTION D — CBQ ──
b.q("CBQ", "D", PI, "A man with normal blood clotting marries a woman whose father was a haemophiliac. The woman herself has normal blood clotting. They have two sons and one daughter. One of the sons is haemophilic. Haemophilia is caused by a recessive allele on the X chromosome.\n(a) What is the genotype of the woman? Explain how you arrived at it.\n(b) What is the probability that a son of this couple will be haemophilic?\n(c) Why is haemophilia much rarer in females than in males?\nOR\n(c) Can the daughter of this couple be haemophilic? Give a reason.")
b.q("CBQ", "D", MW, "A village dairy cooperative set up a biogas plant. Cattle dung mixed with water is fed into a large concrete tank, where certain bacteria break it down in the absence of oxygen. The gas collected is used for cooking and lighting, and the spent slurry is used as manure in the fields.\n(a) Name the group of bacteria that produce biogas and name the gas that forms most of biogas.\n(b) Why is cattle dung a good source of these bacteria?\n(c) Give two advantages of biogas plants for rural households.\nOR\n(c) How does the secondary treatment of sewage make use of similar bacteria?")

# ── SECTION E — LA ──
b.q("LA", "E", BA, "(a) Describe how human insulin was produced by genetic engineering by Eli Lilly. How does this insulin differ in production from the insulin earlier extracted from animals?\n(b) What is gene therapy? Explain how it was used to treat a child suffering from ADA deficiency.\nOR\n(a) What are transgenic animals? Give three ways in which they are useful to human beings.\n(b) How does the Bt toxin kill insects without harming the Bt cotton plant?")
b.q("LA", "E", EV, "(a) Explain Darwin's theory of natural selection, using the example of industrial melanism in the peppered moth.\n(b) What is adaptive radiation? Explain it with the example of Darwin's finches.\nOR\n(a) Describe the experiment of S.L. Miller on the origin of life. What did it show?\n(b) Distinguish between homologous and analogous organs, giving one example of each.")
b.q("LA", "E", OP, "(a) Describe any three attributes that a population has but an individual organism does not.\n(b) Write the logistic growth equation and explain what r and K stand for.\n(c) Draw the age pyramids of an expanding and a declining human population.\nOR\n(a) Explain, with one example each, predation, competition and parasitism.\n(b) What is brood parasitism? Give an example.")
b.q("LA", "E", HR, "(a) Draw a labelled diagram of a human sperm.\n(b) Describe the process of spermatogenesis, naming the hormones that regulate it.\nOR\n(a) Describe the process of oogenesis in human females.\n(b) Give two differences between spermatogenesis and oogenesis.")

b.save()
