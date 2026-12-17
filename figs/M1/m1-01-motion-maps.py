"""M1, Chapter 1, fig:motion-maps. Motion maps: the position at equal times, the velocity and the acceleration.

Four motions along x with constant acceleration, each drawn as dots at t = 0, 1, ..., 4 (in units of the time step).
(a) moves right and speeds up (v0 = 1, a = 0.5); (b) moves right and slows down (v0 = 3, a = -0.5); (c) moves left
and speeds up (v0 = -1, a = -0.5); (d) moves left and slows down (v0 = -3, a = 0.5). The velocity arrows are drawn
at each dot, and the acceleration arrow once at the side. Speeding up when v and a point the same way.
"""

from phb.figlib import FULL, figure, style

CASES = [(1.0, 0.5), (3.0, -0.5), (-1.0, -0.5), (-3.0, 0.5)]
K = 0.35   # length of a velocity arrow for 1 unit of velocity


def positions(v0, a):
    return [v0 * t + a * t * t / 2 for t in range(5)]


for v0, a in CASES:
    x = positions(v0, a)
    gaps = [abs(x[i + 1] - x[i]) for i in range(4)]
    speeding = v0 * a > 0
    assert all((g2 > g1) == speeding for g1, g2 in zip(gaps, gaps[1:]))


def mmap(c, v0, a):
    x = positions(v0, a)
    shift = -min(x) if v0 < 0 else 0.0
    lo, hi = min(x) + shift, max(x) + shift
    c.segment((lo - 0.6, 0), (hi + 0.6, 0), color="light", width=style.CONSTR)
    for t, xx in enumerate(x):
        p = (xx + shift, 0)
        c.point(p, r=2.0)
        v = v0 + a * t
        if abs(v) > 1e-9:
            c.arrow((p[0], 0.45), (p[0] + K * v, 0.45), color="accent", width=style.VECTOR)
    ax = hi + 1.0 if a > 0 else lo - 1.0
    c.arrow((ax, -0.5), (ax + 1.2 * a, -0.5), color="ink", width=style.CURVE)
    c.label((ax + 0.6 * a, -0.5), "\\mathbf{a}", pos="below", size="footnotesize")
    c.label((x[0] + shift + K * v0 / 2, 0.45), "\\mathbf{v}", pos="above", color="accent", size="footnotesize")


ALT = ("Four rows of dots, each with arrows above the dots and one black arrow below. In the first row the dots move "
       "right with growing gaps; the coloured velocity arrows point right and grow, and the black acceleration "
       "arrow points right. In the second the dots move right with shrinking gaps and the acceleration points left. "
       "The third and fourth rows are the mirror images.")


@figure("m1-01-motion-maps", size=(FULL, 2.6), panels=4, cols=2, alt=ALT)
def maps(a, b, c, d):
    for cv, (v0, acc), cap in zip((a, b, c, d), CASES, ("right, speeding up", "right, slowing down",
                                                         "left, speeding up", "left, slowing down")):
        mmap(cv, v0, acc)
        cv.caption = cap
