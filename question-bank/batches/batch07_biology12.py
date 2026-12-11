"""Batch 07 — Class 12 Biology: one more paper's worth (plus spares), weighted to thinner chapters. Run once."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2]))
from mock_bank_add import Batch

b = Batch("biology12")
SR, HR, RH, PI, MB = "Sexual Reproduction in Flowering Plants", "Human Reproduction", "Reproductive Health", "Principles of Inheritance and Variation", "Molecular Basis of Inheritance"
EV, HD, MW, BP, BA = "Evolution", "Human Health and Disease", "Microbes in Human Welfare", "Biotechnology: Principles and Processes", "Biotechnology and its Applications"
OP, ES, BC = "Organisms and Populations", "Ecosystem", "Biodiversity and Conservation"

# ── SECTION A — MCQ ──
b.m("A", HR, "The fluid-filled cavity that develops inside a tertiary follicle and is prominent in a mature Graafian follicle is called the:", "antrum", "blastocoel", "amniotic cavity", "coelom", "A")
b.m("A", HR, "During the luteal phase of the human menstrual cycle, the endometrium is maintained mainly by progesterone secreted by the:", "anterior pituitary", "corpus luteum", "hypothalamus", "adrenal cortex", "B")
b.m("A", RH, "Medical termination of pregnancy (MTP) is considered relatively safe when it is carried out during:", "the third trimester", "the second trimester only", "the first trimester, i.e. up to about 12 weeks of pregnancy", "any stage of pregnancy", "C")
b.m("A", RH, "'Saheli', the oral contraceptive for females developed in India, is:", "a steroidal pill taken every day", "a non-steroidal pill taken once a week", "an injectable given every three months", "an implant placed under the skin", "B")
b.m("A", SR, "In which of the following plants is pollination brought about by water?", "Maize", "Salvia", "Hibiscus", "Vallisneria", "D")
b.m("A", PI, "Phenylketonuria, in which the affected person cannot convert phenylalanine into tyrosine, is inherited as:", "an autosomal recessive trait", "a sex-linked recessive trait", "an autosomal dominant trait", "a Y-linked trait", "A")
b.m("A", MB, "According to the findings of the Human Genome Project, the human chromosome that carries the fewest genes is:", "chromosome 1", "the X chromosome", "the Y chromosome", "chromosome 21", "C")
b.m("A", EV, "Homo erectus, which lived about 1.5 million years ago, had a brain capacity of about:", "650–800 cc", "900 cc", "1400 cc", "1650 cc", "B")
b.m("A", HD, "In human beings, immature lymphocytes develop into antigen-sensitive T-lymphocytes in the:", "spleen", "lymph nodes", "tonsils", "thymus", "D")
b.m("A", MW, "Which of the following is a free-living bacterium that fixes atmospheric nitrogen in the soil and is used as a biofertiliser?", "Rhizobium", "Azotobacter", "Glomus", "Trichoderma", "B")
b.m("A", BP, "The separation and purification of a product after it has been formed in a bioreactor is collectively called:", "downstream processing", "upstream processing", "insertional inactivation", "transformation", "A")
b.m("A", BA, "In 1983, Eli Lilly produced human insulin by making its A and B chains separately in E. coli. The two chains were then joined by creating:", "hydrogen bonds", "peptide bonds", "disulphide bridges", "glycosidic bonds", "C")
b.m("A", OP, "The carrying capacity (K) of a habitat for a population refers to the:", "birth rate of the population", "number of individuals that migrate into the habitat", "intrinsic rate of natural increase (r)", "maximum population size the habitat's resources can support", "D")
b.m("A", ES, "In an ecosystem, the term 'standing crop' refers to the:", "mass of living material present at each trophic level at a particular time", "rate at which organic matter is produced", "total solar energy fixed by plants in one year", "dead organic matter lying on the soil surface", "A")
b.m("A", BC, "According to NCERT, how many biodiversity hotspots cover India's regions of exceptionally high biodiversity?", "Two", "Four", "Three", "Five", "C")
b.m("A", BC, "Which of the following, because of its enormous size and species richness, is often called the 'lungs of the planet'?", "The Western Ghats", "The Sahara desert", "The Siberian taiga", "The Amazon rainforest", "D")
b.m("A", ES, "In a deep lake ecosystem, the main producers are the:", "phytoplankton", "zooplankton", "fishes", "decomposers on the lake bed", "A")

b.ar("A", HR, "The human placenta also acts as an endocrine tissue.", "The placenta produces hormones such as hCG, hPL, oestrogens and progestogens.", "A")
b.ar("A", MW, "Penicillin was the first antibiotic to be discovered, by Alexander Fleming.", "Penicillin is produced by the bacterium Streptococcus.", "C")
b.ar("A", BA, "The Bt toxin protein kills the bacterium Bacillus thuringiensis that produces it.", "In the bacterium, the Bt toxin is present as an inactive protoxin.", "D")
b.ar("A", OP, "Many plants of hot deserts open their stomata only at night and keep them closed during the day.", "Desert plants have a thick cuticle on the surface of their leaves.", "B")

# ── SECTION B — VSA ──
b.q("VSA", "B", HR, "What is the acrosome of a human sperm? Explain its role during fertilisation.")
b.q("VSA", "B", MW, "Name the microorganism from which each of the following is obtained, and state one medical use of each:\n(a) Cyclosporin A\n(b) Statins")
b.q("VSA", "B", BP, "Why are restriction endonucleases called 'molecular scissors'? What are 'sticky ends' and why are they useful when joining DNA from two different sources?")
b.q("VSA", "B", ES, "What is a trophic level? Using the 10 per cent law, explain why food chains in nature rarely have more than four or five trophic levels.")
b.q("VSA", "B", BC, "What are sacred groves? Name any two regions of India where they are found and state how they help in conserving biodiversity.")
b.q("VSA", "B", PI, "What is a test cross? Explain how a test cross can show whether a tall pea plant is homozygous (TT) or heterozygous (Tt).")

# ── SECTION C — SA ──
b.q("SA", "C", HR, "Describe the menstrual, follicular, ovulatory and luteal phases of the human menstrual cycle. Name the hormone that is mainly responsible for the events of each phase.")
b.q("SA", "C", RH, "(a) Give any three reasons for the rapid growth of the population of India in the last century.\n(b) Suggest any three measures that can help to stabilise the population.")
b.q("SA", "C", MB, "(a) Describe the structure of a nucleosome. What forms its core and how is the DNA arranged around it?\n(b) Distinguish between euchromatin and heterochromatin. Which of the two is transcriptionally active?")
b.q("SA", "C", PI, "Explain the mechanism of sex determination in (a) human beings, (b) birds and (c) honey bees. In which of these does the female decide the sex of the offspring?")
b.q("SA", "C", MW, "Explain the role of microbes in each of the following:\n(a) making the dough for bread and idli rise\n(b) the preparation of 'toddy' from palm sap\n(c) the production of whisky and brandy, and how they differ from wine and beer in their alcohol content.")
b.q("SA", "C", BA, "(a) How does the Bt toxin, which is harmless as a protoxin in the bacterium, kill the larvae of insects that eat Bt cotton leaves?\n(b) Name the cry genes that control (i) cotton bollworms and (ii) corn borer.")
b.q("SA", "C", OP, "(a) What is an age pyramid of a population? Name its three age groups.\n(b) Draw the shapes of the age pyramids of an expanding, a stable and a declining population, and state what each shape tells us about the future of the population.")
b.q("SA", "C", HD, "(a) Distinguish between innate immunity and acquired immunity.\n(b) Why is the secondary immune response to a pathogen faster and stronger than the primary response?\n(c) Name the two types of lymphocytes responsible for acquired immunity.")

# ── SECTION D — CASE STUDY ──
b.q("CBQ", "D", BC, "A team of ecologists counted the number of bird species in forest patches of different sizes in a hill region. They found that bigger patches had more species, but the increase was not proportional: doubling the area added only a few new species. When they plotted the logarithm of the number of species against the logarithm of the area, they obtained a straight line.\n(a) Write the equation that relates species richness (S) to area (A) in its logarithmic form, and explain the term Z.\n(b) Which scientist first described this relationship? What is the usual range of Z for small regions?\n(c) Why is the value of Z much higher (0.6 to 1.2) when very large areas such as whole continents are compared?\nOR\n(c) Using this relationship, explain why cutting a large forest into small isolated patches leads to the loss of species.")
b.q("CBQ", "D", HR, "During a routine check-up, a doctor told a pregnant woman that her baby's heart had formed by the end of the first month, that its limbs and digits had developed by the end of the second month, and that most of its major organ systems would be in place by the end of the first trimester. She added that at the end of about nine months, signals from the fully developed foetus and the placenta would start mild uterine contractions leading to the birth of the baby.\n(a) Name the structure that connects the foetus to the placenta, and state two functions of the placenta.\n(b) Name the hormone released by the maternal pituitary that causes strong uterine contractions during parturition. What is the 'foetal ejection reflex'?\n(c) In which month of pregnancy are the first movements of the foetus usually observed, and when does hair appear on its head?\nOR\n(c) What is colostrum? Why is breastfeeding during the first few months recommended for the newborn?")
b.q("CBQ", "D", MW, "A vegetable farmer stopped spraying chemical pesticides on his fields. Instead, he released ladybirds and dragonflies, added the fungus Trichoderma to the soil, and sprayed a preparation of Nucleopolyhedrovirus (a baculovirus) on his crop. Within two seasons, his crop was healthy and the number of beneficial insects in the field had increased.\n(a) What is biological control of pests? Name the pests controlled by ladybirds and dragonflies respectively.\n(b) Why are baculoviruses considered ideal for an integrated pest management programme?\n(c) How does Trichoderma help to protect the crop?\nOR\n(c) Why does an organic farmer aim to keep pests at manageable levels rather than eliminate them completely?")

# ── SECTION E — LA ──
b.q("LA", "E", SR, "(a) Draw a labelled diagram of a typical anatropous ovule.\n(b) Describe any three devices that flowering plants have developed to discourage self-pollination and encourage cross-pollination.\n(c) What is apomixis? Why is it of interest to hybrid seed producers?\nOR\n(a) Describe the structure of a mature pollen grain, including its wall layers and cells.\n(b) What is meant by pollen–pistil interaction?\n(c) Explain the steps of emasculation and bagging in an artificial hybridisation programme, and state why they are needed.")
b.q("LA", "E", MB, "(a) Describe the experiment of Meselson and Stahl, explaining how the DNA of E. coli grown in ¹⁵N medium and then transferred to ¹⁴N medium behaved after one and after two generations.\n(b) What conclusion did they draw about the mode of DNA replication?\nOR\n(a) List the salient features of the double-helix model of DNA proposed by Watson and Crick.\n(b) A double-stranded DNA segment has 3000 base pairs, and 30% of its bases are adenine. Calculate the number of cytosine bases in the segment, showing your working.")
b.q("LA", "E", BP, "(a) Explain the role of each of the following features of a cloning vector: (i) origin of replication, (ii) selectable marker, (iii) cloning sites.\n(b) How has the tumour-inducing (Ti) plasmid of Agrobacterium tumefaciens been modified to serve as a vector for plant cells?\nOR\n(a) Why must a host cell be made 'competent' before it can take up recombinant DNA? Describe how bacterial cells are made competent using calcium ions and heat shock.\n(b) Describe the methods of micro-injection and biolistics (gene gun) for introducing foreign DNA into host cells.")
b.q("LA", "E", HD, "(a) For each of typhoid, pneumonia and ascariasis, name the pathogen, one symptom and the mode of transmission.\n(b) Name the test used to confirm typhoid fever.\nOR\n(a) Draw a labelled diagram of an antibody molecule.\n(b) Distinguish between active immunity and passive immunity, giving one example of each.\n(c) Why are vaccines prepared from inactivated or weakened pathogens rather than live, active ones?")

b.save()
