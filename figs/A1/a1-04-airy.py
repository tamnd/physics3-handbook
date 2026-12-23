"""A1, Chapter 4, fig:tel-airy. The Airy pattern of a round opening of diameter D: (a) the image of a star, (b) the
cross-section, with the pattern of a slit of width D from M2 (@eq:itf-gap-intensity) for comparison.

The intensity over its peak is [2 J1(x)/x]^2 with x = pi D sin(theta)/lambda (Airy 1835), computed in _a1_04 with J1
as an integral. The first dark ring is at the first zero of J1, x = 3.8317, which is theta = 1.22 lambda/D; the slit
has its first zero at theta = lambda/D (@eq:itf-gap-zero). The program checks both zeros, the height of the first
bright ring, 0.0175 of the peak, and the share of the light inside the first dark ring, 1 - J0(3.8317)^2 = 0.838.

In (a) the darkness of the ink grows as the intensity to the power 0.3, a stretched scale so that the faint rings
show; the image runs out to 3 lambda/D. The axis of (b) is theta D/lambda for small angles.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

import _a1_04 as k

U1 = k.X1 / math.pi                                    # the first dark ring in units of lambda/D
assert round(U1, 2) == 1.22
US = np.linspace(0.0, 6.0, 6001)
IS = k.airy(math.pi * US)
ring = IS[(US > 1.3) & (US < 2.2)].max()
assert round(ring, 4) == 0.0175
T = np.linspace(0.0, math.pi, 801)
J0 = np.trapezoid(np.cos(k.X1 * np.sin(T)), T) / math.pi
inside = 1 - J0 ** 2                                   # the light inside the radius x: 1 - J0^2 - J1^2 (Rayleigh)
assert round(inside, 3) == 0.838


def slit(u):
    return 1.0 if u == 0 else (math.sin(math.pi * u) / (math.pi * u)) ** 2


assert slit(1.0) < 1e-30

ALT = ("Two panels. a, the image of a star through a round opening: a dark central disc surrounded by faint dark "
       "rings, drawn on a white ground with the darkness of the ink standing for the light. An arrow marks "
       "the radius of the first dark ring, 1.22 lambda over D. b, a graph of the intensity over its peak against "
       "theta D over lambda from minus 3 to 3. The solid curve, the round opening, falls to zero at 1.22 and has "
       "low bumps beyond. The dashed curve, a slit of width D, falls to zero at 1 and has higher bumps.")


def image(c):
    n = 180
    rs = np.linspace(3.0, 0.0, n, endpoint=False)
    for r in rs:
        v = float(k.airy(math.pi * (r - 1.5 / n)))       # the value in the middle of the ring
        dark = v ** 0.3
        if dark > 0.02:
            c.circle((0, 0), r, color=None, fill=tint("ink", 1 - dark), n=72)
    c.circle((0, 0), 3.0, color="muted", width=style.CONSTR)
    c.path([(0, 0), (-U1, 0)], color="accent", width=0.6, arrow="->")
    c.label((-U1 / 2, -3.0), r"1.22\,\lambda/D", pos="below", gap=3)
    c.segment((-U1, -0.15), (-U1, -3.0), color="accent", width=style.CONSTR, dash="dashed")
    c.caption = "image"


def section(c):
    fr = ph.Frame(c, (-3, 3), (0, 1), box=(0, 0, 6, 3.2))
    fr.axes(r"\theta D/\lambda", r"I/I_0", xticks=range(-3, 4), yticks=(0, 0.5, 1), over=(0.3, 0.3))
    c.path(fr.fn(lambda u: slit(u), -3, 3, 600), color="ink", width=style.VECTOR, dash="dashed")
    c.path(fr.fn(lambda u: float(k.airy(math.pi * u)), -3, 3, 600), color="accent", width=style.CURVE)
    for s in (-1, 1):
        c.segment(fr(s * U1, 0), fr(s * U1, 0.3), color="accent", width=style.CONSTR, dash="dashed")
    c.label(fr(U1, 0.3), "1.22", pos="above", gap=1.5, tick=True)
    k.legend(c, fr(1.25, 0.92), (("round opening", "accent", "solid", style.CURVE),
                                 ("slit", "ink", "dashed", style.VECTOR)), 0.42, 0.45)
    c.caption = "cross-section"


@figure("a1-04-airy", size=(FULL, 2.3), panels=2, ratios=(1, 1.9), share=False, alt=ALT)
def airy(a, b):
    image(a)
    section(b)
