"""S14, Chapter 5, fig:tdm-exr-swim (exr:tdm-swim-plan). A river 80 m wide with a current of 0.6 m/s, seen from above
(SWIM of _s14_05a, made up). A swimmer at S, 1.0 m/s relative to the water, wants to reach the jetty J straight across.
Plan 1 points up the river (the open arrow is a sketch, not the worked direction); plan 2 points straight across and
then walks back along the bank at 1.5 m/s. The times, 100 s and 112 s, are the answer and are not drawn.
"""

from _s14_05a import open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

W = 1.6                    # the width of the river in the drawing, in (80 m)
X = 1.3

ALT = ("A river seen from above between two straight banks, the water flowing to the right. A dimension line across "
       "the river is marked 80 m. A point S on the lower bank and a jetty J on the upper bank, straight across. "
       "From S two open arrows of the same length: one points up and to the left, marked plan 1, and one points "
       "straight up, marked plan 2. An open arrow in the water points to the right, marked current 0.6 m/s.")


@figure("s14-05-exr-swim", size=(4.6, 2.2), alt=ALT)
def swim(c):
    c.region([(-0.3, 0.0), (3.0, 0.0), (3.0, W), (-0.3, W)], color="muted", k=0.85)
    for y in (0.0, W):
        c.path([(-0.3, y), (3.0, y)], color="ink", width=style.VECTOR)
    ph.dimension(c, (-0.1, 0.0), (-0.1, W), r"80\,\mathrm{m}")
    c.point((X, 0.0))
    c.label((X, 0.0), "S", pos="below", gap=3)
    c.rounded_rect(X - 0.1, W, X + 0.1, W + 0.12, 0.02, color="ink", width=style.CTRL, fill="muted!50")
    c.label((X, W + 0.12), "J", pos="above", gap=2)
    open_arrow(c, (X, 0.05), (X - 0.35, 0.05 + 0.6), color="ink", w=0.03, head=0.12)
    c.text((X - 0.35, 0.65), "plan 1", pos="left")
    open_arrow(c, (X + 0.03, 0.05), (X + 0.03, 0.05 + 0.69), color="ink", w=0.03, head=0.12)
    c.text((X + 0.08, 0.74), "plan 2", pos="right")
    open_arrow(c, (2.1, 1.1), (2.6, 1.1), color="ink", w=0.03, head=0.12)
    c.text((2.35, 1.17), "current", pos="above")
    c.label((2.35, 1.03), r"0.6\,\mathrm{m/s}", pos="below", gap=2)
