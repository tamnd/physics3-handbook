"""S14, Chapter 2, fig:vel-exr-crossing. The position-time graphs of two walkers P and Q (exr:vel-crossing), made up.

P: x = 3 t, from 0 m to 30 m in 10 s (3.0 m/s). Q: x = 18 - 1.5 t, from 18 m to 3 m (-1.5 m/s). They cross at 4 s and
12 m. At 8 s, P is at 24 m and Q at 6 m.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph


def p_of(t):
    return 3.0 * t


def q_of(t):
    return 18.0 - 1.5 * t


assert p_of(4) == q_of(4) == 12

ALT = ("A graph of position x from 0 to 30 metres against time t from 0 to 10 seconds, with a light grid. Line P "
       "rises from 0 m at 0 s to 30 m at 10 s. Line Q falls from 18 m at 0 s to 3 m at 10 s. The two lines cross.")


@figure("s14-02-exr-crossing", size=(4.6, 2.4), aspect="auto", alt=ALT)
def crossing(c):
    f = ph.Frame(c, (0, 10), (0, 30))
    f.axes("t", "x", "s", "m", xticks=range(0, 11, 1), yticks=range(0, 31, 6))
    c.path([f(0, p_of(0)), f(10, p_of(10))], color="accent", width=style.CURVE)
    c.path([f(0, q_of(0)), f(10, q_of(10))], color="ink", width=style.CURVE)
    c.label(f(10, p_of(10)), r"\text{P}", pos="right", gap=3, color="accent")
    c.label(f(10, q_of(10)), r"\text{Q}", pos="right", gap=3)
