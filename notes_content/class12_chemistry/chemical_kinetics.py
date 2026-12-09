"""Class 12 Chemistry — Chapter 3: Chemical Kinetics (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "chemical-kinetics",
"class": "12", "subject": "Chemistry", "subject_slug": "chemistry", "number": 3,
"title": "Chemical Kinetics",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-09",
"unit": "Unit 3 · Chemical Kinetics",
"description": "CBSE Class 12 Chemistry Chapter 3 notes: average and instantaneous rate, rate law, order and molecularity, integrated rate equations and half-life for zero and first order reactions, pseudo first order reactions, the Arrhenius equation, activation energy, catalysts and collision theory — with graphs, solved numericals and common mistakes.",
"glance": """
<p>Thermodynamics tells us whether a reaction <i>can</i> happen; <b>chemical kinetics</b> tells us <b>how fast</b> it happens and by what route. This chapter defines the rate of a reaction, shows how rate depends on concentration (the <b>rate law</b>, <b>order</b> and <b>molecularity</b>), gives the <b>integrated rate equations</b> for zero and first order reactions, and explains why rate rises with temperature using the <b>Arrhenius equation</b> and collision theory. It carries about 7 marks, and a first-order or Arrhenius numerical appears almost every year.</p>
<ul>
  <li>Writing rate in terms of each reactant and product, and the units of rate and of k.</li>
  <li>Order vs molecularity; finding order and k from initial-rate data.</li>
  <li><b>First order</b>: k = (2.303/t) log ([R]₀/[R]), t½ = 0.693/k — numericals and graphs.</li>
  <li><b>Zero order</b>: [R] = [R]₀ − kt, t½ = [R]₀/2k; pseudo first order examples.</li>
  <li><b>Arrhenius</b>: log (k₂/k₁) = (Eₐ/2.303R)(T₂ − T₁)/(T₁T₂); energy profile with and without a catalyst; Maxwell–Boltzmann curve.</li>
</ul>
""",
"concepts": [
("Rate of a chemical reaction", """
<p>The <b>rate of a reaction</b> is the change in concentration of a reactant or product per unit time. Reactant concentration falls and product concentration rises, so for R → P:</p>
<p class="eq">Rate = −Δ[R]/Δt = +Δ[P]/Δt</p>
<p>The minus sign makes the rate positive. Measured over a time interval this is the <b>average rate</b>; it changes from interval to interval because the reaction slows as reactants are used up. The rate at one particular moment is the <b>instantaneous rate</b> — the average rate as Δt → 0:</p>
<p class="eq">r(inst) = −d[R]/dt = +d[P]/dt</p>
<p>Graphically it is the <b>slope of the tangent</b> to the concentration–time curve at that instant (see the diagram). NCERT uses the hydrolysis of butyl chloride, C₄H₉Cl + H₂O → C₄H₉OH + HCl, to show average rates falling with time.</p>
<p>When the stoichiometric coefficients are not all 1, each rate of change is divided by its coefficient so that the reaction has <b>one</b> rate. For aA + bB → cC + dD:</p>
<p class="eq">Rate = −(1/a) d[A]/dt = −(1/b) d[B]/dt = +(1/c) d[C]/dt = +(1/d) d[D]/dt</p>
<p>For example, for 2HI(g) → H₂(g) + I₂(g), rate = −½ d[HI]/dt = d[H₂]/dt = d[I₂]/dt. Units of rate: mol L⁻¹ s⁻¹ (or min⁻¹, h⁻¹); for gases, partial pressure may be used, giving atm s⁻¹.</p>
"""),
("Factors influencing rate; rate law and rate constant", """
<p>Rate depends on the <b>concentration</b> of reactants (pressure for gases), <b>temperature</b> and the presence of a <b>catalyst</b>.</p>
<p>At a fixed temperature, rate is found experimentally to be proportional to the concentrations of the reactants, each raised to some power. For aA + bB → cC + dD:</p>
<p class="eq">Rate = k [A]ˣ [B]ʸ</p>
<p>This is the <b>rate law</b> (rate expression). The exponents x and y are found <b>by experiment</b>; they may or may not equal a and b. For 2NO(g) + O₂(g) → 2NO₂(g), rate = k[NO]²[O₂] (here they happen to match), but for CHCl₃ + Cl₂ → CCl₄ + HCl, rate = k[CHCl₃][Cl₂]¹ᐟ².</p>
<p>The proportionality constant k is the <b>rate constant</b> (specific reaction rate): the rate when every reactant is at unit concentration. It depends on temperature but not on concentration.</p>
"""),
("Order of a reaction", """
<p>The <b>order</b> of a reaction is the sum of the powers of the concentration terms in the experimentally found rate law (x + y above). Order may be 0, 1, 2, 3 or even a <b>fraction</b>. Order with respect to a reactant is its own exponent. Examples: CH₃CHO → CH₄ + CO, rate = k[CH₃CHO]³ᐟ², order 3/2; the CHCl₃ + Cl₂ reaction above has order 1½.</p>
<p>A zero-order reaction has rate independent of concentration. Units of k depend on the overall order n, because k = rate/[conc.]ⁿ:</p>
<ul>
  <li>Zero order: mol L⁻¹ s⁻¹ · First order: s⁻¹ · Second order: L mol⁻¹ s⁻¹</li>
  <li>General: (mol L⁻¹)¹⁻ⁿ s⁻¹ — so the units of k tell you the order.</li>
</ul>
<p>An <b>elementary reaction</b> takes place in one step; a <b>complex reaction</b> is a sequence of elementary steps (the <b>mechanism</b>), e.g. the oxidation of ethane to CO₂ and H₂O.</p>
"""),
("Molecularity of a reaction", """
<p>For an <b>elementary</b> reaction, <b>molecularity</b> is the number of reacting species (atoms, ions or molecules) that must collide at the same time for the reaction to occur.</p>
<ul>
  <li><b>Unimolecular:</b> NH₄NO₂ → N₂ + 2H₂O</li>
  <li><b>Bimolecular:</b> 2HI → H₂ + I₂</li>
  <li><b>Termolecular:</b> 2NO + O₂ → 2NO₂</li>
