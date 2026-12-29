"""B2, Chapter 4, fig:pwp-opening (index). Where the heat of the coal goes in the subcritical coal unit B11A of the
design study of NETL (refs/netl2019, p. 383, the energy balance in GJ/h): the heat of the coal, higher heating
value, 6056 GJ/h; the warmth of the coal, the air, the water and the limestone that enter, 5.1 + 71 + 92 + 0.5;
the net power, 2472 - 132 = 2340, since the power that the plant uses itself ends as heat in the other flows; the
cooling tower, 2895; the stack, 815; the heat lost from hot surfaces, 140; the losses of the motors, 40; the ash, the
gypsum and the blowdown, 5.7 + 2.1 + 2.1 + 14. All are drawn to scale per 100 units of the heat of the coal. The
balance has -30 GJ/h unaccounted, 0.5 units, which the drawing leaves out."""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b2_sankey import Bands  # noqa: E402

from phb.figlib import figure  # noqa: E402

COAL = 6056.0
IN_WARM = 100 * (5.1 + 71 + 92 + 0.5) / COAL
OUT = [("stack", 100 * 815 / COAL), ("grid", 100 * (2472 - 132) / COAL), ("cooling", 100 * 2895 / COAL),
       ("other", 100 * (140 + 40 + 5.7 + 2.1 + 2.1 + 14) / COAL)]
V = dict(OUT)
assert [round(V[n]) for n in ("grid", "cooling", "stack", "other")] == [39, 48, 13, 3]
assert round(IN_WARM, 1) == 2.8 and round(100 + IN_WARM - sum(V.values()), 1) == -0.5

K = 0.019                     # drawing units for one unit of heat
TOP = 2.2
XN, NW = 1.5, 0.07            # the node of the plant
X1, X2 = 3.55, 3.85           # where the ribbons end and where the arrows end
GAP = 0.15
LABEL = {"stack": "up the stack, 13", "grid": "to the grid, 39", "cooling": "to the cooling water, 48",
         "other": "hot surfaces, motors, ash, 3"}
COLOR = {"stack": "muted", "grid": "series1", "cooling": "muted", "other": "muted"}

ALT = ("A Sankey diagram drawn to scale. From the left a broad band, labelled coal, 100, and a thin band below it, "
       "labelled air, water, run into a black bar, the plant. Four bands leave the bar to the right and end in "
       "arrows. From top to bottom: a grey band, up the stack, 13; a coloured band, to the grid, 39; the widest "
       "band, grey, to the cooling water, 48; and a thin grey band, hot surfaces, motors, ash, 3.")


def head(c, x, y, w, color):
    """A straight band of width w from x to X2 with its top at y, and an arrowhead."""
    c.region([(x, y), (X2, y), (X2, y - w), (x, y - w)], color=color, k=0.45, edge=color, width=0.25)
    c.region([(X2, y + 0.04), (X2 + 0.12, y - w / 2), (X2, y - w - 0.04)], color=color, k=0.45, edge=color,
             width=0.25)


@figure("b2-04-opening", size=(5.2, 2.5), aspect="equal", alt=ALT)
def opening(c):
    b = Bands(c, K, nw=NW)
    w_coal, w_in = 100 * K, IN_WARM * K
    c.region([(0.2, TOP), (XN, TOP), (XN, TOP - w_coal), (0.2, TOP - w_coal)], color="series2", k=0.45,
             edge="series2", width=0.25)
    b.ribbon(0.55, TOP - w_coal - 0.25, XN, TOP - w_coal, IN_WARM, "series2")
    c.text((0.75, TOP - w_coal / 2), "coal, 100", pos="center")
    c.text((0.55, TOP - w_coal - 0.25 - w_in), "air, water", pos="below")
    total = sum(V.values())
    b.node(XN, TOP, total)
    y0, y1 = TOP, TOP + 0.2
    for name, v in OUT:
        w = v * K
        b.ribbon(XN + NW, y0, X1, y1, v, COLOR[name])
        head(c, X1, y1, w, COLOR[name])
        c.text((X2 + 0.16, y1 - w / 2), LABEL[name], pos="right")
        y0 -= w
        y1 -= w + GAP
