"""F4, Chapter 13, fig:var-times. Four tracks from the start to the end of the opening, and a bead on each.

(a) To scale in metres, the depth downward: the ramp (ink, solid), the drop of 1.0 m with a level run (ink, dashed),
the arc of the circle of radius 1.25 m (ink, dotted) and the cycloid (accent), with the sliding times 1.010, 0.903,
0.830 and 0.806 s. (b) The distance along, x, against the time for a bead on each, from adding up ds/v along dense
points of the track (_f4_13.walk). The ramp leads the cycloid until 0.30 s; the bead on the drop stays at x = 0
until 0.452 s, when it reaches the bottom.
"""

import numpy as np
from _f4_13 import H, T_CYC, T_DROP, T_RAMP, X, dense_circle, dense_cycloid, dense_drop, dense_ramp, walk

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TRACKS = [dense_ramp(), dense_drop(), dense_circle(), dense_cycloid()]
LOOK = [("ink", "solid"), ("ink", "dashed"), ("ink", "dotted"), ("accent", "solid")]
TIMES = [walk(x, y) for x, y in TRACKS]
ENDS = [t[-1] for t in TIMES]
assert [round(t, 3) for t in ENDS] == [1.010, 0.903, 0.830, 0.806]
assert abs(ENDS[0] - T_RAMP) < 1e-3 and abs(ENDS[1] - T_DROP) < 1e-3 and abs(ENDS[3] - T_CYC) < 2e-4
x_r = np.interp([0.25, 0.35], TIMES[0], TRACKS[0][0])
x_c = np.interp([0.25, 0.35], TIMES[3], TRACKS[3][0])
assert x_r[0] > x_c[0] and x_r[1] < x_c[1]
assert abs(np.interp(0.45, TIMES[1], TRACKS[1][0])) < 1e-9 and np.interp(0.46, TIMES[1], TRACKS[1][0]) > 0

ALT = ("(a) Four tracks from the start to the end, 2 metres along and 1 metre down: the straight ramp, 1.010 "
       "seconds; a drop straight down with a level run, 0.903 seconds; an arc of a circle that dips 25 centimetres "
       "below the end, 0.830 seconds; and the cycloid, 0.806 seconds. (b) A graph of the distance along against "
       "the time for a bead on each track. The ramp's curve leads at first, the cycloid's passes it near 0.3 "
       "seconds and reaches 2 metres first. The drop's curve stays at zero until 0.45 seconds, then rises in a "
       "straight line.")


@figure("f4-13-times", size=(FULL, 2.4), panels=2, ratios=(1.0, 1.1), share=False, alt=ALT)
def times(a, b):
    for (x, y), (col, dash) in zip(TRACKS, LOOK):
        a.path(np.stack([x[::20], -y[::20]], axis=1), color=col, dash=dash, width=style.CURVE)
    a.point((0, 0), r=2.0)
    a.point((X, -H), r=2.0)
    a.label((1.0, -0.5), f"{ENDS[0]:.3f}\\,\\mathrm{{s}}", pos=63, gap=3)
    a.label((0.0, -0.55), f"{ENDS[1]:.3f}\\,\\mathrm{{s}}", pos="left", gap=3)
    a.label((1.25, -1.25), f"{ENDS[2]:.3f}\\,\\mathrm{{s}}", pos="below", gap=3)
    a.label((0.78, -0.6), f"{ENDS[3]:.3f}\\,\\mathrm{{s}}", pos="center", color="accent")
    a.caption = "four tracks"

    f = ph.Frame(b, (0, 1.05), (0, 2.1), box=(0, 0, 2.6, 2.0))
    f.axes("t", "x", "s", "m", xticks=(0, 0.25, 0.5, 0.75, 1.0), yticks=(0, 1, 2))
    for (x, y), t, (col, dash) in zip(TRACKS, TIMES, LOOK):
        f.curve((t[::20], x[::20]), color=col, dash=dash, width=style.CURVE)
    b.caption = "distance along against time"
