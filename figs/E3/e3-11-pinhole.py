"""E3, Chapter 11, fig:fop-pinhole. A pinhole that cleans a beam, for the numbers of ex:fop-pinhole.

A red beam of 650 nm with the radius w = 0.50 mm (field exp(-x^2/w^2)) carries a ripple of the period p = 0.10 mm
from dust, with the field amplitude 0.05 of the beam: E = exp(-x^2/w^2) (1 + 0.05 cos(2 pi x/p)). A lens of
f_1 = 50 mm focuses it onto a pinhole 60 um across, and a lens of f_2 = 200 mm makes it parallel again.

(a) The set-up, not to scale, in its own units: the beam (two rays at +-0.25) from the left, lens 1 (lens of
_e3_03) marked "50 mm", the pinhole (an upright plate with a small gap) a drawn focal length 0.7 behind it, marked
"pinhole" and "60 um", and lens 2 marked "200 mm" four drawn focal lengths behind the pinhole, so that the beam
leaves it parallel and four times as wide (the rays at +-1.0).

(b) The irradiance across the focal plane against X from -400 to 400 um, on a logarithmic scale from 1e-6 to 1
(the curve is drawn where it lies above 1e-6). The beam makes the Gaussian spot exp(-2 X^2/X_w^2) with
X_w = lambda f_1/(pi w) = 20.69 um (asserted); each half of the ripple, 0.025 of the field, makes a spot of the same
width at X = +-lambda f_1/p = +-325 um (asserted) with the peak 0.025^2 = 6.25e-4 (asserted), from the exact sum of
the three fields. The edges of the pinhole, +-30 um, are dashed; the pinhole passes 1 - exp(-2 r^2/X_w^2) = 0.985 of
the power of the spot (asserted, with r = 30 um). The side spot on the right is marked 325 um.

(c) The beam across its width, each curve in units of its own peak: before, |E|^2 against x from -1.5 to 1.5 mm,
the Gaussian of radius 0.50 mm with the ripple (+-10 per cent); after, exp(-2 x^2/w_2^2) against x from -6 to 6 mm,
with w_2 = w f_2/f_1 = 2.0 mm (asserted), the image of the smooth beam (eq:fop-4f-image): the ripple is gone and the
beam is four times as wide. The cut of the pinhole on the outer 1.5 per cent of the spot is not drawn.
"""

import math

import numpy as np

from _e3_02 import ray
from _e3_03 import axis, lens
from _e3_11 import LAM_MM, W
from phb.figlib import figure, style
from phb.figlib import physics as ph

WB, P, EPS = 0.50, 0.10, 0.05                  # mm, mm, field amplitude of the ripple
F1, F2, R = 50.0, 200.0, 0.030
XW = LAM_MM * F1 / (math.pi * WB)
XR = LAM_MM * F1 / P
W2 = WB * F2 / F1
assert round(XW * 1e3, 2) == 20.69 and round(XR * 1e3) == 325 and abs(W2 - 2.0) < 1e-12
assert round(1 - math.exp(-2 * R * R / XW ** 2), 3) == 0.985
assert round(R / (LAM_MM * F1), 2) == 0.92 and round(XR / R, 1) == 10.8
SIDE = (EPS / 2) ** 2
assert abs(SIDE - 6.25e-4) < 1e-15


def focal(x):
    """The irradiance across the focal plane at x (mm): the sum of the three Gaussian fields, the middle one 1."""
    e = np.exp(-(x / XW) ** 2) + EPS / 2 * (np.exp(-((x - XR) / XW) ** 2) + np.exp(-((x + XR) / XW) ** 2))
    return e * e


_x = np.linspace(-0.4, 0.4, 3201)
_i = focal(_x)
assert abs(_i.max() - 1) < 1e-12 and abs(focal(np.array([XR]))[0] - SIDE) < 1e-9
XS = _x * 1e3                                  # um

# (a), in drawing units
FA1, FA2, HB = 0.7, 2.8, 0.25
XL1, XP, XL2 = 0.0, 0.7, 3.5
assert abs(FA2 / FA1 - F2 / F1) < 1e-12 and abs(HB * FA2 / FA1 - 1.0) < 1e-12

