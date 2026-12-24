"""A1, Chapter 12, fig:bbg-exr-helium. The mass fraction of helium against the ratio x = n/p of neutrons to protons
when deuterium forms, Y = 2x/(1 + x) (eq:bbg-helium-fraction).

Each helium-4 nucleus holds two neutrons and two protons, so if every neutron ends in helium, a mass fraction
2n/(n + p) = 2x/(1 + x) of the gas is helium. The dots mark x = 1/5, 1/6 and 1/7, where Y = 1/3, 2/7 and 1/4; the
thin line marks the measured Y_p = 0.245 (aver2021, 0.2453 +- 0.0034), which needs x = Y/(2 - Y) = 0.140, one
neutron for 7.16 protons. The exercise asks the reader to read these values off, so the figure prints none of them.
"""

import numpy as np

from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph

X1, Y1 = 0.3, 0.5
Y_P = 0.245
DOTS = [(5, "1/5"), (6, "1/6"), (7, "1/7")]


def helium(x):
    return 2 * x / (1 + x)


X_P = Y_P / (2 - Y_P)                         # the ratio that gives the measured helium

assert [round(helium(1 / k), 4) for k, _ in DOTS] == [0.3333, 0.2857, 0.25]
assert abs(X_P - 0.140) < 0.0005 and abs(helium(X_P) - Y_P) < 1e-12 and abs(1 / X_P - 7.16) < 0.005
assert helium(X1) < Y1 and all(1 / k < X1 for k, _ in DOTS)

ALT = ("A graph of the mass fraction of helium, from 0 to 0.5, against the ratio of neutrons to protons, from 0 to "
       "0.3. The curve rises from zero and bends slowly downward, reaching about 0.46 at a ratio of 0.3. Three dots "
       "on it mark the ratios 1/5, 1/6 and 1/7. A thin horizontal line at the measured helium fraction 0.245 runs "
       "from the vertical axis to the curve, near the dot for 1/7, and drops from there to the horizontal axis.")


@figure("a1-12-exr-helium", size=(HALF, 2.1), aspect="auto", alt=ALT)
def exr_helium(c):
    f = ph.Frame(c, (0, X1), (0, Y1), box=(0, 0, 2.4, 2.1))
    xt = [0.05 * k for k in range(7)]
    yt = [0.05 * k for k in range(11)]
    f.axes("n/p", "Y", "", "", xticks=xt, yticks=yt,
           xticklabels=["0" if k == 0 else (f"{0.05 * k:.1f}" if k % 2 == 0 else "") for k in range(7)],
           yticklabels=["0" if k == 0 else (f"{0.05 * k:.1f}" if k % 2 == 0 else "") for k in range(11)],
           over=(0.15, 0.1))
    c.path([f(0, Y_P), f(X_P, Y_P), f(X_P, 0)], color="muted", width=style.CONSTR)
    c.label(f(0.004, Y_P), r"Y_\mathrm{p} = 0.245", pos="above right", gap=2, color="muted")
    xs = np.linspace(0, X1, 201)
    f.curve((xs, helium(xs)), color="accent", width=style.CURVE)
    for k, name in DOTS:
        p = f(1 / k, helium(1 / k))
        c.point(p, color="accent", r=2.0)
        c.label(p, name, pos="right", gap=4)
