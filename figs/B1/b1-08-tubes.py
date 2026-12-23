"""B1, Chapter 8, fig:srf-tubes, Section 3 (Jurin's law). Left: three clean glass tubes of inner radii 0.25 mm,
0.5 mm and 1 mm stand in a dish of water at 20 °C, with the heights of eq:srf-jurin, h = 2 l_c^2 / r (theta_c = 0):
5.94 cm, 2.97 cm and 1.48 cm, in cm; the widths of the tubes are drawn five times too large. Right: the forces on
the raised column of radius r and height h, not to scale. The meniscus is drawn with a contact angle of 30° so that
the angle shows; the surface pulls up with gamma cos theta_c on each metre of the contact line of length 2 pi r,
and the weight rho g pi r^2 h pulls down."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_08 import jurin

ALT = ("Left: a dish of water with three glass tubes standing in it, each open at both ends. The water inside each "
       "tube stands above the level in the dish, with a hollow surface at the top. The narrowest tube, of radius "
       "0.25 mm, holds the highest column, 5.94 cm; the tube of 0.5 mm holds 2.97 cm and the widest, of 1 mm, "
       "holds 1.48 cm. Right: one tube in section, with the water column of radius r standing a height h above a "
       "dashed line at the outside level. The top surface curves down into a hollow and meets the walls at an "
       "angle, marked theta_c at the left wall. Two arrows at the walls point up, labelled gamma cos theta_c, "
       "and the contact line is labelled 2 pi r. A long arrow in the middle of the column points down, "
       "labelled rho g pi r squared h.")

TUBES = [(0.25, 0.8), (0.5, 2.9), (1.0, 4.7)]      # (radius in mm, x of the tube in cm)
H = {r: jurin(r / 1000) * 100 for r, _ in TUBES}
assert [round(H[r], 2) for r, _ in TUBES] == [5.94, 2.97, 1.48]
WIDEN = 5.0


def meniscus(cx, rd, top, depth, n=24):
    """A hollow surface across a tube from x = cx - rd to cx + rd, its edges at `top` and its middle depth lower."""
    return [(cx + rd * (2 * k / n - 1), top - depth * (1 - (2 * k / n - 1) ** 2)) for k in range(n + 1)]


@figure("b1-08-tubes", size=(5.2, 2.7), panels=2, share=False, ratios=(1.45, 1.0), alt=ALT)
def tubes(a, b):
    a.region([(0.0, -1.4), (5.6, -1.4), (5.6, 0.0), (0.0, 0.0)], color="accent", k=0.8)
    a.segment((0.0, 0.0), (5.6, 0.0), color="accent", width=0.8)
    a.polyline([(-0.1, 0.6), (0.0, 0.6), (0.0, -1.4), (5.6, -1.4), (5.6, 0.6), (5.7, 0.6)], color="ink", width=1.2)
    for r, x in TUBES:
        rd = WIDEN * r / 10
        h = H[r]
        dep = 0.5 * rd
        top = meniscus(x, rd, h + dep, dep)
        a.region([(x - rd, -0.9), (x + rd, -0.9)] + top[::-1], color="accent", k=0.8)
        a.curve(top, color="accent", width=0.9)
        end = min(h + 1.0, 6.9)          # each tube is cut off a little above its column, to leave room for labels
        for s in (-1, 1):
            a.segment((x + s * rd, -0.9), (x + s * rd, end), color="ink", width=0.7)
            a.segment((x + s * (rd + 0.1), -0.9), (x + s * (rd + 0.1), end), color="ink", width=0.7)
        a.text((x + rd + 0.15, h), f"{h:.2f} cm", pos="right")
        a.text((x, -1.4), f"{r:g} mm", pos="below")      # the radius, under the dish
    a.view(-0.2, 7.2, -2.3, 7.1)

    r, h, th = 1.4, 3.0, math.radians(30)
    rc = r / math.cos(th)
    dep = rc - math.sqrt(rc * rc - r * r)
    top = h + dep
    surf = [(rc * math.sin(u), h + rc - rc * math.cos(u)) for u in [-(math.pi / 2 - th) + k * (math.pi - 2 * th) / 40
                                                                      for k in range(41)]]
    b.region([(-2.3, -0.8), (2.3, -0.8), (2.3, 0.0), (-2.3, 0.0)], color="accent", k=0.9)
    b.region([(-r, -0.8), (r, -0.8)] + surf[::-1], color="accent", k=0.8)
    b.curve(surf, color="accent", width=1.0)
    for s in (-1, 1):
        b.segment((s * r, -0.8), (s * r, top + 1.0), color="ink", width=1.2)
        b.segment((s * 2.3, 0.0), (s * r, 0.0), color="accent", width=0.8)
        b.arrow((s * r, top), (s * r, top + 0.85), color="accent", width=1.2)
    b.segment((-r, 0.0), (r, 0.0), color="muted", width=0.6, dash="dashed")
    b.label((r, top + 0.85), r"\gamma\cos\theta_\mathrm{c}", pos="right")
    b.label((-r, top + 0.85), r"\gamma\cos\theta_\mathrm{c}", pos="left")
    b.angle((-r, top), (-r, top - 1), (-r + math.cos(th - math.pi / 2), top + math.sin(th - math.pi / 2)), r=13)
    b.label((-r + 0.2, top - 0.75), r"\theta_\mathrm{c}", pos="right")
    b.label((0.0, top), r"2\pi r", pos="above")
    b.arrow((-0.75, h - 0.4), (-0.75, 0.5), color="ink", width=1.2)
    b.label((-0.68, 1.5), r"\rho g\,\pi r^2 h", pos="right")
    ph.dimension(b, (1.85, 0.0), (1.85, h), "h")
    ph.dimension(b, (0.0, -0.45), (r, -0.45), "r")
    b.view(-3.1, 3.1, -0.9, top + 1.3)
