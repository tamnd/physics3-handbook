"""F3, Chapter 8, fig:ith-node-charge. The equation of continuity for charge, for a surface that cuts wires.

(a) A junction of three wires with a closed surface (dashed circle) about it. The current I_1 = 2.0 A comes in on the
left wire and I_2 = 1.2 A goes out on the upper wire; in a steady state the current out of the surface is zero, so the
program finds I_3 = I_1 - I_2 = 0.8 A out on the lower wire (asserted), drawn in the accent. (b) A capacitor, two
plates, with the wire of I_3 into the left plate and a closed surface (dashed ellipse) about that plate only, through
the gap between the plates. The current comes in and none goes out, so the charge inside grows at the rate I_3: the
plate gains Q = I_3 t = 4.0e-3 C in t = 5.0e-3 s (asserted, as in ex:ith-node). The plus signs on the plate, the
charge that grows, are in the accent. Each arrow sits on its wire outside the surface.
"""

import math

import numpy as np

from phb.figlib import figure, style

I1, I2, T = 2.0, 1.2, 5.0e-3
I3 = I1 - I2
Q = I3 * T
assert abs(I3 - 0.8) < 1e-12 and abs(I1 - I2 - I3) < 1e-12
assert abs(Q - 4.0e-3) < 1e-15

ALT = ("Two panels. (a) A junction of three wires inside a dashed circle. An arrow on the left wire brings in 2.0 A; "
       "an arrow on the upper right wire takes out 1.2 A; an accent arrow on the lower right wire takes out 0.8 A. (b)"
       " A capacitor of two parallel plates. A wire with an arrow and the current I 3 comes into the left plate, which"
       " carries accent plus signs. A dashed closed curve goes around the left plate alone, passing through the gap "
       "between the plates. The words below say: current in, none out: the charge inside grows.")

U2 = np.array([math.cos(math.radians(32)), math.sin(math.radians(32))])
U3 = np.array([math.cos(math.radians(-32)), math.sin(math.radians(-32))])


def junction(c):
    c.view(-1.6, 1.6, -1.75, 1.1)
    o = np.zeros(2)
    for a, b in (((-1.55, 0.0), o), (o, 1.6 * U2), (o, 1.6 * U3)):
        c.segment(a, b, color="ink", width=style.VECTOR)
    c.circle(o, 0.55, color="ink", width=style.VECTOR, dash="dashed")
    c.point(o, color="ink", r=2.0)
    c.arrow((-1.35, 0.0), (-0.8, 0.0), color="ink", width=style.CURVE)
    c.label((-1.07, 0.0), rf"{I1:.1f}\,\mathrm{{A}}", pos="above", gap=4)
    c.arrow(0.8 * U2, 1.35 * U2, color="ink", width=style.CURVE)
    c.label(1.07 * U2, rf"{I2:.1f}\,\mathrm{{A}}", pos="above left", gap=4)
    c.arrow(0.8 * U3, 1.35 * U3, color="accent", width=style.CURVE)
    c.label(1.07 * U3, rf"{I3:.1f}\,\mathrm{{A}}", pos="below left", color="accent", gap=4)
    c.caption = "a junction"


def plate(c):
    c.view(-1.6, 1.6, -1.75, 1.1)
    xl, xr, h = 0.0, 0.5, 0.7
    c.segment((-1.55, 0.0), (xl, 0.0), color="ink", width=style.VECTOR)
    c.segment((xr, 0.0), (1.55, 0.0), color="ink", width=style.VECTOR)
    for x in (xl, xr):
        c.segment((x, -h), (x, h), color="ink", width=2.4)
    t = np.linspace(0, 2 * math.pi, 241)
    c.path(np.column_stack([-0.1 + 0.4 * np.cos(t), 0.92 * np.sin(t)]), color="ink", width=style.VECTOR,
           dash="dashed", closed=True)
    c.arrow((-1.35, 0.0), (-0.8, 0.0), color="ink", width=style.CURVE)
    c.label((-1.07, 0.0), "I_3", pos="above", gap=4)
    for y in (-0.45, 0.0, 0.45):
        c.label((xl + 0.12, y), "+", pos="center", color="accent")
    c.text((0.0, -1.3), "current in, none out:", pos="center", size="footnotesize")
    c.text((0.0, -1.6), "the charge inside grows", pos="center", size="footnotesize")
    c.caption = "a capacitor plate"


@figure("f3-08-node-charge", size=(4.2, 2.2), panels=2, cols=2, alt=ALT)
def node_charge(a, b):
    junction(a)
    plate(b)
