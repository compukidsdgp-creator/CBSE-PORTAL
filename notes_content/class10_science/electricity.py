"""Class 10 Science — Chapter 11: Electricity (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "electricity",
"class": "10", "subject": "Science", "subject_slug": "science", "number": 11,
"title": "Electricity",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-02",
"unit": "Unit IV · Effects of Current",
"description": "CBSE Class 10 Science Chapter 11 notes: electric current, potential difference, circuit symbols, Ohm's law, resistivity, resistors in series and parallel, the heating effect of current and electric power — with labelled circuit diagrams, solved numericals and common mistakes.",
"glance": """
<p>Electricity is the most numerical chapter of Class 10 Science. It starts with what current and potential difference are, builds up to Ohm's law and the factors that decide a wire's resistance, and then uses them to combine resistors in series and parallel. It ends with the heating effect of current and electric power — the reason a heater gets hot and how your electricity bill is worked out. Almost every board paper has one circuit-based numerical and one diagram from here.</p>
<ul>
  <li>Ohm's law: statement, the circuit to verify it, and the V–I graph.</li>
  <li>R = ρl/A — how resistance changes when a wire is stretched, doubled or thickened.</li>
  <li>Derivations of equivalent resistance for series and parallel combinations, with a numerical.</li>
  <li>Joule's law of heating H = I²Rt and its uses: heater, bulb filament, fuse.</li>
  <li>Electric power P = VI = I²R = V²/R and energy in kWh (units consumed and cost).</li>
</ul>
""",
"concepts": [
("Electric current and the electric circuit", """
<p>A continuous, closed path along which charges flow is an <b>electric circuit</b>. A switch (key) completes or breaks this path. <b>Electric current</b> is the rate of flow of charge through any cross-section of a conductor:</p>
<p class="eq">I = Q / t</p>
<p>The SI unit of charge is the <b>coulomb (C)</b> and of current the <b>ampere (A)</b>: 1 A is a flow of 1 C of charge per second. Small currents are measured in milliamperes (1 mA = 10⁻³ A) and microamperes (1 μA = 10⁻⁶ A).</p>
<ul>
  <li>In metal wires the moving charges are <b>electrons</b>, each carrying a charge of 1.6 × 10⁻¹⁹ C. So 1 C is the charge of about 6.25 × 10¹⁸ (nearly 6 × 10¹⁸) electrons.</li>
  <li>By convention, current flows from the <b>positive</b> terminal to the <b>negative</b> terminal outside the cell — opposite to the direction of electron flow, because this convention was fixed before electrons were discovered.</li>
  <li>Current is measured with an <b>ammeter</b>, always connected in <b>series</b> in the circuit.</li>
</ul>
"""),
("Electric potential and potential difference", """
<p>Charges do not flow along a wire on their own, just as water does not flow along a level pipe. They flow only if there is a difference of electric pressure — a <b>potential difference</b> — between the two ends. A cell creates this by chemical action inside it, and keeps the charges moving even when no current is drawn.</p>
<p>The potential difference between two points is the <b>work done to move a unit charge</b> from one point to the other:</p>
<p class="eq">V = W / Q</p>
<p>The SI unit is the <b>volt (V)</b>: the potential difference between two points is 1 volt when 1 joule of work is done to move 1 coulomb of charge between them (1 V = 1 J C⁻¹). It is measured with a <b>voltmeter</b>, always connected in <b>parallel</b> across the two points.</p>
"""),
("Circuit diagrams", """
<p>A circuit is drawn using standard symbols (Fig. 1) so that anyone can read it. Points worth remembering for the board exam:</p>
<ul>
  <li>In a cell, the <b>longer</b> line is the positive terminal and the shorter, thicker line the negative terminal. Two or more cells joined together form a <b>battery</b>.</li>
  <li>A plug key with the plug in (closed) lets current flow; with the plug out (open) the circuit is broken.</li>
  <li>A dot marks a joint between wires; wires that only cross have no dot.</li>
  <li>A <b>rheostat</b> is a variable resistance used to change the current in a circuit without changing the source.</li>
