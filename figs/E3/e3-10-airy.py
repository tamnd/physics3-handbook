"""E3, Chapter 10, fig:dif-airy. The Airy pattern of a round hole.

The model is eq:dif-airy, I / I0 = [2 J1(u) / u]^2 with u = pi rho and rho = D sin(theta) / lambda; J1 is the
integral of _e3_10b (checked there against the series of calc10.py).

(a) The pattern face on, rho from -4 to 4 both ways, shaded on a logarithmic scale from 1e-4 (black) to 1 (white)
in 16 equal steps of log I (logshade of _e3_10b), painted as discs from the outside in (steps of 0.004 in rho near
the zeros and 0.02 elsewhere, rings of one shade merged) and cut to the square. A scale of rho = D sin(theta) /
lambda runs below it.

(b) A section through the centre against rho from 0 to 4, on a logarithmic vertical scale from 1e-4 to 1: the Airy
curve (solid) and the pattern sinc^2(pi rho) of a slit of width D (dashed), both cut off at 1e-4 near their zeros.
The zeros of the hole lie at rho = 3.8317 / pi = 1.2197, 7.0156 / pi = 2.2331 and 10.1735 / pi = 3.2383 (asserted
in _e3_10b; marked by dotted lines with their values above), those of the slit at 1, 2 and 3 (the ticks). The first
two rings reach 0.01750 and 0.00416 at rho = 1.635 and 2.679 (asserted), marked with dots and their values (rounded,
as in the caption, to 0.0175 and 0.0042).
"""

import math

import numpy as np

from _e3_10b import J1_ZEROS, RING_TOP, RING_U, W, airy, logshade, radial, sinc2
from phb.figlib import figure, style
from phb.figlib import physics as ph

ZH = [z / math.pi for z in J1_ZEROS]
RHO_RING = [u / math.pi for u in RING_U]
assert [round(r, 3) for r in RHO_RING] == [1.635, 2.679]
assert [f"{v:.4f}" for v in RING_TOP] == ["0.0175", "0.0042"]
K = 0.36                    # drawing units per unit of rho in (a)
LO = -4.0                   # log10 of the floor
XS = np.linspace(0.0, 4.0, 2001)
LA = np.log10(np.maximum(airy(math.pi * XS), 1e-4))
LS = np.log10(np.maximum(sinc2(math.pi * XS), 1e-4))

ALT = ("Two panels. (a) The Airy pattern face on, shaded on a logarithmic scale, from minus 4 to 4 in units of "
       "lambda over D both ways: a bright central disc with faint rings around it, about five rings in view. "
       "(b) A section through the centre against D sin theta over lambda from 0 to 4, on a logarithmic scale from "
       "10 to the minus 4 to 1. The solid curve of the round hole falls to zeros at 1.22, 2.23 and 3.24; between "
       "them the rings reach 0.0175 and 0.0042. The dashed curve of a slit of width D has its zeros at 1, 2 and 3 "
       "and higher side bands.")


def face(c):
    def prof(r):
        return logshade(float(airy(math.pi * r)))

    def step(r):
        return 0.004 if min(abs(r - z) for z in ZH + [4.2412, 5.2428]) < 0.06 else 0.02
    n = radial(c, prof, 4.0, K, 4.0 * math.sqrt(2) + 0.01, step)
    h = 4.0 * K
    c.path([(-h, -h), (h, -h), (h, h), (-h, h)], color="ink", width=style.CONSTR, closed=True)
    y = -h - 0.25
    c.segment((-h, y), (h, y), color="ink", width=style.AXIS)
    for t in (-4, -2, 0, 2, 4):
        c.tick((t * K, y), (0, 1))
        c.label((t * K, y), f"{t}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((0.0, y), r"D\sin\theta/\lambda", pos="below", gap=13)
    return n


@figure("e3-10-airy", size=(W(1.0), 2.5), panels=2, ratios=(1.0, 1.35), share=False, alt=ALT)
def airy_fig(a, b):
    face(a)
    a.caption = "face on"
    f = ph.Frame(b, (0.0, 4.0), (LO, 0.0), box=(0, 0, 3.4, 2.4))
    f.axes(r"D\sin\theta/\lambda", r"I/I_0", xticks=[0, 1, 2, 3, 4], yticks=[0, -1, -2, -3, -4],
           yticklabels=["1", r"10^{-1}", r"10^{-2}", r"10^{-3}", r"10^{-4}"], grid=False, over=0.12)
    for z in ZH:
        b.segment(f(z, LO), f(z, 0.0), color="ink", width=style.CONSTR, dash="dotted")
        b.label(f(z, 0.0), f"{z:.2f}", pos="above", size="footnotesize", gap=2)
    f.curve((XS, LS), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((XS, LA), color="accent", width=style.CURVE)
    for r, v, yl in zip(RHO_RING, RING_TOP, (-0.75, -1.3), strict=True):
        p = f(r, math.log10(v))
        f.point(r, math.log10(v), color="accent", r=1.6)
        b.segment(p + (0, 0.05), f(r, yl), color="ink", width=style.CONSTR)
        b.label(f(r, yl), f"{v:.4f}", pos="above", gap=1)
    # a key for the two curves, between the ticks of 10^-3 and 10^-4 and clear of the axis
    for y, dash, col, w, name in ((-3.28, "solid", "accent", style.CURVE, "hole"),
                                  (-3.68, "dashed", "ink", style.VECTOR, "slit")):
        b.segment(f(0.16, y), f(0.38, y), color=col, width=w, dash=dash)
        b.text(f(0.41, y), name, pos="right", gap=1)
    b.caption = "a section, log scale"
