"""R1, Chapter 7, fig:fvc-hyperbola. Four-velocities divided by c of bodies that move along x, with U^1/c across and
U^0/c up, on one scale.

The arrows (beta gamma, gamma) for beta = 0, 0.6 and 0.8: to (0, 1), (0.75, 1.25) and (4/3, 5/3). The hyperbola
(U^0/c)^2 - (U^1/c)^2 = 1 holds the tips, and the dashed ray of light U^0 = U^1 is its asymptote.
"""

from _r1_02 import gamma

from _r1_05 import axes_st, hyperbola_up, light, ticks_st

from phb.figlib import figure, style

BETAS = (0.0, 0.6, 0.8)
TIPS = [(b * gamma(b), gamma(b)) for b in BETAS]
assert max(abs(TIPS[1][0] - 0.75), abs(TIPS[1][1] - 1.25)) < 1e-12
assert max(abs(TIPS[2][0] - 4 / 3), abs(TIPS[2][1] - 5 / 3)) < 1e-12
for x, y in TIPS:
    assert abs(y * y - x * x - 1) < 1e-12

ALT = ("A graph with U one over c across and U zero over c up, on one scale. A dashed ray of light leaves the "
       "origin at 45 degrees. A hyperbola starts at 1 on the upright axis and bends to the right, coming closer to "
       "the ray. Three arrows run from the origin to the hyperbola: one straight up to 1, one to 0.75 and 1.25 "
       "for a body at 0.6 c, and one to 1.33 and 1.67 for a body at 0.8 c.")


@figure("r1-07-hyperbola", size=(3.9, 3.2), alt=ALT)
def hyperbola(c):
    c.view(-0.55, 3.2, -0.45, 2.75)
    light(c, (0.0, 0.0), (2.3, 2.3))
    axes_st(c, -0.3, 2.3, -0.3, 2.3, xname="", yname="", over=0.2)
    c.text((2.5, 0.0), "$U^1/c$", pos="right", gap=3)
    c.text((0.0, 2.5), "$U^0/c$", pos="right", gap=4)
    ticks_st(c, xs=(1, 2), ys=(1, 2), ylabels=False)
    c.label((0.0, 2.0), "2", pos="left", size="footnotesize", gap=2.6, tick=True)
    hyperbola_up(c, 0.0, 2.05, color="ink", width=style.CURVE)
    for (x, y), b in zip(TIPS, BETAS):
        c.path([(0.0, 0.0), (x, y)], color="accent", width=style.VECTOR, arrow="->")
    c.text(TIPS[0], "1", pos="left", gap=4)
    c.text(TIPS[1], "$0.6c$", pos="above left", color="accent", gap=3)
    c.text(TIPS[2], "$0.8c$", pos="above left", color="accent", gap=3)
    c.point((0.0, 0.0), color="ink", r=2.2)
