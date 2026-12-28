"""E3, Chapter 10, fig:dif-edge. A straight edge in red light, LAM = 650 nm, computed.

(a) The Cornu spiral, the points (C(w), S(w)) for w from -6 to 6 (fresnel of _e3_10), on equal scales, with the
    axes C and S through the point w = 0 at the origin. Its arms wind into the ends (1/2, 1/2) and (-1/2, -1/2)
    (dots), the limits of C and S (asserted in _e3_10). The accent arrow is the chord from the point w_0 = -1.22,
    (-0.702, -0.638), to the end (1/2, 1/2): the field at the first bright fringe, of length sqrt(2 x 1.37) = 1.66.
(b) The irradiance on a screen L = 2.0 m behind the edge, eq:dif-edge: I/I_A = (1/2){[1/2 - C(w0)]^2 +
    [1/2 - S(w0)]^2} with w0 = -X sqrt(2/(lambda L)), the unit sqrt(lambda L/2) = 0.806 mm (asserted), against the
    height X from -2 to 4 mm above the edge of the shadow (X > 0 is the lit side). The ray model is the dashed step,
    0 for X < 0 and 1 for X > 0. Marked: 1/4 at X = 0, and the first maximum, 1.37. Asserted, from a grid of
    w0 in steps of 1e-5: I(0) = 0.25; the first maximum 1.370 at w0 = -1.217 (X = 0.98 mm), the brief's -1.215
    within 0.003; the next minimum 0.778 at w0 = -1.873; the next maxima at X = 1.89 and 2.48 mm.
"""

import math

import numpy as np

from _e3_10 import LAM, W, edge_w, fresnel
from phb.figlib import figure, style
from phb.figlib import physics as ph

L_S = 2.0
UNIT = math.sqrt(LAM * L_S / 2) * 1e3                    # mm
assert round(UNIT, 3) == 0.806
W0 = -1.22
assert abs(edge_w(0.0) - 0.25) < 1e-12


def extremum(a, b, top=True):
    ws = np.arange(a, b, 1e-5)
    iv = edge_w(ws)
    k = np.argmax(iv) if top else np.argmin(iv)
    return float(ws[k]), float(iv[k])


WM1, IM1 = extremum(-1.5, -1.0)
assert abs(WM1 + 1.217) < 0.001 and abs(WM1 + 1.215) < 0.003 and round(IM1, 3) == 1.370
assert round(-WM1 * UNIT, 2) == 0.98
WN1, IN1 = extremum(-2.1, -1.6, top=False)
assert abs(WN1 + 1.875) < 0.005 and round(IN1, 3) == 0.778
WM2, _ = extremum(-2.6, -2.1)
WM3, _ = extremum(-3.3, -2.9)
assert round(-WM2 * UNIT, 2) == 1.89 and round(-WM3 * UNIT, 2) == 2.48
C0, S0 = (float(v) for v in fresnel(W0))
assert round(C0, 3) == -0.702 and round(S0, 3) == -0.638
assert abs(math.hypot(0.5 - C0, 0.5 - S0) - math.sqrt(2 * 1.37)) < 0.003

ALT = ("Two panels. (a) The Cornu spiral on axes C and S: a curve through the origin, its two arms winding into "
       "the points one half, one half at the upper right and minus one half, minus one half at the lower left, "
       "both marked with dots. A red arrow runs from a point w 0 on the lower arm, at the lower left, to the "
       "upper end. (b) The irradiance on a screen 2.0 metres behind the edge, relative to the open beam, against "
       "the height X above the edge of the shadow from minus 2 to 4 millimetres. A dashed step jumps from 0 to "
       "1 at X = 0. The solid curve rises smoothly from near 0 in the shadow, passes one quarter at the edge, "
       "overshoots to 1.37 near 1 millimetre, and then swings above and below 1 with closer, smaller fringes.")


# W(1.0) - 0.05: at W(1.0) the svg was 381.1 pt wide, at the limit 381.2 pt of rule F007
@figure("e3-10-edge", size=(W(1.0) - 0.05, 2.2), panels=2, ratios=(1.0, 1.45), share=False, alt=ALT)
def edge(a, b):
    # ------------------------------------------------------------------------------------- (a) the Cornu spiral
    g = ph.Frame(a, (-0.85, 0.85), (-0.85, 0.85))
    g.axes("C", "S", xticks=[-0.5, 0.5], yticks=[-0.5, 0.5], xticklabels=["", ""], yticklabels=["", ""],
           grid=False, over=0.12, xat=0.0, yat=0.0)
    # the numbers of the ticks on the empty side of each axis, off the arms of the spiral
    for p, pos in (((-0.5, 0.0), "above"), ((0.5, 0.0), "below"), ((0.0, 0.5), "left"), ((0.0, -0.5), "right")):
        a.label(g(*p), "%g" % (p[0] + p[1]), pos=pos, size="footnotesize", gap=2.6, tick=True)
    ws = np.linspace(-6.0, 6.0, 2401)
    cs, ss = fresnel(ws)
    for i0 in range(0, len(ws) - 1, 400):
        g.curve((cs[i0:i0 + 401], ss[i0:i0 + 401]), color="ink", width=style.VECTOR)
    for p in ((0.5, 0.5), (-0.5, -0.5)):
        a.point(p, r=1.7)
    a.arrow((C0, S0), (0.5, 0.5), color="accent", width=style.CURVE)
    a.point((C0, S0), "w_0", pos="left", color="accent")
    # ------------------------------------------------------------------------------------- (b) the irradiance
    f = ph.Frame(b, (-2.0, 4.0), (0.0, 1.5), box=(0.0, 0.0, 2.9, 1.55))
    f.axes("X", r"I/I_A", "mm", xticks=[-2, -1, 0, 1, 2, 3, 4], yticks=[0, 0.5, 1, 1.5], grid=False,
           over=(0.2, 0.15))
    f.curve(([-2.0, 0.0, 0.0, 4.0], [0.0, 0.0, 1.0, 1.0]), color="ink", width=style.VECTOR, dash="dashed")
    xs = np.linspace(-2.0, 4.0, 1201)
    f.curve((xs, edge_w(-xs / UNIT)), color="accent", width=style.CURVE)
    f.point(0.0, 0.25, "1/4", pos="left", color="accent")
    f.point(-WM1 * UNIT, IM1, "1.37", pos="above", color="accent")
    b.text(f(-1.0, 0.6), "shadow", pos="center")
