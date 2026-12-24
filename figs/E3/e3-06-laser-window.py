"""E3, Chapter 6, fig:frs-laser-window. A gas laser with Brewster windows of fused silica, n = 1.4570 at 632.8 nm,
seen from the side and not to scale. Brewster's angle is arctan 1.4570 = 55.54 degrees, the angle inside 34.46
degrees, and R_s = cos^2(2 theta_B) = 0.1293 at each surface (asserted), drawn as "13%".

(a) The tube between two mirrors, with the beam along its axis. Each end of the tube is closed by a window whose normal
makes 55.5 degrees with the beam (the angle marked at the right window), so the windows lean at 34.5 degrees to the
axis.

(b) One window, enlarged. The beam (p light as double arrows in the page, s light as dots) meets the first face at
55.5 degrees, crosses the plate at 34.5 degrees from the normal (traced exactly) and leaves parallel to itself. The p
light passes both faces in full; at each face a beam of s light reflects, marked "13%". The second reflected beam is
traced back through the plate and out of the first face.
"""

import math

import numpy as np

from _e3_06 import W, ray, snell
from _e3_06b import N_SILICA, p_arrows, s_dots
from phb.figlib import figure, style

TB = math.degrees(math.atan(N_SILICA))
T2 = snell(TB, 1.0, N_SILICA)
RS = math.cos(math.radians(2 * TB)) ** 2
assert round(TB, 2) == 55.54 and round(T2, 2) == 34.46 and round(RS, 4) == 0.1293 and round(100 * RS) == 13
assert round((1 - RS) ** 4, 3) == 0.575


def _frame(theta):
    """The normal (toward the light, which comes from the left along +x), the direction along the face, upward,
    and the directions inside the plate and of the light reflected at the front face."""
    nrm = np.array([-math.cos(math.radians(theta)), math.sin(math.radians(theta))])
    u = np.array([math.sin(math.radians(theta)), math.cos(math.radians(theta))])
    d = np.array([1.0, 0.0])
    t2 = snell(theta, 1.0, N_SILICA)
    inside = math.cos(math.radians(t2)) * (-nrm) + math.sin(math.radians(t2)) * u
    ref = d - 2 * (d @ nrm) * nrm
    return nrm, u, inside, ref


NRM, U, INSIDE, REF = _frame(TB)
assert abs(NRM @ U) < 1e-12 and REF[1] > 0 and abs(math.degrees(math.acos(-(np.array([1.0, 0]) @ NRM))) - TB) < 1e-9

ALT = ("Two panels. (a) A laser seen from the side: a long tube between two mirrors, with the beam along its axis. "
       "Each end of the tube is closed by a window that leans steeply, so that the beam meets it at 55.5 degrees "
       "from its normal. (b) One window, enlarged. The beam comes in from the left with double arrows in the page "
       "for p light and dots for s light. It bends inside the plate and leaves parallel to itself with all of its "
       "double arrows and fewer dots. At each face a thin beam with dots only, s light, reflects up and to the right, "
       "each marked 13 percent.")


def _window(c, centre, length, th, fill="muted!30"):
    f0 = np.asarray(centre, float) + th / 2 * NRM
    b0 = f0 - th * NRM
    c.path([f0 - length / 2 * U, f0 + length / 2 * U, b0 + length / 2 * U, b0 - length / 2 * U], color="ink",
           width=style.CTRL, closed=True, fill=fill)


