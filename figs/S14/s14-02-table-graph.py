"""S14, Chapter 2, fig:vel-table-graph. The table of positions of the walker (WALK_T, WALK_X in _s14_02a.py, made-up
readings) and its position-time graph. The origin is at the door, so the first two positions are negative; the points
lie on a straight line that crosses the time axis at 3.75 s, when the walker passes the door (ex:vel-read-graph).
"""

from _s14_02a import WALK_T, WALK_V, WALK_X

from phb.figlib import figure, style
from phb.figlib import physics as ph

T_DOOR = 3.0 / WALK_V
assert abs(T_DOOR - 3.75) < 1e-12

ALT = ("Left: a table with two columns, t in seconds and x in metres, and five rows: 0 and -3.0, 2 and -1.4, 4 and "
       "0.2, 6 and 1.8, 8 and 3.4. Right: a graph of position x from -4 to 4 metres against time t from 0 to 9 "
       "seconds, with a light grid and the time axis at x = 0. The five points of the table lie on a straight rising "
       "line that crosses the time axis between 2 and 4 seconds.")

ROW, COL = 0.62, 1.0


@figure("s14-02-table-graph", size=(5.2, 2.6), aspect="auto", alt=ALT)
def table_graph(c):
    top = 3.4
    for j, head in enumerate((r"t\ (\mathrm{s})", r"x\ (\mathrm{m})")):
        c.label((0.5 + j * COL, top - ROW / 2), head, pos="center")
    for i, (t, x) in enumerate(zip(WALK_T, WALK_X)):
        y = top - (i + 1.5) * ROW
        c.label((0.5, y), f"{t}", pos="center")
        c.label((0.5 + COL, y), f"{x:.1f}", pos="center")
    rows = len(WALK_T) + 1
    for i in range(rows + 1):
        c.path([(0, top - i * ROW), (2 * COL, top - i * ROW)], color="ink" if i < 2 or i == rows else "muted",
               width=style.CONSTR)
    for j in range(3):
        c.path([(j * COL, top), (j * COL, top - rows * ROW)], color="ink" if j != 1 else "muted", width=style.CONSTR)
    f = ph.Frame(c, (0, 9), (-4, 4), box=(3.3, -0.3, 8.3, 3.4))
    f.axes("t", "x", "s", "m", xticks=range(1, 10), yticks=range(-4, 5), xat=0.0)
    f.curve(lambda t: -3.0 + WALK_V * t, 0, 8.5, color="accent", width=style.CONSTR)
    for t, x in zip(WALK_T, WALK_X):
        f.point(t, x, r=2.2)
