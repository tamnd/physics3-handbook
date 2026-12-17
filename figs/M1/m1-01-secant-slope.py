"""M1, Chapter 1, fig:secant-slope. The average velocity over an interval is the slope of the secant line.

The falling ball of the opening, d = g t^2 / 2 with g = 9.81 m/s^2. Between t1 = 0.10 s and t2 = 0.40 s the ball
falls from 0.049 m to 0.785 m, so the average velocity is 0.736 m / 0.30 s = 2.45 m/s.
"""

from _m1_01 import G_MODEL, Frame

from phb.figlib import WIDE, figure, style


def d(t):
    return G_MODEL * t * t / 2


T1, T2 = 0.10, 0.40
VBAR = (d(T2) - d(T1)) / (T2 - T1)
assert abs(VBAR - 2.4525) < 1e-9

ALT = ("A curve of distance against time that bends upward. Two points on it at 0.1 and 0.4 seconds are joined by a "
       "straight coloured line. A horizontal leg marks the time interval and a vertical leg marks the change of "
       "distance.")


@figure("m1-01-secant-slope", size=(WIDE, 2.5), alt=ALT)
def secant(c):
    f = Frame(c, (0, 0.5), (0, 1.15), (0, 0, 8.5, 5.0))
    f.axes(ylabel="d\\,(\\mathrm{m})", xticks=[0.1, 0.2, 0.3, 0.4], yticks=[0.25, 0.5, 0.75, 1.0])
    c.curve(f.fn(d, 0, 0.48), color="ink")
    p, q = f(T1, d(T1)), f(T2, d(T2))
    c.segment(f(T1 - 0.05, d(T1) - 0.05 * VBAR), f(T2 + 0.05, d(T2) + 0.05 * VBAR), color="accent",
              width=style.CURVE)
    c.helper(p, f(T2, d(T1)))
    c.helper(f(T2, d(T1)), q)
    c.label(f((T1 + T2) / 2, d(T1)), "\\Delta t", pos="above", size="footnotesize")
    c.label(f(T2, (d(T1) + d(T2)) / 2), "\\Delta d", pos="right", size="footnotesize")
    c.point(p, label="P", pos="above left")
    c.point(q, label="Q", pos="above left")
