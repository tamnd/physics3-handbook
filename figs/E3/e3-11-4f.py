"""E3, Chapter 11, fig:fop-4f. The 4f system, a side view not to scale.

Drawn in its own units, with f_2 = 1.5 f_1 so that the image is larger than the mask: f_1 = 1.6 and f_2 = 2.4.
From the left a plane wave (three ink arrows) falls on the mask at x = 0 (an upright line of dashes). Lens 1 (lens
of _e3_03) stands f_1 behind the mask, the Fourier plane (a dashed upright line) f_1 behind lens 1, lens 2 f_2
behind the Fourier plane, and the screen (a thick grey upright line) f_2 behind lens 2. The four distances are
marked below, f_1, f_1, f_2, f_2.

The object is an upright ink arrow on the mask from the axis to the height x' = 0.5, and two rays leave its tip:
one parallel to the axis, which lens 1 turns through its back focus (the axis at the Fourier plane) and lens 2
turns parallel again; and one through the middle of lens 1, undeviated at the slope -x'/f_1, so that it crosses the
Fourier plane at -x', and which lens 2 bends (slope out = slope in - height/f_2). Both reach the screen at
-(f_2/f_1) x' = -0.75 (asserted, by tracing the rays through the thin lenses), the tip of the image, a downward ink
arrow 1.5 times as long as the object.
"""

import numpy as np

from _e3_02 import ray
from _e3_03 import axis, lens
from _e3_11 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

F1, F2 = 1.6, 2.4
XM, XL1, XF, XL2, XS = 0.0, F1, 2 * F1, 2 * F1 + F2, 2 * F1 + 2 * F2
H = 0.5                                   # x', the height of the object
LH1, LH2 = 0.8, 1.45


def trace(y0, s0):
    """A ray from the mask at the height y0 with the slope s0, through the two thin lenses: its points at the mask,
    lens 1, the Fourier plane, lens 2 and the screen."""
    y1 = y0 + s0 * (XL1 - XM)
    s1 = s0 - y1 / F1
    yf = y1 + s1 * (XF - XL1)
    y2 = y1 + s1 * (XL2 - XL1)
    s2 = s1 - y2 / F2
    ys = y2 + s2 * (XS - XL2)
    return [np.array(p) for p in ((XM, y0), (XL1, y1), (XF, yf), (XL2, y2), (XS, ys))]


RAY_A = trace(H, 0.0)                     # parallel to the axis
RAY_B = trace(H, -H / F1)                 # through the middle of lens 1
IMG = -(F2 / F1) * H
assert abs(RAY_A[2][1]) < 1e-12 and abs(RAY_B[1][1]) < 1e-12 and abs(RAY_B[2][1] + H) < 1e-12
assert abs(RAY_A[4][1] - IMG) < 1e-12 and abs(RAY_B[4][1] - IMG) < 1e-12 and abs(IMG + 0.75) < 1e-12
assert abs(RAY_A[3][1] - RAY_A[4][1]) < 1e-12                # parallel again behind lens 2
assert max(abs(p[1]) for p in RAY_A[:2] + RAY_B[:2]) <= LH1 and max(abs(RAY_A[3][1]), abs(RAY_B[3][1])) <= LH2

ALT = ("A side view, not to scale, of two lenses in a row. From the left a plane wave falls on a mask, an upright "
       "line of dashes, with a small upward arrow on it as the object. Lens 1 stands a distance f1 behind the mask, "
       "a dashed upright line marked Fourier plane stands f1 behind lens 1, lens 2 stands f2 behind that plane, and "
       "a screen stands f2 behind lens 2; f2 is drawn one and a half times f1. Two rays leave the tip of the "
       "object: one parallel to the axis, which crosses the axis at the Fourier plane and leaves lens 2 parallel "
       "to the axis below it, and one straight through the middle of lens 1, which lens 2 bends. Both meet on the "
       "screen at the tip of the image, a downward arrow longer than the object.")


@figure("e3-11-4f", size=(W(1.0), 2.2), alt=ALT)
def four_f(c):
    axis(c, -1.25, XS + 0.25)
    for y in (-0.55, 0.0, 0.55):
        c.arrow((-1.25, y), (-0.45, y), color="ink", width=style.VECTOR)
        c.segment((-0.45, y), (XM, y), color="ink", width=style.VECTOR)
    c.segment((XM, -1.0), (XM, 1.0), color="ink", width=1.4, dash="densely dashed")
    c.text((XM, 1.0), "mask", pos="above", gap=3)
    lens(c, XL1, LH1)
    c.text((XL1, LH1), "lens 1", pos="above", gap=3)
    c.segment((XF, -1.3), (XF, 1.3), color="ink", width=style.CTRL, dash="dashed")
    c.text((XF, 1.3), "Fourier plane", pos="above", gap=3)
    lens(c, XL2, LH2)
    c.text((XL2, LH2), "lens 2", pos="above", gap=3)
    c.segment((XS, -1.3), (XS, 1.3), color="muted!45", width=3.0)
    c.text((XS, 1.3), "screen", pos="above", gap=3)
    for pts in (RAY_A, RAY_B):
        for p, q in zip(pts[:-1], pts[1:]):
            ray(c, p, q, at=0.5)
    c.arrow((XM, 0.0), (XM, H), color="ink", width=style.VECTOR)
    c.arrow((XS, 0.0), (XS, IMG), color="ink", width=style.VECTOR)
    c.label((XM, H / 2), "x'", pos="left", gap=4)
    yd = -1.75
    for x0, x1, lab in ((XM, XL1, "f_1"), (XL1, XF, "f_1"), (XF, XL2, "f_2"), (XL2, XS, "f_2")):
        ph.dimension(c, (x1, yd), (x0, yd), lab, ext=False, color="ink")
    for x, y in ((XM, -1.0), (XL1, -LH1), (XF, -1.3), (XL2, -LH2), (XS, -1.3)):
        c.segment((x, y), (x, yd - 0.1), color="ink", width=style.CONSTR)
    c.text((-1.3, 1.55), "not to scale", pos="right", gap=0)
