"""F5, Chapter 1, fig:gop-csv. The file written by fallcsv for a drop of 20 m with the step 0.1 s, plotted.

The 22 states of Path (_f5_01, the same numbers as the CSV), (a) heights and (b) velocities, against the exact
y = h - g t^2/2 and v = -g t (accent). At t = 2.0 s the dot lies g t dt/2 = 0.980665 m above the parabola; the
velocities v_n = -g t_n lie on the line.
"""

from _f5_01 import G, H, PATH01, T20

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert f"{G * 2.0 * 0.1 / 2:.2f}" == "0.98" and f"{PATH01[20][1] - (H - G * 2.0 ** 2 / 2):.6f}" == "0.980665"

ALT = ("(a) A graph of height against time from 0 to 2.2 s. Twenty-two dots, one every tenth of a second, run from 20 m "
       "down to just below the ground, close above a smooth curve that falls from 20 m to the ground at 2.02 s. "
       "(b) A graph of velocity against time. Twenty-two dots fall in a straight row from 0 to minus 20.6 m/s, all on a "
       "straight line that falls from 0.")


@figure("f5-01-csv", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def csv(a, b):
    ts = [s[0] for s in PATH01]
    f = ph.Frame(a, (0, 2.3), (-2, 22), box=(0, 0, 2.3, 1.7))
    f.axes("t", "y", "s", "m", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 5, 10, 15, 20], grid=False, xat=-2)
    a.segment(f(0, 0), f(2.3, 0), color="muted", width=style.CONSTR)
    f.curve(lambda t: H - G * t * t / 2, 0, 2.1, color="accent")
    for t, y, _ in PATH01:
        f.point(t, y, r=1.3)
    a.text(f(0.6, 8), "exact", pos="center", color="accent")
    a.caption = "height"

    g = ph.Frame(b, (0, 2.3), (-22, 2), box=(0, 0, 2.3, 1.7))
    g.axes("t", "v", "s", "m/s", xticks=[0, 0.5, 1, 1.5, 2], yticks=[-20, -15, -10, -5, 0], grid=False, xat=-22)
    g.curve(lambda t: -G * t, 0, 2.1, color="accent")
    for t, _, v in PATH01:
        g.point(t, v, r=1.3)
    b.text(g(0.6, -14), "exact", pos="center", color="accent")
    b.caption = "velocity"
    assert ts[-1] > T20
