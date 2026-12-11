"""Batch 07 — Class 10 Mathematics: two more papers' worth (plus spares), weighted to chapters with no fresh questions. Run once."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2]))
from mock_bank_add import Batch

b = Batch("maths10")
RN, PO, LE, QE, AP = "Real Numbers", "Polynomials", "Pair of Linear Equations in Two Variables", "Quadratic Equations", "Arithmetic Progressions"
TR, CG, TG, AT = "Triangles", "Coordinate Geometry", "Introduction to Trigonometry", "Some Applications of Trigonometry"
CI, AC, SV, ST, PR = "Circles", "Areas Related to Circles", "Surface Areas and Volumes", "Statistics", "Probability"

# ── SECTION A — MCQ ──
b.m("A", RN, "The HCF of 96 and 404 is 4. The LCM of 96 and 404 is:", "9696", "4848", "38784", "2424", "A")
b.m("A", RN, "The least number which, when divided by 12, 15 and 20, leaves a remainder of 4 in each case is:", "56", "64", "124", "60", "B")
b.m("A", RN, "Which of the following numbers is irrational?", "√(9/16)", "3 + √25", "√12 / √3", "2√5 / 5", "D")
b.m("A", PO, "If the product of the zeroes of the polynomial ax² − 6x − 6 is 4, then the value of a is:", "3/2", "−3/2", "2/3", "−2/3", "B")
b.m("A", PO, "A quadratic polynomial whose zeroes are 2 + √3 and 2 − √3 is:", "x² + 4x + 1", "x² − 4x − 1", "x² − 4x + 1", "x² + 4x − 1", "C")
b.m("A", PO, "If one zero of the polynomial x² − 10x + k is four times the other, then the value of k is:", "8", "24", "20", "16", "D")
b.m("A", LE, "The pair of linear equations 4x − 5y = 7 and 12x − 15y = 21 has:", "no solution", "a unique solution", "exactly two solutions", "infinitely many solutions", "D")
b.m("A", LE, "The value of p for which the pair of equations 2x + py = 4 and 5x − 10y = 3 has no solution is:", "−4", "4", "10", "−10", "A")
b.m("A", LE, "If 3x + 4y = 18 and 4x + 3y = 17, then the value of x + y is:", "7", "5", "35", "1", "B")
b.m("A", QE, "The roots of the quadratic equation 6x² − x − 2 = 0 are:", "2/3 and 1/2", "−2/3 and 1/2", "2/3 and −1/2", "3/2 and −2", "C")
b.m("A", QE, "The values of k for which the quadratic equation 4x² + kx + 9 = 0 has two equal roots are:", "±6", "±12", "±36", "±3", "B")
b.m("A", QE, "Which of the following quadratic equations has no real roots?", "x² − 6x + 9 = 0", "2x² + 3x − 5 = 0", "x² − 3x − 4 = 0", "3x² − 2x + 4 = 0", "D")
b.m("A", AP, "The sum of the first 15 terms of the AP 8, 5, 2, −1, ... is:", "−195", "195", "−165", "−210", "A")
b.m("A", AP, "The number of three-digit numbers that are divisible by 9 is:", "99", "101", "100", "90", "C")
b.m("A", CG, "The distance between the points (−3, 7) and (5, 1) is:", "10 units", "14 units", "8 units", "2√5 units", "A")
b.m("A", CG, "The mid-point of the line segment joining the points (−7, 3) and (1, −9) is:", "(−4, −6)", "(−3, −3)", "(3, 3)", "(−6, −6)", "B")
b.m("A", CG, "A(−1, 0), B(3, 1), C(2, 2) and D(x, 1) are the vertices of a parallelogram ABCD, taken in order. The value of x is:", "2", "0", "−2", "−1", "C")
b.m("A", TG, "If cosec θ = 13/5, where θ is an acute angle, then cot θ is equal to:", "5/12", "12/13", "13/12", "12/5", "D")
b.m("A", TG, "The value of sec² 60° − tan² 60° + 2 sin 30° is:", "2", "1", "3", "0", "A")
b.m("A", TG, "If 2 cos θ = √3, where θ is an acute angle, then the value of 3 sin θ − 4 sin³ θ is:", "0", "1/2", "1", "√3/2", "C")
b.m("A", AT, "From a point on level ground 15 m away from the foot of a vertical wall, the angle of elevation of the top of the wall is 60°. The height of the wall is:", "15 m", "5√3 m", "15√3 m", "30 m", "C")
b.m("A", PR, "Twenty cards numbered 2 to 21 are well shuffled and one card is drawn at random. The probability that the number on it is a multiple of 4 is:", "1/5", "1/4", "1/2", "3/10", "B")
b.m("A", PR, "Three fair coins are tossed together. The probability of getting exactly two heads is:", "1/2", "1/4", "1/8", "3/8", "D")
b.m("A", PR, "A fair die is thrown once. The probability of getting a number greater than 4 or less than 2 is:", "1/2", "1/3", "2/3", "1/6", "A")
b.m("A", TR, "ΔABC ~ ΔDEF with BC = 9 cm and EF = 6 cm. If AB = 7.5 cm, then DE is equal to:", "5 cm", "4.5 cm", "11.25 cm", "6 cm", "A")
b.m("A", CI, "Two concentric circles have radii 10 cm and 6 cm. The length of the chord of the larger circle which touches the smaller circle is:", "8 cm", "12 cm", "16 cm", "20 cm", "C")
b.m("A", ST, "The mean of 12 observations is 15. If each observation is increased by 3, the new mean is:", "15", "18", "45", "5", "B")

b.ar("A", QE, "The quadratic equation 2x² − 5x + 4 = 0 has no real roots.", "The discriminant of 2x² − 5x + 4 = 0 is negative.", "A")
b.ar("A", AP, "The 20th term of the AP 3, 7, 11, 15, ... is 79.", "The sum of the first n terms of an AP is (n/2)[2a + (n − 1)d].", "B")
b.ar("A", CG, "The point (3, −4) is at a distance of 5 units from the origin.", "The distance of a point P(x, y) from the origin is x² + y².", "C")
b.ar("A", RN, "The HCF of any two consecutive even numbers is 1.", "The HCF of any two consecutive natural numbers is 1.", "D")

# ── SECTION B — VSA ──
b.q("VSA", "B", RN, "Using prime factorisation, find the smallest natural number that is exactly divisible by each of 28, 42 and 63. Also find the greatest natural number that divides all three of them exactly.")
b.q("VSA", "B", PO, "Find the zeroes of the quadratic polynomial 5x² − 3x − 2 and verify the relationship between the zeroes and the coefficients.")
b.q("VSA", "B", LE, "Solve the following pair of linear equations by the elimination method:\n3x − 2y = 4\n2x + 3y = 7")
b.q("VSA", "B", QE, "Find the discriminant of the quadratic equation 5x² − 4x − 1 = 0 and state the nature of its roots. If the roots are real, find them.")
b.q("VSA", "B", AP, "Which term of the AP 21, 18, 15, ... is −81? Is 0 a term of this AP? Give a reason.")
b.q("VSA", "B", CG, "Find a relation between x and y such that the point P(x, y) is equidistant from the points A(3, 1) and B(−1, 5).")
b.q("VSA", "B", TG, "If sin A = 1/2 and cos B = 1/2, where A and B are acute angles, find the values of sin (A + B) and cos (B − A).")
b.q("VSA", "B", PR, "One letter is chosen at random from the letters of the word PROBABILITY. Find the probability that the letter chosen is (a) B, (b) a vowel. (Treat Y as a consonant.)")
b.q("VSA", "B", ST, "The marks obtained by 40 students in a class test are given below. Find the median marks.\nMarks: 0-10, 10-20, 20-30, 30-40, 40-50\nNumber of students: 5, 7, 16, 8, 4")

# ── SECTION C — SA ──
b.q("SA", "C", RN, "Prove that √3 is an irrational number. Hence show that 2 + 5√3 is also irrational.")
b.q("SA", "C", RN, "A florist has 156 roses and 204 lilies. She wants to make bouquets so that every bouquet has the same number of flowers, each bouquet has flowers of only one kind, and all the flowers are used in as few bouquets as possible. Find the number of flowers in each bouquet and the total number of bouquets. Use prime factorisation.")
b.q("SA", "C", PO, "If α and β are the zeroes of the polynomial 3x² + 5x − 2, find the values of (a) (α − β)² and (b) α³ + β³, without finding the zeroes. Then verify your answer to (a) by finding the zeroes.")
b.q("SA", "C", LE, "A fraction becomes 1/2 if 1 is added to both its numerator and denominator. It becomes 1/5 if 5 is subtracted from both its numerator and denominator. Find the fraction.")
b.q("SA", "C", QE, "Find two consecutive positive even integers whose product is 168, by forming and solving a quadratic equation.")
b.q("SA", "C", AP, "The 3rd term of an AP is 16, and its 7th term exceeds its 5th term by 12. Find the AP and the sum of its first 15 terms.")
b.q("SA", "C", CG, "Find the ratio in which the point P(2, y) divides the line segment joining the points A(−4, 7) and B(5, −5). Hence find the value of y.")
b.q("SA", "C", CG, "Using the distance formula, show that the points A(1, 1), B(5, 4), C(2, 8) and D(−2, 5), taken in order, are the vertices of a square.")
b.q("SA", "C", TG, "Prove that tan² A − sin² A = tan² A · sin² A. Verify the identity for A = 60°.")
b.q("SA", "C", PR, "Thirty cards numbered 3, 4, 5, ..., 32 are put in a box and mixed well. One card is drawn at random. Find the probability that the number on the card is\n(a) a prime number,\n(b) a perfect square,\n(c) divisible by both 2 and 5.")
b.q("SA", "C", ST, "Find the mean of the following frequency distribution:\nClass: 0-20, 20-40, 40-60, 60-80, 80-100\nFrequency: 7, 11, 15, 10, 7")

# ── SECTION D — LA ──
b.q("LA", "D", QE, "A shopkeeper buys a number of identical books for ₹1200. If he had bought 10 more books for the same amount, each book would have cost him ₹20 less. Form a quadratic equation and find the number of books he bought.\nOR\nThe hypotenuse of a right-angled triangle is 25 cm and the difference between the lengths of the other two sides is 17 cm. Form a quadratic equation and find the lengths of the other two sides.")
b.q("LA", "D", AP, "Kavya starts a jogging plan. She runs 1.5 km on the first day and increases the distance by 0.25 km every day.\n(a) On which day will she first run 5 km?\n(b) What total distance will she cover in the first 15 days?\n(c) How much farther does she run on the 11th day than on the 3rd day?\nOR\nThe sum of three numbers in AP is 24 and their product is 440. Find the numbers. Taking these numbers as the first three terms of an increasing AP, find the sum of its first 10 terms.")
b.q("LA", "D", LE, "Solve the following pair of linear equations graphically:\nx + y = 6\n2x − y = 0\nFind the coordinates of the vertices of the triangle formed by these lines and the x-axis, and find the area of this triangle.\nOR\nMr. Iyer withdrew ₹2000 from a bank in ₹50 and ₹100 notes, 25 notes in all. Form a pair of linear equations and find how many notes of each kind he received. If instead he had received the same amount in 30 notes of these two kinds, how many ₹50 notes would there have been?")
b.q("LA", "D", TR, "(a) ΔABC ~ ΔPQR, and AD and PM are the medians of the two triangles drawn to the sides BC and QR respectively. Prove that AB/PQ = AD/PM.\n(b) In the above, if AB = 9 cm, PQ = 6 cm and AD = 7.5 cm, find PM.")
b.q("LA", "D", AT, "A hot-air balloon rises vertically from a point A on level ground. An observer stands at a point B on the ground, 120 m from A. At one instant the angle of elevation of the balloon from B is 30°, and some time later it is 60°. Find the height through which the balloon rose between the two observations. (Use √3 = 1.732)\nOR\nFrom the top of a tower 100 m high, a man observes a car moving towards the foot of the tower along a straight level road. The angle of depression of the car changes from 30° to 45° in 12 seconds. Find the distance travelled by the car in this time and its speed in m/s. (Use √3 = 1.732)")
b.q("LA", "D", SV, "From a solid metal cylinder of radius 3 cm and height 10 cm, a hemisphere of radius 3 cm is scooped out from each end. Find (a) the volume of the remaining solid and (b) its total surface area. (Use π = 3.14)\nOR\nA solid is made of a right circular cone of height 4 cm standing on one end of a solid cylinder of height 10 cm. The cone and the cylinder both have radius 3 cm. Find (a) the total surface area and (b) the volume of the solid. (Use π = 3.14)")
b.q("LA", "D", ST, "The weekly wages (in ₹) of 60 workers in a factory are given below:\nWages (₹): 100-120, 120-140, 140-160, 160-180, 180-200\nNumber of workers: 5, 15, 20, 12, 8\nFind the median and the mean of the weekly wages.\nOR\nThe mean of the following distribution is 24.5. Find the missing frequency p, and write the modal class.\nClass: 0-10, 10-20, 20-30, 30-40, 40-50\nFrequency: 8, 12, p, 15, 5")

# ── SECTION E — CASE STUDY ──
b.q("CBQ", "E", QE, "A housing society plans a rectangular children's park whose length is 10 m more than its breadth. The area of the park is to be 600 m². Let the breadth be x metres.\n(a) Write the quadratic equation that describes the situation.\n(b) Find the length and the breadth of the park.\n(c) The park is to be fenced all round at ₹45 per metre. Find the cost of fencing.\nOR\n(c) Find the discriminant of the equation in (a) and state the nature of its roots.")
b.q("CBQ", "E", AP, "A new bakery sold 40 cakes in its first week. Because of good reviews, it sold 6 more cakes each week than in the week before.\n(a) How many cakes did it sell in the 10th week?\n(b) In which week did it sell 130 cakes?\n(c) Find the total number of cakes sold in the first 12 weeks.\nOR\n(c) How many more cakes were sold in the 20th week than in the 8th week?")
b.q("CBQ", "E", CG, "On a plan of a school playground drawn on a coordinate grid (1 unit = 1 m), Ravi stands at R(2, 3) and Simran stands at S(8, −5). The sports teacher places a flag exactly half-way between them.\n(a) Find the distance between Ravi and Simran.\n(b) Find the coordinates of the flag.\n(c) A cone is placed on the line segment RS so that it divides RS in the ratio 1 : 3 from R. Find the coordinates of the cone.\nOR\n(c) Find the point on the x-axis which is equidistant from R and S.")
b.q("CBQ", "E", PR, "A shop runs a festival offer. A box contains 50 identical sealed coupons: 5 give ₹100 off, 10 give ₹50 off, 15 give ₹20 off and the rest say 'Better luck next time'. A customer draws one coupon at random.\n(a) Find the probability that the coupon gives ₹100 off.\n(b) Find the probability that the coupon gives no discount.\n(c) Find the probability that the coupon gives a discount of at least ₹50.\nOR\n(c) The first customer draws a ₹100-off coupon and keeps it. Find the probability that the next customer also draws a ₹100-off coupon.")
b.q("CBQ", "E", AT, "A fire engine has an extendable ladder whose foot is fixed on the engine 2 m above the ground. When fully extended, the ladder is 20 m long.\n(a) If the fully extended ladder is inclined at 60° to the horizontal, how high above the ground does its top reach? (Use √3 = 1.732)\n(b) In the position in (a), what is the horizontal distance between the foot and the top of the ladder?\n(c) At what angle to the horizontal must the fully extended ladder be set so that its top just reaches a window 12 m above the ground?\nOR\n(c) If the fully extended ladder is inclined at 45° to the horizontal, how high above the ground does its top reach? (Use √2 = 1.414)")

b.save()
