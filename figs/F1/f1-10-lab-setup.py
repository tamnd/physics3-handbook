"""F1, Chapter 10, fig:ssm-lab-setup. The lab of sec:ssm-wicking-lab: a strip of paper towel hangs from a pencil
across a glass of coloured water, with its lower end in the water; a ruler with its 0 at the surface reads the
height h of the wet front. Not to scale.
"""

from phb.figlib import HALF, figure, tint

ALT = ("A glass seen from the side, filled with coloured water to near its top. A pencil, seen end on as a small "
       "circle, lies across the rim. A strip of paper hangs from the pencil down into the water. The lower part of "
       "the strip is coloured up to a wet front above the water. A ruler stands upright beside the glass, with its "
       "0 at the surface of the water. A double arrow h runs from the surface to the wet front. A phone on the "
       "left is marked film.")


@figure("f1-10-lab-setup", size=(HALF + 0.6, 2.6), alt=ALT)
def lab_setup(c):
    gx0, gx1, gy0, gy1 = 0.9, 1.9, 0.0, 1.6
    water = 1.1
    c.polygon([(gx0, gy0), (gx1, gy0), (gx1, water), (gx0, water)], fill=tint("accent", 0.8), color=None)
    c.path([(gx0, gy1), (gx0, gy0), (gx1, gy0), (gx1, gy1)], color="ink", width=0.9)
    px, py = 1.4, gy1 + 0.06
    c.circle((px, py), 0.06, color="ink", width=0.7, fill="white")
    sx0, sx1, sb = px - 0.09, px + 0.09, 0.75
    front = water + 0.32
    c.polygon([(sx0, sb), (sx1, sb), (sx1, py), (sx0, py)], fill="white", color="ink", width=0.6)
    c.polygon([(sx0, sb), (sx1, sb), (sx1, front), (sx0, front)], fill=tint("accent", 0.5), color=None)
    c.path([(sx0, front), (sx1, front)], color="accent", width=0.8)
    rx = gx1 + 0.12
    c.polygon([(rx, gy0), (rx + 0.16, gy0), (rx + 0.16, gy1 + 0.3), (rx, gy1 + 0.3)], fill="white", color="ink",
              width=0.6)
    for i in range(9):
        y = water + 0.1 * i
        if y <= gy1 + 0.3:
            c.path([(rx, y), (rx + (0.1 if i % 5 == 0 else 0.06), y)], color="ink", width=0.5)
    c.text((rx + 0.16, water), "0", pos="right", gap=3)
    c.path([(gx0, water), (rx, water)], color="muted", width=0.4, dash="dotted")
    c.arrow((sx1 + 0.12, water), (sx1 + 0.12, front), color="accent", both=True)
    c.text((sx1 + 0.12, (water + front) / 2), "$h$", pos="right", gap=2, color="accent")
    c.text((px, py + 0.06), "pencil", pos="above", gap=3)
    c.text((rx + 0.08, gy1 + 0.3), "ruler", pos="above", gap=3)
    c.polygon([(0.05, 0.7), (0.35, 0.7), (0.35, 1.25), (0.05, 1.25)], fill="white", color="ink", width=0.7)
    c.circle((0.2, 1.08), 0.05, color="ink", width=0.5)
    c.text((0.2, 0.7), "film", pos="below", gap=3)
