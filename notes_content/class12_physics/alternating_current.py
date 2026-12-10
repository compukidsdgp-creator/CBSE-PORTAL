"""Class 12 Physics — Chapter 7: Alternating Current (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "alternating-current",
"class": "12", "subject": "Physics", "subject_slug": "physics", "number": 7,
"title": "Alternating Current",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-10",
"unit": "Unit IV · Electromagnetic Induction and Alternating Currents",
"description": "CBSE Class 12 Physics Chapter 7 notes: peak and rms values, phasors, AC through a resistor, inductor and capacitor, reactance, impedance of a series LCR circuit, resonance, power factor and wattless current, and the transformer — with phasor diagrams, derivations, solved numericals and common mistakes.",
"glance": """
<p>The mains supply in our homes is an <b>alternating</b> voltage: it rises, falls and reverses 50 times every second. This chapter asks what current such a voltage drives through a resistor, an inductor, a capacitor and all three in series. The tool for every answer is the <b>phasor</b> — a rotating arrow whose projection gives the instantaneous value. You will meet reactance and impedance, the special condition called <b>resonance</b>, why some currents carry no power, and how a transformer changes voltage so that power can be sent over long distances with little loss.</p>
<ul>
  <li>rms values: I = iₘ/√2, V = vₘ/√2, and why meters read rms.</li>
  <li>Phase relations and phasor diagrams for pure R, L and C; X_L = ωL, X_C = 1/ωC.</li>
  <li>Series LCR: phasor diagram, Z = √[R² + (X_C − X_L)²], tan φ and resonance ω₀ = 1/√(LC).</li>
  <li>Average power P = VI cos φ, power factor and wattless current.</li>
  <li>Transformer: principle, turns ratio, energy losses and long-distance transmission.</li>
</ul>
""",
"concepts": [
("Why alternating current?", """
<p>An <b>alternating voltage</b> varies like a sine function of time, v = vₘ sin ωt, where vₘ is the peak value (amplitude) and ω = 2πν is the angular frequency. The current it drives is an <b>alternating current</b> (AC). In India the mains frequency is ν = 50 Hz.</p>
<p>Most of the electrical energy we use is supplied as AC rather than DC because AC voltage can be stepped up or down easily and efficiently with a <b>transformer</b>. That makes it economical to transmit power over long distances at high voltage and low current, and then reduce it to a safe value near the consumer. The AC itself is produced by an AC generator, which rotates a coil in a magnetic field (Chapter 6): ε = NBAω sin ωt.</p>
"""),
("AC voltage applied to a resistor", """
<p>Connect a resistor R to a source v = vₘ sin ωt. Kirchhoff's loop rule gives vₘ sin ωt = iR, so</p>
<p class="eq">i = iₘ sin ωt, &nbsp;&nbsp; iₘ = vₘ/R</p>
<p>Ohm's law holds for AC as for DC. Voltage and current reach their zero, maximum and minimum values <b>at the same instants</b>: they are <b>in phase</b>.</p>
<p><b>Average current.</b> Over one complete cycle the current is positive for half the time and negative for the other half, so its average is <b>zero</b>. That does not mean no energy is used: the heating effect does not depend on the direction of current.</p>
<p><b>Average power.</b> The instantaneous power is p = i²R = iₘ²R sin²ωt. Since sin²ωt = ½(1 − cos 2ωt) and the average of cos 2ωt over a cycle is zero, the average of sin²ωt is ½. Hence</p>
<p class="eq">P̄ = ½ iₘ²R</p>
<p><b>rms (effective) value.</b> To write AC power in the same form as DC power, define the rms current I by P̄ = I²R. Comparing, I² = ½iₘ², so</p>
<p class="eq">I = iₘ/√2 = 0.707 iₘ &nbsp;&nbsp;&nbsp; V = vₘ/√2 = 0.707 vₘ</p>
<p>The rms value of an alternating current is the steady (DC) current that would produce the same heat in the same resistor in the same time. With rms values, P = I²R = V²/R = VI, and V = IR — exactly as for DC. AC ammeters and voltmeters read rms values, and every quoted mains value is rms: “220 V” means V = 220 V, so the peak is vₘ = √2 × 220 ≈ 311 V.</p>
"""),
("Representing AC by phasors", """
<p>A <b>phasor</b> is a vector that rotates anticlockwise about the origin with angular speed ω. Its length equals the peak value (vₘ or iₘ), and its projection on the vertical axis gives the instantaneous value (vₘ sin ωt or iₘ sin ωt). The angle between the voltage phasor and the current phasor is the <b>phase difference</b> between them.</p>
<p>Phasors let us add alternating quantities that are not in phase by simple vector addition, instead of adding sine functions. For a resistor the V and I phasors point the same way (Fig. 1), because the two are in phase.</p>
"""),
("AC voltage applied to an inductor", """
<p>Connect a pure inductor L (negligible resistance) to v = vₘ sin ωt. The back emf −L di/dt must balance the applied voltage at every instant:</p>
<p class="eq">vₘ sin ωt − L di/dt = 0 &nbsp;⇒&nbsp; di/dt = (vₘ/L) sin ωt</p>
<p>Integrating with respect to time (the constant is zero because the current has no steady part):</p>
<p class="eq">i = −(vₘ/ωL) cos ωt = iₘ sin(ωt − π/2), &nbsp;&nbsp; iₘ = vₘ/ωL</p>
<p>The quantity ωL plays the role of resistance. It is called the <b>inductive reactance</b>:</p>
<p class="eq">X_L = ωL = 2πνL &nbsp;&nbsp; (unit: ohm), &nbsp;&nbsp; iₘ = vₘ/X_L</p>
<ul>
  <li>The current <b>lags</b> the voltage by π/2 (a quarter cycle): it reaches its maximum T/4 after the voltage does (Figs. 1 and 2).</li>
  <li>X_L ∝ ν: an inductor opposes rapidly changing currents more strongly. For DC (ν = 0), X_L = 0.</li>
</ul>
<p><b>Power.</b> p = vi = vₘ sin ωt × (−iₘ cos ωt) = −½ vₘiₘ sin 2ωt. The average of sin 2ωt over a cycle is zero, so the <b>average power supplied to a pure inductor is zero</b>. Energy is stored in the magnetic field during one quarter cycle and returned to the source in the next.</p>
<p><b>Example.</b> A pure inductor of 25.0 mH on a 220 V, 50 Hz supply has X_L = 2π × 50 × 0.025 = 7.85 Ω, so the rms current is I = 220/7.85 ≈ 28 A. Inserting a soft-iron rod into such a coil increases L and X_L, so a bulb in series with it glows <b>dimmer</b>.</p>
"""),
("AC voltage applied to a capacitor", """
<p>When a capacitor is connected to a DC source, current flows only briefly while it charges; once charged, the current stops. With an AC source the capacitor charges, discharges and charges the other way every cycle, so a current keeps flowing in the circuit.</p>
<p>With a capacitor C across v = vₘ sin ωt, the charge on it is q = Cv = Cvₘ sin ωt at every instant. The current is</p>
<p class="eq">i = dq/dt = ωCvₘ cos ωt = iₘ sin(ωt + π/2), &nbsp;&nbsp; iₘ = vₘ/(1/ωC)</p>
<p>The <b>capacitive reactance</b> is</p>
<p class="eq">X_C = 1/ωC = 1/(2πνC) &nbsp;&nbsp; (unit: ohm), &nbsp;&nbsp; iₘ = vₘ/X_C</p>
<ul>
  <li>The current <b>leads</b> the voltage by π/2: it reaches its maximum a quarter cycle <b>before</b> the voltage does (Figs. 1 and 2).</li>
  <li>X_C ∝ 1/ν: a capacitor passes high-frequency AC easily but <b>blocks DC</b> (ν = 0 gives X_C → ∞).</li>
</ul>
<p><b>Power.</b> p = vi = vₘ sin ωt × iₘ cos ωt = ½ vₘiₘ sin 2ωt, whose average over a cycle is <b>zero</b>. The capacitor stores energy in its electric field for a quarter cycle and gives it back in the next.</p>
<p><b>Example.</b> A 15.0 μF capacitor on 220 V, 50 Hz: X_C = 1/(2π × 50 × 15 × 10⁻⁶) ≈ 212 Ω and I = 220/212 ≈ 1.04 A. If the frequency is doubled, X_C halves and the current doubles. A bulb in series with a capacitor does not glow on DC at all (after the brief charging current), but glows on AC; reducing C increases X_C and makes it dimmer.</p>
"""),
("Series LCR circuit: phasor-diagram solution", """
<p>Let R, L and C be in series with a source v = vₘ sin ωt (Fig. 3). Because they are in series, the <b>same current</b> i = iₘ sin(ωt + φ) flows through all three at every instant. Draw the current phasor first, then the voltage phasors relative to it, using peak values:</p>
<ul>
  <li>V_R = iₘR, <b>in phase</b> with the current;</li>
  <li>V_L = iₘX_L, <b>leading</b> the current by π/2;</li>
  <li>V_C = iₘX_C, <b>lagging</b> the current by π/2.</li>
