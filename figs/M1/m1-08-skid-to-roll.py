"""M1, Chapter 8, fig:skid-to-roll. The bowling ball of ex:bowling-ball: thrown at v_0 = 8.0 m/s without spin on a lane
with mu_k = 0.10. While it skids, v = v_0 - mu_k g t and omega R = (5/2) mu_k g t. They meet at
t_1 = 2 v_0/(7 mu_k g) = 2.33 s at v_1 = 5 v_0/7 = 5.71 m/s, and the ball rolls on at that speed."""

from _m1_08 import G, Frame

from phb.figlib import WIDE, figure

V0, MU = 8.0, 0.10
T1 = 2 * V0 / (7 * MU * G)
V1 = V0 - MU * G * T1
assert abs(T1 - 2.330) < 1e-3 and abs(V1 - 5 * V0 / 7) < 1e-12 and abs(2.5 * MU * G * T1 - V1) < 1e-12

ALT = ("A graph of speed in metres per second against time in seconds, from 0 to 4 s. The speed v of the centre of "
       "the ball starts at 8 and falls on a straight line. The speed omega R of the rim about the centre starts at "
       "zero and rises on a steeper straight line. The two lines meet at t 1, 2.33 s, at 5.7 metres per second. "
       "After that one flat line at 5.7 shows that the ball rolls without slipping.")


def v(t):
    return V0 - MU * G * t if t < T1 else V1


def wr(t):
    return 2.5 * MU * G * t if t < T1 else V1


@figure("m1-08-skid-to-roll", size=(WIDE, 2.2), alt=ALT)
def skid(c):
    f = Frame(c, (0, 4), (0, 9), (0, 0, 5.4, 2.9))
    f.axes(xlabel=r"t\ (\mathrm{s})", ylabel=r"\mathrm{speed}\ (\mathrm{m/s})", xticks=(1, 2, 3, 4),
           yticks=(2, 4, 6, 8))
    c.curve(f.fn(v, 0, T1, n=50), color="series1")
    c.curve(f.fn(wr, 0, T1, n=50), color="series2", dash="dashed")
    c.curve([f(T1, V1), f(4, V1)], color="ink")
    c.label(f(0.5, v(0.5)), "v", pos="above right", color="series1")
    c.label(f(1.0, wr(1.0)), r"\omega R", pos="below right", color="series2")
    c.helper(f(T1, 0), f(T1, V1))
    c.label(f(T1, 0), "t_1", pos="above right")
    c.point(f(T1, V1), color="ink")
    c.label(f(3.2, V1), r"\tfrac57 v_0", pos="above")
    c.text(f(3.2, V1 - 1.2), "rolls", pos="center")
    c.text(f(1.0, 8.4), "skids", pos="center")
