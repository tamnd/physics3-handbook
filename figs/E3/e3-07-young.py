"""E3, Chapter 7, fig:ifr-young. Young's two slits.

(a) The layout, not to scale (d drawn far larger than L allows): the light passes a slit S and reaches two slits S_1
and S_2 a distance d apart; a screen stands a distance L beyond them, and a point P on it lies at y above the axis,
in the direction theta from the midpoint of the slits. The perpendicular from S_1 onto the line S_2 P cuts off the
extra path of the light from S_2, d sin(theta) (accent), in a small right triangle whose angle at S_1 is theta. The
arc of theta at the midpoint is drawn large, so that its label stands clear of the lines.

(b) The irradiance on the screen for d = 0.25 mm, L = 2.0 m and 632.8 nm: I = I_max cos^2(pi y / Delta y), with the
spacing Delta y = lambda L / d = 5.06 mm (YOUNG_DY = 5.0624 mm, asserted in _e3_07), from y = -12 to 12 mm; above it
the same as a strip of grey, white where the light is brightest. The slits are taken as narrow, so there is no
envelope.
"""

import math

import numpy as np

from _e3_07 import YOUNG_DY, W, grey, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

HD = 0.4                    # half the drawn distance between the slits
XS = -1.3                   # the first slit
LS = 3.2                    # the drawn distance to the screen
YP = 1.9                    # the drawn height of P
NSL = 240                   # the slices of the strip

ALT = ("Two panels. (a) A sketch, not to scale. Light from the left passes a slit S and spreads to a second screen "
       "with two slits, S 1 and S 2, a distance d apart. A screen a distance L away carries a point P at a height y "
       "above the axis. Lines run from each slit to P; the line from the midpoint of the slits to P makes the angle "
       "theta with the axis. A small right triangle at the slits cuts off the extra distance d sine theta from the "
       "path of the lower slit. (b) The irradiance on the screen against y, from minus 12 to 12 millimetres: a curve "
       "of equal bright peaks 5.06 millimetres apart, falling to zero between them, with a grey strip above it that "
       "shows the same bright and dark fringes.")


@figure("e3-07-young", size=(W(1.0), 2.2), panels=2, ratios=(1.35, 1.0), share=False, alt=ALT)
def young(a, b):
    # ------------------------------------------------------------------------------------- (a) the layout
    o = np.array([0.0, 0.0])
    s1, s2 = np.array([0.0, HD]), np.array([0.0, -HD])
    p = np.array([LS, YP])
    w = 0.07                                       # the half width of a slit
    for x, gaps, y0, y1 in ((XS, [0.0], -0.85, 0.85), (0.0, [HD, -HD], -1.1, 1.3)):
        cuts = sorted([y0] + [g + s for g in gaps for s in (-w, w)] + [y1])
        for k in range(0, len(cuts), 2):
            a.segment((x, cuts[k]), (x, cuts[k + 1]), color="ink", width=1.6)
    ray(a, (XS - 0.75, 0.0), (XS, 0.0), width=style.VECTOR, at=0.6)
    for r in (0.3, 0.55):
        a.arc((XS, 0.0), r, -40, 40, color="muted", width=style.CONSTR)
    a.label((XS, 0.0), "S", pos="above left", gap=4)
    # the screen, the axis and the lines to P
    a.segment((LS, -1.1), (LS, 2.45), color="ink", width=1.6)
    a.segment(o, (LS, 0.0), color="muted", width=style.CTRL, dash="dashed")
    a.segment(o, p, color="muted", width=style.CTRL, dash="dashed")
    a.segment(s1, p, color="ink", width=style.VECTOR)
    a.segment(s2, p, color="ink", width=style.VECTOR)
    a.point(p, r=1.8)
    a.label(p, "P", pos="above left", gap=3)
    # the small triangle: the foot F of the perpendicular from S_1 on S_2 P
    u = (p - s2) / np.linalg.norm(p - s2)
    f = s2 + ((s1 - s2) @ u) * u
    a.segment(s1, f, color="ink", width=style.CONSTR)
    a.right_angle(f, s1, p, s=4.5)
    a.segment(s2, f, color="accent", width=1.6)
    a.label(0.5 * (s2 + f), r"d\sin\theta", pos="below right", color="accent", gap=2)
    # theta at the midpoint, drawn large
    th = math.atan2(YP, LS)
    rt = 1.35
    a.angle(o, (1.0, 0.0), p, r=44)
    a.label(o + (rt + 0.55) * np.array([math.cos(0.4 * th), math.sin(0.4 * th)]), r"\theta", pos="center")
    a.point(s1, r=1.4)
    a.point(s2, r=1.4)
    a.label(s1, "S_1", pos="above left", gap=4)
    a.label(s2, "S_2", pos="below left", gap=4)
    ph.dimension(a, s2, s1, "d", offset=0.3)
    ph.dimension(a, (0.0, -1.1), (LS, -1.1), "L", offset=-0.22)
    ph.dimension(a, p, (LS, 0.0), "y", offset=0.35)
    a.caption = "the layout"
    # ------------------------------------------------------------------------------------- (b) the fringes
    f = ph.Frame(b, (-12, 12), (0, 1), box=(0, 0, 3.4, 1.4))
    f.axes("y", r"I/I_\mathrm{max}", r"\mathrm{mm}", "", xticks=[-10, -5, 0, 5, 10], yticks=[0, 0.5, 1])
    ys = np.linspace(-12, 12, 601)
    f.curve((ys, np.cos(math.pi * ys / YOUNG_DY) ** 2), color="accent", width=style.CURVE)
    top = 1.62
    for yv in (0.0, YOUNG_DY):
        b.segment(f(yv, 1.0), (f(yv, 1.0)[0], top), color="muted", width=style.CONSTR, dash="dotted")
    b.arrow((f(0, 1)[0], top), (f(YOUNG_DY, 1)[0], top), color="ink", width=style.CONSTR, both=True)
    b.label((f(YOUNG_DY, 1)[0], top), r"5.06\ \mathrm{mm}", pos="right", gap=3)
    y0s, y1s = 1.95, 2.45
    edges = np.linspace(-12, 12, NSL + 1)
    for e0, e1 in zip(edges[:-1], edges[1:]):
        v = math.cos(math.pi * 0.5 * (e0 + e1) / YOUNG_DY) ** 2
        x0, x1 = f(e0, 0)[0], f(min(12.0, e1 + 0.03), 0)[0]
        b.path([(x0, y0s), (x1, y0s), (x1, y1s), (x0, y1s)], color=None, fill=grey(v), closed=True)
    b.path([(f(-12, 0)[0], y0s), (f(12, 0)[0], y0s), (f(12, 0)[0], y1s), (f(-12, 0)[0], y1s)], color="ink",
           width=style.CONSTR, closed=True)
    b.caption = "the fringes"

