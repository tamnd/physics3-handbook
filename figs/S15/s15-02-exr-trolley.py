"""S15, Chapter 2, fig:wrk-exr-trolley (exr:wrk-trolley). The force of the hands on the trolley along the motion
against the distance (TR_* of _s15_02c.py): 30 N from 0 to 4.0 m, straight down to zero at 5.0 m, then -20 N from
5.0 m to 7.0 m, where the worker pulls back. The distance axis is at F = 0, so the last part lies below it. The tick
number 5 is left out, since the step down at 5.0 m runs through its place; the grid line marks it. No shading (the
reader finds 120 + 15 - 40 = 95 J).
"""

from _s15_02c import TR_PTS, TR_W

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert TR_PTS == [(0.0, 30.0), (4.0, 30.0), (5.0, 0.0), (5.0, -20.0), (7.0, -20.0)] and TR_W == 95.0

ALT = ("A graph of the force F in newtons, from minus 30 to 40, against the distance in metres, from 0 to 7. The "
       "distance axis is at zero force. The line runs level at 30 newtons from 0 to 4 metres, falls straight to zero "
       "at 5 metres, drops to minus 20 newtons, and runs level below the axis to 7 metres, where it ends.")


@figure("s15-02-exr-trolley", size=(3.4, 2.2), aspect="auto", alt=ALT)
def trolley(c):
    f = ph.Frame(c, (0, 7.5), (-30, 40), box=(0, 0, 2.6, 1.7))
    f.axes(r"\text{distance}", "F", "m", "N", xticks=list(range(8)), yticks=[-30, -20, -10, 0, 10, 20, 30, 40],
           xticklabels=["", "1", "2", "3", "4", "", "6", "7"],
           yticklabels=["", "-20", "", "0", "", "20", "", "40"], xat=0, over=(0.12, 0.1))
    c.path([f(x, y) for x, y in TR_PTS], color="ink", width=style.CURVE)
