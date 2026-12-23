"""A1, Chapter 10, fig:mwy-disk. Why Herschel and Kapteyn put the Sun near the centre: a model disk counted from
inside, with and without dust (the still picture of the moving figure mwy-disk).

The model is the one of _a1_10.py: an exponential disk of stars of scale length 2.6 kpc (blandhawthorn2016), cut at
15 kpc, every star of absolute magnitude 0, counted to the magnitude 15. The Sun is 8.2 kpc from the centre.
(a) The disk seen face-on from the north galactic pole, darker where the stars are denser. Without dust the counts
reach 10 kpc from the Sun (the dashed circle); with 1 magnitude of dust per kiloparsec (carroll2007, Section 12.1)
they reach only 2.78 kpc (the solid circle), where the disk looks nearly the same all round.
(b) The number of stars counted in a thin wedge of the plane toward each galactic longitude l, on a log scale, in
units of the count toward l = 90 degrees without dust. Without dust the count toward the centre (l = 0) is 125 times
the count toward the anticentre (l = 180 degrees); with the dust the ratio falls to 4.1, and the Sun seems to sit
near the middle of what it can see. The program checks these numbers.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

from _a1_10 import A_PER_KPC, H_DISK, R0, R_EDGE, counts, legend, reach

D_CLEAR, D_DUST = reach(0.0), reach(A_PER_KPC)
LS, N_CLEAR = counts(R0, 0.0)
_, N_DUST = counts(R0, A_PER_KPC)
I0, I90, I180 = 180, 270, 0              # the indices of l = 0, 90 and 180 degrees in LS
REF = N_CLEAR[I90]
assert abs(LS[I0]) < 1e-9 and abs(LS[I90] - 90) < 1e-9 and abs(LS[I180] + 180) < 1e-9
assert round(D_CLEAR, 1) == 10.0 and round(D_DUST, 2) == 2.78
assert round(N_CLEAR[I0] / N_CLEAR[I180]) == 125 and round(N_DUST[I0] / N_DUST[I180], 1) == 4.1

ALT = ("Two panels. Left: a disk of stars seen from above, darkest at the centre and fading outward, with the Sun "
       "marked about halfway out below the centre. A large dashed circle around the Sun, of radius 10 kiloparsecs, "
       "marks how far the counts reach without dust; it takes in the centre of the disk. A small solid circle, of "
       "radius 2.8 kiloparsecs, marks how far they reach through the dust. Right: the number of stars counted "
       "toward each galactic longitude from minus 180 to 180 degrees, on a log scale. Without dust the count has a "
       "tall peak toward the centre at 0 degrees, 125 times the count toward 180 degrees. With dust the curve is "
       "low and nearly flat, only 4 times higher toward the centre than away from it.")

SUN = np.array([0.0, -R0])


@figure("a1-10-disk", size=(FULL, 2.75), alt=ALT)
def disk(c):
    for r in np.arange(R_EDGE, 0, -0.5):
        c.circle((0, 0), r, fill=tint("ink", 0.95 - 0.55 * math.exp(-r / H_DISK)), color=None)
    c.circle((0, 0), R_EDGE, color="muted", width=style.CONSTR)
    c.point((0, 0), color="ink", r=1.6)
    c.text((0, 0), "centre", pos="right", gap=3)
    c.circle(SUN, D_CLEAR, color="ink", width=style.CTRL, dash="dashed")
    c.circle(SUN, D_DUST, color="accent", width=style.CURVE)
    c.point(SUN, color="accent", r=2.0)
    c.text(SUN + (0, -D_DUST), "Sun", pos="below", gap=2)
    c.text(SUN + (D_CLEAR * math.cos(math.radians(-35)), D_CLEAR * math.sin(math.radians(-35))),
           "no dust", pos="below right", gap=1)
    c.text(SUN + (-D_DUST, 0), "dust", pos="left", gap=2, color="accent")
    ph.dimension(c, (-R_EDGE, -R_EDGE - 3.2), (-R_EDGE + 5, -R_EDGE - 3.2), "5\\ \\mathrm{kpc}")
    c.text((-R_EDGE - 1, R_EDGE + 1), "(a)", pos="right", gap=0)

    f = ph.Frame(c, (-180, 180), (-1.5, 1.5), box=(23, -13, 49, 13))
    f.axes("l", r"N/N_{90}", r"^\circ", xticks=[-180, -90, 0, 90, 180], yticks=[-1, 0, 1],
           yticklabels=["0.1", "1", "10"], grid=False, over=(1.2, 1.2))
    f.curve((LS, np.log10(N_CLEAR / REF)), color="ink", width=style.CURVE)
    f.curve((LS, np.log10(N_DUST / REF)), color="accent", width=style.CURVE)
    legend(c, f(60, 1.3), [("no dust", "ink", "solid", style.CURVE),
                           ("1 mag/kpc", "accent", "solid", style.CURVE)], step=2.6, length=3.5)
    c.text((19.5, R_EDGE + 1), "(b)", pos="right", gap=0)
