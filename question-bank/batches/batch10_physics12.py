"""Batch 10 — Class 12 Physics: one more paper's worth (plus spares), spread over all chapters. Run once."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2]))
from mock_bank_add import Batch

b = Batch("physics12")
EC, EP, CE, MC, MM = "Electric Charges and Fields", "Electrostatic Potential and Capacitance", "Current Electricity", "Moving Charges and Magnetism", "Magnetism and Matter"
EM, AC, EW, RO, WO = "Electromagnetic Induction", "Alternating Current", "Electromagnetic Waves", "Ray Optics and Optical Instruments", "Wave Optics"
DN, AT, NU, SE = "Dual Nature of Radiation and Matter", "Atoms", "Nuclei", "Semiconductor Electronics"

# ── SECTION A — MCQ ──
b.m("A", EC, "A hollow metal sphere of radius 10 cm is given a positive charge. The electric field at a point 5 cm from its centre is:", "maximum", "zero", "equal to the field just outside the surface", "half the field just outside the surface", "B")
b.m("A", EP, "Three capacitors, each of capacitance 6 μF, are connected in series. The equivalent capacitance of the combination is:", "18 μF", "6 μF", "2 μF", "3 μF", "C")
b.m("A", CE, "A wire of resistance R is stretched uniformly until its length becomes three times the original length. Its new resistance is:", "3R", "R/9", "R/3", "9R", "D")
b.m("A", MC, "A proton and an alpha particle enter a uniform magnetic field with equal speeds, moving perpendicular to the field. The ratio of the radius of the proton's path to that of the alpha particle's path is:", "1 : 2", "2 : 1", "1 : 1", "1 : 4", "A")
b.m("A", MM, "The SI unit of magnetic dipole moment is:", "weber", "ampere metre²", "ampere per metre", "tesla metre²", "B")
b.m("A", EM, "The magnetic flux through each turn of a 100-turn coil falls from 5 mWb to 1 mWb in 0.2 s. The magnitude of the average emf induced in the coil is:", "0.02 V", "20 V", "2 V", "0.2 V", "C")
b.m("A", AC, "In a series LCR circuit at resonance, the phase difference between the current and the applied voltage is:", "π/2", "zero", "π", "π/4", "B")
b.m("A", EW, "The electromagnetic waves used in LASIK eye surgery are:", "infrared rays", "X-rays", "microwaves", "ultraviolet rays", "D")
b.m("A", RO, "A convex lens of focal length 20 cm is placed in contact with a concave lens of focal length 25 cm. The power of the combination is:", "+1 D", "−1 D", "+9 D", "+0.1 D", "A")
b.m("A", WO, "In a double-slit set-up, light of wavelength 600 nm produces fringes 0.6 mm wide. If light of wavelength 400 nm is used instead, with nothing else changed, the fringe width becomes:", "0.9 mm", "0.6 mm", "0.3 mm", "0.4 mm", "D")
b.m("A", DN, "The de Broglie wavelength of an electron that has been accelerated from rest through a potential difference of 100 V is about:", "1.23 nm", "0.123 nm", "12.3 nm", "0.0123 nm", "B")
b.m("A", AT, "According to Bohr's model, the radius of the third orbit of the hydrogen atom is how many times the radius of the first orbit?", "3 times", "27 times", "9 times", "1/3 times", "C")
b.m("A", NU, "The ratio of the nuclear radius of a nucleus of mass number 216 to that of a nucleus of mass number 27 is:", "2", "8", "4", "1/2", "A")
b.m("A", SE, "A pure silicon crystal is doped with a small amount of boron. The crystal becomes:", "an n-type semiconductor", "an insulator", "a p-type semiconductor", "a metallic conductor", "C")

b.ar("A", NU, "The mass of a nucleus is always less than the total mass of the protons and neutrons that make it up.", "The missing mass is equivalent to the binding energy released when the nucleons come together.", "A")
b.ar("A", SE, "A p-n junction diode allows a large current to flow when it is forward biased.", "When a p-n junction is reverse biased, its depletion layer becomes narrower.", "C")
b.ar("A", EC, "Electric field lines of a static charge distribution form closed loops.", "Electric field lines start on positive charges and end on negative charges.", "D")

# ── SECTION B — VSA ──
b.q("VSA", "B", EC, "Two point charges of +4 μC and −4 μC are placed 2 cm apart. Find the magnitude of the electric dipole moment of the pair and state its direction.")
b.q("VSA", "B", CE, "State Kirchhoff's junction rule and loop rule. Name the conservation law on which each rule is based.")
b.q("VSA", "B", MM, "Distinguish between diamagnetic and paramagnetic substances on the basis of (i) their magnetic susceptibility and (ii) their behaviour in a non-uniform magnetic field. Give one example of each.")
b.q("VSA", "B", WO, "State Huygens' principle. What is the shape of the wavefront, at a very large distance from a point source of light?")
b.q("VSA", "B", AC, "A capacitor of capacitance (100/π) μF is connected to a 220 V, 50 Hz a.c. supply. Find the capacitive reactance of the capacitor and the rms current in the circuit.")

# ── SECTION C — SA ──
b.q("SA", "C", EP, "A parallel plate capacitor has plates of area 0.02 m² separated by 1 mm of air. It is connected to a 100 V battery. Find (a) its capacitance, (b) the charge on each plate and (c) the energy stored in it. (ε₀ = 8.85 × 10⁻¹² C² N⁻¹ m⁻²)")
b.q("SA", "C", CE, "A cell of emf 2 V and internal resistance 0.5 Ω is connected to an external resistor of 3.5 Ω. Find\n(a) the current in the circuit,\n(b) the terminal potential difference of the cell,\n(c) the power wasted inside the cell.")
b.q("SA", "C", MC, "(a) Using Ampere's circuital law, obtain an expression for the magnetic field inside a long straight solenoid carrying a current I and having n turns per unit length.\n(b) A solenoid 0.5 m long has 500 turns and carries a current of 2 A. Find the magnetic field inside it. (μ₀ = 4π × 10⁻⁷ T m A⁻¹)")
b.q("SA", "C", EM, "A metal rod 50 cm long moves at 4 m/s on a pair of rails, perpendicular to a uniform magnetic field of 0.5 T, the rod, the rails and the field being mutually perpendicular. The ends of the rails are joined by a 2 Ω resistor; the resistance of the rod and rails is negligible. Find (a) the emf induced in the rod, (b) the current in the resistor, (c) the force needed to keep the rod moving at a steady speed.")
b.q("SA", "C", DN, "Light of wavelength 400 nm falls on a metal surface whose work function is 2.1 eV. Find (a) the energy of each photon in eV, (b) the maximum kinetic energy of the emitted photoelectrons, (c) the stopping potential. (Take hc = 1240 eV nm)")
b.q("SA", "C", AT, "The energy of the electron in the nth orbit of a hydrogen atom is Eₙ = −13.6/n² eV.\n(a) Find the energy of the photon emitted when the electron jumps from n = 3 to n = 2, and its wavelength. (hc = 1240 eV nm)\n(b) To which series does this line belong, and in which region of the spectrum does it lie?\n(c) Which series of the hydrogen spectrum lies in the ultraviolet region?")
b.q("SA", "C", RO, "A ray of light passes through an equilateral glass prism (angle of prism 60°) in the position of minimum deviation. The refractive index of the glass is √2.\n(a) Find the angle of minimum deviation.\n(b) Find the angle of incidence in this position.\n(c) What happens to the angle of minimum deviation if the prism is immersed in water?")

# ── SECTION D — CASE STUDY ──
b.q("CBQ", "D", CE, "When a switch is pressed, a room light comes on almost instantly, although the free electrons in the copper wires actually drift very slowly. When an electric field is set up along a wire, each free electron gains a small average velocity opposite to the field, superimposed on its fast random motion. Consider a copper wire of cross-sectional area 1.0 × 10⁻⁶ m² carrying a current of 1.6 A. The number density of free electrons in copper is 8 × 10²⁸ m⁻³ and e = 1.6 × 10⁻¹⁹ C.\n(a) Calculate the drift speed of the electrons in the wire.\n(b) Why does the light come on almost at once even though the drift speed is so small?\n(c) How does the resistivity of copper change when its temperature rises? Explain why.\nOR\n(c) Why are alloys such as nichrome, rather than pure metals, used for the heating elements of electric heaters?")
b.q("CBQ", "D", AT, "In a hydrogen discharge tube, electrons are knocked into higher energy levels of the hydrogen atoms and then fall back to lower levels, emitting light of definite wavelengths. The energy of the atom in the nth level is Eₙ = −13.6/n² eV. (hc = 1240 eV nm)\n(a) How much energy is needed to remove the electron completely from a hydrogen atom that is in the n = 2 level?\n(b) Electrons are excited up to the n = 4 level. How many different spectral lines can be emitted as they return to the ground state?\n(c) Calculate the wavelength of the longest-wavelength line of the Lyman series.\nOR\n(c) State Bohr's quantisation condition for the angular momentum of the electron, and give one limitation of Bohr's model.")

# ── SECTION E — LA ──
b.q("LA", "E", EC, "(a) State Gauss's law in electrostatics. Use it to derive an expression for the electric field due to an infinitely long straight wire with uniform linear charge density λ.\n(b) A closed surface encloses charges of +3 μC and −1 μC. Find the net electric flux through the surface. (ε₀ = 8.85 × 10⁻¹² C² N⁻¹ m⁻²)\nOR\n(a) Derive an expression for the electric field at a point on the axial line of an electric dipole, far from the dipole.\n(b) A dipole of moment 4 × 10⁻⁹ C m is placed in a uniform electric field of 2 × 10⁴ N/C with its axis at 30° to the field. Find the torque acting on it.")
b.q("LA", "E", RO, "(a) Derive the relation between the object distance, the image distance, the refractive indices of the two media and the radius of curvature for refraction at a convex spherical surface.\n(b) A thin double convex lens of glass (refractive index 1.5) has both faces of radius of curvature 20 cm. Find its focal length in air. What will its focal length be when it is placed in water of refractive index 4/3?\nOR\n(a) Draw a labelled ray diagram of an astronomical telescope in normal adjustment and write the expression for its magnifying power.\n(b) A telescope has an objective of focal length 150 cm and an eyepiece of focal length 5 cm. Find its magnifying power and the distance between the two lenses in normal adjustment.")
b.q("LA", "E", NU, "(a) Draw the curve showing how the binding energy per nucleon varies with mass number. Use it to explain why energy is released both in the fission of heavy nuclei and in the fusion of light nuclei.\n(b) Calculate the binding energy and the binding energy per nucleon of a ⁴₂He nucleus. (Mass of ⁴₂He atom = 4.002603 u, mass of ¹₁H atom = 1.007825 u, mass of neutron = 1.008665 u, 1 u = 931.5 MeV/c²)\nOR\n(a) State three properties of the nuclear force.\n(b) Show that the density of nuclear matter is the same for all nuclei, whatever their mass number.")

b.save()
