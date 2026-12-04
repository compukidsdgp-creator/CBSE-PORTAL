"""Batch 06 — Class 10 Mathematics: one more paper's worth (plus spares), weighted to thinner chapters. Run once."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2]))
from mock_bank_add import Batch

b = Batch("maths10")
RN, PO, LE, QE, AP = "Real Numbers", "Polynomials", "Pair of Linear Equations in Two Variables", "Quadratic Equations", "Arithmetic Progressions"
TR, CG, TG, AT = "Triangles", "Coordinate Geometry", "Introduction to Trigonometry", "Some Applications of Trigonometry"
CI, AC, SV, ST, PR = "Circles", "Areas Related to Circles", "Surface Areas and Volumes", "Statistics", "Probability"

# ── SECTION A — MCQ ──
b.m("A", TR, "D and E are points on the sides AB and AC of ΔABC such that AD = 6 cm, DB = 9 cm, AE = 4 cm and EC = 6 cm. Which of the following is true?", "DE ⊥ BC", "DE ∥ BC", "DE = BC/2", "ΔADE ≅ ΔABC", "B")
b.m("A", TR, "If ΔPQR ~ ΔXYZ, ∠P = 50° and ∠Y = 70°, then ∠R is equal to:", "50°", "70°", "60°", "120°", "C")
b.m("A", TR, "In ΔABC and ΔDEF, AB/DE = BC/EF and ∠B = ∠E. The two triangles are similar by the criterion:", "AAA", "SSS", "ASA", "SAS", "D")
b.m("A", AC, "The area of a circle is equal to the sum of the areas of two circles of radii 5 cm and 12 cm. The radius of this circle is:", "17 cm", "13 cm", "7 cm", "15 cm", "B")
b.m("A", AC, "The perimeter of a sector of a circle of radius 7 cm with central angle 90° is: (Use π = 22/7)", "11 cm", "18 cm", "25 cm", "39 cm", "C")
b.m("A", AC, "If the radius of a circle is made three times its original value, its area becomes:", "3 times", "27 times", "6 times", "9 times", "D")
b.m("A", AC, "The angle swept out by the minute hand of a clock in 25 minutes is:", "150°", "125°", "175°", "300°", "A")
b.m("A", AT, "The angle of elevation of the top of a tower from a point on level ground is 30°. On walking 20 m towards the tower, the angle of elevation becomes 60°. The height of the tower is:", "10 m", "10√3 m", "20√3 m", "20 m", "B")
b.m("A", AT, "A straight slide in a park is inclined at 60° to the level ground and its top end is 3√3 m above the ground. The length of the slide is:", "6 m", "3 m", "9 m", "6√3 m", "A")
b.m("A", AT, "A vertical pole has height h. When the angle of elevation of the Sun increases from 30° to 60°, the length of the shadow of the pole decreases by:", "h/√3", "h√3", "2h", "2h/√3", "D")
b.m("A", CI, "PA and PB are tangents from an external point P to a circle of radius 4 cm with centre O. If PA ⊥ PB, then the length of PA is:", "4√2 cm", "8 cm", "4 cm", "2 cm", "C")
b.m("A", CI, "The maximum number of tangents to a circle that can be parallel to a given straight line is:", "2", "1", "3", "infinitely many", "A")
b.m("A", CI, "AB is a chord of a circle with centre O and AT is the tangent to the circle at A, with T and B on the same side of OA. If ∠AOB = 100°, then ∠BAT is equal to:", "100°", "40°", "80°", "50°", "D")
b.m("A", ST, "For a distribution, the median is 24 and the mode is 27. Using the empirical relationship between the three measures of central tendency, the mean is:", "22.5", "25.5", "21", "24", "A")
b.m("A", ST, "For the distribution\nClass: 0-10, 10-20, 20-30, 30-40\nFrequency: 4, 7, 9, 5\nthe cumulative frequency of the class 20-30 is:", "9", "16", "20", "25", "C")
b.m("A", ST, "In the formula Mode = l + [(f₁ − f₀)/(2f₁ − f₀ − f₂)] × h for grouped data, f₀ stands for the:", "frequency of the modal class", "frequency of the class succeeding the modal class", "total frequency", "frequency of the class preceding the modal class", "D")
b.m("A", SV, "A solid is made by fixing a hemisphere of radius 7 cm on one end of a solid cylinder of the same radius and height 10 cm. The total surface area of the solid is: (Use π = 22/7)", "748 cm²", "902 cm²", "1056 cm²", "594 cm²", "B")
b.m("A", SV, "The surface area of a sphere is 616 cm². Its radius is: (Use π = 22/7)", "14 cm", "3.5 cm", "7 cm", "21 cm", "C")
b.m("A", SV, "A right circular cone and a hemisphere stand on equal bases and have equal volumes. The ratio of the height of the cone to that of the hemisphere is:", "1 : 1", "1 : 2", "3 : 1", "2 : 1", "D")
b.m("A", RN, "The product of a non-zero rational number and an irrational number is:", "always irrational", "always rational", "rational or irrational", "always an integer", "A")
b.m("A", PO, "If the zeroes of the polynomial x² + px + q are equal in magnitude but opposite in sign, then:", "q = 0", "p = 0", "p = q", "p = −q", "B")
b.m("A", LE, "The pair of linear equations 3x + 2y = 8 and 6x − 4y = 9 is:", "inconsistent", "dependent", "consistent with a unique solution", "represented by coincident lines", "C")
b.m("A", QE, "The roots of the quadratic equation 9x² − 6x + 1 = 0 are:", "real and equal", "real and distinct", "not real", "one positive and one negative", "A")
b.m("A", AP, "The first term of an AP is 7 and its 13th term is 35. The common difference of the AP is:", "3", "7/3", "2", "28/13", "B")
b.m("A", CG, "The ratio in which the x-axis divides the line segment joining the points (2, −3) and (5, 6) is:", "2 : 1", "3 : 5", "1 : 2", "2 : 3", "C")
b.m("A", TG, "If sin A = cos A, where 0° < A < 90°, then the value of 2 tan A + cos² A is:", "3/2", "2", "3", "5/2", "D")
b.m("A", PR, "A month is chosen at random from the twelve months of a year. The probability that the name of the month begins with the letter J is:", "1/4", "1/12", "1/6", "1/3", "A")

b.ar("A", AC, "The area of a sector of angle 90° of a circle of radius 14 cm is 154 cm². (Use π = 22/7)", "The perimeter of a sector of radius r and central angle θ is 2r + (θ/360°) × 2πr.", "B")
b.ar("A", ST, "The mean of the first 10 natural numbers is 5.", "The mean of n observations is the sum of the observations divided by n.", "D")
b.ar("A", SV, "A cylindrical can of base radius 7 cm and height 10 cm has a curved surface area of 440 cm². (Use π = 22/7)", "The curved surface area of any right circular cylinder of base radius r and height h is πr²h.", "C")

# ── SECTION B — VSA ──
b.q("VSA", "B", TR, "ΔABC ~ ΔPQR. The sides of ΔABC are AB = 6 cm, BC = 8 cm and CA = 10 cm. If the perimeter of ΔPQR is 36 cm, find the lengths of its sides PQ, QR and RP.")
b.q("VSA", "B", LE, "For what value of k will the pair of linear equations kx − 4y = 3 and 6x − 12y = 9 have infinitely many solutions?")
b.q("VSA", "B", AP, "Check whether 200 is a term of the AP 4, 11, 18, 25, ... . If it is, find which term it is.")
b.q("VSA", "B", CI, "The length of the tangent to a circle from a point A, which is 17 cm from the centre O, is 15 cm. Find the radius of the circle. Also find the length of the tangent from a point B which is 10 cm from O.")
b.q("VSA", "B", AC, "The wheels of a cart are each of diameter 1.4 m. How many complete revolutions does each wheel make while the cart travels a distance of 1.1 km? (Use π = 22/7)")
b.q("VSA", "B", CG, "Find the coordinates of the point which divides the line segment joining the points (−3, 4) and (7, −6) internally in the ratio 3 : 2.")

# ── SECTION C — SA ──
b.q("SA", "C", PR, "Two dice, one red and one blue, are thrown at the same time. Find the probability that\n(a) the product of the numbers on the two dice is 12,\n(b) the same number appears on both dice,\n(c) the sum of the numbers is less than 5.")
b.q("SA", "C", QE, "The length of the floor of a rectangular hall is 5 m more than its breadth. If the area of the floor is 84 m², form a quadratic equation and find the length and breadth of the floor.")
b.q("SA", "C", RN, "Three traffic signals at different crossings change their lights every 36 seconds, 54 seconds and 90 seconds respectively. If they all change together at 7:00 a.m., at what time will they next change together? Use prime factorisation, and also find the HCF of 36, 54 and 90.")
b.q("SA", "C", TR, "In ΔABC, P and Q are points on the sides AB and AC respectively such that PQ ∥ BC. Prove that ΔAPQ ~ ΔABC. If AP = 3 cm, AB = 9 cm, BC = 12 cm and AC = 7.5 cm, find the lengths of PQ and AQ.")
b.q("SA", "C", ST, "Find the median of the following frequency distribution:\nClass: 20-30, 30-40, 40-50, 50-60, 60-70\nFrequency: 6, 9, 10, 8, 7")
b.q("SA", "C", AC, "A chord of a circle of radius 12 cm subtends an angle of 60° at the centre. Find the areas of the corresponding minor segment and major segment of the circle. (Use π = 3.14 and √3 = 1.73)")
b.q("SA", "C", TG, "Prove that (sec A − tan A)(1 + sin A) = cos A. Hence find the value of (sec 30° − tan 30°)(1 + sin 30°).")

# ── SECTION D — LA ──
b.q("LA", "D", TR, "(a) Prove that if a line divides any two sides of a triangle in the same ratio, then the line is parallel to the third side.\n(b) In ΔPQR, X and Y are points on PQ and PR such that PX = 3 cm, XQ = 4.5 cm, PY = 4 cm and YR = 6 cm. Show that XY ∥ QR and find XY if QR = 10 cm.\nOR\nIn ΔABC, D and E are points on AB and AC respectively such that DE ∥ BC. If AD = (x + 1) cm, DB = (3x − 1) cm, AE = (x + 3) cm and EC = (3x + 4) cm, find the value of x. Hence find AB and AC, and prove that ΔADE ~ ΔABC.")
b.q("LA", "D", AT, "From the top of a building 60 m high, the angles of depression of the top and the bottom of a vertical lamp post standing on the same level ground are 30° and 60° respectively. Find the height of the lamp post and the horizontal distance between the building and the lamp post. (Use √3 = 1.732)\nOR\nAn aeroplane is flying horizontally at a height of 900√3 m above the ground. From a point on the ground, the angle of elevation of the aeroplane changes from 60° to 30° in 12 seconds. Find the speed of the aeroplane in km/h.")
b.q("LA", "D", SV, "A water tank is in the shape of a right circular cylinder of radius 3 m and height 7 m, closed at the top by a hemispherical dome of the same radius. Find (a) the inner surface area of the tank, excluding the floor, that is to be painted and (b) the capacity of the tank in litres. (Use π = 3.14)\nOR\nA tent is in the shape of a right circular cylinder of diameter 14 m and height 4 m, surmounted by a right circular cone of the same base and vertical height 24 m. Find (a) the area of canvas needed to make the tent (no floor) and its cost at ₹50 per m², and (b) the volume of air inside the tent. (Use π = 22/7)")
b.q("LA", "D", CI, "(a) P is a point outside a circle with centre O, and PA and PB touch the circle at A and B. Show that PA = PB and that OP bisects ∠APB.\n(b) A circle is inscribed in a triangle ABC which is right-angled at B, with AB = 6 cm and BC = 8 cm. Using the result in (a), find the radius of the circle.")
b.q("LA", "D", QE, "A cyclist covers a distance of 60 km at a uniform speed. Had his speed been 5 km/h more, he would have taken 1 hour less for the same journey. Form a quadratic equation and find his original speed.\nOR\nThe product of Sunita's age (in years) four years ago and her age six years from now is 56. Form a quadratic equation and find her present age.")

# ── SECTION E — CASE STUDY ──
b.q("CBQ", "E", ST, "A resident welfare association recorded the daily water consumption of 50 households in a society:\nWater used (litres): 100-120, 120-140, 140-160, 160-180, 180-200\nNumber of households: 5, 10, 18, 10, 7\n(a) Write the modal class and the median class of the data.\n(b) Find the mode of the daily water consumption.\n(c) Find the mean daily water consumption per household.\nOR\n(c) How many households use less than 140 litres a day? What percentage of the households is this?")
b.q("CBQ", "E", CI, "A circular fountain in a park has its centre at O and radius 9 m. From the park gate G, which is 15 m from O, two straight paths GA and GB are laid so that each just touches the boundary of the fountain, at A and B respectively.\n(a) Find the length of the path GA.\n(b) What is the measure of ∠OAG? Give a reason.\n(c) Find the area of the quadrilateral OAGB enclosed by the two paths and the radii OA and OB.\nOR\n(c) If the angle between the two paths, ∠AGB, is 70°, find ∠AOB. Give a reason.")
b.q("CBQ", "E", LE, "At a city zoo, a family of 2 adults and 3 children paid ₹700 for entry tickets, while another family of 3 adults and 2 children paid ₹800. Let the price of an adult ticket be ₹x and that of a child ticket be ₹y.\n(a) Write the pair of linear equations that describes the situation.\n(b) Find the price of an adult ticket and of a child ticket.\n(c) A school group of 4 teachers and 40 students visits the zoo. Find the total amount paid for their tickets.\nOR\n(c) Without solving, state whether the lines representing the two equations intersect, are parallel or coincide. Give a reason using the ratios of the coefficients.")
b.q("CBQ", "E", TG, "A wheelchair ramp at the entrance of a library rises 5 m vertically over a horizontal distance of 12 m, so the ramp itself is 13 m long. Let θ be the angle that the ramp makes with the horizontal ground.\n(a) Find sin θ and cos θ.\n(b) Find tan θ and cot θ.\n(c) Using your answers, verify that sec² θ − tan² θ = 1.\nOR\n(c) If the ramp were rebuilt to rise the same 5 m but at an angle of 30° to the ground, what would be the length of the new ramp?")

b.save()
