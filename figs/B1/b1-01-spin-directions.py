"""B1, Chapter 1, fig:kck-spin-directions. The direction of the Magnus force, omega-hat x v-hat, for three spins. In
each drawing the spin axis is perpendicular to the page: a dot in a circle points out of the page, a cross into it.
(a) Backspin seen from the side, the ball moving right: omega out of the page, the force up. (b) Topspin: omega into
the page, the force down. (c) Seen from above, the ball moving up the page, spinning against the turn of the hands of
a clock: omega out of the page (up), the force to the left. The program checks each direction with the cross product."""

import numpy as np

from phb.figlib import FULL, figure, tint

R = 0.3
CASES = [  # name, omega (z out of the page), v, the curved arrow (from, to, degrees), arrow at the end
    ("backspin", (0, 0, 1), (1, 0, 0), (40, 140)),
    ("topspin", (0, 0, -1), (1, 0, 0), (140, 40)),
    ("from above", (0, 0, 1), (0, 1, 0), (-50, 50)),
]
for _, w, v, _ in CASES:
    f = np.cross(w, v)
    assert abs(np.linalg.norm(f) - 1) < 1e-12
assert tuple(np.cross(CASES[0][1], CASES[0][2])) == (0, 1, 0)        # backspin: up
assert tuple(np.cross(CASES[1][1], CASES[1][2])) == (0, -1, 0)       # topspin: down
assert tuple(np.cross(CASES[2][1], CASES[2][2])) == (-1, 0, 0)       # from above: to the left of the motion

ALT = ("Three balls. (a) A ball moving to the right with a curved arrow over its top from right to left, a dot in a "
       "circle for the spin axis out of the page, and a force arrow up. (b) A ball moving to the right with a curved "
       "arrow over its top from left to right, a cross in a circle for the axis into the page, and a force arrow "
       "down. (c) A ball seen from above moving up the page, with a curved arrow on its right side going up, a dot "
       "in a circle, and a force arrow to the left.")


def axis_mark(c, p, out):
    c.circle(p, 0.07, color="ink", fill="white")
    if out:
        c.point(p, color="ink", r=1.2)
    else:
        d = 0.05
        c.segment((p[0] - d, p[1] - d), (p[0] + d, p[1] + d), color="ink", width=0.5)
        c.segment((p[0] - d, p[1] + d), (p[0] + d, p[1] - d), color="ink", width=0.5)


@figure("b1-01-spin-directions", size=(FULL, 1.9), panels=3, alt=ALT)
def spin_directions(*cs):
    for c, (name, w, v, (a0, a1)) in zip(cs, CASES):
        c.circle((0, 0), R, color="ink", fill=tint("muted", 0.9))
        if a1 > a0:
            c.arc((0, 0), R + 0.1, a0, a1, color="ink", arrow="->")
        else:
            c.arc((0, 0), R + 0.1, a1, a0, color="ink", arrow="<-")
        axis_mark(c, (0, 0), w[2] > 0)
        f = np.cross(w, v)
        c.arrow((-v[0] * 0.0 + v[0] * R * 1.6 - (0.0 if v[0] else 0), v[1] * R * 1.6),
                (v[0] * (R * 1.6 + 0.45), v[1] * (R * 1.6 + 0.45)), color="ink", label=r"\vec v", pos="above"
                if v[0] else "right")
        c.arrow((f[0] * R, f[1] * R), (f[0] * (R + 0.6), f[1] * (R + 0.6)), color="accent",
                label=r"\vec F_\mathrm{M}", pos="right" if f[1] else "above")
        c.caption = name
        c.view(-1.2, 1.3, -1.3, 1.1)
