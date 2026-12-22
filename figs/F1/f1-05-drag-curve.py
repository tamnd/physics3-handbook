"""F1, Chapter 5, fig:bpi-drag-curve. The drag coefficient of a smooth sphere against the Reynolds number, on log-log
axes from Re = 0.1 to 10^6, from the fit of Morrison (2016). The dashed line is the law of Stokes, C_D = 24/Re, for
slow flow. One point marks the ball of 0.10 m at 15 m/s in air, which has the same Re as the same ball at 1.0 m/s in
water.
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame, log_ticks
from _f1_05 import RE_BALL, morrison_cd

XR, YR = (0.1, 1e6), (0.05, 1000)
RES = [10 ** (-1 + 7 * i / 280) for i in range(281)]

ALT = ("A graph on log axes of the drag coefficient C D, from 0.05 to 1000 up, against the Reynolds number Re, from "
       "0.1 to 10 to the 6 across. A curve in the accent falls steeply from the upper left, follows a dashed black "
       "line marked Stokes, 24 over Re, up to about Re = 1, then bends and flattens near 0.4 to 0.5 between 1000 "
       "and a few hundred thousand. Near the right end it drops to about 0.1, and the words drag crisis stand to the "
       "left of the drop, under the flat part. A dot on the flat part near Re = 10 to the 5 is marked ball in air or "
       "in water.")


@figure("f1-05-drag-curve", size=(FULL, 2.8), alt=ALT)
def drag_curve(c):
    f = Frame(c, XR, YR, (0, 0, 4.3, 2.2), logx=True, logy=True)
    xt, xl = log_ticks(-1, 6)
    f.axes(xlabel=r"$\mathrm{Re}$", ylabel=r"$C_\mathrm{D}$", xticks=xt, yticks=[0.1, 1, 10, 100, 1000],
           xticklabels=xl, yticklabels=["0.1", "1", "10", "100", "1000"])
    c.path([f(0.1, 240), f(100, 0.24)], color="ink", width=0.8, dash="dashed")
    c.path([f(r, morrison_cd(r)) for r in RES], color="accent", width=1.2)
    c.text(f(2, 25), r"Stokes, $24/\mathrm{Re}$", pos="right", gap=4)
    c.text(f(1.5e5, 0.2), "drag crisis", pos="left", gap=4)
    f.mark(RE_BALL, morrison_cd(RE_BALL), color="ink", r=2.2)
    c.text(f(RE_BALL, morrison_cd(RE_BALL)), "ball in air or in water", pos="above", gap=6)
