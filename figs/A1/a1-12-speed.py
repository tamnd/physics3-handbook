"""A1, Chapter 12, fig:bbg-speed. The rate of growth of the scale factor, da/dt in units of H0, against the time
since the Big Bang, in the Planck model.

The model is that of figs/A1/_a1_12b.py (planck2020): H0 = 67.4 km/s/Mpc, Omega_m = 0.315, Omega_r = 9.1e-5,
Omega_Lambda = 0.685. From the Friedmann equation, (da/dt) / H0 = a E(a) = sqrt(Omega_r / a^2 + Omega_m / a
+ Omega_Lambda a^2), which is 1 today.
- Without radiation the minimum of Omega_m / a + Omega_Lambda a^2 is at a^3 = Omega_m / (2 Omega_Lambda):
  a = 0.613, z = 0.632, at t = 7.69 Gyr, where da/dt = 0.878 H0. The expansion slowed before and speeds up since.
- Today: t0 = 13.79 Gyr, da/dt = H0. At 30 Gyr, a = 2.68 and da/dt = 2.25 H0.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

from _a1_12b import OL, OM, PLANCK, age, e2a4, time

T0 = age(PLANCK)
X0, X1, Y0, Y1 = 0.0, 30.0, 0.0, 2.5


def rate(a):
    """da/dt in units of H0 at the scale factor a."""
    return np.sqrt(e2a4(a, PLANCK)) / a


AA = np.geomspace(0.05, 3.0, 900)
TT = np.array([time(a, PLANCK) for a in AA])
VV = rate(AA)
KEEP = (TT <= X1) & (VV <= Y1)
A_MIN = (OM / (2 * OL)) ** (1 / 3)
GRID = np.linspace(0.5, 0.75, 25001)
A_LOW = float(GRID[np.argmin(rate(GRID))])          # the minimum with radiation too
T_MIN, V_MIN = time(A_LOW, PLANCK), float(rate(A_LOW))
Z_MIN = 1 / A_LOW - 1

assert abs(A_MIN - 0.6127) < 0.0005 and abs(A_LOW - A_MIN) < 0.001 and abs(Z_MIN - 0.632) < 0.002
assert abs(T_MIN - 7.69) < 0.01 and abs(V_MIN - 0.878) < 0.001 and abs(T0 - 13.79) < 0.005
assert abs(rate(1.0) - 1) < 1e-12
assert abs(np.interp(X1, TT, AA) - 2.68) < 0.01 and abs(np.interp(X1, TT, VV) - 2.25) < 0.01
assert math.isclose(T0 - T_MIN, 6.10, abs_tol=0.01)

ALT = ("A graph of the rate of growth of the scale factor, in units of today's Hubble constant, from 0 to 2.5, "
       "against the time since the Big Bang, from 0 to 30 billion years. The curve comes down steeply from the top "
       "left: the expansion slows. It reaches its lowest value, 0.88, at 7.7 billion years, at a redshift of 0.63, "
       "marked with a dot. Then it rises: the expansion speeds up. A second dot marks today, at 13.8 billion years, "
       "where the rate is 1. At 30 billion years the rate is 2.2.")


@figure("a1-12-speed", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def speed(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1), box=(0, 0, 4.0, 2.4))
    f.axes("t", r"\dot a / H_0", "Gyr", "", xticks=[0, 5, 10, 15, 20, 25, 30], yticks=[0, 0.5, 1, 1.5, 2, 2.5],
           over=(0.2, 0.15))
    f.curve((TT[KEEP], VV[KEEP]), color="accent", width=style.CURVE)
    c.path([f(T_MIN, 0), f(T_MIN, V_MIN)], color="muted", width=style.CONSTR, dash="dashed")
    c.point(f(T_MIN, V_MIN), color="accent", r=2.0)
    c.label(f(T_MIN, V_MIN), "z = 0.63", pos="above", gap=4, color="accent")
    c.text(f(T_MIN, V_MIN + 0.2), "slowest, 7.7 Gyr", pos="above", gap=4, color="accent")
    c.path([f(T0, 0), f(T0, 1)], color="muted", width=style.CONSTR, dash="dashed")
    c.point(f(T0, 1), color="ink", r=2.0)
    c.text(f(T0, 1), "today", pos="below right", gap=3)
    c.text(f(4.2, 0.45), "slowing down", pos="center", color="muted")
    c.text(f(22.0, 0.6), "speeding up", pos="center", color="muted")
