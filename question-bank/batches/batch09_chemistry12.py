"""Batch 09 — Class 12 Chemistry: one more paper's worth (plus spares), spread over all chapters. Run once."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2]))
from mock_bank_add import Batch

b = Batch("chemistry12")
SO, EL, KI, DF, CO = "Solutions", "Electrochemistry", "Chemical Kinetics", "The d- and f-Block Elements", "Coordination Compounds"
HA, AL, AK, AM, BI = "Haloalkanes and Haloarenes", "Alcohols, Phenols and Ethers", "Aldehydes, Ketones and Carboxylic Acids", "Amines", "Biomolecules"

# ── SECTION A — MCQ ──
b.m("A", EL, "The number of faradays needed to reduce one mole of Cr₂O₇²⁻ ions to Cr³⁺ ions is:", "6", "3", "2", "1", "A")
b.m("A", DF, "Which of the following ions is colourless in aqueous solution?", "Sc³⁺", "Ti³⁺", "V³⁺", "Cr³⁺", "A")
b.m("A", AK, "Which of the following gives a yellow precipitate of iodoform when warmed with iodine and sodium hydroxide?", "Propanone", "Propanal", "Benzaldehyde", "Pentan-3-one", "A")
b.m("A", HA, "Which of the following bromides reacts fastest by the SN1 mechanism?", "(CH₃)₃CBr", "CH₃Br", "CH₃CH₂Br", "(CH₃)₂CHBr", "A")
b.m("A", EL, "The molar conductivity of a weak electrolyte rises steeply on dilution mainly because:", "the number of ions per unit volume increases", "its degree of dissociation increases", "the ions become heavier", "the viscosity of the solution increases", "B")
b.m("A", DF, "As a result of the lanthanoid contraction, the following pair of elements have almost the same atomic radii:", "Sc and Y", "Zr and Hf", "Ti and Zr", "Fe and Co", "B")
b.m("A", CO, "The number of geometrical isomers possible for the square planar complex [Pt(NH₃)₂Cl₂] is:", "1", "2", "3", "4", "B")
b.m("A", AM, "Which of the following gives a foul-smelling isocyanide when warmed with chloroform and alcoholic KOH?", "N-Methylaniline", "Aniline", "N,N-Dimethylaniline", "Triethylamine", "B")
b.m("A", SO, "Assuming complete dissociation, the van't Hoff factor for potassium sulphate (K₂SO₄) is:", "1", "2", "3", "4", "C")
b.m("A", KI, "For a first-order reaction, the time needed for 99.9% completion is approximately how many times its half-life?", "2", "5", "10", "100", "C")
b.m("A", AL, "Which of the following is the strongest acid?", "Phenol", "4-Methylphenol", "4-Nitrophenol", "Ethanol", "C")
b.m("A", SO, "Which of the following 0.1 m aqueous solutions has the highest boiling point?", "Glucose", "Sodium chloride", "Calcium chloride", "Aluminium sulphate", "D")
b.m("A", KI, "The unit of the rate constant of a zero-order reaction is:", "s⁻¹", "L mol⁻¹ s⁻¹", "L² mol⁻² s⁻¹", "mol L⁻¹ s⁻¹", "D")
b.m("A", CO, "The IUPAC name of [Co(NH₃)₄Cl₂]Cl is:", "tetraamminedichloridocobalt(II) chloride", "dichloridotetraamminecobalt(III) chloride", "tetraamminecobalt(III) dichloride chloride", "tetraamminedichloridocobalt(III) chloride", "D")
b.m("A", BI, "In sucrose and maltose, the two monosaccharide units are joined by a:", "peptide linkage", "phosphodiester linkage", "hydrogen bond", "glycosidic linkage", "D")

# ── SECTION B — VSA ──
b.q("VSA", "B", SO, "A solution is made by dissolving 23 g of ethanol (C₂H₅OH) in 36 g of water. Calculate the mole fraction of ethanol in the solution. (Molar masses: C₂H₅OH = 46 g mol⁻¹, H₂O = 18 g mol⁻¹)")
b.q("VSA", "B", KI, "A reaction is second order with respect to a reactant A. How will its rate change if the concentration of A is (a) tripled, (b) halved?")
b.q("VSA", "B", DF, "Calculate the spin-only magnetic moment of the Fe²⁺ ion (atomic number of Fe = 26). Why is Mn²⁺ more stable than Fe²⁺ towards oxidation to the +3 state?")
b.q("VSA", "B", AM, "Give reasons: (a) Aniline is a weaker base than methylamine. (b) An aqueous solution of methylamine precipitates hydrated ferric oxide from ferric chloride solution.")
b.q("VSA", "B", BI, "What is the difference between a nucleoside and a nucleotide? Name the sugar present in DNA.")

# ── SECTION C — SA ──
b.q("SA", "C", SO, "1.8 g of glucose (C₆H₁₂O₆, molar mass 180 g mol⁻¹) is dissolved in 100 g of water. Calculate the elevation in boiling point and the boiling point of the solution. (Kb for water = 0.52 K kg mol⁻¹; boiling point of water = 373.15 K) Why does the molar mass of acetic acid in benzene, found from a colligative property, come out higher than expected?")
b.q("SA", "C", EL, "Calculate the emf of the cell Zn | Zn²⁺(0.01 M) || Cu²⁺(0.1 M) | Cu at 298 K, given E°cell = 1.10 V. Also calculate the standard Gibbs energy change for the cell reaction. (1 F = 96500 C mol⁻¹)")
b.q("SA", "C", KI, "The rate constant of a first-order reaction is 6.93 × 10⁻³ s⁻¹. Calculate\n(a) its half-life,\n(b) the time required for 90% of the reactant to be used up. (log 10 = 1)")
b.q("SA", "C", CO, "Using valence bond theory, explain the hybridisation, the shape and the magnetic behaviour of the complex ion [CoF₆]³⁻. (Atomic number of Co = 27) Is it an inner orbital or an outer orbital complex?")
b.q("SA", "C", HA, "Give reasons:\n(a) Haloarenes are much less reactive than haloalkanes towards nucleophilic substitution.\n(b) The dipole moment of chlorobenzene is lower than that of cyclohexyl chloride.\n(c) Grignard reagents must be prepared under strictly anhydrous conditions.")
b.q("SA", "C", AL, "Write the chemical equations for the following:\n(a) Reimer–Tiemann reaction of phenol\n(b) Preparation of ethoxyethane by Williamson synthesis\n(c) Dehydration of ethanol with concentrated sulphuric acid at 443 K")
b.q("SA", "C", AK, "Give one simple chemical test to distinguish between each of the following pairs:\n(a) propanal and propanone\n(b) benzoic acid and phenol\n(c) ethanal and benzaldehyde")
b.q("SA", "C", BI, "(a) What is meant by the denaturation of a protein? Give one everyday example.\n(b) Distinguish between fibrous and globular proteins, giving one example of each.\n(c) What are essential amino acids?")

# ── SECTION D — CBQ ──
b.q("CBQ", "D", AK, "Aldehydes and ketones both contain the carbonyl group. The carbon atom of this group carries a partial positive charge, so these compounds undergo nucleophilic addition reactions, for example with HCN and with ammonia derivatives such as hydroxylamine. Aldehydes are generally more reactive than ketones in these reactions. Aldehydes that have no α-hydrogen atom undergo a different reaction, called the Cannizzaro reaction, with concentrated alkali.\n(a) Give two reasons why aldehydes are more reactive than ketones towards nucleophilic addition.\n(b) Arrange HCHO, CH₃CHO and CH₃COCH₃ in increasing order of reactivity towards HCN.\n(c) Write the structure of the product formed when propanone reacts with hydroxylamine (NH₂OH).\nOR\n(c) Write the equation for the Cannizzaro reaction of methanal with concentrated NaOH.")
b.q("CBQ", "D", EL, "A hydrogen–oxygen fuel cell was used to provide electricity and drinking water on board spacecraft. Hydrogen and oxygen are bubbled through porous carbon electrodes into a concentrated aqueous NaOH solution, and the chemical energy of combustion is converted directly into electrical energy. Electrolysis, on the other hand, uses electrical energy to bring about chemical change, for example in the extraction of aluminium from Al³⁺ ions.\n(a) Write the reactions taking place at the anode and at the cathode of the H₂–O₂ fuel cell.\n(b) Give two advantages of fuel cells over thermal power plants.\n(c) How many coulombs of electricity are needed to deposit 2.7 g of aluminium from Al³⁺ ions? (Al = 27 g mol⁻¹, 1 F = 96500 C mol⁻¹)\nOR\n(c) State Kohlrausch's law of independent migration of ions and give one of its applications.")
b.q("CBQ", "D", SO, "In hospitals, a 0.9% (mass/volume) sodium chloride solution, called normal saline, is given through a drip to patients. It is chosen because it has the same osmotic pressure as the fluid inside red blood cells. If a solution of different concentration were used, the cells could swell or shrink. In coastal areas, sea water is made drinkable by applying a pressure larger than its osmotic pressure.\n(a) What are isotonic solutions?\n(b) Calculate the osmotic pressure of a 0.1 M glucose solution at 300 K. (R = 0.0821 L atm K⁻¹ mol⁻¹)\n(c) What will happen to red blood cells placed in a 0.5% NaCl solution? Explain.\nOR\n(c) Name the process used to make sea water drinkable and state the main property of the membrane used.")

# ── SECTION E — LA ──
b.q("LA", "E", KI, "(a) Derive the integrated rate equation for a first-order reaction and show that its half-life is independent of the initial concentration.\n(b) The rate constant of a reaction becomes three times when the temperature is raised from 290 K to 300 K. Calculate the activation energy of the reaction. (R = 8.314 J K⁻¹ mol⁻¹, log 3 = 0.4771)\nOR\n(a) What is a pseudo first-order reaction? Give one example.\n(b) For a zero-order reaction, derive the expression for its half-life.\n(c) Explain the effect of a catalyst on the activation energy and on the equilibrium of a reaction.")
b.q("LA", "E", DF, "(a) Explain the following with reasons:\n(i) Transition metals show variable oxidation states.\n(ii) Most transition metal ions are coloured.\n(iii) Transition metals and their compounds act as good catalysts.\n(b) What is the lanthanoid contraction? Write two of its consequences.\nOR\n(a) Compare the lanthanoid and actinoid series with respect to electronic configuration, range of oxidation states and chemical reactivity.\n(b) Why is the +3 oxidation state the most common among the lanthanoids?\n(c) Why do transition metals form interstitial compounds? Give one property of such compounds.")
b.q("LA", "E", AM, "(a) How will you bring about the following conversions? Write the equations.\n(i) Benzene to aniline\n(ii) Aniline to benzenediazonium chloride\n(iii) Benzenediazonium chloride to phenol\n(b) How does Hinsberg's reagent help to distinguish between primary, secondary and tertiary amines?\nOR\n(a) Give reasons:\n(i) Aniline does not undergo the Friedel–Crafts reaction.\n(ii) Aromatic primary amines cannot be prepared by Gabriel phthalimide synthesis.\n(b) Write the equations for the Hoffmann bromamide degradation of ethanamide and the coupling of benzenediazonium chloride with phenol.")
b.q("LA", "E", HA, "(a) Explain the SN1 and SN2 mechanisms of nucleophilic substitution, stating the order of each reaction and its stereochemical result.\n(b) Which compound in each pair reacts faster by SN2: (i) CH₃Br or CH₃I, (ii) 1-bromobutane or 2-bromobutane? Give reasons.\nOR\n(a) What are enantiomers? Explain why 2-chlorobutane is optically active but 1-chlorobutane is not.\n(b) Write the equations for the Wurtz–Fittig reaction and the Sandmeyer reaction.")

b.save()
