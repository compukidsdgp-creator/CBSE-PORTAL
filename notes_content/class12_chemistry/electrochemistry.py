"""Class 12 Chemistry — Chapter 2: Electrochemistry (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "electrochemistry",
"class": "12", "subject": "Chemistry", "subject_slug": "chemistry", "number": 2,
"title": "Electrochemistry",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-09",
"unit": "Unit 2 · Electrochemistry",
"description": "CBSE Class 12 Chemistry Chapter 2 notes: galvanic cells, standard electrode potential and SHE, the Nernst equation, Gibbs energy and equilibrium constant, conductivity and molar conductivity, Kohlrausch's law, electrolysis and Faraday's laws, batteries, fuel cells and corrosion — with diagrams, solved numericals and common mistakes.",
"glance": """
<p>Electrochemistry links chemical reactions with electricity. In a <b>galvanic cell</b> a spontaneous redox reaction produces a current; in an <b>electrolytic cell</b> a current drives a non-spontaneous reaction. This chapter teaches you to read the electrochemical series, calculate cell potentials with the <b>Nernst equation</b>, connect E°cell with ΔG° and K, measure how well solutions conduct, and explain batteries, fuel cells and rusting. It carries about 9 marks, and numericals appear every year.</p>
<ul>
  <li>Cell notation and E°cell = E°cathode − E°anode for a Daniell-type cell.</li>
  <li><b>Nernst equation</b> numericals, and ΔG° = −nFE°cell, log K = nE°cell/0.059.</li>
  <li>Conductivity, cell constant and <b>molar conductivity</b> (Λm = κ/c) with units.</li>
  <li>Λm vs √c graph and <b>Kohlrausch's law</b> to find Λ°m, α and Ka of a weak acid.</li>
  <li>Faraday's laws, products of electrolysis of aqueous NaCl, the lead storage battery, the H₂–O₂ fuel cell and the mechanism of rusting.</li>
