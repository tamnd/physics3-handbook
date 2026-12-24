"""S15, Chapter 2, fig:wrk-ex-spring (ex:wrk-spring). The pull of the hand on a spring of k = 200 N/m against the
extension, F = k x, from 0 to 0.20 m. The triangle from 0 to 0.10 m (up to 20 N) has the area 1.0 J; the trapezoid
from 0.10 m to 0.20 m (from 20 N to 40 N) has the area 3.0 J (SPRING_* of _s15_02a.py).
"""

from _s15_02a import SPRING_K, SPRING_W1, SPRING_W12, SPRING_X1, SPRING_X2

from phb.figlib import figure, style
from phb.figlib import physics as ph


F1, F2 = SPRING_K * SPRING_X1, SPRING_K * SPRING_X2
assert f"{F1:.0f}" == "20" and f"{F2:.0f}" == "40"
assert f"{SPRING_W1:.1f}" == "1.0" and f"{SPRING_W12:.1f}" == "3.0"

ALT = ("A graph of the pull F in newtons, from 0 to 40, against the extension x in metres, from 0 to 0.20. A straight "
       "line rises from the origin to 40 newtons at 0.20 metres, marked F = k x. Dashed lines mark 20 newtons at "
       "0.10 metres, and 0.20 metres. The triangle under the line from 0 to 0.10 metres is shaded and marked 1.0 J. "
       "The trapezoid from 0.10 to 0.20 metres is shaded in a second colour and marked 3.0 J.")


@figure("s15-02-ex-spring", size=(4.4, 2.3), aspect="auto", alt=ALT)
def ex_spring(c):
    f = ph.Frame(c, (0, 0.22), (0, 45))
    f.axes("x", "F", "m", "N", xticks=[0, 0.05, 0.10, 0.15, 0.20], yticks=[0, 10, 20, 30, 40], over=(0.012, 4))
    c.region([f(0, 0), f(SPRING_X1, 0), f(SPRING_X1, F1)], color="series1", k=style.REGION_STRONG)
    c.region([f(SPRING_X1, 0), f(SPRING_X2, 0), f(SPRING_X2, F2), f(SPRING_X1, F1)], color="series2",
             k=style.REGION_STRONG)
    c.path([f(0, 0), f(SPRING_X2, F2)], color="ink", width=style.CURVE)
    c.path([f(0, F1), f(SPRING_X1, F1)], color="muted", width=style.CTRL, dash="dashed")
    c.path([f(SPRING_X1, 0), f(SPRING_X1, F1)], color="muted", width=style.CTRL, dash="dashed")
    c.path([f(SPRING_X2, 0), f(SPRING_X2, F2)], color="muted", width=style.CTRL, dash="dashed")
    c.label(f(0.15, 32), "F = k x", pos="above left")
    c.label(f(0.072, 5.5), r"1.0\,\mathrm{J}", pos="center")
    c.label(f(0.152, 14), r"3.0\,\mathrm{J}", pos="center")
