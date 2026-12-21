"""F3, Chapter 6, fig:dvc-point-source. The flow of a sheet of water away from a jet, eq:dvc-sheet-source.

v = Q/(2 pi h r) away from the jet, with Q = 1.0e-4 m^3/s and h = 5.0 mm: 0.064 m/s at 5 cm and 0.032 m/s at 10 cm
(asserted). (a) Arrows on rings round the jet, longest near it, and the two circles r = 5 cm and r = 10 cm, dashed.
(b) A small box between the circles r1 = 6 cm and r2 = 9 cm and two rays 30 degrees apart: the inner side is
shorter and its arrows longer, the outer side longer and its arrows shorter; v r is the same on both (asserted), so
the flows in and out are equal.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

Q, H = 1.0e-4, 5.0e-3


def speed(r):
    return Q / (2 * math.pi * H * r)


assert abs(speed(0.05) - 0.064) < 5e-4 and abs(speed(0.10) - 0.032) < 5e-4
R1, R2, HALF = 6.0, 9.0, math.radians(15)
assert abs(speed(R1 / 100) * R1 - speed(R2 / 100) * R2) < 1e-12

ALT = ("Two drawings of a thin sheet of water spreading from a jet. (a) The jet is a dot at the centre, and arrows "
       "point away from it in all directions, long near the jet and shorter farther out. Two dashed circles go "
       "round the jet, one at 5 centimetres and one at 10 centimetres. (b) A close view of a small box between two "
       "circles, bounded by two straight lines from the jet. Three long arrows enter through its short inner side "
       "and three shorter arrows leave through its longer outer side.")


@figure("f3-06-point-source", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def point_source(a, b):
    a.view(-13, 13, -12, 12)
    k = 40.0                                  # cm of arrow per m/s
    for r in (3.5, 7.0, 10.5):
        n = 8 if r < 5 else 12
        for j in range(n):
            t = 2 * math.pi * (j + 0.5 * (r > 5)) / n
            u = np.array([math.cos(t), math.sin(t)])
            L = k * speed(r / 100)
            a.arrow(r * u - L / 2 * u, r * u + L / 2 * u, color="ink")
    for r, lab in ((5.0, "5\\ \\mathrm{cm}"), (10.0, "10\\ \\mathrm{cm}")):
        a.circle((0, 0), r, color="accent", width=style.VECTOR, dash="dashed")
        u = (math.cos(math.radians(-60)), math.sin(math.radians(-60)))
        a.label(((r + 0.6) * u[0], (r + 0.6) * u[1]), lab, pos="right", gap=1, halo=True)
    a.point((0, 0), r=2.4)
    a.text((0.0, 0.0), "jet", pos="above left", size="small", halo=True)
    a.caption = "the sheet round the jet"

    b.view(4.6, 11.6, -3.6, 3.6)
    for r in (R1, R2):
        t = np.linspace(-1.6 * HALF, 1.6 * HALF, 50)
        b.path(np.stack([r * np.cos(t), r * np.sin(t)], 1), color="accent", width=style.CTRL, dash="dashed")
    t = np.linspace(-HALF, HALF, 40)
    inner = np.stack([R1 * np.cos(t), R1 * np.sin(t)], 1)
    outer = np.stack([R2 * np.cos(t), R2 * np.sin(t)], 1)
    b.path(np.vstack([inner, outer[::-1]]), color="ink", width=style.VECTOR, closed=True, fill=tint("ink", 0.92))
    k = 16.0
    for f in (-0.6, 0.0, 0.6):
        u = np.array([math.cos(f * HALF), math.sin(f * HALF)])
        L1, L2 = k * speed(R1 / 100), k * speed(R2 / 100)
        b.arrow((R1 - L1) * u, R1 * u, color="ink", width=style.VECTOR)
        b.arrow(R2 * u, (R2 + L2) * u, color="ink", width=style.VECTOR)
    b.label((R1 * math.cos(1.6 * HALF), R1 * math.sin(1.6 * HALF)), "r_1", pos="above")
    b.label((R2 * math.cos(1.6 * HALF), R2 * math.sin(1.6 * HALF)), "r_2", pos="above")
    b.caption = "a box between two circles"
