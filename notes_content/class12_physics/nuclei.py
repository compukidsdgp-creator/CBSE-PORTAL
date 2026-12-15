"""Class 12 Physics — Chapter 13: Nuclei (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "nuclei",
"class": "12", "subject": "Physics", "subject_slug": "physics", "number": 13,
"title": "Nuclei",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-15",
"unit": "Unit VIII · Atoms and Nuclei",
"description": "CBSE Class 12 Physics Chapter 13 notes: composition and size of the nucleus, mass defect, binding energy per nucleon curve, nuclear force, fission and fusion — with diagrams, solved numericals and common mistakes.",
"glance": """
<p>The nucleus holds more than 99.9% of an atom's mass in a tiny fraction of its volume. This chapter asks what it is made of, how big it is and what holds it together. The key idea is that a nucleus weighs <b>less</b> than its separate nucleons. This <b>mass defect</b>, through E = mc², gives the <b>binding energy</b>. One graph, binding energy per nucleon against mass number, then explains why both fission and fusion release energy. Units VII and VIII together carry 12 marks.</p>
<ul>
  <li><b>Binding energy curve</b>: draw it, state its features, and use it to explain fission and fusion.</li>
  <li><b>Numericals</b> on mass defect, binding energy per nucleon and Q-value.</li>
  <li><b>R = R₀A<sup>1/3</sup></b> and the proof that nuclear density is the same for all nuclei.</li>
  <li><b>Nuclear force</b>: properties, and the potential energy graph for two nucleons.</li>
  <li><b>Fission and fusion</b>: equations, energy released and why fusion needs a very high temperature.</li>
</ul>
""",
"concepts": [
("How small is the nucleus?", """
<p>Scattering experiments show that the radius of a nucleus is smaller than the radius of its atom by a factor of about <b>10⁴</b>. Its volume is therefore about <b>10⁻¹²</b> times that of the atom, yet it contains more than <b>99.9%</b> of the mass. If an atom were enlarged to the size of a classroom, its nucleus would be about the size of a pinhead. An atom is almost empty.</p>
"""),
("Atomic masses and isotopes", """
<p>The kilogram is far too large a unit for atoms, so we use the <b>atomic mass unit (u)</b>: <b>one-twelfth of the mass of a carbon-12 atom</b>.</p>
<p class="eq">1 u = 1.660539 × 10⁻²⁷ kg</p>
<p>Atomic masses are measured accurately with a <b>mass spectrometer</b>. These measurements show that atoms of one element can have different masses. Atoms of the same element, with the same chemical properties but different masses, are called <b>isotopes</b>. The atomic mass in the periodic table is the <b>weighted average</b> over the natural isotopes. Chlorine has two, of mass 34.98 u (75.4%) and 36.98 u (24.6%):</p>
<p class="eq">(75.4 × 34.98 + 24.6 × 36.98)/100 = 35.47 u</p>
<p>Hydrogen has three isotopes: ordinary hydrogen (1.0078 u, 99.985% of natural hydrogen), <b>deuterium</b> (2.0141 u) and <b>tritium</b> (3.0160 u). The nucleus of the lightest is the <b>proton</b>. Tritium nuclei are unstable; they do not occur naturally and are made in laboratories.</p>
<p class="eq">m<sub>p</sub> = 1.00727 u = 1.67262 × 10⁻²⁷ kg</p>
"""),
("Discovery of the neutron", """
<p>Deuterium and tritium each contain only one proton, yet their masses are nearly two and three times that of hydrogen. So nuclei must also contain <b>neutral</b> matter. In <b>1932 James Chadwick</b> proved this. When beryllium was bombarded with α-particles, it gave out a neutral radiation that could knock protons out of light nuclei such as helium, carbon and nitrogen.</p>
<p>If the radiation were photons, conservation of energy and momentum would require photon energies much higher than those available. Chadwick's solution was that it consists of neutral particles with nearly the mass of a proton: <b>neutrons</b>. He received the 1935 Nobel Prize in Physics.</p>
<p class="eq">m<sub>n</sub> = 1.00866 u = 1.6749 × 10⁻²⁷ kg</p>
<p>A <b>free</b> neutron is unstable: it decays into a proton, an electron and an antineutrino, with a mean life of about 1000 s. Inside a nucleus it can be stable.</p>
"""),
("Composition: Z, N and A", """
<p>Protons and neutrons are together called <b>nucleons</b>.</p>
<ul>
  <li><b>Atomic number Z</b> = number of protons (also the number of electrons in the neutral atom).</li>
  <li><b>Neutron number N</b> = A − Z.</li>
  <li><b>Mass number A</b> = Z + N, the total number of nucleons.</li>
</ul>
<p>The nuclear charge is +Ze. A nuclide is written <sup>A</sup><sub>Z</sub>X. For example, <sup>197</sup><sub>79</sub>Au has 79 protons and 118 neutrons.</p>
<table>
<tr><th>Term</th><th>Same</th><th>Different</th><th>Example</th></tr>
<tr><td><b>Isotopes</b></td><td>Z</td><td>N and A</td><td><sup>1</sup><sub>1</sub>H, <sup>2</sup><sub>1</sub>H, <sup>3</sup><sub>1</sub>H</td></tr>
<tr><td><b>Isobars</b></td><td>A</td><td>Z and N</td><td><sup>3</sup><sub>1</sub>H and <sup>3</sup><sub>2</sub>He</td></tr>
<tr><td><b>Isotones</b></td><td>N</td><td>Z and A</td><td><sup>198</sup><sub>80</sub>Hg and <sup>197</sup><sub>79</sub>Au (N = 118)</td></tr>
</table>
<p>Isotopes have identical electronic structures, because they have the same number of electrons. That is why they behave alike chemically and share one place in the periodic table.</p>
"""),
("Size of the nucleus and nuclear density", """
<p>In Rutherford's analysis, a 5.5 MeV α-particle approaches a gold nucleus to about 4.0 × 10⁻¹⁴ m, so the nucleus must be smaller than this. At higher energies the α-particle comes close enough to feel the short-range nuclear force, and the results depart from Coulomb's law. The distance at which this begins gives the nuclear size. Scattering of fast <b>electrons</b> gives accurate radii. The result is</p>
<p class="eq">R = R₀A<sup>1/3</sup>,  R₀ = 1.2 × 10⁻¹⁵ m = 1.2 fm</p>
<p>So the volume, (4/3)πR³, is proportional to <b>A</b>. If m is the average mass of a nucleon, the nuclear mass is about mA and</p>
<p class="eq">ρ = mA ÷ (4/3)πR₀³A = 3m/(4πR₀³)</p>
<p><b>A cancels.</b> Nuclear density is therefore the same for all nuclei, about <b>2.3 × 10¹⁷ kg m⁻³</b>, just as every drop of a liquid has the same density. Water is only 10³ kg m⁻³. Ordinary matter is so much lighter because atoms are mostly empty. Matter in neutron stars has a density comparable to this.</p>
"""),
("Mass–energy relation", """
<p>Einstein showed that mass is another form of energy:</p>
<p class="eq">E = mc²,  c ≈ 3 × 10⁸ m s⁻¹</p>
<p>One gram of matter is equivalent to 10⁻³ × (3 × 10⁸)² = 9 × 10¹³ J, an enormous amount. In a nuclear reaction the law of conservation of energy holds only if the energy of mass is included. For nuclear work it is convenient to remember</p>
<p class="eq">1 u ≡ 931.5 MeV</p>
"""),
("Mass defect and binding energy", """
<p>We might expect the mass of a nucleus to equal the total mass of its nucleons. It is always <b>less</b>. The difference is the <b>mass defect</b>, where M is the mass of the nucleus:</p>
<p class="eq">ΔM = [Zm<sub>p</sub> + (A − Z)m<sub>n</sub>] − M</p>
<p><b>Standard example, <sup>16</sup><sub>8</sub>O</b> (Fig. 1). Eight protons and eight neutrons have mass 8 × (1.00727 + 1.00866) = 16.12744 u. The <i>atomic</i> mass is 15.99493 u. Removing the mass of 8 electrons (8 × 0.00055 u) gives the <i>nuclear</i> mass, 15.99053 u. So ΔM = 0.13691 u.</p>
<p>The energy equivalent of the missing mass is the <b>binding energy</b>: the energy that must be supplied to break the nucleus into its separate nucleons. It is also the energy released when the nucleons come together.</p>
<p class="eq">E<sub>b</sub> = ΔM c²</p>
<p>For <sup>16</sup>O, E<sub>b</sub> = 0.13691 × 931.5 = <b>127.5 MeV</b>. The total tells us little about stability, because it grows with A. The better measure is the <b>binding energy per nucleon</b>, the average energy needed to remove one nucleon:</p>
<p class="eq">E<sub>bn</sub> = E<sub>b</sub>/A</p>
<p>For <sup>16</sup>O this is 127.5/16 = 7.97 MeV. A larger E<sub>bn</sub> means a more tightly bound, more stable nucleus.</p>
<p><b>Using atomic masses.</b> If the data give the <i>atomic</i> mass, use the mass of the <b>hydrogen atom</b> m<sub>H</sub> in place of m<sub>p</sub>. The Z electrons then cancel: ΔM = Zm<sub>H</sub> + (A − Z)m<sub>n</sub> − M(atom).</p>
"""),
("The binding energy curve", """
<p>The graph of E<sub>bn</sub> against A (Fig. 2) is the most important graph of the chapter. Its main features are:</p>
<ol>
  <li>E<sub>bn</sub> is <b>nearly constant</b>, practically independent of A, for nuclei of middle mass number, <b>30 &lt; A &lt; 170</b>. It has a <b>maximum of about 8.75 MeV at A = 56</b> and is 7.6 MeV at A = 238.</li>
  <li>E<sub>bn</sub> is <b>lower for light nuclei (A &lt; 30) and for heavy nuclei (A &gt; 170)</b>.</li>
