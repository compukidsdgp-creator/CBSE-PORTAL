"""Class 12 Chemistry — Chapter 1: Solutions (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "solutions",
"class": "12", "subject": "Chemistry", "subject_slug": "chemistry", "number": 1,
"title": "Solutions",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-08",
"unit": "Unit 1 · Solutions",
"description": "CBSE Class 12 Chemistry Chapter 1 notes: types of solutions, concentration terms, Henry's law, Raoult's law, ideal and non-ideal solutions, azeotropes, the four colligative properties, osmosis and reverse osmosis, and the van't Hoff factor — with graphs, solved numericals and common mistakes.",
"glance": """
<p>A solution is a uniform mixture of two or more substances. This chapter learns to measure how much solute a solution holds, explains how gases and liquids dissolve with <b>Henry's law</b> and <b>Raoult's law</b>, and then studies four properties — the <b>colligative properties</b> — that depend only on the number of solute particles, not on what they are. These give a way to find molar masses. The chapter carries about 7 marks, and numericals on ΔT<sub>f</sub>, ΔT<sub>b</sub>, osmotic pressure and the van't Hoff factor appear almost every year.</p>
<ul>
  <li>Concentration terms — especially <b>molality</b>, <b>molarity</b> and <b>mole fraction</b> — and which depend on temperature.</li>
  <li><b>Henry's law</b> (p = K<sub>H</sub>x) with its everyday applications.</li>
  <li><b>Raoult's law</b>, the vapour-pressure graph, and positive/negative deviations with azeotropes.</li>
  <li>Numericals on <b>ΔT<sub>b</sub> = K<sub>b</sub>m</b>, <b>ΔT<sub>f</sub> = K<sub>f</sub>m</b> and <b>π = CRT</b> to find molar mass.</li>
  <li><b>Abnormal molar mass</b> and the van't Hoff factor i for dissociation and association.</li>
</ul>
""",
"concepts": [
("Solutions and their types", """
<p>A <b>solution</b> is a <b>homogeneous</b> mixture: its composition and properties are the same throughout. In a <b>binary</b> solution, the component in larger amount (which usually decides the state) is the <b>solvent</b>; the other is the <b>solute</b>. Since solute and solvent can each be a solid, liquid or gas, there are nine types:</p>
<table>
<tr><th>Type</th><th>Solute</th><th>Solvent</th><th>Example</th></tr>
<tr><td rowspan="3">Gaseous</td><td>gas</td><td>gas</td><td>mixture of oxygen and nitrogen</td></tr>
<tr><td>liquid</td><td>gas</td><td>chloroform vapour mixed with nitrogen</td></tr>
<tr><td>solid</td><td>gas</td><td>camphor vapour in nitrogen</td></tr>
<tr><td rowspan="3">Liquid</td><td>gas</td><td>liquid</td><td>oxygen dissolved in water</td></tr>
<tr><td>liquid</td><td>liquid</td><td>ethanol in water</td></tr>
<tr><td>solid</td><td>liquid</td><td>glucose in water</td></tr>
<tr><td rowspan="3">Solid</td><td>gas</td><td>solid</td><td>hydrogen in palladium</td></tr>
<tr><td>liquid</td><td>solid</td><td>amalgam of mercury with sodium</td></tr>
<tr><td>solid</td><td>solid</td><td>copper dissolved in gold</td></tr>
</table>
"""),
("Expressing the concentration of a solution", """
<p>Concentration tells us the amount of solute in a given amount of solution or solvent. With solute = 2 and solvent = 1:</p>
<ul>
  <li><b>Mass percentage (w/w)</b> = (mass of solute ÷ mass of solution) × 100.</li>
  <li><b>Volume percentage (V/V)</b> = (volume of solute ÷ volume of solution) × 100 — used for liquid-in-liquid solutions; for example, 35% (V/V) ethylene glycol in water is used as an antifreeze in car radiators.</li>
  <li><b>Mass by volume percentage (w/V)</b> = grams of solute in 100 mL of solution.</li>
  <li><b>Parts per million (ppm)</b> = (parts of solute ÷ total parts of solution) × 10⁶ — for traces such as pollutants.</li>
  <li><b>Mole fraction</b> x₂ = n₂/(n₁ + n₂). In any solution the mole fractions add up to 1: x₁ + x₂ = 1.</li>
  <li><b>Molarity (M)</b> = moles of solute per litre of <b>solution</b> (mol L⁻¹).</li>
  <li><b>Molality (m)</b> = moles of solute per kilogram of <b>solvent</b> (mol kg⁻¹).</li>
</ul>
<p class="eq">M = n₂ / V(solution in L) &nbsp;&nbsp;·&nbsp;&nbsp; m = n₂ / mass of solvent in kg</p>
<p>Mass %, ppm, mole fraction and molality use only masses, so they do <b>not change with temperature</b>. Molarity, volume % and mass-by-volume % involve volume, which expands on heating, so they <b>decrease</b> as temperature rises. This is why molality is preferred in colligative-property work.</p>
"""),
("Solubility of a solid in a liquid", """
<p><b>Solubility</b> is the maximum amount of a substance that dissolves in a given amount of solvent at a given temperature. The rule is <b>“like dissolves like”</b>: polar solutes such as sugar and sodium chloride dissolve in polar water, while non-polar solutes such as naphthalene dissolve in non-polar benzene, because the intermolecular forces are similar.</p>
<p>Dissolution and crystallisation go on together; when their rates become equal a <b>dynamic equilibrium</b> is reached:</p>
<p class="eq">solute + solvent ⇌ solution</p>
<p>Such a solution, holding the maximum solute it can at that temperature, is <b>saturated</b>.</p>
<ul>
  <li><b>Temperature:</b> by Le Chatelier's principle, if dissolving is endothermic (Δ<sub>sol</sub>H &gt; 0), solubility <b>increases</b> with temperature; if exothermic (Δ<sub>sol</sub>H &lt; 0), it <b>decreases</b>.</li>
  <li><b>Pressure:</b> has no significant effect, because solids and liquids are almost incompressible.</li>
</ul>
"""),
("Solubility of a gas in a liquid — Henry's law", """
<p>Raising the pressure of a gas above a liquid makes more molecules strike the surface and dissolve until a new equilibrium is set up. <b>Henry's law:</b> at a constant temperature, the solubility of a gas in a liquid is directly proportional to the partial pressure of the gas above the liquid. In terms of mole fraction:</p>
<p class="eq">p = K<sub>H</sub> x</p>
<p>K<sub>H</sub> is Henry's law constant (same units as pressure). It depends on the gas and the temperature. <b>The higher the K<sub>H</sub>, the lower the solubility</b> at a given pressure. K<sub>H</sub> rises with temperature, so gases are less soluble in warm water — aquatic species are more comfortable in cold water, which holds more oxygen.</p>
<p><b>Applications:</b></p>
<ul>
  <li><b>Soft drinks and soda water</b> are bottled under high pressure to increase the solubility of CO₂; opening the bottle releases the pressure and bubbles escape.</li>
  <li><b>Scuba divers</b> breathe air at high pressure, so more nitrogen dissolves in the blood. On rising quickly it comes out as bubbles that block capillaries (the <b>bends</b>), so tanks use air diluted with <b>helium</b>.</li>
  <li>At <b>high altitudes</b>, the low partial pressure of oxygen means less oxygen in the blood — <b>anoxia</b> (weakness, unclear thinking).</li>
</ul>
"""),
("Vapour pressure of liquid–liquid solutions — Raoult's law", """
<p>The pressure of a vapour in equilibrium with its liquid in a closed vessel is the <b>vapour pressure</b>. For two volatile liquids 1 and 2 mixed together, <b>Raoult's law</b> states: for a solution of volatile liquids, the partial vapour pressure of each component is directly proportional to its mole fraction in the solution.</p>
<p class="eq">p₁ = p₁° x₁ &nbsp;&nbsp;·&nbsp;&nbsp; p₂ = p₂° x₂</p>
<p>where p₁° and p₂° are the vapour pressures of the pure liquids. By Dalton's law of partial pressures, the total pressure is</p>
<p class="eq">p<sub>total</sub> = p₁ + p₂ = p₁° x₁ + p₂° x₂ = p₁° + (p₂° − p₁°) x₂</p>
<p>So p<sub>total</sub> varies <b>linearly</b> with x₂. The composition of the vapour follows from Dalton's law: if y₁ and y₂ are mole fractions in the vapour,</p>
<p class="eq">y₁ = p₁ / p<sub>total</sub> &nbsp;&nbsp;·&nbsp;&nbsp; y₂ = p₂ / p<sub>total</sub></p>
<p>The vapour is always <b>richer in the more volatile component</b> (the one with higher p°) than the liquid is.</p>
<p><b>Raoult's law as a special case of Henry's law.</b> Henry's law, p = K<sub>H</sub>x, applied to a volatile component, has the same form as Raoult's law, p = p°x. The two coincide when K<sub>H</sub> = p°. So Raoult's law is the special case of Henry's law in which the constant equals the vapour pressure of the pure component.</p>
"""),
("Vapour pressure of a solution of a non-volatile solid", """
<p>When a non-volatile solute (such as glucose or urea) is dissolved in a solvent, some of the surface is occupied by solute particles. Fewer solvent molecules can escape, so the <b>vapour pressure of the solution is lower</b> than that of the pure solvent. Only the solvent contributes to the vapour, and Raoult's law becomes</p>
<p class="eq">p₁ = p₁° x₁</p>
"""),
("Ideal and non-ideal solutions", """
<p>An <b>ideal solution</b> obeys Raoult's law over the whole range of concentration. For it, Δ<sub>mix</sub>H = 0 and Δ<sub>mix</sub>V = 0 — no heat is absorbed or released and the volume of the solution equals the sum of the volumes mixed. At the molecular level, the A–B attractions are nearly equal to the A–A and B–B attractions. n-Hexane + n-heptane, bromoethane + chloroethane and benzene + toluene are nearly ideal.</p>
<p>A <b>non-ideal solution</b> does not obey Raoult's law, and its vapour pressure is higher or lower than predicted.</p>
<ul>
  <li><b>Positive deviation</b> — A–B attractions are <b>weaker</b> than A–A and B–B. Molecules escape more easily, so vapour pressure is <b>higher</b> than predicted; Δ<sub>mix</sub>H &gt; 0 and Δ<sub>mix</sub>V &gt; 0. In <b>ethanol + acetone</b>, acetone molecules come between ethanol molecules and break some of their hydrogen bonds. Carbon disulphide + acetone is another example.</li>
  <li><b>Negative deviation</b> — A–B attractions are <b>stronger</b>. Vapour pressure is <b>lower</b> than predicted; Δ<sub>mix</sub>H &lt; 0 and Δ<sub>mix</sub>V &lt; 0. In <b>chloroform + acetone</b>, the chloroform hydrogen forms a hydrogen bond with the acetone oxygen (Cl₃C–H···O=C(CH₃)₂). Phenol + aniline and nitric acid + water behave similarly.</li>
