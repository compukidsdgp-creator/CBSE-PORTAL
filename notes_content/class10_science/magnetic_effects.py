"""Class 10 Science — Chapter 12: Magnetic Effects of Electric Current (NCERT, rationalised 2026–27 syllabus)."""

CHAPTER = {
"slug": "magnetic-effects-of-electric-current",
"class": "10", "subject": "Science", "subject_slug": "science", "number": 12,
"title": "Magnetic Effects of Electric Current",
"status": "draft",                     # draft = hidden preview; live = published after approval
"updated": "2026-12-03",
"unit": "Unit IV · Effects of Current",
"description": "CBSE Class 10 Science Chapter 12 notes: magnetic field and field lines, the field of a straight wire, circular loop and solenoid, the right-hand thumb rule, force on a conductor and Fleming's left-hand rule, AC and DC, and domestic electric circuits — with labelled diagrams, worked board questions and common mistakes.",
"glance": """
<p>An electric current always produces a magnetic field around it. This chapter shows what that field looks like for a straight wire, a circular loop and a solenoid, and how to find its direction with the right-hand thumb rule. It then turns the idea around: a current-carrying conductor placed in a magnetic field feels a force, whose direction comes from Fleming's left-hand rule. The chapter closes with the wiring in our homes — live, neutral and earth wires, fuses, short-circuiting and overloading. Expect one diagram and one rule-based direction question in almost every paper.</p>
<ul>
  <li>Properties of magnetic field lines — especially why two lines never cross.</li>
  <li>Draw the field lines of a bar magnet, a straight wire, a circular loop and a solenoid.</li>
  <li>Right-hand thumb rule for the field; Fleming's left-hand rule for the force.</li>
  <li>The rod-in-a-horseshoe-magnet activity: what happens when current or field is reversed.</li>
  <li>Domestic circuit: earth wire, fuse, short circuit vs overloading, parallel connection, AC at 50 Hz.</li>
</ul>
""",
"concepts": [
("Oersted's discovery: current produces magnetism", """
<p><b>Activity:</b> a compass needle is placed close to a straight copper wire connected in series with a cell and a key. <b>Observation:</b> the needle deflects as soon as the key is closed, and swings back when the circuit is broken. If the current is reversed (cell connections swapped), the needle deflects the <b>opposite</b> way.</p>
<p>A compass needle deflects only when a magnetic field acts on it, so the wire must have a magnetic field around it while current flows. This link between electricity and magnetism was first noticed by <b>Hans Christian Oersted</b> in 1820. The CGS unit of magnetic field strength, the <b>oersted</b>, is named in his honour.</p>
"""),
("Magnetic field and field lines", """
<p>A compass needle is itself a tiny bar magnet. The end that points north is its <b>north pole</b>; the other is its south pole. Like poles repel and unlike poles attract.</p>
<p>The <b>magnetic field</b> is the region around a magnet in which its force can be detected. It has both <b>magnitude and direction</b>. The direction of the field at a point is the direction in which the <b>north pole of a compass</b> placed there points.</p>
<p><b>Activity (iron filings):</b> a sheet of paper is placed over a bar magnet, iron filings are sprinkled on it and the sheet is tapped gently. <b>Observation:</b> the filings arrange themselves in a definite pattern of curves running from one pole to the other — they line up along the field. <b>Activity (plotting with a compass):</b> a compass is moved step by step from the N pole to the S pole, marking where its north end points each time. Joining the marks gives one <b>field line</b>; repeating from other starting points gives the full pattern (Fig. 1).</p>
"""),
("Properties of magnetic field lines", """
<ul>
  <li>Outside a magnet they run from the <b>north pole to the south pole</b>; inside the magnet they run from <b>south to north</b>. So every field line is a <b>closed curve</b>.</li>
  <li>The <b>tangent</b> at any point on a field line gives the direction of the field there.</li>
  <li>The <b>closer</b> the lines, the stronger the field. Lines are crowded near the poles, where the field is strongest.</li>
  <li><b>No two field lines ever cross.</b> If they did, a compass at the crossing point would have to point in two directions at once, which is impossible — the field has only one direction at a point.</li>
</ul>
"""),
("Magnetic field of a straight current-carrying conductor", """
<p><b>Activity:</b> a thick copper wire XY is connected to a battery, rheostat and key, and a compass is placed near it. Closing the key deflects the needle; reversing the current reverses the deflection. <b>Activity (field pattern):</b> the wire is passed vertically through the centre of a horizontal cardboard sheet and iron filings are sprinkled around it. With a current flowing and the sheet tapped, the filings form <b>concentric circles</b> centred on the wire (Fig. 2).</p>
<ul>
  <li>Increasing the current (using the rheostat) increases the deflection of a compass kept at a fixed point: the field <b>grows with the current</b>.</li>
  <li>Moving the compass farther from the wire reduces its deflection: the field <b>weakens with distance</b> from the wire. The concentric circles get wider apart as we move outward.</li>
</ul>
"""),
("Right-hand thumb rule", """
<p>Imagine holding the straight conductor in your <b>right hand</b> with the <b>thumb pointing in the direction of the current</b>. The direction in which your <b>fingers curl</b> around the wire gives the direction of the magnetic field lines. (This is also called Maxwell's corkscrew rule.)</p>
<p><b>Standard example:</b> current in a horizontal power line flows from east to west. With the thumb pointing west, the fingers curl so that the field just <b>below</b> the wire points from <b>north to south</b>, and just <b>above</b> the wire from <b>south to north</b>.</p>
<p>For a wire seen end-on: current coming <b>out</b> of the page (⊙) gives <b>anticlockwise</b> field lines; current going <b>into</b> the page (⊗) gives <b>clockwise</b> lines.</p>
"""),
("Magnetic field of a current-carrying circular loop", """
<p>Bend the straight wire into a circle and every small piece of it still acts like a straight wire, with circles of field around it. Near the wire these circles are small; as we move towards the centre of the loop they grow larger, and <b>at the centre the arcs look like straight lines</b> (Fig. 3). By the right-hand thumb rule, every part of the loop makes its field point in the <b>same direction</b> inside the loop, so the contributions add up.</p>
<p><b>Activity:</b> iron filings sprinkled on a cardboard sheet through which a circular coil passes show exactly this pattern.</p>
<ul>
  <li>The field at the centre is <b>directly proportional to the current</b>.</li>
  <li>For a coil of <b>n turns</b>, the field is <b>n times</b> that of a single turn, because the current in every turn flows the same way and the fields add.</li>
</ul>
"""),
("Solenoid and electromagnet", """
<p>A <b>solenoid</b> is a coil of many circular turns of insulated copper wire wound closely in the shape of a cylinder. Its field pattern (Fig. 4) is very similar to that of a <b>bar magnet</b>: one end behaves as a north pole and the other as a south pole.</p>
<ul>
  <li><b>Inside</b> the solenoid the field lines are <b>parallel straight lines</b>, which means the field is the <b>same at all points</b> — a <b>uniform</b> magnetic field.</li>
  <li>The polarity follows the right-hand rule: curl the fingers of your right hand along the current in the turns and the thumb points to the N end. (A handy check: looking at an end, an anticlockwise current makes it N, a clockwise current makes it S.)</li>
  <li>The strong field inside can magnetise a piece of soft iron placed in the coil. This arrangement is an <b>electromagnet</b>. Its strength increases with the <b>number of turns</b>, the <b>current</b>, and the use of a <b>soft iron core</b>.</li>
</ul>
<p>An electromagnet is a <b>temporary</b> magnet whose strength and polarity we can change; a bar magnet is a <b>permanent</b> magnet with fixed strength and polarity.</p>
"""),
("Force on a current-carrying conductor in a magnetic field", """
<p>If a current exerts a force on a magnet (Oersted), the magnet should exert an equal and opposite force on the current — as suggested by <b>André-Marie Ampère</b>.</p>
<p><b>Activity:</b> a small aluminium rod is hung horizontally from a stand by two connecting wires, so that it sits between the poles of a strong horseshoe magnet with the field vertical. A current is passed through the rod. <b>Observations:</b></p>
<ul>
  <li>The rod is <b>displaced</b> sideways as soon as current flows.</li>
  <li>Reversing the <b>current</b> reverses the direction of displacement.</li>
  <li>Reversing the <b>magnet's poles</b> (direction of field) also reverses it.</li>
  <li>The displacement (force) is <b>largest when the current is perpendicular to the field</b>; there is no force when they are parallel.</li>
</ul>
<p><b>Fleming's left-hand rule:</b> stretch the <b>thumb, forefinger and middle finger</b> of the <b>left hand</b> so that they are mutually perpendicular. If the <b>forefinger</b> points along the <b>field</b> and the <b>middle finger</b> along the <b>current</b>, the <b>thumb</b> gives the direction of the <b>force (motion)</b> on the conductor.</p>
<p class="eq">Forefinger → Field · Middle finger → Current · Thumb → Force</p>
<p>The same rule works for a beam of charged particles: a moving positive charge is a current in its direction of motion, while for <b>electrons</b> the current is <b>opposite</b> to their motion. Electric motors, loudspeakers and measuring instruments use this force.</p>
<p><b>Magnetism in medicine:</b> nerve currents in the heart and brain produce weak magnetic fields; <b>MRI</b> uses magnetic fields to image internal organs.</p>
"""),
("Direct current and alternating current", """
<p>A cell or battery gives <b>direct current (DC)</b>, which always flows in one direction. The mains supply in our homes is <b>alternating current (AC)</b>, which reverses its direction at regular intervals.</p>
<p>In India the AC supply has a <b>frequency of 50 Hz</b>: it completes 50 cycles every second, so one cycle takes 1/50 s = 0.02 s, and the current reverses direction <b>every 1/100 s</b> (twice in each cycle).</p>
<p><b>Advantage of AC over DC:</b> AC can be transmitted over long distances without much loss of energy, because its voltage can easily be stepped up for transmission and stepped down for use.</p>
"""),
("Domestic electric circuits", """
<p>Electricity reaches a house through the <b>mains</b>, carried on overhead poles or underground cables. It has three wires (Fig. 5):</p>
<ul>
  <li><b>Live wire</b> (positive) — <b>red</b> insulation.</li>
  <li><b>Neutral wire</b> (negative) — <b>black</b> insulation. The potential difference between live and neutral in India is <b>220 V</b>.</li>
  <li><b>Earth wire</b> — <b>green</b> insulation, connected to a <b>metal plate buried deep in the ground</b> near the house.</li>
</ul>
<p>The wires pass through a <b>main fuse</b> into the <b>electricity meter</b>, and then through the <b>main switch</b> into the house wiring. Usually there are two circuits: a <b>15 A</b> circuit for high-power appliances (geysers, air coolers, heaters) and a <b>5 A</b> circuit for bulbs and fans. Each circuit has its own fuse, and each appliance has its own switch.</p>
<p>Appliances are connected <b>in parallel</b> between live and neutral, so each gets the full 220 V and can be switched on or off independently.</p>
<p><b>Earthing:</b> the metal body of an appliance such as an iron, toaster or fridge is connected to the earth wire. If live wire touches the body because of a fault, current flows to earth through this <b>low-resistance path</b>, the body stays at the potential of the earth, and the user does not get a severe shock.</p>
<p><b>Short-circuiting</b> happens when the live and neutral wires come into <b>direct contact</b> (damaged insulation or a fault in an appliance). <b>Overloading</b> happens when too many appliances are run from one socket or when the supply voltage rises accidentally. In both cases the current increases sharply. The <b>fuse</b>, connected in <b>series</b> in the live wire, melts because of the heating effect of current (Joule heating) and breaks the circuit, protecting the wiring and appliances.</p>
"""),
],
"diagrams": [
("bar-magnet", "Field lines of a bar magnet: out of the N pole, into the S pole, and from S to N inside — every line is a closed curve.", """
<svg viewBox="0 0 560 350" role="img" aria-labelledby="t-bm" xmlns="http://www.w3.org/2000/svg">
<title id="t-bm">Magnetic field lines around a bar magnet with a compass on one line</title>
<g fill="none" stroke="#6d28d9" stroke-width="1.8">
<path d="M200 175 C110 165 150 50 280 50 C410 50 450 165 360 175"/>
<path d="M200 170 C135 160 170 85 280 85 C390 85 425 160 360 170"/>
<path d="M200 165 C160 155 190 118 280 118 C370 118 400 155 360 165"/>
<path d="M200 185 C110 195 150 310 280 310 C410 310 450 195 360 185"/>
<path d="M200 190 C135 200 170 275 280 275 C390 275 425 200 360 190"/>
<path d="M200 195 C160 205 190 242 280 242 C370 242 400 205 360 195"/>
<path d="M30 180 H200 M360 180 H520"/>
</g>
<g fill="#6d28d9">
<path d="M275 45.5 L285 50 L275 54.5Z"/><path d="M275 113.5 L285 118 L275 122.5Z"/>
<path d="M275 305.5 L285 310 L275 314.5Z"/><path d="M275 270.5 L285 275 L275 279.5Z"/><path d="M275 237.5 L285 242 L275 246.5Z"/>
<path d="M95 175.5 L85 180 L95 184.5Z"/><path d="M465 175.5 L455 180 L465 184.5Z"/>
</g>
<rect x="200" y="162" width="80" height="36" fill="#dc2626"/><rect x="280" y="162" width="80" height="36" fill="#2563eb"/>
<rect x="200" y="162" width="160" height="36" fill="none" stroke="#1f2937" stroke-width="1.5"/>
<line x1="315" y1="180" x2="245" y2="180" stroke="#fff" stroke-width="1.5" stroke-dasharray="5 4"/>
<path d="M285 176 L275 180 L285 184Z" fill="#fff"/>
<!-- compass -->
<circle cx="280" cy="85" r="15" fill="#fff" stroke="#374151" stroke-width="1.6"/>
<path d="M280 81 L294 85 L280 89Z" fill="#dc2626"/><path d="M280 81 L266 85 L280 89Z" fill="#9ca3af"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="224" y="185" fill="#fff" font-weight="700" font-size="16">N</text>
<text x="327" y="185" fill="#fff" font-weight="700" font-size="16">S</text>
<text x="14" y="146">Field lines</text><text x="14" y="162">leave the N pole</text>
<text x="452" y="146">Field lines</text><text x="452" y="162">enter the S pole</text>
<line x1="372" y1="34" x2="293" y2="78" stroke="#6b7280"/>
<text x="376" y="22">Compass needle points</text><text x="376" y="38">along the field line</text>
<text x="280" y="340" text-anchor="middle">Lines are closest near the poles, where the field is strongest</text>
</g>
</svg>
"""),
("straight-wire", "Field of a straight current-carrying wire: concentric circles around the wire. With the current upward (out of the sheet), the lines run anticlockwise seen from above.", """
<svg viewBox="0 0 600 340" role="img" aria-labelledby="t-sw" xmlns="http://www.w3.org/2000/svg">
<title id="t-sw">Concentric magnetic field lines around a vertical straight wire passing through cardboard, with a top view</title>
<line x1="180" y1="30" x2="180" y2="320" stroke="#b45309" stroke-width="5"/>
<path d="M70 150 L330 150 L290 255 L30 255 Z" fill="#f5efe0" stroke="#a8a29e" stroke-width="1.5"/>
<g fill="none" stroke="#6d28d9" stroke-width="1.8">
<ellipse cx="180" cy="202" rx="35" ry="12"/><ellipse cx="180" cy="202" rx="65" ry="22"/><ellipse cx="180" cy="202" rx="95" ry="32"/>
</g>
<g fill="#6d28d9"><path d="M175 209.5 L185 214 L175 218.5Z"/><path d="M175 219.5 L185 224 L175 228.5Z"/><path d="M175 229.5 L185 234 L175 238.5Z"/></g>
<line x1="180" y1="30" x2="180" y2="202" stroke="#b45309" stroke-width="5"/>
<path d="M172 92 L180 74 L188 92Z" fill="#7c2d12"/>
<!-- top view -->
<line x1="350" y1="40" x2="350" y2="320" stroke="#d1d5db" stroke-dasharray="4 4"/>
<g fill="none" stroke="#6d28d9" stroke-width="1.8"><circle cx="470" cy="195" r="25"/><circle cx="470" cy="195" r="50"/><circle cx="470" cy="195" r="75"/></g>
<g fill="#6d28d9">
<path d="M475 165.5 L465 170 L475 174.5Z"/><path d="M475 140.5 L465 145 L475 149.5Z"/><path d="M475 115.5 L465 120 L475 124.5Z"/>
<path d="M465 215.5 L475 220 L465 224.5Z"/><path d="M465 240.5 L475 245 L465 249.5Z"/><path d="M465 265.5 L475 270 L465 274.5Z"/>
<path d="M540.5 200 L545 190 L549.5 200Z"/>
</g>
<circle cx="470" cy="195" r="9" fill="#fff" stroke="#b45309" stroke-width="2.4"/><circle cx="470" cy="195" r="3" fill="#b45309"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="194" y="88" font-weight="700">I</text>
<text x="196" y="44">straight copper wire</text>
<line x1="92" y1="128" x2="104" y2="193" stroke="#6b7280"/><text x="20" y="104">iron filings form</text><text x="20" y="120">concentric circles</text>
<text x="20" y="278">cardboard sheet</text>
<text x="192" y="316">to battery, rheostat, key</text>
<text x="470" y="88" text-anchor="middle" font-weight="700">Top view</text>
<text x="470" y="104" text-anchor="middle">current out of the page (⊙)</text>
<text x="470" y="296" text-anchor="middle">field lines anticlockwise;</text>
<text x="470" y="312" text-anchor="middle">wider apart farther from wire</text>
</g>
</svg>
"""),
("circular-loop", "Field of a circular loop, seen in the plane of the cardboard: circles around each point where the wire crosses, nearly straight and parallel at the centre. Field at the centre ∝ current and ∝ number of turns.", """
<svg viewBox="0 0 560 362" role="img" aria-labelledby="t-cl" xmlns="http://www.w3.org/2000/svg">
<title id="t-cl">Magnetic field lines of a current-carrying circular loop where it passes through a cardboard sheet</title>
<rect x="40" y="40" width="480" height="270" rx="6" fill="#faf7ef" stroke="#d6d3d1"/>
<g fill="none" stroke="#6d28d9" stroke-width="1.8">
<circle cx="180" cy="170" r="18"/><circle cx="180" cy="170" r="36"/>
<path d="M250 170 C250 110 225 80 180 80 C125 80 100 125 100 170 C100 215 125 260 180 260 C225 260 250 230 250 170 Z"/>
<path d="M266 170 C266 90 235 50 180 50 C105 50 70 110 70 170 C70 230 105 290 180 290 C235 290 266 250 266 170 Z"/>
<circle cx="380" cy="170" r="18"/><circle cx="380" cy="170" r="36"/>
<path d="M310 170 C310 110 335 80 380 80 C435 80 460 125 460 170 C460 215 435 260 380 260 C335 260 310 230 310 170 Z"/>
<path d="M294 170 C294 90 325 50 380 50 C455 50 490 110 490 170 C490 230 455 290 380 290 C325 290 294 250 294 170 Z"/>
<line x1="280" y1="44" x2="280" y2="306"/>
</g>
<g fill="#6d28d9">
<!-- left wire: anticlockwise (up on right side, down on left side) -->
<path d="M193.5 175 L198 165 L202.5 175Z"/><path d="M211.5 175 L216 165 L220.5 175Z"/><path d="M245.5 175 L250 165 L254.5 175Z"/><path d="M261.5 175 L266 165 L270.5 175Z"/>
<path d="M157.5 165 L162 175 L166.5 165Z"/><path d="M139.5 165 L144 175 L148.5 165Z"/><path d="M95.5 165 L100 175 L104.5 165Z"/><path d="M65.5 165 L70 175 L74.5 165Z"/>
<!-- right wire: clockwise (up on left side, down on right side) -->
<path d="M357.5 175 L362 165 L366.5 175Z"/><path d="M339.5 175 L344 165 L348.5 175Z"/><path d="M305.5 175 L310 165 L314.5 175Z"/><path d="M289.5 175 L294 165 L298.5 175Z"/>
<path d="M393.5 165 L398 175 L402.5 165Z"/><path d="M411.5 165 L416 175 L420.5 165Z"/><path d="M455.5 165 L460 175 L464.5 165Z"/><path d="M485.5 165 L490 175 L494.5 165Z"/>
<path d="M275.5 125 L280 115 L284.5 125Z"/>
</g>
<circle cx="180" cy="170" r="9" fill="#fff" stroke="#b45309" stroke-width="2.4"/><circle cx="180" cy="170" r="3" fill="#b45309"/>
<circle cx="380" cy="170" r="9" fill="#fff" stroke="#b45309" stroke-width="2.4"/>
<path d="M374 164 L386 176 M386 164 L374 176" stroke="#b45309" stroke-width="2"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="280" y="26" text-anchor="middle">At the centre the lines are almost straight and parallel</text>
<text x="180" y="333" text-anchor="middle">current comes up</text><text x="180" y="350" text-anchor="middle">out of the sheet (⊙)</text>
<text x="380" y="333" text-anchor="middle">current goes down</text><text x="380" y="350" text-anchor="middle">into the sheet (⊗)</text>
</g>
</svg>
"""),
("solenoid", "Field of a current-carrying solenoid: uniform (parallel lines) inside and like a bar magnet outside. Current enters at the left, so seen from the right end it flows anticlockwise and that end is N.", """
<svg viewBox="0 0 560 365" role="img" aria-labelledby="t-so" xmlns="http://www.w3.org/2000/svg">
<title id="t-so">Magnetic field lines of a solenoid connected to a battery</title>
<!-- back half of turns -->
<g stroke="#d6a36a" stroke-width="2" stroke-dasharray="4 3">
<path d="M160 212 L170 128 M180 212 L190 128 M200 212 L210 128 M220 212 L230 128 M240 212 L250 128 M260 212 L270 128 M280 212 L290 128 M300 212 L310 128 M320 212 L330 128 M340 212 L350 128 M360 212 L370 128"/>
</g>
<!-- field lines -->
<g fill="none" stroke="#6d28d9" stroke-width="1.8">
<path d="M148 148 H392 M148 192 H392 M30 170 H530"/>
<path d="M392 158 C480 150 450 40 270 40 C90 40 60 150 148 158"/>
<path d="M392 148 C450 140 420 75 270 75 C120 75 90 140 148 148"/>
<path d="M392 182 C480 190 450 300 270 300 C90 300 60 190 148 182"/>
<path d="M392 192 C450 200 420 265 270 265 C120 265 90 200 148 192"/>
</g>
<!-- front half of turns -->
<g stroke="#b45309" stroke-width="3" stroke-linecap="round">
<path d="M170 128 L180 212 M190 128 L200 212 M210 128 L220 212 M230 128 L240 212 M250 128 L260 212 M270 128 L280 212 M290 128 L300 212 M310 128 L320 212 M330 128 L340 212 M350 128 L360 212 M370 128 L380 212"/>
</g>
<g fill="#6d28d9">
<path d="M275 35.5 L265 40 L275 44.5Z"/><path d="M275 70.5 L265 75 L275 79.5Z"/>
<path d="M275 295.5 L265 300 L275 304.5Z"/><path d="M275 260.5 L265 265 L275 269.5Z"/>
<path d="M75 165.5 L85 170 L75 174.5Z"/><path d="M455 165.5 L465 170 L455 174.5Z"/>
<path d="M403 165.5 L413 170 L403 174.5Z"/>
</g>
<!-- circuit -->
<g fill="none" stroke="#b45309" stroke-width="2.4">
<path d="M160 212 V330 H258 M268 330 H380 V212"/>
</g>
<line x1="258" y1="314" x2="258" y2="346" stroke="#1f2937" stroke-width="2.4"/>
<line x1="268" y1="322" x2="268" y2="338" stroke="#1f2937" stroke-width="5"/>
<path d="M155 288 L160 278 L165 288Z" fill="#7c2d12"/><path d="M375 278 L380 288 L385 278Z" fill="#7c2d12"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="13" fill="#1f2937">
<text x="398" y="164" font-weight="700" font-size="16" fill="#1d4ed8">N</text>
<text x="128" y="164" font-weight="700" font-size="16" fill="#dc2626">S</text>
<line x1="96" y1="42" x2="214" y2="146" stroke="#6b7280"/>
<text x="12" y="20">Inside: parallel lines</text><text x="12" y="36">= uniform field</text>
<text x="404" y="22">Outside: like a</text><text x="404" y="38">bar magnet's field</text>
<line x1="436" y1="240" x2="381" y2="207" stroke="#6b7280"/><text x="440" y="242">coil of insulated</text><text x="440" y="258">copper wire</text>
<text x="246" y="310">+</text>
<text x="170" y="288" font-weight="700">I</text><text x="390" y="288" font-weight="700">I</text>
<text x="263" y="361" text-anchor="middle">battery</text>
</g>
</svg>
"""),
("domestic-circuit", "Schematic of a domestic circuit: live (red), neutral (black) and earth (green) wires, main fuse, meter, distribution box, a 15 A circuit for a geyser and a 5 A circuit for bulbs and a fan, all in parallel.", """
<svg viewBox="0 0 640 300" role="img" aria-labelledby="t-dc" xmlns="http://www.w3.org/2000/svg">
<title id="t-dc">Schematic diagram of a common domestic electric circuit</title>
<g fill="none" stroke-width="2.4">
<!-- live -->
<path d="M8 70 H58 M134 70 H172 M172 70 H206 M206 70 H600 M206 70 V110 H330" stroke="#dc2626"/>
<!-- neutral -->
<path d="M8 170 H58 M134 170 H600" stroke="#1f2937"/>
<!-- rungs -->
<path d="M330 110 V118 M330 134 V140 M330 162 V170" stroke="#1f2937"/>
<path d="M450 70 V86 M450 102 V113 M450 139 V170 M520 70 V86 M520 102 V113 M520 139 V170 M590 70 V86 M590 102 V113 M590 139 V170" stroke="#1f2937"/>
<!-- switches -->
<path d="M330 118 L336 133 M450 86 L456 101 M520 86 L526 101 M590 86 L596 101" stroke="#1f2937" stroke-width="2"/>
<!-- earth -->
<path d="M322 151 H300 V225 H206 V262" stroke="#16a34a"/>
</g>
<g fill="#1f2937"><circle cx="330" cy="118" r="2.6"/><circle cx="330" cy="134" r="2.6"/><circle cx="450" cy="86" r="2.6"/><circle cx="450" cy="102" r="2.6"/><circle cx="520" cy="86" r="2.6"/><circle cx="520" cy="102" r="2.6"/><circle cx="590" cy="86" r="2.6"/><circle cx="590" cy="102" r="2.6"/><circle cx="206" cy="70" r="3"/><circle cx="182" cy="70" r="2.6"/><circle cx="198" cy="70" r="2.6"/></g>
<!-- fuses -->
<g fill="#fff" stroke="#dc2626" stroke-width="2"><rect x="22" y="65" width="24" height="10"/><rect x="230" y="65" width="28" height="10"/><rect x="230" y="105" width="28" height="10"/></g>
<!-- meter and distribution box -->
<rect x="58" y="50" width="76" height="140" rx="4" fill="#f8fafc" stroke="#374151" stroke-width="1.6"/>
<rect x="172" y="40" width="104" height="155" rx="4" fill="none" stroke="#374151" stroke-width="1.4" stroke-dasharray="5 4"/>
<!-- appliances -->
<rect x="322" y="140" width="16" height="22" fill="#fde68a" stroke="#1f2937" stroke-width="2"/>
<g fill="#fff" stroke="#1f2937" stroke-width="2"><circle cx="450" cy="126" r="13"/><circle cx="520" cy="126" r="13"/><circle cx="590" cy="126" r="13"/></g>
<path d="M441 117 L459 135 M459 117 L441 135 M511 117 L529 135 M529 117 L511 135" stroke="#1f2937" stroke-width="1.6"/>
<!-- earth plate -->
<line x1="150" y1="245" x2="290" y2="245" stroke="#78716c" stroke-width="1.6"/>
<path d="M156 245 l-6 8 M170 245 l-6 8 M184 245 l-6 8 M198 245 l-6 8 M226 245 l-6 8 M240 245 l-6 8 M254 245 l-6 8 M268 245 l-6 8 M282 245 l-6 8" stroke="#78716c" stroke-width="1.2"/>
<rect x="186" y="262" width="40" height="8" fill="#6b7280"/>
<g font-family="Inter,Segoe UI,sans-serif" font-size="12" fill="#1f2937">
<text x="590" y="131" text-anchor="middle" font-weight="700" font-size="12">M</text>
<line x1="330" y1="16" x2="352" y2="16" stroke="#dc2626" stroke-width="3"/><text x="357" y="20">Live</text>
<line x1="400" y1="16" x2="422" y2="16" stroke="#1f2937" stroke-width="3"/><text x="427" y="20">Neutral</text>
<line x1="494" y1="16" x2="516" y2="16" stroke="#16a34a" stroke-width="3"/><text x="521" y="20">Earth</text>
<text x="10" y="52">Main fuse</text>
<text x="8" y="118">From</text><text x="8" y="133">pole</text>
<text x="96" y="116" text-anchor="middle">Electricity</text><text x="96" y="131" text-anchor="middle">meter</text>
<text x="224" y="33" text-anchor="middle">Distribution box</text>
<text x="190" y="88" text-anchor="middle" font-size="10">main</text><text x="190" y="99" text-anchor="middle" font-size="10">switch</text>
<text x="244" y="90" text-anchor="middle" font-size="11">5 A fuse</text>
<text x="244" y="130" text-anchor="middle" font-size="11">15 A fuse</text>
<text x="346" y="146">Geyser</text><text x="346" y="161">(15 A circuit)</text>
<text x="466" y="122">Bulb</text><text x="536" y="122">Bulb</text><text x="606" y="122">Fan</text>
<text x="520" y="238" text-anchor="middle">5 A circuit: appliances in parallel,</text>
<text x="520" y="254" text-anchor="middle">each gets 220 V and has its own switch</text>
<text x="308" y="196">earth wire</text><text x="308" y="211">(to metal body)</text>
<text x="236" y="276">metal plate buried</text><text x="236" y="291">deep in the earth</text>
</g>
</svg>
"""),
],
"formulas": [
("Direction of magnetic field", "Direction in which the N pole of a compass points", "Outside a bar magnet: N → S; inside: S → N"),
("Right-hand thumb rule", "Thumb along current → curled fingers give field", "Current east → west: field below the wire points N → S"),
("Wire seen end-on", "⊙ current out of page → anticlockwise; ⊗ into page → clockwise", "Loop: both sides give the same field direction at the centre"),
("Straight wire", "Field ↑ with current I; ↓ with distance r from wire", "Compass deflects more when moved closer to the wire"),
("Circular coil", "Field at centre ∝ I and ∝ n (number of turns)", "50 turns → 50 times the field of one turn"),
("Solenoid / electromagnet", "Uniform field inside; strength ↑ with n, I and a soft iron core", "Anticlockwise current seen from an end → that end is N"),
("Fleming's left-hand rule", "Forefinger = Field, middle finger = Current, thumb = Force", "B up, I west → force north"),
("Force on a conductor", "Maximum when I ⊥ B; zero when I ∥ B", "Reverse I or B → force reverses"),
("Mains supply in India", "220 V AC, frequency 50 Hz", "Direction reverses every 1/100 s"),
("Wire colours", "Live red · Neutral black · Earth green", "Fuse and switches go in the live wire"),
("Current drawn by an appliance", "I = P / V", "2 kW oven on 220 V: I = 2000/220 ≈ 9.1 A"),
],
"worked": [
("Why do two magnetic field lines never intersect? (1 mark)", """
<p class="ans">At a point of intersection there would be two tangents, so a compass placed there would point in two directions at once. Since the magnetic field has only one direction at any point, field lines cannot cross.</p>
"""),
("A horizontal power line carries current from east to west. What is the direction of the magnetic field at a point directly below it and at a point directly above it? (2 marks)", """
<ol>
<li>Apply the right-hand thumb rule: point the thumb of the right hand towards the <b>west</b> along the wire.</li>
<li>The fingers curl around the wire; just below it they point towards the <b>south</b>, and just above it towards the <b>north</b>.</li>
</ol>
<p class="ans">Below the wire: from <b>north to south</b>. Above the wire: from <b>south to north</b>.</p>
"""),
("A positively charged particle (alpha particle) moving towards the west is deflected towards the north by a magnetic field. What is the direction of the field? (2 marks)", """
<ol>
<li>A moving positive charge is a current in its direction of motion, so current is towards the <b>west</b> (middle finger).</li>
<li>The force (deflection) is towards the <b>north</b> (thumb).</li>
<li>Holding the left hand with the middle finger west and the thumb north, the forefinger points <b>vertically upward</b>.</li>
</ol>
<p class="ans">The magnetic field is directed <b>vertically upward</b>. (Had it been an electron moving west, the current would be towards the east and the force would reverse.)</p>
"""),
("An aluminium rod hangs horizontally between the poles of a horseshoe magnet, with the magnetic field vertically upward. A current flows through the rod from east to west. (a) In which direction will the rod move? (b) What happens if the current is reversed? (c) What happens if the current is increased? (3 marks)", """
<ol>
<li><b>(a)</b> Fleming's left-hand rule: forefinger up (field), middle finger west (current) → thumb points <b>north</b>. The rod is pushed towards the north.</li>
<li><b>(b)</b> Reversing the current (now west to east) reverses the force: the rod moves towards the <b>south</b>.</li>
<li><b>(c)</b> A larger current gives a larger force, so the rod is displaced <b>more</b> in the same direction (north).</li>
</ol>
<p class="ans">North; south on reversing the current; a larger displacement northward when the current increases.</p>
"""),
("Draw the pattern of magnetic field lines of a current-carrying solenoid. State two features of the field and how you would use the solenoid to make an electromagnet. (3 marks)", """
<p>Draw Fig. 4: parallel straight lines inside, closed loops outside from the N end to the S end, arrows on every line, N and S ends marked.</p>
<ul>
<li>The field <b>inside</b> is <b>uniform</b> — the lines are parallel and equally spaced.</li>
<li><b>Outside</b>, the pattern is like that of a <b>bar magnet</b>; one end acts as N and the other as S, and the polarity reverses if the current is reversed.</li>
</ul>
<p class="ans">Place a <b>soft iron</b> rod inside the solenoid and pass a current; the strong uniform field magnetises the rod, forming an electromagnet. It loses its magnetism when the current is switched off.</p>
"""),
("List the factors on which the magnetic field at the centre of a current-carrying circular coil depends. Why is the field at the centre stronger for a coil of many turns? (2 marks)", """
<p class="ans">The field at the centre is directly proportional to the <b>current</b> and to the <b>number of turns</b> (and is weaker for a coil of larger radius). In a coil of n turns the current flows in the same sense in every turn, so the fields of all turns add up: the field is n times that of a single turn.</p>
"""),
("The mains supply in India is AC of frequency 50 Hz. How often does the current change direction? Give one advantage of AC over DC. (2 marks)", """
<ol>
<li>50 Hz means 50 complete cycles per second, so one cycle takes 1/50 = 0.02 s.</li>
<li>The direction reverses twice in each cycle, i.e. after every 0.02 ÷ 2 = 0.01 s.</li>
</ol>
<p class="ans">The current changes direction every <b>1/100 s</b> (100 reversals per second). Advantage: AC can be transmitted over long distances <b>without much loss of energy</b>.</p>
"""),
("(a) Draw a schematic diagram of a domestic electric circuit. (b) Why is the earth wire used for appliances with metal bodies? (c) Distinguish between short-circuiting and overloading. (d) A 2 kW electric oven is used on a 220 V circuit with a current rating of 5 A. What will happen? Show your working. (5 marks)", """
<ol>
<li><b>(a)</b> Draw Fig. 5: live, neutral and earth wires; main fuse, meter, main switch; separate 15 A and 5 A circuits each with a fuse; appliances in parallel, each with its own switch; earth wire to a buried metal plate.</li>
<li><b>(b)</b> The earth wire gives a <b>low-resistance path</b> for current. If the live wire touches the metal body by accident, the current flows to the earth, the body stays at earth potential, and the user is saved from a severe shock.</li>
<li><b>(c)</b> <b>Short-circuiting:</b> the live and neutral wires come into direct contact (damaged insulation or a faulty appliance), so the resistance becomes very small and the current very large. <b>Overloading:</b> too many appliances are connected to one socket (or the supply voltage rises), so the total current drawn exceeds the safe limit.</li>
<li><b>(d)</b> I = P / V = 2000 W ÷ 220 V ≈ <b>9.1 A</b>. This is more than the 5 A rating of the circuit.</li>
</ol>
<p class="ans">The oven draws about 9.1 A, so the circuit is overloaded: the 5 A fuse will melt and cut off the supply (without a fuse the wires would overheat and could catch fire). The oven should be run on the 15 A circuit.</p>
"""),
],
"mistakes": [
("Direction of field lines inside a magnet", "Field lines go from N to S everywhere, inside as well.", "Outside N → S, inside S → N, so each line is a closed curve."),
("Mixing up the two hand rules", "Using the left hand to find the field around a wire.", "Right-hand thumb rule for the field of a current; Fleming's left-hand rule for the force on a current."),
("Using the electron's motion as current", "An electron beam moving east is a current towards the east.", "Current is opposite to electron flow: an electron beam moving east is a current towards the west."),
("Fingers of Fleming's rule", "Thumb = field, forefinger = current.", "Forefinger = Field, middle finger = Current, thumb = Force (motion)."),
("Field inside a solenoid", "The field inside a solenoid is zero or strongest near the turns.", "The field inside is uniform — drawn as parallel, equally spaced lines."),
("Short circuit vs overloading", "Short circuit means too many appliances on one socket.", "Short circuit: live and neutral touch. Overloading: too much current drawn by too many appliances."),
("Where the fuse goes", "The fuse is connected in parallel, or in the neutral wire.", "The fuse is connected in series in the live wire."),
],
"revision": [
"Oersted (1820): a compass near a current-carrying wire deflects; reversing current reverses the deflection.",
"Field direction at a point = direction of the N pole of a compass placed there.",
"Field lines: N → S outside, S → N inside, closed curves, closer = stronger, never intersect.",
"Straight wire: concentric circles; field increases with current and decreases with distance.",
"Right-hand thumb rule: thumb along current, curled fingers give the field.",
"Current east → west in a wire: field below it N → S, above it S → N.",
"Circular loop: lines nearly straight at the centre; field ∝ current and ∝ number of turns.",
"Solenoid: like a bar magnet outside, uniform field (parallel lines) inside.",
"Electromagnet = soft iron core in a solenoid; stronger with more turns, more current.",
"Force on a conductor is maximum when current ⊥ field, zero when parallel; reversing I or B reverses it.",
"Fleming's left-hand rule: Forefinger Field, Middle finger Current, Thumb Force.",
"For electrons, take the current opposite to their direction of motion.",
"DC flows one way (cells); AC reverses direction — in India 50 Hz, i.e. every 1/100 s.",
"Advantage of AC: can be transmitted over long distances with little loss of energy.",
"Live red, neutral black, earth green; 220 V; 15 A circuit for geysers/heaters, 5 A for bulbs/fans.",
"Earth wire: low-resistance path to earth for metal bodies. Fuse: in series in the live wire, melts on short circuit or overloading.",
],
"practice": [
("cbse-class-10-science-mock-tests.html", "Class 10 Science mock tests"),
("virtual-labs/physics/07-magnetic-field-around-a-straight-conductor.html", "Virtual lab: field around a straight conductor"),
("virtual-labs/physics/08-magnetic-field-around-a-circular-coil.html", "Virtual lab: field around a circular coil"),
("virtual-labs/physics/09-electromagnet.html", "Virtual lab: electromagnet"),
("formula-board/", "Formula Board revision cards"),
],
}
