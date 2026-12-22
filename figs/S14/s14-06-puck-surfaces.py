"""S14, Chapter 6, fig:fst-puck-surfaces. The same puck starts at PUCK_V = 2.0 m/s on sand, carpet and ice
(PUCK_SURF of _s14_06a) and stops after PUCK_D = 0.33 m, 0.67 m and 4.0 m (made-up decelerations; ex:fst-puck). Each
row: the floor of its kind, a faint puck at the start with an open arrow for its velocity, the puck where it stops,
and the distance. One unit for each metre.
"""

from _s14_06a import PUCK_D, PUCK_SURF, floor_strip, open_arrow, puck

from phb.figlib import figure, style
from phb.figlib import physics as ph

ROW = 0.62          # the distance between the rows
PW = 0.22           # the puck
END = 4.45          # the end of each floor

ALT = ("Three rows: sand, carpet and ice. In each row a faint puck at the start on the left has the same open "
       "velocity arrow, and a dark puck shows where it stops. On sand it stops after 0.33 m, on carpet after 0.67 m, "
       "and on ice after 4.0 m.")


@figure("s14-06-puck-surfaces", size=(5.2, 1.9), alt=ALT)
def surfaces(c):
    c.path([(0.0, 0.35), (0.0, -2 * ROW - 0.3)], color="muted", width=style.CONSTR, dash="dashed")
    for k, (name, _) in enumerate(PUCK_SURF):
        y = -k * ROW
        d = PUCK_D[name]
        floor_strip(c, -0.25, END, y, name)
        c.text((-0.35, y + 0.04), name, pos="left")
        puck(c, 0.0, y, w=PW, fill="muted!25")
        open_arrow(c, (-0.05, y + 0.2), (0.35, y + 0.2), w=0.022, head=0.1)
        puck(c, d, y, w=PW)
        text = f"{d:.2f}" if d < 1 else f"{d:.1f}"
        ph.dimension(c, (0.0, y - 0.12), (d, y - 0.12), offset=-0.1, ext=False)
        c.label((d, y - 0.22), rf"{text}\,\mathrm{{m}}", pos="right", gap=3)