</ul>
<p><b>Azeotropes</b> are binary mixtures that have the same composition in liquid and vapour and boil at a constant temperature, so they cannot be separated by fractional distillation. Solutions with a large <b>positive</b> deviation form a <b>minimum-boiling azeotrope</b> — ethanol and water at about 95% ethanol by volume. Solutions with a large <b>negative</b> deviation form a <b>maximum-boiling azeotrope</b> — nitric acid and water at about 68% nitric acid by mass.</p>
"""),
("Colligative properties and relative lowering of vapour pressure", """
<p>Four properties of dilute solutions of non-volatile solutes depend only on the <b>number</b> of solute particles relative to solvent particles, not on their nature. They are called <b>colligative properties</b>: relative lowering of vapour pressure, elevation of boiling point, depression of freezing point and osmotic pressure.</p>
<p>From Raoult's law, the lowering is Δp₁ = p₁° − p₁ = p₁°(1 − x₁) = p₁° x₂. Dividing by p₁° gives the <b>relative lowering of vapour pressure</b>, which equals the mole fraction of the solute:</p>
<p class="eq">(p₁° − p₁) / p₁° = x₂ = n₂ / (n₁ + n₂)</p>
<p>For a dilute solution n₂ ≪ n₁, so x₂ ≈ n₂/n₁ = (w₂M₁)/(M₂w₁), which lets us find the molar mass M₂ of the solute:</p>
<p class="eq">(p₁° − p₁) / p₁° = (w₂ × M₁) / (M₂ × w₁)</p>
"""),
("Elevation of boiling point", """
<p>A liquid boils when its vapour pressure equals atmospheric pressure. A solution's vapour pressure is <b>lower</b>, so it reaches 1 atm only at a <b>higher temperature</b>. The rise, ΔT<sub>b</sub> = T<sub>b</sub> − T<sub>b</sub>°, is the <b>elevation of boiling point</b>. For dilute solutions it is proportional to molality:</p>
<p class="eq">ΔT<sub>b</sub> = K<sub>b</sub> m</p>
<p>K<sub>b</sub> is the <b>boiling point elevation constant</b> or <b>molal elevation constant</b> (ebullioscopic constant), unit K kg mol⁻¹; for water it is 0.52 K kg mol⁻¹. Writing m = (w₂ × 1000)/(M₂ × w₁) with w₁ in grams gives</p>
<p class="eq">M₂ = (1000 × w₂ × K<sub>b</sub>) / (ΔT<sub>b</sub> × w₁)</p>
"""),
("Depression of freezing point", """
<p>At the freezing point, the solid and liquid phases have the <b>same vapour pressure</b>. A solution's vapour pressure is lower than the pure solvent's, so the curve for the solution meets the curve for the solid solvent at a <b>lower temperature</b>. The fall ΔT<sub>f</sub> = T<sub>f</sub>° − T<sub>f</sub> is the <b>depression of freezing point</b>:</p>
<p class="eq">ΔT<sub>f</sub> = K<sub>f</sub> m &nbsp;&nbsp;⇒&nbsp;&nbsp; M₂ = (1000 × w₂ × K<sub>f</sub>) / (ΔT<sub>f</sub> × w₁)</p>
<p>K<sub>f</sub> is the <b>freezing point depression constant</b> or <b>molal depression constant</b> (cryoscopic constant), unit K kg mol⁻¹. For water K<sub>f</sub> = 1.86 K kg mol⁻¹; for benzene 5.12 K kg mol⁻¹. Both constants depend only on the solvent:</p>
<p class="eq">K<sub>b</sub> = R × M₁ × T<sub>b</sub>² / (1000 × Δ<sub>vap</sub>H) &nbsp;&nbsp;·&nbsp;&nbsp; K<sub>f</sub> = R × M₁ × T<sub>f</sub>² / (1000 × Δ<sub>fus</sub>H)</p>
<p>with M₁ in g mol⁻¹. Hence ethylene glycol is used as antifreeze and salt is spread on icy roads.</p>
"""),
("Osmosis and osmotic pressure", """
<p>A <b>semipermeable membrane (SPM)</b> lets solvent molecules through but not the larger solute molecules. Examples: animal bladder, the membrane under an egg shell, cellophane. When a solution and the pure solvent are separated by an SPM, solvent flows <b>from the pure solvent into the solution</b> (or from a dilute into a more concentrated solution). This spontaneous flow is <b>osmosis</b>.</p>
<p>The flow can be stopped by applying an extra pressure on the solution. The <b>osmotic pressure (π)</b> is the excess pressure that must be applied to the solution to just prevent the passage of solvent into it through an SPM. For dilute solutions:</p>
<p class="eq">π = C R T = (n₂ / V) R T &nbsp;&nbsp;⇒&nbsp;&nbsp; M₂ = (w₂ R T) / (π V)</p>
<p>Here C is molarity, R = 0.083 L bar mol⁻¹ K⁻¹ and V is the volume of solution in litres. It is the <b>preferred</b> method for <b>macromolecules</b> (proteins, polymers): it works at room temperature, so heat-sensitive biomolecules are safe; it uses molarity; and π is measurable even for very dilute solutions where ΔT<sub>b</sub> and ΔT<sub>f</sub> are too small.</p>
<p>Solutions with equal osmotic pressure are <b>isotonic</b> — no osmosis occurs between them. The fluid inside blood cells is isotonic with 0.9% (mass/volume) sodium chloride, called <b>normal saline</b>, safe for intravenous injection. In a <b>hypertonic</b> solution (more than 0.9%) cells lose water and <b>shrink</b>; in a <b>hypotonic</b> one (less than 0.9%) they take in water and <b>swell</b>. Examples: a raw mango shrivels in brine; wilted flowers revive in fresh water; salting preserves meat.</p>
"""),
("Reverse osmosis and water purification", """
<p>If a pressure <b>larger than the osmotic pressure</b> is applied on the solution side, the flow reverses: pure solvent is pushed <b>out of the solution</b> through the SPM. This is <b>reverse osmosis</b>. It is used to <b>desalinate sea water</b>: pressure greater than π forces pure water out of sea water, leaving the salts behind. The membranes are usually <b>cellulose acetate</b>, permeable to water but not to the dissolved ions; household RO purifiers work the same way.</p>
"""),
("Abnormal molar masses and the van't Hoff factor", """
<p>If a solute <b>dissociates</b> or <b>associates</b>, the number of particles changes, so the molar mass from a colligative property is “abnormal”.</p>
<ul>
  <li><b>Dissociation:</b> 1 mol KCl gives nearly 2 mol of ions (K⁺, Cl⁻); the colligative property nearly <b>doubles</b> and the calculated molar mass is about <b>half</b> the true value.</li>
  <li><b>Association:</b> ethanoic acid forms hydrogen-bonded <b>dimers</b> in benzene, nearly halving the particles; the calculated molar mass is about <b>double</b> (near 120 instead of 60 g mol⁻¹).</li>
