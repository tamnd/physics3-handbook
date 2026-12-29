"""S15, Chapter 13, fig:flu-torricelli (sec:flu-bernoulli, ex:flu-jet), the still of the moving figure
flu-torricelli. A bottle of water stands on a box; a small hole in its side is h = 0.20 m below the surface and
H = 0.45 m above the floor, and the jet reaches the floor R = 0.60 m from the hole (TOR_* of _s15_13b.py). Drawn to
scale in metres; the jet is the path of a horizontal launch at sqrt(2 g h) (jet).
"""

from _s15_13b import TOR_BOTTLE_H, TOR_BOTTLE_W, TOR_BOX, TOR_DEPTH, TOR_HOLE, TOR_LEVEL, TOR_R, jet

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (f"{TOR_DEPTH:.2f}", f"{TOR_HOLE:.2f}", f"{TOR_R:.2f}") == ("0.20", "0.45", "0.60")

WATER = "series1!22"
BOXW = 0.16                   # m, the width of the box

ALT = ("A bottle of water stands on a box on the floor, drawn to scale. A jet of water leaves a small hole low in the "
       "right side of the bottle, level at first, and curves down to the floor. A double arrow beside the bottle "
       "from the water surface down to the hole is marked h equals 0.20 m. A double arrow from the floor up to the "
       "hole is marked H equals 0.45 m. A double arrow along the floor from below the hole to where the jet lands "
       "is marked R equals 0.60 m.")


@figure("s15-13-torricelli", size=(3.3, 2.4), alt=ALT)
def torricelli_fig(c):
    ph.ground(c, -0.42, 0.78, 0.0)
    c.path([(-BOXW, 0.0), (0.0, 0.0), (0.0, TOR_BOX), (-BOXW, TOR_BOX)], color="ink", width=style.CTRL,
           closed=True, fill="muted!25")
    x0, x1 = -TOR_BOTTLE_W - 0.02, -0.02
    top = TOR_BOX + TOR_BOTTLE_H
    c.path([(x0, TOR_BOX), (x1, TOR_BOX), (x1, TOR_LEVEL), (x0, TOR_LEVEL)], color=None, closed=True, fill=WATER)
    c.path([(x0, TOR_LEVEL), (x1, TOR_LEVEL)], color="series1", width=style.CTRL)
    c.path([(x0, top), (x0, TOR_BOX), (x1, TOR_BOX), (x1, top)], color="ink", width=style.CURVE)
    path = [(x1 + x, y) for x, y in jet()]
    c.path(path, color="series1", width=style.VECTOR)
    c.path([(x0 - 0.02, TOR_LEVEL), (x0 - 0.1, TOR_LEVEL)], color="muted", width=style.CONSTR, dash="dashed")
    c.path([(x0 - 0.07, TOR_LEVEL), (x0 - 0.07, TOR_HOLE)], color="muted", width=style.CONSTR, arrow="<->")
    c.label((x0 - 0.07, (TOR_LEVEL + TOR_HOLE) / 2), r"h = 0.20\,\mathrm{m}", pos="left", gap=3)
    ph.dimension(c, (-0.3, 0.0), (-0.3, TOR_HOLE), r"H = 0.45\,\mathrm{m}", offset=0.0)
    c.path([(x0 - 0.02, TOR_HOLE), (-0.33, TOR_HOLE)], color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(c, (x1, 0.07), (x1 + TOR_R, 0.07), r"R = 0.60\,\mathrm{m}", offset=0.0)
    c.view(-0.62, 0.82, -0.08, 0.8)