</ul>
""",
"concepts": [
("Electrochemical cells", """
<p><b>Electrochemistry</b> studies electricity produced by spontaneous reactions and electricity used to drive non-spontaneous ones — the basis of batteries, the production of Na, Mg, Al, NaOH and Cl₂, and corrosion. A <b>galvanic (voltaic) cell</b> converts the chemical energy of a spontaneous redox reaction into electrical energy. The <b>Daniell cell</b> is the standard example:</p>
<p class="eq">Zn(s) + Cu²⁺(aq) → Zn²⁺(aq) + Cu(s) &nbsp;&nbsp; E°cell = 1.1 V</p>
<p>If an opposing external potential is applied and slowly increased, the current falls; at exactly <b>1.1 V</b> no current flows. Above 1.1 V the reaction runs <b>backwards</b> — zinc is deposited, copper dissolves — and the device becomes an <b>electrolytic cell</b>.</p>
"""),
("Galvanic cells and cell notation", """
<p>A galvanic cell is made of two <b>half-cells</b> (redox couples), each a metal electrode dipped in a solution of its ions. In the Daniell cell, zinc is <b>oxidised</b> at the <b>anode</b> (Zn → Zn²⁺ + 2e⁻) and Cu²⁺ is <b>reduced</b> at the <b>cathode</b> (Cu²⁺ + 2e⁻ → Cu). Electrons flow through the wire from zinc to copper. In a galvanic cell the anode is <b>negative</b> and the cathode <b>positive</b>.</p>
<p>A <b>salt bridge</b> — an inverted U-tube of KCl or KNO₃ in agar gel — completes the inner circuit, keeps each solution electrically neutral and stops the solutions mixing.</p>
<p>The potential difference between an electrode and its electrolyte is the <b>electrode potential</b>; with all concentrations 1 M (gases 1 bar) it is the <b>standard electrode potential</b>, E°. By IUPAC convention half-cell potentials are written as <b>reduction potentials</b>. The anode is written on the left, the cathode on the right; | separates a metal from its solution and || is the salt bridge:</p>
<p class="eq">Zn(s) | Zn²⁺(aq) || Cu²⁺(aq) | Cu(s)</p>
<p class="eq">E°cell = E°right − E°left = E°cathode − E°anode</p>
<p>The cell potential is called the <b>emf</b> of the cell when no current is drawn through it.</p>
"""),
("Measuring electrode potential — the standard hydrogen electrode", """
<p>Only potential differences can be measured, so a reference, the <b>standard hydrogen electrode (SHE)</b>, is assigned <b>zero</b> potential at all temperatures. It is a platinum foil coated with platinum black, dipped in 1 M H⁺, with pure hydrogen at 1 bar bubbled over it:</p>
<p class="eq">Pt(s) | H₂(g, 1 bar) | H⁺(aq, 1 M) &nbsp;&nbsp; ½H₂ ⇌ H⁺ + e⁻ &nbsp;&nbsp; E° = 0.00 V</p>
<p>An electrode is joined to the SHE (on the left, as anode); the measured emf is the E° of the electrode on the right. Pt | H₂ | H⁺ || Cu²⁺ | Cu gives 0.34 V, so E°(Cu²⁺/Cu) = +0.34 V: Cu²⁺ is reduced more easily than H⁺, so copper does not liberate H₂ from dilute acids. With zinc the emf is −0.76 V, so E°(Zn²⁺/Zn) = −0.76 V: zinc reduces H⁺ and dissolves in acids. Inert platinum or gold electrodes are used for couples with no metal (e.g. Fe³⁺/Fe²⁺).</p>
<p>Standard reduction potentials in order form the <b>electrochemical series</b>. A <b>more positive</b> E° means a <b>stronger oxidising agent</b>; a <b>more negative</b> E° means a <b>stronger reducing agent</b>. F₂ (+2.87 V) is the strongest oxidising agent and Li (−3.05 V) the strongest reducing agent in water.</p>
"""),
("The Nernst equation", """
<p>Electrode potentials change with concentration. For the electrode reaction Mⁿ⁺(aq) + ne⁻ → M(s), Nernst showed (the activity of a pure solid is taken as 1):</p>
<p class="eq">E = E° − (RT/nF) ln (1/[Mⁿ⁺])</p>
<p>R = 8.314 J K⁻¹ mol⁻¹, F = 96 487 C mol⁻¹ (the <b>Faraday constant</b>, charge on one mole of electrons), T in kelvin. Converting to log₁₀ and putting T = 298 K gives 2.303RT/F = 0.059 V:</p>
<p class="eq">E = E° − (0.059/n) log (1/[Mⁿ⁺])</p>
<p>For a whole cell, subtract the two electrode potentials. For the Daniell cell (n = 2):</p>
<p class="eq">Ecell = E°cell − (0.059/2) log ([Zn²⁺]/[Cu²⁺])</p>
<p>In general, for aA + bB —ne⁻→ cC + dD the reaction quotient is used:</p>
<p class="eq">Ecell = E°cell − (0.059/n) log ([C]ᶜ[D]ᵈ / [A]ᵃ[B]ᵇ)</p>
<p>So Ecell <b>rises</b> as [Cu²⁺] increases and <b>falls</b> as [Zn²⁺] increases — the basis of the board practical on this cell.</p>
"""),
("Equilibrium constant from the Nernst equation", """
<p>As the cell works, [Zn²⁺] rises, [Cu²⁺] falls and Ecell drops. At <b>equilibrium</b> Ecell = 0 and Q = Kc:</p>
<p class="eq">0 = E°cell − (2.303RT/nF) log Kc &nbsp;&nbsp;⇒&nbsp;&nbsp; E°cell = (0.059/n) log Kc &nbsp;(298 K)</p>
<p>For the Daniell cell log Kc = 2 × 1.1/0.059 = 37.3, so Kc ≈ 2 × 10³⁷ — the reaction goes almost to completion. E°cell thus gives equilibrium constants that are hard to measure directly.</p>
"""),
("Electrochemical cell and Gibbs energy", """
<p>The electrical work of a reversible cell, nF × Ecell, equals the decrease in Gibbs energy:</p>
<p class="eq">ΔrG = −nFEcell &nbsp;&nbsp;·&nbsp;&nbsp; ΔrG° = −nFE°cell = −2.303RT log K</p>
<p>A <b>positive</b> Ecell gives a <b>negative</b> ΔrG, so the reaction is <b>spontaneous</b>. Ecell is an intensive property, but ΔrG is extensive and depends on n: for Zn + Cu²⁺ → Zn²⁺ + Cu, ΔrG° = −2 × 96 487 × 1.1 = −212 kJ mol⁻¹; for 2Zn + 2Cu²⁺ → 2Zn²⁺ + 2Cu it doubles while E°cell stays 1.1 V.</p>
"""),
("Conductance of electrolytic solutions", """
<p>The <b>resistance</b> R of a conductor is proportional to its length l and inversely proportional to its area of cross-section A:</p>
<p class="eq">R = ρ (l/A) &nbsp;&nbsp;·&nbsp;&nbsp; G = 1/R = κ (A/l)</p>
<p>ρ is the <b>resistivity</b> (Ω m); <b>conductance</b> G = 1/R is in siemens (S = Ω⁻¹). The reciprocal of resistivity is the <b>conductivity</b> κ — the conductance of a 1 m cube of material — unit S m⁻¹ (1 S m⁻¹ = 0.01 S cm⁻¹).</p>
<p>In <b>metallic conductors</b> electrons carry the current and conductivity <b>falls</b> as temperature rises. In <b>electrolytic conductors</b> ions carry it; their conductivity depends on the nature of the electrolyte, the size and solvation of the ions, the solvent's nature and viscosity, the concentration, and temperature (it <b>rises</b> on heating). Pure water conducts very poorly (κ = 3.5 × 10⁻⁵ S m⁻¹).</p>
"""),
("Measuring conductivity and molar conductivity", """
<p>Resistance is measured in a <b>conductivity cell</b> (two platinised Pt electrodes a fixed distance apart) in a Wheatstone bridge using <b>alternating current</b>, since direct current would electrolyse the solution and change its composition. The fixed ratio l/A is the <b>cell constant</b> G*, found with a KCl solution of known conductivity:</p>
<p class="eq">G* = l/A = R × κ &nbsp;&nbsp;⇒&nbsp;&nbsp; κ = G*/R</p>
<p>Because κ depends on how many ions are present, solutions are compared using the <b>molar conductivity</b>, the conductivity per unit molar concentration:</p>
<p class="eq">Λm = κ / c</p>
<p>With κ in S m⁻¹ and c in mol m⁻³, Λm is in S m² mol⁻¹. In the more common units, Λm (S cm² mol⁻¹) = κ (S cm⁻¹) × 1000 / molarity (mol L⁻¹). Note 1 S m² mol⁻¹ = 10⁴ S cm² mol⁻¹.</p>
"""),
("Variation of conductivity and molar conductivity with concentration", """
<p>On dilution, <b>κ decreases</b> (fewer ions per unit volume) but <b>Λm increases</b>, because the volume containing one mole of electrolyte grows faster than κ falls. Its value as c → 0 is the <b>limiting molar conductivity</b>, Λ°m.</p>
<ul>
  <li><b>Strong electrolytes</b> (KCl, NaCl) are fully ionised. Λm rises only slightly on dilution, because the ions move more freely as interionic attraction weakens. A plot of Λm against √c is a straight line (Debye–Hückel–Onsager): <b>Λm = Λ°m − A√c</b>. Extrapolating it to zero concentration gives Λ°m; the slope A depends on the type of electrolyte (1-1, 2-1, 2-2) at a given temperature.</li>
  <li><b>Weak electrolytes</b> (CH₃COOH) ionise only partly. Λm rises <b>steeply</b> at low concentration because the degree of dissociation increases sharply, so the number of ions in one mole goes up. The curve cannot be extrapolated, so Λ°m must be found another way.</li>