</ul>
"""),
("Ohm's law", """
<p><b>Activity (verifying Ohm's law):</b> a nichrome wire XY, an ammeter, a plug key and a battery are connected in series, with a voltmeter across XY (Fig. 2). The current is changed by using one, two, three and then four cells, and each time the ammeter reading I and the voltmeter reading V are noted.</p>
<p><b>Observation:</b> V/I comes out approximately the same every time, and the graph of V against I is a <b>straight line through the origin</b> (Fig. 3).</p>
<p><b>Ohm's law:</b> the potential difference across a metallic wire is directly proportional to the current through it, provided its <b>temperature remains the same</b>.</p>
<p class="eq">V ∝ I  ⇒  V = IR</p>
<p>The constant R is the <b>resistance</b> of the conductor — its property of opposing the flow of charge. Its SI unit is the <b>ohm (Ω)</b>: a conductor has a resistance of 1 Ω if a current of 1 A flows through it when the potential difference across its ends is 1 V. Since I = V/R, for a fixed potential difference the current is <b>inversely proportional</b> to resistance: doubling R halves I.</p>
<p><b>Activity (different conductors):</b> when the nichrome wire is replaced by a torch bulb, a 10 W bulb and other components in turn, the ammeter reading changes each time even though the cells are the same. So resistance depends on the conductor. A conductor with appreciable resistance is called a <b>resistor</b>. Good conductors have low resistance; insulators have very high resistance.</p>
"""),
("Factors on which the resistance of a conductor depends", """
<p><b>Activity:</b> the current is compared for wires of the same material but different lengths and thicknesses, and for wires of different materials. <b>Observations:</b> the current falls when the length is increased, rises when a thicker wire of the same material is used, and changes when the material is changed. The resistance of a uniform metallic conductor therefore</p>
<ul>
  <li>is directly proportional to its <b>length</b> (R ∝ l),</li>
  <li>is inversely proportional to its <b>area of cross-section</b> (R ∝ 1/A), and</li>
  <li>depends on the <b>nature of the material</b> (and its temperature).</li>
</ul>
<p class="eq">R = ρ l / A</p>
<p>ρ (rho) is the <b>resistivity</b> of the material, with SI unit <b>Ω m</b>. It depends only on the material and temperature — not on the length or thickness of the wire. Metals and alloys have very low resistivities (about 10⁻⁸ to 10⁻⁶ Ω m), so they are good conductors; insulators such as rubber and glass have resistivities of about 10¹² to 10¹⁷ Ω m. Silver is the best conductor; copper and aluminium are used for transmission wires. An <b>alloy</b> generally has a higher resistivity than its constituent metals and does not oxidise (burn) readily at high temperatures, so alloys such as nichrome are used in heating elements, and tungsten is used for bulb filaments.</p>
"""),
("Resistors in series", """
<p>Resistors joined end to end so that the same current passes through each are in <b>series</b>. <b>Activities:</b> the ammeter shows the <b>same reading</b> wherever it is placed in a series circuit; and the voltmeter reading across the whole combination equals the <b>sum</b> of the readings across each resistor.</p>
<p><b>Derivation:</b> let the current be I. Then V₁ = IR₁, V₂ = IR₂, V₃ = IR₃. If Rₛ is the equivalent resistance, V = IRₛ. Since V = V₁ + V₂ + V₃,</p>
<p class="eq">IRₛ = IR₁ + IR₂ + IR₃  ⇒  Rₛ = R₁ + R₂ + R₃</p>
<p>The equivalent resistance in series is <b>greater than the largest</b> individual resistance.</p>
"""),
("Resistors in parallel", """
<p>Resistors joined between the same two points are in <b>parallel</b>; each has the <b>same potential difference</b>. <b>Activity:</b> the total current I in the main circuit equals the sum of the currents in the separate branches: I = I₁ + I₂ + I₃.</p>
<p><b>Derivation:</b> I₁ = V/R₁, I₂ = V/R₂, I₃ = V/R₃, and for the equivalent resistance Rₚ, I = V/Rₚ. Substituting in I = I₁ + I₂ + I₃,</p>
<p class="eq">V/Rₚ = V/R₁ + V/R₂ + V/R₃  ⇒  1/Rₚ = 1/R₁ + 1/R₂ + 1/R₃</p>
<p>The equivalent resistance in parallel is <b>less than the smallest</b> individual resistance. For n equal resistors R, Rₚ = R/n.</p>
<p><b>Why homes are wired in parallel, not series:</b> in series, if one appliance fails or is switched off the whole circuit breaks; all appliances share the same current, though a bulb and a heater need very different currents; and the large total resistance reduces the current. In parallel, each appliance gets the full mains voltage, draws the current it needs, and can be switched on or off independently.</p>
"""),
("Heating effect of electric current", """
<p>A cell's energy keeps the current flowing. Part of it may do useful work (turn a fan); the rest is lost as heat in the resistance. If the circuit has only a resistor, <b>all</b> the energy is converted into heat. This is the <b>heating effect of current</b>.</p>
<p><b>Derivation:</b> a current I flows through a resistor R for time t, with potential difference V. The charge moved is Q = It, and the work done is W = VQ = VIt. This appears as heat, so H = VIt. Putting V = IR,</p>
<p class="eq">H = I²Rt   (Joule's law of heating)</p>
<p>The heat produced is directly proportional to (i) the <b>square</b> of the current, (ii) the resistance, and (iii) the time for which the current flows. Doubling the current makes four times as much heat.</p>
"""),
("Practical applications of the heating effect", """
<p>The heating effect is unwanted in computers, fans and transmission lines, but it is put to use in the electric iron, toaster, oven, kettle and room heater.</p>
<ul>
  <li><b>Electric bulb:</b> the filament must stay very hot without melting, so it is made of <b>tungsten</b> (melting point 3380 °C). The bulb is filled with chemically inactive <b>nitrogen and argon</b> to prolong the filament's life. Most of the energy appears as heat; only a small part is given out as light.</li>
  <li><b>Electric fuse:</b> a wire of a metal or alloy of suitable melting point (such as aluminium, copper, iron or lead), placed in a porcelain cartridge and connected in <b>series</b> with the appliance. If the current exceeds the safe value, the wire heats up, melts and breaks the circuit, protecting the appliance. Fuses in homes are rated 1 A, 2 A, 3 A, 5 A, 10 A and so on; a 1 kW iron on 220 V draws about 4.5 A, so it needs a 5 A fuse.</li>
</ul>
"""),
("Electric power", """
<p>The rate at which electric energy is consumed or dissipated is <b>electric power</b>:</p>
<p class="eq">P = VI = I²R = V²/R</p>
<p>The SI unit is the <b>watt (W)</b>: 1 W is the power of a device that carries 1 A at a potential difference of 1 V. 1 kilowatt (kW) = 1000 W.</p>
<p>Energy = power × time. The commercial unit of electrical energy is the <b>kilowatt hour (kWh)</b>, commonly called a <b>unit</b>: the energy used in one hour at a rate of 1000 W.</p>
<p class="eq">1 kWh = 1000 W × 3600 s = 3.6 × 10⁶ J</p>
<p>We pay for <b>energy</b> (kWh), not for current or power. Many people wrongly say they pay for “electricity”; the meter actually counts units of energy.</p>
"""),
],
"diagrams": [
("symbols", "Standard symbols used in circuit diagrams. In a cell the longer line is the positive terminal.", """
<svg viewBox="0 0 480 410" role="img" aria-labelledby="t-sym" xmlns="http://www.w3.org/2000/svg">
<title id="t-sym">Circuit symbols: cell, battery, plug key open and closed, wire joint, wires crossing, bulb, resistor, rheostat, ammeter, voltmeter</title>
<g stroke="#1f2937" stroke-width="2.2" fill="none" stroke-linecap="round">
<!-- row 1: cell -->
<path d="M30 45 H74 M86 45 H130"/><line x1="74" y1="27" x2="74" y2="63"/><line x1="86" y1="36" x2="86" y2="54" stroke-width="5"/>
<!-- battery -->
<path d="M185 45 H218 M262 45 H295"/><line x1="218" y1="27" x2="218" y2="63"/><line x1="228" y1="36" x2="228" y2="54" stroke-width="5"/>
<line x1="228" y1="45" x2="252" y2="45" stroke-dasharray="4 4"/><line x1="252" y1="27" x2="252" y2="63"/><line x1="262" y1="36" x2="262" y2="54" stroke-width="5"/>
<!-- plug key open -->
<path d="M350 45 H389 M411 45 H450"/><path d="M394 31 Q382 45 394 59"/><path d="M406 31 Q418 45 406 59"/>
<!-- row 2: plug key closed -->
<path d="M30 145 H69 M91 145 H130"/><path d="M74 131 Q62 145 74 159"/><path d="M86 131 Q98 145 86 159"/>
<!-- joint -->
<path d="M190 145 H290 M240 121 V169"/>
<!-- crossing -->
<path d="M350 145 H450 M400 121 V169"/>
<!-- row 3: bulb -->
<path d="M30 245 H66 M94 245 H130"/><circle cx="80" cy="245" r="14"/><path d="M70 235 L90 255 M90 235 L70 255"/>
<!-- resistor -->
<path d="M190 245 H210 L215 236 L225 254 L235 236 L245 254 L255 236 L265 254 L270 245 H290"/>
<!-- rheostat -->
<path d="M350 245 H370 L375 236 L385 254 L395 236 L405 254 L415 236 L425 254 L430 245 H450"/>
<path d="M374 266 L424 222"/>
<!-- row 4: ammeter, voltmeter -->
<path d="M110 345 H145 M175 345 H210"/><circle cx="160" cy="345" r="15"/>
<path d="M270 345 H305 M335 345 H370"/><circle cx="320" cy="345" r="15"/>
</g>
<polygon points="428,218 413,223 421,232" fill="#1f2937"/>
<circle cx="80" cy="145" r="4.5" fill="#1f2937"/><circle cx="240" cy="145" r="4.5" fill="#1f2937"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<text x="66" y="24" font-size="14" font-weight="700">+</text><text x="95" y="30" font-size="15" font-weight="700">−</text>
<text x="210" y="24" font-size="14" font-weight="700">+</text><text x="271" y="30" font-size="15" font-weight="700">−</text>
<text x="160" y="350" font-weight="700" font-size="14">A</text><text x="320" y="350" font-weight="700" font-size="14">V</text>
<text x="136" y="337" font-size="12">+</text><text x="184" y="337" font-size="13">−</text>
<text x="296" y="337" font-size="12">+</text><text x="344" y="337" font-size="13">−</text>
<text x="80" y="89" font-weight="700">Electric cell</text>
<text x="240" y="89" font-weight="700">Battery</text><text x="240" y="105" font-size="12">(combination of cells)</text>
<text x="400" y="89" font-weight="700">Plug key (open)</text><text x="400" y="105" font-size="12">switch OFF</text>
<text x="80" y="189" font-weight="700">Plug key (closed)</text><text x="80" y="205" font-size="12">switch ON</text>
<text x="240" y="189" font-weight="700">Wire joint</text>
<text x="400" y="189" font-weight="700">Wires crossing</text><text x="400" y="205" font-size="12">(no joint)</text>
<text x="80" y="289" font-weight="700">Electric bulb</text>
<text x="240" y="289" font-weight="700">Resistor</text><text x="240" y="305" font-size="12">(resistance R)</text>
<text x="400" y="289" font-weight="700">Rheostat</text><text x="400" y="305" font-size="12">(variable resistance)</text>
<text x="160" y="389" font-weight="700">Ammeter</text>
<text x="320" y="389" font-weight="700">Voltmeter</text>
</g>
</svg>
"""),
("ohm", "Circuit to verify Ohm's law: ammeter in series, voltmeter in parallel across the nichrome wire XY. The current is varied with the rheostat (or by changing the number of cells).", """
<svg viewBox="0 0 560 360" role="img" aria-labelledby="t-ohm" xmlns="http://www.w3.org/2000/svg">
<title id="t-ohm">Circuit diagram for verifying Ohm's law</title>
<g stroke="#1f2937" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round">
<!-- top: battery + key -->
<path d="M110 120 V70 H170 M182 70 H200 M212 70 H289 M311 70 H470 V132 M470 168 V230 H350"/>
<line x1="170" y1="52" x2="170" y2="88"/><line x1="182" y1="61" x2="182" y2="79" stroke-width="5"/>
<line x1="200" y1="52" x2="200" y2="88"/><line x1="212" y1="61" x2="212" y2="79" stroke-width="5"/>
<path d="M294 56 Q282 70 294 84"/><path d="M306 56 Q318 70 306 84"/>
<!-- ammeter -->
<circle cx="470" cy="150" r="18"/>
<!-- left: rheostat -->
<path d="M110 120 L101 125 L119 135 L101 145 L119 155 L101 165 L119 175 L110 180 V230 H230"/>
<path d="M92 194 L124 112"/>
<!-- resistor XY -->
<path d="M230 230 L236 221 L248 239 L260 221 L272 239 L284 221 L296 239 L308 221 L320 239 L332 221 L344 239 L350 230"/>
<!-- voltmeter -->
<path d="M230 230 V300 H272 M308 300 H350 V230"/><circle cx="290" cy="300" r="18"/>
</g>
<polygon points="126,107 115,119 126,121" fill="#1f2937"/>
<circle cx="300" cy="70" r="4.5" fill="#1f2937"/>
<circle cx="230" cy="230" r="4" fill="#1f2937"/><circle cx="350" cy="230" r="4" fill="#1f2937"/>
<!-- current arrows -->
<polygon points="134,70 146,64 146,76" fill="#b91c1c"/>
<polygon points="182,230 170,224 170,236" fill="#b91c1c"/>
<polygon points="470,200 464,212 476,212" fill="#b91c1c"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="140" y="94" fill="#b91c1c" font-weight="700">I</text>
<text x="191" y="34" text-anchor="middle" font-weight="700">Battery</text>
<text x="162" y="50" font-size="14" font-weight="700">+</text><text x="216" y="52" font-size="15" font-weight="700">−</text>
<text x="300" y="42" text-anchor="middle" font-weight="700">Plug key (K)</text>
<text x="470" y="155" text-anchor="middle" font-weight="700" font-size="15">A</text>
<text x="478" y="186" font-size="13">+</text><text x="478" y="124" font-size="14">−</text>
<text x="500" y="146" font-weight="700">Ammeter</text>
<text x="88" y="148" text-anchor="end" font-weight="700">Rheostat</text>
<text x="290" y="305" text-anchor="middle" font-weight="700" font-size="15">V</text>
<text x="258" y="292" font-size="13">+</text><text x="314" y="292" font-size="14">−</text>
<text x="290" y="342" text-anchor="middle" font-weight="700">Voltmeter (across XY)</text>
<text x="222" y="216" text-anchor="end" font-weight="700">X</text><text x="358" y="216" font-weight="700">Y</text>
<text x="290" y="206" text-anchor="middle">Nichrome wire</text>
</g>
</svg>
"""),
("vi-graph", "V–I graph for a nichrome wire: a straight line through the origin. With V on the y-axis, the slope ΔV/ΔI gives the resistance R.", """
<svg viewBox="0 0 520 340" role="img" aria-labelledby="t-vi" xmlns="http://www.w3.org/2000/svg">
<title id="t-vi">Graph of potential difference against current for a nichrome wire</title>
<g stroke="#e5e7eb" stroke-width="1">
<path d="M160 290 V50 M250 290 V50 M340 290 V50 M430 290 V50 M70 234 H470 M70 178 H470 M70 122 H470 M70 66 H470"/>
</g>
<g stroke="#1f2937" stroke-width="2.2" fill="none">
<path d="M70 290 H480 M70 290 V36"/>
<path d="M160 290 v6 M250 290 v6 M340 290 v6 M430 290 v6 M70 234 h-6 M70 178 h-6 M70 122 h-6 M70 66 h-6"/>
</g>
<polygon points="488,290 476,284 476,296" fill="#1f2937"/><polygon points="70,28 64,40 76,40" fill="#1f2937"/>
<line x1="70" y1="290" x2="452" y2="52" stroke="#1d4ed8" stroke-width="2.6"/>
<path d="M250 178 H430 V66" fill="none" stroke="#b91c1c" stroke-width="1.8" stroke-dasharray="6 4"/>
<g fill="#1d4ed8"><circle cx="160" cy="234" r="5"/><circle cx="250" cy="178" r="5"/><circle cx="340" cy="122" r="5"/><circle cx="430" cy="66" r="5"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="58" y="306" text-anchor="middle">O</text>
<text x="160" y="310" text-anchor="middle">0.25</text><text x="250" y="310" text-anchor="middle">0.50</text><text x="340" y="310" text-anchor="middle">0.75</text><text x="430" y="310" text-anchor="middle">1.00</text>
<text x="58" y="238" text-anchor="end">1</text><text x="58" y="182" text-anchor="end">2</text><text x="58" y="126" text-anchor="end">3</text><text x="58" y="70" text-anchor="end">4</text>
<text x="275" y="333" text-anchor="middle" font-weight="700">Current I (ampere) →</text>
<text x="24" y="170" text-anchor="middle" font-weight="700" transform="rotate(-90 24 170)">Potential difference V (volt) →</text>
<text x="340" y="196" text-anchor="middle" fill="#b91c1c">ΔI = 0.50 A</text>
<text x="438" y="126" fill="#b91c1c">ΔV = 2.0 V</text>
<text x="88" y="58" font-weight="700">Straight line through origin: V ∝ I</text>
<text x="88" y="78">slope = ΔV / ΔI = 2.0 / 0.50 = 4 Ω = R</text>
</g>
</svg>
"""),
("series", "Resistors in series: the same current I flows through each, and the potential differences add up, V = V₁ + V₂ + V₃.", """
<svg viewBox="0 0 520 300" role="img" aria-labelledby="t-ser" xmlns="http://www.w3.org/2000/svg">
<title id="t-ser">Three resistors connected in series with a battery, key and ammeter</title>
<g stroke="#1f2937" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="M130 60 H60 V180 H110 M170 180 H220 M280 180 H330 M390 180 H460 V60 H398 M362 60 H271 M249 60 H170 M142 60 H158"/>
<line x1="130" y1="42" x2="130" y2="78"/><line x1="142" y1="51" x2="142" y2="69" stroke-width="5"/>
<line x1="158" y1="42" x2="158" y2="78"/><line x1="170" y1="51" x2="170" y2="69" stroke-width="5"/>
<path d="M254 46 Q242 60 254 74"/><path d="M266 46 Q278 60 266 74"/>
<circle cx="380" cy="60" r="18"/>
<path d="M110 180 L115 171 L125 189 L135 171 L145 189 L155 171 L165 189 L170 180"/>
<path d="M220 180 L225 171 L235 189 L245 171 L255 189 L265 171 L275 189 L280 180"/>
<path d="M330 180 L335 171 L345 189 L355 171 L365 189 L375 171 L385 189 L390 180"/>
</g>
<circle cx="260" cy="60" r="4.5" fill="#1f2937"/>
<g stroke="#6b7280" stroke-width="1.4" fill="none">
<path d="M110 212 H170 M110 206 V218 M170 206 V218"/>
<path d="M220 212 H280 M220 206 V218 M280 206 V218"/>
<path d="M330 212 H390 M330 206 V218 M390 206 V218"/>
<path d="M110 252 H390 M110 246 V258 M390 246 V258"/>
</g>
<polygon points="60,110 54,98 66,98" fill="#b91c1c"/><polygon points="200,180 188,174 188,186" fill="#b91c1c"/><polygon points="310,180 298,174 298,186" fill="#b91c1c"/><polygon points="460,130 454,142 466,142" fill="#b91c1c"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<text x="150" y="28" font-weight="700">Battery</text>
<text x="122" y="42" font-size="14" font-weight="700">+</text><text x="180" y="46" font-size="15" font-weight="700">−</text>
<text x="260" y="34" font-weight="700">K</text>
<text x="380" y="65" font-weight="700" font-size="15">A</text>
<text x="408" y="50">+</text><text x="352" y="50" font-size="14">−</text>
<text x="140" y="160" font-weight="700">R₁</text><text x="250" y="160" font-weight="700">R₂</text><text x="360" y="160" font-weight="700">R₃</text>
<text x="140" y="234">V₁</text><text x="250" y="234">V₂</text><text x="360" y="234">V₃</text>
<text x="250" y="276" font-weight="700">V = V₁ + V₂ + V₃</text>
<text x="44" y="112" fill="#b91c1c" font-weight="700">I</text><text x="200" y="168" fill="#b91c1c" font-weight="700">I</text><text x="310" y="168" fill="#b91c1c" font-weight="700">I</text><text x="476" y="140" fill="#b91c1c" font-weight="700">I</text>
</g>
</svg>
"""),
("parallel", "Resistors in parallel: each has the same potential difference V, and the branch currents add up, I = I₁ + I₂ + I₃.", """
<svg viewBox="0 0 520 330" role="img" aria-labelledby="t-par" xmlns="http://www.w3.org/2000/svg">
<title id="t-par">Three resistors connected in parallel with a battery, key and ammeter in the main circuit</title>
<g stroke="#1f2937" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="M170 50 H110 V270 H230 M290 270 H410 V50 H378 M342 50 H301 M279 50 H212 M182 50 H200"/>
<line x1="170" y1="32" x2="170" y2="68"/><line x1="182" y1="41" x2="182" y2="59" stroke-width="5"/>
<line x1="200" y1="32" x2="200" y2="68"/><line x1="212" y1="41" x2="212" y2="59" stroke-width="5"/>
<path d="M284 36 Q272 50 284 64"/><path d="M296 36 Q308 50 296 64"/>
<circle cx="360" cy="50" r="18"/>
<path d="M110 140 H230 M290 140 H410 M110 205 H230 M290 205 H410"/>
<path d="M230 140 L235 131 L245 149 L255 131 L265 149 L275 131 L285 149 L290 140"/>
<path d="M230 205 L235 196 L245 214 L255 196 L265 214 L275 196 L285 214 L290 205"/>
<path d="M230 270 L235 261 L245 279 L255 261 L265 279 L275 261 L285 279 L290 270"/>
</g>
<circle cx="290" cy="50" r="4.5" fill="#1f2937"/>
<g fill="#1f2937"><circle cx="110" cy="140" r="4.5"/><circle cx="110" cy="205" r="4.5"/><circle cx="410" cy="140" r="4.5"/><circle cx="410" cy="205" r="4.5"/></g>
<g fill="#b91c1c"><polygon points="110,102 104,90 116,90"/><polygon points="176,140 164,134 164,146"/><polygon points="176,205 164,199 164,211"/><polygon points="176,270 164,264 164,276"/><polygon points="410,92 404,104 416,104"/></g>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937" text-anchor="middle">
<text x="191" y="20" font-weight="700">Battery</text>
<text x="162" y="30" font-size="14" font-weight="700">+</text><text x="220" y="34" font-size="15" font-weight="700">−</text>
<text x="290" y="26" font-weight="700">K</text>
<text x="360" y="55" font-weight="700" font-size="15">A</text>
<text x="388" y="40">+</text><text x="332" y="40" font-size="14">−</text>
<text x="260" y="124" font-weight="700">R₁</text><text x="260" y="189" font-weight="700">R₂</text><text x="260" y="254" font-weight="700">R₃</text>
<text x="170" y="128" fill="#b91c1c" font-weight="700">I₁</text><text x="170" y="193" fill="#b91c1c" font-weight="700">I₂</text><text x="170" y="258" fill="#b91c1c" font-weight="700">I₃</text>
<text x="94" y="100" fill="#b91c1c" font-weight="700">I</text><text x="426" y="102" fill="#b91c1c" font-weight="700">I</text>
<text x="260" y="314" font-weight="700">I = I₁ + I₂ + I₃   (same V across R₁, R₂, R₃)</text>
</g>
</svg>
"""),
],
"formulas": [
("Electric current", "I = Q / t; 1 A = 1 C s⁻¹", "Q = 300 C in 10 min → I = 300/600 = 0.5 A"),
("Charge of electrons", "Q = ne; e = 1.6 × 10⁻¹⁹ C", "1 C = 6.25 × 10¹⁸ electrons"),
("Potential difference", "V = W / Q; 1 V = 1 J C⁻¹", "W = VQ = 12 × 2 = 24 J"),
("Ohm's law", "V = IR (temperature constant)", "220 V across 1100 Ω → I = 0.2 A"),
("Resistance and resistivity", "R = ρl / A; ρ in Ω m", "Length doubled → R doubled; diameter doubled → R/4"),
("Series combination", "Rₛ = R₁ + R₂ + R₃; same I", "2 Ω + 3 Ω + 5 Ω = 10 Ω"),
("Parallel combination", "1/Rₚ = 1/R₁ + 1/R₂ + 1/R₃; same V", "6 Ω ∥ 3 Ω → Rₚ = 2 Ω"),
("n equal resistors", "Series: nR; parallel: R/n", "four 8 Ω in parallel → 2 Ω"),
("Joule's law of heating", "H = I²Rt = VIt = (V²/R)t", "2 A, 5 Ω, 10 s → H = 200 J"),
("Electric power", "P = VI = I²R = V²/R; unit W", "220 V, 0.5 A → P = 110 W"),
("Electrical energy", "E = P × t; 1 kWh = 3.6 × 10⁶ J", "400 W × 8 h × 30 days = 96 kWh"),
],
"worked": [
("A current of 0.4 A flows through a bulb for 5 minutes. Find the charge that passes and the number of electrons that make it up. (2 marks)", """
<ol>
<li>t = 5 min = 300 s. Q = It = 0.4 × 300 = <b>120 C</b>.</li>
<li>n = Q/e = 120 / (1.6 × 10⁻¹⁹) = <b>7.5 × 10²⁰ electrons</b>.</li>
</ol>
"""),
("A student records these readings for a resistor: V = 1.0, 2.0, 3.0, 4.0 V and I = 0.25, 0.50, 0.75, 1.00 A. State Ohm's law, find the resistance, and describe the V–I graph. (3 marks)", """
<ol>
<li><b>Ohm's law:</b> the potential difference across a metallic conductor is directly proportional to the current through it, provided its temperature remains the same (V = IR).</li>
<li>V/I = 1.0/0.25 = 2.0/0.50 = 3.0/0.75 = 4.0/1.00 = <b>4 Ω</b> in every case, so R = 4 Ω.</li>
<li>Because V/I is constant, the V–I graph is a <b>straight line passing through the origin</b>; its slope (ΔV/ΔI) equals the resistance, 4 Ω.</li>
</ol>
"""),
("A wire of resistance R is stretched uniformly to twice its length. What is its new resistance? Does its resistivity change? (2 marks)", """
<ol>
<li>Stretching does not change the volume, so if the length becomes 2l the area becomes A/2.</li>
<li>R′ = ρ(2l)/(A/2) = 4 × ρl/A = <b>4R</b>.</li>
</ol>
<p class="ans">The resistance becomes four times. The <b>resistivity does not change</b>, because it depends only on the material and temperature, not on the dimensions.</p>
"""),
("A copper wire has a diameter of 0.5 mm and resistivity 1.6 × 10⁻⁸ Ω m. What length of this wire is needed to make a 10 Ω resistor? How does the resistance change if the diameter is doubled? (3 marks)", """
<ol>
<li>r = 0.25 mm = 2.5 × 10⁻⁴ m. A = πr² = 3.14 × (2.5 × 10⁻⁴)² = 3.14 × 6.25 × 10⁻⁸ ≈ 1.963 × 10⁻⁷ m².</li>
<li>From R = ρl/A: l = RA/ρ = (10 × 1.963 × 10⁻⁷)/(1.6 × 10⁻⁸) ≈ <b>122.7 m</b> (about 123 m).</li>
<li>Doubling the diameter makes the area 4 times, so the resistance becomes one-fourth: 10/4 = <b>2.5 Ω</b>.</li>
</ol>
"""),
("Two 4 Ω resistors are connected in parallel, and this combination is joined in series with a 3 Ω resistor and a 10 V battery. Find (a) the total resistance, (b) the current from the battery, (c) the potential difference across the 3 Ω resistor and the current in each 4 Ω resistor. (3 marks)", """
<ol>
<li>(a) Parallel part: 1/Rₚ = 1/4 + 1/4 = 1/2 → Rₚ = 2 Ω. Total R = 2 + 3 = <b>5 Ω</b>.</li>
<li>(b) I = V/R = 10/5 = <b>2 A</b>.</li>
<li>(c) Across 3 Ω: V = 2 × 3 = <b>6 V</b>. Across the parallel pair: 2 × 2 = 4 V (check: 6 + 4 = 10 V). Current in each 4 Ω resistor = 4/4 = <b>1 A</b> (check: 1 + 1 = 2 A).</li>
</ol>
"""),
("(a) Derive an expression for the equivalent resistance of three resistors R₁, R₂ and R₃ connected in parallel. (b) Resistors of 6 Ω, 12 Ω and 4 Ω are connected in parallel across a 12 V battery. Find the equivalent resistance, the total current and the current through each resistor. (5 marks)", """
<ol>
<li>(a) In parallel, each resistor has the same potential difference V, and the main current divides: I = I₁ + I₂ + I₃.</li>
<li>By Ohm's law I₁ = V/R₁, I₂ = V/R₂, I₃ = V/R₃, and for the equivalent resistance I = V/Rₚ.</li>
<li>So V/Rₚ = V/R₁ + V/R₂ + V/R₃; dividing by V: <b>1/Rₚ = 1/R₁ + 1/R₂ + 1/R₃</b>.</li>
<li>(b) 1/Rₚ = 1/6 + 1/12 + 1/4 = 2/12 + 1/12 + 3/12 = 6/12 → <b>Rₚ = 2 Ω</b>.</li>
<li>Total current I = 12/2 = <b>6 A</b>.</li>
<li>I₁ = 12/6 = <b>2 A</b>; I₂ = 12/12 = <b>1 A</b>; I₃ = 12/4 = <b>3 A</b>. Check: 2 + 1 + 3 = 6 A. ✔</li>
</ol>
<p class="ans">Rₚ = 2 Ω is smaller than the smallest resistor (4 Ω), as expected for a parallel combination.</p>
"""),
("Two bulbs are rated 100 W, 220 V and 60 W, 220 V. Find their resistances. Which glows brighter when they are connected (a) in parallel and (b) in series across 220 V? (3 marks)", """
<ol>
<li>R = V²/P. R(100 W) = 220²/100 = 48400/100 = <b>484 Ω</b>; R(60 W) = 48400/60 ≈ <b>807 Ω</b>.</li>
<li>(a) In parallel each bulb gets the full 220 V and works at its rated power, so the <b>100 W bulb</b> glows brighter.</li>
<li>(b) In series the same current flows through both, so P = I²R is larger for the larger resistance: the <b>60 W bulb</b> glows brighter.</li>
</ol>
"""),
("An electric iron is rated 1000 W, 220 V. (a) What current does it draw and what is its resistance? (b) Which fuse should be used: 2 A, 5 A or 10 A? (c) How much heat does it produce in 1 minute? (d) If it is used for 30 minutes a day for 30 days, find the energy used and its cost at ₹7 per kWh. (5 marks)", """
<ol>
<li>(a) I = P/V = 1000/220 ≈ <b>4.55 A</b>. R = V²/P = 48400/1000 = <b>48.4 Ω</b>.</li>
<li>(b) The fuse rating must be a little above the normal current: <b>5 A</b>. A 2 A fuse would blow at once; a 10 A fuse would not protect the iron.</li>
<li>(c) H = P × t = 1000 × 60 = <b>60 000 J</b> (60 kJ).</li>
<li>(d) Energy = 1 kW × 0.5 h × 30 = <b>15 kWh</b> (15 units). Cost = 15 × 7 = <b>₹105</b>.</li>
</ol>
"""),
],
"mistakes": [
("Wrong meter connections", "Drawing the voltmeter in series and the ammeter in parallel.", "Ammeter in series (low resistance); voltmeter in parallel across the resistor (high resistance)."),
("Dropping the condition in Ohm's law", "“V is proportional to I.”", "“V ∝ I for a metallic conductor, provided its temperature remains the same.”"),
("Confusing resistance and resistivity", "“The resistivity of a wire doubles when its length is doubled.”", "Resistance doubles; resistivity depends only on the material and temperature."),
("Forgetting to invert in parallel", "1/Rₚ = 1/6 + 1/3 = 1/2, so Rₚ = 1/2 Ω.", "1/Rₚ = 1/2, so Rₚ = 2 Ω. Always take the reciprocal at the end."),
("Using mm or cm in R = ρl/A", "Putting d = 0.5 mm directly, or using diameter instead of radius in πr².", "Convert to metres and use r = d/2: A = π(0.25 × 10⁻³ m)²."),
("Mixing up energy units", "Energy = 1000 W × 2 h = 2000 kWh.", "Convert W to kW first: 1 kW × 2 h = 2 kWh (= 7.2 × 10⁶ J)."),
("Thinking heat ∝ current", "“Doubling the current doubles the heat.”", "H = I²Rt, so doubling the current makes four times the heat."),
],
"revision": [
"I = Q/t; 1 A = 1 C/s; 1 C = 6.25 × 10¹⁸ electrons (e = 1.6 × 10⁻¹⁹ C).",
"Conventional current flows from + to − outside the cell, opposite to electron flow.",
"V = W/Q; 1 V = 1 J/C. Voltmeter in parallel, ammeter in series.",
"In a cell symbol the longer line is the positive terminal.",
"Ohm's law: V = IR at constant temperature; V–I graph is a straight line through the origin.",
"1 Ω: 1 A flows when 1 V is applied. A rheostat changes the current in a circuit.",
"R = ρl/A: R ∝ length, R ∝ 1/area; resistivity (Ω m) depends only on material and temperature.",
"Stretching a wire to n times its length makes its resistance n² times.",
"Series: Rₛ = R₁ + R₂ + R₃, same current, voltages add; Rₛ greater than the largest.",
"Parallel: 1/Rₚ = 1/R₁ + 1/R₂ + 1/R₃, same voltage, currents add; Rₚ less than the smallest.",
"Homes are wired in parallel: full voltage to each appliance, independent switching.",
"Joule's law: H = I²Rt — heat ∝ I², R and t.",
"Heating elements use alloys (nichrome): high resistivity, do not oxidise readily when hot.",
"Bulb filament: tungsten (m.p. 3380 °C), bulb filled with nitrogen and argon.",
"Fuse: low-melting wire in series; rating slightly above the normal current (1 kW iron → 5 A).",
"P = VI = I²R = V²/R; 1 kWh = 1 unit = 3.6 × 10⁶ J.",
],
"practice": [
("chapters/electricity-10.html", "Electricity quiz"),
("cbse-class-10-science-mock-tests.html", "Class 10 Science mock tests"),
("virtual-labs/physics/01-ohm-s-law.html", "Virtual lab: Ohm's law"),
("virtual-labs/physics/04-combination-of-resistors.html", "Virtual lab: series and parallel resistors"),
("virtual-labs/physics/06-heating-effect-of-current.html", "Virtual lab: heating effect of current"),
("formula-board/", "Formula Board revision cards"),
],
}
