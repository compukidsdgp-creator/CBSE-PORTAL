"""Batch 06 — Class 12 Mathematics: one more paper's worth (plus spares). Run once."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2]))
from mock_bank_add import Batch

b = Batch("maths12")
RF, IT, MA, DE, CD = "Relations and Functions", "Inverse Trigonometric Functions", "Matrices", "Determinants", "Continuity and Differentiability"
AD, IN, AI, DQ = "Application of Derivatives", "Integrals", "Application of Integrals", "Differential Equations"
VE, TD, LP, PR = "Vector Algebra", "Three Dimensional Geometry", "Linear Programming", "Probability"

# ── SECTION A — MCQ ──
b.m("A", RF, "If A = {1, 2} and B = {p, q, r}, then the total number of functions from A to B is:", "6", "8", "9", "5", "C")
b.m("A", RF, "The function f : N → N defined by f(n) = 2n is:", "one-one but not onto", "onto but not one-one", "both one-one and onto", "neither one-one nor onto", "A")
b.m("A", IT, "The value of cos(sin⁻¹(3/5)) is:", "3/4", "4/5", "5/4", "3/5", "B")
b.m("A", MA, "A is a matrix of order 2 × 4 and the product AB is a matrix of order 2 × 3. The order of the matrix B is:", "3 × 4", "2 × 3", "4 × 3", "4 × 2", "C")
b.m("A", MA, "If A is the 2 × 2 matrix with rows [1, 2] and [2, 1], then A² is the matrix with rows:", "[1, 4] and [4, 1]", "[2, 4] and [4, 2]", "[4, 5] and [5, 4]", "[5, 4] and [4, 5]", "D")
b.m("A", DE, "Using determinants, the area of the triangle whose vertices are (1, 0), (6, 0) and (4, 3) is:", "15 sq units", "7.5 sq units", "10 sq units", "12 sq units", "B")
b.m("A", CD, "If x = at² and y = 2at, where t ≠ 0, then dy/dx is equal to:", "1/t", "t", "2t", "−1/t", "A")
b.m("A", AD, "The slope of the tangent to the curve y = x³ − 2x at the point (1, −1) is:", "1", "−1", "3", "0", "A")
b.m("A", IN, "∫ tan² x dx is equal to:", "tan x + x + C", "sec x − x + C", "tan x − x + C", "sec² x + C", "C")
b.m("A", IN, "The value of the definite integral of |x| from x = −2 to x = 2 is:", "0", "2", "8", "4", "D")
b.m("A", AI, "Using integration, the area enclosed by the straight line y = x + 1, the x-axis and the ordinates x = 0 and x = 2 is:", "6 sq units", "4 sq units", "3 sq units", "2 sq units", "B")
b.m("A", DQ, "The degree of the differential equation d²y/dx² + 3(dy/dx)⁴ = sin x is:", "4", "2", "1", "not defined", "C")
b.m("A", VE, "The value of λ for which the vectors 2i − 3j + 4k and λi − 6j + 8k are collinear is:", "4", "2", "−4", "8", "A")
b.m("A", TD, "The Cartesian equation of the line passing through the point (1, −2, 3) and parallel to the vector 2i + j − k is:", "(x + 1)/2 = (y − 2)/1 = (z + 3)/(−1)", "(x − 2)/1 = (y − 1)/(−2) = (z + 1)/3", "(x − 1)/2 = (y + 2)/1 = (z − 3)/1", "(x − 1)/2 = (y + 2)/1 = (z − 3)/(−1)", "D")
b.m("A", LP, "The corner points of the feasible region of a linear programming problem are (2, 0), (4, 1), (1, 3) and (0, 2). The minimum value of Z = 2x + 3y over this region is:", "6", "4", "11", "0", "B")
b.m("A", PR, "A fair die is thrown once. Given that the number shown is even, the probability that it is greater than 3 is:", "1/2", "1/3", "1/6", "2/3", "D")

# ── SECTION A — Assertion-Reason ──
b.ar("A", DE, "If A is a square matrix of order 3 with |A| = 3, then |3A| = 81.", "For every square matrix A, |Aᵀ| = |A|.", "B")
b.ar("A", PR, "If A and B are mutually exclusive events with P(A) > 0 and P(B) > 0, then A and B are independent.", "If A and B are mutually exclusive events, then P(A ∩ B) = 0.", "D")
b.ar("A", TD, "The lines with direction ratios 1, 2, 3 and 3, −3, 1 are perpendicular to each other.", "Two lines with direction ratios a₁, b₁, c₁ and a₂, b₂, c₂ are perpendicular if a₁a₂ + b₁b₂ + c₁c₂ = 0.", "A")

# ── SECTION B — VSA ──
b.q("VSA", "B", IT, "Find the value of sin⁻¹(−√3/2) + cos⁻¹(1/2) + tan⁻¹(−1).")
b.q("VSA", "B", MA, "Express the 2 × 2 matrix A with rows [3, 5] and [1, −1] as the sum of a symmetric matrix and a skew-symmetric matrix.")
b.q("VSA", "B", CD, "Examine the continuity at x = 3 of the function f defined by f(x) = (x² − 9)/(x − 3) for x ≠ 3 and f(3) = 6.")
b.q("VSA", "B", IN, "Evaluate the definite integral of x eˣ from x = 0 to x = 1.")
b.q("VSA", "B", TD, "Find the direction cosines of the line passing through the points (1, 2, −3) and (3, −1, 3).")

# ── SECTION C — SA ──
b.q("SA", "C", RF, "Show that the function f : R − {2} → R − {1} defined by f(x) = (x − 1)/(x − 2) is both one-one and onto.")
b.q("SA", "C", AD, "Find the point on the curve y = x² − 4x + 5 at which the tangent is parallel to the line y = 2x. Hence find the equations of the tangent and the normal to the curve at that point.")
b.q("SA", "C", IN, "Evaluate: ∫ (3x + 1) / ((x − 1)(x + 3)) dx")
b.q("SA", "C", DQ, "Solve the linear differential equation (1 + x²) dy/dx + 2xy = 4x². Also find the particular solution for which y = 0 when x = 0.")
b.q("SA", "C", VE, "For two vectors a and b, |a| = 2, |b| = 3 and the angle between them is π/3. Find |a + b| and |a − b|. Also find the value of (2a + b) · (a − b).")
b.q("SA", "C", PR, "A box contains 5 bulbs, of which 2 are defective. Two bulbs are drawn one after the other without replacement. Let X denote the number of defective bulbs drawn. Find the probability distribution of X and hence find the mean of X.")
b.q("SA", "C", CD, "If y = e²ˣ cos x, show that d²y/dx² − 4 (dy/dx) + 5y = 0.")

# ── SECTION D — LA ──
b.q("LA", "D", DE, "Using the matrix method, solve the following system of linear equations:\n2x + y − z = 2\nx − 2y + 3z = 7\n3x + y + 2z = 7")
b.q("LA", "D", AI, "Using integration, find the area of the region in the first quadrant bounded by the curve x² = 4y, the y-axis and the lines y = 1 and y = 4.\nOR\nUsing integration, find the area of the region in the first quadrant enclosed by the ellipse x²/16 + y²/9 = 1, the y-axis, the x-axis and the line x = 2.")
b.q("LA", "D", TD, "Show that the lines (x − 1)/2 = (y − 2)/3 = (z − 3)/4 and (x − 4)/5 = (y − 1)/2 = z/1 intersect, and find their point of intersection. Also find the Cartesian equation of the line through this point which is perpendicular to both the given lines.\nOR\nFind the coordinates of the foot of the perpendicular drawn from the point P(5, 9, 3) to the line (x − 1)/2 = (y − 2)/3 = (z − 3)/4. Hence find the image of P in the line and the perpendicular distance of P from the line.")
b.q("LA", "D", LP, "A dietician mixes two foods P and Q. Each unit of food P contains 3 units of vitamin A and 1 unit of vitamin B, while each unit of food Q contains 1 unit of vitamin A and 2 units of vitamin B. The mixture must contain at least 9 units of vitamin A and at least 8 units of vitamin B. Food P costs ₹6 per unit and food Q costs ₹5 per unit. Formulate a linear programming problem to minimise the cost of the mixture and solve it graphically.\nOR\nSolve the following linear programming problem graphically:\nMaximise Z = 3x + 5y\nsubject to the constraints x + y ≤ 8, x + 3y ≤ 18, x ≥ 0, y ≥ 0.")

# ── SECTION E — CASE STUDY ──
b.q("CBQ", "E", AD, "A company packs cooking oil in closed cylindrical tins, each of which must hold 128π cm³ of oil. To save metal, the designer wants the total surface area of a tin to be as small as possible. Let the radius of the base be r cm and the height be h cm.\n(a) Express h in terms of r.\n(b) Express the total surface area S of the tin in terms of r and find dS/dr.\n(c) Find the radius for which the surface area is minimum, and use the second derivative test to confirm that it is a minimum.\nOR\n(c) Find the minimum total surface area of the tin and show that, for this tin, the height equals the diameter of the base.")
b.q("CBQ", "E", PR, "In a town, 5% of the people suffer from a certain disease. A screening test gives a positive result for 90% of the people who have the disease, but it also gives a positive result for 10% of the people who do not have the disease. A person from the town is chosen at random and tested.\n(a) Find the probability that the test result is positive.\n(b) Given that the test result is positive, find the probability that the person actually has the disease.\n(c) Given that the test result is negative, find the probability that the person does not have the disease.\nOR\n(c) Two people are chosen independently from the town and tested. Find the probability that exactly one of them tests positive.")
b.q("CBQ", "E", MA, "Three friends, Asha, Bina and Chetan, visit a stationery shop. Asha buys 2 notebooks, 3 pens and 1 geometry box; Bina buys 1 notebook, 2 pens and 2 geometry boxes; Chetan buys 3 notebooks, 1 pen and 1 geometry box. A notebook costs ₹40, a pen costs ₹10 and a geometry box costs ₹60. Let Q be the 3 × 3 matrix of quantities whose rows correspond to Asha, Bina and Chetan, and let P be the 3 × 1 column matrix of prices.\n(a) Write the matrices Q and P, and state the order of the product QP.\n(b) Find QP and hence the amount spent by each friend.\n(c) Express Q as the sum of a symmetric matrix and a skew-symmetric matrix.\nOR\n(c) If the price of every item is increased by 10%, use matrix multiplication to find the new amount that each friend would have to pay.")

b.save()
