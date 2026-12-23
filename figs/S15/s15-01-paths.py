"""S15, Chapter 1, fig:fan-paths (sec:fan-launch-angle), the still of the moving figure fan-launch. The paths of a
launch from level ground at 20 m/s at 15, 30, 45, 60 and 75 degrees, no air, to scale (PATH_ANGLES of _s15_01b.py).
15 and 75 degrees land at 20.4 m, 30 and 60 degrees at 35.3 m, and 45 degrees goes furthest, 40.8 m. Each path is
marked with its angle above its top.
"""

from _s15_01b import KICK_V0, PATH_ANGLES, launch, path

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert [f"{launch(KICK_V0, t)[4]:.1f}" for t in PATH_ANGLES] == ["20.4", "35.3", "40.8", "35.3", "20.4"]

ALT = ("A graph to scale of height y in metres, from 0 to 20, against distance x in metres, from 0 to 45. Five "
       "curves leave the origin, each marked with its launch angle at its top. The curve marked 15 degrees is low and "
       "lands at about 20 m. The curve marked 75 degrees rises to about 19 m and lands at the same point. The curves "
       "marked 30 and 60 degrees both land at about 35 m, the second much higher. The curve marked 45 degrees lands "
       "furthest, at about 41 m.")


@figure("s15-01-paths", size=(5.1, 2.45), alt=ALT)
def paths(c):
    f = ph.Frame(c, (0, 45), (0, 20))
    f.axes("x", "y", "m", "m", xticks=[0, 10, 20, 30, 40], yticks=[0, 10, 20], over=(1.8, 1.5))
    for i, t in enumerate(PATH_ANGLES):
        col, dash = f"series{i + 1}", style.SERIES_DASH[i]
        p = path(KICK_V0, t)
        f.curve((p[:, 0], p[:, 1]), color=col, dash=dash)
        _, _, _, H, R = launch(KICK_V0, t)
        c.label((R / 2, H), rf"{t}^\circ", pos="above", gap=2.5, color=col)
