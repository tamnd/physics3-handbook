"""R1, Chapter 7: the numbers that the four-vector diagrams of the chapter share, in years and light years.

A ship leaves the origin at 0.8c and reaches a planet 4 light years away after 5 years: A = (5, 4). A flash of light
sent at the departure reaches the planet after 4 years: L = (4, 4). A beacon on the planet flashes 2 years after the
departure: B = (2, 4). The frame S' moves at 0.6c (gamma = 1.25, beta gamma = 0.75). There A = (3.25, 1.25),
L = (2, 2) and B = (-0.5, 3.5), and the norms are 9, 0 and -12 in both frames, with A.B = -6 and A.L = 4
(ex:fvc-three-arrows). In S' the planet moves along x' = 3.2 - 0.6 ct'. The components are written (time, space),
and the drawings take (x, ct).
"""

from _r1_02 import gamma

from _r1_05 import boost

B_FRAME = 0.6
G_FRAME = gamma(B_FRAME)
assert abs(G_FRAME - 1.25) < 1e-12

# (x, ct) in S
A = (4.0, 5.0)
L = (4.0, 4.0)
B = (4.0, 2.0)
ARROWS = {"A": A, "L": L, "B": B}


def norm(p) -> float:
    """c^2 t^2 - x^2 of the arrow from the origin to p = (x, ct)."""
    return p[1] ** 2 - p[0] ** 2


def dot(p, q) -> float:
    """The scalar product of the arrows from the origin to p and q, given as (x, ct)."""
    return p[1] * q[1] - p[0] * q[0]


# (x', ct') in S'
AP = boost(B_FRAME, *A)
LP = boost(B_FRAME, *L)
BP = boost(B_FRAME, *B)
ARROWS_P = {"A": AP, "L": LP, "B": BP}
assert max(abs(AP[0] - 1.25), abs(AP[1] - 3.25)) < 1e-12
assert max(abs(LP[0] - 2.0), abs(LP[1] - 2.0)) < 1e-12
assert max(abs(BP[0] - 3.5), abs(BP[1] + 0.5)) < 1e-12
for k in "ALB":
    assert abs(norm(ARROWS[k]) - norm(ARROWS_P[k])) < 1e-12
assert [norm(A), norm(L), norm(B)] == [9.0, 0.0, -12.0]
assert dot(A, B) == -6.0 and abs(dot(AP, BP) + 6.0) < 1e-12 and abs(dot(AP, LP) - 4.0) < 1e-12


def planet_p(ctp: float) -> float:
    """x' of the planet in S' at the time ct'."""
    return 4.0 / G_FRAME - B_FRAME * ctp


assert abs(planet_p(AP[1]) - AP[0]) < 1e-12 and abs(planet_p(BP[1]) - BP[0]) < 1e-12
