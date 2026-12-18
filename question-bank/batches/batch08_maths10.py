"""Batch 08 — Class 10 Mathematics: one more paper's worth (plus spares), spread over all chapters. Run once."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2]))
from mock_bank_add import Batch

b = Batch("maths10")
RN, PO, LE, QE, AP = "Real Numbers", "Polynomials", "Pair of Linear Equations in Two Variables", "Quadratic Equations", "Arithmetic Progressions"
TR, CG, TG, AT = "Triangles", "Coordinate Geometry", "Introduction to Trigonometry", "Some Applications of Trigonometry"
CI, AC, SV, ST, PR = "Circles", "Areas Related to Circles", "Surface Areas and Volumes", "Statistics", "Probability"

# ── SECTION A — MCQ ──
b.m("A", RN, "The HCF of 135 and 225 is:", "45", "15", "75", "9", "A")
b.m("A", RN, "The prime factorisation of 540 is:", "2³ × 3² × 5", "2² × 3² × 15", "2² × 3³ × 5", "2 × 3³ × 10", "C")
b.m("A", PO, "If one zero of the polynomial 3x² − 8x + k is the reciprocal of the other, then the value of k is:", "8", "−3", "1/3", "3", "D")
b.m("A", PO, "The graph of a quadratic polynomial p(x) is a parabola that opens upwards and just touches the x-axis at one point. The number of zeroes of p(x) is:", "0", "1", "2", "3", "B")
b.m("A", LE, "If 2x + 3y = 12 and 3x + 2y = 13, then the value of x − y is:", "5", "−1", "1", "25", "C")
b.m("A", QE, "The roots of the quadratic equation x² − 2x − 15 = 0 are:", "5 and −3", "−5 and 3", "5 and 3", "−5 and −3", "A")
b.m("A", QE, "The discriminant of the quadratic equation 3x² + 5x − 2 = 0 is:", "1", "49", "19", "−19", "B")
b.m("A", AP, "The 12th term of the AP 50, 46, 42, ... is:", "2", "10", "−2", "6", "D")
b.m("A", AP, "The sum of the first 12 terms of the AP 3, 7, 11, 15, ... is:", "264", "276", "300", "312", "C")
b.m("A", TR, "If the corresponding angles of two triangles are equal, the two triangles are similar by the criterion:", "AAA", "SSS", "SAS", "RHS", "A")
b.m("A", CG, "The distance between the points (2, −5) and (−4, 3) is:", "8 units", "10 units", "√10 units", "14 units", "B")
b.m("A", TG, "If tan θ = 8/15, where θ is an acute angle, then cos θ is equal to:", "8/17", "17/15", "15/8", "15/17", "D")
b.m("A", AT, "The length of the shadow of a vertical pole on level ground is √3 times the height of the pole. The angle of elevation of the Sun is:", "30°", "45°", "60°", "90°", "A")
b.m("A", AC, "Each wheel of a toy cart has a diameter of 70 cm. The distance covered by the cart when each wheel makes 10 complete revolutions is: (Use π = 22/7)", "2.2 m", "11 m", "22 m", "44 m", "C")
b.m("A", SV, "The radii of two spheres are in the ratio 2 : 3. The ratio of their volumes is:", "4 : 9", "8 : 27", "2 : 3", "16 : 81", "B")
b.m("A", ST, "For a grouped frequency distribution, the mode is 36 and the mean is 30. Using the empirical relationship, the median is:", "33", "34", "31", "32", "D")
b.m("A", PR, "A fair die is thrown once. The probability of getting a multiple of 3 is:", "1/6", "1/2", "1/3", "2/3", "C")
b.m("A", CI, "A point P is 13 cm from the centre of a circle of radius 5 cm. The length of the tangent drawn from P to the circle is:", "12 cm", "8 cm", "18 cm", "√194 cm", "A")

b.ar("A", PO, "The sum of the zeroes of the polynomial 2x² − 8x + 5 is −4.", "The sum of the zeroes of the polynomial ax² + bx + c (a ≠ 0) is −b/a.", "D")
b.ar("A", CI, "The two tangents drawn to a circle from an external point are equal in length.", "The tangent at any point of a circle is parallel to the radius through the point of contact.", "C")

# ── SECTION B — VSA ──
b.q("VSA", "B", ST, "Find the modal class and the median class of the following frequency distribution:\nClass: 0-10, 10-20, 20-30, 30-40, 40-50\nFrequency: 5, 12, 10, 8, 5")
b.q("VSA", "B", SV, "A right circular cone has height 24 cm and base radius 7 cm. Find its slant height and its curved surface area. (Use π = 22/7)")
b.q("VSA", "B", AT, "A point on level ground is 20√3 m away from the foot of a vertical tower. The angle of elevation of the top of the tower from this point is 30°. Find the height of the tower.")
b.q("VSA", "B", AC, "Find the area of a sector of a circle of radius 7 cm whose central angle is 72°. (Use π = 22/7)")
b.q("VSA", "B", TR, "In ΔPQR, X and Y are points on the sides PQ and PR respectively such that XY ∥ QR. If PX = 4 cm, XQ = 6 cm and PY = 5 cm, find YR and PR.")
b.q("VSA", "B", LE, "For what values of k does the pair of linear equations kx + 2y = 5 and 3x + y = 1 have a unique solution? Give a reason.")

# ── SECTION C — SA ──
b.q("SA", "C", RN, "Using prime factorisation, find the HCF and the LCM of 12, 45 and 75.")
b.q("SA", "C", PO, "The sum of the zeroes of p(x) = 2x² + kx − 15 is 7/2. Find the value of k. Hence factorise p(x), find both of its zeroes and check that their product equals the constant term divided by the coefficient of x².")
b.q("SA", "C", LE, "The cost of 4 kg of apples and 3 kg of grapes is ₹520, and the cost of 3 kg of apples and 4 kg of grapes is ₹530. Form a pair of linear equations and find the cost of 1 kg of apples and 1 kg of grapes.")
b.q("SA", "C", TG, "Prove that sin⁴ θ − cos⁴ θ = 1 − 2 cos² θ. Hence find the value of sin⁴ 60° − cos⁴ 60°.")
b.q("SA", "C", CG, "Find the coordinates of the point P that divides the line segment joining A(−2, 3) and B(8, −7) internally in the ratio 2 : 3. Also find the length of AB.")
b.q("SA", "C", PR, "A bag contains 50 identical discs numbered 1 to 50. One disc is drawn at random. Find the probability that the number on it is\n(a) divisible by both 2 and 3,\n(b) a two-digit number,\n(c) a number whose digits add up to 5.")
b.q("SA", "C", CI, "Prove that the tangents drawn at the ends of a chord of a circle make equal angles with the chord.")

# ── SECTION D — LA ──
b.q("LA", "D", AT, "An aircraft is flying horizontally at a constant height of 900√3 m above level ground. From a point on the ground, the angle of elevation of the aircraft is 60°. After 12 seconds, the angle of elevation from the same point becomes 30°. Find the speed of the aircraft in m/s and in km/h.\nOR\nFrom the top of a building 10 m high, the angle of elevation of the top of a tower is 30° and the angle of depression of the foot of the tower is 45°. Find the distance between the building and the tower, and the height of the tower. (Take √3 = 1.732)")
b.q("LA", "D", QE, "The product of Ravi's age 5 years ago and his age 7 years from now is 160. Form a quadratic equation and find his present age.\nOR\nA two-digit number is four times the sum of its digits and also twice the product of its digits. Form the necessary equations and find the number.")
b.q("LA", "D", SV, "A tent is in the shape of a right circular cylinder of height 3 m and base diameter 14 m, surmounted by a cone of the same base and slant height 10 m. Find the area of canvas needed to make the tent, and the cost of the canvas at ₹50 per m². (Use π = 22/7)\nOR\nA juice glass is cylindrical in shape with an inner diameter of 6 cm and a height of 12 cm, but its bottom has a raised hemispherical portion of the same diameter. Find the apparent capacity of the glass and its actual capacity. (Use π = 3.14)")
b.q("LA", "D", ST, "The median of the following distribution is 35 and the sum of all the frequencies is 70. Find the values of x and y.\nClass: 0-10, 10-20, 20-30, 30-40, 40-50, 50-60\nFrequency: 5, x, 15, 20, y, 8\nOR\nFind the mean and the mode of the following frequency distribution:\nClass: 10-20, 20-30, 30-40, 40-50, 50-60\nFrequency: 4, 10, 16, 10, 4")

# ── SECTION E — CBQ ──
b.q("CBQ", "E", TG, "A painter leans a straight ladder against a vertical wall. The foot of the ladder is 2.4 m from the wall on level ground, and the top of the ladder touches the wall at a height of 3.2 m. Let θ be the angle that the ladder makes with the ground.\n(a) Find the length of the ladder.\n(b) Find sin θ and cos θ.\n(c) Find the value of tan θ + cot θ.\nOR\n(c) Find the value of sec θ − tan θ.")
b.q("CBQ", "E", PO, "A small business finds that its weekly profit (in thousands of rupees) when it makes x hundred items is given by p(x) = −x² + 10x − 16.\n(a) Find the zeroes of p(x). What do they tell the business?\n(b) Find the sum and the product of the zeroes and verify them using the coefficients of p(x).\n(c) Find the profit when 500 items are made.\nOR\n(c) Find a quadratic polynomial whose zeroes are each one more than the zeroes of p(x).")
b.q("CBQ", "E", RN, "Two buses start from the same depot at 8:00 a.m. Bus A leaves the depot again every 15 minutes and bus B every 20 minutes.\n(a) Write 15 and 20 as products of prime factors.\n(b) At what time will the two buses next leave the depot together?\n(c) A third bus C leaves the same depot every 25 minutes, also starting at 8:00 a.m. At what time will all three buses next leave together?\nOR\n(c) Find the HCF of 15 and 20 and verify that HCF × LCM = 15 × 20.")

b.save()
