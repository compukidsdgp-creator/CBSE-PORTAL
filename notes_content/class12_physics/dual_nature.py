"""Class 12 Physics — Chapter 11: Dual Nature of Radiation and Matter (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "dual-nature-of-radiation-and-matter",
"class": "12", "subject": "Physics", "subject_slug": "physics", "number": 11,
"title": "Dual Nature of Radiation and Matter",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit VII · Dual Nature of Radiation and Matter",
"description": "CBSE Class 12 Physics Chapter 11 notes: electron emission, the photoelectric effect and its experimental laws, why wave theory fails, Einstein's photoelectric equation, photons, and the de Broglie wavelength — with graphs, solved numericals and common mistakes.",
"glance": """
<p>Interference and diffraction show that light is a wave. Yet when light knocks electrons out of a metal, it behaves like a stream of energy packets called <b>photons</b>. De Broglie then turned the idea round: if waves can act like particles, moving particles should act like waves. This chapter builds both halves of that <b>dual nature</b>, using one experiment, one equation and one wavelength formula. Units VII and VIII together carry 12 marks, and the graphs here are regular board questions.</p>
<ul>
  <li><b>Graphs</b>: photocurrent against intensity and collector potential; stopping potential against frequency.</li>
  <li><b>Einstein's equation</b> K<sub>max</sub> = hν − φ₀ = eV₀, and how it explains every observation.</li>
  <li>Why the <b>wave theory fails</b> to explain the photoelectric effect.</li>
  <li><b>Photon</b> properties: E = hν, p = h/λ, and the number of photons per second.</li>
  <li><b>de Broglie wavelength</b> λ = h/p, its numericals and its comparison for different particles.</li>
</ul>
""",
"concepts": [
("Discovery of the electron: the background", """
<p>Experiments on the conduction of electricity through gases at low pressure led to the discovery of <b>X-rays</b> by Roentgen in 1895 and of the <b>electron</b> by J.J. Thomson in 1897. At very low pressure (about 0.001 mm of mercury), a discharge tube shows a fluorescent glow on the glass opposite the cathode. It is caused by <b>cathode rays</b>, which William Crookes had suggested in 1879 were streams of fast, negatively charged particles.</p>
<p>Using crossed electric and magnetic fields, Thomson measured their speed (about 0.1 to 0.2 times the speed of light) and their <b>specific charge</b>, e/m = 1.76 × 10¹¹ C kg⁻¹. The value of e/m did not depend on the cathode material or on the gas in the tube, so these particles, named electrons, are present in <b>all matter</b>. Particles emitted by metals under ultraviolet light or on heating have the same e/m. In 1913 <b>Millikan's oil-drop experiment</b> showed that charge on a drop is always a whole-number multiple of 1.602 × 10⁻¹⁹ C: electric charge is <b>quantised</b>.</p>
"""),
("Electron emission and work function", """
<p>Metals have free electrons, but these do not normally leave the surface. If one tries to escape, the surface is left positively charged and pulls it back. An electron can leave only if it is given enough energy to overcome this pull.</p>
<p>The <b>work function</b> φ₀ of a metal is the <b>minimum energy needed by an electron to escape from the metal surface</b>. It depends on the metal and on the nature of its surface, and is usually stated in electron volts.</p>
<p class="eq">1 eV = 1.602 × 10⁻¹⁹ J</p>
<p>One electron volt is the energy gained by an electron accelerated through a potential difference of 1 volt. Some work functions:</p>
<table>
<tr><th>Metal</th><td>Cs</td><td>K</td><td>Na</td><td>Ca</td><td>Cu</td><td>Ni</td><td>Pt</td></tr>
<tr><th>φ₀ (eV)</th><td>2.14</td><td>2.30</td><td>2.75</td><td>3.20</td><td>4.65</td><td>5.15</td><td>5.65</td></tr>
</table>
<p>Of the common metals, caesium has one of the lowest values and platinum one of the highest. The energy can be supplied in three ways:</p>
<ul>
  <li><b>Thermionic emission</b>: heating the metal gives its free electrons enough thermal energy.</li>
  <li><b>Field emission</b>: a very strong electric field (of the order of 10⁸ V m⁻¹) pulls electrons out, as in a spark plug.</li>
  <li><b>Photoelectric emission</b>: light of suitable frequency falls on the surface. The electrons released are called <b>photoelectrons</b>.</li>
</ul>
"""),
("Hertz, Hallwachs and Lenard", """
<p><b>Hertz (1887)</b>, while producing electromagnetic waves with a spark discharge, noticed that the sparks across his detector loop became stronger when the emitter plate was lit by ultraviolet light from an arc lamp. Light was helping charges to escape from the metal.</p>
<p><b>Lenard</b> let ultraviolet radiation fall on the emitter plate of an evacuated tube with two electrodes. A current flowed in the circuit as soon as the light fell, and stopped as soon as the light stopped. Electrons from the emitter were being pulled to the positive collector.</p>
<p><b>Hallwachs (1888)</b> connected a zinc plate to an electroscope and shone ultraviolet light on it:</p>
<ul>
  <li>a <b>negatively charged</b> plate lost its charge;</li>
  <li>an <b>uncharged</b> plate became positively charged;</li>
  <li>a <b>positively charged</b> plate became more positive.</li>
</ul>
<p>All three results follow if negative particles leave the plate. Hallwachs and Lenard also found that <b>no electrons at all</b> were emitted when the frequency was below a minimum value, the <b>threshold frequency</b>, which depends on the metal. Zinc, cadmium and magnesium respond only to ultraviolet light, while the alkali metals (lithium, sodium, potassium, caesium, rubidium) respond even to visible light.</p>
"""),
("Experimental study of the photoelectric effect", """
<p>The apparatus (Fig. 1) is an evacuated tube containing a photosensitive <b>emitter plate C</b> and a <b>collector plate A</b>. Monochromatic light from source S enters through a <b>quartz window</b>, because quartz transmits ultraviolet while ordinary glass absorbs much of it. The electrons emitted by C are collected by A, and a <b>microammeter</b> reads the photocurrent. A potential divider varies the potential difference between A and C, a voltmeter measures it, and a <b>commutator</b> reverses its sign, so that A can be made positive or negative with respect to C. The three quantities below are changed one at a time.</p>
"""),
("Effect of intensity", """
<p>Keep the frequency and the accelerating potential fixed and change the intensity, for example by moving the source. The photocurrent is found to be <b>directly proportional to the intensity</b>, so the graph is a straight line through the origin (Fig. 2a). Photocurrent measures how many electrons are emitted per second. Hence the <b>number of photoelectrons emitted per second is proportional to the intensity</b> of the incident light.</p>
"""),
("Effect of potential: saturation current and stopping potential", """
<p>Keep the frequency and intensity fixed. As A is made more positive, more of the emitted electrons reach it, and the current rises until every emitted electron is collected. The current then stays constant: this is the <b>saturation current</b>.</p>
<p>Now make A negative with respect to C. The electrons are repelled, and only the more energetic ones get across, so the current falls. At a sharply defined negative potential it becomes zero. The minimum negative (retarding) potential of A for which the photocurrent is zero is the <b>stopping potential</b> or cut-off potential, V₀. Here even the fastest electrons are just stopped:</p>
<p class="eq">K<sub>max</sub> = eV₀</p>
<p>Repeating with higher intensities of the same frequency (Fig. 2b) gives larger saturation currents but the <b>same stopping potential</b>. So the maximum kinetic energy of the photoelectrons does <b>not depend on intensity</b>. It depends on the frequency of the light and on the emitter material.</p>
<p>The electrons come out with a range of energies from zero up to K<sub>max</sub>. Those bound more tightly than the least-bound electrons use more of the energy they receive in getting out.</p>
"""),
("Effect of frequency", """
<p>Adjust the intensity at each frequency so that the saturation current is the same, and plot the current against the potential (Fig. 3). The stopping potential is <b>larger in magnitude for a higher frequency</b>. If V₀ is then plotted against ν (Fig. 4), we find that:</p>
<ul>
  <li>V₀ increases <b>linearly</b> with ν for a given metal;</li>
  <li>there is a minimum, the <b>threshold frequency ν₀</b>, at which V₀ is zero. Below it there is no emission, <b>however intense the light</b> and however long it shines;</li>
  <li>ν₀ is different for different metals, but the lines for all metals are <b>parallel</b>.</li>
