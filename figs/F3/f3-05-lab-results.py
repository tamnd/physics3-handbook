"""F3, Chapter 5, fig:grd-lab-results. The simulated readings of @lab:grd-stairwell and the straight-line fit.

The readings are those of the table of the lab: the mean pressure on the ground floor and on the five floors above
it, at the heights 0, 3, 6, 9, 12 and 15 m, taken every 2 min, and a last reading on the ground floor after 12 min.
The drift of the weather, (101242.7 - 101239.5)/12 = 0.267 Pa per minute, is taken away, and the corrected readings
rounded to 0.1 Pa are those of the table (asserted). A least-squares line through them gives p0 = 101239.4(3) Pa and
S = -11.71(3) Pa/m, the residuals stay within 0.5 Pa and their scatter is 0.37 Pa (asserted). Without the correction
the slope is 1.5 percent smaller (asserted). rho = -S/g = 1.194 kg/m^3 (asserted). (a) The corrected pressure
against the height, with the line (accent); the error bars of 0.6 Pa are smaller than the dots. (b) The residuals
with their error bars of 0.6 Pa.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

G = 9.80665
Z = np.array([0.0, 3.0, 6.0, 9.0, 12.0, 15.0])                 # m, the heights of the landings
T = np.array([0.0, 2.0, 4.0, 6.0, 8.0, 10.0])                  # min, the times of the stops
P = np.array([101239.5, 101204.4, 101170.2, 101135.8, 101101.4, 101066.0])   # Pa, the readings of the table
P_END = 101242.7                                               # Pa, the ground floor after 12 min
DRIFT = (P_END - P[0]) / 12.0
PC = np.round(P - DRIFT * T, 1)
assert round(DRIFT, 3) == 0.267
assert np.allclose(PC, (101239.5, 101203.9, 101169.1, 101134.2, 101099.3, 101063.3))
SIG = 0.6                                                      # Pa, the error of each mean


def fit(z, p):
    a = np.vstack([np.ones_like(z), z]).T
    c, res, _, _ = np.linalg.lstsq(a, p, rcond=None)
    s2 = res[0] / (len(z) - 2)
    return c, np.sqrt(np.diag(s2 * np.linalg.inv(a.T @ a))), p - a @ c, np.sqrt(s2)


C, U, RES, S = fit(Z, PC)
assert round(C[0], 1) == 101239.4 and round(U[0], 1) == 0.3
assert round(C[1], 2) == -11.71 and round(U[1], 2) == 0.03
assert np.abs(RES).max() < 0.5 and round(S, 2) == 0.37
C_RAW = fit(Z, P)[0]
assert round(100 * (1 - C_RAW[1] / C[1]), 1) == 1.5
assert round(-C[1] / G, 3) == 1.194

ALT = ("Simulated readings, two graphs. (a) The pressure without the drift, in pascals from 101050 to 101250, "
       "against the height of the landing, from 0 to 15 metres. Six dots, at 0, 3, 6, 9, 12 and 15 metres, fall "
       "from 101239.5 to 101063.3 pascals and lie on a straight line in the accent colour, with the slope minus "
       "11.71 pascals per metre. The error bars of 0.6 pascals are hidden by the dots. (b) The residuals, the "
       "pressure minus the line, in pascals from minus 1.2 to 1.2, against the height. The six points, with "
       "error bars of 0.6 pascals, scatter about the zero line within 0.5 pascals, with no curve.")


@figure("f3-05-lab-results", size=(FULL, 2.5), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def results(a, b):
    f = ph.Frame(a, (0, 16), (101050, 101250), box=(0, 0, 3.0, 2.4))
    f.axes("z", "p", "m", "Pa", xticks=[0, 3, 6, 9, 12, 15], yticks=[101050, 101100, 101150, 101200, 101250],
           yticklabels=["101050", "101100", "101150", "101200", "101250"], over=0.25)
    f.curve(lambda z: C[0] + C[1] * z, 0, 16, color="accent", width=style.VECTOR)
    f.errorbars(Z, PC, yerr=SIG, cap=0, r=2.0)
    a.label(f(9.5, C[0] + C[1] * 9.5), r"S = -11.71\,\mathrm{Pa/m}", pos="above right", color="accent", gap=4,
            size="footnotesize")
    a.text(f(0.4, 101060), "simulated readings", pos="right", size="footnotesize", gap=0)
    a.caption = "the pressure without the drift"

    g = ph.Frame(b, (0, 16), (-1.2, 1.2), box=(0, 0, 2.6, 2.4))
    g.axes("z", "p - p_\\mathrm{line}", "m", "Pa", xticks=[0, 3, 6, 9, 12, 15], yticks=[-1, -0.5, 0, 0.5, 1],
           over=0.25)
    b.segment(g(0, 0), g(16, 0), color="accent", width=style.VECTOR)
    g.errorbars(Z, RES, yerr=SIG, cap=2.0, r=2.0)
    b.caption = "the residuals"
