"""Batch 07 — Class 12 Chemistry: one more paper's worth (plus spares), weighted to thinner chapters. Run once."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2]))
from mock_bank_add import Batch

b = Batch("chemistry12")
SO, EL, KI, DF, CO = "Solutions", "Electrochemistry", "Chemical Kinetics", "The d- and f-Block Elements", "Coordination Compounds"
HA, AL, AK, AM, BI = "Haloalkanes and Haloarenes", "Alcohols, Phenols and Ethers", "Aldehydes, Ketones and Carboxylic Acids", "Amines", "Biomolecules"

# ── SECTION A — MCQ ──
b.m("A", HA, "Among the following methyl halides, the one with the highest boiling point is:", "CH₃F", "CH₃Cl", "CH₃I", "CH₃Br", "C")
b.m("A", HA, "When chlorobenzene is treated with chlorine in the presence of anhydrous FeCl₃, the main product is:", "a mixture of 1,2-dichlorobenzene and 1,4-dichlorobenzene", "1,3-dichlorobenzene only", "benzyl chloride", "benzene hexachloride", "A")
b.m("A", HA, "Which of the following haloalkanes is optically active?", "1-Chlorobutane", "2-Chloropropane", "2-Chloro-2-methylpropane", "2-Chlorobutane", "D")
b.m("A", DF, "The number of unpaired electrons in a gaseous V³⁺ ion (atomic number of V = 23) is:", "3", "2", "1", "0", "B")
b.m("A", DF, "When sulphur dioxide gas is bubbled through an acidified solution of potassium dichromate, the colour of the solution changes from orange to:", "yellow", "purple", "colourless", "green", "D")
b.m("A", CO, "Which of the following complex ions can show geometrical (cis-trans) isomerism?", "[Co(NH₃)₄Cl₂]⁺", "[Co(NH₃)₆]³⁺", "[Ni(CO)₄]", "[Zn(NH₃)₄]²⁺", "A")
b.m("A", CO, "The hybridisation of the central metal ion in the outer orbital complex [CoF₆]³⁻ is:", "sp³", "dsp²", "d²sp³", "sp³d²", "D")
b.m("A", AL, "When ethanol is heated with concentrated sulphuric acid at 413 K, the main product is:", "ethene", "ethoxyethane", "ethanal", "ethanoic acid", "B")
b.m("A", AL, "A primary alcohol can be oxidised to an aldehyde, without further oxidation to a carboxylic acid, by using:", "acidified potassium permanganate", "concentrated nitric acid", "pyridinium chlorochromate (PCC)", "excess acidified potassium dichromate", "C")
b.m("A", AK, "The addition of hydrogen cyanide to ethanal to form a cyanohydrin is an example of:", "electrophilic addition", "nucleophilic substitution", "electrophilic substitution", "nucleophilic addition", "D")
b.m("A", AM, "Aniline reacts with nitrous acid (NaNO₂ + HCl) at 273–278 K to form:", "a diazonium salt", "phenol directly", "nitrobenzene", "a secondary amine", "A")
b.m("A", BI, "Which of the following monosaccharides is a ketohexose?", "Glucose", "Galactose", "Fructose", "Ribose", "C")
b.m("A", SO, "A 0.2 M aqueous solution of glucose is isotonic with an aqueous solution of sodium chloride (assume complete dissociation) of concentration:", "0.1 M", "0.2 M", "0.4 M", "0.05 M", "A")
b.m("A", EL, "Given E°(Cu²⁺/Cu) = +0.34 V and E°(Ag⁺/Ag) = +0.80 V, the standard emf of the cell Cu | Cu²⁺ || Ag⁺ | Ag is:", "1.14 V", "0.46 V", "1.26 V", "−0.46 V", "B")
b.m("A", KI, "The rate constant of a first order reaction is 0.0231 min⁻¹. The time taken for the concentration of the reactant to fall to one-eighth of its initial value is: (Use log 2 = 0.3010)", "30 min", "60 min", "90 min", "120 min", "C")

b.ar("A", CO, "The complex ion [Fe(CN)₆]⁴⁻ is diamagnetic.", "The cyanide ion is a weak field ligand.", "C")
b.ar("A", AL, "Ethers have higher boiling points than the alcohols isomeric with them.", "Alcohol molecules are associated through intermolecular hydrogen bonding.", "D")
b.ar("A", BI, "Sucrose is a non-reducing sugar.", "Sucrose on hydrolysis gives an equimolar mixture of D-glucose and D-fructose.", "B")

# ── SECTION B — VSA ──
b.q("VSA", "B", HA, "What is a racemic mixture? Why is it optically inactive? Name the process by which an optically active compound is converted into a racemic mixture.")
b.q("VSA", "B", DF, "Calculate the spin-only magnetic moment of the Cr³⁺ ion (atomic number of Cr = 24). Why is Cr³⁺ comparatively stable in aqueous solution?")
b.q("VSA", "B", CO, "Write the formulae of the following coordination compounds and state the coordination number of the central metal in each:\n(a) Tetraamminediaquacobalt(III) chloride\n(b) Potassium tetrahydroxidozincate(II)")
b.q("VSA", "B", KI, "The rate law for the reaction A + B → products is: rate = k[A][B]².\n(a) What is the overall order of the reaction?\n(b) How will the rate change if the concentration of B is tripled while that of A is kept constant?\n(c) Write the unit of k.")
b.q("VSA", "B", SO, "8 g of sodium hydroxide (molar mass 40 g mol⁻¹) is dissolved in water and the volume is made up to 250 mL. Calculate the molarity of the solution. What mass of NaOH would be needed to make 500 mL of a 0.5 M solution?")
b.q("VSA", "B", AM, "Arrange the following in increasing order of their basic strength in aqueous solution and give a reason for the position of the tertiary amine:\nNH₃, C₂H₅NH₂, (C₂H₅)₂NH, (C₂H₅)₃N")

# ── SECTION C — SA ──
b.q("SA", "C", EL, "For the cell Mg | Mg²⁺(0.01 M) || Ag⁺(0.1 M) | Ag at 298 K:\n(a) Write the cell reaction.\n(b) Calculate the emf of the cell.\n(c) Calculate the standard Gibbs energy change of the cell reaction.\nGiven: E°(Mg²⁺/Mg) = −2.37 V, E°(Ag⁺/Ag) = +0.80 V, F = 96500 C mol⁻¹.")
b.q("SA", "C", KI, "A zero order reaction has a rate constant of 0.01 mol L⁻¹ min⁻¹ and the initial concentration of the reactant is 0.5 mol L⁻¹.\n(a) How long will it take for the concentration to fall to 0.2 mol L⁻¹?\n(b) Calculate the half-life of the reaction.\n(c) Give one example of a zero order reaction.")
b.q("SA", "C", HA, "Explain the following reactions, giving one chemical equation for each:\n(a) Wurtz reaction\n(b) Fittig reaction\n(c) Swarts reaction")
b.q("SA", "C", AL, "Write the chemical equations for the preparation of:\n(a) phenol from chlorobenzene (Dow's process),\n(b) ethanol from ethanal by catalytic hydrogenation,\n(c) 2-methylpropan-2-ol from propanone using methylmagnesium bromide.")
b.q("SA", "C", DF, "(a) What is meant by lanthanoid contraction?\n(b) State two consequences of lanthanoid contraction.\n(c) Why is Ce⁴⁺ a good oxidising agent in aqueous solution?")
b.q("SA", "C", BI, "(a) What is the difference between a nucleoside and a nucleotide?\n(b) Name the linkage that joins nucleotides in a nucleic acid chain.\n(c) In DNA, which base pairs with guanine, and how many hydrogen bonds hold this pair together?")
b.q("SA", "C", AK, "Write the chemical equations for the following:\n(a) Rosenmund reduction of benzoyl chloride\n(b) Stephen reaction of ethanenitrile\n(c) Decarboxylation of sodium ethanoate by heating with soda lime")

# ── SECTION D — CASE STUDY ──
b.q("CBQ", "D", CO, "Coordination compounds play important roles in living systems and in medicine. Chlorophyll, the green pigment of plants, and vitamin B₁₂ are both coordination compounds. EDTA, a chelating ligand, is used to remove poisonous lead from the body, and cisplatin, cis-[Pt(NH₃)₂Cl₂], is used in the treatment of some cancers.\n(a) Name the metal present in chlorophyll and in vitamin B₁₂.\n(b) What is a chelating ligand? Why can EDTA be used to treat lead poisoning?\n(c) Write the IUPAC name of cisplatin. Which type of isomerism is shown by [Pt(NH₃)₂Cl₂]?\nOR\n(c) [Ni(CN)₄]²⁻ is diamagnetic whereas [NiCl₄]²⁻ is paramagnetic. Explain using valence bond theory.")
b.q("CBQ", "D", HA, "Chloroform (CHCl₃) was once used as an anaesthetic during surgery. Today it is stored in dark brown bottles that are filled to the brim, because in air and sunlight it is slowly oxidised to the highly poisonous gas phosgene. DDT, a chlorinated insecticide that was widely sprayed to control mosquitoes, has been banned in many countries because it is not easily broken down and builds up in the fatty tissues of animals.\n(a) Write the chemical equation for the oxidation of chloroform in air and light.\n(b) Why is a small amount of ethanol added to stored chloroform?\n(c) Give the IUPAC name of chloroform, and state one reason why DDT is harmful to the environment.\nOR\n(c) What happens when chloroform is warmed with aniline and alcoholic potassium hydroxide? Name the reaction and write the equation.")

# ── SECTION E — LA ──
b.q("LA", "E", AL, "(a) An organic compound A (C₄H₁₀O) turns Lucas reagent turbid immediately at room temperature. On heating with 20% phosphoric acid at 358 K, A gives B (C₄H₈). Acid-catalysed hydration of B gives back A. Identify A and B and write the chemical equations involved.\n(b) Arrange phenol, p-nitrophenol and p-cresol (4-methylphenol) in increasing order of acidic strength, giving reasons.\nOR\n(a) Write the chemical equations for the reactions of phenol with (i) dilute nitric acid at 298 K, (ii) concentrated nitric acid, (iii) zinc dust on heating.\n(b) Give a chemical test to distinguish between phenol and ethanol.\n(c) Why is phenol a weaker acid than ethanoic acid?")
b.q("LA", "E", DF, "(a) Describe how sodium chromate is converted into potassium dichromate. Write the chemical equations.\n(b) What happens to the colour of a potassium dichromate solution when an alkali is added to it? Explain with the help of an equation.\n(c) Write the balanced ionic equation for the reaction of acidified potassium dichromate with iodide ions.\nOR\n(a) Why do transition elements show variable oxidation states?\n(b) Why is the E°(Mn³⁺/Mn²⁺) value much more positive than E°(Fe³⁺/Fe²⁺)?\n(c) Scandium shows only the +3 oxidation state. Why?\n(d) Name a transition metal oxide used as a catalyst and the process in which it is used.")
b.q("LA", "E", BI, "(a) Give two reactions or facts about glucose that cannot be explained by its open-chain structure.\n(b) Write the products formed when glucose reacts with (i) bromine water, (ii) nitric acid, (iii) hydroxylamine.\n(c) Name the products of hydrolysis of lactose and of maltose.\n(d) What are the main functions of carbohydrates in plants and animals? Give one example of a storage carbohydrate in each.")

b.save()
