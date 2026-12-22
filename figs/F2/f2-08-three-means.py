"""F2, Chapter 8, fig:cmb-three-means. Three values of g, their weighted mean and their plain mean (ex:cmb-three).

The three values X3 of _f2_08 with bars of one standard uncertainty U3, one row each, on an axis of g in m/s^2: the
phone pendulum, the classmate's pendulum (simulated) and the phone at rest (simulated). The shaded band is the
weighted mean WM3 +- UWM3, and the dashed line the plain mean PM3. The asserts check the printed numbers and that
every bar lies inside the frame.
"""

from _f2_08 import PM3, U3, UWM3, WM3, X3

from phb.figlib import figure, style
from phb.figlib import physics as ph

LABS = [f"{x:.4f}" for x in X3] + [f"{WM3:.4f}", f"{UWM3:.4f}", f"{PM3:.4f}"]
assert LABS == ["9.8085", "9.8160", "9.7790", "9.8118", "0.0091", "9.8012"]
X0, X1 = 9.735, 9.855
assert all(X0 < x - u and x + u < X1 for x, u in zip(X3, U3))
NAMES = (r"\text{phone pendulum}", r"\text{classmate (simulated)}", r"\text{phone at rest (simulated)}")
ROWS = (2.5, 1.5, 0.5)

ALT = ("An axis of g in m/s^2 from 9.735 to 9.855 and three rows, each with a dot and a horizontal error bar: phone "
       "pendulum, 9.8085; classmate, simulated, 9.8160; and phone at rest, simulated, 9.7790, whose bar is the "
       "longest. A shaded vertical band from 9.8027 to 9.8209 is labelled weighted mean, and a dashed vertical line "
       "at 9.8012 is labelled plain mean.")


@figure("f2-08-three-means", size=(4.9, 2.3), alt=ALT)
def three_means(c):
    f = ph.Frame(c, (X0, X1), (0, 3.7), box=(0, 0, 3.2, 1.9))
    c.region([f(WM3 - UWM3, 0), f(WM3 + UWM3, 0), f(WM3 + UWM3, 3.5), f(WM3 - UWM3, 3.5)], color="accent", k=0.8)
    c.label(f(WM3 + UWM3, 3.5), rf"\text{{weighted mean}}\ {WM3:.4f} \pm {UWM3:.4f}", pos="above left", gap=2,
            color="accent")
    c.segment(f(PM3, 0), f(PM3, 3.0), color="ink", width=style.CTRL, dash="dashed")
    c.label(f(PM3, 3.0), rf"\text{{plain mean}}\ {PM3:.4f}", pos="above left", gap=2)
    c.path([f(X0, 0), f(X1, 0) + (0.1, 0)], color="ink", width=style.AXIS, arrow="->")
    for t in (9.74, 9.76, 9.78, 9.80, 9.82, 9.84):
        c.tick(f(t, 0), (0, 1))
        c.label(f(t, 0), f"{t:.2f}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(f(X1, 0) + (0.1, 0), ph.quantity("g", "m/s^2"), pos="right", gap=3)
    for x, u, y, name in zip(X3, U3, ROWS, NAMES, strict=True):
        f.errorbars([x], [y], xerr=[u], color="ink", r=1.8)
        c.label(f(X0, y), name, pos="left", gap=4)
        c.label(f(x + u, y), f"{x:.4f}", pos="right", gap=4)
