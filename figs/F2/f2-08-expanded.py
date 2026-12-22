"""F2, Chapter 8, fig:cmb-expanded. Four values of g, as stated and expanded by the Birge ratio (ex:cmb-far-off).

The four values X4 of _f2_08, one row each, with bars of one standard uncertainty U4 on an axis of g in m/s^2: the
phone pendulum, the classmate's pendulum, the phone at rest and the falling ball, all but the first simulated.
(a) As stated: the band of the weighted mean WM4 +- UWM4 and a dashed line at the weighted mean WM3 of the first three.
(b) Every bar multiplied by RB4: the band WM4 +- UWM4_EXP. The asserts check the printed numbers and that every bar
lies inside the frame.
"""

from _f2_08 import RB4, U4, UWM4, UWM4_EXP, WM3, WM4, X4

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LABS = (f"{X4[3]:.4f}", f"{WM4:.4f}", f"{UWM4:.4f}", f"{WM3:.4f}", f"{RB4:.2f}", f"{UWM4_EXP:.4f}")
assert LABS == ("9.6905", "9.8009", "0.0087", "9.8118", "2.38", "0.0207")
assert abs(UWM4_EXP - RB4 * UWM4) < 1e-15
X0, X1 = 9.60, 9.90
assert all(X0 < x - RB4 * u and x + RB4 * u < X1 for x, u in zip(X4, U4))
NAMES = (r"\text{phone pendulum}", r"\text{classmate (simulated)}", r"\text{phone at rest (simulated)}",
         r"\text{falling ball (simulated)}")
ROWS = (3.5, 2.5, 1.5, 0.5)

ALT = ("Two panels, one above the other, each with an axis of g in m/s^2 from 9.60 to 9.90 and four rows with a dot "
       "and a horizontal error bar: phone pendulum near 9.81; classmate, simulated, near 9.82; phone at rest, "
       "simulated, near 9.78; and falling ball, simulated, at 9.6905, well to the left of the others. (a) As stated: "
       "a shaded band at 9.8009 plus or minus 0.0087, labelled weighted mean, and a dashed line at 9.8118, labelled "
       "mean of three. The bar of the falling ball ends far short of the band. (b) Expanded by 2.38: every "
       "bar is 2.38 times as long, and the band at 9.8009 is wider, plus or minus 0.0207. The bar of the falling ball "
       "now overlaps the bar of the phone at rest.")


def panel(c, k, um, dashed):
    f = ph.Frame(c, (X0, X1), (0, 4.4), box=(0, 0, 3.9, 1.3))
    c.region([f(WM4 - um, 0), f(WM4 + um, 0), f(WM4 + um, 4.1), f(WM4 - um, 4.1)], color="accent", k=0.8)
    c.label(f(WM4 - um, 4.1), rf"\text{{weighted mean}}\ {WM4:.4f} \pm {um:.4f}", pos="above left", gap=2,
            color="accent")
    if dashed:
        c.segment(f(WM3, 0), f(WM3, 4.1), color="ink", width=style.CTRL, dash="dashed")
        c.label(f(WM3, 4.1), rf"\text{{mean of three}}\ {WM3:.4f}", pos="above right", gap=2)
    c.path([f(X0, 0), f(X1, 0) + (0.1, 0)], color="ink", width=style.AXIS, arrow="->")
    for t in (9.60, 9.65, 9.70, 9.75, 9.80, 9.85, 9.90):
        c.tick(f(t, 0), (0, 1))
        c.label(f(t, 0), f"{t:.2f}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(f(X1, 0) + (0.1, 0), ph.quantity("g", "m/s^2"), pos="right", gap=3)
    for i, (x, u, y, name) in enumerate(zip(X4, U4, ROWS, NAMES, strict=True)):
        f.errorbars([x], [y], xerr=[k * u], color="accent" if i == 3 else "ink", r=1.7)
        c.label(f(X0, y), name, pos="left", gap=4)


@figure("f2-08-expanded", size=(FULL, 3.4), panels=2, cols=1, share=False, alt=ALT)
def expanded(a, b):
    panel(a, 1.0, UWM4, True)
    a.caption = "as stated"
    panel(b, RB4, UWM4_EXP, False)
    b.caption = rf"every bar expanded by {RB4:.2f}"
