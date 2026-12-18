"""Batch 08 — Class 12 Biology: one more paper's worth (plus spares), weighted to thinner chapters. Run once."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2]))
from mock_bank_add import Batch

b = Batch("biology12")
SR, HR, RH, PI, MB = "Sexual Reproduction in Flowering Plants", "Human Reproduction", "Reproductive Health", "Principles of Inheritance and Variation", "Molecular Basis of Inheritance"
EV, HD, MW, BP, BA = "Evolution", "Human Health and Disease", "Microbes in Human Welfare", "Biotechnology: Principles and Processes", "Biotechnology and its Applications"
OP, ES, BC = "Organisms and Populations", "Ecosystem", "Biodiversity and Conservation"

# ── SECTION A — MCQ ──
b.m("A", SR, "The water of a tender coconut is an example of:", "free-nuclear endosperm", "cellular endosperm", "perisperm", "nucellus", "A")
b.m("A", HR, "The number of sperms produced from one primary spermatocyte is:", "1", "2", "4", "8", "C")
b.m("A", RH, "Which of the following is NOT an intra-uterine device (IUD)?", "Lippes loop", "Multiload 375", "LNG-20", "Diaphragm", "D")
b.m("A", PI, "A person whose blood group is O has the genotype:", "IᴬIᴮ", "ii", "Iᴬi", "IᴮIᴮ", "B")
b.m("A", MB, "The number of hydrogen bonds between a guanine base and a cytosine base in DNA is:", "2", "1", "4", "3", "D")
b.m("A", EV, "The idea that single-step large mutations (saltation) can give rise to new species was put forward by:", "Charles Darwin", "Jean-Baptiste Lamarck", "Hugo de Vries", "Alfred Wallace", "C")
b.m("A", HD, "Filariasis, caused by the worm Wuchereria, is transmitted to human beings by:", "the female Culex mosquito", "the female Anopheles mosquito", "the housefly", "contaminated drinking water", "A")
b.m("A", BP, "After agarose gel electrophoresis, the separated DNA fragments are seen as orange bands under UV light after staining with:", "acetocarmine", "ethidium bromide", "safranin", "methylene blue", "B")
b.m("A", OP, "A cuckoo lays its eggs in the nest of a crow, and the crow incubates them as its own. This interaction is called:", "commensalism", "mutualism", "predation", "brood parasitism", "D")
b.m("A", ES, "The correct sequence of the steps of decomposition is:", "leaching → fragmentation → catabolism → mineralisation → humification", "fragmentation → catabolism → leaching → mineralisation → humification", "fragmentation → leaching → catabolism → humification → mineralisation", "catabolism → fragmentation → humification → leaching → mineralisation", "C")
b.m("A", BC, "The term 'biodiversity' was popularised by the sociobiologist:", "Edward Wilson", "Paul Ehrlich", "David Tilman", "Alexander von Humboldt", "A")
b.m("A", MW, "Statins, used for lowering the level of cholesterol in the blood, are obtained from the yeast:", "Trichoderma polysporum", "Monascus purpureus", "Aspergillus niger", "Streptococcus", "B")

# ── SECTION B — VSA ──
b.q("VSA", "B", HR, "What is parturition? Explain how the foetal ejection reflex and the hormone oxytocin bring it about.")
b.q("VSA", "B", PI, "Differentiate between pleiotropy and polygenic inheritance, giving one example of each in human beings.")
b.q("VSA", "B", ES, "Distinguish between a grazing food chain and a detritus food chain. Which of the two carries the larger fraction of energy flow in a forest ecosystem?")
b.q("VSA", "B", BA, "What is biopiracy? Why do countries like India need laws to prevent it? Give one example.")
b.q("VSA", "B", RH, "Why is lactational amenorrhoea considered a natural method of contraception? State one limitation of this method.")

# ── SECTION C — SA ──
b.q("SA", "C", SR, "(a) Why do flowering plants need outbreeding devices?\n(b) Describe any three outbreeding devices that flowering plants have developed to discourage self-pollination.")
b.q("SA", "C", MB, "(a) Why is tRNA called an adapter molecule?\n(b) Describe the process of charging of tRNA and the initiation of translation on the ribosome.")
b.q("SA", "C", EV, "Explain how each of the following provides evidence for evolution:\n(a) fossils found in rocks of different ages,\n(b) homologous organs such as the forelimbs of whales, bats and cheetahs,\n(c) analogous organs such as the wings of a butterfly and a bird.")
b.q("SA", "C", BP, "A recombinant DNA molecule has been prepared in the laboratory. Describe three methods that can be used to introduce it into a host cell. Why must a bacterial cell first be made 'competent' before it can take up such DNA?")
b.q("SA", "C", OP, "(a) Explain mutualism with the help of two examples.\n(b) State Gause's competitive exclusion principle.\n(c) What is resource partitioning? How does it allow similar species to live together?")
b.q("SA", "C", BC, "(a) Name and explain the three levels of biodiversity, with one example of each.\n(b) Explain the 'rivet popper hypothesis' and state what it tells us about the loss of species from an ecosystem.")
b.q("SA", "C", HD, "(a) Draw a labelled diagram of an antibody molecule.\n(b) Why are antibody-mediated and cell-mediated immunity both needed by the body?\n(c) What are interferons?")

# ── SECTION D — CBQ ──
b.q("CBQ", "D", PI, "A man and a woman, both healthy, have a child who suffers from sickle-cell anaemia. A blood test shows that both parents carry one normal allele (Hbᴬ) and one sickle-cell allele (Hbˢ) of the gene for the β-globin chain of haemoglobin.\n(a) Is sickle-cell anaemia controlled by a dominant or a recessive allele? Is it sex-linked or autosomal?\n(b) What is the probability that the next child of this couple will (i) suffer from the disease and (ii) be a carrier? Show the cross.\n(c) Explain the molecular change in the haemoglobin molecule that causes this disease.\nOR\n(c) Why do the red blood cells of an affected person change shape, and how does this harm the person?")
b.q("CBQ", "D", ES, "Students studied a small pond near their school. They found phytoplankton and submerged plants, small animals feeding on them, fish that ate these animals, and a kingfisher that caught the fish. They also noticed that dead leaves and animal remains at the bottom of the pond were slowly broken down.\n(a) Name the producers and the top consumer in this pond ecosystem.\n(b) If the producers trap 20,000 J of energy, how much energy is likely to reach the kingfisher according to the 10 per cent law? Show your steps.\n(c) Why would the pyramid of energy for this pond always be upright?\nOR\n(c) Name two factors that would make the decomposition at the bottom of the pond faster.")

# ── SECTION E — LA ──
b.q("LA", "E", BC, "(a) Explain the species–area relationship described by Alexander von Humboldt. Write its equation and state what the value of Z tells us.\n(b) Describe four major causes of the loss of biodiversity, giving one example of each.\nOR\n(a) Give three reasons — narrowly utilitarian, broadly utilitarian and ethical — for conserving biodiversity.\n(b) What are biodiversity hotspots and sacred groves? How do they help in conservation?\n(c) How does cryopreservation help in ex situ conservation?")
b.q("LA", "E", PI, "(a) Distinguish between Mendelian disorders and chromosomal disorders, giving two examples of each.\n(b) Explain the cause and give two symptoms each of (i) Klinefelter's syndrome and (ii) Turner's syndrome.\nOR\n(a) State the chromosomal theory of inheritance.\n(b) Describe how T. H. Morgan's experiments with Drosophila led to the ideas of linkage and recombination.\n(c) Why was Drosophila a suitable organism for these genetic studies? Give two reasons.")

b.save()