</ol>
<p><b>What it tells us</b></p>
<ul>
  <li>The nuclear force is <b>attractive and strong</b> enough to give a binding energy of a few MeV per nucleon.</li>
  <li>The constancy for 30 &lt; A &lt; 170 shows that the force is <b>short-ranged</b>. A nucleon well inside a large nucleus is influenced only by neighbours within the range of the force. Adding more nucleons does not change its binding. This is the <b>saturation</b> property. If every nucleon attracted every other, E<sub>bn</sub> would keep increasing with A.</li>
  <li><b>Fission:</b> a nucleus with A = 240 has a lower E<sub>bn</sub> (about 7.6 MeV) than two nuclei with A = 120 (about 8.5 MeV). If it splits, the nucleons become more tightly bound, so energy is <b>released</b>.</li>
  <li><b>Fusion:</b> when two very light nuclei (A ≤ 10) join, the heavier product has a higher E<sub>bn</sub>. Again the nucleons become more tightly bound and energy is <b>released</b>. This is the energy source of the sun.</li>
</ul>
"""),
("Nuclear force", """
<p>Protons repel one another, and gravity is far too weak to hold them. A different, strong attractive force must bind the nucleus. Its features are:</p>
<ol>
  <li>It is <b>much stronger</b> than the Coulomb force and the gravitational force. It must overcome the repulsion between protons, and it can do so only because it is stronger.</li>
  <li>It is <b>short-ranged</b>: it falls rapidly to zero when nucleons are more than a few femtometres apart. This leads to saturation.</li>
  <li>It is <b>attractive for r greater than about 0.8 fm and strongly repulsive for r less than this</b>. The potential energy of a pair of nucleons is a minimum at r₀ ≈ 0.8 fm (Fig. 3). The repulsive core keeps the nucleus from collapsing.</li>
  <li>It is <b>charge-independent</b>: the neutron–neutron, proton–neutron and proton–proton nuclear forces are approximately the same.</li>
</ol>
<p>Unlike Coulomb's law or Newton's law of gravitation, the nuclear force has no simple mathematical form.</p>
"""),
("A note on radioactivity", """
<p>In 1896 <b>A.H. Becquerel</b> found by accident that a uranium compound gave out radiation that blackened a wrapped photographic plate. <b>Radioactivity</b> is the spontaneous decay of an unstable nucleus. In nature it takes three forms: <b>α-decay</b> (a helium nucleus is emitted), <b>β-decay</b> (electrons or positrons) and <b>γ-decay</b> (high-energy photons). NCERT mentions this briefly, but the 2026–27 CBSE syllabus does not list radioactivity. The decay law and half-life are not needed.</p>
"""),
("Nuclear energy and the Q-value", """
<p>Whenever less tightly bound nuclei change into more tightly bound ones, energy is released. The energy released is the <b>Q-value</b>:</p>
<p class="eq">Q = [mass of reactants − mass of products] c²</p>
<p>Q &gt; 0 means <b>exothermic</b> (energy released); Q &lt; 0 means <b>endothermic</b> (energy must be supplied). Chemical reactions release a few <b>eV</b> per atom, nuclear reactions several <b>MeV</b>: about a million times more. Burning 1 kg of coal gives about 10⁷ J, while fission of 1 kg of uranium gives about <b>10¹⁴ J</b>.</p>
"""),
("Nuclear fission", """
<p><b>Fission</b> is the splitting of a heavy nucleus into two nuclei of intermediate mass, with release of energy. When a neutron strikes <sup>235</sup><sub>92</sub>U, the nucleus captures it and then breaks up (Fig. 4):</p>
<p class="eq"><sup>1</sup><sub>0</sub>n + <sup>235</sup><sub>92</sub>U → <sup>236</sup><sub>92</sub>U → <sup>144</sup><sub>56</sub>Ba + <sup>89</sup><sub>36</sub>Kr + 3 <sup>1</sup><sub>0</sub>n</p>
<p>The same reaction can give other pairs of fragments:</p>
<p class="eq"><sup>1</sup><sub>0</sub>n + <sup>235</sup><sub>92</sub>U → <sup>236</sup><sub>92</sub>U → <sup>133</sup><sub>51</sub>Sb + <sup>99</sup><sub>41</sub>Nb + 4 <sup>1</sup><sub>0</sub>n</p>
<p class="eq"><sup>1</sup><sub>0</sub>n + <sup>235</sup><sub>92</sub>U → <sup>140</sup><sub>54</sub>Xe + <sup>94</sup><sub>38</sub>Sr + 2 <sup>1</sup><sub>0</sub>n</p>
<p><b>Energy released.</b> Let a nucleus with A = 240 split into two fragments with A = 120.</p>
<ul>
  <li>E<sub>bn</sub> for A = 240 is about 7.6 MeV; for A = 120 it is about 8.5 MeV.</li>
  <li>Gain in binding energy per nucleon ≈ 0.9 MeV.</li>
  <li>Total gain = 240 × 0.9 = <b>216 MeV</b>.</li>