</ul>
<p>The results in four points:</p>
<ol>
  <li>For a given metal and frequency above ν₀, the photocurrent is proportional to the intensity.</li>
  <li>The saturation current is proportional to the intensity, while the stopping potential is independent of it.</li>
  <li>Emission does not occur below ν₀. Above ν₀, K<sub>max</sub> increases linearly with frequency and is independent of intensity.</li>
  <li>Emission is <b>almost instantaneous</b>: the delay is about 10⁻⁹ s or less, even for very dim light.</li>
</ol>
"""),
("Why the wave theory of light fails", """
<p>In the wave picture, light energy is spread evenly over the wavefront and is absorbed continuously by all the electrons on the illuminated surface. This leads to three wrong predictions:</p>
<table>
<tr><th>Wave theory predicts</th><th>Experiment shows</th></tr>
<tr><td>A more intense wave has stronger fields, so K<sub>max</sub> should increase with intensity.</td><td>K<sub>max</sub> is independent of intensity.</td></tr>
<tr><td>Light of any frequency should cause emission if it is intense enough, so no threshold should exist.</td><td>There is no emission below ν₀, whatever the intensity.</td></tr>
<tr><td>The energy is shared among a very large number of electrons, so one electron might need hours to collect enough.</td><td>Emission is practically instantaneous.</td></tr>
</table>
"""),
("Einstein's photoelectric equation", """
<p>In 1905 Einstein proposed that radiation energy is made up of discrete units, <b>quanta</b>, each of energy <b>hν</b>, where h = 6.63 × 10⁻³⁴ J s is Planck's constant. In the photoelectric effect <b>one electron absorbs one quantum</b>. If hν is more than the work function, the electron escapes, and the most loosely bound electrons come out with the maximum kinetic energy:</p>
<p class="eq">K<sub>max</sub> = hν − φ₀</p>
<p>This is energy conservation applied to a single absorption. More tightly bound electrons come out with less than K<sub>max</sub>. The equation explains every observation:</p>
<ul>
  <li><b>Intensity.</b> K<sub>max</sub> contains ν but not intensity. Greater intensity means more quanta per second, so (for ν &gt; ν₀) more electrons are emitted and the current is larger.</li>
  <li><b>Threshold.</b> K<sub>max</sub> cannot be negative, so emission needs hν &gt; φ₀. The threshold frequency is therefore</li>
</ul>
<p class="eq">ν₀ = φ₀/h, so K<sub>max</sub> = h(ν − ν₀)</p>
<ul>
  <li>A larger work function means a higher threshold frequency. The corresponding longest wavelength is λ₀ = c/ν₀ = hc/φ₀.</li>
  <li><b>No time lag.</b> The energy is not collected gradually; a single quantum is absorbed by a single electron in one step. Low intensity means fewer such events, not slower ones.</li>
</ul>
<p>Putting K<sub>max</sub> = eV₀ in the equation gives the straight line of Fig. 4:</p>
<p class="eq">eV₀ = hν − φ₀  ⇒  V₀ = (h/e)ν − φ₀/e</p>
<p>The <b>slope is h/e</b>, which does not depend on the metal, so the lines are parallel. The intercept on the V₀-axis is <b>−φ₀/e</b>, and the intercept on the ν-axis is ν₀. Millikan measured this slope for sodium in 1916. With the known value of e he obtained a value of h in agreement with Planck's constant, which confirmed the equation.</p>
"""),
("The photon: particle nature of light", """
<p>A quantum with a definite energy and a definite momentum can be treated as a particle: the <b>photon</b>. The scattering of X-rays by electrons, studied by Compton in 1924, gave further support to this picture. Its main points are:</p>
<ol>
  <li>In its interaction with matter, radiation behaves as if it is made of particles called photons.</li>
  <li>Each photon has energy E = hν = hc/λ, momentum p = hν/c = h/λ, and travels at speed c in vacuum.</li>
  <li>All photons of a given frequency have the <b>same energy and momentum, whatever the intensity</b>. Increasing the intensity only increases the number of photons crossing a given area per second.</li>
  <li>Photons are <b>electrically neutral</b>, so electric and magnetic fields do not deflect them.</li>
  <li>In a photon–particle collision, total energy and total momentum are conserved. The <b>number of photons may not be conserved</b>: a photon may be absorbed or a new one created.</li>
</ol>
<p>A source of power P emits N = P/(hν) photons per second. A useful short cut is E (in eV) ≈ 1240/λ (in nm).</p>
"""),
("Wave nature of matter: de Broglie's hypothesis", """
<p>Light shows its wave nature in interference and diffraction, and its particle nature in the photoelectric and Compton effects. Nature is symmetrical, argued <b>Louis de Broglie</b> in 1924, so matter should have a dual character too. He proposed that a particle of momentum p has a wave associated with it, a <b>matter wave</b>, of wavelength</p>
<p class="eq">λ = h/p = h/(mv)</p>
<p>The left side, λ, is a wave property and the right side contains p, a particle property; Planck's constant links them. The relation also holds for a photon, since p = hν/c gives h/p = c/ν = λ.</p>
<ul>
  <li>λ is smaller for a heavier particle (larger m) or a faster one (larger v). For a particle at rest, the formula gives an infinite wavelength.</li>
  <li>λ does not depend on the charge or the nature of the particle, so matter waves are <b>not electromagnetic waves</b>.</li>
  <li>For everyday objects λ is far too small to measure: a 0.12 kg ball at 20 m s⁻¹ has λ ≈ 2.8 × 10⁻³⁴ m. For electrons λ can be about 10⁻¹⁰ m, similar to the spacing of atoms in a crystal, so their wave nature <b>can be observed</b>.</li>
</ul>
"""),
("de Broglie wavelength of an accelerated charge", """
<p>Let a particle of mass m and charge q start from rest and be accelerated through a potential difference V. The kinetic energy gained is K = qV. Since K = p²/2m, the momentum is p = √(2mK), and</p>
<p class="eq">λ = h/√(2mK) = h/√(2mqV)</p>
<p>For an electron, putting in h, m and e gives</p>
<p class="eq">λ = h/√(2meV) ≈ (1.227/√V) nm</p>
<p>with V in volts. So 100 V gives λ ≈ 0.123 nm. The graph of λ against 1/√V is a straight line through the origin with slope h/√(2mq), so for equal charges the lighter particle has the steeper line (Fig. 5). Comparisons asked in the board examination follow directly:</p>
<ul>
  <li><b>Same momentum</b>: equal λ for all particles.</li>
  <li><b>Same kinetic energy</b>: λ ∝ 1/√m.</li>
  <li><b>Same speed</b>: λ ∝ 1/m.</li>
  <li><b>Same accelerating potential</b>: λ ∝ 1/√(mq).</li>
