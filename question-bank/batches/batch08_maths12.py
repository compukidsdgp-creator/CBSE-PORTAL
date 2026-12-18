"""Batch 08 — Class 12 Mathematics: one more paper's worth (plus spares). Run once."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2]))
from mock_bank_add import Batch

b = Batch("maths12")
RF, IT, MA, DE, CD = "Relations and Functions", "Inverse Trigonometric Functions", "Matrices", "Determinants", "Continuity and Differentiability"
AD, IN, AI, DQ = "Application of Derivatives", "Integrals", "Application of Integrals", "Differential Equations"
VE, TD, LP, PR = "Vector Algebra", "Three Dimensional Geometry", "Linear Programming", "Probability"

# ── SECTION A — MCQ ──
b.m("A", RF, "The relation R = {(1, 2), (2, 3), (1, 3)} on the set {1, 2, 3, 4} is:", "reflexive and transitive", "symmetric only", "transitive but neither reflexive nor symmetric", "an equivalence relation", "C")
b.m("A", RF, "Let A = {1, 2, 3}. Which of the following relations on A is an equivalence relation?", "{(1, 1), (2, 2)}", "{(1, 2), (2, 1)}", "{(1, 1), (2, 2), (3, 3), (1, 3)}", "{(1, 1), (2, 2), (3, 3), (2, 3), (3, 2)}", "D")
b.m("A", IT, "The principal value of tan⁻¹(−1/√3) is:", "−π/6", "5π/6", "−π/3", "π/6", "A")
b.m("A", IT, "The range of the principal value branch of cos⁻¹ x is:", "[−π/2, π/2]", "[0, π]", "(0, π)", "(−π/2, π/2)", "B")
b.m("A", MA, "If A is the 2 × 2 matrix with rows [2, 0] and [0, 3], then A³ is the matrix with rows:", "[6, 0] and [0, 9]", "[4, 0] and [0, 9]", "[8, 0] and [0, 27]", "[8, 0] and [0, 9]", "C")
b.m("A", MA, "If A is a symmetric matrix and B is a skew-symmetric matrix of the same order, then the matrix AB − BA is:", "symmetric", "skew-symmetric", "the zero matrix", "the identity matrix", "A")
b.m("A", DE, "The value of the determinant with rows [2, −3] and [4, 5] is:", "−2", "22", "−22", "2", "B")
b.m("A", DE, "If the points (1, 2), (3, k) and (5, 6) are collinear, then the value of k is:", "2", "3", "5", "4", "D")
b.m("A", CD, "The derivative of e^(x²) with respect to x is:", "e^(x²)", "2e^(x²)", "2x e^(x²)", "x² e^(x² − 1)", "C")
b.m("A", CD, "If y = log(cos x), where 0 < x < π/2, then dy/dx is equal to:", "−tan x", "tan x", "−cot x", "1/cos x", "A")
b.m("A", AD, "The point on the curve y = x² at which the slope of the tangent is 6 is:", "(6, 36)", "(3, 9)", "(2, 4)", "(−3, 9)", "B")
b.m("A", IN, "∫ 2x / (1 + x²) dx is equal to:", "2 log(1 + x²) + C", "tan⁻¹ x + C", "(1/2) log(1 + x²) + C", "log(1 + x²) + C", "D")
b.m("A", IN, "The value of the definite integral of sin x from x = 0 to x = π is:", "0", "1", "2", "−2", "C")
b.m("A", AI, "Using integration, the area of the first-quadrant region bounded by the curve y² = x, the x-axis and the line x = 4 is:", "16/3 sq units", "8/3 sq units", "32/3 sq units", "4 sq units", "A")
b.m("A", DQ, "For the linear equation dy/dx − y = eˣ, an integrating factor is:", "eˣ", "−eˣ", "x", "e⁻ˣ", "D")
b.m("A", VE, "For any two vectors a and b, the value of a · (b × a) is:", "|a|²", "0", "|a| |b|", "1", "B")
b.m("A", TD, "A line is equally inclined to the positive directions of the three coordinate axes. Its direction cosines are:", "1, 1, 1", "1/3, 1/3, 1/3", "1/√3, 1/√3, 1/√3", "1/√2, 1/√2, 0", "C")
b.m("A", LP, "The corner points of the bounded feasible region of a linear programming problem are (0, 0), (4, 0), (3, 2) and (0, 3). The maximum value of Z = 2x + 5y is:", "15", "8", "19", "16", "D")
b.m("A", PR, "If P(A) = 0.3 and P(B | A) = 0.5, then P(A ∩ B) is equal to:", "0.15", "0.8", "0.6", "0.2", "A")

b.ar("A", CD, "The function f(x) = |x − 2| is continuous at x = 2.", "The function f(x) = |x − 2| is differentiable at x = 2.", "C")
b.ar("A", LP, "The feasible region of every linear programming problem is bounded.", "If an optimal value of the objective function of a linear programming problem exists, it occurs at a corner point of the feasible region.", "D")

# ── SECTION B — VSA ──
b.q("VSA", "B", RF, "Show that the function f : N → N defined by f(x) = 2x + 3 is one-one but not onto.")
b.q("VSA", "B", DQ, "Find the general solution of the differential equation dy/dx = y tan x, where −π/2 < x < π/2.")
b.q("VSA", "B", VE, "If a and b are unit vectors such that |a + b| = √3, find the angle between a and b.")
b.q("VSA", "B", AD, "The edge of a cube is increasing at the rate of 0.5 cm/s. Find the rates at which its volume and its surface area are increasing when the edge is 6 cm long.")
b.q("VSA", "B", PR, "A and B are independent events with P(A) = 1/3 and P(B) = 1/4. Find the probability that at least one of A and B occurs, and the probability that neither A nor B occurs.")

# ── SECTION C — SA ──
b.q("SA", "C", IN, "Evaluate ∫ eˣ (sin x + cos x) dx, and use your result to evaluate ∫₀^(π/2) eˣ (sin x + cos x) dx.")
b.q("SA", "C", IN, "Evaluate: ∫ dx / (x (x² + 1)), x > 0")
b.q("SA", "C", CD, "If x = t + 1/t and y = t − 1/t, where t ≠ 0, ±1, find dy/dx in terms of t. Also find its value when t = 2.")
b.q("SA", "C", DQ, "Find the general solution of the differential equation dy/dx + 2y = e⁻ˣ. Also find the particular solution given that y = 2 when x = 0.")
b.q("SA", "C", PR, "Two cards are drawn one after the other, with replacement, from a well-shuffled pack of 52 cards. Let X be the number of aces drawn. Find the probability distribution of X and its mean.")
b.q("SA", "C", VE, "The points A, B and C have position vectors i + 2k, 3i + j + 2k and i + 2j + 4k respectively. Using vectors, find the area of the triangle ABC.")
b.q("SA", "C", AD, "Find the equations of the tangent and the normal to the curve y = x³ − 3x + 2 at the point (2, 4).")

# ── SECTION D — LA ──
b.q("LA", "D", AI, "Using integration, find the area of the region in the first quadrant bounded by the circle x² + y² = 16, the y-axis and the line x = 2.\nOR\n(a) Using integration, find the area of the region in the first quadrant bounded by the curve y = x², the y-axis and the lines y = 1 and y = 4.\n(b) Using integration, find the area of the region bounded by the line x + 2y = 8, the x-axis and the lines x = 2 and x = 6.")
b.q("LA", "D", DE, "Using the matrix method, solve the following system of linear equations:\n3x − 2y + z = 2\nx + y + z = 6\n2x − y + 3z = 9\nOR\nIf A is the 3 × 3 matrix with rows [1, 2, 0], [0, 1, 1] and [1, 0, 1], find A⁻¹. Hence solve the system of equations\nx + 2y = 5\ny + z = 4\nx + z = 3")
b.q("LA", "D", LP, "Solve the following linear programming problem graphically:\nMaximise Z = 4x + 3y\nsubject to the constraints x + y ≤ 8, 2x + y ≤ 12, x ≥ 0, y ≥ 0.\nOR\nSolve the following linear programming problem graphically:\nMinimise Z = 2x + 3y\nsubject to the constraints x + y ≥ 6, x + 3y ≥ 12, x ≥ 0, y ≥ 0.")
b.q("LA", "D", TD, "Find the shortest distance between the lines whose vector equations are\nr = (i + 2k) + λ(i + 2j − k) and\nr = (2i + j) + μ(2i − j + k).\nOR\nConsider the lines (x − 1)/2 = (y + 2)/1 = z/(−2) and (x + 3)/1 = y/2 = (z − 1)/2.\n(a) Show that the lines are perpendicular to each other.\n(b) Find the shortest distance between the two lines.")

# ── SECTION E — CBQ ──
b.q("CBQ", "E", PR, "Neha goes to school by bus on 3/5 of the school days and by bicycle on the remaining days. When she takes the bus, the probability that she reaches school late is 1/6. When she cycles, the probability that she is late is 1/4.\n(a) Find the probability that Neha reaches school late on a given day.\n(b) On a certain day Neha reached school late. Find the probability that she had taken the bus.\n(c) Find the probability that on a given day she cycles to school and reaches on time.\nOR\n(c) On a certain day Neha reached school on time. Find the probability that she had cycled to school.")
b.q("CBQ", "E", AD, "A small company finds that when it makes and sells x units of a product in a month, its revenue is R(x) = 120x − x² and its cost is C(x) = 20x + 900 (both in hundreds of rupees).\n(a) Find the marginal revenue dR/dx when x = 30.\n(b) Write the profit function P(x) and find the value of x at which dP/dx = 0.\n(c) Use the second derivative test to show that the profit is maximum at this value of x, and find the maximum profit.\nOR\n(c) Find the interval in which the profit P(x) is strictly increasing.")
b.q("CBQ", "E", TD, "Two drones fly along straight paths. Taking a suitable point as the origin, the first drone moves along the line r = (i + 2j + 3k) + λ(2i + j + 2k) and the second along the line r = (i + 5j + 6k) + μ(2i − 2j − k).\n(a) Find the direction cosines of the path of the first drone.\n(b) Find the angle between the two paths.\n(c) Show that the two paths intersect and find their point of intersection.\nOR\n(c) Find the distance between the point (1, 2, 3) on the first path and the point where the two paths meet.")

b.save()