</ul>
<p>So Q is of the order of <b>200 MeV per fission</b>. It appears first as the <b>kinetic energy of the fragments and neutrons</b> and is finally transferred to the surroundings as heat. Nuclear reactors use fission to produce electricity. In an atom bomb the fission is <b>uncontrolled</b>.</p>
"""),
("Nuclear fusion", """
<p><b>Fusion</b> is the joining of two light nuclei to form a heavier, more tightly bound nucleus, with release of energy. Examples are:</p>
<p class="eq"><sup>1</sup><sub>1</sub>H + <sup>1</sup><sub>1</sub>H → <sup>2</sup><sub>1</sub>H + e⁺ + ν + 0.42 MeV</p>
<p class="eq"><sup>2</sup><sub>1</sub>H + <sup>2</sup><sub>1</sub>H → <sup>3</sup><sub>2</sub>He + n + 3.27 MeV</p>
<p class="eq"><sup>2</sup><sub>1</sub>H + <sup>2</sup><sub>1</sub>H → <sup>3</sup><sub>1</sub>H + <sup>1</sup><sub>1</sub>H + 4.03 MeV</p>
<p><b>Why is a high temperature needed?</b> The nuclei are positively charged and repel each other. They must come within the range of the nuclear force, so they must have enough kinetic energy to cross this <b>Coulomb barrier</b>. For two protons the barrier is about <b>400 keV</b>. Equating (3/2)kT to this gives T ≈ 3 × 10⁹ K. Fusion produced by raising the temperature until particles have enough kinetic energy to overcome the Coulomb repulsion is called <b>thermonuclear fusion</b>.</p>
<p>The sun's core is only about <b>1.5 × 10⁷ K</b>. Fusion still goes on there because some protons have energies much above the average.</p>
"""),
("Energy of the sun: the proton–proton cycle", """
<p>The sun burns hydrogen into helium in a multi-step process (Fig. 5):</p>
<p class="eq">(i) <sup>1</sup><sub>1</sub>H + <sup>1</sup><sub>1</sub>H → <sup>2</sup><sub>1</sub>H + e⁺ + ν + 0.42 MeV</p>
<p class="eq">(ii) e⁺ + e⁻ → γ + γ + 1.02 MeV</p>
<p class="eq">(iii) <sup>2</sup><sub>1</sub>H + <sup>1</sup><sub>1</sub>H → <sup>3</sup><sub>2</sub>He + γ + 5.49 MeV</p>
<p class="eq">(iv) <sup>3</sup><sub>2</sub>He + <sup>3</sup><sub>2</sub>He → <sup>4</sup><sub>2</sub>He + <sup>1</sup><sub>1</sub>H + <sup>1</sup><sub>1</sub>H + 12.86 MeV</p>
<p>Steps (i) to (iii) must occur <b>twice</b> for step (iv) to occur once. The energy is 2(0.42 + 1.02 + 5.49) + 12.86 = 26.7 MeV, and the net result is</p>
<p class="eq">4 <sup>1</sup><sub>1</sub>H + 2e⁻ → <sup>4</sup><sub>2</sub>He + 2ν + 6γ + 26.7 MeV</p>
<p>The sun is about 5 × 10⁹ years old and has enough hydrogen for roughly another 5 billion years. After that its core will contract and heat up while its outer layers expand, turning it into a <b>red giant</b>.</p>
<p><b>Controlled thermonuclear fusion.</b> A fusion reactor aims to produce steady power by heating the fuel to about 10⁸ K. At this temperature it is a <b>plasma</b>, a mixture of positive ions and electrons. No container can withstand such a temperature, so the challenge is to <b>confine</b> the plasma. Several countries, including India, are developing techniques for this.</p>
"""),
],
"diagrams": [
("mass-defect", "Mass defect of oxygen-16. The bound nucleus has less mass than its 16 separate nucleons; the missing mass is the binding energy.", """
<svg viewBox="0 0 720 330" role="img" aria-labelledby="t-md" xmlns="http://www.w3.org/2000/svg">
<title id="t-md">Mass defect of the oxygen-16 nucleus</title>
<defs><marker id="k-md" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="g-md" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<text x="130" y="30" text-anchor="middle" font-weight="700">separate nucleons</text>
<circle cx="58" cy="66" r="12" fill="#93c5fd" stroke="#374151" stroke-width="1"/>
<circle cx="106" cy="66" r="12" fill="#f87171" stroke="#374151" stroke-width="1"/>
<circle cx="154" cy="66" r="12" fill="#93c5fd" stroke="#374151" stroke-width="1"/>
<circle cx="202" cy="66" r="12" fill="#f87171" stroke="#374151" stroke-width="1"/>
<circle cx="58" cy="108" r="12" fill="#f87171" stroke="#374151" stroke-width="1"/>
<circle cx="106" cy="108" r="12" fill="#93c5fd" stroke="#374151" stroke-width="1"/>
<circle cx="154" cy="108" r="12" fill="#f87171" stroke="#374151" stroke-width="1"/>
<circle cx="202" cy="108" r="12" fill="#93c5fd" stroke="#374151" stroke-width="1"/>
<circle cx="58" cy="150" r="12" fill="#93c5fd" stroke="#374151" stroke-width="1"/>
<circle cx="106" cy="150" r="12" fill="#f87171" stroke="#374151" stroke-width="1"/>
<circle cx="154" cy="150" r="12" fill="#93c5fd" stroke="#374151" stroke-width="1"/>
<circle cx="202" cy="150" r="12" fill="#f87171" stroke="#374151" stroke-width="1"/>
<circle cx="58" cy="192" r="12" fill="#f87171" stroke="#374151" stroke-width="1"/>
<circle cx="106" cy="192" r="12" fill="#93c5fd" stroke="#374151" stroke-width="1"/>
<circle cx="154" cy="192" r="12" fill="#f87171" stroke="#374151" stroke-width="1"/>
<circle cx="202" cy="192" r="12" fill="#93c5fd" stroke="#374151" stroke-width="1"/>
<text x="130" y="228" text-anchor="middle">8 protons + 8 neutrons</text>
<text x="130" y="250" text-anchor="middle" font-weight="700" fill="#dc2626" font-size="17">16.12744 u</text>
<text x="400" y="30" text-anchor="middle" font-weight="700">oxygen-16 nucleus</text>
<circle cx="400" cy="128" r="42" fill="#f3f4f6"/><circle cx="405.3" cy="128.0" r="12" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="393.2" cy="134.2" r="12" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="401.0" cy="116.2" r="12" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="408.5" cy="139.1" r="12" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="384.3" cy="125.2" r="12" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="414.8" cy="118.6" r="12" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="395.0" cy="146.5" r="12" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="390.5" cy="109.8" r="12" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="420.5" cy="135.5" r="12" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="378.6" cy="136.8" r="12" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="410.3" cy="106.0" r="12" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="407.6" cy="152.3" r="12" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="377.1" cy="114.7" r="12" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="426.9" cy="122.1" r="12" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="383.6" cy="151.4" r="12" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="396.2" cy="98.7" r="12" fill="#f87171" stroke="#374151" stroke-width=".8"/>
<text x="400" y="228" text-anchor="middle">same 16 nucleons, bound</text>
<text x="400" y="250" text-anchor="middle" font-weight="700" fill="#dc2626" font-size="17">15.99053 u</text>
<line x1="240.0" y1="128.0" x2="346.0" y2="128.0" stroke="#1f2937" stroke-width="2.2" marker-end="url(#k-md)"/>
<text x="292" y="116" text-anchor="middle" font-size="13">combine</text>
<line x1="452.0" y1="128.0" x2="546.0" y2="128.0" stroke="#15803d" stroke-width="2.2" marker-end="url(#g-md)"/>
<text x="500" y="116" text-anchor="middle" fill="#15803d" font-size="13">released</text>
<text x="628" y="112" text-anchor="middle" font-weight="700" fill="#15803d">energy</text>
<text x="628" y="134" text-anchor="middle" font-weight="700" fill="#15803d" font-size="17">127.5 MeV</text>
<text x="628" y="156" text-anchor="middle" fill="#15803d">= binding energy</text>
<rect x="90" y="276" width="540" height="40" rx="8" fill="#f1f5f9" stroke="#94a3b8"/><text x="360" y="301" text-anchor="middle" font-weight="700">ΔM = 16.12744 − 15.99053 = 0.13691 u;  0.13691 × 931.5 = 127.5 MeV</text>
<circle cx="556" cy="200" r="7" fill="#f87171" stroke="#374151" stroke-width="1"/>
<text x="570" y="205">proton</text>
<circle cx="636" cy="200" r="7" fill="#93c5fd" stroke="#374151" stroke-width="1"/>
<text x="650" y="205">neutron</text>
</g>
</svg>
"""),
("binding-energy-curve", "Binding energy per nucleon against mass number. The shaded part is the nearly constant region. Both fusion of light nuclei and fission of heavy nuclei lead to higher binding energy per nucleon.", """
<svg viewBox="0 0 720 460" role="img" aria-labelledby="t-be" xmlns="http://www.w3.org/2000/svg">
<title id="t-be">Binding energy per nucleon against mass number</title>
<defs><marker id="k-be" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="g-be" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker><marker id="o-be" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#b45309"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<rect x="152.0" y="62" width="336" height="338" fill="#fef9c3" fill-opacity=".7"/><line x1="80.0" y1="400.0" x2="80.0" y2="406.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="80" y="424" text-anchor="middle" font-size="13">0</text>
<line x1="200.0" y1="400.0" x2="200.0" y2="406.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="200" y="424" text-anchor="middle" font-size="13">50</text>
<line x1="320.0" y1="400.0" x2="320.0" y2="406.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="320" y="424" text-anchor="middle" font-size="13">100</text>
<line x1="440.0" y1="400.0" x2="440.0" y2="406.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="440" y="424" text-anchor="middle" font-size="13">150</text>
<line x1="560.0" y1="400.0" x2="560.0" y2="406.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="560" y="424" text-anchor="middle" font-size="13">200</text>
<line x1="680.0" y1="400.0" x2="680.0" y2="406.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="680" y="424" text-anchor="middle" font-size="13">250</text>
<line x1="74.0" y1="400.0" x2="80.0" y2="400.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="68" y="405" text-anchor="end" font-size="13">0</text>
<line x1="74.0" y1="328.0" x2="80.0" y2="328.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="68" y="333" text-anchor="end" font-size="13">2</text>
<line x1="74.0" y1="256.0" x2="80.0" y2="256.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="68" y="261" text-anchor="end" font-size="13">4</text>
<line x1="74.0" y1="184.0" x2="80.0" y2="184.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="68" y="189" text-anchor="end" font-size="13">6</text>
<line x1="74.0" y1="112.0" x2="80.0" y2="112.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="68" y="117" text-anchor="end" font-size="13">8</text>
<line x1="80.0" y1="400.0" x2="704.0" y2="400.0" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-be)"/>
<line x1="80.0" y1="400.0" x2="80.0" y2="40.0" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-be)"/>
<path d="M84.8 360.0 L87.2 298.2 L89.6 145.3 L94.4 208.0 L101.6 167.3 L108.8 123.5 L113.6 130.9 L118.4 112.9 L128.0 110.8 L137.6 102.6 L144.8 100.0 L156.8 94.3 L176.0 92.2 L195.2 88.0 L214.4 83.6 L233.6 85.5 L260.0 86.8 L281.6 86.2 L315.2 89.1 L353.6 93.2 L377.6 96.3 L411.2 97.9 L440.0 103.0 L483.2 107.3 L521.6 111.8 L552.8 115.0 L579.2 116.8 L608.0 122.2 L651.2 127.5" fill="none" stroke="#2563eb" stroke-width="2.4" stroke-linejoin="round"/>
<circle cx="84.8" cy="360.0" r="3.4" fill="#2563eb"/><circle cx="87.2" cy="298.2" r="3.4" fill="#2563eb"/><circle cx="89.6" cy="145.3" r="3.4" fill="#2563eb"/><circle cx="94.4" cy="208.0" r="3.4" fill="#2563eb"/><circle cx="101.6" cy="167.3" r="3.4" fill="#2563eb"/><circle cx="108.8" cy="123.5" r="3.4" fill="#2563eb"/><circle cx="113.6" cy="130.9" r="3.4" fill="#2563eb"/><circle cx="118.4" cy="112.9" r="3.4" fill="#2563eb"/><circle cx="128.0" cy="110.8" r="3.4" fill="#2563eb"/><circle cx="137.6" cy="102.6" r="3.4" fill="#2563eb"/><circle cx="144.8" cy="100.0" r="3.4" fill="#2563eb"/><circle cx="156.8" cy="94.3" r="3.4" fill="#2563eb"/><circle cx="176.0" cy="92.2" r="3.4" fill="#2563eb"/><circle cx="195.2" cy="88.0" r="3.4" fill="#2563eb"/><circle cx="214.4" cy="83.6" r="3.4" fill="#2563eb"/><circle cx="233.6" cy="85.5" r="3.4" fill="#2563eb"/><circle cx="260.0" cy="86.8" r="3.4" fill="#2563eb"/><circle cx="281.6" cy="86.2" r="3.4" fill="#2563eb"/><circle cx="315.2" cy="89.1" r="3.4" fill="#2563eb"/><circle cx="353.6" cy="93.2" r="3.4" fill="#2563eb"/><circle cx="377.6" cy="96.3" r="3.4" fill="#2563eb"/><circle cx="411.2" cy="97.9" r="3.4" fill="#2563eb"/><circle cx="440.0" cy="103.0" r="3.4" fill="#2563eb"/><circle cx="483.2" cy="107.3" r="3.4" fill="#2563eb"/><circle cx="521.6" cy="111.8" r="3.4" fill="#2563eb"/><circle cx="552.8" cy="115.0" r="3.4" fill="#2563eb"/><circle cx="579.2" cy="116.8" r="3.4" fill="#2563eb"/><circle cx="608.0" cy="122.2" r="3.4" fill="#2563eb"/><circle cx="651.2" cy="127.5" r="3.4" fill="#2563eb"/>
<text x="94" y="366" font-weight="700">²H</text>
<text x="96" y="304" font-weight="700">³H</text>
<text x="103" y="220" font-weight="700">⁶Li</text>
<text x="157" y="84" text-anchor="middle" font-weight="700">³²S</text>
<text x="522" y="101" text-anchor="middle" font-weight="700">¹⁸⁴W</text>
<text x="651" y="116" text-anchor="middle" font-weight="700">²³⁸U</text>
<text x="85" y="100" font-weight="700">⁴He</text>
<line x1="93.0" y1="104.0" x2="90.0" y2="140.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="114" y="66" font-weight="700">¹²C</text>
<line x1="124.0" y1="71.0" x2="110.0" y2="119.0" stroke="#6b7280" stroke-width="1.2"/>
<line x1="115.0" y1="135.0" x2="124.0" y2="157.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="119" y="171" font-weight="700">¹⁴N</text>
<line x1="121.0" y1="116.0" x2="152.0" y2="142.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="154" y="152" font-weight="700">¹⁶O</text>
<line x1="214.4" y1="78.6" x2="214.4" y2="68.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="214" y="62" text-anchor="start" font-weight="700">⁵⁶Fe: maximum, about 8.75 MeV</text>
<text x="320" y="134" text-anchor="middle" font-size="13">nearly constant for 30 &lt; A &lt; 170</text>
<line x1="111.2" y1="270.4" x2="176.0" y2="223.6" stroke="#15803d" stroke-width="2.6" marker-end="url(#g-be)"/>
<text x="166" y="274" font-weight="700" fill="#15803d">FUSION of light nuclei</text>
<text x="166" y="292" fill="#15803d">moves up the curve</text>
<line x1="651.2" y1="173.2" x2="521.6" y2="151.6" stroke="#b45309" stroke-width="2.6" marker-end="url(#o-be)"/>
<text x="692" y="202" text-anchor="end" font-weight="700" fill="#b45309">FISSION of a heavy nucleus</text>
<text x="692" y="220" text-anchor="end" fill="#b45309">moves up the curve</text>
<text x="390" y="448" text-anchor="middle">mass number A</text>
<text transform="translate(26,225) rotate(-90)" text-anchor="middle">binding energy per nucleon (MeV)</text>
</g>
</svg>
"""),
("nuclear-potential", "Potential energy of a pair of nucleons against their separation. The force is attractive for r > r₀ and strongly repulsive for r < r₀.", """
<svg viewBox="0 0 660 360" role="img" aria-labelledby="t-pe" xmlns="http://www.w3.org/2000/svg">
<title id="t-pe">Potential energy of a pair of nucleons against their separation</title>
<defs><marker id="k-pe" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="r-pe" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker><marker id="g-pe" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<rect x="90" y="40" width="126.8" height="280" fill="#fee2e2" fill-opacity=".6"/><rect x="216.8" y="40" width="323.2" height="280" fill="#dcfce7" fill-opacity=".6"/><line x1="90.0" y1="180.0" x2="620.0" y2="180.0" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-pe)"/>
<line x1="90.0" y1="325.0" x2="90.0" y2="28.0" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-pe)"/>
<line x1="84.0" y1="50.0" x2="90.0" y2="50.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="78" y="55" text-anchor="end" font-size="13">100</text>
<line x1="84.0" y1="180.0" x2="90.0" y2="180.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="78" y="185" text-anchor="end" font-size="13">0</text>
<line x1="84.0" y1="310.0" x2="90.0" y2="310.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="78" y="315" text-anchor="end" font-size="13">−100</text>
<line x1="240.0" y1="180.0" x2="240.0" y2="186.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="249" y="202" text-anchor="middle" font-size="13">1</text>
<line x1="390.0" y1="180.0" x2="390.0" y2="186.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="390" y="202" text-anchor="middle" font-size="13">2</text>
<line x1="540.0" y1="180.0" x2="540.0" y2="186.0" stroke="#1f2937" stroke-width="1.4"/>
<text x="540" y="202" text-anchor="middle" font-size="13">3</text>
<path d="M178.5 64.4 L180.0 92.4 L181.5 117.8 L183.0 140.6 L184.5 161.3 L186.0 179.8 L187.5 196.5 L189.0 211.4 L190.5 224.8 L192.0 236.7 L193.5 247.3 L195.0 256.7 L196.5 265.0 L198.0 272.2 L199.5 278.6 L201.0 284.1 L202.5 288.8 L204.0 292.8 L205.5 296.2 L207.0 299.1 L208.5 301.3 L210.0 303.1 L211.5 304.5 L213.0 305.5 L214.5 306.1 L216.0 306.4 L217.5 306.4 L219.0 306.1 L220.5 305.6 L222.0 304.9 L223.5 304.0 L225.0 302.9 L226.5 301.7 L228.0 300.3 L229.5 298.9 L231.0 297.3 L232.5 295.6 L234.0 293.9 L235.5 292.1 L237.0 290.2 L238.5 288.3 L240.0 286.4 L241.5 284.4 L243.0 282.4 L244.5 280.4 L246.0 278.4 L247.5 276.4 L249.0 274.3 L250.5 272.3 L252.0 270.3 L253.5 268.3 L255.0 266.3 L256.5 264.3 L258.0 262.4 L259.5 260.5 L261.0 258.5 L262.5 256.7 L264.0 254.8 L265.5 253.0 L267.0 251.2 L268.5 249.4 L270.0 247.7 L271.5 246.0 L273.0 244.3 L274.5 242.6 L276.0 241.0 L277.5 239.5 L279.0 237.9 L280.5 236.4 L282.0 234.9 L283.5 233.5 L285.0 232.1 L286.5 230.7 L288.0 229.3 L289.5 228.0 L291.0 226.7 L292.5 225.5 L294.0 224.2 L295.5 223.0 L297.0 221.9 L298.5 220.7 L300.0 219.6 L301.5 218.6 L303.0 217.5 L304.5 216.5 L306.0 215.5 L307.5 214.5 L309.0 213.6 L310.5 212.6 L312.0 211.7 L313.5 210.9 L315.0 210.0 L316.5 209.2 L318.0 208.4 L319.5 207.6 L321.0 206.8 L322.5 206.1 L324.0 205.4 L325.5 204.7 L327.0 204.0 L328.5 203.4 L330.0 202.7 L331.5 202.1 L333.0 201.5 L334.5 200.9 L336.0 200.3 L337.5 199.8 L339.0 199.2 L340.5 198.7 L342.0 198.2 L343.5 197.7 L345.0 197.2 L346.5 196.7 L348.0 196.3 L349.5 195.9 L351.0 195.4 L352.5 195.0 L354.0 194.6 L355.5 194.2 L357.0 193.8 L358.5 193.5 L360.0 193.1 L361.5 192.7 L363.0 192.4 L364.5 192.1 L366.0 191.8 L367.5 191.4 L369.0 191.1 L370.5 190.9 L372.0 190.6 L373.5 190.3 L375.0 190.0 L376.5 189.8 L378.0 189.5 L379.5 189.3 L381.0 189.0 L382.5 188.8 L384.0 188.6 L385.5 188.3 L387.0 188.1 L388.5 187.9 L390.0 187.7 L391.5 187.5 L393.0 187.3 L394.5 187.2 L396.0 187.0 L397.5 186.8 L399.0 186.6 L400.5 186.5 L402.0 186.3 L403.5 186.2 L405.0 186.0 L406.5 185.9 L408.0 185.7 L409.5 185.6 L411.0 185.5 L412.5 185.3 L414.0 185.2 L415.5 185.1 L417.0 185.0 L418.5 184.8 L420.0 184.7 L421.5 184.6 L423.0 184.5 L424.5 184.4 L426.0 184.3 L427.5 184.2 L429.0 184.1 L430.5 184.0 L432.0 183.9 L433.5 183.8 L435.0 183.7 L436.5 183.7 L438.0 183.6 L439.5 183.5 L441.0 183.4 L442.5 183.4 L444.0 183.3 L445.5 183.2 L447.0 183.1 L448.5 183.1 L450.0 183.0 L451.5 182.9 L453.0 182.9 L454.5 182.8 L456.0 182.8 L457.5 182.7 L459.0 182.7 L460.5 182.6 L462.0 182.5 L463.5 182.5 L465.0 182.4 L466.5 182.4 L468.0 182.3 L469.5 182.3 L471.0 182.3 L472.5 182.2 L474.0 182.2 L475.5 182.1 L477.0 182.1 L478.5 182.0 L480.0 182.0 L481.5 182.0 L483.0 181.9 L484.5 181.9 L486.0 181.9 L487.5 181.8 L489.0 181.8 L490.5 181.8 L492.0 181.7 L493.5 181.7 L495.0 181.7 L496.5 181.6 L498.0 181.6 L499.5 181.6 L501.0 181.6 L502.5 181.5 L504.0 181.5 L505.5 181.5 L507.0 181.5 L508.5 181.4 L510.0 181.4 L511.5 181.4 L513.0 181.4 L514.5 181.3 L516.0 181.3 L517.5 181.3 L519.0 181.3 L520.5 181.3 L522.0 181.2 L523.5 181.2 L525.0 181.2 L526.5 181.2 L528.0 181.2 L529.5 181.1 L531.0 181.1 L532.5 181.1 L534.0 181.1 L535.5 181.1 L537.0 181.1 L538.5 181.0 L540.0 181.0 L541.5 181.0 L543.0 181.0 L544.5 181.0 L546.0 181.0 L547.5 180.9 L549.0 180.9 L550.5 180.9 L552.0 180.9 L553.5 180.9 L555.0 180.9 L556.5 180.9 L558.0 180.9 L559.5 180.8 L561.0 180.8 L562.5 180.8 L564.0 180.8 L565.5 180.8 L567.0 180.8 L568.5 180.8 L570.0 180.8 L571.5 180.8 L573.0 180.7 L574.5 180.7 L576.0 180.7 L577.5 180.7 L579.0 180.7 L580.5 180.7 L582.0 180.7 L583.5 180.7 L585.0 180.7 L586.5 180.7 L588.0 180.7 L589.5 180.6 L591.0 180.6 L592.5 180.6 L594.0 180.6 L595.5 180.6 L597.0 180.6 L598.5 180.6 L600.0 180.6" fill="none" stroke="#2563eb" stroke-width="2.8" stroke-linejoin="round"/>
<line x1="216.8" y1="304.4" x2="216.8" y2="172.0" stroke="#6b7280" stroke-width="1.2" stroke-dasharray="4 4"/>
<text x="211" y="172" text-anchor="end" font-weight="700">r₀</text>
<text x="98" y="56" font-weight="700" fill="#dc2626">repulsive</text>
<text x="98" y="74" fill="#dc2626">r &lt; r₀</text>
<text x="335" y="56" font-weight="700" fill="#15803d">attractive</text>
<text x="335" y="74" fill="#15803d">r &gt; r₀</text>
<line x1="220.8" y1="307.4" x2="276.0" y2="326.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="281" y="334">minimum at r₀ ≈ 0.8 fm: most stable separation</text>
<text x="395" y="140" font-size="13">almost zero beyond a few fm</text>
<line x1="490.0" y1="146.0" x2="517.5" y2="176.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="612" y="202" text-anchor="end" font-weight="700">r (fm)</text>
<text transform="translate(28,180) rotate(-90)" text-anchor="middle">potential energy (MeV)</text>
</g>
</svg>
"""),
("fission", "Fission of uranium-235 by a neutron (schematic; red circles are protons, blue circles are neutrons, not all nucleons are drawn).", """
<svg viewBox="0 0 740 350" role="img" aria-labelledby="t-fi" xmlns="http://www.w3.org/2000/svg">
<title id="t-fi">Fission of uranium-235 by a neutron</title>
<defs><marker id="k-fi" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker><marker id="r-fi" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#dc2626"/></marker><marker id="g-fi" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#15803d"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<circle cx="34" cy="160" r="8" fill="#93c5fd" stroke="#374151" stroke-width="1"/>
<line x1="46.0" y1="160.0" x2="94.0" y2="160.0" stroke="#1f2937" stroke-width="2" marker-end="url(#k-fi)"/>
<text x="14" y="134" font-size="13">slow neutron</text>
<circle cx="146" cy="160" r="44" fill="#f3f4f6"/><circle cx="149.4" cy="160.0" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="141.7" cy="164.0" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="146.7" cy="152.5" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="151.4" cy="167.1" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="136.0" cy="158.2" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="155.5" cy="154.0" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="142.8" cy="171.8" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="140.0" cy="148.4" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="159.1" cy="164.8" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="132.4" cy="165.6" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="152.6" cy="146.0" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="150.8" cy="175.5" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="131.4" cy="151.5" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="163.1" cy="156.2" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="135.5" cy="174.9" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="143.6" cy="141.4" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="160.8" cy="172.5" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="126.0" cy="160.8" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="160.6" cy="145.5" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="145.0" cy="181.1" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="132.1" cy="143.4" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="168.0" cy="163.0" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="127.4" cy="172.9" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="151.1" cy="137.4" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="157.8" cy="180.5" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="123.0" cy="152.7" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="168.3" cy="149.7" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="136.3" cy="183.1" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="137.4" cy="136.0" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="169.0" cy="172.1" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="120.5" cy="166.7" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="160.5" cy="137.5" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="150.6" cy="186.8" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="124.1" cy="143.1" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="174.0" cy="157.7" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="126.7" cy="180.9" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="146.1" cy="131.1" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="165.7" cy="181.7" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="116.5" cy="157.3" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="169.9" cy="141.9" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="140.6" cy="189.9" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="129.6" cy="134.0" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="176.0" cy="168.2" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="118.0" cy="174.4" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="157.1" cy="130.1" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="158.1" cy="189.8" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="116.6" cy="146.1" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="177.5" cy="150.3" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="129.2" cy="188.7" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="138.9" cy="127.1" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="173.7" cy="179.7" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="112.0" cy="164.2" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="168.4" cy="133.6" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="147.3" cy="194.9" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="121.2" cy="134.9" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="181.5" cy="161.8" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="118.3" cy="182.9" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="151.0" cy="124.1" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="166.7" cy="190.1" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="110.1" cy="151.7" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/>
<text x="146" y="232" text-anchor="middle" font-weight="700">²³⁵₉₂U</text>
<line x1="198.0" y1="160.0" x2="236.0" y2="160.0" stroke="#1f2937" stroke-width="2" marker-end="url(#k-fi)"/>
<g transform="translate(296,160) scale(1.28,.86)"><circle cx="0" cy="0" r="44" fill="#f3f4f6"/><circle cx="3.4" cy="0.0" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="-4.3" cy="4.0" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="0.7" cy="-7.5" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="5.4" cy="7.1" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="-10.0" cy="-1.8" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="9.5" cy="-6.0" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="-3.2" cy="11.8" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="-6.0" cy="-11.6" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="13.1" cy="4.8" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="-13.6" cy="5.6" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="6.6" cy="-14.0" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="4.8" cy="15.5" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="-14.6" cy="-8.5" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="17.1" cy="-3.8" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="-10.5" cy="14.9" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="-2.4" cy="-18.6" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="14.8" cy="12.5" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="-20.0" cy="0.8" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="14.6" cy="-14.5" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="-1.0" cy="21.1" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="-13.9" cy="-16.6" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="22.0" cy="3.0" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="-18.6" cy="12.9" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="5.1" cy="-22.6" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="11.8" cy="20.5" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="-23.0" cy="-7.3" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="22.3" cy="-10.3" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="-9.7" cy="23.1" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="-8.6" cy="-24.0" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="23.0" cy="12.1" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="-25.5" cy="6.7" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="14.5" cy="-22.5" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="4.6" cy="26.8" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="-21.9" cy="-16.9" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="28.0" cy="-2.3" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="-19.3" cy="20.9" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="0.1" cy="-28.9" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="19.7" cy="21.7" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="-29.5" cy="-2.7" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="23.9" cy="-18.1" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="-5.4" cy="29.9" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="-16.4" cy="-26.0" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="30.0" cy="8.2" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="-28.0" cy="14.4" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="11.1" cy="-29.9" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="12.1" cy="29.8" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="-29.4" cy="-13.9" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="31.5" cy="-9.7" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="-16.8" cy="28.7" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="-7.1" cy="-32.9" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="27.7" cy="19.7" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="-34.0" cy="4.2" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="22.4" cy="-26.4" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="1.3" cy="34.9" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="-24.8" cy="-25.1" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="35.5" cy="1.8" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="-27.7" cy="22.9" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="5.0" cy="-35.9" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="20.7" cy="30.1" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="-35.9" cy="-8.3" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/>
</g><text x="296" y="232" text-anchor="middle" font-weight="700">²³⁶₉₂U</text>
<text x="296" y="252" text-anchor="middle" font-size="13">(intermediate)</text>
<line x1="360.0" y1="140.0" x2="424.0" y2="104.0" stroke="#1f2937" stroke-width="2" marker-end="url(#k-fi)"/>
<line x1="360.0" y1="180.0" x2="424.0" y2="228.0" stroke="#1f2937" stroke-width="2" marker-end="url(#k-fi)"/>
<circle cx="466" cy="86" r="36" fill="#f3f4f6"/><circle cx="469.2" cy="86.0" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="461.9" cy="89.8" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="466.6" cy="78.8" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="471.2" cy="92.8" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="456.4" cy="84.3" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="475.1" cy="80.2" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="463.0" cy="97.3" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="460.2" cy="74.9" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="478.6" cy="90.6" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="452.9" cy="91.4" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="472.3" cy="72.5" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="470.7" cy="100.8" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="452.0" cy="77.9" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="482.5" cy="82.4" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="456.0" cy="100.3" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="463.7" cy="68.1" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="480.2" cy="98.0" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="446.8" cy="86.8" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="480.0" cy="72.1" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="465.1" cy="106.2" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="452.7" cy="70.1" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="487.1" cy="88.8" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="448.1" cy="98.4" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="470.9" cy="64.3" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="477.3" cy="105.7" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="443.9" cy="79.0" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="487.4" cy="76.1" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="456.7" cy="108.2" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="457.7" cy="63.0" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="488.0" cy="97.6" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="441.5" cy="92.5" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="479.9" cy="64.4" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="470.4" cy="111.8" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="445.0" cy="69.8" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="492.8" cy="83.8" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="447.4" cy="106.1" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="466.1" cy="58.3" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="484.9" cy="106.8" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="437.7" cy="83.4" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="489.0" cy="68.6" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/>
<text x="466" y="144" text-anchor="middle" font-weight="700">¹⁴⁴₅₆Ba</text>
<circle cx="466" cy="250" r="30" fill="#f3f4f6"/><circle cx="469.2" cy="250.0" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="461.9" cy="253.7" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="466.6" cy="242.9" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="471.1" cy="256.7" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="456.6" cy="248.3" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="474.9" cy="244.3" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="463.0" cy="261.1" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="460.3" cy="239.0" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="478.4" cy="254.5" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="453.1" cy="255.3" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="472.2" cy="236.8" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="470.6" cy="264.6" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="452.2" cy="242.0" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="482.2" cy="246.4" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="456.1" cy="264.1" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="463.7" cy="232.4" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="480.0" cy="261.8" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="447.1" cy="250.8" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="479.8" cy="236.3" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="465.1" cy="269.9" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="452.9" cy="234.3" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="486.7" cy="252.8" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="448.4" cy="262.2" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/><circle cx="470.8" cy="228.7" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="477.1" cy="269.4" r="7" fill="#93c5fd" stroke="#374151" stroke-width=".8"/><circle cx="444.3" cy="243.1" r="7" fill="#f87171" stroke="#374151" stroke-width=".8"/>
<text x="466" y="302" text-anchor="middle" font-weight="700">⁸⁹₃₆Kr</text>
<line x1="372.0" y1="160.0" x2="520.0" y2="160.0" stroke="#1f2937" stroke-width="1.4"/>
<line x1="520.0" y1="160.0" x2="572.0" y2="124.0" stroke="#1f2937" stroke-width="1.6" marker-end="url(#k-fi)"/>
<circle cx="584" cy="124" r="8" fill="#93c5fd" stroke="#374151" stroke-width="1"/>
<line x1="520.0" y1="160.0" x2="572.0" y2="160.0" stroke="#1f2937" stroke-width="1.6" marker-end="url(#k-fi)"/>
<circle cx="584" cy="160" r="8" fill="#93c5fd" stroke="#374151" stroke-width="1"/>
<line x1="520.0" y1="160.0" x2="572.0" y2="196.0" stroke="#1f2937" stroke-width="1.6" marker-end="url(#k-fi)"/>
<circle cx="584" cy="196" r="8" fill="#93c5fd" stroke="#374151" stroke-width="1"/>
<text x="602" y="155" font-weight="700">3 neutrons</text>
<text x="602" y="173">(fast)</text>
<text x="528" y="66" font-weight="700" fill="#15803d">fragments fly apart:</text>
<text x="528" y="84" fill="#15803d">energy appears first as</text>
<text x="528" y="102" fill="#15803d">their kinetic energy</text>
<text x="528" y="262" font-weight="700" fill="#dc2626" font-size="17">Q ≈ 200 MeV</text>
<text x="528" y="282" fill="#dc2626">per fission</text>
<text x="20" y="336" font-weight="700">Check A: 235 + 1 = 144 + 89 + 3 × 1</text>
<text x="400" y="336" font-weight="700">Check Z: 92 + 0 = 56 + 36 + 0</text>
</g>
</svg>
"""),
("pp-cycle", "The proton–proton cycle in the sun. Steps 1 to 3 happen twice so that two ³He nuclei are available for step 4.", """
<svg viewBox="0 0 740 470" role="img" aria-labelledby="t-pp" xmlns="http://www.w3.org/2000/svg">
<title id="t-pp">Proton-proton cycle of fusion in the sun</title>
<defs><marker id="k-pp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="#1f2937"/></marker></defs>
<g font-family="Inter,Segoe UI,sans-serif" font-size="14" fill="#1f2937">
<circle cx="166" cy="62" r="11" fill="#f87171" stroke="#374151" stroke-width="1"/>
<circle cx="234" cy="62" r="11" fill="#f87171" stroke="#374151" stroke-width="1"/>
<text x="166" y="40" text-anchor="middle" font-weight="700">¹H</text>
<text x="234" y="40" text-anchor="middle" font-weight="700">¹H</text>
<line x1="172.0" y1="76.0" x2="192.0" y2="128.0" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-pp)"/>
<line x1="228.0" y1="76.0" x2="208.0" y2="128.0" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-pp)"/>
<circle cx="191" cy="146" r="11" fill="#f87171" stroke="#374151" stroke-width="1"/>
<circle cx="209" cy="146" r="11" fill="#93c5fd" stroke="#374151" stroke-width="1"/>
<text x="170" y="151" text-anchor="end" font-weight="700">²H</text>
<line x1="200.0" y1="160.0" x2="200.0" y2="232.0" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-pp)"/>
<circle cx="278" cy="176" r="11" fill="#f87171" stroke="#374151" stroke-width="1"/>
<text x="296" y="181" font-weight="700">¹H</text>
<line x1="268.0" y1="184.0" x2="212.0" y2="236.0" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-pp)"/>
<circle cx="191" cy="260" r="11" fill="#f87171" stroke="#374151" stroke-width="1"/>
<circle cx="209" cy="260" r="11" fill="#93c5fd" stroke="#374151" stroke-width="1"/>
<circle cx="200" cy="245" r="11" fill="#f87171" stroke="#374151" stroke-width="1"/>
<text x="170" y="259" text-anchor="end" font-weight="700">³He</text>
<circle cx="446" cy="62" r="11" fill="#f87171" stroke="#374151" stroke-width="1"/>
<circle cx="514" cy="62" r="11" fill="#f87171" stroke="#374151" stroke-width="1"/>
<text x="446" y="40" text-anchor="middle" font-weight="700">¹H</text>
<text x="514" y="40" text-anchor="middle" font-weight="700">¹H</text>
<line x1="452.0" y1="76.0" x2="472.0" y2="128.0" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-pp)"/>
<line x1="508.0" y1="76.0" x2="488.0" y2="128.0" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-pp)"/>
<circle cx="471" cy="146" r="11" fill="#f87171" stroke="#374151" stroke-width="1"/>
<circle cx="489" cy="146" r="11" fill="#93c5fd" stroke="#374151" stroke-width="1"/>
<text x="450" y="151" text-anchor="end" font-weight="700">²H</text>
<line x1="480.0" y1="160.0" x2="480.0" y2="232.0" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-pp)"/>
<circle cx="558" cy="176" r="11" fill="#f87171" stroke="#374151" stroke-width="1"/>
<text x="576" y="181" font-weight="700">¹H</text>
<line x1="548.0" y1="184.0" x2="492.0" y2="236.0" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-pp)"/>
<circle cx="471" cy="260" r="11" fill="#f87171" stroke="#374151" stroke-width="1"/>
<circle cx="489" cy="260" r="11" fill="#93c5fd" stroke="#374151" stroke-width="1"/>
<circle cx="480" cy="245" r="11" fill="#f87171" stroke="#374151" stroke-width="1"/>
<text x="450" y="259" text-anchor="end" font-weight="700">³He</text>
<line x1="212.0" y1="272.0" x2="318.0" y2="342.0" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-pp)"/>
<line x1="468.0" y1="272.0" x2="362.0" y2="342.0" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-pp)"/>
<circle cx="331" cy="353" r="11" fill="#f87171" stroke="#374151" stroke-width="1"/>
<circle cx="349" cy="353" r="11" fill="#93c5fd" stroke="#374151" stroke-width="1"/>
<circle cx="331" cy="371" r="11" fill="#93c5fd" stroke="#374151" stroke-width="1"/>
<circle cx="349" cy="371" r="11" fill="#f87171" stroke="#374151" stroke-width="1"/>
<text x="340" y="406" text-anchor="middle" font-weight="700">⁴He</text>
<line x1="316.0" y1="368.0" x2="262.0" y2="384.0" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-pp)"/>
<circle cx="248" cy="388" r="11" fill="#f87171" stroke="#374151" stroke-width="1"/>
<text x="230" y="393" text-anchor="end" font-weight="700">¹H</text>
<line x1="364.0" y1="368.0" x2="418.0" y2="384.0" stroke="#1f2937" stroke-width="1.8" marker-end="url(#k-pp)"/>
<circle cx="432" cy="388" r="11" fill="#f87171" stroke="#374151" stroke-width="1"/>
<text x="450" y="393" font-weight="700">¹H</text>
<text x="20" y="66" font-weight="700" fill="#2563eb">Step 1</text>
<text x="20" y="84" font-size="13">(twice)</text>
<text x="20" y="206" font-weight="700" fill="#2563eb">Step 3</text>
<text x="20" y="224" font-size="13">(twice)</text>
<text x="20" y="336" font-weight="700" fill="#2563eb">Step 4</text>
<text x="20" y="354" font-size="13">(once)</text>
<text x="596" y="96" font-size="13">e⁺ + ν released</text>
<text x="596" y="114" font-size="13">Step 2: e⁺ meets e⁻,</text>
<text x="596" y="132" font-size="13">giving two γ-rays</text>
<line x1="592.0" y1="92.0" x2="500.0" y2="104.0" stroke="#6b7280" stroke-width="1.2"/>
<text x="596" y="222" font-size="13">γ-ray released</text>
<line x1="592.0" y1="218.0" x2="490.0" y2="208.0" stroke="#6b7280" stroke-width="1.2"/>
<circle cx="590" cy="326" r="8" fill="#f87171" stroke="#374151" stroke-width="1"/>
<text x="606" y="331">proton</text>
<circle cx="590" cy="352" r="8" fill="#93c5fd" stroke="#374151" stroke-width="1"/>
<text x="606" y="357">neutron</text>
<rect x="130" y="424" width="480" height="36" rx="8" fill="#f1f5f9" stroke="#94a3b8"/><text x="370" y="447" text-anchor="middle" font-weight="700">Net: 4 ¹H + 2e⁻ → ⁴He + 2ν + 6γ + 26.7 MeV</text>
</g>
</svg>
"""),
],
"formulas": [
("Mass number", "A = Z + N", "¹⁹⁷₇₉Au: N = 197 − 79 = 118"),
("Nuclear radius", "R = R₀A^(1/3), R₀ = 1.2 fm", "A = 64 ⇒ R = 1.2 × 4 = 4.8 fm"),
("Nuclear density", "ρ = 3m/(4πR₀³)", "≈ 2.3 × 10¹⁷ kg m⁻³ for every nucleus"),
("Mass–energy relation", "E = mc²", "1 u ≡ 931.5 MeV; 1 g ≡ 9 × 10¹³ J"),
("Mass defect (nuclear mass)", "ΔM = Zmₚ + (A − Z)mₙ − M", "¹⁶O: ΔM = 0.13691 u"),
("Mass defect (atomic mass)", "ΔM = Zm(¹H atom) + (A − Z)mₙ − M(atom)", "electron masses cancel"),
("Binding energy", "B.E. = ΔM c²", "¹⁶O: 0.13691 × 931.5 = 127.5 MeV"),
("Binding energy per nucleon", "B.E. per nucleon = ΔM c²/A", "¹⁶O: 127.5/16 = 7.97 MeV"),
("Q-value", "Q = (m reactants − m products)c²", "Q > 0 exothermic; Q < 0 endothermic"),
("Q from binding energies", "Q = B.E.(products) − B.E.(reactants)", "240 × (8.5 − 7.6) = 216 MeV"),
("Number of nuclei in mass m", "N = (m/M) × 6.022 × 10²³", "1 kg of ²³⁵U ⇒ 2.56 × 10²⁴ nuclei"),
],
"worked": [
("Calculate the binding energy per nucleon of ⁵⁶₂₆Fe. Given: atomic mass of ⁵⁶Fe = 55.934939 u, mass of hydrogen atom = 1.007825 u, mₙ = 1.008665 u, 1 u = 931.5 MeV/c². (3 marks)", """
<ol>
<li>Z = 26, N = 56 − 26 = 30. The data are <b>atomic</b> masses, so use m<sub>H</sub>; the electron masses cancel.</li>
<li>Mass of separate particles = 26 × 1.007825 + 30 × 1.008665 = 26.203450 + 30.259950 = 56.463400 u.</li>
<li>ΔM = 56.463400 − 55.934939 = <b>0.528461 u</b>.</li>
<li>E<sub>b</sub> = 0.528461 × 931.5 = <b>492.26 MeV</b>.</li>
<li>E<sub>bn</sub> = 492.26/56 = <b>8.79 MeV per nucleon</b>.</li>
</ol>
<p class="ans">8.79 MeV per nucleon. This lies at the top of the binding energy curve, so iron is among the most stable nuclei.</p>
"""),
("(a) Show that the density of nuclear matter is independent of mass number. (b) Find the ratio of the nuclear radii of ¹⁹⁷₇₉Au and ¹⁰⁷₄₇Ag. (c) What is the ratio of their nuclear densities? (3 marks)", """
<ol>
<li>(a) Let m be the average mass of a nucleon. Mass of the nucleus ≈ mA.</li>
<li>Volume = (4/3)πR³ = (4/3)π(R₀A<sup>1/3</sup>)³ = (4/3)πR₀³A.</li>
<li>Density ρ = mA ÷ (4/3)πR₀³A = <b>3m/(4πR₀³)</b>. A cancels, so ρ does not depend on A.</li>
<li>(b) R(Au)/R(Ag) = (197/107)<sup>1/3</sup> = (1.841)<sup>1/3</sup> = <b>1.23</b>.</li>
<li>(c) Nuclear density is the same for all nuclei: <b>1 : 1</b>.</li>
</ol>
<p class="ans">ρ = 3m/(4πR₀³); 1.23; 1 : 1.</p>
"""),
("Draw a graph of the potential energy of a pair of nucleons against their separation. Mark the attractive and repulsive regions. State two conclusions about the nuclear force from it. (3 marks)", """
<ol>
<li>Draw the curve of Fig. 3: very high and positive at small r, falling steeply to a minimum (about −100 MeV) at r₀ ≈ 0.8 fm, then rising towards zero by about 3 fm. <i>(1 mark)</i></li>
<li>Mark <b>r &lt; r₀ repulsive</b> and <b>r &gt; r₀ attractive</b>. <i>(1 mark)</i></li>
<li>Conclusions <i>(½ + ½ mark)</i>: the nuclear force is <b>short-ranged</b>, since the potential energy is almost zero beyond a few femtometres; it is <b>attractive beyond r₀ but strongly repulsive at smaller separations</b>.</li>
</ol>
<p class="ans">The force is F = −dU/dr. It is zero at r₀, where the potential energy is a minimum, and not where the curve cuts the r-axis.</p>
"""),
("(a) Draw the graph of binding energy per nucleon against mass number and state its two main features. (b) Why is it nearly constant for 30 < A < 170? (c) Use the graph to explain the release of energy in fission and in fusion. (5 marks)", """
<ol>
<li>(a) Draw the curve of Fig. 2 with both axes labelled, a sharp rise for light nuclei with a peak at <sup>4</sup>He, a broad maximum near A = 56 and a slow fall to <sup>238</sup>U. <i>(1 mark)</i></li>
<li>Features: nearly constant for 30 &lt; A &lt; 170, with a maximum of about 8.75 MeV at A = 56; lower for both light (A &lt; 30) and heavy (A &gt; 170) nuclei. <i>(1 mark)</i></li>
<li>(b) The nuclear force is <b>short-ranged</b>. A nucleon interacts only with its near neighbours, so in a large enough nucleus adding more nucleons does not change the binding of one inside. The force is <b>saturated</b>. <i>(1 mark)</i></li>
<li>(c) <b>Fission:</b> E<sub>bn</sub> is about 7.6 MeV for A = 240 and about 8.5 MeV for A = 120. When the heavy nucleus splits, the nucleons become more tightly bound. Energy released ≈ 240 × 0.9 = 216 MeV. <i>(1 mark)</i></li>
<li><b>Fusion:</b> very light nuclei have low E<sub>bn</sub>. When two of them join, the product has a higher E<sub>bn</sub>, so energy is released. <i>(1 mark)</i></li>
</ol>
<p class="ans">In both cases the products have more binding energy, so less mass; the lost mass appears as energy.</p>
"""),
("Find the Q-value of each reaction and state whether it is exothermic or endothermic: (a) ¹H + ³H → ²H + ²H; (b) ¹²C + ¹²C → ²⁰Ne + ⁴He. Atomic masses: ¹H 1.007825 u, ²H 2.014102 u, ³H 3.016049 u, ¹²C 12.000000 u, ²⁰Ne 19.992439 u, ⁴He 4.002603 u. (3 marks)", """
<ol>
<li>Q = [m(reactants) − m(products)] × 931.5 MeV. The number of electrons is the same on both sides, so atomic masses can be used directly.</li>
<li>(a) Reactants: 1.007825 + 3.016049 = 4.023874 u. Products: 2 × 2.014102 = 4.028204 u.</li>
<li>Q = −0.004330 × 931.5 = <b>−4.03 MeV</b>: <b>endothermic</b>.</li>
<li>(b) Reactants: 24.000000 u. Products: 19.992439 + 4.002603 = 23.995042 u.</li>
<li>Q = +0.004958 × 931.5 = <b>+4.62 MeV</b>: <b>exothermic</b>.</li>
</ol>
<p class="ans">(a) −4.03 MeV, endothermic; (b) +4.62 MeV, exothermic.</p>
"""),
("The average energy released per fission of ²³⁹₉₄Pu is 180 MeV. How much energy, in MeV and in joules, is released if all the atoms in 1 kg of pure ²³⁹Pu undergo fission? (3 marks)", """
<ol>
<li>Number of atoms in 1 kg = (1000/239) × 6.022 × 10²³ = <b>2.52 × 10²⁴</b>.</li>
<li>Energy = 2.52 × 10²⁴ × 180 = <b>4.54 × 10²⁶ MeV</b>.</li>
<li>In joules: 4.54 × 10²⁶ × 1.6 × 10⁻¹³ = <b>7.3 × 10¹³ J</b>.</li>
</ol>
<p class="ans">4.54 × 10²⁶ MeV ≈ 7.3 × 10¹³ J. Burning 1 kg of coal gives only about 10⁷ J.</p>
"""),
("Why must two nuclei be at a very high temperature to fuse? Calculate the height of the potential barrier for a head-on collision of two deuterons, taking each as a sphere of radius 2.0 fm. (3 marks)", """
<ol>
<li>Both nuclei are positively charged, so they repel. Only at a very high temperature do they have enough kinetic energy to overcome this Coulomb barrier and come within the range of the nuclear force. <i>(1 mark)</i></li>
<li>When the spheres just touch, the distance between their centres is r = 2.0 + 2.0 = 4.0 fm = 4.0 × 10⁻¹⁵ m.</li>
<li>U = (1/4πε₀)e²/r = (9 × 10⁹ × (1.6 × 10⁻¹⁹)²)/(4.0 × 10⁻¹⁵) = 5.76 × 10⁻¹⁴ J.</li>
<li>U = (5.76 × 10⁻¹⁴)/(1.6 × 10⁻¹⁶) = <b>360 keV</b>.</li>
</ol>
<p class="ans">The barrier is 360 keV. If the deuterons approach with equal speeds, each needs at least 180 keV.</p>
"""),
("How long can a 100 W lamp be kept glowing by the fusion of 2.0 kg of deuterium? Take the reaction as ²₁H + ²₁H → ³₂He + n + 3.27 MeV. (3 marks)", """
<ol>
<li>Number of deuterium nuclei = (2000/2) × 6.022 × 10²³ = 6.022 × 10²⁶.</li>
<li><b>Two</b> nuclei are used in each reaction, so the number of reactions = 3.011 × 10²⁶.</li>
<li>Energy = 3.011 × 10²⁶ × 3.27 × 1.6 × 10⁻¹³ = <b>1.58 × 10¹⁴ J</b>.</li>
<li>t = E/P = (1.58 × 10¹⁴)/100 = 1.58 × 10¹² s.</li>
<li>In years: (1.58 × 10¹²)/(3.15 × 10⁷) ≈ <b>5 × 10⁴ years</b>.</li>
</ol>
<p class="ans">About 50,000 years.</p>
"""),
],
"mistakes": [
("Mixing atomic and nuclear masses", "Using mₚ with the atomic mass of the nuclide and ignoring the electrons.", "With atomic masses use the mass of the hydrogen atom, or subtract Z electron masses first. If the question gives only mₚ and no electron mass, use the given mass as it stands and say so."),
("Mass defect with the wrong sign", "“A nucleus is heavier than its nucleons.”", "The nucleus is lighter. ΔM = (mass of nucleons) − (mass of nucleus), which is positive."),
("Judging stability by total binding energy", "“²³⁸U is more stable than ⁵⁶Fe because its binding energy is larger.”", "Compare binding energy per nucleon: 8.79 MeV for ⁵⁶Fe, about 7.6 MeV for ²³⁸U. Iron is more stable."),
("Density said to increase with A", "“Heavier nuclei are denser.”", "R³ ∝ A, so volume ∝ A and density is the same for all nuclei, about 2.3 × 10¹⁷ kg m⁻³."),
("Force zero at the wrong point", "“The nuclear force is zero where the potential energy is zero.”", "The force is zero at r₀, where the potential energy is a minimum."),
("Forgetting two nuclei per fusion", "Energy = (number of deuterons) × 3.27 MeV.", "Each reaction uses two deuterons: energy = (number of deuterons ÷ 2) × 3.27 MeV."),
("Unbalanced fission equation", "n + ²³⁵U → ¹⁴⁴Ba + ⁸⁹Kr + 2n", "Balance A and Z: 236 = 144 + 89 + 3, so three neutrons are released."),
],
"revision": [
"1 u = one-twelfth of the mass of a ¹²C atom = 1.66 × 10⁻²⁷ kg ≡ 931.5 MeV.",
"Isotopes: same Z. Isobars: same A. Isotones: same N.",
"Chadwick discovered the neutron in 1932. A free neutron is unstable.",
"R = R₀A^(1/3) with R₀ = 1.2 fm, so the volume of a nucleus ∝ A.",
"Nuclear density ≈ 2.3 × 10¹⁷ kg m⁻³, the same for all nuclei.",
"Mass defect = mass of separate nucleons − mass of nucleus; binding energy = ΔM c².",
"Binding energy per nucleon measures stability: maximum about 8.75 MeV at A = 56, and 7.6 MeV at A = 238.",
"The curve is nearly constant for 30 < A < 170 because the nuclear force is short-ranged and saturates.",
"Nuclear force: strongest, short-ranged, charge-independent; attractive beyond about 0.8 fm, repulsive below it.",
"Q = (mass of reactants − mass of products)c²; positive Q means energy is released.",
"Fission: n + ²³⁵U → ¹⁴⁴Ba + ⁸⁹Kr + 3n; about 200 MeV per fission.",
"Energy from A = 240 splitting into two equal parts: 240 × (8.5 − 7.6) = 216 MeV.",
"Fusion needs a very high temperature to overcome the Coulomb barrier, about 400 keV for two protons.",
"Sun's core: about 1.5 × 10⁷ K; the proton–proton cycle gives 26.7 MeV for each ⁴He nucleus formed.",
"Both fission and fusion release energy because the products have a higher binding energy per nucleon.",
],
"practice": [
("chapters/dual-nature-12.html", "Dual Nature, Atoms & Nuclei chapter quiz"),
("cbse-class-12-physics-mock-papers.html", "Class 12 Physics mock papers"),
("virtual-labs/physics/index.html", "Physics virtual labs"),
("formula-board/", "Formula Board revision cards"),
],
}