</ul>
<p>Collision of more than three molecules at once is extremely unlikely, so molecularity above three is not observed. In a complex reaction the <b>slowest step</b> decides the overall rate — the <b>rate-determining step</b>. Decomposition of H₂O₂ catalysed by I⁻ in alkaline medium has rate = k[H₂O₂][I⁻] — first order in each — and goes in two steps:</p>
<p class="eq">H₂O₂ + I⁻ → H₂O + IO⁻ (slow) &nbsp;&nbsp; H₂O₂ + IO⁻ → H₂O + I⁻ + O₂ (fast)</p>
<p>The rate law matches the slow step, which is bimolecular. Key differences: order is <b>experimental</b>, can be zero or fractional and applies to elementary and complex reactions; molecularity is <b>theoretical</b>, always a whole number (1, 2 or 3, never zero) and is defined only for elementary reactions. For a complex reaction, molecularity has no meaning; order is decided by the slowest step.</p>
"""),
("Integrated rate equation — zero order", """
<p>Rate laws in differential form are hard to test, so they are integrated to relate concentration directly with time. For a zero-order reaction R → P:</p>
<p class="eq">−d[R]/dt = k[R]⁰ = k &nbsp;⇒&nbsp; d[R] = −k dt</p>
<p>Integrating, [R] = −kt + I. At t = 0, [R] = [R]₀, so I = [R]₀:</p>
<p class="eq">[R] = [R]₀ − kt &nbsp;&nbsp;·&nbsp;&nbsp; k = ([R]₀ − [R]) / t</p>
<p>A plot of [R] against t is a <b>straight line</b> with slope −k and intercept [R]₀. Zero-order reactions are uncommon and occur under special conditions — usually on a metal surface that is fully covered: decomposition of NH₃ on hot platinum at high pressure (2NH₃ → N₂ + 3H₂, rate = k), where the metal surface is saturated with gas, and thermal decomposition of HI on a gold surface.</p>
"""),
("Integrated rate equation — first order", """
<p>For a first-order reaction R → P, rate is proportional to [R]:</p>
<p class="eq">−d[R]/dt = k[R] &nbsp;⇒&nbsp; d[R]/[R] = −k dt</p>
<p>Integrating, ln [R] = −kt + I. At t = 0, I = ln [R]₀, so ln [R] = −kt + ln [R]₀ and</p>
<p class="eq">k = (1/t) ln ([R]₀/[R]) = (2.303/t) log ([R]₀/[R]) &nbsp;&nbsp;·&nbsp;&nbsp; [R] = [R]₀ e⁻ᵏᵗ</p>
<p>Between two times t₁ and t₂: k = 2.303/(t₂ − t₁) × log ([R]₁/[R]₂). A plot of ln [R] against t is a straight line of slope −k; a plot of log ([R]₀/[R]) against t is a straight line through the origin with slope <b>k/2.303</b>.</p>
<p>Examples: hydrogenation of ethene (C₂H₄ + H₂ → C₂H₆, rate = k[C₂H₄]); all natural and artificial <b>radioactive decay</b>; decomposition of N₂O₅ and N₂O.</p>
<p><b>Gas-phase first-order reaction</b> A(g) → B(g) + C(g): if pᵢ is the initial pressure of A and pₜ the total pressure at time t, then p(A) = 2pᵢ − pₜ, and</p>
<p class="eq">k = (2.303/t) log [pᵢ / (2pᵢ − pₜ)]</p>
"""),
("Half-life of a reaction", """
<p>The <b>half-life</b> (t½) is the time taken for the concentration of a reactant to fall to half its initial value. Put [R] = [R]₀/2 into the integrated equations:</p>
<p class="eq">Zero order: t½ = [R]₀ / 2k &nbsp;&nbsp;·&nbsp;&nbsp; First order: t½ = 0.693 / k</p>
<p>For a zero-order reaction t½ is directly proportional to [R]₀. For a first-order reaction t½ is <b>independent of the initial concentration</b> — it takes the same time to fall from 1 M to 0.5 M as from 0.1 M to 0.05 M. After n half-lives, [R] = [R]₀/2ⁿ. Using k = (2.303/t) log ([R]₀/[R]), 99% completion takes about 6.6 t½ and 99.9% completion takes about 10 t½.</p>
"""),
("Pseudo first order reactions", """
<p>Sometimes the order of a reaction appears lower than its true order because one reactant is present in such a large excess that its concentration hardly changes. In the acid hydrolysis of ethyl acetate, water is the solvent and in huge excess:</p>
<p class="eq">CH₃COOC₂H₅ + H₂O —H⁺→ CH₃COOH + C₂H₅OH &nbsp;&nbsp; rate = k′[CH₃COOC₂H₅][H₂O] = k[CH₃COOC₂H₅]</p>
<p>Here k = k′[H₂O], so the reaction behaves as first order — a <b>pseudo first order</b> reaction. Inversion of cane sugar is another example: C₁₂H₂₂O₁₁ + H₂O —H⁺→ C₆H₁₂O₆ (glucose) + C₆H₁₂O₆ (fructose), rate = k[C₁₂H₂₂O₁₁].</p>
"""),
("Temperature dependence of rate — the Arrhenius equation", """
<p>For most reactions the rate constant nearly <b>doubles</b> for a 10 K rise in temperature. Arrhenius gave the quantitative relation:</p>
<p class="eq">k = A e^(−Eₐ/RT)</p>
<p>A is the <b>Arrhenius (frequency) factor</b>, Eₐ the <b>activation energy</b> (J mol⁻¹) and R = 8.314 J K⁻¹ mol⁻¹. According to Arrhenius, a reaction occurs only when molecules collide to form an unstable intermediate, the <b>activated complex</b>, which then breaks into products. For H₂ + I₂ → 2HI, the activated complex has partly formed H–I bonds and partly broken H–H and I–I bonds. The extra energy that reactants must absorb to reach the activated complex is the activation energy. An energy profile shows reactants rising over this energy barrier and falling to products.</p>
<p>The factor e^(−Eₐ/RT) is the <b>fraction of molecules</b> with kinetic energy ≥ Eₐ. The <b>Maxwell–Boltzmann distribution</b> shows how kinetic energies are spread: the peak is the most probable kinetic energy. At a higher temperature the curve broadens and shifts to higher energies, and the area beyond Eₐ — the fraction of effective molecules — <b>roughly doubles</b> for a 10 K rise, which is why the rate doubles. The total area under each curve stays the same because the number of molecules is constant.</p>
<p>Taking logarithms, ln k = ln A − Eₐ/RT, so a plot of ln k against 1/T is a straight line with slope −Eₐ/R and intercept ln A. For two temperatures:</p>
<p class="eq">log (k₂/k₁) = (Eₐ / 2.303R) × [(T₂ − T₁) / (T₁T₂)]</p>
"""),
("Effect of a catalyst", """
<p>A <b>catalyst</b> increases the rate of a reaction without itself undergoing any permanent chemical change, e.g. MnO₂ catalyses 2KClO₃ → 2KCl + 3O₂. It works by forming temporary bonds with reactants to give an intermediate complex, providing an <b>alternative pathway of lower activation energy</b>, so more molecules can cross the barrier.</p>
<ul>
  <li>A small amount of catalyst can catalyse a large amount of reactants.</li>
  <li>It does <b>not</b> change ΔG of the reaction, so it cannot make a non-spontaneous reaction occur; it only speeds up a spontaneous one.</li>
  <li>It speeds up forward and backward reactions equally, so it helps reach equilibrium sooner but does <b>not</b> change the equilibrium constant.</li>
