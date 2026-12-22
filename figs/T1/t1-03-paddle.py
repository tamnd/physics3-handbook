"""T1, Chapter 3, fig:hwk-paddle. Joule's paddle wheel, after Figs. 1 and 2 of his Plate VII of 1850, simplified.

(a) A section through the copper can. The axle stands upright on the axis of the can and comes out through the lid.
Four levels of arms on the axle turn with it; between them, three levels of fixed vanes reach in from the wall of
the can, with a gap round the axle. The can is full of water. (b) The plan from above: eight arms that turn (ink),
in eight directions from the axle, and four fixed vanes (grey) that reach in from the wall at right angles to one
another. A curved arrow shows the turn of the arms. Joule's wheel had eight sets of turning arms and four sets of
fixed vanes; the number of levels here is for the drawing.
"""

import math

from phb.figlib import FULL, figure, style, tint

WATER = tint("series1", 0.8)
PART = tint("muted", 0.5)
R, H, TOP = 1.0, 2.0, 1.85           # the half width and the height of the can, and the level of the water
ARMS = (0.3, 0.75, 1.2, 1.65)        # the heights of the turning arms
VANES = (0.52, 0.97, 1.42)           # the heights of the fixed vanes
assert all(a < v < b for a, v, b in zip(ARMS, VANES, ARMS[1:])) and ARMS[-1] < TOP

ALT = ("Two drawings of Joule's paddle wheel. (a) A section through the copper can full of water. An upright axle "
       "carries four levels of arms that turn. Between them, three levels of fixed vanes reach in from the wall of "
       "the can. (b) The view from above: eight arms spread from the axle like the spokes of a wheel, and four fixed "
       "vanes reach in from the wall. A curved arrow shows the arms turning.")


def rect(c, x0, y0, x1, y1, fill, color="ink", width=style.CTRL):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width)


@figure("t1-03-paddle", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def paddle(a, b):
    # (a) the section
    a.polygon([(-R, 0), (R, 0), (R, TOP), (-R, TOP)], fill=WATER, color=None)
    for y in VANES:
        rect(a, -R, y - 0.04, -0.2, y + 0.04, PART)
        rect(a, 0.2, y - 0.04, R, y + 0.04, PART)
    for y in ARMS:
        rect(a, -0.78, y - 0.04, 0.78, y + 0.04, "ink")
    a.path([(-R, H), (-R, 0), (R, 0), (R, H)], color="ink", width=style.CURVE)
    rect(a, -R - 0.06, H, R + 0.06, H + 0.08, PART, width=style.VECTOR)
    a.path([(0, 0.15), (0, H + 0.45)], color="ink", width=style.CURVE)
    a.text((0, H + 0.45), "axle", pos="above", gap=2)
    a.path([(0.6, ARMS[-1]), (1.35, 2.2)], color="ink", width=style.CTRL)
    a.text((1.35, 2.2), "arm", pos="right", gap=2)
    a.path([(0.75, VANES[1]), (1.35, 1.2)], color="ink", width=style.CTRL)
    a.text((1.35, 1.2), "fixed vane", pos="right", gap=2)
    a.path([(0.5, 0.1), (1.35, 0.2)], color="ink", width=style.CTRL)
    a.text((1.35, 0.2), "water", pos="right", gap=2)
    a.caption = "section"

    # (b) the plan
    b.circle((0, 0), R, fill=WATER, color="ink", width=style.CURVE)
    for k in range(4):
        t = math.radians(90 * k)
        u, n = (math.cos(t), math.sin(t)), (-math.sin(t), math.cos(t))
        pts = [(r * u[0] + s * 0.04 * n[0], r * u[1] + s * 0.04 * n[1]) for r, s in ((0.3, -1), (R, -1), (R, 1), (0.3, 1))]
        b.polygon(pts, fill=PART, color="ink", width=style.CTRL)
    for k in range(8):
        t = math.radians(22.5 + 45 * k)
        b.path([(0, 0), (0.8 * math.cos(t), 0.8 * math.sin(t))], color="ink", width=2.2)
    b.circle((0, 0), 0.07, fill="ink", color="ink", width=style.CTRL)
    b.arc((0, 0), 0.55, 30, 80, color="ink", width=style.VECTOR, arrow="->")
    b.path([(0.8 * math.cos(math.radians(-22.5)), 0.8 * math.sin(math.radians(-22.5))), (1.35, -0.55)],
           color="ink", width=style.CTRL)
    b.text((1.35, -0.55), "arm", pos="right", gap=2)
    b.path([(0.9, 0.0), (1.35, 0.25)], color="ink", width=style.CTRL)
    b.text((1.35, 0.25), "fixed vane", pos="right", gap=2)
    b.caption = "plan"