</ul>
<p>V_L and V_C point in exactly opposite directions, so their resultant is (V_C − V_L) along the line of V_C (taking V_C &gt; V_L). The source voltage is the phasor sum of V_R and (V_C − V_L), which are at right angles. From the right-angled triangle,</p>
<p class="eq">vₘ² = V_R² + (V_C − V_L)² = iₘ²[R² + (X_C − X_L)²]</p>
<p class="eq">iₘ = vₘ/Z, &nbsp;&nbsp; Z = √[R² + (X_C − X_L)²]</p>
<p>Z is the <b>impedance</b> of the circuit (unit: ohm). R, (X_C − X_L) and Z form the sides of a right-angled <b>impedance triangle</b>, and the phase angle φ between current and voltage is given by</p>
<p class="eq">tan φ = (X_C − X_L)/R, &nbsp;&nbsp; cos φ = R/Z</p>
<ul>
  <li>If X_C &gt; X_L, φ is positive: the circuit is mainly <b>capacitive</b> and the current <b>leads</b> the voltage.</li>
  <li>If X_L &gt; X_C, φ is negative: the circuit is mainly <b>inductive</b> and the current <b>lags</b> the voltage.</li>
</ul>
<p>Because the element voltages are out of phase, the arithmetic sum of the rms voltages across R, L and C can be larger than the source voltage. Only their phasor sum equals the source voltage — a favourite board question. All these relations hold equally with rms values (V = IZ).</p>
"""),
("Resonance", """
<p>Z = √[R² + (X_C − X_L)²] depends on frequency, because X_L rises and X_C falls as ω increases. At one particular frequency the two reactances are equal and cancel:</p>
<p class="eq">ω₀L = 1/ω₀C &nbsp;⇒&nbsp; ω₀ = 1/√(LC), &nbsp;&nbsp; ν₀ = 1/(2π√(LC))</p>
<p>This is <b>resonance</b>, and ω₀ is the <b>resonant frequency</b>. At resonance:</p>
<ul>
  <li>Z = R, its <b>minimum</b> value, so the current amplitude is <b>maximum</b>: iₘ = vₘ/R.</li>
  <li>φ = 0: current and source voltage are in phase, and the circuit behaves as a pure resistor.</li>
  <li>V_L and V_C are equal and opposite and cancel. Each can be much larger than the source voltage.</li>
</ul>
<p>The graph of current amplitude against ω (Fig. 4) peaks at ω₀; the smaller the resistance, the taller and narrower the peak. Resonance is possible only when the circuit contains <b>both</b> L and C, because only then can the two reactances cancel. A series RL or RC circuit cannot resonate.</p>
<p><b>Application: tuning a radio.</b> The antenna picks up signals of many frequencies. Turning the tuning knob changes the capacitance in an LCR circuit until its resonant frequency equals the frequency of the wanted station. The current from that station is then very large, while other stations give only small currents.</p>
"""),
("Power in an AC circuit: the power factor", """
<p>For a general circuit with v = vₘ sin ωt and i = iₘ sin(ωt + φ), the instantaneous power is</p>
<p class="eq">p = vi = vₘiₘ sin ωt sin(ωt + φ) = ½ vₘiₘ [cos φ − cos(2ωt + φ)]</p>
<p>The second term averages to zero over a cycle, so the average power is</p>
<p class="eq">P = ½ vₘiₘ cos φ = V I cos φ = I²Z cos φ = I²R</p>
<p>The factor <b>cos φ = R/Z</b> is the <b>power factor</b>. VI is called the apparent power; only the fraction cos φ of it is actually consumed.</p>
<ol>
  <li><b>Purely resistive circuit:</b> φ = 0, cos φ = 1, P = VI — maximum power.</li>
  <li><b>Purely inductive or capacitive circuit:</b> φ = ±π/2, cos φ = 0, P = 0, even though a current flows. Such a current is called <b>wattless current</b>.</li>
  <li><b>Series LCR circuit:</b> P = VI cos φ = I²R. Power is dissipated <b>only in the resistance</b>; L and C store and return energy but consume none on average.</li>
  <li><b>LCR at resonance:</b> X_C = X_L, φ = 0, cos φ = 1, and P = I²R is the largest possible for that source.</li>
</ol>
<p><b>Wattless current.</b> Resolve the current phasor into a component I cos φ along the voltage and a component I sin φ perpendicular to it. Only I cos φ contributes to power. The component I sin φ, at 90° to the voltage, does no work on average: it is the wattless component of current.</p>
<p><b>Why a low power factor is bad.</b> To deliver a power P at voltage V, the current needed is I = P/(V cos φ). A small cos φ means a large current, which increases the I²R loss in the transmission lines. Power companies therefore want cos φ close to 1; in an inductive load (such as motors) this is done by connecting a suitable <b>capacitor</b>, which cancels part of the lagging current component.</p>
"""),
("Transformer", """
<p>A <b>transformer</b> changes an alternating voltage to a higher or lower value. It works on the principle of <b>mutual induction</b>.</p>
<p><b>Construction.</b> Two coils, the <b>primary</b> (N_p turns, connected to the input) and the <b>secondary</b> (N_s turns, connected to the load), are wound on a common <b>laminated soft-iron core</b> — either on separate limbs or one on top of the other (Fig. 5).</p>
<p><b>Working.</b> An alternating voltage across the primary drives an alternating current, which sets up an alternating magnetic flux in the core. This flux also links the secondary, so an emf is induced in it. Assume an ideal transformer: the primary resistance is negligible, all the flux stays in the core (no leakage) and the secondary current is small. Then the same flux Φ links every turn of both coils, so</p>
<p class="eq">ε_s = −N_s dΦ/dt, &nbsp;&nbsp; ε_p = −N_p dΦ/dt</p>
<p>With negligible resistance, v_p = ε_p and v_s = ε_s, so</p>
<p class="eq">V_s/V_p = N_s/N_p</p>
<p>If the transformer is 100% efficient (no energy loss), input power equals output power, I_pV_p = I_sV_s, and</p>
<p class="eq">I_s/I_p = V_p/V_s = N_p/N_s</p>
<ul>
  <li><b>Step-up transformer</b> (N_s &gt; N_p): voltage increases and current decreases by the same factor.</li>
  <li><b>Step-down transformer</b> (N_s &lt; N_p): voltage decreases and current increases.</li>
</ul>
<p>A transformer does not create energy: whatever it gains in voltage it loses in current.</p>
<p><b>Energy losses in real transformers and how they are reduced:</b></p>
<ol>
  <li><b>Flux leakage</b> — some primary flux does not link the secondary. Reduced by winding the primary and secondary one over the other.</li>
  <li><b>Resistance of the windings (copper loss)</b> — heat I²R in the coils. Reduced by using thick copper wire, especially for the high-current, low-voltage winding.</li>
  <li><b>Eddy currents</b> — the alternating flux induces currents in the iron core, which heat it. Reduced by using a core of thin <b>laminations</b> insulated from each other.</li>
  <li><b>Hysteresis</b> — energy lost in magnetising and demagnetising the core every cycle. Reduced by using a core of a material with low hysteresis loss (soft iron).</li>