</ul>
"""),
("Collision theory of chemical reactions", """
<p>Collision theory (Max Trautz and William Lewis) treats reactant molecules as hard spheres and says a reaction happens only when molecules <b>collide</b>. The number of collisions per second per unit volume of the reaction mixture is the <b>collision frequency</b>, Z. For A + B → products:</p>
<p class="eq">Rate = Z_AB e^(−Eₐ/RT)</p>
<p>Not every collision leads to reaction. Collisions that do are <b>effective collisions</b>, and they need two conditions: (i) the colliding molecules must have energy at least equal to the <b>threshold energy</b> (activation energy + the energy the molecules already have), and (ii) they must have the <b>proper orientation</b> so that the right bonds can break and form. For CH₃Br + OH⁻ → CH₃OH + Br⁻, OH⁻ must approach the carbon from the side opposite to Br; other approaches give no product. To allow for orientation, a <b>probability (steric) factor</b> P is introduced:</p>
<p class="eq">Rate = P Z_AB e^(−Eₐ/RT)</p>
<p>Collision theory is an elementary model: it does not explain the rates of complex molecules well, because it treats atoms and molecules as hard spheres and ignores their structure.</p>
"""),
],
"diagrams": [
("rate-tangent", "Concentration of reactant against time: the slope of the chord gives the average rate; the slope of the tangent at P gives the instantaneous rate.", """
<svg viewBox="0 0 560 320" role="img" aria-labelledby="t-rt" xmlns="http://www.w3.org/2000/svg">
<title id="t-rt">Graph of reactant concentration against time showing average and instantaneous rate</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<line x1="80" y1="270" x2="510" y2="270" stroke="#3a4a63" stroke-width="2"/>
<line x1="80" y1="270" x2="80" y2="30" stroke="#3a4a63" stroke-width="2"/>
<path d="M510 270 l-8 -4 v8z M80 30 l-4 8 h8z" fill="#3a4a63"/>
<text x="30" y="160" transform="rotate(-90 30 160)" text-anchor="middle">[R] / mol L⁻¹</text>
<text x="295" y="306" text-anchor="middle">time, t →</text>
<text x="72" y="74" text-anchor="end" font-weight="700">[R]₀</text>
<path d="M80 70.0 L90 82.9 L100 95.0 L110 106.3 L120 116.8 L130 126.7 L140 135.9 L150 144.6 L160 152.7 L170 160.2 L180 167.3 L190 173.9 L200 180.1 L210 185.9 L220 191.4 L230 196.4 L240 201.2 L250 205.6 L260 209.8 L270 213.6 L280 217.3 L290 220.7 L300 223.9 L310 226.8 L320 229.6 L330 232.2 L340 234.7 L350 236.9 L360 239.1 L370 241.1 L380 242.9 L390 244.7 L400 246.3 L410 247.8 L420 249.3 L430 250.6 L440 251.9 L450 253.0 L460 254.1 L470 255.1 L480 256.1 L490 257.0 L500 257.8" fill="none" stroke="#1d4ed8" stroke-width="2.8"/>
<!-- tangent at P -->
<line x1="95" y1="98.6" x2="230" y2="211.5" stroke="#b91c1c" stroke-width="2"/>
<circle cx="150" cy="144.6" r="4.5" fill="#b91c1c"/>
<text x="160" y="138" fill="#b91c1c" font-weight="700">P</text>
<line x1="150" y1="234" x2="203" y2="190" stroke="#6b7280"/>
<text x="92" y="250" fill="#b91c1c">slope of tangent at P</text>
<text x="92" y="264" fill="#b91c1c" font-size="12">= instantaneous rate = −d[R]/dt</text>
<!-- chord -->
<line x1="280" y1="217.3" x2="440" y2="251.9" stroke="#047857" stroke-width="2" stroke-dasharray="6 4"/>
<circle cx="280" cy="217.3" r="3.5" fill="#047857"/><circle cx="440" cy="251.9" r="3.5" fill="#047857"/>
<path d="M280 217.3 L440 217.3 L440 251.9" fill="none" stroke="#047857" stroke-width="1.4"/>
<text x="360" y="210" text-anchor="middle" fill="#047857">Δt</text>
<text x="447" y="240" fill="#047857">−Δ[R]</text>
<text x="330" y="166" fill="#047857" font-weight="700">Average rate</text>
<text x="330" y="184" fill="#047857">= −Δ[R]/Δt</text>
<line x1="280" y1="270" x2="280" y2="276" stroke="#3a4a63"/><text x="280" y="290" text-anchor="middle" font-size="12">t₁</text>
<line x1="440" y1="270" x2="440" y2="276" stroke="#3a4a63"/><text x="440" y="290" text-anchor="middle" font-size="12">t₂</text>
</g>
</svg>
"""),
("zero-order", "Zero-order reaction: [R] falls linearly with time (slope −k, intercept [R]₀), and the rate does not depend on [R].", """
<svg viewBox="0 0 600 300" role="img" aria-labelledby="t-zo" xmlns="http://www.w3.org/2000/svg">
<title id="t-zo">Zero order plots: concentration against time and rate against concentration</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="170" y="22" text-anchor="middle" font-weight="700">[R] vs t</text>
<line x1="70" y1="240" x2="280" y2="240" stroke="#3a4a63" stroke-width="2"/>
<line x1="70" y1="240" x2="70" y2="40" stroke="#3a4a63" stroke-width="2"/>
<path d="M280 240 l-8 -4 v8z M70 40 l-4 8 h8z" fill="#3a4a63"/>
<line x1="70" y1="70" x2="250" y2="236" stroke="#1d4ed8" stroke-width="2.8"/>
<circle cx="70" cy="70" r="4" fill="#1d4ed8"/>
<text x="62" y="74" text-anchor="end" font-weight="700">[R]₀</text>
<text x="160" y="118" fill="#1d4ed8" font-weight="700">slope = −k</text>
<text x="175" y="266" text-anchor="middle">time, t →</text>
<text x="30" y="150" transform="rotate(-90 30 150)" text-anchor="middle">[R]</text>
<text x="170" y="290" text-anchor="middle" font-size="12">[R] = [R]₀ − kt</text>
<text x="465" y="22" text-anchor="middle" font-weight="700">Rate vs [R]</text>
<line x1="360" y1="240" x2="570" y2="240" stroke="#3a4a63" stroke-width="2"/>
<line x1="360" y1="240" x2="360" y2="40" stroke="#3a4a63" stroke-width="2"/>
<path d="M570 240 l-8 -4 v8z M360 40 l-4 8 h8z" fill="#3a4a63"/>
<line x1="360" y1="140" x2="550" y2="140" stroke="#b91c1c" stroke-width="2.8"/>
<text x="352" y="144" text-anchor="end" font-weight="700" fill="#b91c1c">k</text>
<text x="455" y="128" text-anchor="middle" fill="#b91c1c" font-weight="700">rate = k (constant)</text>
<text x="465" y="266" text-anchor="middle">[R] →</text>
<text x="324" y="150" transform="rotate(-90 324 150)" text-anchor="middle">Rate</text>
<text x="465" y="290" text-anchor="middle" font-size="12">t½ = [R]₀/2k</text>
</g>
</svg>
"""),
("first-order", "First-order reaction: ln [R] against t is a straight line of slope −k; log ([R]₀/[R]) against t passes through the origin with slope k/2.303.", """
<svg viewBox="0 0 600 300" role="img" aria-labelledby="t-fo" xmlns="http://www.w3.org/2000/svg">
<title id="t-fo">First order plots: ln of concentration against time and log of initial over present concentration against time</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="170" y="22" text-anchor="middle" font-weight="700">ln [R] vs t</text>
<line x1="70" y1="240" x2="280" y2="240" stroke="#3a4a63" stroke-width="2"/>
<line x1="70" y1="240" x2="70" y2="40" stroke="#3a4a63" stroke-width="2"/>
<path d="M280 240 l-8 -4 v8z M70 40 l-4 8 h8z" fill="#3a4a63"/>
<line x1="70" y1="70" x2="260" y2="210" stroke="#1d4ed8" stroke-width="2.8"/>
<circle cx="70" cy="70" r="4" fill="#1d4ed8"/>
<text x="78" y="62" font-weight="700">ln [R]₀</text>
<text x="168" y="124" fill="#1d4ed8" font-weight="700">slope = −k</text>
<text x="175" y="266" text-anchor="middle">time, t →</text>
<text x="30" y="150" transform="rotate(-90 30 150)" text-anchor="middle">ln [R]</text>
<text x="170" y="290" text-anchor="middle" font-size="12">ln [R] = ln [R]₀ − kt</text>
<text x="465" y="22" text-anchor="middle" font-weight="700">log ([R]₀/[R]) vs t</text>
<line x1="360" y1="240" x2="570" y2="240" stroke="#3a4a63" stroke-width="2"/>
<line x1="360" y1="240" x2="360" y2="40" stroke="#3a4a63" stroke-width="2"/>
<path d="M570 240 l-8 -4 v8z M360 40 l-4 8 h8z" fill="#3a4a63"/>
<line x1="360" y1="240" x2="550" y2="80" stroke="#b91c1c" stroke-width="2.8"/>
<text x="476" y="190" fill="#b91c1c" font-weight="700">slope = k/2.303</text>
<text x="352" y="256" text-anchor="end" font-size="12">0</text>
<text x="465" y="266" text-anchor="middle">time, t →</text>
<text x="324" y="150" transform="rotate(-90 324 150)" text-anchor="middle">log ([R]₀/[R])</text>
<text x="465" y="290" text-anchor="middle" font-size="12">t½ = 0.693/k</text>
</g>
</svg>
"""),
("energy-profile", "Energy profile of an exothermic reaction: the catalyst gives a path with a lower activation energy (Eₐ′ < Eₐ) but does not change ΔH.", """
<svg viewBox="0 0 640 360" role="img" aria-labelledby="t-ep" xmlns="http://www.w3.org/2000/svg">
<title id="t-ep">Potential energy against reaction coordinate, with and without a catalyst</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<line x1="60" y1="320" x2="630" y2="320" stroke="#3a4a63" stroke-width="2"/>
<line x1="60" y1="320" x2="60" y2="20" stroke="#3a4a63" stroke-width="2"/>
<path d="M630 320 l-8 -4 v8z M60 20 l-4 8 h8z" fill="#3a4a63"/>
<text x="26" y="180" transform="rotate(-90 26 180)" text-anchor="middle">Potential energy</text>
<text x="345" y="346" text-anchor="middle">Reaction coordinate →</text>
<!-- guide lines -->
<g stroke="#9ca3af" stroke-dasharray="3 4" stroke-width="1.2">
<line x1="215" y1="60" x2="420" y2="60"/><line x1="245" y1="130" x2="420" y2="130"/><line x1="280" y1="200" x2="612" y2="200"/>
</g>
<!-- curves -->
<path d="M180 200 L280 200 C 340 200, 370 60, 420 60 C 470 60, 500 260, 560 260 L 620 260" fill="none" stroke="#b91c1c" stroke-width="3"/>
<path d="M280 200 C 340 200, 370 130, 420 130 C 470 130, 500 260, 560 260" fill="none" stroke="#047857" stroke-width="2.6" stroke-dasharray="8 5"/>
<!-- Ea arrows -->
<line x1="222" y1="196" x2="222" y2="66" stroke="#b91c1c" stroke-width="1.8"/><path d="M222 60 l-5 9 h10z M222 200 l-5 -9 h10z" fill="#b91c1c"/>
<text x="214" y="134" text-anchor="end" fill="#b91c1c" font-weight="700">Eₐ</text>
<line x1="252" y1="196" x2="252" y2="136" stroke="#047857" stroke-width="1.8"/><path d="M252 130 l-5 9 h10z M252 200 l-5 -9 h10z" fill="#047857"/>
<text x="260" y="172" fill="#047857" font-weight="700">Eₐ′</text>
<!-- dH -->
<line x1="604" y1="204" x2="604" y2="254" stroke="#1f2937" stroke-width="1.8"/><path d="M604 260 l-5 -9 h10z" fill="#1f2937"/>
<text x="596" y="236" text-anchor="end" font-weight="700">ΔH</text>
<!-- labels -->
<text x="200" y="222" font-weight="700">Reactants</text>
<text x="590" y="282" text-anchor="middle" font-weight="700">Products</text>
<text x="420" y="46" text-anchor="middle" font-weight="700">Activated complex</text>
<line x1="72" y1="34" x2="104" y2="34" stroke="#b91c1c" stroke-width="3"/><text x="110" y="38">without catalyst</text>
<line x1="72" y1="56" x2="104" y2="56" stroke="#047857" stroke-width="2.6" stroke-dasharray="8 5"/><text x="110" y="60">with catalyst</text>
</g>
</svg>
"""),
("maxwell-boltzmann", "Maxwell–Boltzmann distribution at T and (T + 10) K: at the higher temperature the curve flattens and shifts right, and the shaded fraction of molecules with energy ≥ Eₐ roughly doubles.", """
<svg viewBox="0 0 580 330" role="img" aria-labelledby="t-mb" xmlns="http://www.w3.org/2000/svg">
<title id="t-mb">Distribution of molecular kinetic energies at two temperatures with the activation energy marked</title>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<path d="M299 270 L299 216 L306 219 L314 222 L321 224 L328 227 L336 229 L343 231 L350 233 L357 235 L365 237 L372 239 L379 241 L387 242 L394 244 L401 245 L408 247 L416 248 L423 249 L430 250 L438 251 L445 253 L452 254 L460 254 L467 255 L474 256 L482 257 L489 258 L496 258 L503 259 L511 260 L518 260 L518 270Z" fill="#fca5a5" fill-opacity=".55"/>
<path d="M299 270 L299 233 L306 236 L314 239 L321 241 L328 244 L336 246 L343 248 L350 250 L357 251 L365 253 L372 254 L379 256 L387 257 L394 258 L401 259 L408 260 L416 261 L423 262 L430 262 L438 263 L445 264 L452 264 L460 265 L467 265 L474 265 L482 266 L489 266 L496 267 L503 267 L511 267 L518 267 L518 270Z" fill="#93c5fd" fill-opacity=".8"/>
<line x1="80" y1="270" x2="540" y2="270" stroke="#3a4a63" stroke-width="2"/>
<line x1="80" y1="270" x2="80" y2="30" stroke="#3a4a63" stroke-width="2"/>
<path d="M540 270 l-8 -4 v8z M80 30 l-4 8 h8z" fill="#3a4a63"/>
<text x="34" y="150" transform="rotate(-90 34 150)" text-anchor="middle">Fraction of molecules</text>
<text x="310" y="306" text-anchor="middle">Kinetic energy →</text>
<path d="M80 270 L87 147 L95 113 L102 96 L109 88 L116 86 L124 88 L131 92 L138 98 L146 105 L153 112 L160 120 L168 129 L175 137 L182 145 L190 153 L197 160 L204 168 L211 175 L219 182 L226 188 L233 194 L241 200 L248 205 L255 210 L262 214 L270 219 L277 223 L284 226 L292 230 L299 233 L306 236 L314 239 L321 241 L328 244 L336 246 L343 248 L350 250 L357 251 L365 253 L372 254 L379 256 L387 257 L394 258 L401 259 L408 260 L416 261 L423 262 L430 262 L438 263 L445 264 L452 264 L460 265 L467 265 L474 265 L482 266 L489 266 L496 267 L503 267 L511 267 L518 267" fill="none" stroke="#1d4ed8" stroke-width="2.6"/>
<path d="M80 270 L87 198 L95 174 L102 161 L109 152 L116 147 L124 144 L131 143 L138 143 L146 145 L153 147 L160 149 L168 152 L175 156 L182 159 L190 163 L197 167 L204 171 L211 175 L219 179 L226 183 L233 186 L241 190 L248 194 L255 197 L262 201 L270 204 L277 207 L284 210 L292 213 L299 216 L306 219 L314 222 L321 224 L328 227 L336 229 L343 231 L350 233 L357 235 L365 237 L372 239 L379 241 L387 242 L394 244 L401 245 L408 247 L416 248 L423 249 L430 250 L438 251 L445 253 L452 254 L460 254 L467 255 L474 256 L482 257 L489 258 L496 258 L503 259 L511 260 L518 260" fill="none" stroke="#b91c1c" stroke-width="2.6"/>
<line x1="299" y1="270" x2="299" y2="150" stroke="#1f2937" stroke-width="1.6" stroke-dasharray="5 4"/>
<text x="299" y="142" text-anchor="middle" font-weight="700">Eₐ</text>
<line x1="116" y1="86" x2="116" y2="270" stroke="#1d4ed8" stroke-width="1" stroke-dasharray="2 3"/>
<text x="124" y="66" fill="#1d4ed8">most probable kinetic energy</text>
<line x1="150" y1="72" x2="120" y2="84" stroke="#6b7280"/>
<line x1="134" y1="88" x2="178" y2="104" stroke="#6b7280"/><text x="182" y="108" fill="#1d4ed8" font-weight="700">T</text>
<line x1="160" y1="149" x2="196" y2="134" stroke="#6b7280"/><text x="200" y="134" fill="#b91c1c" font-weight="700">(T + 10) K</text>
<line x1="420" y1="256" x2="440" y2="200" stroke="#6b7280"/>
<text x="400" y="182">shaded area: molecules</text>
<text x="400" y="198">with energy ≥ Eₐ</text>
</g>
</svg>
"""),
],
"formulas": [
("Average rate", "−Δ[R]/Δt = +Δ[P]/Δt", "unit: mol L⁻¹ s⁻¹ (gases: atm s⁻¹)"),
("Instantaneous rate", "−d[R]/dt = slope of tangent", "for 2HI → H₂ + I₂: −½ d[HI]/dt = d[H₂]/dt"),
("Rate for aA + bB → cC + dD", "−(1/a)d[A]/dt = −(1/b)d[B]/dt = (1/c)d[C]/dt = (1/d)d[D]/dt", "2N₂O₅ → 4NO₂ + O₂: d[NO₂]/dt = 4 × rate"),
("Rate law", "Rate = k[A]ˣ[B]ʸ; order = x + y", "CHCl₃ + Cl₂: rate = k[CHCl₃][Cl₂]¹ᐟ², order 1.5"),
("Units of k", "(mol L⁻¹)¹⁻ⁿ s⁻¹", "n = 0: mol L⁻¹ s⁻¹; 1: s⁻¹; 2: L mol⁻¹ s⁻¹"),
("Zero order", "[R] = [R]₀ − kt; k = ([R]₀ − [R])/t", "2NH₃ → N₂ + 3H₂ on hot Pt"),
("Zero-order half-life", "t½ = [R]₀/2k", "t½ ∝ [R]₀"),
("First order", "k = (2.303/t) log ([R]₀/[R]); [R] = [R]₀e⁻ᵏᵗ", "30% done in 40 min: k = 8.92 × 10⁻³ min⁻¹"),
("First-order half-life", "t½ = 0.693/k", "independent of [R]₀; after n half-lives [R] = [R]₀/2ⁿ"),
("Gas-phase first order", "k = (2.303/t) log [pᵢ/(2pᵢ − pₜ)]", "SO₂Cl₂: pᵢ 0.50, pₜ 0.60 atm at 100 s → k = 2.23 × 10⁻³ s⁻¹"),
("Arrhenius equation", "k = A e^(−Eₐ/RT); ln k = ln A − Eₐ/RT", "slope of ln k vs 1/T = −Eₐ/R"),
("Two temperatures", "log (k₂/k₁) = (Eₐ/2.303R)(T₂ − T₁)/(T₁T₂)", "k doubles 298 → 308 K: Eₐ = 52.9 kJ mol⁻¹"),
("Collision theory", "Rate = P Z_AB e^(−Eₐ/RT)", "P = probability (steric) factor"),
],
"worked": [
("For 2N₂O₅(g) → 4NO₂(g) + O₂(g), the concentration of N₂O₅ falls from 0.80 mol L⁻¹ to 0.62 mol L⁻¹ in 30 minutes. Calculate the average rate of the reaction and the rates of formation of NO₂ and O₂ in this interval. (2 marks)", """
<ol>
<li>Rate of disappearance of N₂O₅ = −Δ[N₂O₅]/Δt = (0.80 − 0.62)/30 = 0.18/30 = 6.0 × 10⁻³ mol L⁻¹ min⁻¹.</li>
<li>Rate of reaction = −½ Δ[N₂O₅]/Δt = <b>3.0 × 10⁻³ mol L⁻¹ min⁻¹</b>.</li>
<li>Rate = ¼ Δ[NO₂]/Δt = Δ[O₂]/Δt, so Δ[NO₂]/Δt = 4 × 3.0 × 10⁻³ = <b>1.2 × 10⁻² mol L⁻¹ min⁻¹</b> and Δ[O₂]/Δt = <b>3.0 × 10⁻³ mol L⁻¹ min⁻¹</b>.</li>
</ol>
"""),
("The rate law of a reaction is Rate = k[A]¹ᐟ²[B]³ᐟ². What is the overall order and the unit of k? How many times does the rate change if the concentration of B alone is made four times? (2 marks)", """
<ol>
<li>Overall order = ½ + 3/2 = <b>2</b>.</li>
<li>Unit of k = (mol L⁻¹)¹⁻² s⁻¹ = <b>L mol⁻¹ s⁻¹</b>.</li>
<li>Rate ∝ [B]³ᐟ²; with [B] × 4, rate × 4³ᐟ² = <b>8 times</b>.</li>
</ol>
"""),
("For the reaction A + B → products, the following initial rates were measured at 298 K: Exp 1: [A] = 0.10 M, [B] = 0.10 M, rate = 2.0 × 10⁻³ mol L⁻¹ s⁻¹; Exp 2: [A] = 0.20 M, [B] = 0.10 M, rate = 4.0 × 10⁻³; Exp 3: [A] = 0.10 M, [B] = 0.20 M, rate = 8.0 × 10⁻³. Find the order with respect to A and B, write the rate law and calculate k. (3 marks)", """
<ol>
<li>Let rate = k[A]ˣ[B]ʸ. Exp 2 ÷ Exp 1: (0.20/0.10)ˣ = 4.0/2.0 ⇒ 2ˣ = 2 ⇒ <b>x = 1</b>.</li>
<li>Exp 3 ÷ Exp 1: (0.20/0.10)ʸ = 8.0/2.0 ⇒ 2ʸ = 4 ⇒ <b>y = 2</b>.</li>
<li>Rate law: <b>Rate = k[A][B]²</b>; overall order 3.</li>
<li>From Exp 1: k = 2.0 × 10⁻³ / (0.10 × 0.10²) = 2.0 × 10⁻³ / 1.0 × 10⁻³ = <b>2.0 L² mol⁻² s⁻¹</b>.</li>
</ol>
"""),
("A first-order reaction is 30% complete in 40 minutes. Calculate (a) the rate constant, (b) the half-life, and (c) the time for 90% completion. (log 10/7 = 0.1549) (3 marks)", """
<ol>
<li>(a) After 30% reaction, [R] = 0.70[R]₀. k = (2.303/40) log (100/70) = (2.303/40) × 0.1549 = <b>8.92 × 10⁻³ min⁻¹</b>.</li>
<li>(b) t½ = 0.693/k = 0.693/(8.92 × 10⁻³) = <b>77.7 min</b>.</li>
<li>(c) For 90% completion, [R] = 0.10[R]₀: t = (2.303/k) log 10 = 2.303/(8.92 × 10⁻³) = <b>258 min</b>.</li>
</ol>
"""),
("Show that for a first-order reaction the time required for 99.9% completion is about 10 times its half-life. (2 marks)", """
<ol>
<li>For 99.9% completion, [R] = [R]₀/1000: t₉₉.₉ = (2.303/k) log 1000 = (2.303 × 3)/k = 6.909/k.</li>
<li>t½ = 0.693/k.</li>
<li>t₉₉.₉ / t½ = 6.909/0.693 = 9.97 ≈ <b>10</b>.</li>
</ol>
"""),
("Distinguish between order and molecularity (any three points). Why is the hydrolysis of ethyl acetate in acidic medium called a pseudo first order reaction? (3 marks)", """
<ol>
<li>Order is the sum of powers in the experimental rate law; molecularity is the number of species colliding in an elementary step.</li>
<li>Order is found by experiment and can be zero or fractional; molecularity is theoretical and is always a whole number (1, 2 or 3), never zero.</li>
<li>Order applies to elementary and complex reactions; molecularity applies only to elementary reactions (for a complex reaction the order is decided by the slowest step).</li>
<li>CH₃COOC₂H₅ + H₂O → CH₃COOH + C₂H₅OH: water is in such large excess that its concentration stays almost constant. Rate = k′[ester][H₂O] = k[ester] with k = k′[H₂O], so the reaction, truly second order, <b>behaves as first order</b>.</li>
</ol>
"""),
("(a) Derive the integrated rate equation for a first-order reaction. (b) The first-order gas-phase decomposition SO₂Cl₂(g) → SO₂(g) + Cl₂(g) is started with SO₂Cl₂ alone at 0.50 atm. After 100 s the total pressure is 0.60 atm. Calculate k. (log 1.25 = 0.0969) (c) Draw the graph of log ([R]₀/[R]) against t and state its slope. (5 marks)", """
<ol>
<li>(a) For R → P, −d[R]/dt = k[R] ⇒ d[R]/[R] = −k dt. Integrating: ln [R] = −kt + I. At t = 0, [R] = [R]₀, so I = ln [R]₀. Hence ln [R] = ln [R]₀ − kt, i.e. <b>k = (2.303/t) log ([R]₀/[R])</b>.</li>
<li>(b) Let x atm of SO₂Cl₂ decompose. Then p(SO₂Cl₂) = 0.50 − x, p(SO₂) = p(Cl₂) = x, and pₜ = 0.50 + x = 0.60 ⇒ x = 0.10 atm.</li>
<li>p(SO₂Cl₂) at 100 s = 0.40 atm (= 2pᵢ − pₜ = 1.00 − 0.60).</li>
<li>k = (2.303/100) log (0.50/0.40) = (2.303/100) × 0.0969 = <b>2.23 × 10⁻³ s⁻¹</b>.</li>
<li>(c) A straight line through the origin (see the first-order diagram) with <b>slope = k/2.303</b>.</li>
</ol>
"""),
("(a) The rate constant of a reaction is 2.0 × 10⁻² s⁻¹ at 300 K and 6.0 × 10⁻² s⁻¹ at 320 K. Calculate the activation energy. (R = 8.314 J K⁻¹ mol⁻¹, log 3 = 0.4771) (b) Use the Maxwell–Boltzmann distribution to explain why a small rise in temperature increases the rate a lot. (c) How does a catalyst change (i) the activation energy and (ii) ΔG of a reaction? (5 marks)", """
<ol>
<li>(a) log (k₂/k₁) = (Eₐ/2.303R) × (T₂ − T₁)/(T₁T₂).</li>
<li>log (6.0 × 10⁻²/2.0 × 10⁻²) = log 3 = 0.4771 = (Eₐ / (2.303 × 8.314)) × (20 / (300 × 320)).</li>
<li>Eₐ = 0.4771 × 2.303 × 8.314 × 4800 = 43 850 J mol⁻¹ ≈ <b>43.9 kJ mol⁻¹</b>.</li>
<li>(b) Molecules have a spread of kinetic energies. On raising the temperature the distribution curve flattens and shifts to higher energies, so the fraction of molecules with energy ≥ Eₐ (the area beyond Eₐ) increases sharply — roughly doubling for a 10 K rise. More effective collisions take place per second, so the rate increases much more than the small rise in average energy suggests.</li>
<li>(c) (i) A catalyst provides an alternative pathway of <b>lower activation energy</b>. (ii) It does <b>not change ΔG</b> (nor the equilibrium constant); it only speeds up a reaction that is already spontaneous.</li>
</ol>
"""),
],
"mistakes": [
("Forgetting coefficients in rate", "For 2N₂O₅ → 4NO₂ + O₂, writing rate = −d[N₂O₅]/dt = d[NO₂]/dt.", "Divide each by its coefficient: −½ d[N₂O₅]/dt = ¼ d[NO₂]/dt = d[O₂]/dt."),
("Taking order from the balanced equation", "“For 2NO + O₂ → 2NO₂ the order is 3 because 2 + 1 = 3.”", "Order is found only by experiment; the coefficients give the order only for an elementary reaction."),
("Confusing order and molecularity", "“Molecularity can be zero or ½.”", "Molecularity is a whole number 1, 2 or 3 and applies only to elementary steps; order can be 0 or fractional."),
("Inverting the log ratio", "k = (2.303/t) log ([R]/[R]₀), giving a negative k.", "Initial over present: k = (2.303/t) log ([R]₀/[R]); for x% reacted, [R]/[R]₀ = (100 − x)/100."),
("Wrong pressure in gas-phase problems", "Using pₜ as the pressure of the reactant in k = (2.303/t) log (pᵢ/p).", "For A → B + C, p(A) = 2pᵢ − pₜ."),
("Unit and sign slips in Arrhenius", "Using R = 8.314 with Eₐ in kJ, or putting T in °C.", "Use T in kelvin and Eₐ in J mol⁻¹ with R = 8.314 J K⁻¹ mol⁻¹; convert to kJ at the end."),
("Catalyst changes equilibrium", "“A catalyst shifts equilibrium to the right / makes ΔG more negative.”", "A catalyst lowers Eₐ for both directions equally; ΔG and K are unchanged — equilibrium is only reached sooner."),
],
"revision": [
"Rate = −Δ[R]/Δt = +Δ[P]/Δt; unit mol L⁻¹ s⁻¹ (gases atm s⁻¹).",
"Instantaneous rate = slope of the tangent to the concentration–time curve.",
"For aA + bB → cC + dD, divide each rate of change by its coefficient.",
"Rate law Rate = k[A]ˣ[B]ʸ; x and y found by experiment; order = x + y (can be 0 or fractional).",
"Units of k = (mol L⁻¹)¹⁻ⁿ s⁻¹: zero mol L⁻¹ s⁻¹, first s⁻¹, second L mol⁻¹ s⁻¹.",
"Molecularity: whole number 1–3, only for elementary reactions; the slowest step is rate-determining.",
"H₂O₂ with I⁻ (alkaline): rate = k[H₂O₂][I⁻]; slow step H₂O₂ + I⁻ → H₂O + IO⁻.",
"Zero order: [R] = [R]₀ − kt, t½ = [R]₀/2k — e.g. NH₃ on hot Pt, HI on gold.",
"First order: k = (2.303/t) log ([R]₀/[R]), t½ = 0.693/k (independent of [R]₀).",
"Gas phase A → B + C: k = (2.303/t) log [pᵢ/(2pᵢ − pₜ)].",
"99.9% completion of a first-order reaction ≈ 10 half-lives; after n half-lives [R] = [R]₀/2ⁿ.",
"Pseudo first order: acid hydrolysis of ethyl acetate, inversion of cane sugar (water in excess).",
"Arrhenius: k = Ae^(−Eₐ/RT); ln k vs 1/T slope −Eₐ/R; log (k₂/k₁) = (Eₐ/2.303R)(T₂ − T₁)/T₁T₂.",
"Rate roughly doubles per 10 K rise because the fraction of molecules with E ≥ Eₐ roughly doubles.",
"Catalyst lowers Eₐ by an alternative path; does not change ΔG or K.",
"Collision theory: Rate = P Z_AB e^(−Eₐ/RT); effective collisions need energy ≥ threshold and proper orientation.",
],
"practice": [
("chapters/chemical-kinetics-12.html", "Chemical Kinetics chapter quiz"),
("cbse-class-12-chemistry-mock-papers.html", "Class 12 Chemistry mock papers"),
("virtual-labs/chemistry/17-rate-of-reaction-concentration.html", "Rate of reaction and concentration virtual lab"),
("virtual-labs/chemistry/18-rate-of-reaction-temperature.html", "Rate of reaction and temperature virtual lab"),
("formula-board/", "Formula Board revision cards"),
],
}
