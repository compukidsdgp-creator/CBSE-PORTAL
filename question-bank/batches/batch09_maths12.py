"""Batch 09 — Class 12 Mathematics: one more paper's worth (plus spares), spread over all chapters. Run once."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[2]))
from mock_bank_add import Batch

b = Batch("maths12")
RF, IT, MA, DT, CD = "Relations and Functions", "Inverse Trigonometric Functions", "Matrices", "Determinants", "Continuity and Differentiability"
AD, IN, AI, DE = "Application of Derivatives", "Integrals", "Application of Integrals", "Differential Equations"
VA, TD, LP, PR = "Vector Algebra", "Three Dimensional Geometry", "Linear Programming", "Probability"

# ── SECTION A — MCQ ──
b.m("A", IT, "The principal value of cos⁻¹(−1/2) is:", "2π/3", "π/3", "−π/3", "4π/3", "A")
b.m("A", MA, "If A = [[1, 2], [3, 4]] and B = [[0, 1], [1, 0]], then AB equals:", "[[2, 1], [4, 3]]", "[[3, 4], [1, 2]]", "[[1, 2], [3, 4]]", "[[0, 2], [3, 0]]", "A")
b.m("A", AD, "The slope of the tangent to the curve y = x³ − 3x at the point where x = 2 is:", "9", "6", "12", "3", "A")
b.m("A", AI, "The area enclosed by the curve y = x², the x-axis and the ordinates x = 0 and x = 3 is:", "9 sq units", "27 sq units", "3 sq units", "18 sq units", "A")
b.m("A", VA, "If |a⃗| = 3, |b⃗| = 4 and a⃗ · b⃗ = 6, then the angle between a⃗ and b⃗ is:", "π/3", "π/6", "π/4", "π/2", "A")
b.m("A", RF, "The number of one-one functions from the set {1, 2, 3} to itself is:", "3", "6", "9", "27", "B")
b.m("A", IT, "The value of tan⁻¹(√3) − cot⁻¹(−√3) is:", "π", "−π/2", "0", "2√3", "B")
b.m("A", MA, "If A = [[2, 0], [0, 2]], then A⁵ is equal to:", "32A", "16A", "5A", "10A", "B")
b.m("A", IN, "The value of ∫₁ᵉ (1/x) dx is:", "0", "1", "e", "e − 1", "B")
b.m("A", LP, "A bounded feasible region has vertices O(0, 0), P(6, 0), Q(4, 3) and R(0, 5). On this region, the largest value taken by Z = x + 4y is:", "16", "20", "6", "19", "B")
b.m("A", RF, "The relation 'is less than' on the set N of natural numbers is:", "reflexive and transitive", "symmetric only", "transitive but neither reflexive nor symmetric", "an equivalence relation", "C")
b.m("A", DT, "If the value of the determinant |x 3; 12 x| equals the value of |5 2; 1 3|, then x is:", "7", "−7", "±7", "±√13", "C")
b.m("A", DE, "What is the degree of (d³y/dx³)² + (d²y/dx²)³ + y = 0?", "3", "1", "2", "6", "C")
b.m("A", PR, "If A and B are independent events with P(A) = 0.5 and P(B) = 0.4, then P(A ∪ B) is:", "0.9", "0.2", "0.7", "0.1", "C")
b.m("A", DT, "The triangle with vertices (k, 0), (4, 0) and (0, 2) has an area of 4 square units. A value of k is:", "2", "4", "−8", "8", "D")
b.m("A", CD, "If y = log(cos x), then dy/dx is:", "cot x", "tan x", "−cot x", "−tan x", "D")
b.m("A", AD, "The function f(x) = x³ + 3x is:", "strictly decreasing on R", "increasing only for x > 0", "decreasing only for x < 0", "strictly increasing on R", "D")
b.m("A", IN, "∫ eˣ (sin x + cos x) dx is equal to:", "eˣ cos x + C", "−eˣ sin x + C", "eˣ (sin x − cos x) + C", "eˣ sin x + C", "D")
b.m("A", TD, "The direction cosines of the line (x − 1)/2 = (y + 3)/(−1) = (z − 4)/2 are:", "2, −1, 2", "1, −3, 4", "2/3, 1/3, 2/3", "2/3, −1/3, 2/3", "D")

b.ar("A", CD, "The function f(x) = |x| is continuous at x = 0.", "The function f(x) = |x| is differentiable at x = 0.", "C")
b.ar("A", MA, "The matrix [[1, 2], [3, 4]] is a symmetric matrix.", "A square matrix A is symmetric if Aᵀ = A.", "D")

# ── SECTION B — VSA ──
b.q("VSA", "B", IT, "Evaluate sin(π/3 − sin⁻¹(−1/2)).")
b.q("VSA", "B", CD, "If x = 2t² and y = t⁴, find dy/dx. Hence find its value when t = 2.")
b.q("VSA", "B", AD, "Find the intervals in which the function f(x) = 2x³ − 24x + 5 is strictly increasing.")
b.q("VSA", "B", VA, "For what value of λ are the vectors 2î + λĵ + k̂ and î − 2ĵ + 3k̂ perpendicular to each other?")
b.q("VSA", "B", PR, "A fair die is thrown once. Let E be the event 'the number shown is greater than 3' and F the event 'the number shown is even'. Find P(E | F).")

# ── SECTION C — SA ──
b.q("SA", "C", IN, "Evaluate: ∫ x / ((x + 1)(x + 2)) dx")
b.q("SA", "C", DE, "Solve the differential equation dy/dx + y/x = x², x > 0.")
b.q("SA", "C", PR, "Bag I contains 2 red and 3 black balls, and Bag II contains 4 red and 1 black ball. One bag is chosen at random and a ball is drawn from it. The ball is red. Find the probability that it was drawn from Bag II.")
b.q("SA", "C", AD, "Using the second derivative test, find the points of local maxima and local minima of f(x) = 2x³ − 9x² + 12x − 3. Also find the local maximum and local minimum values.")
b.q("SA", "C", RF, "Check whether the relation R = {(1, 1), (2, 2), (3, 3), (4, 4), (1, 3), (3, 1), (2, 4), (4, 2)} on the set A = {1, 2, 3, 4} is an equivalence relation. If it is, write down all its equivalence classes.")

# ── SECTION D — LA ──
b.q("LA", "D", DT, "Using the matrix method, solve the following system of equations:\nx + 2y + z = 8\n2x − y + z = 3\n3x + y − 2z = −1\nOR\nFind the inverse of the matrix A = [[1, 2, 0], [0, 1, 3], [0, 0, 1]] and verify that A·A⁻¹ = I.")
b.q("LA", "D", AI, "Find the area of the region bounded by the parabola y² = 4x and the line x = 4.\nOR\nUsing integration, find the area enclosed by the ellipse x²/25 + y²/4 = 1.")
b.q("LA", "D", LP, "Find graphically the maximum value of Z = 3x + 5y, where x and y satisfy the constraints x + y ≤ 8, x + 3y ≤ 12, x ≥ 0, y ≥ 0. Name the corner point at which it occurs.")
b.q("LA", "D", TD, "Find the shortest distance between the lines\nr⃗ = (î + 2ĵ + k̂) + λ(î − ĵ + k̂) and r⃗ = (3î + ĵ − k̂) + μ(2î + ĵ + 2k̂).\nOR\nFind the coordinates of the foot of the perpendicular drawn from the point P(7, 5, 4) to the line r⃗ = λ(2î + ĵ + 2k̂). Also find the perpendicular distance of P from the line.")
b.q("LA", "D", LP, "Solve the following linear programming problem graphically:\nMinimise Z = 5x + 7y\nsubject to x + y ≥ 4, 2x + y ≥ 6, x ≥ 0, y ≥ 0.")

# ── SECTION E — CBQ ──
b.q("CBQ", "E", VA, "During a drone show, two drones start from the same point O. Their displacements are a⃗ = 2î + 3ĵ + 6k̂ and b⃗ = 3î − 6ĵ + 2k̂ (in metres).\n(a) Find the distance of the first drone from O.\n(b) Show that the two displacements are perpendicular to each other.\n(c) Find the projection of a⃗ on the vector c⃗ = î + ĵ + k̂.\nOR\n(c) Find the area of the parallelogram whose adjacent sides are a⃗ and b⃗.")
b.q("CBQ", "E", DE, "In a laboratory, a culture of bacteria grows at a rate proportional to the number of bacteria present at that time. It is observed that the number of bacteria doubles in 3 hours.\n(a) Taking N as the number of bacteria at time t hours, write the differential equation for the growth.\n(b) Solve it to find N in terms of t and the initial number N₀.\n(c) In how many hours will the number of bacteria become 8 times the initial number?\nOR\n(c) If there are 1000 bacteria at the start, how many will there be after 6 hours?")
b.q("CBQ", "E", RF, "A teacher divides six students with roll numbers 1 to 6 into groups. On the set A = {1, 2, 3, 4, 5, 6} she defines the relation R = {(a, b) : |a − b| is even}.\n(a) Show that R is reflexive.\n(b) Show that R is symmetric and transitive.\n(c) Write the equivalence class [1].\nOR\n(c) Show that the function f : A → A given by f(x) = 7 − x is both one-one and onto.")
b.q("CBQ", "E", PR, "A factory has two machines, A and B. Machine A makes 60% of the bolts and machine B the rest. Of the bolts made by A, 2% are defective, and of those made by B, 3% are defective. A bolt is picked at random from the day's production.\n(a) Find the probability that the bolt is defective.\n(b) The bolt picked is found to be defective. Find the probability that it was made by machine A.\n(c) Find the probability that the bolt was made by machine B and is defective.\nOR\n(c) Find the probability that the bolt is not defective.")

b.save()
