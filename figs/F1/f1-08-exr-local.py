"""F1, Chapter 8, fig:bio-exr-local. The local exponent of the parabola fitted to the 422 mammals of AnAge, the slope
b1 + 2 b2 log10(m/kg) of the curve on log-log axes, against the mass. The band is one standard uncertainty on each
side, from the covariance of b1 and b2. The dashed lines are 2/3 and 3/4.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame, log_ticks
from _f1_08 import local_exponent

XR, YR = (1e-3, 1e4), (0.4, 1.1)
MS = [10 ** (-3 + 0.05 * k) for k in range(141)]

ALT = ("A graph of the local exponent, from 0.4 to 1.1 up, against the mass m in kilograms on a log axis from 0.001 "
       "to 10 000 across. A straight line in the accent rises from about 0.50 at 0.001 kg to about 1.01 at 10 000 "
       "kg, inside a light band that is narrowest near 1 kg and widens at both ends. Two dashed grey lines mark 2/3 "
       "and 3/4; the line in the accent crosses them near 0.2 kg and 3 kg.")


@figure("f1-08-exr-local", size=(WIDE, 2.5), alt=ALT)
def exr_local(c):
    f = Frame(c, XR, YR, (0, 0, 3.3, 2.0), logx=True)
    xt, xl = log_ticks(-3, 4)
    f.axes(xlabel=r"$m$ (kg)", ylabel="local exponent", xticks=xt, yticks=[0.4, 0.6, 0.8, 1.0], xticklabels=xl,
           yticklabels=["0.4", "0.6", "0.8", "1.0"])
    up = [f(m, local_exponent(m)[0] + local_exponent(m)[1]) for m in MS]
    lo = [f(m, local_exponent(m)[0] - local_exponent(m)[1]) for m in MS]
    c.region(up + lo[::-1], color="accent", k=0.8)
    for v, lab in ((2 / 3, "2/3"), (3 / 4, "3/4")):
        f.hline(v, color="muted", width=0.8, dash="dashed")
        c.label(f(1e4, v), lab, pos="right", gap=4)
    c.path([f(m, local_exponent(m)[0]) for m in (MS[0], MS[-1])], color="accent", width=1.0)
