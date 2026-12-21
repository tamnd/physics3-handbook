"""E1, Chapter 4, fig:pot-build-sphere. Why a uniform ball costs 3/5 and a shell 1/2 of kQ^2/R.

Both are charged from 0 to Q. Plot the potential V at which the next bit dq goes in against the charge q already in
place, in units of kQ/R and Q. The work is the area under the curve. A shell of radius R at the charge q has
V = kq/R (eq:pot-shell-energy): a straight line, area 1/2. A ball built layer by layer (der:pot-ball-energy) has the
radius r = R (q/Q)^(1/3) when it holds q, and the next layer goes on at V = kq/r = (kQ/R)(q/Q)^(2/3), above the line
of the shell, because it goes onto a smaller sphere: area 3/5. The dashed square is QV = kQ^2/R. The assertions
integrate both curves and test the ball curve against kq/r.
"""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph
from phb.figlib.tikz import tint


def v_shell(x):
    return x


def v_ball(x):
    return x ** (2 / 3)


XS = np.linspace(0, 1, 200001)
MID = 0.5 * (XS[1:] + XS[:-1])
DX = XS[1] - XS[0]
assert abs(sum(v_shell(MID)) * DX - 0.5) < 1e-9 and abs(sum(v_ball(MID)) * DX - 0.6) < 1e-6
for x in (0.1, 0.5, 0.9):                       # kq/r with r = R x^(1/3), in units of kQ/R
    assert abs(x / x ** (1 / 3) - v_ball(x)) < 1e-12 and v_ball(x) > v_shell(x)

ALT = ("A graph of the potential at which each new bit of charge goes in, in units of k Q over R, against the charge "
       "q already in place, in units of Q, both from 0 to 1. For the shell it is a dashed straight line from 0 to 1; "
       "the triangle under it has the area one half. For the ball it is a curve that rises steeply at first and lies "
       "above the line, to the same end point; the area under it, tinted, is three fifths. A dashed square of area 1, "
       "Q times V, holds both.")


@figure("e1-04-build-sphere", size=(WIDE, 2.4), alt=ALT)
def build_sphere(c):
    f = ph.Frame(c, (0, 1), (0, 1), box=(0, 0, 2.6, 2.0))
    f.axes(r"q/Q", r"V/(kQ/R)", xticks=[0, 0.5, 1], yticks=[0, 0.5, 1], xticklabels=["0", "0.5", "1"],
           yticklabels=["0", "0.5", "1"])
    xs = np.linspace(0, 1, 201)
    c.region([f(0, 0)] + [f(x, v_ball(x)) for x in xs] + [f(1, 0)], color="accent", k=0.85)
    c.region([f(0, 0), f(1, 1), f(1, 0)], color="muted", k=0.6)
    c.path([f(0, 1), f(1, 1), f(1, 0)], color="muted", width=style.CONSTR, dash="dashed")
    f.curve(v_ball, 0, 1, color="accent", n=400)
    f.curve(v_shell, 0, 1, color="ink", dash="dashed", n=10)
    c.text(f(0.8, v_ball(0.8)), "ball", pos="above left", color="accent", size="footnotesize")
    c.text(f(0.55, v_shell(0.55)), "shell", pos="below right", size="footnotesize")
    c.label(f(0.7, 0.22), r"1/2", pos="center", gap=0)
    c.path([f(0.3, 0.37), f(0.16, 0.72)], color="accent", width=style.CONSTR)
    c.label(f(0.16, 0.72), r"+1/10", pos="above", color="accent", gap=1)
    c.label(f(0.04, 0.93), r"QV", pos="right", color="mutedtext")
