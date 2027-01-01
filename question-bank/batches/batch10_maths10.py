"""Batch 10 — Class 10 Mathematics: one more paper's worth (plus spares), spread over all chapters. Run once."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2]))
from mock_bank_add import Batch

b = Batch("maths10")
RN, PO, LE, QE, AP = "Real Numbers", "Polynomials", "Pair of Linear Equations in Two Variables", "Quadratic Equations", "Arithmetic Progressions"
TR, CG, TG, AT = "Triangles", "Coordinate Geometry", "Introduction to Trigonometry", "Some Applications of Trigonometry"
CI, AC, SV, ST, PR = "Circles", "Areas Related to Circles", "Surface Areas and Volumes", "Statistics", "Probability"

# ── SECTION A — MCQ ──
b.m("A", RN, "The HCF of two numbers is 9 and their LCM is 360. If one of the numbers is 45, the other number is:", "72", "81", "36", "90", "A")
b.m("A", PO, "If α and β are the zeroes of the polynomial 2x² − 8x + 6, then the value of αβ(α + β) is:", "6", "12", "24", "3", "B")
b.m("A", LE, "For what value of k will the equations 3x + ky = 7 and 6x + 10y = 14 have infinitely many solutions?", "10", "2", "5", "20", "C")
b.m("A", QE, "The roots of the equation 4x² − 12x + 9 = 0 are:", "real and distinct", "not real", "irrational and distinct", "real and equal", "D")
b.m("A", AP, "The 15th term of the AP 7, 11, 15, 19, … is:", "63", "67", "59", "60", "A")
b.m("A", TR, "In ΔABC, D and E are points on AB and AC such that DE ∥ BC. If AD = 3 cm, DB = 4.5 cm and AE = 2 cm, then EC is:", "2.5 cm", "3 cm", "4 cm", "6 cm", "B")
b.m("A", CG, "The distance of the point (−5, 12) from the origin is:", "7 units", "17 units", "13 units", "12 units", "C")
b.m("A", TG, "If sec θ = 13/12, then tan θ is equal to:", "12/5", "13/5", "5/13", "5/12", "D")
b.m("A", AT, "From a point on level ground 40 m away from the foot of a tower, the angle of elevation of the top of the tower is 45°. The height of the tower is:", "40 m", "20 m", "40√3 m", "40/√3 m", "A")
b.m("A", CI, "The length of the tangent drawn to a circle from a point 25 cm away from its centre is 24 cm. The radius of the circle is:", "1 cm", "12 cm", "7 cm", "49 cm", "C")
b.m("A", AC, "The perimeter of a semicircular protractor of diameter 14 cm is (use π = 22/7):", "22 cm", "44 cm", "29 cm", "36 cm", "D")
b.m("A", SV, "The volume of a solid hemisphere of radius 21 cm is (use π = 22/7):", "38808 cm³", "19404 cm³", "9702 cm³", "2772 cm³", "B")
b.m("A", ST, "The mode of the data 5, 8, 3, 8, 6, 5, 8, 2 is:", "8", "5", "6", "3", "A")
b.m("A", PR, "A jar holds 24 marbles, some green and the rest blue. If the probability of picking a green marble at random is 2/3, the number of blue marbles in the jar is:", "16", "12", "6", "8", "D")

b.ar("A", PO, "The polynomial x² + 4x + 5 has no real zeroes.", "Every quadratic polynomial has two real zeroes.", "C")
b.ar("A", AP, "The sum of the first 20 odd natural numbers is 400.", "The sum of the first n terms of an AP with first term a and common difference d is (n/2)[2a + (n − 1)d].", "A")

# ── SECTION B — VSA ──
b.q("VSA", "B", PO, "One zero of the quadratic polynomial x² − 9x + k is twice the other. Find the value of k.")
b.q("VSA", "B", LE, "Solve the pair of equations 2x + 3y = 12 and x − y = 1 by the substitution method.")
b.q("VSA", "B", TG, "Evaluate: (sin²30° + cos²45°) ÷ tan²60°")
b.q("VSA", "B", CI, "A quadrilateral ABCD is drawn so that all four of its sides touch a circle. If AB = 6 cm, BC = 7 cm and CD = 4 cm, find the length of AD, giving the reason for each step.")
b.q("VSA", "B", PR, "Two coins are tossed together. Find the probability of getting (i) at least one head, (ii) no head.")

# ── SECTION C — SA ──
b.q("SA", "C", RN, "Using prime factorisation, find the HCF and the LCM of 120, 144 and 204.")
b.q("SA", "C", QE, "(a) Find the roots of 3x² − 5x + 2 = 0 by factorisation.\n(b) Find the value of k for which the equation kx² − 6x + 1 = 0 has two equal roots.")
b.q("SA", "C", TR, "At a certain time of day, a vertical pole 6 m high casts a shadow 4 m long on level ground, and at the same time a tower casts a shadow 28 m long. Name the similarity criterion that shows the two triangles formed are similar, and find the height of the tower.")
b.q("SA", "C", CG, "Find the ratio in which the point (−1, 6) divides the line segment joining the points (−3, 10) and (6, −8).")
b.q("SA", "C", TG, "Prove that (1 + tan²θ)(1 − sin θ)(1 + sin θ) = 1.")
b.q("SA", "C", ST, "Find the mean of the following distribution:\nClass:      0–10   10–20   20–30   30–40   40–50\nFrequency:   4       6       10       6       4")

# ── SECTION D — LA ──
b.q("LA", "D", AT, "From the top of a building 60 m high, the angles of depression of the top and the foot of a tower standing on the same level ground are 30° and 60° respectively. Find the height of the tower and the distance between the building and the tower.\nOR\nA kite is flying at a height of 60 m above the ground. Its string is tied to a peg on the ground and makes an angle of 60° with the ground. Find the length of the string, assuming there is no slack. If the kite stays at the same height but the string is let out until it makes an angle of 45° with the ground, by how much has the length of the string increased?")
b.q("LA", "D", SV, "A toy is in the shape of a cone of radius 3.5 cm mounted on a hemisphere of the same radius. The total height of the toy is 15.5 cm. Find the total surface area of the toy. (Use π = 22/7)\nOR\nFrom a solid cylinder of radius 7 cm and height 20 cm, a hemisphere of radius 7 cm is scooped out of each end. Find the total surface area of the remaining solid. (Use π = 22/7)")
b.q("LA", "D", ST, "Find the median of the following data:\nMarks:             0–20   20–40   40–60   60–80   80–100\nNumber of students:  6       8       12      10       4\nOR\nThe mean of the following distribution is 26. Find the missing frequency f.\nClass:      0–10   10–20   20–30   30–40   40–50\nFrequency:   6       10       f       12       7")
b.q("LA", "D", LE, "A shopkeeper sells 3 pens and 2 notebooks for ₹110, and 4 pens and 5 notebooks for ₹205. Form a pair of linear equations and find the price of one pen and of one notebook.\nOR\nSolve the pair of equations x + y = 6 and x − y = 2 graphically. Find the coordinates of the vertices of the triangle formed by these two lines and the x-axis, and find the area of this triangle.")

# ── SECTION E — CASE STUDY ──
b.q("CBQ", "E", AP, "Riya decides to save money every week for a school trip. She saves ₹50 in the first week and increases her saving by ₹20 every week after that.\n(a) How much does she save in the 10th week?\n(b) Find the total amount she saves in the first 10 weeks.\n(c) In which week will her saving for that week be ₹450?\nOR\n(c) In how many weeks will her total savings reach ₹4800?")
b.q("CBQ", "E", CG, "A town park is drawn on a coordinate grid in which each unit represents 10 m. The swings are at A(2, 3) and the slide is at B(8, 11). A drinking-water fountain is to be placed exactly halfway between them.\n(a) Find the distance between the swings and the slide in grid units and in metres.\n(b) Find the coordinates of the fountain.\n(c) A bench is placed on AB so that it divides AB in the ratio 1 : 3 from A. Find its coordinates.\nOR\n(c) Find the coordinates of the point that divides AB internally in the ratio 3 : 1.")
b.q("CBQ", "E", PR, "For a lucky draw at a school fair, 60 cards numbered 1 to 60 are put in a box and mixed well. One card is drawn at random.\n(a) Find the probability that the number on the card is divisible by 5.\n(b) Find the probability that the number is a perfect square.\n(c) Find the probability that the number is a prime number.\nOR\n(c) Find the probability that the number is a multiple of both 3 and 4.")

b.save()
