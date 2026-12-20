"""M2, Chapter 1, fig:sho-floating. A floating bottle (@eq:sho-floating) and a floating log (ex:sho-log).

(a) A bottle with sand at the bottom floats upright; at rest its bottom is at the depth h (dashed line). Pushed down
by x, it displaces the extra volume A_w x: the band of the bottle (accent) that was above the water line and is now
under it. The water pushes up with the extra force rho_w g A_w x. (b) A log of radius R seen from its end, with its
centre at the water line. A push down by a small x puts under water a thin layer (accent) as wide as the log, 2R. The
band and the layer are drawn thicker than a small push would make them.
"""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

WATER = tint("ink", 0.92)
SAND = tint("ink", 0.62)
WOOD = tint("ink", 0.80)
EXTRA = tint("accent", 0.55)
H, XP, BW = 1.0, 0.3, 0.7      # the depth at rest, the push, the width of the bottle (units of the drawing)
R, XL = 1.0, 0.14              # the radius of the log and its push
ALT = ("(a) A bottle stands upright in water, its lower part under the surface, with sand in its bottom. A dashed line "
       "marks where its bottom was at rest, at the depth h below the surface. The bottle is now pushed down by x, and "
       "the band of the bottle just under the surface, of height x, is coloured. An arrow below the bottle "
       "points up at it, labelled rho w g A w x. (b) The end of a log, a circle of radius R, floats with its centre at "
       "the surface of the water. A thin coloured band just above the surface, as wide as the log, is labelled x, "
       "and a line under the log marks its width 2 R.")


def bottle(c, y0):
    """The inside of a bottle whose bottom is at the height y0: white, with sand at the bottom. Its outline is drawn
    last, over the band."""
    w = BW / 2
    c.path(outline(y0), color=None, closed=True, fill="white")
    c.path([(-w, y0), (w, y0), (w, y0 + 0.35), (-w, y0 + 0.35)], color=None, closed=True, fill=SAND)


def outline(y0):
    """The outline of a bottle of width BW whose bottom is at the height y0."""
    w, nw = BW / 2, 0.12
    return [(-w, y0), (w, y0), (w, y0 + 1.7), (nw, y0 + 2.1), (nw, y0 + 2.45), (-nw, y0 + 2.45), (-nw, y0 + 2.1),
            (-w, y0 + 1.7)]


@figure("m2-01-floating", size=(FULL, 2.6), panels=2, ratios=(1.0, 1.15), share=True, alt=ALT)
def floating(a, b):
    a.region([(-1.5, 0), (1.5, 0), (1.5, -2.3), (-1.5, -2.3)], color="ink", k=0.92)
    yb = -H - XP
    bottle(a, yb)
    band = [(-BW / 2, -XP), (BW / 2, -XP), (BW / 2, 0), (-BW / 2, 0)]
    a.path(band, color=None, closed=True, fill=EXTRA)
    a.path(band, color="ink", width=style.CTRL, closed=True)
    a.path(outline(yb), color="ink", width=ph.PART, closed=True)
    a.segment((-1.5, 0), (-BW / 2, 0), color="ink", width=style.CTRL)
    a.segment((BW / 2, 0), (1.5, 0), color="ink", width=style.CTRL)
    a.segment((-BW / 2 - 0.35, -H), (BW / 2 + 0.35, -H), color="ink", width=style.CTRL, dash="dashed")
    a.segment((BW / 2 + 0.25, 0), (BW / 2 + 0.25, -H), color="ink", width=style.CTRL, arrow="<->")
    a.label((BW / 2 + 0.25, -H / 2), "h", pos="right", gap=2)
    a.segment((-BW / 2 - 0.2, -H), (-BW / 2 - 0.2, yb), color="ink", width=style.CTRL, arrow="->")
    a.label((-BW / 2 - 0.2, -H - XP / 2), "x", pos="left", gap=2)
    a.arrow((0, yb - 0.75), (0, yb - 0.04), color="ink", width=style.VECTOR)
    a.label((0, yb - 0.45), "\\rho_\\mathrm{w} g A_\\mathrm{w} x", pos="right", gap=3)
    a.caption = "a bottle"

    b.region([(-1.8, 0), (1.8, 0), (1.8, -2.3), (-1.8, -2.3)], color="ink", k=0.92)
    b.circle((0, 0), R, color="ink", width=ph.PART, fill=WOOD)
    for r in (0.35, 0.65):
        b.circle((0, 0), r, color="muted", width=style.CONSTR)
    t = math.degrees(math.asin(XL / R))
    band = [(R * math.cos(math.radians(a0)), R * math.sin(math.radians(a0)))
            for a0 in [k * t / 8 for k in range(9)]]
    band += [(-x, y) for x, y in reversed(band)]
    b.path(band, color=None, closed=True, fill=EXTRA)
    b.path(band, color="ink", width=style.CTRL, closed=True)
    b.circle((0, 0), R, color="ink", width=ph.PART)
    b.segment((-1.8, 0), (-R, 0), color="ink", width=style.CTRL)
    b.segment((R, 0), (1.8, 0), color="ink", width=style.CTRL)
    b.label((R, XL / 2), "x", pos="right", gap=3)
    b.segment((0, 0), (R * math.cos(math.radians(130)), R * math.sin(math.radians(130))), color="ink",
              width=style.CTRL)
    b.label((0.5 * R * math.cos(math.radians(130)), 0.5 * R * math.sin(math.radians(130))), "R", pos=40, gap=2)
    for s in (-1, 1):
        b.helper((s * R, 0), (s * R, -1.45))
    b.segment((-R, -1.35), (R, -1.35), color="ink", width=style.CTRL, arrow="<->")
    b.label((0, -1.35), "2R", pos="below", gap=2)
    b.caption = "a log"
