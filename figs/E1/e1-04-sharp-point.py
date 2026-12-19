"""E1, Chapter 4, fig:pot-sharp-point. A conductor with a sharp point: the field is strongest at the point.

The program sims/E1/laplace solves Laplace's equation by SOR on a grid with the step 0.025 R. The conductor is a
circle of radius R with two straight flanks that meet at a tip 2.6 R from the centre (the angle of the tip is 45
degrees). It is at the potential V, in a grounded square box of side 12 R. (a) The field lines start at equal steps
of the flux, so their density shows the size of the field: 14 of the 26 lines leave the flanks and the tip, and the
lines crowd at the tip. The dashed equipotentials are at 0.3 V to 0.9 V; close to the conductor they follow its
shape, and further out they become round. (b) The size of the field along the equipotential 0.95 V, which follows
the surface at a small distance, against the arc length s from the tip: 1.74 V/R at the tip, 0.49 V/R at the round
back, 3.6 times less. The flux through this line, 3.91 eps0 V for each unit of length, agrees with the charge on the
conductor from the grid, 3.92 eps0 V. On the flanks the field is weaker than on the back. At a true point the field
has no upper bound, so the value at the tip grows as the grid gets finer. The figure reads sims/E1/laplace/out.
"""

import json
import math
import os

import numpy as np
from _e1_04 import line_with_arrow

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sims", "E1", "laplace", "out")
VIEW = (-2.0, 3.8, -2.0, 2.0)

ALT = ("Left: a cut through a long conductor, a disc with a pointed nose to the right, at the potential V. Field "
       "lines leave its surface: they are far apart round the back, and many of them crowd together at the tip. "
       "Dashed equipotentials surround the conductor; near it they have its pointed shape, and further out they "
       "are close to circles. Right: a graph of the size of the field along the surface, against the position from "
       "the tip: it is low and nearly level over the round back, lower on the straight flanks, and it rises to a "
       "sharp peak at the tip, about 3.6 times the value at the back.")


def groups(t, col):
    """The polylines of a table with the columns col, x and y: one array n x 2 for each value of col."""
    ids = t[col]
    return [np.column_stack([t["x"][ids == k], t["y"][ids == k]]) for k in np.unique(ids)]


def outline(c, r, tip):
    """The edge of the conductor: the arc of the circle round the back, then the two flanks to the tip."""
    al = math.acos(r / math.hypot(tip[0] - c[0], tip[1] - c[1]))
    arc = [(c[0] + r * math.cos(t), c[1] + r * math.sin(t)) for t in np.linspace(al, 2 * math.pi - al, 90)]
    return arc + [tuple(tip)]


@figure("e1-04-sharp-point", size=(FULL, 2.5), panels=2, share=False, ratios=(1.3, 1), alt=ALT)
def sharp_point(a, b):
    with open(os.path.join(OUT, "summary.json"), encoding="utf-8") as fh:
        run = json.load(fh)["sharp"]
    c, tip, r = (run["centre"]["x"], run["centre"]["y"]), (run["tip"]["x"], run["tip"]["y"]), run["r"]
    assert c == (0, 0) and tip == (2.6, 0) and r == 1 and run["h"] == 0.025 and run["box"] == 6
    assert round(run["half_angle_deg"], 1) == 22.6 and run["level"] == 0.95 and run["lines"] == 26
    assert abs(run["ring_flux"] / run["charge"] - 1) < 0.005 and run["lines_front"] == 14
    assert round(run["e_tip"], 2) == 1.74 and round(run["e_back"], 2) == 0.49
    assert round(run["e_tip"] / run["e_back"], 1) == 3.6

    # (a) the field lines and the equipotentials
    a.view(*VIEW)
    for pts in groups(ph.read_table(os.path.join(OUT, "sharp-equi.csv")), "line"):
        a.path(pts, color="muted", width=style.CTRL, dash="dashed")
    for pts in groups(ph.read_table(os.path.join(OUT, "sharp-lines.csv")), "line"):
        line_with_arrow(a, pts, at=0.6)
    a.path(outline(c, r, tip), color="accent", width=style.VECTOR, closed=True, fill=tint("accent", 0.75))
    a.label((-0.15, 0), "V", pos="center", color="accent")
    a.caption = "field lines and equipotentials"

    # (b) the size of the field along the surface
    s = ph.read_table(os.path.join(OUT, "sharp-surface.csv"))
    order = np.argsort(s["s"])
    half = run["perimeter"] / 2
    f = ph.Frame(b, (-half, half), (0, 2), box=(0, 0, 3.4, 2.6))
    f.axes("s/R", "E R/V", xticks=[-4, -2, 0, 2, 4], yticks=[0, 0.5, 1, 1.5, 2])
    b.path([f(0, 0), f(0, 2)], color="muted", width=style.CONSTR, dash="dotted")
    b.path([f(-half, run["e_mean"]), f(half, run["e_mean"])], color="muted", width=style.CTRL, dash="dashed")
    f.curve((s["s"][order], s["e"][order]), color="accent", label=None)
    b.label(f(0, 2), "tip", pos="above", math=False, size="footnotesize")
    b.label(f(-half, 0.49), "back", pos="above right", math=False, size="footnotesize")
    b.label(f(half, 0.49), "back", pos="above left", math=False, size="footnotesize")
    b.path([f(1.2, 0.85), f(1.2, run["e_mean"])], color="muted", width=style.CONSTR)
    b.label(f(1.2, 0.85), "mean", pos="above right", math=False, size="footnotesize", color="mutedtext")
    b.caption = "field at the surface"
