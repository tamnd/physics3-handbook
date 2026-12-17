"""M1, Chapter 4, fig:rough-contact. Two surfaces that look flat touch only at the tips of their bumps (schematic).

Left: a block on a table, with the region that the right panel magnifies. Right: the two surfaces under a microscope,
with the heights exaggerated. The lower profile is a sum of a few sines with fixed phases; the upper one follows it with a
gap that closes at four spots, marked with dots. The real area of contact is a small part of the area that the eye sees.
"""

import math

from _m1_04 import BODY, block, ground

from phb.figlib import FULL, figure, style, tint

WAVES_LO = [(0.10, 4.1, 0.2), (0.08, 7.3, 1.1), (0.06, 11.9, 2.0), (0.04, 17.3, 0.4)]
X0, X1, N = 0.0, 6.0, 600
P, XC = 1.45, 0.55      # the spacing and the first of the spots of contact


def prof(waves, x):
    return sum(a * math.sin(k * x + p) for a, k, p in waves)


def gap(x):
    """The gap between the surfaces: zero at the spots of contact XC + n P, and up to about 0.3 between them."""
    return 0.11 * (1 - math.cos(2 * math.pi * (x - XC) / P)) * (1 + 0.4 * math.sin(2.3 * x))


XS = [X0 + (X1 - X0) * i / N for i in range(N + 1)]
LO = [prof(WAVES_LO, x) for x in XS]
UP = [lo + gap(x) for x, lo in zip(XS, LO)]
SPOTS = [XC + n * P for n in range(5) if XC + n * P < X1]
SHIFT = max(UP)
assert len(SPOTS) == 4 and min(gap(x) for x in XS) >= 0

ALT = ("Left: a block on a table, with a small circle at the surface of contact. Right: the magnified view of that "
       "region: the lower edge of the block and the upper edge of the table are both bumpy, and they touch at only a "
       "few points, marked with dots. Between these points there is a gap.")


@figure("m1-04-rough-contact", size=(FULL, 2.0), panels=2, ratios=(0.7, 1.3), share=False, alt=ALT)
def rough(a, b):
    ground(a, -1.6, 1.6, 0)
    block(a, (0, 0.4), 1.6, 0.8)
    a.circle((0.3, 0.0), 0.22, color="series5", width=style.VECTOR)
    a.segment((0.52, 0.03), (1.9, 0.6), color="series5", width=style.CTRL, dash="dashed")

    top = 0.8 + SHIFT
    b.polygon([(x, u) for x, u in zip(XS, UP)] + [(X1, top), (X0, top)], fill=BODY, color="ink",
              width=style.VECTOR)
    bot = min(LO) - 0.5
    b.polygon([(x, lo) for x, lo in zip(XS, LO)] + [(X1, bot), (X0, bot)], fill=tint("series2", 0.82), color="ink",
              width=style.VECTOR)
    for x in SPOTS:
        b.point((x, prof(WAVES_LO, x)), color="series5", r=2.2)
    b.text((X1 / 2, top), "block", pos="below", size="footnotesize")
    b.text((X1 / 2, bot), "table", pos="above", size="footnotesize")
    b.text((X1 + 0.1, SHIFT / 2), "contact spots", pos="right", size="footnotesize", color="series5")