@figure("e3-06-laser-window", size=(W(1.0), 2.3), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def laser_window(a, b):
    # ------------------------------------------------------------------------------------- (a) the laser
    hw, xl, xr, xm = 0.45, -2.0, 2.0, 2.85
    ln = 2 * hw / U[1]                        # a window just spans the tube
    ends = [np.array([xl, 0.0]), np.array([xr, 0.0])]
    top = [e + hw / U[1] * U for e in ends]
    bot = [e - hw / U[1] * U for e in ends]
    a.path([top[0], top[1]], color="ink", width=style.CTRL)
    a.path([bot[0], bot[1]], color="ink", width=style.CTRL)
    a.region([bot[0], bot[1], top[1], top[0]], color="accent", k=8)
    for e in ends:
        _window(a, e, ln + 0.08, 0.07)
    for x in (-xm, xm):
        s = 1 if x > 0 else -1
        arc = [(x + s * 0.12 * (1 - (y / 0.7) ** 2), y) for y in np.linspace(-0.7, 0.7, 30)]
        a.path(arc + [(x + s * 0.12, 0.7), (x + s * 0.12, -0.7)], color="ink", width=style.CTRL, closed=True,
               fill="muted!60")
    a.segment((-xm, 0), (xm, 0), color="accent", width=style.CURVE)
    a.text((-xm + 0.06, -0.7), "mirror", pos="below", gap=3)
    a.text((xm + 0.06, -0.7), "mirror", pos="below", gap=3)
    a.text((0, hw + 0.0), "gas", pos="above", gap=3)
    a.text(top[0] + 0.04 * U, "window", pos="above", gap=3)
    n0 = ends[1] + 0.55 * NRM
    a.segment(ends[1] - 0.15 * NRM, n0, color="muted", width=style.CONSTR, dash="dashed")
    # the label in the wedge between the beam and the normal, but farther out than the arc, clear of the tube
    a.angle(ends[1], n0, ends[1] + (-0.6, 0), r=12)
    a.label(ends[1] + (-0.78, 0.2), f"{TB:.1f}^\\circ", pos="center")
    a.caption = "the laser"
    # ------------------------------------------------------------------------------------- (b) one window
    th, length = 0.42, 2.1
    _window(b, (0.0, 0.0), length, th)
    f0 = th / 2 * NRM                          # the beam meets the front face here
    h1 = f0
    h2 = h1 + INSIDE * th / (INSIDE @ -NRM)
    x_in, x_out = -1.45, 1.6
    pin = h1 + (x_in - h1[0], 0.0)
    ray(b, pin, h1, width=style.CURVE, at=0.55)
    p_arrows(b, pin, pin + 0.6 * (h1 - pin), k=2, size=0.13, ends=0.2)
    s_dots(b, pin, h1, k=2, ends=0.4)
    b.segment(h1, h2, color="accent", width=style.CURVE)
    pout = h2 + (x_out - h2[0], 0.0)
    ray(b, h2, pout, width=style.CURVE, at=0.7)
    p_arrows(b, h2, pout, k=2, size=0.13, ends=0.35)
    s_dots(b, h2, pout, k=1, ends=0.5)
    # the s light reflected at the front face, and at the back face back through the plate
    r1 = h1 + 1.15 * REF
    ray(b, h1, r1, width=style.CTRL, at=0.7)
    s_dots(b, h1, r1, k=2, r=1.1, ends=0.35)
    back = INSIDE - 2 * (INSIDE @ NRM) * NRM
    h3 = h2 + back * th / (back @ NRM)
    r2 = h3 + 1.15 * REF
    b.segment(h2, h3, color="accent", width=style.CTRL)
    ray(b, h3, r2, width=style.CTRL, at=0.7)
    s_dots(b, h3, r2, k=2, r=1.1, ends=0.35)
    b.label(r1, r"13\%", pos="above", gap=3)
    b.label(r2, r"13\%", pos="above", gap=3)
    n1 = h1 + 0.5 * NRM
    b.segment(h1, n1, color="muted", width=style.CONSTR, dash="dashed")
    b.angle(h1, n1, h1 + (-0.5, 0.0), f"{TB:.1f}^\\circ", r=16)
    b.text(pin, "p and s", pos="below right", gap=6)
    b.text(pout, "all of p, less s", pos="below left", gap=6)
    b.caption = "one window"
