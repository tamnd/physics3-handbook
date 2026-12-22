"""F1, Chapter 5, fig:bpi-trinity-loglog. The radius of the Trinity fireball against the time, on log-log axes, from
Table 1 of Taylor (1950) (data/F1/taylor-trinity). The first point, at 0.10 ms, is hollow: it lies below the range of
Taylor's fit. The line has the slope 2/5 of the blast-wave law, R = (E t^2/rho0)^(1/5), with the energy of the
geometric mean of the other 24 points.
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame
from _f1_05 import E_MEAN, RHO0, TRINITY

XR, YR = (0.05, 100), (8, 300)


def law(t_ms):
    return (E_MEAN * (t_ms * 1e-3) ** 2 / RHO0) ** 0.2


ALT = ("A graph on log axes of the radius R in metres, from 8 to 300 up, against the time t in milliseconds, from "
       "0.05 to 100 across. Twenty-five dots rise from the lower left to the upper right: one hollow dot at 0.1 ms "
       "and 11 m, then a close group of thirteen dots from 0.24 to 1.9 ms, six dots from 3 to 5 ms, and five dots "
       "from 15 to 62 ms up to 185 m. A straight line in the accent, marked slope 2/5, runs through the dots from "
       "0.2 ms to 70 ms. The hollow dot lies well below the line.")


@figure("f1-05-trinity-loglog", size=(FULL, 2.8), alt=ALT)
def trinity_loglog(c):
    f = Frame(c, XR, YR, (0, 0, 4.3, 2.2), logx=True, logy=True)
    f.axes(xlabel=r"$t$ (ms)", ylabel=r"$R$ (m)", xticks=[0.1, 1, 10, 100], yticks=[10, 30, 100, 300],
           xticklabels=["0.1", "1", "10", "100"], yticklabels=["10", "30", "100", "300"])
    c.path([f(0.2, law(0.2)), f(70, law(70))], color="accent", width=1.0)
    c.text(f(5, law(5)), "slope 2/5", pos="above left", gap=8, color="accent")
    for i, (t, r) in enumerate(TRINITY):
        f.mark(t * 1e3, r, color="ink", hollow=(i == 0), r=2.0)
