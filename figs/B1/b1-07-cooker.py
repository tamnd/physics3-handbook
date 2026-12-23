"""B1, Chapter 7, fig:bol-cooker, Section 4 (the pressure cooker). A pressure cooker in section on a flame, not to
scale: the pot with water at the bottom and steam above it, the lid locked over the rim by lugs, and a narrow vent
pipe in the lid closed by a weight. The steam at the pressure p pushes the weight up with p A, where A is the area of
the hole; the weight pulls down with m g, and the air at p_a presses on the outside."""

from phb.figlib import figure

ALT = ("A pressure cooker in section on a flame, not to scale. Water fills the bottom of the pot, and the space "
       "above it is labelled steam. A lid with lugs locks over the rim of the pot. In the middle of the lid a narrow "
       "pipe, labelled vent, rises from a hole, and a block labelled weight sits on its top. An arrow labelled p A "
       "rises from the steam through the vent to the bottom of the weight, and an arrow labelled m g points down "
       "onto the top of the weight. At the right an arrow labelled p_a points down onto the lid from the air.")

W, LEVEL, RIM = 4.0, 1.0, 3.0
PX0, PX1, PTOP = 1.9, 2.1, 3.9            # the vent pipe
WX0, WX1, WTOP = 1.4, 2.6, 4.5            # the weight
LID0, LID1 = 3.05, 3.3                    # the lid, bottom and top


def flame(cx):
    return [(cx - 0.14, -0.62), (cx - 0.2, -0.47), (cx - 0.1, -0.3), (cx, -0.12), (cx + 0.1, -0.3),
            (cx + 0.2, -0.47), (cx + 0.14, -0.62)]


def lid_half(x0, x1, side):
    """Half of the lid, from x0 to x1 over the pot, with a skirt and a lug that hooks under the lip of the rim."""
    if side < 0:
        return [(x1, LID0), (x1, LID1), (-0.32, LID1), (-0.32, 2.62), (-0.04, 2.62), (-0.04, 2.7), (-0.2, 2.7),
                (-0.2, LID0)]
    return [(x0, LID0), (x0, LID1), (W + 0.32, LID1), (W + 0.32, 2.62), (W + 0.04, 2.62), (W + 0.04, 2.7),
            (W + 0.2, 2.7), (W + 0.2, LID0)]


@figure("b1-07-cooker", size=(3.2, 3.4), alt=ALT)
def cooker(c):
    c.region([(-0.6, -0.75), (W + 0.6, -0.75), (W + 0.6, -0.65), (-0.6, -0.65)], color="muted", k=0.3)
    for x in (0.7, 1.55, 2.45, 3.3):
        c.polygon(flame(x), fill="accent", color="accent", width=0.5)
    c.region([(0, 0), (W, 0), (W, LEVEL), (0, LEVEL)], color="accent", k=0.8)
    c.segment((0, LEVEL), (W, LEVEL), color="accent", width=0.8)
    c.polyline([(0, RIM + 0.05), (0, 0), (W, 0), (W, RIM + 0.05)], color="ink", width=1.4)
    for x0, x1 in ((-0.14, 0.0), (W, W + 0.14)):
        c.region([(x0, 2.74), (x1, 2.74), (x1, 2.86), (x0, 2.86)], color="ink", k=0.0)
    c.region(lid_half(0, PX0, -1), color="muted", k=0.55, edge="ink", width=0.8)
    c.region(lid_half(PX1, W, 1), color="muted", k=0.55, edge="ink", width=0.8)
    c.segment((PX0, LID1), (PX0, PTOP), color="ink", width=1.0)
    c.segment((PX1, LID1), (PX1, PTOP), color="ink", width=1.0)
    c.region([(WX0, PTOP), (WX1, PTOP), (WX1, WTOP), (WX0, WTOP)], color="muted", k=0.3, edge="ink", width=0.8)
    c.arrow((2.0, 2.2), (2.0, PTOP - 0.03), color="ink", width=1.0, label="pA", pos="left", at=0.25)
    c.arrow((2.0, WTOP + 0.8), (2.0, WTOP + 0.03), color="ink", width=1.0, label="mg", pos="right", at=0.35)
    c.arrow((3.9, 4.6), (3.9, LID1 + 0.03), color="muted", width=0.8, label=r"p_\mathrm{a}", pos="right", at=0.0)
    c.text((WX0, (PTOP + WTOP) / 2), "weight", pos="left")
    c.text((PX1, (LID1 + PTOP) / 2), "vent", pos="right")
    c.text((3.0, 2.0), "steam", pos="center")
    c.text((3.0, LEVEL / 2), "water", pos="center")
    c.view(-0.8, W + 0.8, -0.9, WTOP + 1.0)
