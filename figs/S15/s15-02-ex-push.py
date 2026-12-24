"""S15, Chapter 2, fig:wrk-ex-push (ex:wrk-push). The push on the trolley against the distance: it grows steadily from
0 to 40 N over the first 0.50 m, then stays at 40 N up to 2.00 m. The triangle under the first part has the area
10 J, the rectangle under the second part 60 J, so the work is 70 J (PUSH_* of _s15_02a.py).
"""

from _s15_02a import PUSH_F, PUSH_W, PUSH_X1, PUSH_X2

from phb.figlib import figure, style
from phb.figlib import physics as ph


W_TRI = 0.5 * PUSH_X1 * PUSH_F
W_RECT = (PUSH_X2 - PUSH_X1) * PUSH_F
assert f"{W_TRI:.0f}" == "10" and f"{W_RECT:.0f}" == "60" and f"{PUSH_W:.0f}" == "70"

ALT = ("A graph of the push F in newtons, from 0 to 40, against the distance in metres, from 0 to 2. The line rises "
       "straight from 0 at the origin to 40 newtons at 0.5 metres, then runs level at 40 newtons to 2 metres. "
       "The triangle under the rising part is shaded and marked 10 J. The rectangle under the level part is shaded "
       "in a second colour and marked 60 J.")


@figure("s15-02-ex-push", size=(4.4, 2.3), aspect="auto", alt=ALT)
def ex_push(c):
    f = ph.Frame(c, (0, 2.2), (0, 50))
    f.axes(r"\text{distance}", "F", "m", "N", xticks=[0, 0.5, 1.0, 1.5, 2.0], yticks=[0, 10, 20, 30, 40],
           over=(0.12, 4))
    c.region([f(0, 0), f(PUSH_X1, 0), f(PUSH_X1, PUSH_F)], color="series1", k=style.REGION_STRONG)
    c.region([f(PUSH_X1, 0), f(PUSH_X2, 0), f(PUSH_X2, PUSH_F), f(PUSH_X1, PUSH_F)], color="series2",
             k=style.REGION_STRONG)
    c.path([f(0, 0), f(PUSH_X1, PUSH_F), f(PUSH_X2, PUSH_F)], color="ink", width=style.CURVE)
    c.path([f(PUSH_X2, 0), f(PUSH_X2, PUSH_F)], color="muted", width=style.CTRL, dash="dashed")
    c.label(f(0.33, 11), r"10\,\mathrm{J}", pos="center")
    c.label(f(1.25, 20), r"60\,\mathrm{J}", pos="center")