</ul>
<p>(These forms hold for speeds well below that of light.)</p>
"""),
],
"diagrams": [
("apparatus", "Experimental arrangement for studying the photoelectric effect. Light from S passes through the quartz window W on to the emitter C; photoelectrons travel to the collector A. The commutator makes A positive or negative with respect to C.", """
<svg viewBox="0 0 680 440" role="img" aria-labelledby="t-pe" xmlns="http://www.w3.org/2000/svg">
<title id="t-pe">Experimental arrangement for the study of the photoelectric effect</title>
<defs><marker id="k-pe" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="b-pe" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="v-pe" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#7c3aed"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<rect x="150" y="70" width="380" height="120" rx="34" fill="#eef7ff" stroke="#3a4a63" stroke-width="2.6"/>
<rect x="322" y="65" width="48" height="10" fill="#fde68a" stroke="#92400e" stroke-width="1.3"/>
<circle cx="244" cy="22" r="11" fill="#fde68a" stroke="#92400e" stroke-width="1.6"/>
<line x1="256" y1="22.8" x2="480" y2="127.7" stroke="#2563eb" stroke-width="2" marker-end="url(#b-pe)"/>
<line x1="256" y1="31.2" x2="480" y2="140.3" stroke="#2563eb" stroke-width="2" marker-end="url(#b-pe)"/>
<path d="M90.0 130.0 L204.0 130.0" fill="none" stroke="#3a4a63" stroke-width="2.4"/>
<path d="M484.0 130.0 L600.0 130.0" fill="none" stroke="#3a4a63" stroke-width="2.4"/>
<rect x="202" y="96" width="8" height="68" fill="#4b5563"/>
<rect x="484" y="96" width="8" height="68" fill="#b45309"/>
<line x1="476" y1="112" x2="390" y2="112" stroke="#7c3aed" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#v-pe)"/>
<line x1="476" y1="158" x2="300" y2="158" stroke="#7c3aed" stroke-width="1.8" stroke-dasharray="5 4" marker-end="url(#v-pe)"/>
<circle cx="476" cy="158" r="4" fill="#7c3aed"/>
<circle cx="476" cy="112" r="4" fill="#7c3aed"/>
<text x="340" y="180" text-anchor="middle" font-weight="600" fill="#7c3aed">photoelectrons</text>
<text x="218" y="118" font-weight="700">A</text>
<text x="498" y="118" font-weight="700">C</text>
<text x="226" y="27" text-anchor="end" font-weight="700">S</text>
<text x="208" y="27" text-anchor="end">source of</text>
<text x="208" y="44" text-anchor="end">monochromatic light</text>
<text x="384" y="56">quartz window W</text>
<text x="552" y="56">evacuated</text>
<text x="552" y="73">glass tube</text>
<line x1="548" y1="64" x2="512" y2="78" stroke="#6b7280" stroke-width="1.2"/>
<text x="20" y="96">collector</text>
<line x1="84" y1="92" x2="200" y2="108" stroke="#6b7280" stroke-width="1.2"/>
<text x="612" y="104">emitter</text>
<text x="612" y="121">plate</text>
<line x1="608" y1="100" x2="494" y2="104" stroke="#6b7280" stroke-width="1.2"/>
<path d="M90.0 130.0 L90.0 320.0 L296.0 320.0" fill="none" stroke="#3a4a63" stroke-width="2.4"/>
<path d="M600.0 130.0 L600.0 320.0 L384.0 320.0" fill="none" stroke="#3a4a63" stroke-width="2.4"/>
<path d="M90.0 256.0 L600.0 256.0" fill="none" stroke="#3a4a63" stroke-width="2.4"/>
<circle cx="90" cy="196" r="19" fill="#fff" stroke="#3a4a63" stroke-width="2.2"/>
<text x="90" y="201" text-anchor="middle" font-weight="700">μA</text>
<circle cx="340" cy="256" r="19" fill="#fff" stroke="#3a4a63" stroke-width="2.2"/>
<text x="340" y="261" text-anchor="middle" font-weight="700">V</text>
<circle cx="90" cy="256" r="3.5" fill="#3a4a63"/>
<circle cx="600" cy="256" r="3.5" fill="#3a4a63"/>
<text x="116" y="221">microammeter</text>
<text x="368" y="248">voltmeter</text>
<rect x="296" y="304" width="88" height="32" rx="5" fill="#f1f5f9" stroke="#3a4a63" stroke-width="2"/>
<path d="M310.0 312.0 L370.0 328.0" fill="none" stroke="#6b7280" stroke-width="2"/>
<path d="M370.0 312.0 L310.0 328.0" fill="none" stroke="#6b7280" stroke-width="2"/>
<text x="340" y="296" text-anchor="middle">commutator (reverses polarity)</text>
<path d="M315.0 336.0 L315.0 366.0" fill="none" stroke="#3a4a63" stroke-width="2.4"/>
<path d="M309 358 L321 358 L315 368Z" fill="#3a4a63"/>
<path d="M365.0 336.0 L365.0 350.0 L460.0 350.0 L460.0 418.0 L362.0 418.0" fill="none" stroke="#3a4a63" stroke-width="2.4"/>
<path d="M230.0 376.0 L250.0 376.0 L255.0 368.0 L265.0 384.0 L275.0 368.0 L285.0 384.0 L295.0 368.0 L305.0 384.0 L315.0 368.0 L325.0 384.0 L335.0 368.0 L345.0 384.0 L355.0 368.0 L365.0 384.0 L375.0 368.0 L385.0 384.0 L395.0 368.0 L405.0 384.0 L415.0 368.0 L425.0 384.0 L430.0 376.0 L460.0 376.0" fill="none" stroke="#b45309" stroke-width="2"/>
<path d="M230.0 376.0 L230.0 418.0 L332.0 418.0" fill="none" stroke="#3a4a63" stroke-width="2.4"/>
<circle cx="460" cy="376" r="3.5" fill="#3a4a63"/>
<line x1="332" y1="405" x2="332" y2="431" stroke="#3a4a63" stroke-width="2.4"/>
<line x1="342" y1="411" x2="342" y2="425" stroke="#3a4a63" stroke-width="4"/>
<line x1="352" y1="405" x2="352" y2="431" stroke="#3a4a63" stroke-width="2.4"/>
<line x1="362" y1="411" x2="362" y2="425" stroke="#3a4a63" stroke-width="4"/>
<text x="476" y="372">potential divider</text>
<text x="476" y="389">(varies V)</text>
<text x="318" y="408" text-anchor="end">battery</text>
</g>
</svg>
"""),
("intensity", "(a) Photocurrent is proportional to intensity. (b) For one frequency, raising the intensity raises the saturation current but leaves the stopping potential −V₀ unchanged.", """
<svg viewBox="0 0 680 330" role="img" aria-labelledby="t-in" xmlns="http://www.w3.org/2000/svg">
<title id="t-in">Photocurrent against intensity, and photocurrent against collector potential for three intensities</title>
<defs><marker id="k-in" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="b-in" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="v-in" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#7c3aed"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<line x1="52" y1="262" x2="250" y2="262" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-in)"/>
<line x1="52" y1="262" x2="52" y2="50" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-in)"/>
<path d="M52.0 262.0 L222.0 84.0" fill="none" stroke="#dc2626" stroke-width="2.4"/>
<text x="14" y="36">photoelectric current</text>
<text x="250" y="282" text-anchor="end">intensity of light</text>
<text x="46" y="278" text-anchor="end">O</text>
<text x="150" y="316" text-anchor="middle" font-weight="700">(a) V and ν fixed</text>
<line x1="300" y1="262" x2="668" y2="262" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-in)"/>
<line x1="400" y1="262" x2="400" y2="50" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-in)"/>
<path d="M342.0 262.0 L345.4 259.7 L348.7 256.1 L352.1 252.0 L355.4 247.7 L358.8 243.4 L362.1 239.2 L365.4 235.1 L368.8 231.3 L372.1 227.8 L375.5 224.5 L378.9 221.6 L382.2 218.9 L385.6 216.6 L388.9 214.5 L392.2 212.7 L395.6 211.1 L398.9 209.7 L402.3 208.4 L405.6 207.4 L409.0 206.5 L412.4 205.8 L415.7 205.1 L419.1 204.6 L422.4 204.1 L425.8 203.8 L429.1 203.4 L432.4 203.2 L435.8 203.0 L439.1 202.8 L442.5 202.6 L445.9 202.5 L449.2 202.4 L452.6 202.3 L455.9 202.3 L459.2 202.2 L462.6 202.2 L465.9 202.1 L469.3 202.1 L472.6 202.1 L476.0 202.1 L479.4 202.1 L482.7 202.0 L486.1 202.0 L489.4 202.0 L492.8 202.0 L496.1 202.0 L499.4 202.0 L502.8 202.0 L506.1 202.0 L509.5 202.0 L512.9 202.0 L516.2 202.0 L519.5 202.0 L522.9 202.0 L526.2 202.0 L529.6 202.0 L533.0 202.0 L536.3 202.0 L539.6 202.0 L543.0 202.0 L546.4 202.0 L549.7 202.0 L553.0 202.0 L556.4 202.0 L559.8 202.0 L563.1 202.0 L566.5 202.0 L569.8 202.0 L573.1 202.0 L576.5 202.0 L579.9 202.0 L583.2 202.0 L586.5 202.0 L589.9 202.0 L593.2 202.0 L596.6 202.0 L600.0 202.0 L603.3 202.0 L606.6 202.0 L610.0 202.0" fill="none" stroke="#15803d" stroke-width="2.4"/>
<text x="618" y="207" font-weight="700" fill="#15803d">I₁</text>
<path d="M342.0 262.0 L345.4 258.0 L348.7 251.7 L352.1 244.6 L355.4 237.0 L358.8 229.4 L362.1 222.0 L365.4 214.9 L368.8 208.3 L372.1 202.1 L375.5 196.4 L378.9 191.3 L382.2 186.7 L385.6 182.5 L388.9 178.9 L392.2 175.7 L395.6 172.8 L398.9 170.4 L402.3 168.3 L405.6 166.5 L409.0 164.9 L412.4 163.6 L415.7 162.5 L419.1 161.5 L422.4 160.7 L425.8 160.1 L429.1 159.5 L432.4 159.1 L435.8 158.7 L439.1 158.4 L442.5 158.1 L445.9 157.9 L449.2 157.7 L452.6 157.6 L455.9 157.5 L459.2 157.4 L462.6 157.3 L465.9 157.2 L469.3 157.2 L472.6 157.1 L476.0 157.1 L479.4 157.1 L482.7 157.1 L486.1 157.1 L489.4 157.0 L492.8 157.0 L496.1 157.0 L499.4 157.0 L502.8 157.0 L506.1 157.0 L509.5 157.0 L512.9 157.0 L516.2 157.0 L519.5 157.0 L522.9 157.0 L526.2 157.0 L529.6 157.0 L533.0 157.0 L536.3 157.0 L539.6 157.0 L543.0 157.0 L546.4 157.0 L549.7 157.0 L553.0 157.0 L556.4 157.0 L559.8 157.0 L563.1 157.0 L566.5 157.0 L569.8 157.0 L573.1 157.0 L576.5 157.0 L579.9 157.0 L583.2 157.0 L586.5 157.0 L589.9 157.0 L593.2 157.0 L596.6 157.0 L600.0 157.0 L603.3 157.0 L606.6 157.0 L610.0 157.0" fill="none" stroke="#2563eb" stroke-width="2.4"/>
<text x="618" y="162" font-weight="700" fill="#2563eb">I₂</text>
<path d="M342.0 262.0 L345.4 256.3 L348.7 247.3 L352.1 237.1 L355.4 226.3 L358.8 215.5 L362.1 204.9 L365.4 194.8 L368.8 185.3 L372.1 176.4 L375.5 168.3 L378.9 161.0 L382.2 154.4 L385.6 148.5 L388.9 143.2 L392.2 138.6 L395.6 134.6 L398.9 131.1 L402.3 128.1 L405.6 125.5 L409.0 123.3 L412.4 121.4 L415.7 119.8 L419.1 118.5 L422.4 117.3 L425.8 116.4 L429.1 115.6 L432.4 114.9 L435.8 114.4 L439.1 113.9 L442.5 113.6 L445.9 113.3 L449.2 113.0 L452.6 112.8 L455.9 112.7 L459.2 112.5 L462.6 112.4 L465.9 112.3 L469.3 112.3 L472.6 112.2 L476.0 112.2 L479.4 112.1 L482.7 112.1 L486.1 112.1 L489.4 112.1 L492.8 112.0 L496.1 112.0 L499.4 112.0 L502.8 112.0 L506.1 112.0 L509.5 112.0 L512.9 112.0 L516.2 112.0 L519.5 112.0 L522.9 112.0 L526.2 112.0 L529.6 112.0 L533.0 112.0 L536.3 112.0 L539.6 112.0 L543.0 112.0 L546.4 112.0 L549.7 112.0 L553.0 112.0 L556.4 112.0 L559.8 112.0 L563.1 112.0 L566.5 112.0 L569.8 112.0 L573.1 112.0 L576.5 112.0 L579.9 112.0 L583.2 112.0 L586.5 112.0 L589.9 112.0 L593.2 112.0 L596.6 112.0 L600.0 112.0 L603.3 112.0 L606.6 112.0 L610.0 112.0" fill="none" stroke="#dc2626" stroke-width="2.4"/>
<text x="618" y="117" font-weight="700" fill="#dc2626">I₃</text>
<text x="394" y="36">photoelectric current</text>
<text x="342" y="282" text-anchor="middle" font-weight="700">−V₀</text>
<text x="400" y="282" text-anchor="middle">0</text>
<text x="668" y="282" text-anchor="end">collector potential</text>
<text x="552" y="88" text-anchor="middle" fill="#6b7280" font-size="13">saturation current</text>
<text x="552" y="68" text-anchor="middle" font-weight="700">I₃ &gt; I₂ &gt; I₁</text>
<line x1="342" y1="228" x2="342" y2="256" stroke="#6b7280" stroke-width="1.4" marker-end="url(#k-in)"/>
<text x="292" y="206" font-size="13">stopping</text>
<text x="292" y="222" font-size="13">potential</text>
<text x="490" y="316" text-anchor="middle" font-weight="700">(b) ν fixed, three intensities</text>
</g>
</svg>
"""),
("frequency", "For different frequencies, with intensities adjusted to give the same saturation current, the stopping potential is greater in magnitude for the higher frequency.", """
<svg viewBox="0 0 620 330" role="img" aria-labelledby="t-fr" xmlns="http://www.w3.org/2000/svg">
<title id="t-fr">Photocurrent against collector potential for three frequencies</title>
<defs><marker id="k-fr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="b-fr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="v-fr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#7c3aed"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<line x1="60" y1="262" x2="600" y2="262" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-fr)"/>
<line x1="300" y1="262" x2="300" y2="50" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-fr)"/>
<path d="M232.0 262.0 L236.1 257.7 L240.2 250.9 L244.3 243.0 L248.4 234.7 L252.5 226.2 L256.6 217.7 L260.7 209.5 L264.8 201.7 L268.9 194.4 L273.0 187.5 L277.1 181.1 L281.2 175.3 L285.3 170.0 L289.4 165.3 L293.5 161.0 L297.6 157.1 L301.7 153.7 L305.8 150.7 L309.9 148.1 L314.0 145.8 L318.1 143.7 L322.2 142.0 L326.3 140.5 L330.4 139.2 L334.5 138.0 L338.6 137.1 L342.7 136.3 L346.8 135.6 L350.9 135.0 L355.0 134.5 L359.1 134.1 L363.2 133.7 L367.3 133.4 L371.4 133.2 L375.5 133.0 L379.6 132.8 L383.7 132.6 L387.8 132.5 L391.9 132.4 L396.0 132.3 L400.1 132.3 L404.2 132.2 L408.3 132.2 L412.4 132.1 L416.5 132.1 L420.6 132.1 L424.7 132.1 L428.8 132.1 L432.9 132.0 L437.0 132.0 L441.1 132.0 L445.2 132.0 L449.3 132.0 L453.4 132.0 L457.5 132.0 L461.6 132.0 L465.7 132.0 L469.8 132.0 L473.9 132.0 L478.0 132.0 L482.1 132.0 L486.2 132.0 L490.3 132.0 L494.4 132.0 L498.5 132.0 L502.6 132.0 L506.7 132.0 L510.8 132.0 L514.9 132.0 L519.0 132.0 L523.1 132.0 L527.2 132.0 L531.3 132.0 L535.4 132.0 L539.5 132.0 L543.6 132.0 L547.7 132.0 L551.8 132.0 L555.9 132.0 L560.0 132.0" fill="none" stroke="#15803d" stroke-width="2.4"/>
<text x="232" y="282" text-anchor="middle" font-weight="700" fill="#15803d">−V₀₁</text>
<path d="M176.0 262.0 L180.8 256.6 L185.6 248.3 L190.4 238.8 L195.2 228.9 L200.0 219.0 L204.8 209.4 L209.6 200.3 L214.4 191.8 L219.2 184.0 L224.0 177.0 L228.8 170.7 L233.6 165.0 L238.4 160.1 L243.2 155.7 L248.0 152.0 L252.8 148.7 L257.6 146.0 L262.4 143.6 L267.2 141.6 L272.0 139.9 L276.8 138.5 L281.6 137.3 L286.4 136.3 L291.2 135.5 L296.0 134.8 L300.8 134.3 L305.6 133.8 L310.4 133.5 L315.2 133.2 L320.0 132.9 L324.8 132.7 L329.6 132.6 L334.4 132.5 L339.2 132.4 L344.0 132.3 L348.8 132.2 L353.6 132.2 L358.4 132.1 L363.2 132.1 L368.0 132.1 L372.8 132.1 L377.6 132.0 L382.4 132.0 L387.2 132.0 L392.0 132.0 L396.8 132.0 L401.6 132.0 L406.4 132.0 L411.2 132.0 L416.0 132.0 L420.8 132.0 L425.6 132.0 L430.4 132.0 L435.2 132.0 L440.0 132.0 L444.8 132.0 L449.6 132.0 L454.4 132.0 L459.2 132.0 L464.0 132.0 L468.8 132.0 L473.6 132.0 L478.4 132.0 L483.2 132.0 L488.0 132.0 L492.8 132.0 L497.6 132.0 L502.4 132.0 L507.2 132.0 L512.0 132.0 L516.8 132.0 L521.6 132.0 L526.4 132.0 L531.2 132.0 L536.0 132.0 L540.8 132.0 L545.6 132.0 L550.4 132.0 L555.2 132.0 L560.0 132.0" fill="none" stroke="#2563eb" stroke-width="2.4"/>
<text x="176" y="282" text-anchor="middle" font-weight="700" fill="#2563eb">−V₀₂</text>
<path d="M116.0 262.0 L121.5 255.4 L127.1 245.4 L132.7 234.2 L138.2 222.6 L143.8 211.4 L149.3 200.8 L154.8 191.0 L160.4 182.2 L165.9 174.3 L171.5 167.4 L177.1 161.4 L182.6 156.3 L188.2 151.9 L193.7 148.2 L199.2 145.1 L204.8 142.6 L210.3 140.4 L215.9 138.7 L221.4 137.3 L227.0 136.2 L232.6 135.3 L238.1 134.6 L243.7 134.0 L249.2 133.5 L254.8 133.2 L260.3 132.9 L265.9 132.7 L271.4 132.5 L276.9 132.4 L282.5 132.3 L288.1 132.2 L293.6 132.2 L299.1 132.1 L304.7 132.1 L310.2 132.1 L315.8 132.1 L321.4 132.0 L326.9 132.0 L332.4 132.0 L338.0 132.0 L343.6 132.0 L349.1 132.0 L354.6 132.0 L360.2 132.0 L365.8 132.0 L371.3 132.0 L376.9 132.0 L382.4 132.0 L387.9 132.0 L393.5 132.0 L399.1 132.0 L404.6 132.0 L410.1 132.0 L415.7 132.0 L421.2 132.0 L426.8 132.0 L432.4 132.0 L437.9 132.0 L443.4 132.0 L449.0 132.0 L454.6 132.0 L460.1 132.0 L465.6 132.0 L471.2 132.0 L476.8 132.0 L482.3 132.0 L487.9 132.0 L493.4 132.0 L498.9 132.0 L504.5 132.0 L510.1 132.0 L515.6 132.0 L521.1 132.0 L526.7 132.0 L532.2 132.0 L537.8 132.0 L543.4 132.0 L548.9 132.0 L554.5 132.0 L560.0 132.0" fill="none" stroke="#dc2626" stroke-width="2.4"/>
<text x="116" y="282" text-anchor="middle" font-weight="700" fill="#dc2626">−V₀₃</text>
<text x="310" y="42">photoelectric current</text>
<text x="300" y="282" text-anchor="middle">0</text>
<text x="600" y="282" text-anchor="end">collector potential</text>
<text x="150" y="168" text-anchor="end" font-weight="700" fill="#dc2626">ν₃</text>
<text x="204" y="184" text-anchor="end" font-weight="700" fill="#2563eb">ν₂</text>
<text x="272" y="216" font-weight="700" fill="#15803d">ν₁</text>
<text x="450" y="118" text-anchor="middle">same saturation current</text>
<text x="80" y="84" font-weight="700">ν₃ &gt; ν₂ &gt; ν₁</text>
<text x="80" y="104" font-weight="700">so V₀₃ &gt; V₀₂ &gt; V₀₁</text>
<text x="90" y="316" fill="#6b7280" font-size="13">← retarding potential</text>
<text x="320" y="316" fill="#6b7280" font-size="13">accelerating potential →</text>
</g>
</svg>
"""),
("stopping", "Stopping potential against frequency for two metals. The lines are parallel with slope h/e; each meets the ν-axis at its threshold frequency and, when extended, the V₀-axis at −φ₀/e. Metal B has the larger work function.", """
<svg viewBox="0 0 620 390" role="img" aria-labelledby="t-st" xmlns="http://www.w3.org/2000/svg">
<title id="t-st">Stopping potential against frequency for two metals</title>
<defs><marker id="k-st" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="b-st" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="v-st" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#7c3aed"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<line x1="110" y1="240" x2="600" y2="240" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-st)"/>
<line x1="110" y1="368" x2="110" y2="40" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-st)"/>
<path d="M110.0 295.0 L210.0 240.0" fill="none" stroke="#2563eb" stroke-width="1.8" stroke-dasharray="6 5"/>
<path d="M210.0 240.0 L490.0 86.0" fill="none" stroke="#2563eb" stroke-width="2.4"/>
<circle cx="210" cy="240" r="4" fill="#2563eb"/>
<text x="102" y="300" text-anchor="end" font-weight="700" fill="#2563eb">−φ₀<tspan dy="4" font-size="10">A</tspan><tspan dy="-4">/e</tspan></text>
<text x="214" y="262" font-weight="700" fill="#2563eb">ν₀<tspan dy="4" font-size="10">A</tspan></text>
<path d="M110.0 344.5 L300.0 240.0" fill="none" stroke="#dc2626" stroke-width="1.8" stroke-dasharray="6 5"/>
<path d="M300.0 240.0 L540.0 108.0" fill="none" stroke="#dc2626" stroke-width="2.4"/>
<circle cx="300" cy="240" r="4" fill="#dc2626"/>
<text x="102" y="349.5" text-anchor="end" font-weight="700" fill="#dc2626">−φ₀<tspan dy="4" font-size="10">B</tspan><tspan dy="-4">/e</tspan></text>
<text x="304" y="262" font-weight="700" fill="#dc2626">ν₀<tspan dy="4" font-size="10">B</tspan></text>
<text x="496" y="86" font-weight="700" fill="#2563eb">metal A</text>
<text x="546" y="112" font-weight="700" fill="#dc2626">metal B</text>
<text x="20" y="28">stopping potential V₀</text>
<text x="600" y="264" text-anchor="end">frequency ν</text>
<text x="102" y="245" text-anchor="end">0</text>
<line x1="330" y1="174" x2="330" y2="124.5" stroke="#6b7280" stroke-width="1.4" stroke-dasharray="4 3"/>
<line x1="330" y1="124.5" x2="420" y2="124.5" stroke="#6b7280" stroke-width="1.4" stroke-dasharray="4 3"/>
<text x="130" y="84">slope = ΔV₀/Δν = h/e</text>
<text x="130" y="104">same for every metal</text>
<text x="375" y="116.5" text-anchor="middle" font-size="13">Δν</text>
<text x="323" y="154.25" text-anchor="end" font-size="13">ΔV₀</text>
<text x="330" y="330">no emission below ν₀</text>
<text x="330" y="350" fill="#6b7280" font-size="13">(dashed part is extrapolated)</text>
</g>
</svg>
"""),
("debroglie", "de Broglie wavelength: (a) λ against momentum is a rectangular hyperbola; (b) λ against 1/√V is a straight line through the origin, steeper for the lighter of two particles with the same charge.", """
<svg viewBox="0 0 680 320" role="img" aria-labelledby="t-db" xmlns="http://www.w3.org/2000/svg">
<title id="t-db">de Broglie wavelength against momentum, and against one over root V for two particles</title>
<defs><marker id="k-db" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="b-db" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#2563eb"/></marker><marker id="v-db" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#7c3aed"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<line x1="50" y1="250" x2="300" y2="250" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-db)"/>
<line x1="50" y1="250" x2="50" y2="40" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-db)"/>
<path d="M78.0 64.3 L82.0 87.5 L86.0 105.6 L90.0 120.0 L94.0 131.8 L98.0 141.7 L102.0 150.0 L106.0 157.1 L110.0 163.3 L114.0 168.8 L118.0 173.5 L122.0 177.8 L126.0 181.6 L130.0 185.0 L134.0 188.1 L138.0 190.9 L142.0 193.5 L146.0 195.8 L150.0 198.0 L154.0 200.0 L158.0 201.9 L162.0 203.6 L166.0 205.2 L170.0 206.7 L174.0 208.1 L178.0 209.4 L182.0 210.6 L186.0 211.8 L190.0 212.9 L194.0 213.9 L198.0 214.9 L202.0 215.8 L206.0 216.7 L210.0 217.5 L214.0 218.3 L218.0 219.0 L222.0 219.8 L226.0 220.5 L230.0 221.1 L234.0 221.7 L238.0 222.3 L242.0 222.9 L246.0 223.5 L250.0 224.0 L254.0 224.5 L258.0 225.0 L262.0 225.5 L266.0 225.9 L270.0 226.4 L274.0 226.8" fill="none" stroke="#dc2626" stroke-width="2.4"/>
<text x="40" y="30" text-anchor="middle" font-weight="700">λ</text>
<text x="300" y="272" text-anchor="end">momentum p</text>
<text x="44" y="266" text-anchor="end">O</text>
<text x="140" y="130" font-weight="700" fill="#dc2626">λ = h/p</text>
<text x="140" y="150" fill="#6b7280" font-size="13">rectangular hyperbola</text>
<text x="170" y="306" text-anchor="middle" font-weight="700">(a) any particle</text>
<line x1="390" y1="250" x2="650" y2="250" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-db)"/>
<line x1="390" y1="250" x2="390" y2="40" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-db)"/>
<path d="M390.0 250.0 L540.0 70.0" fill="none" stroke="#2563eb" stroke-width="2.4"/>
<path d="M390.0 250.0 L590.0 150.0" fill="none" stroke="#15803d" stroke-width="2.4"/>
<text x="380" y="30" text-anchor="middle" font-weight="700">λ</text>
<text x="650" y="272" text-anchor="end" font-weight="700">1/√V</text>
<text x="384" y="266" text-anchor="end">O</text>
<text x="546" y="72" font-weight="700" fill="#2563eb">m₁ (lighter)</text>
<text x="546" y="90" fill="#6b7280" font-size="13">steeper line</text>
<text x="570" y="132" font-weight="700" fill="#15803d">m₂ &gt; m₁</text>
<text x="520" y="306" text-anchor="middle" font-weight="700">(b) same charge, masses m₁ and m₂</text>
</g>
</svg>
"""),
],
"formulas": [
("Work function", "φ₀ = hν₀ = hc/λ₀", "Cs: φ₀ = 2.14 eV ⇒ ν₀ ≈ 5.16 × 10¹⁴ Hz"),
("Electron volt", "1 eV = 1.602 × 10⁻¹⁹ J", "2 eV = 3.2 × 10⁻¹⁹ J"),
("Energy of a photon", "E = hν = hc/λ ≈ 1240/λ(nm) eV", "620 nm ⇒ 2.0 eV"),
("Momentum of a photon", "p = hν/c = h/λ", "600 nm ⇒ 1.1 × 10⁻²⁷ kg m/s"),
("Photons per second", "N = P/(hν)", "3.315 mW at 5 × 10¹⁴ Hz ⇒ 1.0 × 10¹⁶ per second"),
("Einstein's equation", "Kₘₐₓ = hν − φ₀ = h(ν − ν₀)", "hν = 3.1 eV, φ₀ = 2.3 eV ⇒ 0.8 eV"),
("Stopping potential", "eV₀ = Kₘₐₓ = ½mv²ₘₐₓ", "Kₘₐₓ = 0.8 eV ⇒ V₀ = 0.8 V"),
("V₀–ν graph", "V₀ = (h/e)ν − φ₀/e", "slope = h/e ≈ 4.14 × 10⁻¹⁵ V s"),
("de Broglie wavelength", "λ = h/p = h/(mv) = h/√(2mK)", "0.15 kg at 20 m/s ⇒ 2.2 × 10⁻³⁴ m"),
("Accelerated electron", "λ = h/√(2meV) ≈ 1.227/√V nm", "V = 100 V ⇒ 0.123 nm"),
],
"worked": [
("A laser emits light of frequency 5.0 × 10¹⁴ Hz with a power of 3.3 mW. Find (a) the energy of each photon in joule and in eV, (b) the momentum of each photon, (c) the average number of photons emitted per second. (3 marks)", """
<ol>
<li>(a) E = hν = 6.63 × 10⁻³⁴ × 5.0 × 10¹⁴ = <b>3.32 × 10⁻¹⁹ J</b> = (3.32 × 10⁻¹⁹)/(1.6 × 10⁻¹⁹) = <b>2.07 eV</b>.</li>
<li>(b) p = E/c = (3.32 × 10⁻¹⁹)/(3 × 10⁸) = <b>1.1 × 10⁻²⁷ kg m s⁻¹</b>.</li>
<li>(c) N = P/E = (3.3 × 10⁻³)/(3.32 × 10⁻¹⁹) = <b>1.0 × 10¹⁶ photons per second</b>.</li>
</ol>
<p class="ans">2.07 eV; 1.1 × 10⁻²⁷ kg m s⁻¹; about 10¹⁶ photons per second.</p>
"""),
("The work function of sodium is 2.75 eV. Find (a) its threshold frequency, (b) the wavelength of the light that gives a stopping potential of 0.50 V. (3 marks)", """
<ol>
<li>(a) ν₀ = φ₀/h = (2.75 × 1.6 × 10⁻¹⁹)/(6.63 × 10⁻³⁴) = <b>6.64 × 10¹⁴ Hz</b>.</li>
<li>(b) hc/λ = φ₀ + eV₀ = 2.75 + 0.50 = 3.25 eV = 5.2 × 10⁻¹⁹ J.</li>
<li>λ = hc/E = (6.63 × 10⁻³⁴ × 3 × 10⁸)/(5.2 × 10⁻¹⁹) = 3.825 × 10⁻⁷ m ≈ <b>383 nm</b>.</li>
</ol>
<p class="ans">ν₀ = 6.64 × 10¹⁴ Hz; λ ≈ 383 nm. This is shorter than the threshold wavelength hc/φ₀ ≈ 452 nm, as it must be.</p>
"""),
("In a photoelectric experiment the stopping potential is 0.50 V at 6.0 × 10¹⁴ Hz and 1.74 V at 9.0 × 10¹⁴ Hz. Find (a) Planck's constant, (b) the work function of the metal, (c) its threshold frequency. (e = 1.6 × 10⁻¹⁹ C) (3 marks)", """
<ol>
<li>(a) Slope of the V₀–ν line = (1.74 − 0.50)/((9.0 − 6.0) × 10¹⁴) = 4.13 × 10⁻¹⁵ V s. Slope = h/e, so h = 4.13 × 10⁻¹⁵ × 1.6 × 10⁻¹⁹ = <b>6.61 × 10⁻³⁴ J s</b>.</li>
<li>(b) φ₀/e = (h/e)ν − V₀ = 4.133 × 10⁻¹⁵ × 6.0 × 10¹⁴ − 0.50 = 2.48 − 0.50 = 1.98 V, so <b>φ₀ = 1.98 eV</b>.</li>
<li>(c) ν₀ = φ₀/h = 1.98/(4.133 × 10⁻¹⁵) = <b>4.79 × 10¹⁴ Hz</b>.</li>
</ol>
<p class="ans">h = 6.61 × 10⁻³⁴ J s, φ₀ = 1.98 eV, ν₀ = 4.79 × 10¹⁴ Hz.</p>
"""),
("Light of wavelength 330 nm falls on plates of sodium (2.75 eV), calcium (3.20 eV) and nickel (5.15 eV). (a) Which of them will emit photoelectrons? (b) What happens if the source, a small lamp, is brought from 1 m to 50 cm from the plates? (2 marks)", """
<ol>
<li>(a) Photon energy E = hc/λ = (6.63 × 10⁻³⁴ × 3 × 10⁸)/(330 × 10⁻⁹) J = 6.03 × 10⁻¹⁹ J = <b>3.77 eV</b>. This exceeds φ₀ for sodium and calcium but not for nickel, so <b>sodium and calcium emit; nickel does not</b>.</li>
<li>(b) Treating the lamp as a point source, the intensity is proportional to 1/r², so it becomes 4 times as large. The photocurrent from sodium and calcium becomes about <b>4 times</b> as large, with K<sub>max</sub> unchanged. <b>Nickel still does not emit</b>, because each photon still has only 3.77 eV.</li>
</ol>
<p class="ans">Intensity changes the number of photons, not the energy of each one.</p>
"""),
("An electron, a proton and an alpha particle have the same kinetic energy. Which has the shortest de Broglie wavelength? Which has the shortest if, instead, the three have the same momentum? (2 marks)", """
<ol>
<li>Same K: λ = h/√(2mK), so λ ∝ 1/√m. The alpha particle has the largest mass, so it has the <b>shortest</b> wavelength: λ<sub>α</sub> &lt; λ<sub>p</sub> &lt; λ<sub>e</sub>.</li>
<li>Same p: λ = h/p, so <b>all three wavelengths are equal</b>.</li>
</ol>
<p class="ans">Same kinetic energy: the alpha particle. Same momentum: none, since all are equal.</p>
"""),
("(a) Derive the expression for the de Broglie wavelength of an electron accelerated from rest through a potential difference V. (b) Find the wavelength for V = 400 V. (c) A proton and an alpha particle are accelerated from rest through the same potential difference. Find the ratio of their de Broglie wavelengths. (3 marks)", """
<ol>
<li>(a) K = eV = p²/2m ⇒ p = √(2meV) ⇒ <b>λ = h/p = h/√(2meV)</b>. With h = 6.63 × 10⁻³⁴ J s, m = 9.11 × 10⁻³¹ kg and e = 1.6 × 10⁻¹⁹ C this is ≈ 1.227/√V nm.</li>
<li>(b) λ = 1.227/√400 = 1.227/20 = <b>0.061 nm</b>.</li>
<li>(c) λ ∝ 1/√(mq). With m<sub>α</sub> = 4m<sub>p</sub> and q<sub>α</sub> = 2q<sub>p</sub>, λ<sub>p</sub>/λ<sub>α</sub> = √(4 × 2) = <b>2√2</b>, about 2.83.</li>
</ol>
<p class="ans">λ = h/√(2meV); 0.061 nm; λ<sub>p</sub> : λ<sub>α</sub> = 2√2 : 1.</p>
"""),
("(a) Write Einstein's photoelectric equation and state the meaning of each term. (b) State three features of the photoelectric effect that wave theory cannot explain, and show how Einstein's picture explains them. (c) Light of wavelength 400 nm falls on caesium (φ₀ = 2.14 eV). Find the maximum kinetic energy of the photoelectrons, the stopping potential and their maximum speed. (5 marks)", """
<ol>
<li>(a) <b>K<sub>max</sub> = hν − φ₀</b>: hν is the energy of the incident photon, φ₀ the work function of the metal and K<sub>max</sub> the maximum kinetic energy of the emitted electrons. <i>(1 mark)</i></li>
<li>(b) <b>K<sub>max</sub> is independent of intensity.</b> It depends only on hν and φ₀; higher intensity brings more photons, not more energetic ones.</li>
<li><b>A threshold frequency exists.</b> One electron absorbs one photon, so emission needs hν &gt; φ₀, that is ν &gt; ν₀ = φ₀/h.</li>
<li><b>Emission is instantaneous.</b> The whole energy of a photon is absorbed by one electron in a single step; there is no slow build-up. <i>(2 marks for the three points)</i></li>
<li>(c) Photon energy = hc/λ = (6.63 × 10⁻³⁴ × 3 × 10⁸)/(400 × 10⁻⁹) = 4.97 × 10⁻¹⁹ J = 3.11 eV. K<sub>max</sub> = 3.11 − 2.14 = <b>0.97 eV</b> (1.55 × 10⁻¹⁹ J), so <b>V₀ = 0.97 V</b>. <i>(1 mark)</i></li>
<li>v<sub>max</sub> = √(2K<sub>max</sub>/m) = √((2 × 1.55 × 10⁻¹⁹)/(9.11 × 10⁻³¹)) = <b>5.8 × 10⁵ m s⁻¹</b>. <i>(1 mark)</i></li>
</ol>
<p class="ans">K<sub>max</sub> = 0.97 eV, V₀ = 0.97 V, v<sub>max</sub> = 5.8 × 10⁵ m s⁻¹.</p>
"""),
("Two metals A and B have threshold frequencies ν₀ and 2ν₀. (a) Sketch the variation of stopping potential with frequency for both on the same axes. (b) What does the slope represent? (c) For light of frequency 3ν₀, find the ratio of the maximum kinetic energies of the photoelectrons from A and B. (3 marks)", """
<ol>
<li>(a) Two <b>parallel</b> straight lines as in Fig. 4, meeting the ν-axis at ν₀ for A and 2ν₀ for B. Dashed extensions below the axis meet the V₀-axis at −hν₀/e and −2hν₀/e.</li>
<li>(b) Slope = <b>h/e</b>, the ratio of two universal constants, so it is the same for both metals.</li>
<li>(c) K<sub>max</sub> = h(ν − threshold). For A: h(3ν₀ − ν₀) = 2hν₀. For B: h(3ν₀ − 2ν₀) = hν₀. Ratio = <b>2 : 1</b>.</li>
</ol>
<p class="ans">Parallel lines of slope h/e; K<sub>A</sub> : K<sub>B</sub> = 2 : 1.</p>
"""),
],
"mistakes": [
("Linking intensity with energy", "“Brighter light gives faster photoelectrons.”", "Brighter light of the same frequency gives more photoelectrons per second. Kₘₐₓ depends only on frequency and the metal."),
("Doubling Kₘₐₓ when ν is doubled", "“Frequency is doubled, so Kₘₐₓ is doubled.”", "Kₘₐₓ = hν − φ₀. When hν doubles and φ₀ stays the same, Kₘₐₓ becomes more than double."),
("Mixing eV and joule", "Kₘₐₓ = 4.97 × 10⁻¹⁹ − 2.14.", "Use one unit throughout: 3.11 eV − 2.14 eV = 0.97 eV. Change to joule before finding speed."),
("Wrong intensity graph", "Curves for three intensities meeting the V-axis at three different points.", "Same frequency means the same −V₀: the curves start together and differ only in saturation current. Different stopping potentials belong to different frequencies."),
("V₀–ν lines with different slopes", "Drawing a steeper line for the metal with the larger work function.", "Slope = h/e for every metal. Draw parallel lines; the larger work function has the larger intercept ν₀."),
("Threshold wavelength confusion", "“Emission occurs only if λ is greater than λ₀.”", "Emission needs ν > ν₀, which means λ < λ₀. The threshold wavelength is the longest one that works."),
("Using λ = 1.227/√V for any particle", "Applying it to a proton or an alpha particle.", "That number is for electrons only. For other particles use λ = h/√(2mqV) with their own m and q."),
],
"revision": [
"Work function φ₀: minimum energy needed by an electron to escape from a metal surface; unit eV.",
"Three types of emission: thermionic (heat), field (about 10⁸ V/m) and photoelectric (light).",
"Hertz (1887) discovered the effect; Hallwachs and Lenard studied it in detail and found a threshold frequency.",
"Alkali metals respond to visible light; zinc, cadmium and magnesium need ultraviolet.",
"Photocurrent ∝ intensity (for ν > ν₀, fixed ν and V).",
"Stopping potential depends on frequency and metal, not on intensity: eV₀ = Kₘₐₓ.",
"Emission is almost instantaneous (about 10⁻⁹ s or less), even in dim light.",
"Wave theory fails on three counts: intensity and Kₘₐₓ, threshold frequency, and no time lag.",
"Einstein (1905): Kₘₐₓ = hν − φ₀ = h(ν − ν₀); one photon is absorbed by one electron.",
"V₀–ν graph: slope h/e, V₀-intercept −φ₀/e, ν-intercept ν₀; parallel lines for all metals.",
"Millikan (1916) measured h from the slope of this graph and confirmed Einstein's equation.",
"Photon: E = hν, p = h/λ, neutral, speed c in vacuum; intensity changes only the number of photons.",
"Photon energy short cut: E(eV) ≈ 1240/λ(nm).",
"In photon–particle collisions energy and momentum are conserved; the number of photons may not be.",
"de Broglie (1924): λ = h/p = h/(mv) = h/√(2mK); independent of charge and nature of the particle.",
"Electron accelerated through V volts: λ ≈ 1.227/√V nm; 100 V gives 0.123 nm.",
],
"practice": [
("chapters/dual-nature-12.html", "Dual Nature & Atoms chapter quiz"),
("cbse-class-12-physics-mock-papers.html", "Class 12 Physics mock papers"),
("notes/class-12/physics/electromagnetic-waves.html", "Related notes: Electromagnetic Waves"),
("virtual-labs/physics/39-wave-motion.html", "Virtual lab: wave motion (wavelength, frequency, speed)"),
("formula-board/", "Formula Board revision cards"),
],
}
