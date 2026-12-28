"""E3, Chapter 11, fig:fop-convolution. Two slits as the convolution of one slit with two spikes, computed.

The slits are A = 0.05 mm wide, with their centres D = 0.25 mm apart.

(a) Three small plots against x' (mm) from -0.3 to 0.3: one slit, the box t_1 = 1 for |x'| < A/2; the two spikes
    h at x' = -D/2 and D/2 = -0.125 and 0.125 mm, drawn as ink arrows of height 1; and their convolution t, the two
    slits, boxes of width A at -0.125 and 0.125 mm. A star and an equals sign stand between the plots.
(b) The transforms against f_x (mm^-1) from -45 to 45, each in units of its value at f_x = 0:
    T_1 = sinc(pi A f_x) (signed, with its negative lobes), dashed ink; H = 2 cos(pi D f_x), divided by 2, a thin grey
    line; and their product, the accent line. A key above the frame names the three.
(c) The irradiance |T_1 H|^2 in units of its value at the centre, sinc^2(pi A f_x) cos^2(pi D f_x), with the
    envelope sinc^2(pi A f_x) of one slit dashed. The orders lie at f_x = m / D, multiples of 1/D = 4 mm^-1; the
    envelope is zero at the multiples of 1/A = 20 mm^-1 (both asserted), so the orders m = 5 and -5 fall on its first
    zeros at 20 and -20 mm^-1, marked by dotted lines.
"""

import math

import numpy as np

from _e3_11b import W, sinc
from phb.figlib import figure, style
from phb.figlib import physics as ph

A, D = 0.05, 0.25                 # mm
assert round(1 / A, 6) == 20 and round(1 / D, 6) == 4
assert round(5 / D, 6) == round(1 / A, 6)
XR = 0.3                          # mm, the range of x' in (a)
FR = 45.0                         # mm^-1, the range of f_x in (b) and (c)
BW, BH, GAP = 1.5, 0.55, 1.1      # the small frames of (a) and the gaps between them
BOX = (0.0, 0.0, 7.0, 0.7)        # the frames of (b) and (c)
FT = [-40, -20, 0, 20, 40]

ALT = ("Three panels, one above the other, for slits 0.05 millimetres wide with their centres 0.25 millimetres "
       "apart. (a) Three small plots against x prime in millimetres: one narrow slit at the centre, a star, two "
       "upward arrows (spikes) at minus 0.125 and 0.125 millimetres, an equals sign, and two narrow slits at those "
       "two places. (b) Three curves against the spatial frequency f x, from minus 45 to 45 per millimetre: the "
       "pattern of one slit, a wide hump with small negative side lobes and zeros at multiples of 20; the cosine of "
       "the two spikes, a fast swing between 1 and minus 1 with a period of 4 per millimetre; and their product, the "
       "cosine held inside the hump. (c) The irradiance, the square of the product, in units of its value at the "
       "centre: narrow fringes 4 per millimetre apart under the dashed envelope of one slit. The fringes at plus "
       "and minus 20 per millimetre, the orders 5 and minus 5, fall on the zeros of the envelope and are missing.")


def small(c, k, name, ticks1):
    """The k-th small frame of (a), with its axes."""
    x0 = k * (BW + GAP)
    f = ph.Frame(c, (-XR, XR), (0, 1.25), box=(x0, 0.0, x0 + BW, BH))
    f.axes(r"x'" if k == 2 else "", name, "mm" if k == 2 else "", xticks=[-0.2, 0, 0.2],
           yticks=[1] if ticks1 else [], grid=False, over=(0.15, 0.1))
    return f


def slit_box(c, f, x):
    pts = [f(x - A / 2, 0), f(x - A / 2, 1), f(x + A / 2, 1), f(x + A / 2, 0)]
    c.path(pts, color="accent", width=style.CURVE, closed=True, fill="accent!25")


@figure("e3-11-convolution", size=(W(1.0), 3.55), panels=3, cols=1, share=False, alt=ALT)
def convolution(a, b, c):
    # ------------------------------------------------------------------------------------- (a) slit * spikes
    f1 = small(a, 0, "t_1", True)
    slit_box(a, f1, 0.0)
    f2 = small(a, 1, "h", False)
    for x in (-D / 2, D / 2):
        a.arrow(f2(x, 0), f2(x, 1.0), color="ink", width=style.CURVE)
    f3 = small(a, 2, "t", True)
    for x in (-D / 2, D / 2):
        slit_box(a, f3, x)
    ym = BH * 0.5
    a.label((BW + 0.15 + (GAP - 0.15) * 0.4, ym), r"\ast", pos="center")
    a.label((2 * BW + GAP + 0.15 + (GAP - 0.15) * 0.4, ym), "=", pos="center")
    a.caption = "one slit, two spikes, two slits"
    # ------------------------------------------------------------------------------------- (b) the transforms
    fs = np.linspace(-FR, FR, 3601)
    t1 = sinc(math.pi * A * fs)
    hh = np.cos(math.pi * D * fs)
    g = ph.Frame(b, (-FR, FR), (-1.0, 1.0), box=BOX)
    g.axes("f_x", "", "mm^{-1}", xticks=FT, yticks=[-1, 0, 1], grid=False, over=(0.2, 0.1))
    b.path([g(-FR, 0), g(FR, 0)], color="light", width=style.GRID)
    g.curve((fs, hh), color="muted", width=style.CONSTR)
    g.curve((fs, t1 * hh), color="accent", width=style.CURVE)
    g.curve((fs, t1), color="ink", width=style.CURVE, dash="dashed")
    x0 = 3.6
    for k, (col, dash, wd, name) in enumerate((("ink", "dashed", style.CURVE, "T_1"),
                                               ("muted", "solid", style.CONSTR, "H"),
                                               ("accent", "solid", style.CURVE, "T_1H"))):
        xa = x0 + k * 1.15
        b.path([(xa, BOX[3] + 0.12), (xa + 0.35, BOX[3] + 0.12)], color=col, width=wd, dash=dash)
        b.label((xa + 0.35, BOX[3] + 0.12), name, pos="right", gap=2)
    b.caption = "the transforms"
    # ------------------------------------------------------------------------------------- (c) the irradiance
    env = sinc(math.pi * A * fs) ** 2
    h = ph.Frame(c, (-FR, FR), (0, 1.0), box=BOX)
    h.axes("f_x", r"I/I_0", "mm^{-1}", xticks=FT, yticks=[0, 1], grid=False, over=(0.2, 0.1))
    h.curve((fs, env * hh ** 2), color="accent", width=style.CURVE)
    h.curve((fs, env), color="ink", width=style.CURVE, dash="dashed")
    for m in (-5, 5):
        x = m / D
        c.segment(h(x, 0), h(x, 0.32), color="ink", width=style.CONSTR, dash="dotted")
        c.label(h(x, 0.32), f"m = {m}", pos="above", gap=1.5)
    c.caption = "the irradiance"