ALT = ("Three panels. (a) A sketch, not to scale: a narrow beam comes from the left into a lens marked 50 mm, "
       "which brings it to a point in the small hole of a plate marked pinhole, 60 micrometres; behind it the beam "
       "spreads to a lens marked 200 mm and leaves it parallel and four times as wide. (b) A graph of the "
       "irradiance across the focal plane on a logarithmic scale, from 10 to the minus 6 to 1, against X from "
       "minus 400 to 400 micrometres: a tall narrow peak in the middle, between two dashed lines at plus and minus "
       "30 micrometres, the edges of the pinhole, and two small peaks near 6 times 10 to the minus 4, 325 "
       "micrometres out on each side, where the light of the ripple lands. (c) Two small graphs, each in units of "
       "its own peak: before, the beam across 3 mm, a bell curve with a fine ripple on it; after, across 12 mm, a "
       "smooth bell curve four times as wide.")


@figure("e3-11-pinhole", size=(W(1.0), 2.2), panels=3, ratios=(1.3, 1.0, 1.0), share=False, alt=ALT)
def pinhole(a, b, c):
    # (a) the set-up
    axis(a, -0.9, XL2 + 0.8)
    for s in (-1, 1):
        ray(a, (-0.9, s * HB), (XL1, s * HB), at=0.55)
        ray(a, (XL1, s * HB), (XP, 0.0), at=0.6, arrow=False)
        ray(a, (XP, 0.0), (XL2, s * 1.0), at=0.55)
        ray(a, (XL2, s * 1.0), (XL2 + 0.8, s * 1.0), at=0.6)
    lens(a, XL1, 0.45)
    lens(a, XL2, 1.2)
    for s in (-1, 1):
        a.segment((XP, s * 0.04), (XP, s * 0.5), color="ink", width=2.4)
    a.label((XL1, 0.45), r"50\ \mathrm{mm}", pos="above", gap=3)
    a.label((XL2, 1.2), r"200\ \mathrm{mm}", pos="above", gap=3)
    a.text((XP, -0.5), "pinhole", pos="below", gap=3)
    a.label((XP, -0.82), r"60\ \text{µm}", pos="below", gap=3)
    a.text((XL2 + 0.8, -1.25), "not to scale", pos="below left", gap=2)
    a.caption = "the set-up"
    # (b) the focal plane, log scale
    f = ph.Frame(b, (-400.0, 400.0), (-6.0, 0.0), box=(0.0, 0.0, 3.0, 2.4))
    for x in (-30.0, 30.0):
        b.path([f(x, -6.0), f(x, 0.0)], color="ink", width=style.CTRL, dash="dashed")
    lg = np.log10(np.maximum(_i, 1e-12))
    on = lg >= -6.0
    i = 0
    while i < len(on):
        if on[i]:
            j = i
            while j + 1 < len(on) and on[j + 1]:
                j += 1
            f.curve((XS[i:j + 1], lg[i:j + 1]), color="accent", width=style.CURVE)
            i = j + 1
        else:
            i += 1
    f.axes(r"X\;(\text{µm})", r"I/I_0", xticks=[-400, -200, 0, 200, 400], yticks=[-6, -4, -2, 0],
           xticklabels=["-400", "", "0", "", "400"], yticklabels=[r"10^{-6}", r"10^{-4}", r"10^{-2}", "1"],
           grid=False, over=0.15)
    b.label(f(XR * 1e3, math.log10(SIDE)), r"325\ \text{µm}", pos="above", gap=4)
    b.caption = "the focal plane"
    # (c) before and after
    xb = np.linspace(-1.5, 1.5, 3001)
    ib = np.exp(-2 * xb ** 2 / WB ** 2) * (1 + EPS * np.cos(2 * np.pi * xb / P)) ** 2
    ib = ib / ib.max()
    xa = np.linspace(-6.0, 6.0, 601)
    ia = np.exp(-2 * xa ** 2 / W2 ** 2)
    fa = ph.Frame(c, (-6.0, 6.0), (0.0, 1.0), box=(0.0, 0.0, 3.0, 0.8))
    fb = ph.Frame(c, (-1.5, 1.5), (0.0, 1.0), box=(0.0, 1.8, 3.0, 2.6))
    fb.curve((xb, ib), color="accent", width=style.CTRL)
    fa.curve((xa, ia), color="accent", width=style.CURVE)
    fb.axes("x", r"I/I_0", "mm", xticks=[-1.5, 0, 1.5], yticks=[0, 1], grid=False, over=0.12)
    fa.axes("x", r"I/I_0", "mm", xticks=[-6, 0, 6], yticks=[0, 1], grid=False, over=0.12)
    c.text(fb(1.5, 1.0), "before", pos="left", gap=2)
    c.text(fa(6.0, 1.0), "after", pos="left", gap=2)
    c.caption = "before and after"
