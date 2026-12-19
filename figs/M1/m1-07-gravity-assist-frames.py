"""M1, Chapter 7, fig:gravity-assist-frames. The pass of ex:jupiter-assist: Jupiter moves at U = 13.06 km/s along +x
in the frame of the Sun; the probe comes in at u = 10.0 km/s relative to Jupiter at a right angle to U and leaves at
the same speed along U. (a) The frame of Jupiter: a hyperbola about Jupiter with e = sqrt 2, whose asymptotes are at
90 degrees (not to scale: the real pass is at about 7.3 radii of Jupiter). (b) The frame of the Sun: U + u has the
size sqrt(U^2 + u^2) = 16.45 km/s and U + u' the size U + u = 23.06 km/s. The arrows of (b) are to scale."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

U, u = 13.06, 10.0                              # km/s
VI = math.hypot(U, u)
VF = U + u
assert f"{VI:.2f}" == "16.45" and f"{VF:.2f}" == "23.06"

ECC = math.sqrt(2)                              # the deflection 2 arcsin(1/e) of a hyperbola is 90 degrees
assert abs(math.degrees(2 * math.asin(1 / ECC)) - 90) < 1e-9

ALT = ("Two panels. (a) In the frame of Jupiter, a probe comes up from below, passes close to Jupiter on a curved "
       "path and leaves to the right. Its velocity turns by 90 degrees, from u upward to u prime to the right, "
       "with the same length. (b) In the frame of the Sun, vector sums start at one point. The velocity U of "
       "Jupiter points to the right. Before the pass, U plus u points up and to the "
       "right and has 16.45 kilometres per second. After the pass, U plus u prime points to the right and has "
       "23.06 kilometres per second, so it is longer.")

K = 0.16                                        # the drawing units of (b) for 1 km/s


@figure("m1-07-gravity-assist-frames", size=(FULL, 2.6), panels=2, ratios=(1, 1.45), share=False, alt=ALT)
def assist(a, b):
    # (a) the frame of Jupiter. The periapsis is toward the upper left (135 degrees); the probe comes in along +y
    # from far below and leaves along +x.
    pts = ph.conic(1.0, ECC, angle=135.0, rmax=3.2)[::-1]
    din = pts[1] - pts[0]
    dout = pts[-1] - pts[-2]
    din, dout = din / np.hypot(*din), dout / np.hypot(*dout)
    assert din @ np.array([0.0, 1.0]) > 0.999 and dout @ np.array([1.0, 0.0]) > 0.999   # near the asymptotes
    din, dout = np.array([0.0, 1.0]), np.array([1.0, 0.0])                            # the arrows: along them
    a.circle((0, 0), 0.22, color="ink", width=style.VECTOR, fill="muted!35")
    a.text((0.0, -0.22), "Jupiter", pos="below", size="footnotesize")
    a.curve(pts, color="accent")
    s = 0.9
    p0, p1 = pts[0] + (-0.35, 0.3), pts[-1] + (-1.2, 0.35)       # the velocity arrows, beside the path
    a.arrow(p0, p0 + s * din, color="ink", width=style.VECTOR, label=r"\mathbf{u}", pos="left", at=0.5)
    a.arrow(p1, p1 + s * dout, color="ink", width=style.VECTOR, label=r"\mathbf{u}'", pos="above", at=0.5)
    a.caption = ""
    # (b) the frame of the Sun, to scale
    o = np.array([0.0, 0.0])
    tip = o + (K * U, 0.0)
    b.arc(tip, K * u, 0, 90, color="muted", width=style.CONSTR, dash="dashed")
    b.arrow(o, tip, color="ink", width=style.VECTOR, label=r"\mathbf{U}", pos="above", at=0.5)
    b.arrow(tip, tip + (0.0, K * u), color="ink", width=style.VECTOR, label=r"\mathbf{u}", pos="right", at=0.5)
    b.arrow(tip, tip + (K * u, 0.0), color="ink", width=style.VECTOR, label=r"\mathbf{u}'", pos="above", at=0.5)
    vi = tip + (0.0, K * u)
    b.arrow(o, vi, color="accent", width=style.CURVE)
    b.label(o + 0.5 * vi, rf"\mathbf{{U}} + \mathbf{{u}}", pos="above left", color="accent")
    b.label(o + 0.62 * vi, rf"{VI:.2f}\ \mathrm{{km/s}}", pos="below right", color="accent")
    dy = -0.3
    vf = o + (K * VF, 0.0)
    b.arrow(o + (0, dy), vf + (0, dy), color="accent", width=style.CURVE)
    b.segment(vf, vf + (0, dy - 0.05), color="muted", width=style.CONSTR, dash="dashed")
    b.segment(o, o + (0, dy - 0.05), color="muted", width=style.CONSTR, dash="dashed")
    b.label(vf + (0, dy), rf"\mathbf{{U}} + \mathbf{{u}}' = {VF:.2f}\ \mathrm{{km/s}}", pos="below left",
            color="accent")
    assert abs(np.hypot(*(vi - o)) / K - VI) < 1e-9 and abs((vf - o)[0] / K - VF) < 1e-9
    b.point(o, r=1.6)
    b.caption = ""
