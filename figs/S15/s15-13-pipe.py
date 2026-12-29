"""S15, Chapter 13, fig:flu-pipe (sec:flu-continuity, ex:flu-pipe), the still of the moving figure flu-pipe. A level
pipe narrows from 2.0 cm to 1.0 cm across, with water at 0.50 m/s in the wide part and 2.0 m/s in the narrow part
(PIPE_* of _s15_13b.py). An open tube stands on each part; the water stands PIPE_TUBE1 = 0.30 m above the axis in
the first tube and 19 cm lower in the second (sec:flu-bernoulli). The widths of the pipe are not to scale; the
heights in the tubes are to scale with each other. An arrow in each part, its length in proportion to the speed.
"""

from _s15_13b import PIPE_COL, PIPE_TUBE1, PIPE_TUBE2, PIPE_V1, PIPE_V2

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (f"{PIPE_V1:.2f}", f"{PIPE_V2:.1f}", f"{PIPE_COL * 100:.0f}") == ("0.50", "2.0", "19")

K = 4.0                       # units of the drawing for each metre of water in the tubes
R1, R2 = 0.30, 0.15           # half the widths of the pipe in the drawing (2 to 1, as the diameters)
X0, XA, XB, X1 = -0.2, 1.9, 2.4, 4.5    # the ends of the pipe and of the taper
T1, T2 = 0.85, 3.45           # the tubes
TW = 0.07                     # half the width of a tube
TOP = 1.45                    # the open top of the tubes
VA = 0.6                      # units of the drawing for each m/s, for the arrows
WATER = "series1!18"

ALT = ("A level pipe, filled with water, is wide on the left and narrows to half the width on the right. Under the "
       "wide part: d 1 equals 2.0 cm and v 1 equals 0.50 m/s. Under the narrow part: d 2 equals 1.0 cm and v 2 "
       "equals 2.0 m/s. A short arrow points right in the wide part and an arrow four times as long points right in "
       "the narrow part. An open vertical tube stands on each part. The water stands high in the tube over the wide "
       "part and lower in the tube over the narrow part; a dashed line and a double arrow mark the difference, 19 cm.")


@figure("s15-13-pipe", size=(4.6, 2.1), alt=ALT)
def pipe_fig(c):
    h1, h2 = K * PIPE_TUBE1, K * PIPE_TUBE2
    inside = [(X0, R1), (XA, R1), (XB, R2), (X1, R2), (X1, -R2), (XB, -R2), (XA, -R1), (X0, -R1)]
    c.path(inside, color=None, closed=True, fill=WATER)
    for t, r, h in ((T1, R1, h1), (T2, R2, h2)):
        c.path([(t - TW, r), (t + TW, r), (t + TW, h), (t - TW, h)], color=None, closed=True, fill=WATER)
        c.path([(t - TW, r), (t - TW, TOP)], color="ink", width=style.CTRL)
        c.path([(t + TW, r), (t + TW, TOP)], color="ink", width=style.CTRL)
        c.path([(t - TW, h), (t + TW, h)], color="series1", width=style.CTRL)
    c.path([(X0, R1), (T1 - TW, R1)], color="ink", width=style.CURVE)
    c.path([(T1 + TW, R1), (XA, R1), (XB, R2), (T2 - TW, R2)], color="ink", width=style.CURVE)
    c.path([(T2 + TW, R2), (X1, R2)], color="ink", width=style.CURVE)
    c.path([(X0, -R1), (XA, -R1), (XB, -R2), (X1, -R2)], color="ink", width=style.CURVE)
    c.arrow((0.7 - VA * PIPE_V1 / 2, 0.0), (0.7 + VA * PIPE_V1 / 2, 0.0), color="ink", width=style.VECTOR)
    c.arrow((3.45 - VA * PIPE_V2 / 2, 0.0), (3.45 + VA * PIPE_V2 / 2, 0.0), color="ink", width=style.VECTOR)
    c.label((0.85, -R1 - 0.05), r"d_1 = 2.0\,\mathrm{cm}", pos="below", gap=2)
    c.label((0.85, -R1 - 0.33), r"v_1 = 0.50\,\mathrm{m/s}", pos="below", gap=2)
    c.label((3.45, -R1 - 0.05), r"d_2 = 1.0\,\mathrm{cm}", pos="below", gap=2)
    c.label((3.45, -R1 - 0.33), r"v_2 = 2.0\,\mathrm{m/s}", pos="below", gap=2)
    c.path([(T1 + TW, h1), (T2 + 0.45, h1)], color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(c, (T2 + 0.35, h1), (T2 + 0.35, h2), r"19\,\mathrm{cm}", offset=0.0)
    c.view(-0.35, 4.75, -1.0, 1.65)
