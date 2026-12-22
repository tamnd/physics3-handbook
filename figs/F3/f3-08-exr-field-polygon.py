"""F3, Chapter 8, fig:ith-exr-field-polygon. The area of a field from the corners of a walk (exr:ith-field-area).

A plan view in metres east (x) and north (y), equal scales. The field has the corners (0, 0) (the gate), (60, 0),
(80, 40), (30, 70) and (-10, 40), walked counterclockwise (an arrow on each edge); it is filled light grey. By the
area formula of Green's theorem each straight edge adds (x_1 y_2 - x_2 y_1)/2: the terms x_i y_{i+1} - x_{i+1} y_i
are 0, 2400, 4400, 1900 and 0, and A = 4350 m^2 (asserted). The corner (80, 40) moved 3 m east to (83, 40) is an open
circle with dashed edges to its neighbours; the polygon then has the area 4455 m^2, so dA = 105 m^2, 2.4 % (asserted),
which is (1/2) dx (y_{i+1} - y_{i-1}) = (1/2) 3 70 (asserted). The thin quadrilateral (60, 0), (83, 40), (30, 70),
(80, 40) between the old and the new edges is the sliver in the accent; its own area by the same formula is 105 m^2
(asserted).
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

CORNERS = [(0, 0), (60, 0), (80, 40), (30, 70), (-10, 40)]
MOVED = (83, 40)


def terms(pts):
    """The terms x_i y_{i+1} - x_{i+1} y_i of the walk round the polygon."""
    n = len(pts)
    return [pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n)]


AREA = sum(terms(CORNERS)) / 2
NEW = CORNERS[:2] + [MOVED] + CORNERS[3:]
AREA_NEW = sum(terms(NEW)) / 2
SLIVER = [CORNERS[1], MOVED, CORNERS[3], CORNERS[2]]
assert terms(CORNERS) == [0, 2400, 4400, 1900, 0] and AREA == 4350
assert AREA_NEW == 4455 and AREA_NEW - AREA == 105 and round(100 * (AREA_NEW - AREA) / AREA, 1) == 2.4
assert 0.5 * 3 * (CORNERS[3][1] - CORNERS[1][1]) == 105
assert sum(terms(SLIVER)) / 2 == 105
assert sum(terms(CORNERS[::-1])) / 2 == -4350

ALT = ("A plan view of a field, with x in metres east from minus 20 to 90 and y in metres north from minus 10 to 80, "
       "on equal scales. The field is a grey five-sided polygon with the corners (0, 0) at the gate, (60, 0), (80, "
       "40), (30, 70) and (minus 10, 40), with arrows on its edges running counterclockwise. Inside it reads A = 4350 "
       "square metres. The corner (80, 40) moved 3 metres east to (83, 40) is an open circle with dashed edges to "
       "(60, 0) and (30, 70); the thin sliver between the old and the new edges is in the accent colour and has the "
       "area 105 square metres.")


@figure("f3-08-exr-field-polygon", size=(3.2, 2.85), alt=ALT)
def exr_field_polygon(c):
    f = ph.Frame(c, (-20, 90), (-10, 80), box=(-20, -10, 90, 80))
    f.axes("x", "y", "m", "m", xticks=[-20, 0, 20, 40, 60, 80], yticks=[0, 20, 40, 60, 80], over=(6, 6))
    c.region(CORNERS, color="ink", k=0.86)
    c.region(SLIVER, color="accent", k=0.25)
    c.polygon(CORNERS, color="ink", width=style.VECTOR)
    c.segment(CORNERS[1], MOVED, color="ink", width=style.VECTOR, dash="dashed")
    c.segment(MOVED, CORNERS[3], color="ink", width=style.VECTOR, dash="dashed")
    n = len(CORNERS)
    for i in range(n):
        p, q = np.array(CORNERS[i], float), np.array(CORNERS[(i + 1) % n], float)
        u = (q - p) / np.linalg.norm(q - p)
        m = (p + q) / 2
        c.path([m - 3.5 * u, m + 3.5 * u], color="ink", width=style.VECTOR, arrow="->")
    for i, (pt, pos) in enumerate(zip(CORNERS, ("below right", "below", "left", "above", "right"))):
        c.point(pt, r=1.8)
        if i:
            c.label(pt, f"({pt[0]}, {pt[1]})", pos=pos, size="footnotesize", gap=4)
    c.point(MOVED, hollow=True, r=2.2)
    c.text(CORNERS[0], "gate", pos="below left", size="footnotesize", gap=3)
    c.label((30, 30), f"A = {AREA:.0f}\\ \\mathrm{{m^2}}", pos="center")
    c.segment((81.6, 41), (84, 60), color="muted", width=style.CONSTR)
    c.label((84, 60), f"{AREA_NEW - AREA:.0f}\\ \\mathrm{{m^2}}", pos="above", color="accent", gap=2)
