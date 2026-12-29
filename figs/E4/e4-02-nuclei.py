"""E4, Chapter 2, fig:mpl-nuclei. Prolate, spherical and oblate nuclei round the axis of the spin.

All three are spheroids of uniform charge with the same volume, drawn to one scale in fm, the spin axis vertical
(dashed). (a) Prolate, Q > 0, the shape of 175Lu from the text: Q = +3.49 b, I = 7/2, so Q0 = Q (I + 1)(2I + 3) /
(I (2I - 1)) = 7.48 b; with Z = 71, a^2 - b^2 = 5 Q0 / 2Z = 26.3 fm^2, and with (a + b)/2 = 1.2 A^(1/3) fm = 6.71 fm,
a = 7.69 fm along the axis and b = 5.73 fm across it, a/b = 1.34. (b) The sphere of the same volume, radius
(a b^2)^(1/3) = 6.32 fm, Q = 0. (c) Oblate, Q < 0, the same volume and the same ratio of the axes turned the other way:
5.20 fm along the axis and 6.97 fm across. The equator of each is drawn as an ellipse seen from a little above, the
back half dashed. Asserted: a = 7.69 fm and b = 5.73 fm to the hundredth, as in the caption, and equal volumes.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

Q, SPIN, Z, A = 349.0, 3.5, 71, 175                  # Q in fm^2
Q0 = Q * (SPIN + 1) * (2 * SPIN + 3) / (SPIN * (2 * SPIN - 1))
D2 = 5 * Q0 / (2 * Z)
SUM = 2 * 1.2 * A ** (1 / 3)
AX = (SUM + D2 / SUM) / 2
BX = (SUM - D2 / SUM) / 2
assert abs(Q0 - 747.9) < 0.1 and abs(SUM / 2 - 6.71) < 0.005
assert round(AX, 2) == 7.69 and round(BX, 2) == 5.73
R0 = (AX * BX * BX) ** (1 / 3)
K = AX / BX
OA, OB = R0 / K ** (2 / 3), R0 * K ** (1 / 3)          # oblate: along the axis, across
assert abs(OA * OB * OB - AX * BX * BX) < 1e-9 and abs(OB / OA - K) < 1e-12
assert round(R0, 2) == 6.32 and round(OA, 2) == 5.20 and round(OB, 2) == 6.97
TILT = 0.22                                          # the equator ellipse: height / width


def body(c, along, across, labels):
    t = np.linspace(0, 2 * math.pi, 241)
    c.path(np.stack([across * np.cos(t), along * np.sin(t)], axis=1), color="ink", width=style.CURVE, closed=True,
           fill=tint("accent", 0.72))
    front = np.linspace(math.pi, 2 * math.pi, 121)
    back = np.linspace(0, math.pi, 121)
    c.path(np.stack([across * np.cos(front), TILT * across * np.sin(front)], axis=1), color="muted",
           width=style.CONSTR)
    c.path(np.stack([across * np.cos(back), TILT * across * np.sin(back)], axis=1), color="muted",
           width=style.CONSTR, dash="dashed")
    c.segment((0, -9.2), (0, 9.4), color="ink", width=style.VECTOR, dash="dashed", arrow="->")
    if labels[0]:
        c.arrow((0, 0), (0, along), color="ink", width=style.CTRL)
        c.label((0, along * 0.55), labels[0], pos="right", size="footnotesize", halo=True)
    c.arrow((0, 0), (across, 0), color="ink", width=style.CTRL)
    c.label((across * 0.5, 0), labels[1], pos="below", size="footnotesize", halo=True)


ALT = ("Three shapes drawn to the same scale, each round a dashed vertical axis with an arrow at the top for the "
       "spin. (a) An upright egg shape, taller than wide, with its half axes marked 7.69 fm up and 5.73 fm across. "
       "(b) A circle of radius 6.32 fm. (c) A flattened shape, wider than tall, with half axes 5.20 fm up and 6.97 "
       "fm across. A thin ellipse across the middle of each marks its equator.")


@figure("e4-02-nuclei", size=(FULL, 2.1), panels=3, share=True, alt=ALT)
def nuclei(a, b, c):
    for cv in (a, b, c):
        cv.view(-8.0, 8.0, -9.4, 9.6)
    body(a, AX, BX, (f"{AX:.2f}\\ \\mathrm{{fm}}", f"{BX:.2f}\\ \\mathrm{{fm}}"))
    a.caption = "prolate, $Q > 0$"
    body(b, R0, R0, (None, f"{R0:.2f}\\ \\mathrm{{fm}}"))
    b.caption = "sphere, $Q = 0$"
    body(c, OA, OB, (f"{OA:.2f}\\ \\mathrm{{fm}}", f"{OB:.2f}\\ \\mathrm{{fm}}"))
    c.caption = "oblate, $Q < 0$"
