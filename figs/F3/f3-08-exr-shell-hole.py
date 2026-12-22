"""F3, Chapter 8, fig:ith-exr-shell-hole. A charged shell with a small hole: the field inside and in the hole.

A cut through a thin spherical shell of radius R = 0.15 m with the charge Q = 10 nC spread evenly (the thick grey ring,
with + signs), and a round hole of radius b = 1.0 cm at the top. The hole is drawn as a gap of 15 degrees of arc,
about twice its true size 2b/R = 0.133 rad = 7.6 degrees (asserted), and a small label says "not to scale". The shell
with the hole is the whole shell plus the charge -sigma pi b^2 at the hole, with sigma = Q/(4 pi R^2) and epsilon_0 =
8.8541878188e-12 F/m. At the centre an accent arrow points up, toward the hole: 4.44 V/m.
In the hole a short arrow points out: sigma/(2 epsilon_0) = 1997 V/m. Right outside the shell at the side a longer
arrow points out: sigma/epsilon_0 = 3994 V/m; the hole arrow is drawn half as long (asserted). The arrow at the centre
is not on that scale (it would be 1/900 of the side arrow). Asserted: sigma = 3.537e-8 C/m^2; sigma/epsilon_0 = 3994
V/m; sigma/(2 epsilon_0) = 1997 V/m; the missing charge sigma pi b^2 = 1.111e-11 C; its field at the centre
q/(4 pi epsilon_0 R^2) = sigma b^2/(4 epsilon_0 R^2) = 4.44 V/m.
"""

import math

import numpy as np

from phb.figlib import figure, style

EPS0, Q, R, B = 8.8541878188e-12, 10e-9, 0.15, 0.010
SIGMA = Q / (4 * math.pi * R ** 2)
E_OUT = SIGMA / EPS0
E_HOLE = SIGMA / (2 * EPS0)
Q_HOLE = SIGMA * math.pi * B ** 2
E_CENTRE = Q_HOLE / (4 * math.pi * EPS0 * R ** 2)

assert round(SIGMA, 11) == 3.537e-8
assert round(E_OUT) == 3994 and round(E_HOLE) == 1997
assert round(Q_HOLE, 14) == 1.111e-11
assert round(E_CENTRE, 2) == 4.44 and abs(E_CENTRE - SIGMA * B ** 2 / (4 * EPS0 * R ** 2)) < 1e-12

RD = 1.5                                   # the radius in the drawing (units of 10 cm)
GAP = 15.0                                 # the hole, in degrees of arc (not to scale)
L_OUT = 0.9                                # the length of the arrow of 3994 V/m in the drawing
L_HOLE = L_OUT * E_HOLE / E_OUT
assert abs(L_HOLE / L_OUT - 0.5) < 1e-12
assert round(math.degrees(2 * B / R), 1) == 7.6 and GAP > math.degrees(2 * B / R)

ALT = ("A cut through a thin charged shell of radius 0.15 metres, drawn as a thick grey ring with plus signs, with a "
       "gap at the top: a small round hole, drawn about twice as large as its radius of 1.0 centimetre and labelled "
       "not to scale. At the centre an accent arrow points up toward the hole, labelled 4.44 volts per metre. In the "
       "hole a short arrow points out, labelled 1997 volts per metre. Right outside the ring at the side an arrow "
       "twice as long points out, labelled 3994 volts per metre.")


def polar(r, deg):
    t = math.radians(deg)
    return np.array([r * math.cos(t), r * math.sin(t)])


@figure("f3-08-exr-shell-hole", size=(3.2, 2.7), alt=ALT)
def exr_shell_hole(c):
    c.arc((0, 0), RD, 90 + GAP / 2, 90 - GAP / 2 + 360, n=240, color="muted", width=3.2)
    for deg in (130, 160, 200, 230, 270, 310, 340, 50, 20):
        c.label(polar(RD + 0.2, deg), "+", pos="center", size="footnotesize")
    c.point((0, 0), r=1.4)
    c.arrow((0, 0), (0, 0.65), color="accent", width=style.CURVE)
    c.label((0, 0.4), f"{E_CENTRE:.2f}\\ \\mathrm{{V/m}}", pos="right", color="accent", gap=4)
    c.arrow((0, RD), (0, RD + L_HOLE), color="ink", width=style.CURVE)
    c.label((0, RD + L_HOLE / 2), f"{E_HOLE:.0f}\\ \\mathrm{{V/m}}", pos="right", gap=5)
    c.arrow(polar(RD + 0.05, 0), polar(RD + 0.05 + L_OUT, 0), color="ink", width=style.CURVE)
    c.label(polar(RD + 0.05 + L_OUT / 2, 0), f"{E_OUT:.0f}\\ \\mathrm{{V/m}}", pos="above", gap=4)
    c.text(polar(RD + 0.15, 90 + GAP / 2 + 3), "hole, not to scale", pos="above left", size="footnotesize", gap=2)
    c.segment((0, 0), polar(RD, 225), color="muted", width=style.CONSTR)
    c.label(polar(0.55 * RD, 225), "R = 0.15\\ \\mathrm{m}", pos="below right", gap=3)
