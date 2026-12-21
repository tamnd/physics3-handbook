"""E1, Chapter 5, fig:cap-fringe. The field of a parallel-plate capacitor of finite width, and the charge on its plates.

The program sims/E1/laplace solves Laplace's equation by SOR on a grid with the step 0.025 d. Two thin plates of
width w = 3 d, a distance d apart, are at +V/2 and -V/2 in a grounded square box of side 12 d. (a) The field lines
start on the positive plate at equal steps of the flux, so their density shows the size of the field: 20 of the 26
lines leave the inner face and go straight across, and 6 leave the outer face (the fringe field): 2 curve round the
edges to the negative plate and 4 go out of the view toward the box. The dashed equipotentials are at 0, +-V/8,
+-V/4 and +-3V/8; between the plates they are straight and evenly spaced, and at the edges they bulge out. (b) The
charge density on the two faces of the positive plate, in units of eps0 V/d: on the inner face it is 1.00 at the middle (the value for ideal plates) and it rises at the edges; on the
outer face it is 0.19 at the middle and it rises at the edges too. The outer face carries 24 per cent of the charge.
At a thin edge the density has no upper bound, so the values at the edge nodes (2.5 and 1.9) depend on the grid. The
capacitance in free space is C = 1.45 eps0 w/d (1.452 from the grid in growing boxes, 1.453 by the method of
moments); in the box of the figure it is 1.48 eps0 w/d. The figure reads sims/E1/laplace/out.
"""

import json
import os

import numpy as np
from _e1_04 import line_with_arrow

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sims", "E1", "laplace", "out")
VIEW = (-2.6, 2.6, -1.7, 1.7)

ALT = ("Left: a cut through two parallel plates of width three times their distance, the positive plate above and "
       "the negative plate below. Between the plates the field lines are straight and evenly spaced and the dashed "
       "equipotentials are straight and parallel to the plates. At the ends the equipotentials bulge out, and six "
       "field lines leave the top face of the positive plate: two curve round the ends to the negative plate, and "
       "four go up and out of the picture. Right: a graph of the charge density along the positive plate. On the "
       "inner face it is level at the value for ideal plates in the middle and rises at the two edges; on the outer "
       "face it is small in the middle and also rises at the edges. A label gives the capacitance, 1.45 times the "
       "value for ideal plates.")


def groups(t, col):
    """The polylines of a table with the columns col, x and y: one array n x 2 for each value of col."""
    ids = t[col]
    return [np.column_stack([t["x"][ids == k], t["y"][ids == k]]) for k in np.unique(ids)]


@figure("e1-05-capacitor-fringe", size=(FULL, 2.4), panels=2, share=False, ratios=(1.3, 1), alt=ALT)
def capacitor_fringe(a, b):
    with open(os.path.join(OUT, "summary.json"), encoding="utf-8") as fh:
        run = json.load(fh)
    cap = run["capacitor"]
    w, d = cap["w"], cap["d"]
    assert w == 3 and d == 1 and cap["box"] == 6 and cap["h"] == 0.025 and cap["lines"] == 26
    assert cap["lines_outer"] == 6 and round(cap["outer_share"], 2) == 0.24
    assert round(cap["inner_mid"], 2) == 1.0 and round(cap["outer_mid"], 2) == 0.19
    assert round(cap["ratio_grid"], 2) == round(cap["ratio_moments"], 2) == 1.45 and round(cap["ratio_box"], 2) == 1.48

    # (a) the field lines and the equipotentials
    a.view(*VIEW)
    for pts in groups(ph.read_table(os.path.join(OUT, "cap-equi.csv")), "line"):
        a.path(pts, color="muted", width=style.CTRL, dash="dashed")
    a.path([(VIEW[0], 0), (VIEW[1], 0)], color="muted", width=style.CTRL, dash="dashed")
    for pts in groups(ph.read_table(os.path.join(OUT, "cap-lines.csv")), "line"):
        line_with_arrow(a, pts, at=0.45)
    a.path([(-w / 2, d / 2), (w / 2, d / 2)], color="accent", width=2.4)
    a.path([(-w / 2, -d / 2), (w / 2, -d / 2)], color="ink", width=2.4)
    a.label((0, d / 2), "+Q", pos="above", color="accent", gap=3)
    a.label((0, -d / 2), "-Q", pos="below", gap=3)
    a.caption = "field lines and equipotentials"

    # (b) the charge density on the two faces of the positive plate
    t = ph.read_table(os.path.join(OUT, "cap-faces.csv"))
    f = ph.Frame(b, (-1.5, 1.5), (0, 2.5), box=(0, 0, 3.4, 2.6))
    f.axes("x/d", r"\sigma d/(\varepsilon_0 V)", xticks=[-1.5, -1, -0.5, 0, 0.5, 1, 1.5], yticks=[0, 0.5, 1, 1.5, 2, 2.5],
           xticklabels=["", "-1", "", "0", "", "1", ""])
    b.path([f(-1.5, 1), f(1.5, 1)], color="muted", width=style.CONSTR, dash="dotted")
    f.curve((t["x"], t["inner"]), color="ink")
    f.curve((t["x"], t["outer"]), color="ink", dash="dashed")
    b.label(f(0, 1), "inner face", pos="above", math=False, size="footnotesize")
    b.label(f(0, cap["outer_mid"]), "outer face", pos="above", math=False, size="footnotesize")
    b.label(f(0, 1.75), r"C = 1.45\,\varepsilon_0 w/d", size="footnotesize")
    b.caption = "charge on the plate"