</ol>
<p><b>Long-distance transmission.</b> At a power station the generator voltage is <b>stepped up</b>, so the current in the long lines is small and the I²R loss is cut down. Near the consumers it is <b>stepped down</b> in stages at sub-stations and on utility poles until it reaches our homes at 220–240 V.</p>
"""),
],
"diagrams": [
("phasors", "Phasor diagrams for pure R, L and C. The phasors rotate anticlockwise with angular speed ω. For R, V and I point the same way; for L, I is a quarter turn behind V (lags by π/2); for C, I is a quarter turn ahead of V (leads by π/2).", """<svg viewBox="0 0 660 290" role="img" aria-labelledby="t-ph" xmlns="http://www.w3.org/2000/svg">
<title id="t-ph">Phasor diagrams for an AC source across a pure resistor, a pure inductor and a pure capacitor</title>
<defs><marker id="ak-ph" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="ab-ph" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="ar-ph" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker><marker id="ag-ph" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker><marker id="ao-ph" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#b45309"/></marker><marker id="ap-ph" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#7c3aed"/></marker><marker id="as-ph" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#475569"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="110" y="28" text-anchor="middle" font-weight="700" font-size="14">Resistor R</text>
<line x1="15" y1="160" x2="205" y2="160" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/>
<line x1="110" y1="252" x2="110" y2="52" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/>
<path d="M140 160 A30 30 0 0 0 136.0 145.0" fill="none" stroke="#475569" stroke-width="1.3"/>
<text x="146" y="154" fill="#475569" font-size="12">ωt</text>
<line x1="110.0" y1="160.0" x2="189.7" y2="114.0" stroke="#2563eb" stroke-width="3" marker-end="url(#ab-ph)"/>
<line x1="110.0" y1="160.0" x2="160.2" y2="131.0" stroke="#dc2626" stroke-width="3" marker-end="url(#ar-ph)"/>
<text x="188.8" y="98.4" fill="#2563eb" font-weight="700">vₘ</text>
<text x="142.0" y="119.0" fill="#dc2626" font-weight="700">iₘ</text>
<text x="110" y="278" text-anchor="middle" font-weight="700">V and I in phase</text>
<text x="330" y="28" text-anchor="middle" font-weight="700" font-size="14">Inductor L</text>
<line x1="235" y1="160" x2="425" y2="160" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/>
<line x1="330" y1="252" x2="330" y2="52" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/>
<path d="M360 160 A30 30 0 0 0 356.0 145.0" fill="none" stroke="#475569" stroke-width="1.3"/>
<text x="366" y="154" fill="#475569" font-size="12">ωt</text>
<line x1="330.0" y1="160.0" x2="409.7" y2="114.0" stroke="#2563eb" stroke-width="3" marker-end="url(#ab-ph)"/>
<line x1="330.0" y1="160.0" x2="361.0" y2="213.7" stroke="#dc2626" stroke-width="3" marker-end="url(#ar-ph)"/>
<text x="408.8" y="98.4" fill="#2563eb" font-weight="700">vₘ</text>
<text x="360.9" y="237.4" fill="#dc2626" font-weight="700" text-anchor="start">iₘ</text>
<path d="M342.1 153.0 L349.1 165.1 L337.0 172.1" fill="none" stroke="#1f2937" stroke-width="1.2"/>
<text x="330" y="278" text-anchor="middle" font-weight="700">I lags V by π/2</text>
<text x="550" y="28" text-anchor="middle" font-weight="700" font-size="14">Capacitor C</text>
<line x1="455" y1="160" x2="645" y2="160" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/>
<line x1="550" y1="252" x2="550" y2="52" stroke="#94a3b8" stroke-width="1.2" stroke-dasharray="5 4"/>
<path d="M580 160 A30 30 0 0 0 576.0 145.0" fill="none" stroke="#475569" stroke-width="1.3"/>
<text x="586" y="154" fill="#475569" font-size="12">ωt</text>
<line x1="550.0" y1="160.0" x2="629.7" y2="114.0" stroke="#2563eb" stroke-width="3" marker-end="url(#ab-ph)"/>
<line x1="550.0" y1="160.0" x2="519.0" y2="106.3" stroke="#dc2626" stroke-width="3" marker-end="url(#ar-ph)"/>
<text x="628.8" y="98.4" fill="#2563eb" font-weight="700">vₘ</text>
<text x="501.1" y="101.8" fill="#dc2626" font-weight="700" text-anchor="end">iₘ</text>
<path d="M562.1 153.0 L555.1 140.9 L543.0 147.9" fill="none" stroke="#1f2937" stroke-width="1.2"/>
<text x="550" y="278" text-anchor="middle" font-weight="700">I leads V by π/2</text>
</g></svg>"""),
("waves", "Voltage and current against ωt. In a pure inductor the current reaches its peak a quarter cycle after the voltage; in a pure capacitor it reaches its peak a quarter cycle before the voltage.", """<svg viewBox="0 0 640 470" role="img" aria-labelledby="t-wv" xmlns="http://www.w3.org/2000/svg">
<title id="t-wv">Graphs of voltage and current against ωt for a pure inductor and a pure capacitor</title>
<defs><marker id="ak-wv" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="ab-wv" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="ar-wv" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker><marker id="ag-wv" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker><marker id="ao-wv" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#b45309"/></marker><marker id="ap-wv" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#7c3aed"/></marker><marker id="as-wv" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#475569"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="20" y="22" font-weight="700" font-size="14">Pure inductor</text>
<line x1="400" y1="17" x2="428" y2="17" stroke="#2563eb" stroke-width="2.6"/><text x="434" y="22">v = vₘ sin ωt</text>
<line x1="400" y1="37" x2="428" y2="37" stroke="#dc2626" stroke-width="2.6" stroke-dasharray="7 4"/><text x="434" y="42">i</text>
<line x1="70.0" y1="110.0" x2="590.0" y2="110.0" stroke="#1f2937" stroke-width="1.4" marker-end="url(#ak-wv)"/>
<text x="594" y="114">ωt</text>
<line x1="80" y1="172" x2="80" y2="44" stroke="#1f2937" stroke-width="1.4"/>
<line x1="200.0" y1="50" x2="200.0" y2="168" stroke="#e2e8f0" stroke-width="1"/>
<text x="200.0" y="186" font-size="12" fill="#475569" text-anchor="middle">π/2</text>
<line x1="320.0" y1="50" x2="320.0" y2="168" stroke="#e2e8f0" stroke-width="1"/>
<text x="320.0" y="186" font-size="12" fill="#475569" text-anchor="middle">π</text>
<line x1="440.0" y1="50" x2="440.0" y2="168" stroke="#e2e8f0" stroke-width="1"/>
<text x="440.0" y="186" font-size="12" fill="#475569" text-anchor="middle">3π/2</text>
<line x1="560.0" y1="50" x2="560.0" y2="168" stroke="#e2e8f0" stroke-width="1"/>
<text x="560.0" y="186" font-size="12" fill="#475569" text-anchor="middle">2π</text>
<text x="80" y="186" text-anchor="middle" font-size="12" fill="#475569">0</text>
<polyline points="80.0,110.0 84.0,107.1 88.0,104.3 92.0,101.4 96.0,98.6 100.0,95.8 104.0,93.0 108.0,90.3 112.0,87.6 116.0,85.0 120.0,82.5 124.0,80.0 128.0,77.7 132.0,75.4 136.0,73.2 140.0,71.1 144.0,69.1 148.0,67.3 152.0,65.5 156.0,63.9 160.0,62.4 164.0,61.0 168.0,59.8 172.0,58.7 176.0,57.7 180.0,56.9 184.0,56.2 188.0,55.7 192.0,55.3 196.0,55.1 200.0,55.0 204.0,55.1 208.0,55.3 212.0,55.7 216.0,56.2 220.0,56.9 224.0,57.7 228.0,58.7 232.0,59.8 236.0,61.0 240.0,62.4 244.0,63.9 248.0,65.5 252.0,67.3 256.0,69.1 260.0,71.1 264.0,73.2 268.0,75.4 272.0,77.7 276.0,80.0 280.0,82.5 284.0,85.0 288.0,87.6 292.0,90.3 296.0,93.0 300.0,95.8 304.0,98.6 308.0,101.4 312.0,104.3 316.0,107.1 320.0,110.0 324.0,112.9 328.0,115.7 332.0,118.6 336.0,121.4 340.0,124.2 344.0,127.0 348.0,129.7 352.0,132.4 356.0,135.0 360.0,137.5 364.0,140.0 368.0,142.3 372.0,144.6 376.0,146.8 380.0,148.9 384.0,150.9 388.0,152.7 392.0,154.5 396.0,156.1 400.0,157.6 404.0,159.0 408.0,160.2 412.0,161.3 416.0,162.3 420.0,163.1 424.0,163.8 428.0,164.3 432.0,164.7 436.0,164.9 440.0,165.0 444.0,164.9 448.0,164.7 452.0,164.3 456.0,163.8 460.0,163.1 464.0,162.3 468.0,161.3 472.0,160.2 476.0,159.0 480.0,157.6 484.0,156.1 488.0,154.5 492.0,152.7 496.0,150.9 500.0,148.9 504.0,146.8 508.0,144.6 512.0,142.3 516.0,140.0 520.0,137.5 524.0,135.0 528.0,132.4 532.0,129.7 536.0,127.0 540.0,124.2 544.0,121.4 548.0,118.6 552.0,115.7 556.0,112.9 560.0,110.0" fill="none" stroke="#2563eb" stroke-width="2.6"/>
<polyline points="80.0,146.0 84.0,146.0 88.0,145.8 92.0,145.6 96.0,145.2 100.0,144.8 104.0,144.2 108.0,143.6 112.0,142.9 116.0,142.1 120.0,141.2 124.0,140.2 128.0,139.1 132.0,138.0 136.0,136.8 140.0,135.5 144.0,134.1 148.0,132.7 152.0,131.2 156.0,129.6 160.0,128.0 164.0,126.3 168.0,124.6 172.0,122.9 176.0,121.1 180.0,119.3 184.0,117.5 188.0,115.6 192.0,113.8 196.0,111.9 200.0,110.0 204.0,108.1 208.0,106.2 212.0,104.4 216.0,102.5 220.0,100.7 224.0,98.9 228.0,97.1 232.0,95.4 236.0,93.7 240.0,92.0 244.0,90.4 248.0,88.8 252.0,87.3 256.0,85.9 260.0,84.5 264.0,83.2 268.0,82.0 272.0,80.9 276.0,79.8 280.0,78.8 284.0,77.9 288.0,77.1 292.0,76.4 296.0,75.8 300.0,75.2 304.0,74.8 308.0,74.4 312.0,74.2 316.0,74.0 320.0,74.0 324.0,74.0 328.0,74.2 332.0,74.4 336.0,74.8 340.0,75.2 344.0,75.8 348.0,76.4 352.0,77.1 356.0,77.9 360.0,78.8 364.0,79.8 368.0,80.9 372.0,82.0 376.0,83.2 380.0,84.5 384.0,85.9 388.0,87.3 392.0,88.8 396.0,90.4 400.0,92.0 404.0,93.7 408.0,95.4 412.0,97.1 416.0,98.9 420.0,100.7 424.0,102.5 428.0,104.4 432.0,106.2 436.0,108.1 440.0,110.0 444.0,111.9 448.0,113.8 452.0,115.6 456.0,117.5 460.0,119.3 464.0,121.1 468.0,122.9 472.0,124.6 476.0,126.3 480.0,128.0 484.0,129.6 488.0,131.2 492.0,132.7 496.0,134.1 500.0,135.5 504.0,136.8 508.0,138.0 512.0,139.1 516.0,140.2 520.0,141.2 524.0,142.1 528.0,142.9 532.0,143.6 536.0,144.2 540.0,144.8 544.0,145.2 548.0,145.6 552.0,145.8 556.0,146.0 560.0,146.0" fill="none" stroke="#dc2626" stroke-width="2.6" stroke-dasharray="7 4"/>
<text x="280.0" y="222" text-anchor="middle" font-size="12.5" fill="#475569">i = iₘ sin(ωt − π/2): current peaks a quarter cycle after voltage (lags)</text>
<text x="20" y="257" font-weight="700" font-size="14">Pure capacitor</text>
<line x1="400" y1="252" x2="428" y2="252" stroke="#2563eb" stroke-width="2.6"/><text x="434" y="257">v = vₘ sin ωt</text>
<line x1="400" y1="272" x2="428" y2="272" stroke="#dc2626" stroke-width="2.6" stroke-dasharray="7 4"/><text x="434" y="277">i</text>
<line x1="70.0" y1="345.0" x2="590.0" y2="345.0" stroke="#1f2937" stroke-width="1.4" marker-end="url(#ak-wv)"/>
<text x="594" y="349">ωt</text>
<line x1="80" y1="407" x2="80" y2="279" stroke="#1f2937" stroke-width="1.4"/>
<line x1="200.0" y1="285" x2="200.0" y2="403" stroke="#e2e8f0" stroke-width="1"/>
<text x="200.0" y="421" font-size="12" fill="#475569" text-anchor="middle">π/2</text>
<line x1="320.0" y1="285" x2="320.0" y2="403" stroke="#e2e8f0" stroke-width="1"/>
<text x="320.0" y="421" font-size="12" fill="#475569" text-anchor="middle">π</text>
<line x1="440.0" y1="285" x2="440.0" y2="403" stroke="#e2e8f0" stroke-width="1"/>
<text x="440.0" y="421" font-size="12" fill="#475569" text-anchor="middle">3π/2</text>
<line x1="560.0" y1="285" x2="560.0" y2="403" stroke="#e2e8f0" stroke-width="1"/>
<text x="560.0" y="421" font-size="12" fill="#475569" text-anchor="middle">2π</text>
<text x="80" y="421" text-anchor="middle" font-size="12" fill="#475569">0</text>
<polyline points="80.0,345.0 84.0,342.1 88.0,339.3 92.0,336.4 96.0,333.6 100.0,330.8 104.0,328.0 108.0,325.3 112.0,322.6 116.0,320.0 120.0,317.5 124.0,315.0 128.0,312.7 132.0,310.4 136.0,308.2 140.0,306.1 144.0,304.1 148.0,302.3 152.0,300.5 156.0,298.9 160.0,297.4 164.0,296.0 168.0,294.8 172.0,293.7 176.0,292.7 180.0,291.9 184.0,291.2 188.0,290.7 192.0,290.3 196.0,290.1 200.0,290.0 204.0,290.1 208.0,290.3 212.0,290.7 216.0,291.2 220.0,291.9 224.0,292.7 228.0,293.7 232.0,294.8 236.0,296.0 240.0,297.4 244.0,298.9 248.0,300.5 252.0,302.3 256.0,304.1 260.0,306.1 264.0,308.2 268.0,310.4 272.0,312.7 276.0,315.0 280.0,317.5 284.0,320.0 288.0,322.6 292.0,325.3 296.0,328.0 300.0,330.8 304.0,333.6 308.0,336.4 312.0,339.3 316.0,342.1 320.0,345.0 324.0,347.9 328.0,350.7 332.0,353.6 336.0,356.4 340.0,359.2 344.0,362.0 348.0,364.7 352.0,367.4 356.0,370.0 360.0,372.5 364.0,375.0 368.0,377.3 372.0,379.6 376.0,381.8 380.0,383.9 384.0,385.9 388.0,387.7 392.0,389.5 396.0,391.1 400.0,392.6 404.0,394.0 408.0,395.2 412.0,396.3 416.0,397.3 420.0,398.1 424.0,398.8 428.0,399.3 432.0,399.7 436.0,399.9 440.0,400.0 444.0,399.9 448.0,399.7 452.0,399.3 456.0,398.8 460.0,398.1 464.0,397.3 468.0,396.3 472.0,395.2 476.0,394.0 480.0,392.6 484.0,391.1 488.0,389.5 492.0,387.7 496.0,385.9 500.0,383.9 504.0,381.8 508.0,379.6 512.0,377.3 516.0,375.0 520.0,372.5 524.0,370.0 528.0,367.4 532.0,364.7 536.0,362.0 540.0,359.2 544.0,356.4 548.0,353.6 552.0,350.7 556.0,347.9 560.0,345.0" fill="none" stroke="#2563eb" stroke-width="2.6"/>
<polyline points="80.0,309.0 84.0,309.0 88.0,309.2 92.0,309.4 96.0,309.8 100.0,310.2 104.0,310.8 108.0,311.4 112.0,312.1 116.0,312.9 120.0,313.8 124.0,314.8 128.0,315.9 132.0,317.0 136.0,318.2 140.0,319.5 144.0,320.9 148.0,322.3 152.0,323.8 156.0,325.4 160.0,327.0 164.0,328.7 168.0,330.4 172.0,332.1 176.0,333.9 180.0,335.7 184.0,337.5 188.0,339.4 192.0,341.2 196.0,343.1 200.0,345.0 204.0,346.9 208.0,348.8 212.0,350.6 216.0,352.5 220.0,354.3 224.0,356.1 228.0,357.9 232.0,359.6 236.0,361.3 240.0,363.0 244.0,364.6 248.0,366.2 252.0,367.7 256.0,369.1 260.0,370.5 264.0,371.8 268.0,373.0 272.0,374.1 276.0,375.2 280.0,376.2 284.0,377.1 288.0,377.9 292.0,378.6 296.0,379.2 300.0,379.8 304.0,380.2 308.0,380.6 312.0,380.8 316.0,381.0 320.0,381.0 324.0,381.0 328.0,380.8 332.0,380.6 336.0,380.2 340.0,379.8 344.0,379.2 348.0,378.6 352.0,377.9 356.0,377.1 360.0,376.2 364.0,375.2 368.0,374.1 372.0,373.0 376.0,371.8 380.0,370.5 384.0,369.1 388.0,367.7 392.0,366.2 396.0,364.6 400.0,363.0 404.0,361.3 408.0,359.6 412.0,357.9 416.0,356.1 420.0,354.3 424.0,352.5 428.0,350.6 432.0,348.8 436.0,346.9 440.0,345.0 444.0,343.1 448.0,341.2 452.0,339.4 456.0,337.5 460.0,335.7 464.0,333.9 468.0,332.1 472.0,330.4 476.0,328.7 480.0,327.0 484.0,325.4 488.0,323.8 492.0,322.3 496.0,320.9 500.0,319.5 504.0,318.2 508.0,317.0 512.0,315.9 516.0,314.8 520.0,313.8 524.0,312.9 528.0,312.1 532.0,311.4 536.0,310.8 540.0,310.2 544.0,309.8 548.0,309.4 552.0,309.2 556.0,309.0 560.0,309.0" fill="none" stroke="#dc2626" stroke-width="2.6" stroke-dasharray="7 4"/>
<text x="280.0" y="457" text-anchor="middle" font-size="12.5" fill="#475569">i = iₘ sin(ωt + π/2): current peaks a quarter cycle before voltage (leads)</text>
</g></svg>"""),
("lcr", "(a) Series LCR circuit. (b) Its phasor diagram with peak voltages V_R = iₘR (in phase with i), V_L = iₘX_L (leads by π/2) and V_C = iₘX_C (lags by π/2). The source voltage vₘ is the phasor sum, giving Z = √[R² + (X_C − X_L)²] and tan φ = (X_C − X_L)/R.", """<svg viewBox="0 0 680 340" role="img" aria-labelledby="t-lcr" xmlns="http://www.w3.org/2000/svg">
<title id="t-lcr">Series LCR circuit connected to an AC source and its phasor diagram for the case V_C greater than V_L</title>
<defs><marker id="ak-lcr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="ab-lcr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="ar-lcr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker><marker id="ag-lcr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker><marker id="ao-lcr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#b45309"/></marker><marker id="ap-lcr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#7c3aed"/></marker><marker id="as-lcr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#475569"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="165" y="28" text-anchor="middle" font-weight="700" font-size="14">(a) Circuit</text>
<polyline points="30,250 30,80 60,80" fill="none" stroke="#1f2937" stroke-width="2"/>
<polyline points="60,80 66,71 72,89 78,71 84,89 90,71 96,89 102,71 108,89 114,71 120,80" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="90" y="62" text-anchor="middle" font-weight="700">R</text>
<line x1="120" y1="80" x2="140" y2="80" stroke="#1f2937" stroke-width="2"/>
<path d="M140 80 a7.5 7.5 0 0 1 15 0 a7.5 7.5 0 0 1 15 0 a7.5 7.5 0 0 1 15 0 a7.5 7.5 0 0 1 15 0" fill="none" stroke="#b45309" stroke-width="2.2"/>
<text x="170" y="62" text-anchor="middle" font-weight="700">L</text>
<line x1="200" y1="80" x2="236" y2="80" stroke="#1f2937" stroke-width="2"/>
<line x1="236" y1="64" x2="236" y2="96" stroke="#1f2937" stroke-width="3"/><line x1="246" y1="64" x2="246" y2="96" stroke="#1f2937" stroke-width="3"/>
<text x="241" y="56" text-anchor="middle" font-weight="700">C</text>
<polyline points="246,80 300,80 300,250 187,250" fill="none" stroke="#1f2937" stroke-width="2"/>
<line x1="30" y1="250" x2="143" y2="250" stroke="#1f2937" stroke-width="2"/>
<circle cx="165" cy="250" r="22" fill="#fff" stroke="#1f2937" stroke-width="2"/>
<path d="M151 250 q7 -12 14 0 t14 0" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="165" y="292" text-anchor="middle">v = vₘ sin ωt</text>
<line x1="70.0" y1="106.0" x2="110.0" y2="106.0" stroke="#dc2626" stroke-width="2" marker-end="url(#ar-lcr)"/>
<text x="118" y="111" fill="#dc2626" font-weight="700">i</text>
<text x="165" y="170" text-anchor="middle" fill="#475569" font-size="12">same current i in R, L and C</text>
<text x="525" y="28" text-anchor="middle" font-weight="700" font-size="14">(b) Phasor diagram (V_C &gt; V_L)</text>
<line x1="390" y1="150" x2="610" y2="150" stroke="#94a3b8" stroke-width="1" stroke-dasharray="5 4"/>
<line x1="400.0" y1="150.0" x2="550.0" y2="150.0" stroke="#15803d" stroke-width="3" marker-end="url(#ag-lcr)"/>
<line x1="400.0" y1="150.0" x2="600.0" y2="150.0" stroke="#dc2626" stroke-width="1.8" marker-end="url(#ar-lcr)"/>
<text x="606" y="154" fill="#dc2626" font-weight="700">iₘ</text>
<text x="475.0" y="142" fill="#15803d" font-weight="700" text-anchor="middle">V_R</text>
<line x1="400.0" y1="150.0" x2="400.0" y2="90.0" stroke="#b45309" stroke-width="3" marker-end="url(#ao-lcr)"/>
<text x="392" y="124.0" fill="#b45309" font-weight="700" text-anchor="end">V_L</text>
<line x1="400.0" y1="150.0" x2="400.0" y2="275.0" stroke="#7c3aed" stroke-width="3" marker-end="url(#ap-lcr)"/>
<text x="392" y="255" fill="#7c3aed" font-weight="700" text-anchor="end">V_C</text>
<line x1="550" y1="150" x2="550" y2="215" stroke="#475569" stroke-width="1.6" stroke-dasharray="6 4"/>
<text x="558" y="187.5" fill="#475569" font-weight="700">V_C − V_L</text>
<line x1="400.0" y1="150.0" x2="550.0" y2="215.0" stroke="#2563eb" stroke-width="3" marker-end="url(#ab-lcr)"/>
<text x="558" y="233" fill="#2563eb" font-weight="700">vₘ</text>
<path d="M444 150 A44 44 0 0 1 440.4 167.5" fill="none" stroke="#1f2937" stroke-width="1.3"/>
<text x="452" y="172" font-weight="700">φ</text>
<text x="510" y="306" text-anchor="middle" font-size="12.5" fill="#475569">vₘ² = V_R² + (V_C − V_L)²</text>
<text x="510" y="324" text-anchor="middle" font-size="12.5" fill="#475569">current leads the source voltage by φ</text>
</g></svg>"""),
("resonance", "Current amplitude against angular frequency for a series LCR circuit. The current is largest at ω₀ = 1/√(LC), where X_L = X_C and Z = R; a smaller resistance gives a taller, sharper peak.", """<svg viewBox="0 0 600 330" role="img" aria-labelledby="t-rs" xmlns="http://www.w3.org/2000/svg">
<title id="t-rs">Current amplitude against angular frequency in a series LCR circuit for two values of resistance, peaking at the resonant frequency</title>
<defs><marker id="ak-rs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="ab-rs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="ar-rs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker><marker id="ag-rs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker><marker id="ao-rs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#b45309"/></marker><marker id="ap-rs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#7c3aed"/></marker><marker id="as-rs" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#475569"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<line x1="80.0" y1="270.0" x2="550.0" y2="270.0" stroke="#1f2937" stroke-width="1.4" marker-end="url(#ak-rs)"/>
<line x1="80.0" y1="270.0" x2="80.0" y2="25.0" stroke="#1f2937" stroke-width="1.4" marker-end="url(#ak-rs)"/>
<text x="554" y="274" font-weight="700">ω</text>
<text x="70" y="20" font-weight="700">iₘ</text>
<text x="74" y="286" text-anchor="end" fill="#475569" font-size="12">O</text>
<polyline points="116.7,257.3 118.7,256.5 120.7,255.8 122.7,255.0 124.7,254.2 126.8,253.4 128.8,252.6 130.8,251.7 132.8,250.9 134.8,250.0 136.8,249.2 138.8,248.3 140.9,247.3 142.9,246.4 144.9,245.4 146.9,244.5 148.9,243.5 150.9,242.4 153.0,241.4 155.0,240.3 157.0,239.2 159.0,238.1 161.0,236.9 163.1,235.7 165.1,234.4 167.1,233.1 169.1,231.8 171.1,230.4 173.1,229.0 175.1,227.5 177.2,226.0 179.2,224.4 181.2,222.8 183.2,221.1 185.2,219.3 187.2,217.5 189.3,215.6 191.3,213.6 193.3,211.5 195.3,209.3 197.3,207.0 199.4,204.6 201.4,202.1 203.4,199.5 205.4,196.7 207.4,193.8 209.4,190.8 211.4,187.5 213.5,184.2 215.5,180.6 217.5,176.8 219.5,172.9 221.5,168.7 223.5,164.3 225.6,159.6 227.6,154.8 229.6,149.6 231.6,144.2 233.6,138.6 235.7,132.7 237.7,126.6 239.7,120.4 241.7,114.0 243.7,107.5 245.7,101.1 247.7,94.8 249.8,88.8 251.8,83.1 253.8,78.1 255.8,73.8 257.8,70.4 259.8,67.9 261.9,66.6 263.9,66.3 265.9,67.2 267.9,69.0 269.9,71.7 271.9,75.2 274.0,79.3 276.0,83.9 278.0,88.8 280.0,93.9 282.0,99.1 284.0,104.3 286.1,109.5 288.1,114.5 290.1,119.4 292.1,124.2 294.1,128.8 296.1,133.2 298.2,137.4 300.2,141.4 302.2,145.2 304.2,148.8 306.2,152.3 308.2,155.6 310.3,158.7 312.3,161.7 314.3,164.5 316.3,167.2 318.3,169.8 320.3,172.2 322.4,174.5 324.4,176.8 326.4,178.9 328.4,180.9 330.4,182.9 332.4,184.7 334.5,186.5 336.5,188.2 338.5,189.8 340.5,191.4 342.5,192.9 344.5,194.3 346.6,195.7 348.6,197.1 350.6,198.4 352.6,199.6 354.6,200.8 356.6,201.9 358.7,203.1 360.7,204.1 362.7,205.2 364.7,206.2 366.7,207.1 368.7,208.1 370.8,209.0 372.8,209.9 374.8,210.7 376.8,211.5 378.8,212.3 380.8,213.1 382.9,213.9 384.9,214.6 386.9,215.3 388.9,216.0 390.9,216.7 392.9,217.3 395.0,218.0 397.0,218.6 399.0,219.2 401.0,219.8 403.0,220.4 405.0,220.9 407.1,221.5 409.1,222.0 411.1,222.5 413.1,223.1 415.1,223.5 417.1,224.0 419.2,224.5 421.2,225.0 423.2,225.4 425.2,225.9 427.2,226.3 429.2,226.7 431.3,227.1 433.3,227.6 435.3,228.0 437.3,228.3 439.3,228.7 441.3,229.1 443.4,229.5 445.4,229.8 447.4,230.2 449.4,230.5 451.4,230.9 453.4,231.2 455.5,231.5 457.5,231.8 459.5,232.2 461.5,232.5 463.5,232.8 465.6,233.1 467.6,233.4 469.6,233.7 471.6,233.9 473.6,234.2 475.6,234.5 477.7,234.8 479.7,235.0 481.7,235.3 483.7,235.5 485.7,235.8 487.7,236.0 489.8,236.3 491.8,236.5 493.8,236.8 495.8,237.0 497.8,237.2 499.8,237.4 501.8,237.7 503.9,237.9 505.9,238.1 507.9,238.3 509.9,238.5 511.9,238.7 514.0,238.9 516.0,239.1 518.0,239.3 520.0,239.5" fill="none" stroke="#2563eb" stroke-width="2.6"/>
<polyline points="116.7,257.4 118.7,256.7 120.7,256.0 122.7,255.2 124.7,254.5 126.8,253.7 128.8,252.9 130.8,252.2 132.8,251.4 134.8,250.6 136.8,249.8 138.8,249.0 140.9,248.2 142.9,247.3 144.9,246.5 146.9,245.6 148.9,244.7 150.9,243.9 153.0,243.0 155.0,242.1 157.0,241.1 159.0,240.2 161.0,239.3 163.1,238.3 165.1,237.3 167.1,236.3 169.1,235.3 171.1,234.3 173.1,233.3 175.1,232.3 177.2,231.2 179.2,230.1 181.2,229.0 183.2,227.9 185.2,226.8 187.2,225.7 189.3,224.6 191.3,223.4 193.3,222.3 195.3,221.1 197.3,220.0 199.4,218.8 201.4,217.6 203.4,216.4 205.4,215.2 207.4,214.1 209.4,212.9 211.4,211.7 213.5,210.6 215.5,209.4 217.5,208.3 219.5,207.2 221.5,206.1 223.5,205.0 225.6,204.0 227.6,203.0 229.6,202.0 231.6,201.1 233.6,200.2 235.7,199.3 237.7,198.6 239.7,197.8 241.7,197.1 243.7,196.5 245.7,195.9 247.7,195.4 249.8,195.0 251.8,194.6 253.8,194.3 255.8,194.0 257.8,193.8 259.8,193.7 261.9,193.6 263.9,193.6 265.9,193.7 267.9,193.8 269.9,193.9 271.9,194.1 274.0,194.4 276.0,194.7 278.0,195.0 280.0,195.4 282.0,195.8 284.0,196.2 286.1,196.7 288.1,197.2 290.1,197.7 292.1,198.3 294.1,198.8 296.1,199.4 298.2,200.0 300.2,200.6 302.2,201.2 304.2,201.9 306.2,202.5 308.2,203.1 310.3,203.8 312.3,204.4 314.3,205.1 316.3,205.7 318.3,206.3 320.3,207.0 322.4,207.6 324.4,208.3 326.4,208.9 328.4,209.5 330.4,210.1 332.4,210.7 334.5,211.3 336.5,211.9 338.5,212.5 340.5,213.1 342.5,213.7 344.5,214.3 346.6,214.8 348.6,215.4 350.6,215.9 352.6,216.5 354.6,217.0 356.6,217.5 358.7,218.0 360.7,218.5 362.7,219.0 364.7,219.5 366.7,220.0 368.7,220.5 370.8,221.0 372.8,221.4 374.8,221.9 376.8,222.3 378.8,222.8 380.8,223.2 382.9,223.6 384.9,224.0 386.9,224.4 388.9,224.8 390.9,225.2 392.9,225.6 395.0,226.0 397.0,226.4 399.0,226.8 401.0,227.1 403.0,227.5 405.0,227.8 407.1,228.2 409.1,228.5 411.1,228.9 413.1,229.2 415.1,229.5 417.1,229.9 419.2,230.2 421.2,230.5 423.2,230.8 425.2,231.1 427.2,231.4 429.2,231.7 431.3,232.0 433.3,232.3 435.3,232.5 437.3,232.8 439.3,233.1 441.3,233.4 443.4,233.6 445.4,233.9 447.4,234.1 449.4,234.4 451.4,234.6 453.4,234.9 455.5,235.1 457.5,235.4 459.5,235.6 461.5,235.8 463.5,236.1 465.6,236.3 467.6,236.5 469.6,236.7 471.6,237.0 473.6,237.2 475.6,237.4 477.7,237.6 479.7,237.8 481.7,238.0 483.7,238.2 485.7,238.4 487.7,238.6 489.8,238.8 491.8,239.0 493.8,239.2 495.8,239.4 497.8,239.5 499.8,239.7 501.8,239.9 503.9,240.1 505.9,240.3 507.9,240.4 509.9,240.6 511.9,240.8 514.0,240.9 516.0,241.1 518.0,241.3 520.0,241.4" fill="none" stroke="#dc2626" stroke-width="2.6" stroke-dasharray="7 4"/>
<text x="279.33333333333337" y="76.2962962962963" fill="#2563eb" font-weight="700">smaller R (taller, sharper)</text>
<line x1="322.3" y1="240" x2="318.3" y2="209.3" stroke="#dc2626" stroke-width="1.2"/>
<text x="308.3" y="254" fill="#dc2626" font-weight="700">larger R (flatter)</text>
<line x1="263.33333333333337" y1="270" x2="263.33333333333337" y2="66.2962962962963" stroke="#475569" stroke-width="1.2" stroke-dasharray="5 4"/>
<text x="263.33333333333337" y="288" text-anchor="middle" font-weight="700">ω₀ = 1/√(LC)</text>
<line x1="80" y1="66.2962962962963" x2="263.33333333333337" y2="66.2962962962963" stroke="#475569" stroke-width="1" stroke-dasharray="3 4"/>
<text x="86" y="60.296296296296305" fill="#475569" font-size="12">iₘ = vₘ/R at resonance</text>
</g></svg>"""),
("transformer", "A step-up transformer: primary and secondary coils on a laminated soft-iron core. The same alternating flux links both coils, so V_s/V_p = N_s/N_p.", """<svg viewBox="0 0 640 330" role="img" aria-labelledby="t-tr" xmlns="http://www.w3.org/2000/svg">
<title id="t-tr">Step-up transformer: primary and secondary coils wound on the two limbs of a laminated soft-iron core</title>
<defs><marker id="ak-tr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="ab-tr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="ar-tr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker><marker id="ag-tr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker><marker id="ao-tr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#b45309"/></marker><marker id="ap-tr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#7c3aed"/></marker><marker id="as-tr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#475569"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<path d="M200 70 H440 V270 H200 Z M250 120 V220 H390 V120 Z" fill="#cbd5e1" fill-rule="evenodd" stroke="#475569" stroke-width="2"/>
<line x1="212" y1="72" x2="212" y2="118" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="212" y1="222" x2="212" y2="268" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="224" y1="72" x2="224" y2="118" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="224" y1="222" x2="224" y2="268" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="236" y1="72" x2="236" y2="118" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="236" y1="222" x2="236" y2="268" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="248" y1="72" x2="248" y2="118" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="248" y1="222" x2="248" y2="268" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="260" y1="72" x2="260" y2="118" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="260" y1="222" x2="260" y2="268" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="272" y1="72" x2="272" y2="118" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="272" y1="222" x2="272" y2="268" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="284" y1="72" x2="284" y2="118" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="284" y1="222" x2="284" y2="268" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="296" y1="72" x2="296" y2="118" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="296" y1="222" x2="296" y2="268" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="308" y1="72" x2="308" y2="118" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="308" y1="222" x2="308" y2="268" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="320" y1="72" x2="320" y2="118" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="320" y1="222" x2="320" y2="268" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="332" y1="72" x2="332" y2="118" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="332" y1="222" x2="332" y2="268" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="344" y1="72" x2="344" y2="118" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="344" y1="222" x2="344" y2="268" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="356" y1="72" x2="356" y2="118" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="356" y1="222" x2="356" y2="268" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="368" y1="72" x2="368" y2="118" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="368" y1="222" x2="368" y2="268" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="380" y1="72" x2="380" y2="118" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="380" y1="222" x2="380" y2="268" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="392" y1="72" x2="392" y2="118" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="392" y1="222" x2="392" y2="268" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="404" y1="72" x2="404" y2="118" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="404" y1="222" x2="404" y2="268" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="416" y1="72" x2="416" y2="118" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="416" y1="222" x2="416" y2="268" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="428" y1="72" x2="428" y2="118" stroke="#94a3b8" stroke-width="0.8"/>
<line x1="428" y1="222" x2="428" y2="268" stroke="#94a3b8" stroke-width="0.8"/>
<rect x="225" y="95" width="190" height="150" rx="6" fill="none" stroke="#2563eb" stroke-width="1.6" stroke-dasharray="6 4"/>
<line x1="300.0" y1="95.0" x2="340.0" y2="95.0" stroke="#2563eb" stroke-width="1.8" marker-end="url(#ab-tr)"/>
<line x1="340.0" y1="245.0" x2="300.0" y2="245.0" stroke="#2563eb" stroke-width="1.8" marker-end="url(#ab-tr)"/>
<path d="M194 146 L256 136" stroke="#b45309" stroke-width="4" stroke-linecap="round"/>
<path d="M194 166 L256 156" stroke="#b45309" stroke-width="4" stroke-linecap="round"/>
<path d="M194 186 L256 176" stroke="#b45309" stroke-width="4" stroke-linecap="round"/>
<path d="M194 206 L256 196" stroke="#b45309" stroke-width="4" stroke-linecap="round"/>
<path d="M384 137 L446 129" stroke="#7c3aed" stroke-width="3.4" stroke-linecap="round"/>
<path d="M384 148 L446 140" stroke="#7c3aed" stroke-width="3.4" stroke-linecap="round"/>
<path d="M384 159 L446 151" stroke="#7c3aed" stroke-width="3.4" stroke-linecap="round"/>
<path d="M384 170 L446 162" stroke="#7c3aed" stroke-width="3.4" stroke-linecap="round"/>
<path d="M384 181 L446 173" stroke="#7c3aed" stroke-width="3.4" stroke-linecap="round"/>
<path d="M384 192 L446 184" stroke="#7c3aed" stroke-width="3.4" stroke-linecap="round"/>
<path d="M384 203 L446 195" stroke="#7c3aed" stroke-width="3.4" stroke-linecap="round"/>
<path d="M384 214 L446 206" stroke="#7c3aed" stroke-width="3.4" stroke-linecap="round"/>
<polyline points="194,146 120,146 120,152" fill="none" stroke="#b45309" stroke-width="2"/>
<polyline points="194,206 120,206 120,198" fill="none" stroke="#b45309" stroke-width="2"/>
<circle cx="120" cy="175" r="22" fill="#fff" stroke="#1f2937" stroke-width="2"/>
<path d="M106 175 q7 -12 14 0 t14 0" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="88" y="170" text-anchor="end" font-weight="700">AC input</text><text x="88" y="186" text-anchor="end">V_p, I_p</text>
<polyline points="446,135 530,135 530,148" fill="none" stroke="#7c3aed" stroke-width="2"/>
<polyline points="446,208 530,208 530,196" fill="none" stroke="#7c3aed" stroke-width="2"/>
<polyline points="530,148 522,154 538,160 522,166 538,172 522,178 538,184 522,190 530,196" fill="none" stroke="#1f2937" stroke-width="2"/>
<text x="550" y="170" font-weight="700">load</text><text x="550" y="186">V_s, I_s</text>
<line x1="214" y1="150" x2="160" y2="110" stroke="#475569" stroke-width="1.2"/>
<text x="160" y="90" text-anchor="middle" font-weight="700" fill="#b45309">primary coil</text><text x="160" y="104" text-anchor="middle" fill="#b45309">N_p turns</text>
<line x1="444" y1="134" x2="520" y2="100" stroke="#475569" stroke-width="1.2"/>
<text x="560" y="74" text-anchor="middle" font-weight="700" fill="#7c3aed">secondary coil</text><text x="560" y="90" text-anchor="middle" fill="#7c3aed">N_s turns (N_s &gt; N_p)</text>
<text x="320" y="56" text-anchor="middle" font-weight="700">laminated soft-iron core</text>
<line x1="320" y1="60" x2="320" y2="76" stroke="#475569" stroke-width="1.2"/>
<text x="320" y="175" text-anchor="middle" font-weight="700" fill="#2563eb">common</text><text x="320" y="191" text-anchor="middle" font-weight="700" fill="#2563eb">flux Φ</text>
<text x="320" y="300" text-anchor="middle" fill="#475569" font-size="12.5">V_s/V_p = N_s/N_p = I_p/I_s (ideal transformer)</text>
</g></svg>"""),
],
"formulas": [
("Alternating voltage and current", "v = vₘ sin ωt; ω = 2πν", "Indian mains: ν = 50 Hz ⇒ ω ≈ 314 rad/s"),
("rms values", "I = iₘ/√2 = 0.707 iₘ; V = vₘ/√2", "V = 220 V ⇒ vₘ ≈ 311 V"),
("Average power in R", "P = I²R = V²/R = VI (rms)", "60 W, 220 V bulb ⇒ R ≈ 807 Ω, I ≈ 0.27 A"),
("Inductive reactance", "X_L = ωL = 2πνL; current lags by π/2", "L = 40 mH, 50 Hz ⇒ X_L ≈ 12.6 Ω"),
("Capacitive reactance", "X_C = 1/ωC = 1/(2πνC); current leads by π/2", "C = 20 μF, 50 Hz ⇒ X_C ≈ 159 Ω"),
("Impedance (series LCR)", "Z = √[R² + (X_C − X_L)²]; iₘ = vₘ/Z, I = V/Z", "R = 300 Ω, X_C = 318 Ω, no L ⇒ Z ≈ 437 Ω"),
("Phase angle", "tan φ = (X_C − X_L)/R", "X_C > X_L: current leads; X_L > X_C: current lags"),
("Resonant frequency", "ω₀ = 1/√(LC); ν₀ = 1/(2π√(LC)); Z = R", "L = 0.40 H, C = 25 μF ⇒ ω₀ ≈ 316 rad/s, ν₀ ≈ 50.3 Hz"),
("Average power (general)", "P = VI cos φ = I²R", "200 V, 4.60 A, cos φ = 0.691 ⇒ P ≈ 636 W"),
("Power factor", "cos φ = R/Z", "pure R: 1; pure L or C: 0 (wattless); resonance: 1"),
("Wattless current", "component I sin φ (90° to V)", "carries no average power"),
("Transformer (ideal)", "V_s/V_p = N_s/N_p = I_p/I_s", "2200 V → 220 V with N_p = 3000 ⇒ N_s = 300"),
],
"worked": [
("A bulb is rated 60 W, 220 V for use on 50 Hz mains. Find (a) its resistance, (b) the peak voltage of the supply and (c) the rms and peak current through it. (2 marks)", """
<ol>
<li>(a) R = V²/P = (220)²/60 = <b>807 Ω</b> (806.7 Ω).</li>
<li>(b) vₘ = √2 × V = 1.414 × 220 = <b>311 V</b>.</li>
<li>(c) I = P/V = 60/220 = <b>0.273 A</b>; iₘ = √2 × 0.273 = <b>0.386 A</b>.</li>
</ol>
<p class="ans">R ≈ 807 Ω, vₘ ≈ 311 V, I ≈ 0.27 A (rms), iₘ ≈ 0.39 A. The rating “220 V” is an rms value.</p>
"""),
("A pure inductor of 40 mH is connected to a 220 V, 50 Hz supply. Find (a) the inductive reactance, (b) the rms and peak current. (c) What happens to the current if the frequency is doubled? (d) What is the average power drawn? (3 marks)", """
<ol>
<li>(a) X_L = 2πνL = 2 × 3.1416 × 50 × 0.040 = <b>12.6 Ω</b>.</li>
<li>(b) I = V/X_L = 220/12.57 = <b>17.5 A</b>; iₘ = √2 × 17.5 = <b>24.8 A</b>.</li>
<li>(c) X_L ∝ ν, so X_L doubles to 25.1 Ω and the current <b>halves</b> to about 8.75 A.</li>
<li>(d) The current lags the voltage by π/2, so cos φ = 0 and the average power is <b>zero</b>.</li>
</ol>
<p class="ans">X_L ≈ 12.6 Ω; I ≈ 17.5 A, iₘ ≈ 24.8 A; doubling ν halves I; P = 0.</p>
"""),
("A 20 μF capacitor is connected to a 220 V, 50 Hz supply. Find the capacitive reactance and the rms current. A bulb is now placed in series with the capacitor. Will it glow on a DC supply? On AC? What happens on AC if C is reduced? (3 marks)", """
<ol>
<li>X_C = 1/(2πνC) = 1/(2 × 3.1416 × 50 × 20 × 10⁻⁶) = <b>159 Ω</b>.</li>
<li>I = V/X_C = 220/159.2 = <b>1.38 A</b>.</li>
<li><b>DC:</b> the capacitor charges in a moment and then no current flows (X_C → ∞ for ν = 0), so the bulb <b>does not glow</b>.</li>
<li><b>AC:</b> the capacitor charges and discharges every cycle, so current flows and the bulb <b>glows</b>.</li>
<li>Reducing C increases X_C = 1/ωC, so the current falls and the bulb glows <b>dimmer</b>.</li>
</ol>
"""),
("A 300 Ω resistor and a 10 μF capacitor are connected in series to a 220 V, 50 Hz source. Find (a) the current, (b) the rms voltages across R and C, (c) the phase angle. Explain why the two voltages do not add up to 220 V. (3 marks)", """
<ol>
<li>X_C = 1/(2π × 50 × 10 × 10⁻⁶) = 318.3 Ω; Z = √(300² + 318.3²) = <b>437 Ω</b>.</li>
<li>(a) I = V/Z = 220/437.4 = <b>0.503 A</b>.</li>
<li>(b) V_R = IR = 0.503 × 300 = <b>151 V</b>; V_C = IX_C = 0.503 × 318.3 = <b>160 V</b>.</li>
<li>(c) tan φ = X_C/R = 318.3/300 = 1.061 ⇒ φ ≈ <b>46.7°</b>; the current leads the voltage.</li>
<li>V_R + V_C = 311 V &gt; 220 V. The two voltages are 90° out of phase, so they add as phasors: √(151² + 160²) = 220 V, which equals the source voltage.</li>
</ol>
<p class="ans">I ≈ 0.50 A, V_R ≈ 151 V, V_C ≈ 160 V, φ ≈ 46.7° (current leading). Only the phasor sum equals 220 V.</p>
"""),
("(a) Draw the phasor diagram for a series LCR circuit connected to an AC source v = vₘ sin ωt and use it to derive expressions for the impedance and the phase angle. (b) Obtain the condition for resonance. (c) A series LCR circuit with L = 0.40 H, C = 25 μF and R = 50 Ω is connected to a 200 V variable-frequency source. Find the resonant angular frequency and frequency, the rms current at resonance, the rms voltage across L at resonance, and the average power then. (5 marks)", """
<p>(a) The same current i = iₘ sin(ωt + φ) flows through R, L and C. Draw the current phasor; then V_R = iₘR along it, V_L = iₘX_L at 90° ahead of it, and V_C = iₘX_C at 90° behind it (Fig. 3). V_L and V_C are opposite, giving a net (V_C − V_L). The source phasor vₘ is the resultant of V_R and (V_C − V_L), which are perpendicular:</p>
<p class="eq">vₘ² = (iₘR)² + (iₘX_C − iₘX_L)² ⇒ Z = vₘ/iₘ = √[R² + (X_C − X_L)²]</p>
<p>From the same right-angled triangle, <b>tan φ = (X_C − X_L)/R</b>.</p>
<p>(b) iₘ = vₘ/Z is maximum when Z is minimum, i.e. when X_C = X_L: ω₀L = 1/ω₀C, so <b>ω₀ = 1/√(LC)</b>. Then Z = R and φ = 0.</p>
<p>(c)</p>
<ol>
<li>ω₀ = 1/√(LC) = 1/√(0.40 × 25 × 10⁻⁶) = 1/√(1.0 × 10⁻⁵) = <b>316 rad s⁻¹</b>; ν₀ = ω₀/2π = <b>50.3 Hz</b>.</li>
<li>At resonance Z = R = 50 Ω, so I = V/R = 200/50 = <b>4.0 A</b>.</li>
<li>X_L = ω₀L = 316.2 × 0.40 = 126.5 Ω; V_L = IX_L = 4.0 × 126.5 = <b>506 V</b> (V_C is the same, and the two cancel).</li>
<li>cos φ = 1, so P = I²R = (4.0)² × 50 = <b>800 W</b>.</li>
</ol>
<p class="ans">ω₀ ≈ 316 rad/s, ν₀ ≈ 50.3 Hz, I = 4.0 A, V_L ≈ 506 V (more than the 200 V source), P = 800 W.</p>
"""),
("A coil of inductance 0.10 H and resistance 30 Ω is connected to a 200 V, 50 Hz supply. Find the impedance, the current, the power factor and the average power consumed. What is the wattless component of the current? (3 marks)", """
<ol>
<li>X_L = 2π × 50 × 0.10 = 31.4 Ω; Z = √(30² + 31.4²) = <b>43.4 Ω</b>.</li>
<li>I = V/Z = 200/43.44 = <b>4.60 A</b>.</li>
<li>cos φ = R/Z = 30/43.44 = <b>0.69</b> (φ ≈ 46.3°, current lagging).</li>
<li>P = VI cos φ = 200 × 4.60 × 0.691 = <b>636 W</b> (check: I²R = 4.604² × 30 = 636 W).</li>
<li>Wattless component = I sin φ = I X_L/Z = 4.60 × 31.4/43.44 = <b>3.33 A</b>.</li>
</ol>
<p class="ans">Z ≈ 43.4 Ω, I ≈ 4.6 A, cos φ ≈ 0.69, P ≈ 636 W, wattless current ≈ 3.3 A.</p>
"""),
("A step-down transformer converts 2200 V to 220 V. Its primary has 3000 turns. (a) How many turns are on the secondary? (b) If it supplies 2.2 kW to a load, find the currents in the two coils, assuming it is ideal. (c) Name two causes of energy loss in a real transformer and how each is reduced. (3 marks)", """
<ol>
<li>(a) N_s = N_p × V_s/V_p = 3000 × 220/2200 = <b>300 turns</b>.</li>
<li>(b) I_s = P/V_s = 2200/220 = <b>10 A</b>; I_p = P/V_p = 2200/2200 = <b>1.0 A</b> (check: I_p/I_s = N_s/N_p = 1/10).</li>
<li>(c) Any two: <b>eddy currents</b> — use a laminated core; <b>copper (I²R) loss</b> — use thick wire; <b>flux leakage</b> — wind the coils one over the other; <b>hysteresis</b> — use a soft-iron core with low hysteresis loss.</li>
</ol>
"""),
("A power station sends 1.0 MW through lines of total resistance 10 Ω. Compare the power lost in the lines when the power is sent at 11 kV and at 220 kV. Hence explain why power is transmitted at high voltage. (3 marks)", """
<ol>
<li>At 11 kV: I = P/V = 10⁶/(11 × 10³) = 90.9 A; loss = I²R = (90.9)² × 10 = <b>8.26 × 10⁴ W</b> (≈ 83 kW, 8.3% of the power).</li>
<li>At 220 kV: I = 10⁶/(2.2 × 10⁵) = 4.55 A; loss = (4.55)² × 10 = <b>207 W</b> (0.02%).</li>
<li>Raising the voltage 20 times reduces the current 20 times and the I²R loss 400 times.</li>
</ol>
<p class="ans">For the same power, a higher voltage means a smaller current, and line loss ∝ I². So power is stepped up for transmission and stepped down by transformers near the consumers.</p>
"""),
],
"mistakes": [
("Peak and rms mixed up", "Using 220 V as the peak value of the mains, or putting iₘ into P = I²R.", "Mains 220 V is rms; peak = 311 V. Average power uses rms values: P = I²R = VI cos φ."),
("Lag and lead swapped", "Writing that the current leads the voltage in an inductor.", "Inductor: current lags V by π/2. Capacitor: current leads V by π/2 (think “CIVIL”: in C, I before V; in L, V before I)."),
("Adding element voltages directly", "V = V_R + V_L + V_C for a series LCR circuit.", "Add as phasors: V = √[V_R² + (V_L − V_C)²]."),
("Reactance and frequency", "Saying a capacitor's opposition grows with frequency.", "X_L = ωL rises with ν; X_C = 1/ωC falls with ν. A capacitor blocks DC, an inductor passes it."),
("Power in L and C", "P = VI for a pure inductor or capacitor.", "φ = 90°, so cos φ = 0 and average P = 0 (wattless current). In LCR, power is lost only in R: P = I²R."),
("Resonance without both L and C", "Finding a resonant frequency for an RL or RC circuit.", "Resonance needs X_L = X_C, so the circuit must contain both L and C; ω₀ = 1/√(LC)."),
("Transformer and DC / energy", "A transformer works on DC, or a step-up transformer increases power.", "It needs a changing flux, so it works only on AC; V goes up by the same factor as I goes down, so power cannot increase."),
],
"revision": [
"v = vₘ sin ωt, ω = 2πν; Indian mains: 220 V rms, 50 Hz, peak ≈ 311 V.",
"rms value: I = iₘ/√2 = 0.707 iₘ, V = vₘ/√2; meters and ratings give rms values.",
"Average of an AC current over a full cycle is zero; the average of sin²ωt is ½.",
"Resistor: V and I in phase; iₘ = vₘ/R; P = I²R = VI.",
"Phasor: rotating vector of length = peak value; its vertical projection = instantaneous value.",
"Inductor: X_L = ωL, current lags V by π/2; average power zero.",
"Capacitor: X_C = 1/ωC, current leads V by π/2; average power zero; blocks DC.",
"Series LCR: Z = √[R² + (X_C − X_L)²]; tan φ = (X_C − X_L)/R.",
"X_C > X_L: capacitive, current leads; X_L > X_C: inductive, current lags.",
"Resonance: X_L = X_C, ω₀ = 1/√(LC), Z = R (minimum), current maximum, φ = 0.",
"At resonance V_L and V_C cancel and each can exceed the source voltage; used to tune radios.",
"Average power P = VI cos φ = I²R; power factor cos φ = R/Z.",
"Wattless current: the component I sin φ, or the whole current in a pure L or C (cos φ = 0).",
"Low power factor ⇒ more current for the same power ⇒ more line loss; improved with a capacitor.",
"Transformer (mutual induction): V_s/V_p = N_s/N_p = I_p/I_s; works only on AC.",
"Transformer losses: flux leakage, copper loss, eddy currents (laminated core), hysteresis (soft iron); transmit at high voltage to cut I²R loss.",
],
"practice": [
("chapters/em-induction-12.html", "Electromagnetic Induction & AC chapter quiz"),
("cbse-class-12-physics-mock-papers.html", "Class 12 Physics mock papers"),
("formula-board/", "Formula Board revision cards"),
],
}