</ul>
<p>van't Hoff introduced the factor <b>i</b> to account for this:</p>
<p class="eq">i = normal molar mass / abnormal molar mass = observed colligative property / calculated colligative property = total moles of particles after association or dissociation / moles of particles before</p>
<p>For association i &lt; 1; for dissociation i &gt; 1; for a non-electrolyte such as glucose or urea i = 1. The equations become</p>
<p class="eq">(p₁° − p₁)/p₁° = i n₂/n₁ &nbsp;·&nbsp; ΔT<sub>b</sub> = i K<sub>b</sub> m &nbsp;·&nbsp; ΔT<sub>f</sub> = i K<sub>f</sub> m &nbsp;·&nbsp; π = i C R T</p>
<p>If a solute splits into n ions with degree of dissociation α, then i = 1 + (n − 1)α. If n molecules associate into one with degree of association α, then i = 1 − α + α/n; for dimerisation i = 1 − α/2.</p>
"""),
],
"diagrams": [
("raoult", "Ideal solution of two volatile liquids: both partial pressures and the total vapour pressure vary linearly with mole fraction (Raoult's law).", """
<svg viewBox="0 0 560 340" role="img" aria-labelledby="t-ra" xmlns="http://www.w3.org/2000/svg">
<title id="t-ra">Vapour pressure against mole fraction for an ideal solution of two volatile liquids</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<line x1="80" y1="270" x2="440" y2="270" stroke="#3a4a63" stroke-width="2"/>
<line x1="80" y1="270" x2="80" y2="40" stroke="#3a4a63" stroke-width="2"/>
<line x1="440" y1="270" x2="440" y2="40" stroke="#3a4a63" stroke-width="2"/>
<line x1="80" y1="170" x2="440" y2="270" stroke="#b91c1c" stroke-width="2.4"/>
<line x1="80" y1="270" x2="440" y2="70" stroke="#1d4ed8" stroke-width="2.4"/>
<line x1="80" y1="170" x2="440" y2="70" stroke="#047857" stroke-width="2.8"/>
<circle cx="80" cy="170" r="3.5" fill="#b91c1c"/><circle cx="440" cy="70" r="3.5" fill="#1d4ed8"/>
<text x="72" y="175" text-anchor="end" font-weight="700">p₁°</text>
<text x="448" y="75" font-weight="700">p₂°</text>
<text x="72" y="275" text-anchor="end">0</text><text x="448" y="275">0</text>
<text x="22" y="150" transform="rotate(-90 22 150)" text-anchor="middle">Vapour pressure</text>
<text x="80" y="290" text-anchor="middle">x₁ = 1</text><text x="80" y="306" text-anchor="middle">x₂ = 0</text>
<text x="440" y="290" text-anchor="middle">x₁ = 0</text><text x="440" y="306" text-anchor="middle">x₂ = 1</text>
<text x="260.0" y="298" text-anchor="middle">Mole fraction →</text>
<line x1="339" y1="242" x2="349" y2="270" stroke="#6b7280"/><text x="345" y="284" fill="#b91c1c" font-weight="700">p₁ = p₁° x₁</text>
<line x1="188" y1="210" x2="210" y2="244" stroke="#6b7280"/><text x="202" y="258" fill="#1d4ed8" font-weight="700">p₂ = p₂° x₂</text>
<line x1="224" y1="130" x2="214" y2="90" stroke="#6b7280"/><text x="144" y="84" fill="#047857" font-weight="700">p(total) = p₁ + p₂</text>
</g></svg>
"""),
("deviation", "Non-ideal solutions: with positive deviation the vapour pressures lie above the ideal (dashed) lines; with negative deviation they lie below.", """
<svg viewBox="0 0 560 340" role="img" aria-labelledby="t-dv" xmlns="http://www.w3.org/2000/svg">
<title id="t-dv">Positive and negative deviation from Raoult's law; dashed lines show ideal behaviour</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="12" y="150" transform="rotate(-90 12 150)" text-anchor="middle" font-size="12">Vapour pressure</text>
<line x1="50" y1="250" x2="230" y2="250" stroke="#3a4a63" stroke-width="2"/>
<line x1="50" y1="250" x2="50" y2="40" stroke="#3a4a63" stroke-width="2"/><line x1="230" y1="250" x2="230" y2="40" stroke="#3a4a63" stroke-width="2"/>
<g stroke-dasharray="5 4" stroke="#9ca3af" stroke-width="1.5"><line x1="50" y1="170" x2="230" y2="250"/><line x1="50" y1="250" x2="230" y2="90"/><line x1="50" y1="170" x2="230" y2="90"/></g>
<polyline points="50.0,170.0 53.0,171.3 56.0,172.6 59.0,173.8 62.0,175.0 65.0,176.2 68.0,177.3 71.0,178.5 74.0,179.5 77.0,180.6 80.0,181.6 83.0,182.7 86.0,183.7 89.0,184.6 92.0,185.6 95.0,186.5 98.0,187.5 101.0,188.4 104.0,189.3 107.0,190.2 110.0,191.1 113.0,191.9 116.0,192.8 119.0,193.7 122.0,194.6 125.0,195.4 128.0,196.3 131.0,197.2 134.0,198.1 137.0,199.0 140.0,199.9 143.0,200.8 146.0,201.8 149.0,202.7 152.0,203.7 155.0,204.7 158.0,205.8 161.0,206.8 164.0,207.9 167.0,209.0 170.0,210.2 173.0,211.4 176.0,212.7 179.0,214.0 182.0,215.4 185.0,216.8 188.0,218.3 191.0,219.9 194.0,221.5 197.0,223.3 200.0,225.1 203.0,227.0 206.0,229.0 209.0,231.2 212.0,233.4 215.0,235.8 218.0,238.3 221.0,241.0 224.0,243.8 227.0,246.8 230.0,250.0" fill="none" stroke="#b91c1c" stroke-width="2.2"/>
<polyline points="50.0,250.0 53.0,243.6 56.0,237.6 59.0,232.0 62.0,226.6 65.0,221.6 68.0,216.8 71.0,212.3 74.0,208.1 77.0,204.0 80.0,200.2 83.0,196.5 86.0,193.1 89.0,189.8 92.0,186.6 95.0,183.6 98.0,180.8 101.0,178.0 104.0,175.4 107.0,172.9 110.0,170.4 113.0,168.1 116.0,165.8 119.0,163.6 122.0,161.5 125.0,159.4 128.0,157.4 131.0,155.5 134.0,153.5 137.0,151.7 140.0,149.8 143.0,148.0 146.0,146.2 149.0,144.4 152.0,142.6 155.0,140.9 158.0,139.1 161.0,137.4 164.0,135.6 167.0,133.9 170.0,132.1 173.0,130.3 176.0,128.6 179.0,126.7 182.0,124.9 185.0,123.1 188.0,121.2 191.0,119.3 194.0,117.3 197.0,115.3 200.0,113.3 203.0,111.2 206.0,109.1 209.0,106.9 212.0,104.7 215.0,102.4 218.0,100.1 221.0,97.7 224.0,95.2 227.0,92.6 230.0,90.0" fill="none" stroke="#1d4ed8" stroke-width="2.2"/>
<polyline points="50.0,170.0 53.0,164.9 56.0,160.2 59.0,155.8 62.0,151.7 65.0,147.8 68.0,144.2 71.0,140.8 74.0,137.6 77.0,134.6 80.0,131.8 83.0,129.2 86.0,126.7 89.0,124.4 92.0,122.2 95.0,120.2 98.0,118.2 101.0,116.4 104.0,114.7 107.0,113.0 110.0,111.5 113.0,110.0 116.0,108.6 119.0,107.3 122.0,106.1 125.0,104.9 128.0,103.8 131.0,102.7 134.0,101.6 137.0,100.7 140.0,99.7 143.0,98.8 146.0,98.0 149.0,97.1 152.0,96.4 155.0,95.6 158.0,94.9 161.0,94.2 164.0,93.5 167.0,92.9 170.0,92.3 173.0,91.8 176.0,91.2 179.0,90.8 182.0,90.3 185.0,89.9 188.0,89.5 191.0,89.1 194.0,88.8 197.0,88.6 200.0,88.4 203.0,88.2 206.0,88.1 209.0,88.1 212.0,88.1 215.0,88.2 218.0,88.4 221.0,88.6 224.0,89.0 227.0,89.4 230.0,90.0" fill="none" stroke="#047857" stroke-width="2.6"/>
<text x="44" y="175" text-anchor="end" font-weight="700">p₁°</text><text x="236" y="95" font-weight="700">p₂°</text>
<text x="50" y="268" text-anchor="middle" font-size="12">x₁ = 1</text><text x="230" y="268" text-anchor="middle" font-size="12">x₂ = 1</text>
<text x="140.0" y="268" text-anchor="middle" font-size="12">mole fraction</text>
<text x="140.0" y="294" text-anchor="middle" font-weight="700">(a) Positive deviation</text>
<text x="140.0" y="312" text-anchor="middle" font-size="12">e.g. ethanol + acetone</text>
<text x="140" y="88" text-anchor="middle" fill="#047857" font-weight="700" font-size="12">p(total)</text>
<line x1="320" y1="250" x2="500" y2="250" stroke="#3a4a63" stroke-width="2"/>
<line x1="320" y1="250" x2="320" y2="40" stroke="#3a4a63" stroke-width="2"/><line x1="500" y1="250" x2="500" y2="40" stroke="#3a4a63" stroke-width="2"/>
<g stroke-dasharray="5 4" stroke="#9ca3af" stroke-width="1.5"><line x1="320" y1="170" x2="500" y2="250"/><line x1="320" y1="250" x2="500" y2="90"/><line x1="320" y1="170" x2="500" y2="90"/></g>
<polyline points="320.0,170.0 323.0,171.4 326.0,172.7 329.0,174.2 332.0,175.6 335.0,177.1 338.0,178.6 341.0,180.2 344.0,181.8 347.0,183.4 350.0,185.0 353.0,186.6 356.0,188.3 359.0,189.9 362.0,191.6 365.0,193.3 368.0,195.0 371.0,196.7 374.0,198.4 377.0,200.1 380.0,201.7 383.0,203.4 386.0,205.1 389.0,206.8 392.0,208.4 395.0,210.1 398.0,211.7 401.0,213.3 404.0,214.9 407.0,216.5 410.0,218.1 413.0,219.6 416.0,221.1 419.0,222.6 422.0,224.0 425.0,225.5 428.0,226.9 431.0,228.2 434.0,229.6 437.0,230.9 440.0,232.1 443.0,233.4 446.0,234.6 449.0,235.7 452.0,236.9 455.0,237.9 458.0,239.0 461.0,240.0 464.0,241.0 467.0,242.0 470.0,242.9 473.0,243.7 476.0,244.6 479.0,245.4 482.0,246.1 485.0,246.9 488.0,247.6 491.0,248.2 494.0,248.8 497.0,249.4 500.0,250.0" fill="none" stroke="#b91c1c" stroke-width="2.2"/>
<polyline points="320.0,250.0 323.0,248.9 326.0,247.7 329.0,246.4 332.0,245.1 335.0,243.7 338.0,242.3 341.0,240.8 344.0,239.1 347.0,237.5 350.0,235.7 353.0,233.9 356.0,232.0 359.0,230.0 362.0,228.0 365.0,225.9 368.0,223.7 371.0,221.4 374.0,219.1 377.0,216.7 380.0,214.2 383.0,211.7 386.0,209.1 389.0,206.4 392.0,203.7 395.0,200.9 398.0,198.1 401.0,195.2 404.0,192.2 407.0,189.2 410.0,186.1 413.0,183.0 416.0,179.9 419.0,176.7 422.0,173.4 425.0,170.2 428.0,166.9 431.0,163.6 434.0,160.2 437.0,156.9 440.0,153.5 443.0,150.1 446.0,146.7 449.0,143.3 452.0,139.9 455.0,136.6 458.0,133.2 461.0,129.9 464.0,126.5 467.0,123.2 470.0,120.0 473.0,116.7 476.0,113.5 479.0,110.4 482.0,107.3 485.0,104.2 488.0,101.3 491.0,98.3 494.0,95.5 497.0,92.7 500.0,90.0" fill="none" stroke="#1d4ed8" stroke-width="2.2"/>
<polyline points="320.0,170.0 323.0,170.2 326.0,170.4 329.0,170.6 332.0,170.8 335.0,170.9 338.0,170.9 341.0,170.9 344.0,170.9 347.0,170.8 350.0,170.7 353.0,170.5 356.0,170.3 359.0,170.0 362.0,169.6 365.0,169.2 368.0,168.7 371.0,168.1 374.0,167.5 377.0,166.8 380.0,166.0 383.0,165.1 386.0,164.2 389.0,163.2 392.0,162.1 395.0,161.0 398.0,159.8 401.0,158.5 404.0,157.1 407.0,155.7 410.0,154.2 413.0,152.6 416.0,151.0 419.0,149.2 422.0,147.5 425.0,145.6 428.0,143.7 431.0,141.8 434.0,139.8 437.0,137.7 440.0,135.6 443.0,133.5 446.0,131.3 449.0,129.0 452.0,126.8 455.0,124.5 458.0,122.2 461.0,119.9 464.0,117.5 467.0,115.2 470.0,112.8 473.0,110.5 476.0,108.1 479.0,105.8 482.0,103.4 485.0,101.1 488.0,98.8 491.0,96.6 494.0,94.3 497.0,92.1 500.0,90.0" fill="none" stroke="#047857" stroke-width="2.6"/>
<text x="314" y="175" text-anchor="end" font-weight="700">p₁°</text><text x="506" y="95" font-weight="700">p₂°</text>
<text x="320" y="268" text-anchor="middle" font-size="12">x₁ = 1</text><text x="500" y="268" text-anchor="middle" font-size="12">x₂ = 1</text>
<text x="410.0" y="268" text-anchor="middle" font-size="12">mole fraction</text>
<text x="410.0" y="294" text-anchor="middle" font-weight="700">(b) Negative deviation</text>
<text x="410.0" y="312" text-anchor="middle" font-size="12">e.g. chloroform + acetone</text>
<text x="332" y="156" fill="#047857" font-weight="700" font-size="12">p(total)</text>
</g></svg>
"""),
("boiling", "A solution has a lower vapour pressure than the pure solvent, so it reaches 1 atm only at a higher temperature: the boiling point rises by ΔTb.", """
<svg viewBox="0 0 560 340" role="img" aria-labelledby="t-bp" xmlns="http://www.w3.org/2000/svg">
<title id="t-bp">Vapour pressure against temperature for a pure solvent and a solution, showing elevation of boiling point</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<line x1="80" y1="270" x2="470" y2="270" stroke="#3a4a63" stroke-width="2"/><line x1="80" y1="270" x2="80" y2="30" stroke="#3a4a63" stroke-width="2"/>
<line x1="80" y1="120" x2="470" y2="120" stroke="#6b7280" stroke-dasharray="6 4"/>
<text x="72" y="125" text-anchor="end">1 atm</text>
<polyline points="100.0,264.0 101.0,263.9 102.0,263.8 103.0,263.7 104.0,263.6 105.0,263.5 106.0,263.4 107.0,263.3 108.0,263.3 109.0,263.2 110.0,263.0 111.0,262.9 112.0,262.8 113.0,262.7 114.0,262.6 115.0,262.5 116.0,262.4 117.0,262.3 118.0,262.2 119.0,262.1 120.0,261.9 121.0,261.8 122.0,261.7 123.0,261.6 124.0,261.5 125.0,261.3 126.0,261.2 127.0,261.1 128.0,260.9 129.0,260.8 130.0,260.7 131.0,260.5 132.0,260.4 133.0,260.3 134.0,260.1 135.0,260.0 136.0,259.8 137.0,259.7 138.0,259.5 139.0,259.4 140.0,259.2 141.0,259.0 142.0,258.9 143.0,258.7 144.0,258.5 145.0,258.4 146.0,258.2 147.0,258.0 148.0,257.8 149.0,257.7 150.0,257.5 151.0,257.3 152.0,257.1 153.0,256.9 154.0,256.7 155.0,256.5 156.0,256.3 157.0,256.1 158.0,255.9 159.0,255.7 160.0,255.5 161.0,255.3 162.0,255.1 163.0,254.8 164.0,254.6 165.0,254.4 166.0,254.2 167.0,253.9 168.0,253.7 169.0,253.4 170.0,253.2 171.0,253.0 172.0,252.7 173.0,252.4 174.0,252.2 175.0,251.9 176.0,251.7 177.0,251.4 178.0,251.1 179.0,250.8 180.0,250.5 181.0,250.3 182.0,250.0 183.0,249.7 184.0,249.4 185.0,249.1 186.0,248.7 187.0,248.4 188.0,248.1 189.0,247.8 190.0,247.5 191.0,247.1 192.0,246.8 193.0,246.4 194.0,246.1 195.0,245.7 196.0,245.4 197.0,245.0 198.0,244.6 199.0,244.3 200.0,243.9 201.0,243.5 202.0,243.1 203.0,242.7 204.0,242.3 205.0,241.9 206.0,241.5 207.0,241.1 208.0,240.6 209.0,240.2 210.0,239.8 211.0,239.3 212.0,238.8 213.0,238.4 214.0,237.9 215.0,237.4 216.0,237.0 217.0,236.5 218.0,236.0 219.0,235.5 220.0,235.0 221.0,234.4 222.0,233.9 223.0,233.4 224.0,232.8 225.0,232.3 226.0,231.7 227.0,231.2 228.0,230.6 229.0,230.0 230.0,229.4 231.0,228.8 232.0,228.2 233.0,227.6 234.0,227.0 235.0,226.3 236.0,225.7 237.0,225.0 238.0,224.3 239.0,223.7 240.0,223.0 241.0,222.3 242.0,221.6 243.0,220.9 244.0,220.1 245.0,219.4 246.0,218.6 247.0,217.9 248.0,217.1 249.0,216.3 250.0,215.5 251.0,214.7 252.0,213.9 253.0,213.1 254.0,212.2 255.0,211.4 256.0,210.5 257.0,209.6 258.0,208.7 259.0,207.8 260.0,206.9 261.0,206.0 262.0,205.0 263.0,204.1 264.0,203.1 265.0,202.1 266.0,201.1 267.0,200.1 268.0,199.0 269.0,198.0 270.0,196.9 271.0,195.8 272.0,194.7 273.0,193.6 274.0,192.5 275.0,191.3 276.0,190.2 277.0,189.0 278.0,187.8 279.0,186.6 280.0,185.3 281.0,184.1 282.0,182.8 283.0,181.5 284.0,180.2 285.0,178.9 286.0,177.5 287.0,176.1 288.0,174.8 289.0,173.3 290.0,171.9 291.0,170.5 292.0,169.0 293.0,167.5 294.0,166.0 295.0,164.4 296.0,162.9 297.0,161.3 298.0,159.7 299.0,158.0 300.0,156.4 301.0,154.7 302.0,153.0 303.0,151.2 304.0,149.5 305.0,147.7 306.0,145.9 307.0,144.1 308.0,142.2 309.0,140.3 310.0,138.4 311.0,136.4 312.0,134.4 313.0,132.4 314.0,130.4 315.0,128.3 316.0,126.2 317.0,124.1 318.0,121.9 319.0,119.7 320.0,117.5 321.0,115.3 322.0,113.0 323.0,110.6 324.0,108.3 325.0,105.9 326.0,103.5 327.0,101.0 328.0,98.5 329.0,95.9 330.0,93.4 331.0,90.7 332.0,88.1 333.0,85.4 334.0,82.7 335.0,79.9 336.0,77.1 337.0,74.2 338.0,71.3 339.0,68.4 340.0,65.4 341.0,62.3 342.0,59.3 343.0,56.1 344.0,53.0 345.0,49.8 346.0,46.5" fill="none" stroke="#1d4ed8" stroke-width="2.6"/>
<polyline points="100.0,267.3 101.0,267.3 102.0,267.2 103.0,267.2 104.0,267.2 105.0,267.1 106.0,267.1 107.0,267.0 108.0,267.0 109.0,266.9 110.0,266.9 111.0,266.9 112.0,266.8 113.0,266.8 114.0,266.7 115.0,266.7 116.0,266.6 117.0,266.6 118.0,266.5 119.0,266.5 120.0,266.4 121.0,266.4 122.0,266.3 123.0,266.3 124.0,266.2 125.0,266.1 126.0,266.1 127.0,266.0 128.0,266.0 129.0,265.9 130.0,265.8 131.0,265.8 132.0,265.7 133.0,265.7 134.0,265.6 135.0,265.5 136.0,265.5 137.0,265.4 138.0,265.3 139.0,265.3 140.0,265.2 141.0,265.1 142.0,265.0 143.0,265.0 144.0,264.9 145.0,264.8 146.0,264.7 147.0,264.7 148.0,264.6 149.0,264.5 150.0,264.4 151.0,264.3 152.0,264.3 153.0,264.2 154.0,264.1 155.0,264.0 156.0,263.9 157.0,263.8 158.0,263.7 159.0,263.6 160.0,263.5 161.0,263.4 162.0,263.3 163.0,263.3 164.0,263.2 165.0,263.0 166.0,262.9 167.0,262.8 168.0,262.7 169.0,262.6 170.0,262.5 171.0,262.4 172.0,262.3 173.0,262.2 174.0,262.1 175.0,261.9 176.0,261.8 177.0,261.7 178.0,261.6 179.0,261.5 180.0,261.3 181.0,261.2 182.0,261.1 183.0,260.9 184.0,260.8 185.0,260.7 186.0,260.5 187.0,260.4 188.0,260.3 189.0,260.1 190.0,260.0 191.0,259.8 192.0,259.7 193.0,259.5 194.0,259.4 195.0,259.2 196.0,259.0 197.0,258.9 198.0,258.7 199.0,258.5 200.0,258.4 201.0,258.2 202.0,258.0 203.0,257.8 204.0,257.7 205.0,257.5 206.0,257.3 207.0,257.1 208.0,256.9 209.0,256.7 210.0,256.5 211.0,256.3 212.0,256.1 213.0,255.9 214.0,255.7 215.0,255.5 216.0,255.3 217.0,255.1 218.0,254.8 219.0,254.6 220.0,254.4 221.0,254.2 222.0,253.9 223.0,253.7 224.0,253.4 225.0,253.2 226.0,253.0 227.0,252.7 228.0,252.4 229.0,252.2 230.0,251.9 231.0,251.7 232.0,251.4 233.0,251.1 234.0,250.8 235.0,250.5 236.0,250.3 237.0,250.0 238.0,249.7 239.0,249.4 240.0,249.1 241.0,248.7 242.0,248.4 243.0,248.1 244.0,247.8 245.0,247.5 246.0,247.1 247.0,246.8 248.0,246.4 249.0,246.1 250.0,245.7 251.0,245.4 252.0,245.0 253.0,244.6 254.0,244.3 255.0,243.9 256.0,243.5 257.0,243.1 258.0,242.7 259.0,242.3 260.0,241.9 261.0,241.5 262.0,241.1 263.0,240.6 264.0,240.2 265.0,239.8 266.0,239.3 267.0,238.8 268.0,238.4 269.0,237.9 270.0,237.4 271.0,237.0 272.0,236.5 273.0,236.0 274.0,235.5 275.0,235.0 276.0,234.4 277.0,233.9 278.0,233.4 279.0,232.8 280.0,232.3 281.0,231.7 282.0,231.2 283.0,230.6 284.0,230.0 285.0,229.4 286.0,228.8 287.0,228.2 288.0,227.6 289.0,227.0 290.0,226.3 291.0,225.7 292.0,225.0 293.0,224.3 294.0,223.7 295.0,223.0 296.0,222.3 297.0,221.6 298.0,220.9 299.0,220.1 300.0,219.4 301.0,218.6 302.0,217.9 303.0,217.1 304.0,216.3 305.0,215.5 306.0,214.7 307.0,213.9 308.0,213.1 309.0,212.2 310.0,211.4 311.0,210.5 312.0,209.6 313.0,208.7 314.0,207.8 315.0,206.9 316.0,206.0 317.0,205.0 318.0,204.1 319.0,203.1 320.0,202.1 321.0,201.1 322.0,200.1 323.0,199.0 324.0,198.0 325.0,196.9 326.0,195.8 327.0,194.7 328.0,193.6 329.0,192.5 330.0,191.3 331.0,190.2 332.0,189.0 333.0,187.8 334.0,186.6 335.0,185.3 336.0,184.1 337.0,182.8 338.0,181.5 339.0,180.2 340.0,178.9 341.0,177.5 342.0,176.1 343.0,174.8 344.0,173.3 345.0,171.9 346.0,170.5 347.0,169.0 348.0,167.5 349.0,166.0 350.0,164.4 351.0,162.9 352.0,161.3 353.0,159.7 354.0,158.0 355.0,156.4 356.0,154.7 357.0,153.0 358.0,151.2 359.0,149.5 360.0,147.7 361.0,145.9 362.0,144.1 363.0,142.2 364.0,140.3 365.0,138.4 366.0,136.4 367.0,134.4 368.0,132.4 369.0,130.4 370.0,128.3 371.0,126.2 372.0,124.1 373.0,121.9 374.0,119.7 375.0,117.5 376.0,115.3 377.0,113.0 378.0,110.6 379.0,108.3 380.0,105.9 381.0,103.5 382.0,101.0 383.0,98.5 384.0,95.9 385.0,93.4 386.0,90.7 387.0,88.1 388.0,85.4 389.0,82.7 390.0,79.9 391.0,77.1 392.0,74.2 393.0,71.3 394.0,68.4 395.0,65.4 396.0,62.3 397.0,59.3 398.0,56.1 399.0,53.0 400.0,49.8 401.0,46.5" fill="none" stroke="#b91c1c" stroke-width="2.6"/>
<line x1="318.9" y1="120" x2="318.9" y2="270" stroke="#6b7280" stroke-dasharray="3 3"/>
<line x1="373.9" y1="120" x2="373.9" y2="270" stroke="#6b7280" stroke-dasharray="3 3"/>
<text x="318.9" y="290" text-anchor="middle" font-weight="700">T<tspan dy="4" font-size="10">b</tspan><tspan dy="-4">°</tspan></text><text x="373.9" y="290" text-anchor="middle" font-weight="700">T<tspan dy="4" font-size="10">b</tspan></text>
<path d="M321.9 238 L370.9 238" stroke="#047857" stroke-width="2" marker-start="url(#ah1)" marker-end="url(#ah2)"/>
<text x="346.4" y="230" text-anchor="middle" fill="#047857" font-weight="700">ΔT<tspan dy="4" font-size="10">b</tspan></text>
<defs><marker id="ah1" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M10 0 L0 5 L10 10z" fill="#047857"/></marker><marker id="ah2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#047857"/></marker></defs>
<text x="275.0" y="314" text-anchor="middle">Temperature / K →</text>
<text x="24" y="160" transform="rotate(-90 24 160)" text-anchor="middle">Vapour pressure</text>
<line x1="259" y1="208" x2="209" y2="148" stroke="#6b7280"/><text x="129" y="142" fill="#1d4ed8" font-weight="700">pure solvent</text>
<line x1="392" y1="75" x2="414" y2="89" stroke="#6b7280"/><text x="417" y="94" fill="#b91c1c" font-weight="700">solution</text>
</g></svg>
"""),
("freezing", "The freezing point is where the liquid's vapour-pressure curve meets the solid's. The solution's curve meets it at a lower temperature: the freezing point falls by ΔTf.", """
<svg viewBox="0 0 560 360" role="img" aria-labelledby="t-fp" xmlns="http://www.w3.org/2000/svg">
<title id="t-fp">Vapour pressure against temperature for solid solvent, liquid solvent and solution, showing depression of freezing point</title>
<defs><marker id="fh1" viewBox="0 0 10 10" refX="1" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M10 0 L0 5 L10 10z" fill="#047857"/></marker><marker id="fh2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#047857"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<line x1="80" y1="290" x2="470" y2="290" stroke="#3a4a63" stroke-width="2"/><line x1="80" y1="290" x2="80" y2="40" stroke="#3a4a63" stroke-width="2"/>
<polyline points="110.0,285.9 111.0,285.8 112.0,285.7 113.0,285.7 114.0,285.6 115.0,285.5 116.0,285.4 117.0,285.4 118.0,285.3 119.0,285.2 120.0,285.1 121.0,285.1 122.0,285.0 123.0,284.9 124.0,284.8 125.0,284.7 126.0,284.6 127.0,284.5 128.0,284.4 129.0,284.3 130.0,284.3 131.0,284.2 132.0,284.1 133.0,284.0 134.0,283.9 135.0,283.8 136.0,283.6 137.0,283.5 138.0,283.4 139.0,283.3 140.0,283.2 141.0,283.1 142.0,283.0 143.0,282.9 144.0,282.7 145.0,282.6 146.0,282.5 147.0,282.4 148.0,282.2 149.0,282.1 150.0,282.0 151.0,281.8 152.0,281.7 153.0,281.6 154.0,281.4 155.0,281.3 156.0,281.1 157.0,281.0 158.0,280.8 159.0,280.7 160.0,280.5 161.0,280.4 162.0,280.2 163.0,280.0 164.0,279.9 165.0,279.7 166.0,279.5 167.0,279.4 168.0,279.2 169.0,279.0 170.0,278.8 171.0,278.6 172.0,278.4 173.0,278.2 174.0,278.0 175.0,277.8 176.0,277.6 177.0,277.4 178.0,277.2 179.0,277.0 180.0,276.8 181.0,276.6 182.0,276.3 183.0,276.1 184.0,275.9 185.0,275.6 186.0,275.4 187.0,275.1 188.0,274.9 189.0,274.6 190.0,274.4 191.0,274.1 192.0,273.9 193.0,273.6 194.0,273.3 195.0,273.0 196.0,272.7 197.0,272.4 198.0,272.2 199.0,271.9 200.0,271.5 201.0,271.2 202.0,270.9 203.0,270.6 204.0,270.3 205.0,269.9 206.0,269.6 207.0,269.3 208.0,268.9 209.0,268.6 210.0,268.2 211.0,267.8 212.0,267.5 213.0,267.1 214.0,266.7 215.0,266.3 216.0,265.9 217.0,265.5 218.0,265.1 219.0,264.7 220.0,264.2 221.0,263.8 222.0,263.4 223.0,262.9 224.0,262.5 225.0,262.0 226.0,261.5 227.0,261.1 228.0,260.6 229.0,260.1 230.0,259.6 231.0,259.1 232.0,258.5 233.0,258.0 234.0,257.5 235.0,256.9 236.0,256.4 237.0,255.8 238.0,255.2 239.0,254.7 240.0,254.1 241.0,253.5 242.0,252.8 243.0,252.2 244.0,251.6 245.0,250.9 246.0,250.3 247.0,249.6 248.0,248.9 249.0,248.2 250.0,247.5 251.0,246.8 252.0,246.1 253.0,245.4 254.0,244.6 255.0,243.9 256.0,243.1 257.0,242.3 258.0,241.5 259.0,240.7 260.0,239.8 261.0,239.0 262.0,238.1 263.0,237.3 264.0,236.4 265.0,235.5 266.0,234.6 267.0,233.6 268.0,232.7 269.0,231.7 270.0,230.7 271.0,229.8 272.0,228.7 273.0,227.7 274.0,226.7 275.0,225.6 276.0,224.5 277.0,223.4 278.0,222.3 279.0,221.2 280.0,220.0 281.0,218.8 282.0,217.6 283.0,216.4 284.0,215.2 285.0,213.9 286.0,212.6 287.0,211.3 288.0,210.0 289.0,208.7 290.0,207.3 291.0,205.9 292.0,204.5 293.0,203.1 294.0,201.6 295.0,200.1 296.0,198.6 297.0,197.1 298.0,195.5 299.0,193.9 300.0,192.3 301.0,190.7 302.0,189.0 303.0,187.3 304.0,185.6 305.0,183.8 306.0,182.0 307.0,180.2 308.0,178.4 309.0,176.5 310.0,174.6 311.0,172.6 312.0,170.7 313.0,168.7 314.0,166.6 315.0,164.6 316.0,162.5 317.0,160.3 318.0,158.1 319.0,155.9 320.0,153.7 321.0,151.4 322.0,149.0 323.0,146.7 324.0,144.3 325.0,141.8 326.0,139.3 327.0,136.8 328.0,134.2 329.0,131.6 330.0,128.9 331.0,126.2 332.0,123.5 333.0,120.7 334.0,117.8 335.0,114.9 336.0,112.0" fill="none" stroke="#6d28d9" stroke-width="2.6"/>
<polyline points="200.0,243.1 201.0,242.8 202.0,242.6 203.0,242.4 204.0,242.1 205.0,241.9 206.0,241.6 207.0,241.4 208.0,241.2 209.0,240.9 210.0,240.7 211.0,240.4 212.0,240.2 213.0,239.9 214.0,239.7 215.0,239.4 216.0,239.2 217.0,238.9 218.0,238.7 219.0,238.4 220.0,238.1 221.0,237.9 222.0,237.6 223.0,237.4 224.0,237.1 225.0,236.8 226.0,236.6 227.0,236.3 228.0,236.0 229.0,235.8 230.0,235.5 231.0,235.2 232.0,234.9 233.0,234.7 234.0,234.4 235.0,234.1 236.0,233.8 237.0,233.5 238.0,233.3 239.0,233.0 240.0,232.7 241.0,232.4 242.0,232.1 243.0,231.8 244.0,231.5 245.0,231.2 246.0,230.9 247.0,230.6 248.0,230.3 249.0,230.1 250.0,229.8 251.0,229.4 252.0,229.1 253.0,228.8 254.0,228.5 255.0,228.2 256.0,227.9 257.0,227.6 258.0,227.3 259.0,227.0 260.0,226.7 261.0,226.3 262.0,226.0 263.0,225.7 264.0,225.4 265.0,225.1 266.0,224.7 267.0,224.4 268.0,224.1 269.0,223.7 270.0,223.4 271.0,223.1 272.0,222.7 273.0,222.4 274.0,222.1 275.0,221.7 276.0,221.4 277.0,221.0 278.0,220.7 279.0,220.3 280.0,220.0 281.0,219.6 282.0,219.3 283.0,218.9 284.0,218.6 285.0,218.2 286.0,217.9 287.0,217.5 288.0,217.1 289.0,216.8 290.0,216.4 291.0,216.0 292.0,215.7 293.0,215.3 294.0,214.9 295.0,214.5 296.0,214.2 297.0,213.8 298.0,213.4 299.0,213.0 300.0,212.6 301.0,212.3 302.0,211.9 303.0,211.5 304.0,211.1 305.0,210.7 306.0,210.3 307.0,209.9 308.0,209.5 309.0,209.1 310.0,208.7 311.0,208.3 312.0,207.9 313.0,207.4 314.0,207.0 315.0,206.6 316.0,206.2 317.0,205.8 318.0,205.4 319.0,204.9 320.0,204.5 321.0,204.1 322.0,203.6 323.0,203.2 324.0,202.8 325.0,202.3 326.0,201.9 327.0,201.5 328.0,201.0 329.0,200.6 330.0,200.1 331.0,199.7 332.0,199.2 333.0,198.8 334.0,198.3 335.0,197.8 336.0,197.4 337.0,196.9 338.0,196.5 339.0,196.0 340.0,195.5 341.0,195.0 342.0,194.6 343.0,194.1 344.0,193.6 345.0,193.1 346.0,192.6 347.0,192.1 348.0,191.7 349.0,191.2 350.0,190.7 351.0,190.2 352.0,189.7 353.0,189.2 354.0,188.7 355.0,188.2 356.0,187.6 357.0,187.1 358.0,186.6 359.0,186.1 360.0,185.6 361.0,185.0 362.0,184.5 363.0,184.0 364.0,183.5 365.0,182.9 366.0,182.4 367.0,181.9 368.0,181.3 369.0,180.8 370.0,180.2 371.0,179.7 372.0,179.1 373.0,178.6 374.0,178.0 375.0,177.4 376.0,176.9 377.0,176.3 378.0,175.7 379.0,175.2 380.0,174.6 381.0,174.0 382.0,173.4 383.0,172.8 384.0,172.3 385.0,171.7 386.0,171.1 387.0,170.5 388.0,169.9 389.0,169.3 390.0,168.7 391.0,168.1 392.0,167.5 393.0,166.8 394.0,166.2 395.0,165.6 396.0,165.0 397.0,164.4 398.0,163.7 399.0,163.1 400.0,162.5 401.0,161.8 402.0,161.2 403.0,160.5 404.0,159.9 405.0,159.2 406.0,158.6 407.0,157.9 408.0,157.2 409.0,156.6 410.0,155.9 411.0,155.2 412.0,154.6 413.0,153.9 414.0,153.2 415.0,152.5 416.0,151.8 417.0,151.1 418.0,150.4 419.0,149.7 420.0,149.0 421.0,148.3 422.0,147.6 423.0,146.9 424.0,146.2 425.0,145.5 426.0,144.7 427.0,144.0 428.0,143.3 429.0,142.5 430.0,141.8 431.0,141.1 432.0,140.3 433.0,139.6 434.0,138.8 435.0,138.1 436.0,137.3 437.0,136.5 438.0,135.8 439.0,135.0 440.0,134.2 441.0,133.4 442.0,132.6 443.0,131.9 444.0,131.1 445.0,130.3 446.0,129.5 447.0,128.7 448.0,127.9 449.0,127.0 450.0,126.2 451.0,125.4 452.0,124.6 453.0,123.7 454.0,122.9 455.0,122.1 456.0,121.2 457.0,120.4 458.0,119.5 459.0,118.7 460.0,117.8 461.0,117.0 462.0,116.1 463.0,115.2 464.0,114.3 465.0,113.5 466.0,112.6 467.0,111.7 468.0,110.8 469.0,109.9 470.0,109.0" fill="none" stroke="#1d4ed8" stroke-width="2.6"/>
<polyline points="130.0,273.6 131.0,273.5 132.0,273.4 133.0,273.3 134.0,273.2 135.0,273.2 136.0,273.1 137.0,273.0 138.0,272.9 139.0,272.8 140.0,272.7 141.0,272.7 142.0,272.6 143.0,272.5 144.0,272.4 145.0,272.3 146.0,272.2 147.0,272.1 148.0,272.0 149.0,271.9 150.0,271.9 151.0,271.8 152.0,271.7 153.0,271.6 154.0,271.5 155.0,271.4 156.0,271.3 157.0,271.2 158.0,271.1 159.0,271.0 160.0,270.9 161.0,270.8 162.0,270.7 163.0,270.6 164.0,270.5 165.0,270.4 166.0,270.3 167.0,270.2 168.0,270.1 169.0,270.0 170.0,269.9 171.0,269.8 172.0,269.7 173.0,269.6 174.0,269.5 175.0,269.4 176.0,269.3 177.0,269.2 178.0,269.1 179.0,269.0 180.0,268.9 181.0,268.8 182.0,268.7 183.0,268.6 184.0,268.5 185.0,268.4 186.0,268.3 187.0,268.2 188.0,268.1 189.0,267.9 190.0,267.8 191.0,267.7 192.0,267.6 193.0,267.5 194.0,267.4 195.0,267.3 196.0,267.2 197.0,267.0 198.0,266.9 199.0,266.8 200.0,266.7 201.0,266.6 202.0,266.5 203.0,266.3 204.0,266.2 205.0,266.1 206.0,266.0 207.0,265.9 208.0,265.7 209.0,265.6 210.0,265.5 211.0,265.4 212.0,265.3 213.0,265.1 214.0,265.0 215.0,264.9 216.0,264.8 217.0,264.6 218.0,264.5 219.0,264.4 220.0,264.2 221.0,264.1 222.0,264.0 223.0,263.9 224.0,263.7 225.0,263.6 226.0,263.5 227.0,263.3 228.0,263.2 229.0,263.1 230.0,262.9 231.0,262.8 232.0,262.7 233.0,262.5 234.0,262.4 235.0,262.2 236.0,262.1 237.0,262.0 238.0,261.8 239.0,261.7 240.0,261.5 241.0,261.4 242.0,261.3 243.0,261.1 244.0,261.0 245.0,260.8 246.0,260.7 247.0,260.5 248.0,260.4 249.0,260.2 250.0,260.1 251.0,259.9 252.0,259.8 253.0,259.6 254.0,259.5 255.0,259.3 256.0,259.2 257.0,259.0 258.0,258.9 259.0,258.7 260.0,258.5 261.0,258.4 262.0,258.2 263.0,258.1 264.0,257.9 265.0,257.8 266.0,257.6 267.0,257.4 268.0,257.3 269.0,257.1 270.0,256.9 271.0,256.8 272.0,256.6 273.0,256.4 274.0,256.3 275.0,256.1 276.0,255.9 277.0,255.8 278.0,255.6 279.0,255.4 280.0,255.2 281.0,255.1 282.0,254.9 283.0,254.7 284.0,254.5 285.0,254.4 286.0,254.2 287.0,254.0 288.0,253.8 289.0,253.6 290.0,253.5 291.0,253.3 292.0,253.1 293.0,252.9 294.0,252.7 295.0,252.5 296.0,252.3 297.0,252.2 298.0,252.0 299.0,251.8 300.0,251.6 301.0,251.4 302.0,251.2 303.0,251.0 304.0,250.8 305.0,250.6 306.0,250.4 307.0,250.2 308.0,250.0 309.0,249.8 310.0,249.6 311.0,249.4 312.0,249.2 313.0,249.0 314.0,248.8 315.0,248.6 316.0,248.4 317.0,248.2 318.0,248.0 319.0,247.8 320.0,247.5 321.0,247.3 322.0,247.1 323.0,246.9 324.0,246.7 325.0,246.5 326.0,246.2 327.0,246.0 328.0,245.8 329.0,245.6 330.0,245.4 331.0,245.1 332.0,244.9 333.0,244.7 334.0,244.5 335.0,244.2 336.0,244.0 337.0,243.8 338.0,243.5 339.0,243.3 340.0,243.1 341.0,242.8 342.0,242.6 343.0,242.4 344.0,242.1 345.0,241.9 346.0,241.6 347.0,241.4 348.0,241.2 349.0,240.9 350.0,240.7 351.0,240.4 352.0,240.2 353.0,239.9 354.0,239.7 355.0,239.4 356.0,239.2 357.0,238.9 358.0,238.7 359.0,238.4 360.0,238.1 361.0,237.9 362.0,237.6 363.0,237.4 364.0,237.1 365.0,236.8 366.0,236.6 367.0,236.3 368.0,236.0 369.0,235.8 370.0,235.5 371.0,235.2 372.0,234.9 373.0,234.7 374.0,234.4 375.0,234.1 376.0,233.8 377.0,233.5 378.0,233.3 379.0,233.0 380.0,232.7 381.0,232.4 382.0,232.1 383.0,231.8 384.0,231.5 385.0,231.2 386.0,230.9 387.0,230.6 388.0,230.3 389.0,230.1 390.0,229.8 391.0,229.4 392.0,229.1 393.0,228.8 394.0,228.5 395.0,228.2 396.0,227.9 397.0,227.6 398.0,227.3 399.0,227.0 400.0,226.7 401.0,226.3 402.0,226.0 403.0,225.7 404.0,225.4 405.0,225.1 406.0,224.7 407.0,224.4 408.0,224.1 409.0,223.7 410.0,223.4 411.0,223.1 412.0,222.7 413.0,222.4 414.0,222.1 415.0,221.7 416.0,221.4 417.0,221.0 418.0,220.7 419.0,220.3 420.0,220.0 421.0,219.6 422.0,219.3 423.0,218.9 424.0,218.6 425.0,218.2 426.0,217.9 427.0,217.5 428.0,217.1 429.0,216.8 430.0,216.4 431.0,216.0 432.0,215.7 433.0,215.3 434.0,214.9 435.0,214.5 436.0,214.2 437.0,213.8 438.0,213.4 439.0,213.0 440.0,212.6 441.0,212.3 442.0,211.9 443.0,211.5 444.0,211.1 445.0,210.7 446.0,210.3 447.0,209.9 448.0,209.5 449.0,209.1 450.0,208.7 451.0,208.3 452.0,207.9 453.0,207.4 454.0,207.0 455.0,206.6 456.0,206.2 457.0,205.8 458.0,205.4 459.0,204.9 460.0,204.5 461.0,204.1 462.0,203.6 463.0,203.2 464.0,202.8 465.0,202.3 466.0,201.9 467.0,201.5 468.0,201.0 469.0,200.6 470.0,200.1" fill="none" stroke="#b91c1c" stroke-width="2.6"/>
<circle cx="280" cy="220.0" r="3.5" fill="#1f2937"/><circle cx="220.0" cy="264.2" r="3.5" fill="#1f2937"/>
<line x1="280" y1="220.0" x2="280" y2="290" stroke="#6b7280" stroke-dasharray="3 3"/>
<line x1="220.0" y1="264.2" x2="220.0" y2="290" stroke="#6b7280" stroke-dasharray="3 3"/>
<text x="220.0" y="310" text-anchor="middle" font-weight="700">T<tspan dy="4" font-size="10">f</tspan></text><text x="280" y="310" text-anchor="middle" font-weight="700">T<tspan dy="4" font-size="10">f</tspan><tspan dy="-4">°</tspan></text>
<path d="M223.0 281 L277 281" stroke="#047857" stroke-width="2" marker-start="url(#fh1)" marker-end="url(#fh2)"/>
<text x="288" y="285" fill="#047857" font-weight="700">ΔT<tspan dy="4" font-size="10">f</tspan></text>
<text x="275.0" y="336" text-anchor="middle">Temperature / K →</text>
<text x="24" y="170" transform="rotate(-90 24 170)" text-anchor="middle">Vapour pressure</text>
<line x1="292" y1="200" x2="261" y2="188" stroke="#6b7280"/><text x="257" y="176" text-anchor="end" fill="#6d28d9" font-weight="700">frozen solvent</text><text x="257" y="192" text-anchor="end" fill="#6d28d9">(solid)</text>
<line x1="400" y1="162" x2="370" y2="122" stroke="#6b7280"/><text x="250" y="116" fill="#1d4ed8" font-weight="700">liquid solvent</text>
<line x1="440" y1="213" x2="446" y2="247" stroke="#6b7280"/><text x="410" y="263" fill="#b91c1c" font-weight="700">solution</text>
</g></svg>
"""),
("osmosis", "(a) Solvent flows through the semipermeable membrane into the solution until the extra height h balances the osmotic pressure. (b) A pressure greater than π reverses the flow and pushes fresh water out of sea water.", """
<svg viewBox="0 0 560 340" role="img" aria-labelledby="t-os" xmlns="http://www.w3.org/2000/svg">
<title id="t-os">Osmosis and reverse osmosis through a semipermeable membrane</title>
<defs><marker id="oa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#047857"/></marker>
<marker id="ob" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#b91c1c"/></marker>
<marker id="oh" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<!-- (a) osmosis -->
<rect x="32" y="170" width="97" height="89" fill="#e0f2fe"/>
<rect x="131" y="130" width="97" height="129" fill="#93c5fd"/>
<g fill="#1e3a8a"><circle cx="150" cy="160" r="2.6"/><circle cx="185" cy="148" r="2.6"/><circle cx="210" cy="175" r="2.6"/><circle cx="160" cy="205" r="2.6"/><circle cx="198" cy="225" r="2.6"/><circle cx="215" cy="245" r="2.6"/><circle cx="145" cy="240" r="2.6"/><circle cx="178" cy="190" r="2.6"/></g>
<path d="M30 60 L30 260 L230 260 L230 60" fill="none" stroke="#3a4a63" stroke-width="2.4"/>
<line x1="130" y1="60" x2="130" y2="260" stroke="#92400e" stroke-width="3" stroke-dasharray="6 4"/>
<line x1="32" y1="170" x2="128" y2="170" stroke="#2563eb" stroke-width="1.5"/>
<line x1="132" y1="130" x2="228" y2="130" stroke="#1d4ed8" stroke-width="1.5"/>
<line x1="98" y1="225" x2="164" y2="225" stroke="#047857" stroke-width="2.6" marker-end="url(#oa)"/>
<line x1="132" y1="170" x2="262" y2="170" stroke="#6b7280" stroke-dasharray="3 3"/>
<line x1="252" y1="167" x2="252" y2="133" stroke="#1f2937" stroke-width="1.6" marker-start="url(#oh)" marker-end="url(#oh)"/>
<line x1="232" y1="130" x2="262" y2="130" stroke="#6b7280" stroke-dasharray="3 3"/>
<text x="258" y="154" font-weight="700">h</text>
<text x="130" y="48" text-anchor="middle">semipermeable membrane</text>
<text x="80" y="280" text-anchor="middle">pure solvent</text>
<text x="180" y="280" text-anchor="middle">solution</text>
<text x="130" y="318" text-anchor="middle" font-weight="700">(a) Osmosis</text>
<!-- (b) reverse osmosis -->
<rect x="312" y="110" width="97" height="149" fill="#e0f2fe"/>
<rect x="411" y="150" width="97" height="109" fill="#93c5fd"/>
<g fill="#1e3a8a"><circle cx="430" cy="170" r="2.6"/><circle cx="470" cy="185" r="2.6"/><circle cx="495" cy="165" r="2.6"/><circle cx="440" cy="215" r="2.6"/><circle cx="485" cy="230" r="2.6"/><circle cx="455" cy="248" r="2.6"/><circle cx="500" cy="205" r="2.6"/></g>
<path d="M310 60 L310 260 L510 260 L510 60" fill="none" stroke="#3a4a63" stroke-width="2.4"/>
<line x1="410" y1="60" x2="410" y2="260" stroke="#92400e" stroke-width="3" stroke-dasharray="6 4"/>
<line x1="312" y1="110" x2="408" y2="110" stroke="#2563eb" stroke-width="1.5"/>
<rect x="412" y="136" width="96" height="14" fill="#9ca3af" stroke="#4b5563"/>
<rect x="455" y="66" width="10" height="70" fill="#9ca3af" stroke="#4b5563"/>
<line x1="432" y1="84" x2="432" y2="128" stroke="#b91c1c" stroke-width="2.4" marker-end="url(#ob)"/>
<line x1="488" y1="84" x2="488" y2="128" stroke="#b91c1c" stroke-width="2.4" marker-end="url(#ob)"/>
<text x="460" y="52" text-anchor="middle" fill="#b91c1c" font-weight="700">pressure &gt; π</text>
<line x1="442" y1="225" x2="376" y2="225" stroke="#047857" stroke-width="2.6" marker-end="url(#oa)"/>
<line x1="518" y1="143" x2="508" y2="143" stroke="#6b7280"/>
<text x="521" y="147" font-size="12">piston</text>
<text x="360" y="280" text-anchor="middle">fresh water</text>
<text x="460" y="280" text-anchor="middle">sea water</text>
<text x="410" y="318" text-anchor="middle" font-weight="700">(b) Reverse osmosis</text>
</g>
</svg>
"""),
],
"formulas": [
("Mass percentage", "(mass of solute ÷ mass of solution) × 100", "10 g glucose in 100 g solution = 10% (w/w)"),
("Parts per million", "(mass of solute ÷ mass of solution) × 10⁶", "2 g in 10⁶ g solution = 2 ppm"),
("Mole fraction", "x₂ = n₂/(n₁ + n₂); x₁ + x₂ = 1", "0.5 mol glycol + 5 mol water: x₂ = 0.0909"),
("Molarity", "M = n₂ / V(solution, L)", "0.5 mol in 250 mL solution = 2 M"),
("Molality", "m = n₂ / mass of solvent (kg)", "0.5 mol in 90 g water = 5.56 m"),
("Henry's law", "p = K_H × x", "x(N₂) = 0.8 bar ÷ 76 480 bar = 1.05 × 10⁻⁵"),
("Raoult's law", "p₁ = p₁° x₁; p(total) = p₁° x₁ + p₂° x₂", "p(total) = 12.8(0.25) + 3.85(0.75) = 6.09 kPa"),
("Vapour composition", "y₁ = p₁ / p(total)", "y(benzene) = 3.2/6.09 = 0.53"),
("Relative lowering of VP", "(p₁° − p₁)/p₁° = x₂ ≈ w₂M₁/(M₂w₁)", "x₂ = 0.0105 for 0.5 mol urea in 47 mol water"),
("Elevation of boiling point", "ΔTb = Kb × m; M₂ = 1000 w₂ Kb /(ΔTb w₁)", "Kb (water) = 0.52 K kg mol⁻¹"),
("Depression of freezing point", "ΔTf = Kf × m; M₂ = 1000 w₂ Kf /(ΔTf w₁)", "Kf (water) = 1.86, Kf (benzene) = 5.12 K kg mol⁻¹"),
("Osmotic pressure", "π = CRT = (n₂/V)RT; M₂ = w₂RT/(πV)", "R = 0.083 L bar mol⁻¹ K⁻¹"),
("van't Hoff factor", "i = normal M / abnormal M = observed / calculated property", "NaCl ≈ 2; ethanoic acid in benzene ≈ 0.5"),
("Degree of dissociation / association", "i = 1 + (n − 1)α; dimer: i = 1 − α/2", "i = 0.537 ⇒ α = 2(1 − 0.537) = 0.926"),
],
"worked": [
("31 g of ethylene glycol (C₂H₆O₂) is dissolved in 90 g of water. Find the mole fraction of ethylene glycol and the molality of the solution. (2 marks)", """
<ol>
<li>Molar mass of C₂H₆O₂ = 2(12) + 6(1) + 2(16) = 62 g mol⁻¹, so n₂ = 31/62 = 0.5 mol. Water: n₁ = 90/18 = 5.0 mol.</li>
<li>x₂ = n₂/(n₁ + n₂) = 0.5/5.5 = <b>0.0909</b> (and x₁ = 1 − 0.0909 = 0.909).</li>
<li>Molality m = n₂/mass of solvent in kg = 0.5/0.090 = <b>5.56 mol kg⁻¹</b>.</li>
</ol>
"""),
("Henry's law constant for nitrogen in water at 298 K is 76.48 kbar. If nitrogen exerts a partial pressure of 0.8 bar over water, find its mole fraction in water and the millimoles of N₂ dissolved in 1 L of water. (2 marks)", """
<ol>
<li>p = K<sub>H</sub>x ⇒ x = p/K<sub>H</sub> = 0.8 bar / 76 480 bar = <b>1.05 × 10⁻⁵</b>.</li>
<li>1 L of water ≈ 1000 g = 1000/18 = 55.5 mol. Since x is tiny, n(N₂) ≈ x × n(water) = 1.046 × 10⁻⁵ × 55.5 = 5.8 × 10⁻⁴ mol.</li>
</ol>
<p class="ans">About <b>0.58 millimol</b> of N₂ dissolves in 1 L of water.</p>
"""),
("The vapour pressure of pure water at 298 K is 23.8 mm Hg. 30 g of urea (NH₂CONH₂) is dissolved in 846 g of water. Calculate the vapour pressure of the solution and its relative lowering. (2 marks)", """
<ol>
<li>n(urea) = 30/60 = 0.5 mol; n(water) = 846/18 = 47.0 mol.</li>
<li>Relative lowering = x₂ = 0.5/(47.0 + 0.5) = <b>0.0105</b>.</li>
<li>p₁ = p₁°(1 − x₂) = 23.8 × (1 − 0.0105) = <b>23.55 mm Hg</b> (a lowering of 0.25 mm Hg).</li>
</ol>
"""),
("At 298 K the vapour pressures of pure benzene and pure toluene are 12.8 kPa and 3.85 kPa. A solution contains 1 mol of benzene and 3 mol of toluene. Assuming ideal behaviour, find the total vapour pressure and the mole fraction of benzene in the vapour. Comment on the result. (3 marks)", """
<ol>
<li>x(benzene) = 1/4 = 0.25; x(toluene) = 0.75.</li>
<li>Partial pressures (Raoult's law): p(benzene) = 12.8 × 0.25 = 3.20 kPa; p(toluene) = 3.85 × 0.75 = 2.89 kPa.</li>
<li>p<sub>total</sub> = 3.20 + 2.89 = <b>6.09 kPa</b>.</li>
<li>y(benzene) = p(benzene)/p<sub>total</sub> = 3.20/6.09 = <b>0.53</b> (y(toluene) = 0.47).</li>
</ol>
<p class="ans">Benzene is only 25% of the liquid but 53% of the vapour, because it is the <b>more volatile</b> component (higher p°). The vapour is always richer in the more volatile liquid.</p>
"""),
("What are positive and negative deviations from Raoult's law? Give one example of each, state the sign of Δ<sub>mix</sub>H, and name the type of azeotrope each can form. (3 marks)", """
<ol>
<li><b>Positive deviation:</b> the vapour pressure is higher than Raoult's law predicts because the A–B attractions are weaker than the A–A and B–B attractions. Example: ethanol + acetone (acetone breaks some hydrogen bonds between ethanol molecules). Δ<sub>mix</sub>H &gt; 0 (heat absorbed). Forms a <b>minimum-boiling azeotrope</b>, e.g. about 95% ethanol–water.</li>
<li><b>Negative deviation:</b> the vapour pressure is lower than predicted because the A–B attractions are stronger. Example: chloroform + acetone (hydrogen bond between the H of CHCl₃ and the O of acetone). Δ<sub>mix</sub>H &lt; 0 (heat released). Forms a <b>maximum-boiling azeotrope</b>, e.g. about 68% nitric acid–water.</li>
</ol>
"""),
("1.00 g of a non-electrolyte solute dissolved in 50 g of benzene lowers its freezing point by 0.40 K. K<sub>f</sub> for benzene is 5.12 K kg mol⁻¹. Find the molar mass of the solute. (2 marks)", """
<ol>
<li>M₂ = (1000 × w₂ × K<sub>f</sub>)/(ΔT<sub>f</sub> × w₁).</li>
<li>M₂ = (1000 × 1.00 × 5.12)/(0.40 × 50) = 5120/20.</li>
</ol>
<p class="ans">M₂ = <b>256 g mol⁻¹</b>.</p>
"""),
("A solution of 0.50 g of a polymer in 100 mL of water has an osmotic pressure of 3.0 × 10⁻³ bar at 27 °C. Find the molar mass of the polymer. Why is osmotic pressure preferred over other colligative properties for such substances? (3 marks)", """
<ol>
<li>T = 27 + 273 = 300 K; V = 0.100 L; R = 0.083 L bar mol⁻¹ K⁻¹.</li>
<li>M₂ = w₂RT/(πV) = (0.50 × 0.083 × 300)/(3.0 × 10⁻³ × 0.100) = 12.45/(3.0 × 10⁻⁴).</li>
<li>M₂ = <b>4.15 × 10⁴ g mol⁻¹</b> (41 500 g mol⁻¹).</li>
<li>Reasons: the measurement is made at room temperature, so polymers and biomolecules are not damaged by heating; π is large and measurable even for very dilute solutions, where ΔT<sub>f</sub> or ΔT<sub>b</sub> would be too small to measure accurately; molarity is used instead of molality.</li>
</ol>
"""),
("(a) What is the van't Hoff factor? Explain why the molar mass of KCl found from a colligative property is lower, and that of ethanoic acid in benzene higher, than the true value. (b) Find the freezing point of a solution of 5.85 g NaCl in 500 g water, assuming complete dissociation (K<sub>f</sub> = 1.86 K kg mol⁻¹). (c) 1.20 g of ethanoic acid (CH₃COOH) in 100 g of benzene lowers the freezing point by 0.55 K (K<sub>f</sub> = 5.12 K kg mol⁻¹). Find the van't Hoff factor and the degree of association. (5 marks)", """
<ol>
<li>(a) The van't Hoff factor i = normal molar mass ÷ abnormal molar mass (= observed ÷ calculated colligative property). KCl dissociates into K⁺ and Cl⁻, roughly doubling the number of particles; the colligative property is larger, so the calculated molar mass is <b>lower</b> (i ≈ 2). Ethanoic acid molecules pair up into hydrogen-bonded dimers in benzene, roughly halving the number of particles; the calculated molar mass is <b>higher</b> (i ≈ 0.5).</li>
<li>(b) n(NaCl) = 5.85/58.5 = 0.100 mol; m = 0.100/0.500 = 0.200 mol kg⁻¹. Complete dissociation NaCl → Na⁺ + Cl⁻ gives i = 2.</li>
<li>ΔT<sub>f</sub> = iK<sub>f</sub>m = 2 × 1.86 × 0.200 = 0.744 K, so T<sub>f</sub> = 273.15 − 0.744 = <b>272.41 K</b> (−0.744 °C).</li>
<li>(c) Observed molar mass: M = (1000 × 1.20 × 5.12)/(0.55 × 100) = <b>111.7 g mol⁻¹</b>. Normal molar mass of CH₃COOH = 60 g mol⁻¹.</li>
<li>i = 60/111.7 = <b>0.537</b>.</li>
<li>For 2CH₃COOH ⇌ (CH₃COOH)₂, starting from 1 mol: (1 − α) mol monomer and α/2 mol dimer remain, so i = 1 − α/2. Hence α = 2(1 − 0.537) = 0.926.</li>
</ol>
<p class="ans">Degree of association ≈ <b>92.6%</b> — most ethanoic acid molecules exist as dimers in benzene.</p>
"""),
],
"mistakes": [
("Molarity vs molality denominators", "Dividing moles of solute by the mass of the solution to get molality.", "Molality uses kg of SOLVENT; molarity uses litres of SOLUTION."),
("Saying molality changes with temperature", "“Molarity and molality both decrease on heating.”", "Only volume-based terms (molarity, % V/V, % w/V) change; molality and mole fraction do not."),
("Reading K_H the wrong way", "“A gas with a larger K_H is more soluble.”", "x = p/K_H, so a larger K_H means LOWER solubility at the same pressure."),
("Mixing up deviation and azeotrope type", "Linking positive deviation with a maximum-boiling azeotrope.", "Positive deviation (higher VP) → minimum-boiling; negative deviation (lower VP) → maximum-boiling."),
("Forgetting i for electrolytes", "Using ΔTf = Kf m for NaCl, CaCl₂ or K₂SO₄ solutions.", "Use ΔTf = i Kf m with i = 2, 3, 3 for complete dissociation."),
("Wrong units in π = CRT", "Using V in mL, T in °C, or R = 8.314 with pressure in bar.", "V in litres, T in kelvin, R = 0.083 L bar mol⁻¹ K⁻¹ (or 0.0821 L atm mol⁻¹ K⁻¹ for atm)."),
("Writing ΔTf as a negative number", "ΔTf = Tf − Tf° = −0.744 K.", "ΔTf = Tf° − Tf is positive; subtract it from 273.15 K to get the new freezing point."),
],
"revision": [
"Solution = homogeneous mixture; nine types by state of solute and solvent (e.g. H₂ in Pd, Na–Hg amalgam, Cu in Au).",
"Molality (mol per kg solvent), mole fraction, mass % and ppm do not depend on temperature; molarity does.",
"Like dissolves like; solubility of a solid rises with temperature if dissolving is endothermic.",
"Henry's law: p = K_H x — higher K_H means lower solubility; gas solubility falls as temperature rises.",
"Henry's law uses: soda bottles, scuba tanks with helium (bends), anoxia at high altitude.",
"Raoult's law: p₁ = p₁° x₁; p(total) = p₁° + (p₂° − p₁°) x₂ — a straight line for ideal solutions.",
"Vapour is richer in the more volatile component: y₁ = p₁/p(total).",
"Raoult's law is a special case of Henry's law with K_H = p°.",
"Ideal: ΔmixH = 0, ΔmixV = 0 (benzene + toluene, n-hexane + n-heptane).",
"Positive deviation (ethanol + acetone, CS₂ + acetone): weaker A–B forces, ΔmixH > 0, minimum-boiling azeotrope (95% ethanol).",
"Negative deviation (chloroform + acetone, HNO₃ + water): stronger A–B forces, ΔmixH < 0, maximum-boiling azeotrope (68% HNO₃).",
"Relative lowering of VP = x₂; ΔTb = Kb m; ΔTf = Kf m; π = CRT.",
"Kb (water) = 0.52; Kf (water) = 1.86; Kf (benzene) = 5.12 K kg mol⁻¹.",
"Osmotic pressure is preferred for proteins and polymers: room temperature, large values, molarity used.",
"0.9% NaCl (normal saline) is isotonic with blood cells; hypertonic → cells shrink, hypotonic → cells swell.",
"Reverse osmosis: pressure > π on solution side; desalination with cellulose acetate membranes.",
],
"practice": [
("chapters/solutions-12.html", "Solutions chapter quiz"),
("cbse-class-12-chemistry-mock-papers.html", "Class 12 Chemistry mock papers"),
("virtual-labs/chemistry/16-temperature-and-solubility.html", "Temperature and solubility virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
