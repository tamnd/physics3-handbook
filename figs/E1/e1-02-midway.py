"""E1, Chapter 2, fig:efl-midway (Example ex:efl-midway). Charges +5.0 nC at x = -5 cm and -5.0 nC at x = +5 cm.
Top: at the midpoint both fields point to the right, toward -q, each 1.80e4 N/C, and they add to 3.60e4 N/C.
Bottom: E_x on the axis in units of 10^4 N/C. Between the charges E_x > 0 and the midpoint is its least value;
outside E_x < 0."""

import numpy as np

from _e1_02 import K, Frame, charge

from phb.figlib import WIDE, figure

ALT = ("Top: a positive charge on the left and a negative charge on the right, 10 cm apart, with two equal arrows at "
       "the midpoint, both pointing right, toward the negative charge. Bottom: a graph of the field component along "
       "the axis against position. It is positive between the charges, with its least value, 3.6 times ten to the "
       "fourth newtons per coulomb, at the midpoint, and negative outside them.")

Q = 5.0e-9


def ex(x):
    """E_x on the axis in 10^4 N/C, x in cm."""
    x = np.asarray(x, float)
    r1, r2 = (x + 5) / 100, (x - 5) / 100
    return K * Q * (np.sign(r1) / r1**2 - np.sign(r2) / r2**2) / 1e4


assert abs(ex(0.0) - 3.595) < 0.001


@figure("e1-02-midway", size=(WIDE, 3.2), alt=ALT)
def midway(c):
    c.view(-17.5, 21.5, -12.5, 17.5)
    y0 = 13.0
    c.segment((-15, y0), (15, y0), color="muted", width=0.4)
    charge(c, (-5, y0), 1, r=0.9)
    charge(c, (5, y0), -1, r=0.9)
    c.label((-5, y0), r"+5.0\ \mathrm{nC}", pos="above", gap=12, halo=True)
    c.label((5, y0), r"-5.0\ \mathrm{nC}", pos="above", gap=12, halo=True)
    c.arrow((0, y0 + 0.9), (3.6, y0 + 0.9), label=r"\mathbf{E}_+", pos="above", at=0.35)
    c.arrow((0, y0 - 0.9), (3.6, y0 - 0.9), label=r"\mathbf{E}_-", pos="below", at=0.35)
    c.point((0, y0), color="ink")
    f = Frame(c, (-15, 15), (-10, 10), (-15, -11, 15, 9))
    f.axes(xlabel=r"x\ (\mathrm{cm})", ylabel=r"E_x\ (10^4\ \mathrm{N/C})", xticks=[-15, -10, -5, 0, 5, 10, 15],
           yticks=[-10, -5, 0, 5, 10])
    for lo, hi in ((-15, -5.6), (-4.6, 4.6), (5.6, 15)):
        xs = np.linspace(lo, hi, 300)
        ys = ex(xs)
        keep = np.abs(ys) <= 10
        f.curve(xs[keep], ys[keep], color="accent")
    for x in (-5, 5):
        f.vline(x, color="muted", width=0.4, dash="dashed")
    f.mark(0, ex(0.0), color="accent")
    c.label(f(0, ex(0.0)), r"3.6", pos="below", gap=3)
    c.segment(f(0, 10), (0, y0 - 1.6), color="muted", width=0.4, dash="dotted")
