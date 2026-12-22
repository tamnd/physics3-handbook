"""Q1, Chapter 5, fig:xry-bragg-planes. Two rays reflected from neighbouring planes of atoms at the glancing angle
theta = 30 degrees: the lower ray goes the extra path 2 d sin theta, the two segments between the feet of the
perpendiculars from the upper atom and the lower atom, thm:xry-bragg."""

import math

from phb.figlib import FULL, figure, style

ALT = ("Three horizontal rows of dots, one above the other, labelled planes of atoms; the distance between two rows "
       "is marked d. Two parallel rays come down from the upper left at the angle theta to the rows. The first "
       "reflects from a dot of the top row, the second from the dot below it in the second row, and both go up to "
       "the upper right at the same angle theta. Two dashed lines from the top dot meet the second ray at right "
       "angles before and after the reflection, and the two short segments of the second ray between the dashed "
       "lines and the lower dot are each labelled d sin theta.")

TH = math.radians(30)
CS, SN = math.cos(TH), math.sin(TH)
D = 1.0                     # the spacing of the planes
L = 3.6                     # the length of a ray
IN = (-SN * CS * D, -D + SN * SN * D)      # the feet of the perpendiculars from the top atom on the lower ray
OUT = (SN * CS * D, -D + SN * SN * D)


@figure("q1-05-bragg-planes", size=(FULL, 2.6), alt=ALT)
def bragg_planes(c):
    for k in range(3):
        for i in range(-3, 4):
            c.point((1.25 * i, -k * D), color="ink", r=2.2)
    c.text((3.75, -2 * D), "planes of atoms", pos="below left", gap=6)
    c.arrow((-4.3, 0.0), (-4.3, -D), both=True, width=style.CTRL)
    c.label((-4.3, -D / 2), "d", pos="left")
    for y0 in (0.0, -D):
        c.arrow((-L * CS, y0 + L * SN), (-0.05 * CS, y0 + 0.05 * SN), color="accent", width=style.VECTOR)
        c.arrow((0.0, y0), (L * CS, y0 + L * SN), color="accent", width=style.VECTOR)
    c.segment((0.0, 0.0), IN, color="ink", width=style.CTRL, dash="dashed")
    c.segment((0.0, 0.0), OUT, color="ink", width=style.CTRL, dash="dashed")
    c.right_angle(IN, (0.0, 0.0), (0.0, -D))
    c.right_angle(OUT, (0.0, 0.0), (0.0, -D))
    c.segment(IN, (0.0, -D), color="accent", width=2.2)
    c.segment((0.0, -D), OUT, color="accent", width=2.2)
    c.label(((IN[0]) / 2 - 0.05, (IN[1] - D) / 2), r"d\sin\theta", pos="left", gap=6)
    c.label(((OUT[0]) / 2 + 0.05, (OUT[1] - D) / 2), r"d\sin\theta", pos="right", gap=6)
    c.angle((0.0, 0.0), (-CS, SN), (-1.0, 0.0), r=24, label=r"\theta")
    c.angle((0.0, 0.0), (1.0, 0.0), (CS, SN), r=24, label=r"\theta")