</ul>
<p>For a weak electrolyte, the degree of dissociation and the dissociation constant follow from Λm:</p>
<p class="eq">α = Λm / Λ°m &nbsp;&nbsp;·&nbsp;&nbsp; Ka = cα² / (1 − α)</p>
"""),
("Kohlrausch's law of independent migration of ions", """
<p><b>Kohlrausch's law:</b> the limiting molar conductivity of an electrolyte is the sum of the limiting molar conductivities of its cation and anion, each multiplied by the number of such ions per formula unit:</p>
<p class="eq">Λ°m = ν₊ λ°₊ + ν₋ λ°₋</p>
<p>For example, Λ°m(CaCl₂) = λ°(Ca²⁺) + 2λ°(Cl⁻). Each ion contributes a fixed amount whatever its partner. <b>Applications:</b> (i) Λ°m of a <b>weak electrolyte</b> is found by combining strong electrolytes:</p>
<p class="eq">Λ°m(CH₃COOH) = Λ°m(HCl) + Λ°m(CH₃COONa) − Λ°m(NaCl)</p>
<p>(ii) knowing Λm and Λ°m, we get α and hence the <b>dissociation constant</b> of a weak electrolyte.</p>
"""),
("Electrolytic cells, electrolysis and Faraday's laws", """
<p>In an <b>electrolytic cell</b> an external voltage drives a reaction. In copper refining, the impure copper anode dissolves (Cu → Cu²⁺ + 2e⁻) and pure copper deposits on the cathode.</p>
<p><b>Faraday's first law:</b> the mass of a substance deposited or liberated at an electrode is directly proportional to the quantity of electricity passed.</p>
<p class="eq">m = Z × Q = Z × I × t</p>
<p>Z is the electrochemical equivalent; Q in coulombs, I in amperes, t in seconds. <b>Faraday's second law:</b> when the same quantity of electricity passes through different electrolytes, the masses of the substances liberated are proportional to their chemical equivalent weights (atomic mass ÷ number of electrons needed).</p>
<p>The charge on one mole of electrons is 1 F ≈ 96 487 C mol⁻¹ (96 500 C mol⁻¹ in rough work). The electrode reaction tells how many faradays are needed per mole: Ag⁺ + e⁻ → Ag needs 1 F; Mg²⁺ + 2e⁻ → Mg needs 2 F; Al³⁺ + 3e⁻ → Al needs 3 F. Hence</p>
<p class="eq">mass deposited = (Q / nF) × molar mass</p>
"""),
("Products of electrolysis", """
<p>Products depend on the electrolyte, whether it is molten or aqueous, and whether the electrodes are <b>inert</b> (Pt, Au) or <b>reactive</b>. When several reactions compete, the one with higher E° is preferred, unless it is slow and needs an extra voltage, the <b>overpotential</b>.</p>
<ul>
  <li><b>Molten NaCl:</b> sodium at the cathode, chlorine at the anode.</li>
  <li><b>Aqueous NaCl:</b> at the cathode, water (H₂O + e⁻ → ½H₂ + OH⁻, E° = −0.83 V) is reduced instead of Na⁺ (E° = −2.71 V), so <b>H₂</b> is evolved. At the anode, oxidation of water (E° = 1.23 V) should be preferred over Cl⁻ (E° = 1.36 V), but the <b>overpotential of oxygen</b> makes <b>Cl₂</b> the product. The net reaction is NaCl(aq) + H₂O(l) → Na⁺(aq) + OH⁻(aq) + ½H₂(g) + ½Cl₂(g), so NaOH is left in solution.</li>
  <li><b>Dilute H₂SO₄:</b> O₂ is liberated at the anode (2H₂O → O₂ + 4H⁺ + 4e⁻). At <b>higher concentration</b> the anode reaction becomes 2SO₄²⁻ → S₂O₈²⁻ + 2e⁻.</li>
</ul>
"""),
("Batteries", """
<p>A <b>battery</b> is one or more galvanic cells with a fast reaction and a nearly constant voltage. A <b>primary battery</b> cannot be recharged; a <b>secondary battery</b> is recharged by passing current in the opposite direction.</p>
<ul>
  <li><b>Dry cell (Leclanché cell)</b> — primary, used in torches and clocks; about 1.5 V. A zinc container is the anode; a carbon (graphite) rod surrounded by powdered MnO₂ and carbon is the cathode; the electrolyte is a moist paste of NH₄Cl and ZnCl₂.<br>Anode: Zn(s) → Zn²⁺ + 2e⁻ &nbsp;·&nbsp; Cathode: MnO₂ + NH₄⁺ + e⁻ → MnO(OH) + NH₃<br>The NH₃ forms a complex with Zn²⁺, [Zn(NH₃)₄]²⁺.</li>
  <li><b>Mercury cell</b> — primary, for hearing aids and watches; 1.35 V. Anode: zinc–mercury amalgam; cathode: paste of HgO and carbon; electrolyte: paste of KOH and ZnO.<br>Anode: Zn(Hg) + 2OH⁻ → ZnO(s) + H₂O + 2e⁻ &nbsp;·&nbsp; Cathode: HgO + H₂O + 2e⁻ → Hg(l) + 2OH⁻<br>Overall Zn(Hg) + HgO(s) → ZnO(s) + Hg(l). No ion in solution appears in the overall reaction, so the potential stays <b>constant</b> throughout its life.</li>
  <li><b>Lead storage battery</b> — secondary, used in cars and inverters. Anode: lead; cathode: a lead grid packed with PbO₂; electrolyte: about 38% sulphuric acid.<br>Discharge — anode: Pb + SO₄²⁻ → PbSO₄ + 2e⁻; cathode: PbO₂ + SO₄²⁻ + 4H⁺ + 2e⁻ → PbSO₄ + 2H₂O.</li>
