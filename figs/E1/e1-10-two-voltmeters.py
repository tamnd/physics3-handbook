"""E1, Chapter 10, fig:far-two-voltmeters. Two voltmeters joined to the same two points read different values
(mis:far-voltmeter), with numbers.

A long solenoid, seen along its axis, has a field out of the page that grows, so that its flux grows at the rate
dPhi_B/dt = 1.0 V. A ring of wire round it has two resistors, R_1 = 100 ohm on the left and R_2 = 900 ohm on the
right, which meet at the points P (top) and Q (bottom). The emf round the ring is 1.0 V, so the current is
I = 1.0 V / 1000 ohm = 1.0 mA, clockwise (Lenz's law). Each voltmeter has its + lead on P and its - lead on Q. The
loop of the left voltmeter and R_1 encloses no changing flux, so the left meter reads the voltage along R_1: the
current goes up through R_1 from Q to P, so V_P - V_Q = -I R_1 = -0.10 V. The right meter reads the voltage along
R_2, where the current goes down from P to Q: +I R_2 = +0.90 V. The difference, 1.0 V, is the emf of the loop that
the leads of the two meters make round the solenoid. Not to scale.
"""

import math

import numpy as np
from _e1_10 import out_of_page

from phb.figlib import WIDE, figure, style

EMF, R1, R2 = 1.0, 100.0, 900.0                 # V, ohm, ohm
I = EMF / (R1 + R2)                             # A, clockwise
V_LEFT, V_RIGHT = -I * R1, I * R2               # the readings V_P - V_Q along each side
assert f"{I * 1e3:.1f}" == "1.0"
assert f"{V_LEFT:+.2f}" == "-0.10" and f"{V_RIGHT:+.2f}" == "+0.90"
assert abs((V_RIGHT - V_LEFT) - EMF) < 1e-12   # the difference is the emf
assert abs(V_LEFT + V_RIGHT - (R2 - R1) * I) < 1e-12

RS, RR, XM = 1.0, 2.0, 4.4                      # the solenoid, the ring, the meters (units of the drawing)
YL = 2.7                                        # the height of the leads

ALT = ("A long solenoid seen end on, with dots for a field out of the page that grows at a rate that gives 1.0 volt. "
       "A ring of wire round it has a resistor of 100 ohms on the left and one of 900 ohms on the right. They meet "
       "at the points P at the top and Q at the bottom. A current of 1.0 milliampere flows clockwise. Two "
       "voltmeters are joined to P and Q, one with its leads on the left and one with its leads on the right. The "
       "left one reads minus 0.10 volts and the right one plus 0.90 volts.")


def polar(r, deg):
    t = math.radians(deg)
    return np.array([r * math.cos(t), r * math.sin(t)])


def resistor(c, x, y0, y1, n=6, amp=0.16):
    """A zigzag from (x, y0) to (x, y1)."""
    ys = np.linspace(y0, y1, 2 * n + 1)
    pts = [(x + (0 if k in (0, 2 * n) else amp * (1 if k % 2 else -1)), y) for k, y in enumerate(ys)]
    c.path(pts, color="ink", width=style.CURVE)


def meter(c, x, reading, side):
    """A voltmeter at (x, 0) with its + lead up to P and its - lead down to Q, and its reading."""
    c.path([(0, RR), (0, YL), (x, YL), (x, 0.42)], color="ink", width=style.CURVE)
    c.path([(0, -RR), (0, -YL), (x, -YL), (x, -0.42)], color="ink", width=style.CURVE)
    c.circle((x, 0), 0.42, color="ink", width=style.CURVE)
    c.label((x, 0), r"\mathrm{V}", pos="center")
    c.label((x, 0.42), "+", pos="above right", gap=1, size="small")
    c.label((x, -0.42), "-", pos="below right", gap=1, size="small")
    c.label((x, 0), rf"{reading:+.2f}\ \mathrm{{V}}", pos=side, gap=12)


@figure("e1-10-two-voltmeters", size=(WIDE, 2.7), alt=ALT)
def two_voltmeters(c):
    # the solenoid and its growing field
    c.circle((0, 0), RS, color="ink", width=style.CURVE)
    for p in [(0, 0)] + [polar(0.6, a) for a in range(45, 360, 90)]:
        out_of_page(c, p, r=0.1)
    # the ring: two arcs and two resistors
    c.arc((0, 0), RR, 20, 160, color="ink", width=style.CURVE)
    c.arc((0, 0), RR, 200, 340, color="ink", width=style.CURVE)
    for s in (-1, 1):
        x, y = s * RR * math.cos(math.radians(20)), RR * math.sin(math.radians(20))
        resistor(c, x, -y, y)
    c.label((-RR * math.cos(math.radians(20)), 0), r"R_1 = 100\ \Omega", pos="left", gap=6)
    c.label((RR * math.cos(math.radians(20)), 0), r"R_2 = 900\ \Omega", pos="right", gap=6)
    # the current, clockwise
    for a in (125, -55):
        p = polar(RR + 0.25, a)
        u = np.array([math.sin(math.radians(a)), -math.cos(math.radians(a))])
        c.arrow(p - 0.35 * u, p + 0.35 * u, color="ink", width=style.VECTOR)
    c.label(polar(RR + 0.25, 125), r"I = 1.0\ \mathrm{mA}", pos="above left", gap=3)
    # the two points and the meters
    for y, name, pos in ((RR, "P", "above right"), (-RR, "Q", "below right")):
        c.point((0, y), name, pos=pos)
    meter(c, -XM, V_LEFT, "left")
    meter(c, XM, V_RIGHT, "right")
    c.label((1.75, 2.0), r"\mathrm{d}\Phi_B/\mathrm{d}t = 1.0\ \mathrm{V}", pos="right", gap=0)
