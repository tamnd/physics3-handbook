"""E1, Chapter 2, fig:efl-water. The water molecule as a dipole, to scale: O-H bonds of 95.8 pm at 104.5 degrees
[@hoy1979]. The oxygen pulls electrons toward itself, so the O end is negative and the H ends positive; the dipole
moment p = 1.855 D = 6.19e-30 C m [@clough1973] points from O toward the middle of the two H atoms."""

import math

import numpy as np

from phb.figlib import WIDE, figure

ALT = ("A water molecule drawn to scale: a large oxygen atom with two smaller hydrogen atoms attached at an angle of "
       "104.5 degrees, each 95.8 picometres from the oxygen. The oxygen side is marked with a negative sign, the "
       "hydrogen side with positive signs, and an arrow p points from the oxygen toward the point midway between the "
       "two hydrogen atoms.")

BOND = 95.8
ANGLE = math.radians(104.5)


@figure("e1-02-water", size=(WIDE, 1.7), alt=ALT)
def water(c):
    c.view(-150, 150, -72, 82)
    o = np.array([0.0, 40.0])
    hs = [o + BOND * np.array([s * math.sin(ANGLE / 2), -math.cos(ANGLE / 2)]) for s in (-1, 1)]
    for h in hs:
        c.segment(o, h, color="muted", width=3.0)
    c.circle(o, 33, color="ink", fill="white", width=0.8, layer=3)
    c.label(o, r"\mathrm{O}", pos="center", gap=0)
    c.label(o, r"\delta^-", pos="above right", gap=22)
    for h in hs:
        c.circle(h, 21, color="accent", fill="white", width=0.8, layer=3)
        c.label(h, r"\mathrm{H}", pos="center", gap=0)
        c.label(h, r"\delta^+", pos="below", gap=16)
    mid = (hs[0] + hs[1]) / 2
    c.arrow(o + np.array([0, -36]), mid + np.array([0, -4]), color="ink", width=1.2, label=r"\mathbf{p}",
            pos="right", at=0.5)
    c.angle(o, hs[0], hs[1], label=r"104.5^\circ", r=52)
    c.label((hs[1] + o) / 2, r"95.8\ \mathrm{pm}", pos="above right", gap=6)
