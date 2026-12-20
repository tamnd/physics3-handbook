"""M1, Chapter 11, fig:cavendish-swing. The angle of the rod of the torsion balance against the time, for the numbers of
ex:cavendish-twist: L = 1.86 m, r = 0.225 m, M = 158 kg, T = 420 s (7 min), so theta = G M T^2 / (2 pi^2 L r^2) =
1.00e-3 rad. Before t = 0 the rod rests at +theta. At t = 0 the large balls move to the other side, and the rest
position moves to -theta. The rod then swings about -theta with the amplitude 2 theta and the period T, between +theta
and -3 theta. The middle of the turning points is the new rest position; the change of the rest position is 2 theta.
The damping of the swings is left out."""

import math

from _m1_11 import G, Frame

from phb.figlib import FULL, figure, style

L, R, M, T = 1.86, 0.225, 158.0, 420.0
TH = G * M * T ** 2 / (2 * math.pi ** 2 * L * R ** 2)
S = TH * L / 2
assert f"{TH:.2e}" == "1.00e-03" and f"{1e3 * S:.2f}" == "0.93" and T / 60 == 7
A = 1e3 * TH                   # theta in mrad
TM = T / 60                    # the period in min


def theta(t):
    """The angle in mrad at the time t in min: at rest before t = 0, then a swing about -theta."""
    return A if t < 0 else -A + 2 * A * math.cos(2 * math.pi * t / TM)


ALT = ("A graph of the angle of the rod, in milliradians, against the time in minutes. Before time zero the rod rests "
       "at plus 1. At time zero the large balls move to the other side. The rod then swings between plus 1 and "
       "minus 3, about a new rest position at minus 1, with a period of 7 minutes. Dashed lines mark the two rest "
       "positions, 2 theta apart.")


@figure("m1-11-cavendish-swing", size=(FULL, 2.2), alt=ALT)
def swing(c):
    F = Frame(c, (-3, 32), (-3.5, 1.9), (0, 0, 4.3, 1.9))
    F.axes(xlabel=r"t/\mathrm{min}", ylabel=r"\theta/\mathrm{mrad}", xticks=[0, 7, 14, 21],
           yticks=[-3, -2, -1, 0, 1], over=0.2)
    for y in (A, -A):
        c.path([F(-3, y), F(21.2, y)], color="muted", width=style.VECTOR, dash="dashed")
    c.text(F(21.4, A), "first rest position", pos="right", size="small", color="mutedtext", gap=2)
    c.text(F(21.4, -A), "new rest position", pos="right", size="small", color="mutedtext", gap=2)
    c.helper(F(0, -3.5), F(0, 1.9))
    c.text(F(0.2, 1.9), "large balls moved", pos="below right", size="small", color="mutedtext")
    c.path(F.fn(theta, -3, 21, n=600), color="accent", width=style.CURVE)
    c.arrow(F(-0.8, -A), F(-0.8, A), color="ink", width=style.CTRL, both=True)
    c.label(F(-0.8, 0), r"2\theta", pos="left", size="small", gap=3)
    c.arrow(F(14, 1.4), F(21, 1.4), color="ink", width=style.CTRL, both=True)
    c.label(F(17.5, 1.4), r"T = 7\ \mathrm{min}", pos="above", size="small", gap=2)
    for t in (TM / 2, 1.5 * TM, 2.5 * TM):
        c.point(F(t, -3 * A), color="ink", r=1.8)
