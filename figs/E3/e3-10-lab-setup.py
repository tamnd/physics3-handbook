"""E3, Chapter 10, fig:dif-lab-setup. The set-up of lab:dif-hair-width, seen from above, not to scale.

Left to right (drawing units): the laser pointer, a box on a pile of books; its beam (accent) to a card seen edge on,
upright at x = 2.0, with a hole in its middle and the hair across the hole, a dot seen from above. From the hair the
diffracted light spreads sideways in a fan (a pale wedge) to a wall at x = 8.0, since the pattern runs at right
angles to the upright hair. Close to the wall stands a glass plate (a thin pale strip) with a small black block
on the axis, the beam stop, which takes the direct beam. On the wall hangs a sheet of paper with pencil marks at the
gaps, five on each side; two thin rays run from the hair to the marks of order 5. Dimension arrows: L from the hair
to the wall, below; D_m along the wall between the two marks of order 5, to the right. No numbers.
"""

from _e3_10b import W, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

XC, XG, XW = 2.0, 7.45, 8.0     # the card, the glass plate, the wall
HP = 1.25                       # the half height of the paper
GAP = 0.22                      # the marks lie at m GAP, m = 1 to 5
M = 5                           # the order of D_m
assert 5 * GAP < HP and M <= 5

ALT = ("A sketch seen from above, not to scale. On the left a laser pointer lies on a pile of books. Its beam meets "
       "a hair across a hole in a card, seen edge on. From the hair the light spreads sideways in a fan to a wall on "
       "the right, which holds a sheet of paper with pencil marks at the gaps on both sides. Close to the wall a "
       "glass plate carries a small black beam stop on the axis, in the way of the direct beam. A dimension arrow L "
       "runs from the hair to the wall, and a dimension arrow D m runs along the wall between two marks of the same "
       "order on the two sides.")


@figure("e3-10-lab-setup", size=(W(1.0), 2.6), alt=ALT)
def lab_setup(c):
    c.region([(-0.15, -0.42), (1.2, -0.42), (1.2, 0.42), (-0.15, 0.42)], color="muted", k=0.8, edge="ink",
             width=style.CONSTR)
    c.region([(0.0, -0.16), (1.0, -0.16), (1.0, 0.16), (0.0, 0.16)], color="muted", k=0.35, edge="ink",
             width=style.CTRL)
    c.text((0.5, 0.42), "laser pointer", pos="above", gap=3)
    c.polygon([(XC, 0.0), (XW, HP), (XW, -HP)], fill="accent!12", color=None)
    ray(c, (1.0, 0.0), (XC, 0.0), color="accent", width=style.CURVE, at=0.6)
    c.segment((XC, 0.0), (XG - 0.05, 0.0), color="accent", width=style.CURVE)
    for s in (1, -1):
        c.segment((XC, 0.0), (XW, s * M * GAP), color="accent", width=style.CTRL)
        c.region([(XC - 0.05, s * 0.1), (XC + 0.05, s * 0.1), (XC + 0.05, s * 0.75), (XC - 0.05, s * 0.75)],
                 color="muted", k=0.45, edge="ink", width=style.CTRL)
    c.point((XC, 0.0), color="ink", r=1.8)
    c.text((XC, 0.75), "hair on card", pos="above", gap=3)
    c.polygon([(XG - 0.03, -1.35), (XG + 0.03, -1.35), (XG + 0.03, 1.35), (XG - 0.03, 1.35)], fill="#DCE8F0",
              color="ink", width=style.CONSTR)
    c.polygon([(XG - 0.08, -0.09), (XG - 0.03, -0.09), (XG - 0.03, 0.09), (XG - 0.08, 0.09)], fill="#000000",
              color="ink", width=style.CONSTR)
    c.text((XG + 0.1, -1.35), "glass plate", pos="below left", gap=2)      # clear of the wall
    c.segment((XG - 0.1, -0.05), (6.6, -0.3), color="ink", width=style.CONSTR)
    c.text((6.6, -0.3), "beam stop", pos="left", gap=1)                    # clear of the plate
    c.region([(XW, -1.6), (XW + 0.18, -1.6), (XW + 0.18, 1.6), (XW, 1.6)], color="muted", k=0.55, edge=None)
    c.segment((XW, -1.6), (XW, 1.6), color="ink", width=style.CTRL)
    c.polygon([(XW - 0.05, -HP), (XW, -HP), (XW, HP), (XW - 0.05, HP)], fill="white", color="ink",
              width=style.CONSTR)
    for m in range(1, 6):
        for s in (1, -1):
            c.segment((XW - 0.11, s * m * GAP), (XW - 0.01, s * m * GAP), color="ink", width=style.CTRL)
    c.text((XW, 1.6), "paper on wall", pos="above", gap=3)
    ph.dimension(c, (XW, -1.9), (XC, -1.9), "L", ext=False, color="ink")
    ph.dimension(c, (XW + 0.45, M * GAP), (XW + 0.45, -M * GAP), r"D_m", ext=False, color="ink")
    for s in (1, -1):
        c.segment((XW + 0.2, s * M * GAP), (XW + 0.5, s * M * GAP), color="ink", width=style.CONSTR, dash="dotted")