</ul>
<p class="eq">Pb(s) + PbO₂(s) + 2H₂SO₄(aq) → 2PbSO₄(s) + 2H₂O(l)</p>
<p>On charging, the reaction reverses: PbSO₄ is converted back to Pb and PbO₂. The <b>nickel–cadmium</b> cell is rechargeable with a longer life but higher cost: Cd + 2Ni(OH)₃ → CdO + 2Ni(OH)₂ + H₂O.</p>
"""),
("Fuel cells", """
<p>Thermal power plants convert only about 40% of a fuel's energy into electricity. A <b>fuel cell</b> converts the energy of combustion of a fuel (hydrogen, methane, methanol) <b>directly</b> into electricity, with reactants supplied continuously. The H₂–O₂ cell powered the Apollo space programme. The gases bubble through porous carbon electrodes containing a Pt or Pd catalyst into concentrated aqueous NaOH:</p>
<p class="eq">Cathode: O₂(g) + 2H₂O(l) + 4e⁻ → 4OH⁻(aq)</p>
<p class="eq">Anode: 2H₂(g) + 4OH⁻(aq) → 4H₂O(l) + 4e⁻</p>
<p class="eq">Overall: 2H₂(g) + O₂(g) → 2H₂O(l)</p>
<p>Fuel cells run as long as reactants are supplied, are about <b>70%</b> efficient and <b>pollution-free</b>.</p>
"""),
("Corrosion", """
<p><b>Corrosion</b> slowly coats a metal with its oxide or salts — rusting of iron, tarnishing of silver, green coating on copper. It is <b>electrochemical</b>: a spot where iron is oxidised acts as an <b>anode</b>; electrons travel through the metal to a <b>cathode</b> spot where oxygen is reduced in the presence of H⁺ (from H₂CO₃ formed by CO₂ in moisture):</p>
<p class="eq">Anode: 2Fe(s) → 2Fe²⁺ + 4e⁻ &nbsp;&nbsp; E°(Fe²⁺/Fe) = −0.44 V</p>
<p class="eq">Cathode: O₂(g) + 4H⁺(aq) + 4e⁻ → 2H₂O(l) &nbsp;&nbsp; E° = +1.23 V</p>
<p class="eq">Overall: 2Fe(s) + O₂(g) + 4H⁺(aq) → 2Fe²⁺(aq) + 2H₂O(l) &nbsp;&nbsp; E°cell = 1.67 V</p>
<p>Fe²⁺ is oxidised further by air to <b>rust</b>, Fe₂O₃·xH₂O. Prevention: (i) a <b>barrier</b> of paint or chemicals (e.g. bisphenol) that keeps out air and moisture; (ii) covering with a more reactive metal such as zinc (<b>galvanising</b>) or magnesium, which corrodes instead — <b>sacrificial protection</b>.</p>
"""),
],
"diagrams": [
("daniell", "Daniell cell: zinc is oxidised at the anode, Cu²⁺ is reduced at the cathode, and the salt bridge completes the circuit. E°cell = 1.10 V.", """
<svg viewBox="0 0 600 372" role="img" aria-labelledby="t-dn" xmlns="http://www.w3.org/2000/svg">
<title id="t-dn">Daniell cell with zinc and copper half-cells joined by a salt bridge and a voltmeter</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- beakers -->
<path d="M70 150 L70 300 Q70 312 82 312 L218 312 Q230 312 230 300 L230 150" fill="none" stroke="#3a4a63" stroke-width="2.6"/>
<path d="M72 185 L228 185 L228 300 Q228 310 218 310 L82 310 Q72 310 72 300Z" fill="#e5e7eb"/>
<path d="M370 150 L370 300 Q370 312 382 312 L518 312 Q530 312 530 300 L530 150" fill="none" stroke="#3a4a63" stroke-width="2.6"/>
<path d="M372 185 L528 185 L528 300 Q528 310 518 310 L382 310 Q372 310 372 300Z" fill="#60a5fa" fill-opacity=".75"/>
<!-- salt bridge -->
<path d="M200 250 L200 132 Q200 112 220 112 L380 112 Q400 112 400 132 L400 250" fill="none" stroke="#6b7280" stroke-width="24" stroke-linejoin="round"/>
<path d="M200 248 L200 132 Q200 112 220 112 L380 112 Q400 112 400 132 L400 248" fill="none" stroke="#fef3c7" stroke-width="18" stroke-linejoin="round"/>
<!-- electrodes -->
<rect x="135" y="92" width="20" height="196" rx="2" fill="#9ca3af" stroke="#4b5563"/>
<rect x="445" y="92" width="20" height="196" rx="2" fill="#b87333" stroke="#7c4a1e"/>
<!-- wires and voltmeter -->
<path d="M145 92 L145 52 L278 52" fill="none" stroke="#111827" stroke-width="2"/>
<path d="M322 52 L455 52 L455 92" fill="none" stroke="#111827" stroke-width="2"/>
<circle cx="300" cy="52" r="22" fill="#fff" stroke="#111827" stroke-width="2"/>
<text x="300" y="57" text-anchor="middle" font-weight="700" font-size="15">V</text>
<path d="M205 46 L217 52 L205 58Z" fill="#b91c1c"/><path d="M385 46 L397 52 L385 58Z" fill="#b91c1c"/>
<text x="300" y="20" text-anchor="middle" fill="#b91c1c" font-weight="700">electron flow: Zn → Cu (external wire)</text>
<!-- labels -->
<line x1="137" y1="112" x2="98" y2="92" stroke="#6b7280"/><text x="8" y="86" font-weight="700">Zinc anode (−)</text>
<line x1="465" y1="112" x2="512" y2="92" stroke="#6b7280"/><text x="592" y="86" text-anchor="end" font-weight="700">Copper cathode (+)</text>
<text x="300" y="90" text-anchor="middle">Salt bridge (KCl or KNO₃ in agar gel)</text>
<text x="150" y="334" text-anchor="middle" font-weight="700">ZnSO₄(aq)</text>
<text x="450" y="334" text-anchor="middle" font-weight="700">CuSO₄(aq)</text>
<text x="150" y="358" text-anchor="middle">Zn → Zn²⁺ + 2e⁻ (oxidation)</text>
<text x="450" y="358" text-anchor="middle">Cu²⁺ + 2e⁻ → Cu (reduction)</text>
</g>
</svg>
"""),
("she", "Standard hydrogen electrode: hydrogen at 1 bar bubbles over platinised platinum in 1 M H⁺; its potential is taken as zero.", """
<svg viewBox="0 0 560 350" role="img" aria-labelledby="t-she" xmlns="http://www.w3.org/2000/svg">
<title id="t-she">Standard hydrogen electrode</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="280" y="18" text-anchor="middle" font-weight="700">Pt(s) | H₂(g, 1 bar) | H⁺(aq, 1 M)</text>
<!-- beaker -->
<path d="M150 150 L150 300 Q150 312 162 312 L358 312 Q370 312 370 300 L370 150" fill="none" stroke="#3a4a63" stroke-width="2.6"/>
<path d="M152 190 L368 190 L368 300 Q368 310 358 310 L162 310 Q152 310 152 300Z" fill="#cfe8ff"/>
<!-- glass hood -->
<path d="M225 278 L225 72 Q225 62 235 62 L285 62 Q295 62 295 72 L295 278" fill="#f8fafc" fill-opacity=".45" stroke="#3a4a63" stroke-width="2.4"/>
<path d="M227 190 L293 190 L293 278 L227 278Z" fill="#cfe8ff"/>
<!-- inlet tube -->
<path d="M110 92 L225 92 M110 104 L225 104" stroke="#3a4a63" stroke-width="2"/>
<path d="M200 88 L214 98 L200 108Z" fill="#1d4ed8"/>
<!-- Pt wire and foil -->
<line x1="260" y1="30" x2="260" y2="228" stroke="#6b7280" stroke-width="2.4"/>
<rect x="244" y="226" width="32" height="38" fill="#374151" stroke="#111827"/>
<!-- bubbles -->
<g fill="#fff" stroke="#3b82f6" stroke-width="1.2"><circle cx="218" cy="286" r="4"/><circle cx="210" cy="270" r="3"/><circle cx="304" cy="288" r="4"/><circle cx="312" cy="268" r="3"/><circle cx="206" cy="250" r="2.5"/><circle cx="316" cy="248" r="2.5"/></g>
<!-- labels -->
<text x="16" y="88" font-weight="700">H₂ gas</text><text x="16" y="104">(1 bar)</text>
<line x1="262" y1="130" x2="390" y2="112" stroke="#6b7280"/><text x="394" y="116">Platinum wire</text>
<line x1="276" y1="244" x2="392" y2="226" stroke="#6b7280"/><text x="396" y="222">Pt foil coated</text><text x="396" y="238">with platinum black</text>
<line x1="180" y1="240" x2="104" y2="240" stroke="#6b7280"/><text x="16" y="236">H⁺(aq)</text><text x="16" y="252">1 M</text>
<line x1="208" y1="272" x2="104" y2="292" stroke="#6b7280"/><text x="16" y="296">H₂ bubbles</text>
<text x="280" y="338" text-anchor="middle" font-weight="700">E° = 0.00 V at all temperatures</text>
</g>
</svg>
"""),
("molar-conductivity", "Molar conductivity against √c: a strong electrolyte gives a straight line that can be extrapolated to Λ°m; a weak electrolyte rises steeply at low concentration and cannot be extrapolated.", """
<svg viewBox="0 0 560 330" role="img" aria-labelledby="t-mc" xmlns="http://www.w3.org/2000/svg">
<title id="t-mc">Graph of molar conductivity against square root of concentration for KCl and acetic acid</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<line x1="80" y1="270" x2="500" y2="270" stroke="#3a4a63" stroke-width="2"/>
<line x1="80" y1="270" x2="80" y2="30" stroke="#3a4a63" stroke-width="2"/>
<path d="M500 270 l-8 -4 v8z M80 30 l-4 8 h8z" fill="#3a4a63"/>
<text x="26" y="150" transform="rotate(-90 26 150)" text-anchor="middle">Λm / S cm² mol⁻¹</text>
<text x="290" y="298" text-anchor="middle">√c / (mol L⁻¹)^½ →</text>
<text x="72" y="286" text-anchor="end">0</text>
<!-- KCl -->
<line x1="80" y1="120" x2="104" y2="125" stroke="#1d4ed8" stroke-width="2.2" stroke-dasharray="5 4"/>
<line x1="104" y1="125" x2="480" y2="200" stroke="#1d4ed8" stroke-width="2.6"/>
<circle cx="80" cy="120" r="4" fill="#1d4ed8"/>
<text x="72" y="118" text-anchor="end" fill="#1d4ed8" font-weight="700">Λ°m</text>
<text x="72" y="134" text-anchor="end" fill="#1d4ed8" font-size="11">(KCl)</text>
<text x="300" y="132" fill="#1d4ed8" font-weight="700">KCl — strong electrolyte</text>
<text x="300" y="150" fill="#1d4ed8" font-size="12">Λm = Λ°m − A√c</text>
<!-- CH3COOH -->
<path d="M480 255 C 330 252, 180 246, 135 222 C 112 208, 104 160, 100 48" fill="none" stroke="#b91c1c" stroke-width="2.6"/>
<text x="250" y="236" fill="#b91c1c" font-weight="700">CH₃COOH — weak electrolyte</text>
<text x="112" y="52" fill="#b91c1c" font-size="12">steep rise at very low c — cannot be extrapolated</text>
</g>
</svg>
"""),
("dry-cell", "Dry (Leclanché) cell: zinc container as anode, graphite rod in MnO₂ and carbon as cathode, NH₄Cl–ZnCl₂ paste as electrolyte; about 1.5 V.", """
<svg viewBox="0 0 560 372" role="img" aria-labelledby="t-dc" xmlns="http://www.w3.org/2000/svg">
<title id="t-dc">Cross-section of a dry cell</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<rect x="170" y="70" width="160" height="250" rx="8" fill="#d1d5db" stroke="#4b5563" stroke-width="2"/>
<rect x="182" y="82" width="136" height="226" rx="4" fill="#fde68a" stroke="#b45309"/>
<rect x="182" y="82" width="136" height="14" fill="#78350f"/>
<rect x="216" y="104" width="68" height="196" rx="4" fill="#6b7280" stroke="#374151"/>
<g fill="#4b5563"><circle cx="228" cy="140" r="2"/><circle cx="272" cy="170" r="2"/><circle cx="230" cy="220" r="2"/><circle cx="270" cy="250" r="2"/><circle cx="232" cy="280" r="2"/></g>
<rect x="242" y="50" width="16" height="242" rx="2" fill="#1f2937" stroke="#111827"/>
<rect x="234" y="40" width="32" height="12" rx="3" fill="#9ca3af" stroke="#4b5563"/>
<!-- labels right -->
<line x1="266" y1="46" x2="356" y2="40" stroke="#6b7280"/><text x="360" y="44" font-weight="700">Metal cap (+)</text>
<line x1="258" y1="130" x2="356" y2="112" stroke="#6b7280"/><text x="360" y="108" font-weight="700">Graphite rod</text><text x="360" y="124">(cathode)</text>
<line x1="276" y1="200" x2="356" y2="190" stroke="#6b7280"/><text x="360" y="186">MnO₂ + carbon</text><text x="360" y="202">powder</text>
<line x1="308" y1="262" x2="356" y2="264" stroke="#6b7280"/><text x="360" y="260">Moist paste of</text><text x="360" y="276">NH₄Cl + ZnCl₂</text>
<!-- labels left -->
<line x1="190" y1="89" x2="150" y2="78" stroke="#6b7280"/><text x="146" y="82" text-anchor="end">Seal</text>
<line x1="172" y1="200" x2="150" y2="200" stroke="#6b7280"/><text x="146" y="196" text-anchor="end" font-weight="700">Zinc container</text><text x="146" y="212" text-anchor="end">(anode, −)</text>
<text x="280" y="344" text-anchor="middle" font-size="12">Anode: Zn → Zn²⁺ + 2e⁻</text>
<text x="280" y="362" text-anchor="middle" font-size="12">Cathode: MnO₂ + NH₄⁺ + e⁻ → MnO(OH) + NH₃</text>
</g>
</svg>
"""),
("fuel-cell", "H₂–O₂ fuel cell: gases pass through porous carbon electrodes with a Pt or Pd catalyst into concentrated NaOH; the only product is water.", """
<svg viewBox="0 0 600 360" role="img" aria-labelledby="t-fc" xmlns="http://www.w3.org/2000/svg">
<title id="t-fc">Hydrogen–oxygen fuel cell</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- external circuit -->
<path d="M220 100 L220 44 L270 44" fill="none" stroke="#111827" stroke-width="2"/>
<path d="M330 44 L380 44 L380 100" fill="none" stroke="#111827" stroke-width="2"/>
<rect x="270" y="30" width="60" height="28" rx="4" fill="#fff" stroke="#111827" stroke-width="2"/>
<text x="300" y="49" text-anchor="middle" font-weight="700">Load</text>
<path d="M238 38 L250 44 L238 50Z" fill="#b91c1c"/><path d="M350 38 L362 44 L350 50Z" fill="#b91c1c"/>
<text x="300" y="20" text-anchor="middle" fill="#b91c1c" font-weight="700">e⁻ flow</text>
<!-- container -->
<rect x="140" y="100" width="320" height="180" rx="6" fill="#fff" stroke="#3a4a63" stroke-width="2.4"/>
<rect x="142" y="102" width="68" height="176" fill="#ecfdf5"/>
<rect x="390" y="102" width="68" height="176" fill="#eff6ff"/>
<rect x="230" y="102" width="140" height="176" fill="#cfe8ff"/>
<rect x="210" y="102" width="20" height="176" fill="#4b5563"/>
<rect x="370" y="102" width="20" height="176" fill="#4b5563"/>
<g fill="#9ca3af"><circle cx="216" cy="130" r="2"/><circle cx="224" cy="170" r="2"/><circle cx="216" cy="215" r="2"/><circle cx="224" cy="255" r="2"/><circle cx="376" cy="140" r="2"/><circle cx="384" cy="185" r="2"/><circle cx="376" cy="230" r="2"/></g>
<text x="176" y="196" text-anchor="middle" font-weight="700" font-size="15">H₂</text>
<text x="424" y="196" text-anchor="middle" font-weight="700" font-size="15">O₂</text>
<text x="300" y="186" text-anchor="middle" font-weight="700">conc. NaOH(aq)</text>
<text x="300" y="204" text-anchor="middle" font-size="12">electrolyte</text>
<!-- gas arrows -->
<line x1="56" y1="130" x2="132" y2="130" stroke="#047857" stroke-width="2.4"/><path d="M128 124 L140 130 L128 136Z" fill="#047857"/>
<text x="20" y="122" fill="#047857" font-weight="700">H₂ in</text>
<line x1="544" y1="130" x2="468" y2="130" stroke="#1d4ed8" stroke-width="2.4"/><path d="M472 124 L460 130 L472 136Z" fill="#1d4ed8"/>
<text x="580" y="122" text-anchor="end" fill="#1d4ed8" font-weight="700">O₂ in</text>
<line x1="140" y1="256" x2="64" y2="256" stroke="#475569" stroke-width="2.4"/><path d="M68 250 L56 256 L68 262Z" fill="#475569"/>
<text x="20" y="248" fill="#475569" font-weight="700">H₂O out</text>
<!-- electrode labels -->
<text x="214" y="90" text-anchor="end" font-weight="700">Anode (−)</text>
<text x="386" y="90" font-weight="700">Cathode (+)</text>
<text x="20" y="310" font-size="12">Anode: 2H₂ + 4OH⁻ → 4H₂O + 4e⁻</text>
<text x="580" y="310" text-anchor="end" font-size="12">Cathode: O₂ + 2H₂O + 4e⁻ → 4OH⁻</text>
<text x="300" y="340" text-anchor="middle" font-weight="700">Overall: 2H₂ + O₂ → 2H₂O</text>
</g>
</svg>
"""),
],
"formulas": [
("Cell potential", "E°cell = E°cathode − E°anode = E°right − E°left", "Daniell: 0.34 − (−0.76) = 1.10 V"),
("Nernst (electrode)", "E = E° − (0.059/n) log (1/[Mⁿ⁺]) at 298 K", "2.303RT/F = 0.059 V"),
("Nernst (cell)", "Ecell = E°cell − (0.059/n) log Q", "Zn|Zn²⁺(0.1 M)||Cu²⁺(0.001 M)|Cu: 1.041 V"),
("Equilibrium constant", "log Kc = n E°cell / 0.059", "Daniell: log K = 37.3, K ≈ 1.9 × 10³⁷"),
("Gibbs energy", "ΔrG° = −nFE°cell = −2.303RT log K", "−2 × 96 487 × 1.10 = −212 kJ mol⁻¹"),
("Resistance and conductance", "R = ρ l/A; G = 1/R; κ = 1/ρ", "units: Ω m, S, S m⁻¹"),
("Cell constant", "G* = l/A = R × κ", "200 Ω × 1.29 S m⁻¹ = 258 m⁻¹"),
("Molar conductivity", "Λm = κ/c; Λm (S cm² mol⁻¹) = κ (S cm⁻¹) × 1000 / M", "1 S m² mol⁻¹ = 10⁴ S cm² mol⁻¹"),
("Strong electrolyte", "Λm = Λ°m − A√c", "straight line; intercept = Λ°m"),
("Kohlrausch's law", "Λ°m = ν₊λ°₊ + ν₋λ°₋", "Λ°(CH₃COOH) = Λ°(HCl) + Λ°(CH₃COONa) − Λ°(NaCl)"),
("Weak electrolyte", "α = Λm/Λ°m; Ka = cα²/(1 − α)", "α = 32.0/390.5 = 0.082"),
("Faraday's first law", "m = Z I t", "Q = I × t (A × s = C)"),
("Mass from charge", "m = (Q / nF) × molar mass", "3600 C through Cu²⁺: 1.18 g Cu"),
("Faraday constant", "1 F = 96 487 C mol⁻¹ (≈ 96 500)", "Al³⁺ → Al needs 3 F per mole"),
],
"worked": [
("Given E°(Zn²⁺/Zn) = −0.76 V and E°(Cu²⁺/Cu) = +0.34 V, write the cell notation for the Daniell cell, identify the anode and cathode, and calculate E°cell. (2 marks)", """
<ol>
<li>Zinc has the more negative reduction potential, so it is oxidised: <b>zinc is the anode (−)</b>, copper the <b>cathode (+)</b>.</li>
<li>Cell notation: <b>Zn(s) | Zn²⁺(aq) || Cu²⁺(aq) | Cu(s)</b>.</li>
<li>E°cell = E°cathode − E°anode = 0.34 − (−0.76) = <b>1.10 V</b>.</li>
</ol>
"""),
("Calculate the emf at 298 K of the cell Zn(s) | Zn²⁺(0.1 M) || Cu²⁺(0.001 M) | Cu(s). E°cell = 1.10 V. Will the emf be higher or lower than E°cell, and why? (3 marks)", """
<ol>
<li>Cell reaction: Zn(s) + Cu²⁺(aq) → Zn²⁺(aq) + Cu(s); n = 2.</li>
<li>Ecell = E°cell − (0.059/n) log ([Zn²⁺]/[Cu²⁺]) = 1.10 − (0.059/2) log (0.1/0.001).</li>
<li>log (100) = 2, so Ecell = 1.10 − 0.0295 × 2 = 1.10 − 0.059.</li>
</ol>
<p class="ans">Ecell = <b>1.041 V</b> — lower than E°cell, because the product ion (Zn²⁺) is more concentrated than the reactant ion (Cu²⁺), so Q &gt; 1 and the cell is further along towards equilibrium.</p>
"""),
("For the Daniell cell (E°cell = 1.10 V) calculate ΔrG° and the equilibrium constant at 298 K. (F = 96 487 C mol⁻¹) (3 marks)", """
<ol>
<li>n = 2. ΔrG° = −nFE°cell = −2 × 96 487 × 1.10 = −212 271 J mol⁻¹ = <b>−212.3 kJ mol⁻¹</b>.</li>
<li>log Kc = nE°cell/0.059 = (2 × 1.10)/0.059 = 37.29.</li>
<li>Kc = antilog 37.29 = <b>1.9 × 10³⁷</b>.</li>
</ol>
<p class="ans">The large negative ΔrG° and huge K show that the reaction is spontaneous and goes practically to completion.</p>
"""),
("A conductivity cell filled with 0.1 M KCl (κ = 1.29 S m⁻¹) shows a resistance of 200 Ω. The same cell filled with a 0.05 M solution of an electrolyte shows 850 Ω. Find the cell constant, the conductivity and the molar conductivity of the 0.05 M solution. (3 marks)", """
<ol>
<li>Cell constant G* = R × κ = 200 Ω × 1.29 S m⁻¹ = <b>258 m⁻¹</b> (= 2.58 cm⁻¹).</li>
<li>Conductivity of the solution κ = G*/R = 258/850 = <b>0.3035 S m⁻¹</b>.</li>
<li>c = 0.05 mol L⁻¹ = 50 mol m⁻³. Λm = κ/c = 0.3035/50 = 6.07 × 10⁻³ S m² mol⁻¹.</li>
</ol>
<p class="ans">Λm = <b>6.07 × 10⁻³ S m² mol⁻¹ = 60.7 S cm² mol⁻¹</b>.</p>
"""),
("(a) State Kohlrausch's law of independent migration of ions. (b) Λ°m for HCl, CH₃COONa and NaCl are 425.9, 91.0 and 126.4 S cm² mol⁻¹. Calculate Λ°m for acetic acid. (c) The molar conductivity of 0.0025 M acetic acid is 32.0 S cm² mol⁻¹. Find its degree of dissociation and dissociation constant. (d) Why can Λ°m of acetic acid not be found by extrapolating a Λm vs √c graph? (5 marks)", """
<ol>
<li>(a) The limiting molar conductivity of an electrolyte equals the sum of the limiting molar conductivities of its cation and anion, each multiplied by its number per formula unit: Λ°m = ν₊λ°₊ + ν₋λ°₋.</li>
<li>(b) Λ°m(CH₃COOH) = Λ°m(HCl) + Λ°m(CH₃COONa) − Λ°m(NaCl) = 425.9 + 91.0 − 126.4 = <b>390.5 S cm² mol⁻¹</b>.</li>
<li>(c) α = Λm/Λ°m = 32.0/390.5 = <b>0.082</b>.</li>
<li>Ka = cα²/(1 − α) = (0.0025 × 0.082²)/(1 − 0.082) = (0.0025 × 0.006724)/0.918 = <b>1.83 × 10⁻⁵ mol L⁻¹</b>.</li>
<li>(d) Acetic acid is a weak electrolyte. Its degree of dissociation increases sharply on dilution, so Λm rises steeply at very low concentration; the curve is not a straight line and cannot be extrapolated to zero concentration.</li>
</ol>
"""),
("A current of 2.0 A is passed for 30 minutes through a solution of CuSO₄ using copper electrodes. What mass of copper is deposited on the cathode? (Cu = 63.5 g mol⁻¹, F = 96 487 C mol⁻¹) (2 marks)", """
<ol>
<li>Q = I × t = 2.0 × 30 × 60 = 3600 C.</li>
<li>Cu²⁺ + 2e⁻ → Cu: 2F deposit 63.5 g.</li>
<li>m = (Q/nF) × M = 3600 × 63.5 / (2 × 96 487) = <b>1.18 g</b>.</li>
</ol>
"""),
("Predict the products of electrolysis of aqueous sodium chloride with inert electrodes. Explain why sodium is not obtained at the cathode and why chlorine, not oxygen, is obtained at the anode. (3 marks)", """
<ol>
<li><b>Cathode:</b> two reductions compete — Na⁺ + e⁻ → Na (E° = −2.71 V) and H₂O + e⁻ → ½H₂ + OH⁻ (E° = −0.83 V). Water has the higher (less negative) E°, so it is reduced and <b>H₂</b> is evolved; sodium is not formed.</li>
<li><b>Anode:</b> oxidation of water, 2H₂O → O₂ + 4H⁺ + 4e⁻ (E° = 1.23 V), should be easier than Cl⁻ → ½Cl₂ + e⁻ (E° = 1.36 V), but oxygen evolution has a high <b>overpotential</b>, so <b>Cl₂</b> is liberated.</li>
<li>Net: NaCl(aq) + H₂O(l) → Na⁺(aq) + OH⁻(aq) + ½H₂(g) + ½Cl₂(g); the solution becomes <b>NaOH</b>.</li>
</ol>
"""),
("(a) Write the reactions at the anode and cathode of a lead storage battery during discharge, and the overall reaction. What happens on recharging? (b) Give two advantages of the H₂–O₂ fuel cell. (c) Write the anode and cathode reactions in the rusting of iron and explain how galvanising protects iron. (5 marks)", """
<ol>
<li>(a) Anode: Pb(s) + SO₄²⁻(aq) → PbSO₄(s) + 2e⁻. Cathode: PbO₂(s) + SO₄²⁻(aq) + 4H⁺(aq) + 2e⁻ → PbSO₄(s) + 2H₂O(l). Overall: <b>Pb + PbO₂ + 2H₂SO₄ → 2PbSO₄ + 2H₂O</b>. On recharging, current is passed in the opposite direction, the reaction reverses and PbSO₄ is converted back to Pb at one electrode and PbO₂ at the other.</li>
<li>(b) It converts the energy of the fuel directly into electricity with about 70% efficiency (higher than thermal plants), and it is pollution-free because the only product is water; it also runs continuously as long as H₂ and O₂ are supplied.</li>
<li>(c) Anode: 2Fe(s) → 2Fe²⁺ + 4e⁻. Cathode: O₂(g) + 4H⁺(aq) + 4e⁻ → 2H₂O(l). Fe²⁺ is further oxidised by air to rust, Fe₂O₃·xH₂O.</li>
<li>Galvanising coats iron with zinc. Zinc has a more negative E° (−0.76 V) than iron (−0.44 V), so even if the coating is scratched, zinc is oxidised in preference to iron — it acts as a <b>sacrificial anode</b>.</li>
</ol>
"""),
],
"mistakes": [
("Wrong order in E°cell", "E°cell = E°anode − E°cathode, or adding the two values.", "E°cell = E°cathode − E°anode, both as reduction potentials; never change the sign of E° when multiplying a half-equation."),
("Upside-down Nernst quotient", "Ecell = E°cell − (0.059/2) log ([Cu²⁺]/[Zn²⁺]).", "Products over reactants: log ([Zn²⁺]/[Cu²⁺]); solids are left out."),
("Signs of electrodes", "“The anode is always positive.”", "In a galvanic cell the anode is negative; in an electrolytic cell it is positive. Oxidation always occurs at the anode."),
("κ and Λm on dilution", "“Both conductivity and molar conductivity decrease on dilution.”", "κ decreases (fewer ions per volume) but Λm increases."),
("Unit slips in Λm", "Using c in mol L⁻¹ with κ in S m⁻¹ and writing the answer in S cm² mol⁻¹.", "Use κ (S cm⁻¹) × 1000/M for S cm² mol⁻¹, or c in mol m⁻³ for S m² mol⁻¹."),
("Forgetting n in Faraday problems", "Mass of Cu = Q × 63.5 / 96 487.", "Divide by nF: Cu²⁺ needs 2 F per mole, so m = Q × 63.5/(2 × 96 487)."),
("Na at the cathode in aqueous NaCl", "Writing Na⁺ + e⁻ → Na for aqueous brine.", "Water is reduced (E° −0.83 V > −2.71 V): H₂ forms at the cathode; Na forms only from molten NaCl."),
],
"revision": [
"Galvanic cell: chemical → electrical energy (spontaneous); electrolytic cell: electrical → chemical (non-spontaneous).",
"Daniell cell Zn | Zn²⁺ || Cu²⁺ | Cu: E°cell = 1.1 V; an opposing voltage above 1.1 V reverses the reaction.",
"Galvanic cell: anode (−) oxidation, cathode (+) reduction; electrons flow anode → cathode in the wire.",
"Salt bridge (KCl/KNO₃ in agar): completes the circuit and keeps both solutions neutral.",
"SHE: Pt | H₂(1 bar) | H⁺(1 M), E° = 0; all E° values are reduction potentials.",
"More negative E° → stronger reducing agent (Li strongest); more positive → stronger oxidising agent (F₂ strongest).",
"Nernst: Ecell = E°cell − (0.059/n) log Q at 298 K.",
"At equilibrium Ecell = 0: log Kc = nE°cell/0.059; ΔrG° = −nFE°cell = −2.303RT log K.",
"G* = l/A = Rκ; Λm = κ/c; Λm (S cm² mol⁻¹) = 1000κ/M.",
"Dilution: κ falls, Λm rises; strong electrolyte Λm = Λ°m − A√c (straight line).",
"Weak electrolyte: steep rise at low c; α = Λm/Λ°m, Ka = cα²/(1 − α).",
"Kohlrausch: Λ°m = ν₊λ°₊ + ν₋λ°₋; Λ°(CH₃COOH) = Λ°(HCl) + Λ°(CH₃COONa) − Λ°(NaCl).",
"Faraday: m = ZIt; 1 F = 96 487 C mol⁻¹; Ag⁺ 1 F, Cu²⁺/Mg²⁺ 2 F, Al³⁺ 3 F per mole.",
"Aqueous NaCl: H₂ at cathode, Cl₂ at anode (O₂ overpotential), NaOH remains.",
"Dry cell ≈ 1.5 V; mercury cell 1.35 V constant; lead storage: Pb + PbO₂ + 2H₂SO₄ → 2PbSO₄ + 2H₂O (38% H₂SO₄).",
"H₂–O₂ fuel cell: ≈ 70% efficient, pollution-free; rusting E°cell = 1.67 V; prevent by paint, galvanising (sacrificial Zn).",
],
"practice": [
("chapters/electrochemistry-12.html", "Electrochemistry chapter quiz"),
("cbse-class-12-chemistry-mock-papers.html", "Class 12 Chemistry mock papers"),
("virtual-labs/chemistry/23-conductivity-of-solutions.html", "Conductivity of solutions virtual lab"),
("virtual-labs/chemistry/22-electroplating-simulator.html", "Electroplating (electrolysis) simulator"),
("formula-board/", "Formula Board revision cards"),
],
}
