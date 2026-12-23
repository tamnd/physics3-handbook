"""B1, Chapter 8, fig:srf-opening, the opening. In mm, to scale except for the skater. Left: a drop of water of
radius 1 mm sits on a waxy leaf (contact angle 150°), and a puddle 3 cm across lies on the table beside it (contact
angle 90°). Both are sessile drops of the Young-Laplace equation with gravity, with l_c = 2.72 mm (_b1_08). Right:
a pond skater stands on water, and each foot presses a small dimple into the surface; the dimples are drawn with a
width of about l_c. A bar of 5 mm and a bar of the capillary length, 2.7 mm, are drawn under the middle."""

import math

from phb.figlib import figure

from _b1_08 import LC, drop_of_width, outline

ALT = ("A side view, to scale except for the insect. On the left, a thin leaf lies on a table, and a small round "
       "drop sits on it like a bead, labelled drop. Beside the leaf, a puddle 3 cm across lies on the table with a "
       "flat top and rounded edges, labelled puddle. On the right, a pond skater stands on the surface of water on "
       "long legs, and under each foot the surface dips in a small dimple; one is labelled dimple. Under the "
       "middle, a bar is labelled 5 mm, and a shorter bar under it is labelled l_c = 2.7 mm.")

LCMM = LC * 1000


def leaf(c, x0, x1, t):
    up = [(x0 + (x1 - x0) * k / 30, t * math.sin(math.pi * k / 30)) for k in range(31)]
    c.polygon(up, fill="muted!35", color="ink", width=0.6)
    return lambda x: t * math.sin(math.pi * (x - x0) / (x1 - x0))


def dimple(x, x0, depth=0.45):
    return -depth * math.exp(-((x - x0) / (0.45 * LCMM)) ** 2)


@figure("b1-08-opening", size=(5.2, 1.5), alt=ALT)
def opening(c):
    c.region([(0, -1.2), (50, -1.2), (50, 0), (0, 0)], color="muted", k=0.75)
    c.segment((0, 0), (50, 0), color="ink", width=0.9)
    lf = leaf(c, 2.0, 15.0, 0.6)
    dx = 8.5
    drop = [(dx + x * LCMM, lf(dx) + z * LCMM) for x, z in outline(drop_of_width(1.0 / LCMM, 150.0))]
    c.region(drop, color="accent", k=0.75)
    c.curve(drop, color="accent", width=0.9)
    c.text((dx, lf(dx) + 2.1), "drop", pos="above")
    px = 34.0
    pud = [(px + x * LCMM, z * LCMM) for x, z in outline(drop_of_width(15.0 / LCMM, 90.0))]
    c.region(pud, color="accent", k=0.75)
    c.curve(pud, color="accent", width=0.9)
    c.text((px, max(z for _, z in pud)), "puddle", pos="above")
    c.text((8.5, 0), "leaf", pos="below", halo=True)

    w0, w1 = 56.0, 92.0
    feet = [60.5, 67.5, 74.0, 80.0, 84.5, 89.0]
    surf = [(x, sum(dimple(x, f) for f in feet)) for x in [w0 + (w1 - w0) * k / 360 for k in range(361)]]
    c.region([(w0, -3.6), (w1, -3.6)] + surf[::-1], color="accent", k=0.8)
    c.curve(surf, color="accent", width=0.9)
    bx, by = 74.5, 4.6
    c.polygon([(bx - 5.5 + 11 * k / 40, by + 0.9 * math.sin(math.pi * k / 40)) for k in range(41)] +
              [(bx + 5.5 - 11 * k / 40, by - 0.6 * math.sin(math.pi * k / 40)) for k in range(41)],
              fill="ink", color="ink", width=0.6)
    knees = [(63.0, 6.0), (69.0, 6.3), (73.5, 6.2), (79.0, 6.0), (83.5, 6.6), (87.0, 6.4)]
    hips = [(71.0, 4.4), (72.5, 4.3), (74.0, 4.3), (75.5, 4.3), (77.0, 4.4), (78.5, 4.5)]
    for f, k, h in zip(feet, knees, hips):
        c.polyline([h, k, (f, dimple(f, f))], color="ink", width=0.6)
    c.text((bx, by + 2.4), "pond skater", pos="above")
    c.text((feet[0], -0.6), "dimple", pos="below", halo=True)

    c.segment((50.5, -3.0), (55.5, -3.0), color="ink", width=1.6)
    c.text((50.5, -3.0), "5 mm", pos="left")
    c.segment((50.5, -5.2), (50.5 + LCMM, -5.2), color="ink", width=1.6)
    c.text((50.5 + LCMM, -5.2), r"$\ell_\mathrm{c} = 2.7$ mm", pos="right")
    c.view(-0.5, 93.0, -6.6, 9.8)
