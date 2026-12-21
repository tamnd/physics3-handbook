"""E1, Chapter 4, fig:pot-coax. The potential of a coaxial cable, and of a long wire with no tube (ex:pot-coax).

The cable of ex:gau-coax: a wire of radius a = 1.0 mm with lambda = 5.0 nC/m inside a tube of radius b = 3.5 mm with
-lambda. Between them V(r) - V(b) = 2k lambda ln(b/r) (eq:pot-line), with 2k lambda = 89.9 V, so the wire is
89.9 ln 3.5 = 113 V above the tube. The wire is a conductor, so V is 113 V all through it; outside the tube the net
charge per length is zero, E = 0 and V stays 0. (a) The end view with the equipotentials every 20 V, at the radii
r = b exp(-V/(2k lambda)): they crowd toward the wire. (b) V(r) with V = 0 on the tube. The dashed curve is the same
wire with no tube and the same zero at r = b: outside it keeps falling as -2k lambda ln(r/b), by 89.9 V for each
factor e of r, with no limit, so V = 0 cannot be put far away.
"""

import math

import numpy as np
from _e1_04 import K

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph
from phb.figlib.tikz import tint

LAM, A, B = 5.0e-9, 1.0, 3.5          # C/m, mm, mm
TWO_K_LAM = 2 * K * LAM               # V
V_WIRE = TWO_K_LAM * math.log(B / A)
assert round(TWO_K_LAM, 1) == 89.9 and round(V_WIRE) == 113
LEVELS = [20, 40, 60, 80, 100]
RADII = [B * math.exp(-v / TWO_K_LAM) for v in LEVELS]
assert all(A < r < B for r in RADII) and abs(RADII[2] - 1.80) < 0.01


def v_cable(r):
    return V_WIRE if r < A else (TWO_K_LAM * math.log(B / r) if r < B else 0.0)


def v_bare(r):
    return V_WIRE if r < A else TWO_K_LAM * math.log(B / r)


assert v_bare(20.0) < -150                 # no limit: 10 times b gives -2k lambda ln 10 = -207 V
assert abs(-(v_cable(2.0 + 1e-6) - v_cable(2.0 - 1e-6)) / 2e-6 * 1e3 - 2 * K * LAM / 2e-3) < 1e-2   # E = 2k lambda/r

ALT = ("Two panels. The first is the end view of a coaxial cable: a small central wire of radius 1 millimetre and a "
       "thin tube of radius 3.5 millimetres round it, with five dashed circles between them, the equipotentials "
       "every 20 volts, closer together near the wire, and radial field lines from the wire to the tube. The second "
       "is a graph of the potential against the distance r from the axis, from 0 to 20 millimetres. In the cable it "
       "is flat at 113 volts in the wire, falls along a logarithmic curve to 0 at the tube and stays at 0 outside. A "
       "dashed curve for a wire without the tube follows the same line up to the tube and then keeps falling, below "
       "minus 150 volts at 20 millimetres.")


@figure("e1-04-coax", size=(FULL, 2.5), panels=2, share=False, ratios=(1.0, 1.45), alt=ALT)
def coax(a, b):
    a.view(-4.4, 4.4, -4.4, 4.4)
    a.circle((0, 0), B, color="ink", width=style.CURVE * 2.2)
    a.circle((0, 0), A, color="accent", width=style.CTRL, fill=tint("accent", 0.8))
    for r in RADII:
        a.circle((0, 0), r, color="muted", width=style.CONSTR, dash="dashed")
    for k in range(8):
        t = math.radians(22.5 + 45 * k)
        u = np.array([math.cos(t), math.sin(t)])
        a.path([A * u, B * u], color="ink", width=style.CONSTR)
        a.path([2.55 * u, 2.75 * u], color="ink", width=style.CONSTR, arrow="->")
    a.path([(0, 0), (A, 0)], color="ink", width=style.CONSTR, arrow="->")
    a.label((A / 2, 0), "a", pos="above", gap=1, size="footnotesize")
    a.path([(0, 0), (0, -B)], color="ink", width=style.CONSTR, arrow="->")
    a.label((0, -2.3), "b", pos="right", gap=2, size="footnotesize", halo=True)
    a.label((0, B), r"V = 0", pos="above", gap=3, size="footnotesize")
    a.caption = r"the end view, $V$ every $20\ \mathrm{V}$"

    f = ph.Frame(b, (0, 20), (-160, 130), box=(0, 0, 3.4, 2.3))
    f.axes("r", "V", "mm", "V", xticks=[0, 5, 10, 15, 20], yticks=[-150, -100, -50, 0, 50, 100])
    b.path([f(0, 0), f(20, 0)], color="ink", width=style.CONSTR)
    for x in (A, B):
        b.path([f(x, -160), f(x, 125)], color="muted", width=style.CONSTR, dash="dotted")
    f.curve(v_bare, B, 20, color="ink", dash="dashed", n=300)
    f.curve(v_cable, 0, A, color="accent", n=20)
    f.curve(v_cable, A, B, color="accent", n=200)
    f.curve(v_cable, B, 20, color="accent", n=20)
    f.point(A, V_WIRE, color="accent")
    b.label(f(A, V_WIRE), r"113\ \mathrm{V}", pos="right", color="accent", size="footnotesize", halo=True)
    b.label(f(A, -130), "a", pos="right", size="footnotesize")
    b.label(f(B, -130), "b", pos="right", size="footnotesize")
    b.text(f(12, 0), "cable", pos="above", color="accent", size="footnotesize")
    b.text(f(8, v_bare(8)), "no tube", pos="above right", size="footnotesize", halo=True)
    b.caption = "the potential"
