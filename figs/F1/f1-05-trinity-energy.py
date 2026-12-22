"""F1, Chapter 5, fig:bpi-trinity-energy. The energy of the Trinity test from each point of Taylor's table with the
constant 1 and rho0 = 1.2 kg/m^3, E = rho0 R^5/t^2, in kilotons of TNT, against the time on a log axis. The first
point is hollow. The dashed line is the geometric mean of the other 24 points. The dotted line is the estimate of
Taylor (1950), and the band is the yield of Selby and colleagues (2021) with its uncertainty.
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame
from _f1_05 import E_MEAN, E_PTS, KT, SELBY_ERR, SELBY_KT, TAYLOR_KT, TRINITY

XR, YR = (0.05, 100), (0, 30)

ALT = ("A graph of energy in kilotons, from 0 to 30 up, against time in milliseconds on a log axis, from 0.05 to 100 "
       "across. A hollow dot at 0.1 ms lies near 5. The other dots start near 15 at 0.24 ms, rise to about 22 between "
       "0.5 and 2 ms, and fall slowly to about 16 at 60 ms. A dashed line in the accent near 19.5, marked mean of 24 "
       "points, crosses the graph. A dotted black line near 17 is marked Taylor 1950. A shaded band from about 23 to "
       "27 is marked Selby and colleagues 2021.")


@figure("f1-05-trinity-energy", size=(FULL, 2.7), alt=ALT)
def trinity_energy(c):
    f = Frame(c, XR, YR, (0, 0, 4.3, 2.1), logx=True)
    f.axes(xlabel=r"$t$ (ms)", ylabel=r"$E$ (kt)", xticks=[0.1, 1, 10, 100], yticks=[0, 10, 20, 30],
           xticklabels=["0.1", "1", "10", "100"], yticklabels=["0", "10", "20", "30"])
    lo, hi = SELBY_KT - SELBY_ERR, SELBY_KT + SELBY_ERR
    c.region([f(XR[0], lo), f(XR[1], lo), f(XR[1], hi), f(XR[0], hi)], color="accent", k=0.8)
    c.text(f(0.06, hi), "Selby and colleagues 2021", pos="above right", gap=2)
    f.hline(TAYLOR_KT, color="ink", width=0.8, dash="dotted")
    c.text(f(5, TAYLOR_KT), "Taylor 1950", pos="below right", gap=3)
    f.hline(E_MEAN / KT, color="accent", width=1.0, dash="dashed")
    c.text(f(100, E_MEAN / KT), "mean of 24 points", pos="above left", gap=3, color="accent")
    for i, ((t, _), e) in enumerate(zip(TRINITY, E_PTS)):
        f.mark(t * 1e3, e / KT, color="ink", hollow=(i == 0), r=2.0)
