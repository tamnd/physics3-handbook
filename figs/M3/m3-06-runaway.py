"""M3, Chapter 6, fig:sml-runaway. The bead of ex:sml-hoop-runaway: a hoop of R = 0.12 m turning at 1.5 Omega_c
(Omega_c = 9.04 rad/s, gamma = 10.11 rad/s), the bead let go at rest 1.0 mm along the wire from the bottom
(theta_0 = 0.0083 rad). (a) The first 0.55 s: theta_0 cosh(gamma t) (dashed) against the full motion
theta'' = (Omega^2 cos theta - Omega_c^2) sin theta, which agree within 1 percent up to about 0.25 rad (they part
by 1 percent at 0.27 rad and 0.41 s) and part after (0.62 against 0.65 rad at 0.50 s). (b) The full motion over 3 s in degrees:
the bead swings past the tilted balance at 63.6 degrees (dashed) to 96.4 degrees at 0.69 s and comes back to its
start at 1.38 s."""

import math

import numpy as np

import _m3_06b as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T_COSH = math.acosh(1.2 / k.TH0) / k.GAM
_i = [i for i in range(1, len(k.RUN_TH) - 1) if k.RUN_TH[i] <= k.RUN_TH[i - 1] and k.RUN_TH[i] < k.RUN_TH[i + 1]]
T_BACK = float(k.RUN_T[_i[0]])
assert round(T_BACK, 2) == 1.38 and round(k.PEAK_DEG, 1) == 96.4
assert abs(float(np.interp(0.40, k.RUN_T, k.RUN_TH)) / (k.TH0 * math.cosh(k.GAM * 0.40)) - 1) < 0.01
assert abs(float(np.interp(0.43, k.RUN_T, k.RUN_TH)) / (k.TH0 * math.cosh(k.GAM * 0.43)) - 1) > 0.01
ALT = ("Two graphs. (a) Angle in radians against time from 0 to 0.55 seconds. A dashed cosh curve and a solid curve "
       "of the full motion both stay near zero, then rise steeply together after 0.3 seconds; above about 0.25 "
       "radians the solid curve falls behind the dashed one. (b) Angle in degrees against time from 0 to 3 seconds. "
       "The solid curve rises from near zero to about 96 degrees, falls back to near zero at 1.4 seconds, and "
       "repeats, crossing a dashed flat line at 63.6 degrees.")


@figure("m3-06-runaway", size=(FULL, 2.3), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def runaway(a, b):
    f = ph.Frame(a, (0, 0.58), (0, 1.25), box=(0, 0, 2.6, 2.0))
    f.axes("t", r"\theta", "s", "rad", xticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5], yticks=[0, 0.4, 0.8, 1.2])
    m = k.RUN_T[::20] <= 0.55
    f.curve((k.RUN_T[::20][m], k.RUN_TH[::20][m]), color="series1", width=style.CURVE)
    f.curve(lambda t: k.TH0 * math.cosh(k.GAM * t), 0, T_COSH, color="series2", width=style.CURVE, dash="dashed")
    a.label(f(T_COSH, 1.2), r"\theta_0\cosh\gamma t", pos="left", color="series2", gap=4)
    a.text(f(0.55, float(np.interp(0.55, k.RUN_T, k.RUN_TH))), "full", pos="right", color="series1", gap=3)
    a.caption = "leaving the bottom"
    g = ph.Frame(b, (0, 3.1), (0, 105), box=(0, 0, 2.8, 2.0))
    g.axes("t", r"\theta", "s", r"^\circ", xticks=[0, 1, 2, 3], yticks=[0, 30, 60, 90])
    g.curve((k.RUN_T[::100], np.degrees(k.RUN_TH[::100])), color="series1", width=style.CURVE)
    deg_b = math.degrees(k.TH_B)
    g.curve(lambda t: deg_b + 0 * t, 0, 3, color="muted", width=style.CTRL, dash="dashed")
    b.label(g(3.0, deg_b), rf"{deg_b:.1f}^\circ", pos="right", gap=3)
    b.caption = "the full swing"
