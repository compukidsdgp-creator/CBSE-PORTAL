"""Batch 10 — Class 12 Mathematics: one more paper's worth (plus spares), spread over all chapters. Run once."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2]))
from mock_bank_add import Batch

b = Batch("maths12")
RF, IT, MA, DT, CD = "Relations and Functions", "Inverse Trigonometric Functions", "Matrices", "Determinants", "Continuity and Differentiability"
AD, IN, AI, DE = "Application of Derivatives", "Integrals", "Application of Integrals", "Differential Equations"
VA, TD, LP, PR = "Vector Algebra", "Three Dimensional Geometry", "Linear Programming", "Probability"

# ── SECTION A — MCQ ──
b.m("A", RF, "The mapping x ↦ x³ from the set of real numbers to itself is:", "one-one and onto", "one-one but not onto", "onto but not one-one", "neither one-one nor onto", "A")
b.m("A", IT, "tan⁻¹(1) + cos⁻¹(−1/2) equals:", "7π/12", "11π/12", "5π/12", "π", "B")
b.m("A", MA, "For the matrix A = [[0, 1], [1, 0]], the product A·A equals:", "A", "the zero matrix O", "the identity matrix I", "2A", "C")
b.m("A", DT, "The determinant of the 2 × 2 matrix with rows (3, 5) and (−2, 4) equals:", "2", "−22", "12", "22", "D")
b.m("A", CD, "Differentiating log(cos x) with respect to x gives:", "−tan x", "tan x", "cot x", "−cot x", "A")
b.m("A", AD, "On the set of real numbers, the function f(x) = x³ + 3x is:", "strictly decreasing", "strictly increasing", "increasing on (0, ∞) and decreasing on (−∞, 0)", "constant", "B")
b.m("A", IN, "∫ (sec²x / tan x) dx equals:", "tan x + C", "sec x + C", "log|tan x| + C", "log|sec x| + C", "C")
b.m("A", IN, "The value of ∫₀^(π/2) cos x dx is:", "0", "π/2", "−1", "1", "D")
b.m("A", AI, "The area of the region lying between the line y = x and the parabola y = x² is:", "1/6 sq unit", "1/3 sq unit", "1/2 sq unit", "2/3 sq unit", "A")
b.m("A", DE, "How many arbitrary constants appear in the general solution of a differential equation of order 3?", "2", "3", "0", "4", "B")
b.m("A", VA, "For two vectors a and b, |a| = 2, |b| = 3 and a · b = 3. The angle between a and b is:", "π/6", "π/2", "π/3", "π/4", "C")
b.m("A", TD, "The direction cosines of the y-axis are:", "1, 0, 0", "0, 0, 1", "1, 1, 1", "0, 1, 0", "D")
b.m("A", LP, "Z = 3x + 4y is evaluated at the vertices O(0, 0), P(5, 0), Q(4, 3) and R(0, 5) of a bounded feasible region. Its greatest value is:", "24", "20", "15", "27", "A")
b.m("A", PR, "A fair coin is tossed three times. The probability of getting exactly two heads is:", "1/8", "3/8", "1/2", "5/8", "B")
b.m("A", DE, "The general solution of the differential equation x dy − y dx = 0 represents a family of:", "parabolas", "circles", "straight lines passing through the origin", "hyperbolas", "C")

b.ar("A", CD, "Every function that is differentiable at a point is also continuous at that point.", "Every function that is continuous at a point is also differentiable at that point.", "C")
b.ar("A", MA, "For every square matrix A, the matrix A + Aᵀ is symmetric.", "For every square matrix A, (A + Aᵀ)ᵀ = Aᵀ + A.", "A")

# ── SECTION B — VSA ──
b.q("VSA", "B", RF, "Check whether the relation R on the set of integers Z, defined by R = {(a, b) : a − b is divisible by 5}, is an equivalence relation.")
b.q("VSA", "B", DT, "Using determinants, find the area of the triangle whose vertices are (1, 2), (4, 6) and (7, 2).")
b.q("VSA", "B", IN, "Find ∫ x eˣ dx.")
b.q("VSA", "B", VA, "Find a unit vector in the direction of the vector a = 2î − 3ĵ + 6k̂.")
b.q("VSA", "B", TD, "Find the direction cosines of the line passing through the points (2, −1, 3) and (4, 1, 4).")

# ── SECTION C — SA ──
b.q("SA", "C", AD, "Using the second derivative test, find the points of local maxima and local minima of g(x) = x³ − 12x + 5, and the corresponding local maximum and local minimum values.")
b.q("SA", "C", CD, "If y = x sin x, show that x² (d²y/dx²) − 2x (dy/dx) + (x² + 2)y = 0.")
b.q("SA", "C", DE, "Find the particular solution of the differential equation dy/dx + 2y = e⁻ˣ, given that y = 3 when x = 0.")
b.q("SA", "C", IN, "Find ∫ x / ((x − 1)(x − 2)) dx.")
b.q("SA", "C", PR, "In a school, 30% of the students come by school bus, 50% by bicycle and 20% on foot. The probabilities that a student arrives late are 0.1 if by bus, 0.2 if by bicycle and 0.05 if on foot. A student is found to have arrived late one morning. Find the probability that the student came by bicycle.")
b.q("SA", "C", VA, "Find the area of the parallelogram whose adjacent sides are given by the vectors a = î + 2ĵ + 3k̂ and b = 3î − 2ĵ + k̂.")

# ── SECTION D — LA ──
b.q("LA", "D", DT, "Using the matrix method, solve the system of equations:\nx + y + z = 6\nx + 2y + 3z = 14\nx + 4y + 9z = 36\nOR\nFind the inverse of the matrix A = [[2, 1, 0], [0, 1, 1], [1, 0, 1]] and verify that A⁻¹A = I.")
b.q("LA", "D", AI, "Using integration, find the area of the region bounded by the parabola y = x² and the line y = 4.\nOR\nUsing integration, find the area of the region bounded by the line y = 3x + 2, the x-axis and the lines x = 1 and x = 3.")
b.q("LA", "D", LP, "Solve the following linear programming problem graphically:\nMaximise Z = 4x + 5y\nsubject to x + y ≤ 8, x + 2y ≤ 12, x ≥ 0, y ≥ 0.\nOR\nSolve the following linear programming problem graphically:\nMinimise Z = 3x + 2y\nsubject to x + y ≥ 6, 2x + y ≥ 8, x ≥ 0, y ≥ 0.")
b.q("LA", "D", TD, "Find the shortest distance between the lines\nr = î + λ(î + ĵ) and r = (ĵ + 3k̂) + μ(ĵ + k̂).\nOR\nFind the coordinates of the foot of the perpendicular drawn from the point P(1, 6, 3) to the line x/1 = (y − 1)/2 = (z − 2)/3. Also find the length of the perpendicular and the image of P in the line.")

# ── SECTION E — CASE STUDY ──
b.q("CBQ", "E", AD, "A farmer has 80 m of fencing wire. He wants to fence a rectangular vegetable plot that lies along a straight river bank, so that no fence is needed on the side along the river. Let the two sides perpendicular to the river each be x metres long.\n(a) Express the area A of the plot as a function of x.\n(b) Find the value of x for which the area is the largest.\n(c) Find the largest possible area of the plot.\nOR\n(c) Using the second derivative test, show that the area found is a maximum.")
b.q("CBQ", "E", PR, "At a fun fair, a player rolls two fair dice together. Let X be the number of sixes that show up.\n(a) Write the probability distribution of X.\n(b) Find the mean of X.\n(c) The player pays ₹20 for a turn and gets ₹50 for every six that shows up. Find the player's expected gain or loss per turn.\nOR\n(c) Find the probability that at least one six shows up in a turn.")
b.q("CBQ", "E", MA, "Three friends, Aman, Bela and Chetan, go to a fruit market. Aman buys 2 kg apples, 1 kg bananas and 3 kg oranges; Bela buys 1 kg apples, 2 kg bananas and 1 kg oranges; Chetan buys 3 kg apples and 2 kg oranges. The prices are ₹120 per kg for apples, ₹40 per kg for bananas and ₹80 per kg for oranges.\n(a) Write the quantities bought as a 3 × 3 matrix Q and the prices as a column matrix P.\n(b) Using matrix multiplication, find the amount paid by each friend.\n(c) If the price of apples goes up by ₹20 per kg, find the increase in the bill of each friend, using matrices.\nOR\n(c) Find the total amount spent by the three friends together.")

b.save()
