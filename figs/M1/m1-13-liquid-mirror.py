"""M1, Chapter 13, fig:liquid-mirror. A dish of mercury 6 m across turns once in 8.5 s (Omega = 0.739 rad/s). Its
surface is the paraboloid z = Omega^2 rho^2 / 2g = rho^2 / (4 l) with the focal length l = g / (2 Omega^2) = 8.98 m.
(a) The dish cut through its axis, to scale: rays parallel to the axis come down, reflect at the surface (the
reflection is computed from the slope of the surface) and all pass through the focus F at the height l. The edge of
the dish is only 0.25 m above its centre. (b) The focal length against the time of one turn, l = g T^2 / (8 pi^2),
with the dish of the text at 8.5 s."""

import math

from phb.figlib import FULL, figure, style, tint

from _m1_13 import G, MIRROR_F, MIRROR_T, Frame

ALT = ("Left: a dish of mercury 6 metres across, cut through its axis and drawn to scale. Its surface is a "
       "shallow bowl. Vertical rays of light come down, reflect from the surface and all meet at the focus F, 8.98 "
       "metres above the centre. Right: the focal length against the time of one turn, a curve that grows as the "
       "square of the time, from 0 to about 18 metres at 12 seconds. A dot marks 8.5 seconds and 8.98 metres.")

W = 2 * math.pi / MIRROR_T
RD = 3.0          # m, the radius of the dish
assert abs(W - 0.739) < 0.0005 and abs(MIRROR_F - 8.98) < 0.005
SAG = RD ** 2 / (4 * MIRROR_F)
assert abs(SAG - W ** 2 * RD ** 2 / (2 * G)) < 1e-12 and abs(SAG - 0.25) < 0.005


def z(r):
    return W ** 2 * r ** 2 / (2 * G)


def reflect(x):
    """The point on the surface under a vertical ray at x, and the unit direction of the ray after reflection."""
    s = W ** 2 * x / G                      # the slope dz/drho
    n = (-s / math.hypot(1, s), 1 / math.hypot(1, s))
    d = (0.0, -1.0)
    k = 2 * (d[0] * n[0] + d[1] * n[1])
    return (x, z(x)), (d[0] - k * n[0], d[1] - k * n[1])


def focal(t):
    return G * t ** 2 / (8 * math.pi ** 2)


assert abs(focal(MIRROR_T) - MIRROR_F) < 1e-12


@figure("m1-13-liquid-mirror", size=(FULL, 2.9), panels=2, ratios=(1, 1.5), share=False, alt=ALT)
def mirror(a, b):
    top = MIRROR_F + 1.4
    n = 120
    surf = [(-RD + 2 * RD * i / n, z(-RD + 2 * RD * i / n)) for i in range(n + 1)]
    a.region([(-RD, -0.35)] + surf + [(RD, -0.35)], color="muted", k=0.7)
    a.curve(surf, color="ink")
    a.path([(-RD - 0.15, SAG + 0.2), (-RD - 0.15, -0.35), (RD + 0.15, -0.35), (RD + 0.15, SAG + 0.2)],
           color="ink", width=style.VECTOR)
    a.segment((0, -0.6), (0, top), color="muted", width=style.CONSTR, dash="dashed")
    focus = (0.0, MIRROR_F)
    for x in (-2.7, -1.8, -0.9, 0.9, 1.8, 2.7):
        p, d = reflect(x)
        t = (focus[0] - p[0]) / d[0]
        q = (p[0] + t * d[0], p[1] + t * d[1])
        assert abs(q[1] - MIRROR_F) < 1e-9          # each reflected ray passes through the focus
        a.arrow((x, top), (x, (top + p[1]) / 2), color="ink", width=style.CTRL)
        a.segment((x, (top + p[1]) / 2), p, color="ink", width=style.CTRL)
        a.segment(p, q, color="accent", width=style.CTRL)
    a.point(focus, color="accent", r=2.4)
    a.label(focus, "F", pos="left", gap=4)
    a.arrow((RD + 0.7, 0.0), (RD + 0.7, MIRROR_F), color="ink", width=style.CTRL, both=True)
    a.label((RD + 0.7, MIRROR_F / 2), "\\ell = 8.98\\,\\mathrm{m}", pos="right")
    a.arrow((-RD, -1.0), (RD, -1.0), color="ink", width=style.CTRL, both=True)
    a.label((0, -1.0), "6\\,\\mathrm{m}", pos="below")
    a.caption = "the dish, to scale"
    f = Frame(b, (0, 12), (0, 20), (0.0, 0.0, 4.0, 2.6))
    f.axes(xlabel="T\\,(\\mathrm{s})", ylabel="\\ell\\,(\\mathrm{m})", xticks=[0, 2, 4, 6, 8, 10, 12],
           yticks=[0, 5, 10, 15, 20])
    b.curve(f.fn(focal, 0, 12))
    b.label(f(9.2, focal(10.2)), "\\ell = g T^2/(8\\pi^2)", pos="left", gap=4)
    b.point(f(MIRROR_T, MIRROR_F), color="accent", r=2.4)
    b.label(f(MIRROR_T, MIRROR_F), "8.5\\,\\mathrm{s},\\ 8.98\\,\\mathrm{m}", pos="below right", gap=3)
    b.caption = "the focal length"
