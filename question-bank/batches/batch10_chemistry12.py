"""Batch 10 — Class 12 Chemistry: one more paper's worth (plus spares), spread over all chapters. Run once."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2]))
from mock_bank_add import Batch

b = Batch("chemistry12")
SO, EL, KI, DF, CO = "Solutions", "Electrochemistry", "Chemical Kinetics", "The d- and f-Block Elements", "Coordination Compounds"
HA, AL, AK, AM, BI = "Haloalkanes and Haloarenes", "Alcohols, Phenols and Ethers", "Aldehydes, Ketones and Carboxylic Acids", "Amines", "Biomolecules"

# ── SECTION A — MCQ ──
b.m("A", SO, "Assuming complete dissociation, the van't Hoff factor of K₄[Fe(CN)₆] in dilute aqueous solution is:", "4", "2", "5", "6", "C")
b.m("A", EL, "The limiting molar conductivity of an electrolyte can be obtained by extrapolating the graph of Λm against √c to zero concentration only for:", "weak electrolytes only", "non-electrolytes", "all electrolytes equally", "strong electrolytes", "D")
b.m("A", KI, "The half-life of a first-order reaction is 30 minutes. The time taken for 75% of the reactant to be used up is:", "30 minutes", "45 minutes", "60 minutes", "90 minutes", "C")
b.m("A", DF, "Because of the lanthanoid contraction, almost identical atomic radii are shown by the pair:", "Zr and Hf", "Ti and Zr", "Ni and Pd", "Sc and Y", "A")
b.m("A", CO, "The IUPAC name of K₃[Fe(CN)₆] is:", "potassium hexacyanidoferrate(II)", "potassium ferricyanide(II)", "hexacyanidoiron(III) potassium", "potassium hexacyanidoferrate(III)", "D")
b.m("A", HA, "Which of the following aryl halides is replaced most easily by –OH on warming with aqueous NaOH?", "Chlorobenzene", "4-Chlorotoluene", "3-Nitrochlorobenzene", "2,4-Dinitrochlorobenzene", "D")
b.m("A", AL, "When phenol is treated with bromine water, the white precipitate formed is of:", "2-bromophenol", "2,4,6-tribromophenol", "4-bromophenol", "bromobenzene", "B")
b.m("A", AK, "Which of the following reagents can be used to distinguish ethanal from propanone?", "Tollens' reagent", "Iodine and sodium hydroxide", "2,4-Dinitrophenylhydrazine", "Sodium hydrogensulphite", "A")
b.m("A", AM, "Which of the following amines does not react with Hinsberg's reagent (benzenesulphonyl chloride)?", "CH₃NH₂", "(CH₃)₂NH", "(CH₃)₃N", "C₆H₅NH₂", "C")
b.m("A", BI, "Deficiency of which vitamin causes scurvy, with bleeding gums?", "Vitamin C", "Vitamin D", "Vitamin A", "Vitamin K", "A")
b.m("A", BI, "In a disaccharide such as sucrose, the two monosaccharide units are joined by a:", "peptide linkage", "glycosidic linkage", "ester linkage", "hydrogen bond", "B")

b.ar("A", KI, "The rate of most chemical reactions increases when the temperature is raised.", "On raising the temperature, the fraction of molecules having energy equal to or greater than the activation energy increases.", "A")
b.ar("A", DF, "Salts containing Cu²⁺ ions are colourless in aqueous solution.", "The Cu²⁺ ion has one unpaired electron in its 3d orbitals.", "D")
b.ar("A", AL, "Ethanol mixes with water in all proportions.", "Ethanol is a primary alcohol.", "B")

# ── SECTION B — VSA ──
b.q("VSA", "B", SO, "State Henry's law. Why do deep-sea divers use air diluted with helium in their cylinders?")
b.q("VSA", "B", EL, "The standard emf of the cell Zn | Zn²⁺ || Cu²⁺ | Cu is 1.10 V. Calculate the standard Gibbs energy change for the cell reaction. (F = 96500 C mol⁻¹)")
b.q("VSA", "B", KI, "For the reaction 2NO + O₂ → 2NO₂, the rate law is rate = k[NO]²[O₂]. What is the overall order of the reaction? How will the rate change if the concentration of NO alone is doubled?")
b.q("VSA", "B", CO, "Using valence bond theory, predict the hybridisation, shape and magnetic behaviour of the complex ion [Ni(CN)₄]²⁻. (Atomic number of Ni = 28)")
b.q("VSA", "B", AM, "How is aniline converted into benzenediazonium chloride? Write the chemical equation and state the condition of temperature needed.")

# ── SECTION C — SA ──
b.q("SA", "C", SO, "18 g of glucose (molar mass 180 g mol⁻¹) is dissolved in 500 g of water. Calculate\n(a) the molality of the solution,\n(b) the boiling point of the solution,\n(c) the freezing point of the solution.\n(Kb of water = 0.52 K kg mol⁻¹, Kf of water = 1.86 K kg mol⁻¹)")
b.q("SA", "C", EL, "For the cell Zn | Zn²⁺(0.01 M) || Cu²⁺(0.1 M) | Cu at 298 K:\n(a) write the reactions at the anode and at the cathode,\n(b) calculate the emf of the cell. (E°cell = 1.10 V; take 2.303RT/F = 0.059 V)")
b.q("SA", "C", KI, "A compound X decomposes by first-order kinetics with a rate constant of 6.93 × 10⁻³ s⁻¹. Calculate\n(a) its half-life,\n(b) the time needed for 87.5% of X to decompose,\n(c) the fraction of X left after 200 s.")
b.q("SA", "C", DF, "Explain the following:\n(a) Transition metals form a large number of complex compounds.\n(b) Transition metals and their compounds are often good catalysts.\n(c) The actinoid contraction is greater from element to element than the lanthanoid contraction.")
b.q("SA", "C", CO, "On the basis of crystal field theory, explain why [Co(NH₃)₆]³⁺ is diamagnetic while [CoF₆]³⁻ is paramagnetic. Write the electronic configuration of the d-electrons (in t₂g and eg) in each case. (Atomic number of Co = 27)")
b.q("SA", "C", HA, "(a) Write the mechanism of the reaction of chloromethane with aqueous hydroxide ions by the SN2 pathway.\n(b) Why does an SN2 reaction at a chiral carbon lead to inversion of configuration?\n(c) Why do tertiary alkyl halides hardly react by the SN2 mechanism?")
b.q("SA", "C", AK, "Write the chemical equation for each of the following reactions:\n(a) Rosenmund reduction\n(b) Clemmensen reduction\n(c) Hell–Volhard–Zelinsky reaction")

# ── SECTION D — CASE STUDY ──
b.q("CBQ", "D", BI, "When an egg is boiled, the clear, runny egg white turns into a white solid. Egg white is mostly the protein albumin. A protein is made of long chains of α-amino acids joined together, and the chain folds into a definite three-dimensional shape that is held by hydrogen bonds and other weak forces. Heat, or a change in pH, can upset this shape.\n(a) What is meant by denaturation of a protein? Which level of protein structure is not affected by it?\n(b) What are essential amino acids? Name two of them.\n(c) What is a peptide bond? How many peptide bonds are present in a tripeptide?\nOR\n(c) Amino acids behave like salts rather than simple amines or carboxylic acids. Explain with the help of the zwitterion structure of glycine.")
b.q("CBQ", "D", AM, "Brightly coloured azo dyes are made from aromatic diazonium salts. These salts are prepared from aromatic primary amines at low temperature and are used at once, because they slowly decompose when warmed. Arenediazonium salts are more stable than alkanediazonium salts. Besides coupling to form dyes, the diazonium group can be replaced by many other groups such as –I, –F, –CN and –OH.\n(a) Why are arenediazonium salts more stable than alkanediazonium salts?\n(b) Write the equation for the coupling reaction of benzenediazonium chloride with phenol in alkaline medium and name the product.\n(c) How will you convert benzenediazonium chloride into iodobenzene? Write the equation.\nOR\n(c) Why can aniline not be prepared by the Gabriel phthalimide synthesis?")

# ── SECTION E — LA ──
b.q("LA", "E", EL, "(a) Define molar conductivity. How does it change with dilution for a strong electrolyte and for a weak electrolyte? Give reasons.\n(b) The conductivity of a 0.025 M solution of an electrolyte is 2.5 × 10⁻³ S cm⁻¹. Calculate its molar conductivity.\n(c) State Kohlrausch's law of independent migration of ions.\nOR\n(a) A current of 2 A is passed through a solution of copper sulphate for 965 seconds. Calculate the mass of copper deposited at the cathode. (Cu = 63.5 g mol⁻¹, F = 96500 C mol⁻¹)\n(b) Write the products formed at the anode and at the cathode on electrolysis of aqueous sodium chloride.\n(c) Write the overall reaction that takes place when a lead storage battery is being used.")
b.q("LA", "E", AL, "(a) Write the mechanism of the acid-catalysed dehydration of ethanol to ethene at 443 K.\n(b) Write the chemical equations for (i) the Reimer–Tiemann reaction and (ii) Kolbe's reaction.\nOR\n(a) Explain, with equations, why tert-butyl methyl ether is prepared by the Williamson synthesis from sodium tert-butoxide and methyl bromide, and not from sodium methoxide and tert-butyl bromide.\n(b) Give a chemical test to distinguish between phenol and ethanol.\n(c) Why is phenol more acidic than ethanol?")
b.q("LA", "E", AK, "(a) Arrange the following in increasing order of acid strength and give a reason: CH₃COOH, ClCH₂COOH, FCH₂COOH, Cl₂CHCOOH.\n(b) Write the chemical equations for (i) the aldol condensation of ethanal and (ii) the Cannizzaro reaction of methanal.\nOR\n(a) A compound A with molecular formula C₃H₆O gives a yellow precipitate with iodine and sodium hydroxide but does not reduce Tollens' reagent. Identify A and write the equation for the iodoform reaction.\n(b) Why does a carboxylic acid not give the characteristic reactions of the carbonyl group?\n(c) How will you convert benzoic acid into benzamide?")

b.save()
