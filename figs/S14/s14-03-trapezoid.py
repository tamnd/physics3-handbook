"""S14, Chapter 3, fig:acc-trapezoid. (a) The area under a constant acceleration, v0 = 4 m/s and a = 2 m/s^2 for
6 s (_s14_03a.TRAP): the trapezoid splits into a rectangle v0 t = 24 m and a triangle (1/2) a t^2 = 36 m, 60 m in
all. (b) The position-time graph of the same motion, x = 4 t + t^2 (x = 0 at t = 0), which reaches 60 m at 6 s.
"""

from _s14_03a import TRAP_A, TRAP_RECT, TRAP_T, TRAP_TRI, TRAP_V, TRAP_V0

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert TRAP_V0 * TRAP_T + 0.5 * TRAP_A * TRAP_T ** 2 == TRAP_RECT + TRAP_TRI == 60.0

ALT = ("Two graphs side by side. Left: velocity v from 0 to 20 m/s against time t from 0 to 6 s. A straight line "
       "rises from v0 = 4 m/s at 0 s to v = 16 m/s at 6 s. The area under it is split by a horizontal line at 4 m/s "
       "into a rectangle at the bottom, marked 24 m, and a triangle above it, marked 36 m. Right: position x from 0 "
       "to 60 m against time t from 0 to 6 s, a curve that bends upward from 0 at 0 s to 60 m at 6 s.")


def x_of(t):
    return TRAP_V0 * t + 0.5 * TRAP_A * t * t


@figure("s14-03-trapezoid", size=(FULL, 2.2), panels=2, aspect="auto", alt=ALT)
def trapezoid(ca, cb):
    f = ph.Frame(ca, (0, 6.5), (0, 20), box=(0.0, 0.0, 2.0, 1.6))
    f.axes("t", "v", "s", "m/s", xticks=range(0, 7, 2), yticks=range(0, 21, 4))
    ca.region([f(0, 0), f(TRAP_T, 0), f(TRAP_T, TRAP_V0), f(0, TRAP_V0)], color="muted", k=0.75)
    ca.region([f(0, TRAP_V0), f(TRAP_T, TRAP_V0), f(TRAP_T, TRAP_V)], k=0.7)
    ca.path([f(0, TRAP_V0), f(TRAP_T, TRAP_V0)], color="ink", width=style.CTRL)
    ca.helper(f(TRAP_T, 0), f(TRAP_T, TRAP_V))
    f.curve(lambda t: TRAP_V0 + TRAP_A * t, 0, TRAP_T)
    ca.label(f(TRAP_T / 2, TRAP_V0 / 2), r"24\,\mathrm{m}", pos="center")
    ca.label(f(TRAP_T * 2 / 3, TRAP_V0 + (TRAP_V - TRAP_V0) / 3), r"36\,\mathrm{m}", pos="center")
    ca.label(f(0, TRAP_V0 + 2.4), "v_0", pos="right", gap=3)
    ca.label(f(TRAP_T, TRAP_V), "v", pos="right", gap=3)
    g = ph.Frame(cb, (0, 6.5), (0, 70), box=(0.0, 0.0, 2.0, 1.6))
    g.axes("t", "x", "s", "m", xticks=range(0, 7, 2), yticks=range(0, 71, 20))
    g.curve(x_of, 0, TRAP_T)
    g.point(TRAP_T, x_of(TRAP_T), r=2.2)
    cb.helper(g(0, 60), g(TRAP_T, 60))
