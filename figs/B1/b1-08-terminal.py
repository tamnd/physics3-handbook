"""B1, Chapter 8, fig:srf-terminal, Section 4 (Stokes's law). The terminal speed of drops of water in still air
against their radius, on log axes: the plot is of log10 v_t (m/s) against log10 r (mm). The dots are the 34
speeds that Gunn and Kinzer measured (data/M1/gunn-kinzer-1949/extract/raindrops.csv, the diameter d_mm and the
speed v_t_m_s; r = d/2), from 0.27 m/s at r = 0.05 mm to 9.17 m/s near 2.9 mm. The line is Stokes's law,
v_t = 2 (rho_w - rho_a) g r^2 / (9 eta) (eq:srf-terminal), with rho_w = 998.2 and rho_a = 1.20 kg/m^3 and
eta = 1.81e-5 Pa s for air at 20 °C, drawn up to 100 m/s. The hollow mark is the drop of fog of ex:srf-fog-drop,
r = 10 um, 0.0120 m/s. Above r of about 0.05 mm the dots fall below the line."""

import csv
import math
import os

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_08 import G, HERE

ALT = ("A graph on log axes of the terminal speed of drops of water, from 0.0001 to 100 m/s, against their radius, "
       "from 0.001 to 10 mm. A straight line labelled Stokes's law rises steeply from the lower left to the top "
       "edge near a radius of 1 mm. A hollow dot on the line at 0.01 mm and about 0.01 m/s is labelled drop of "
       "fog. A row of dots, labelled Gunn and Kinzer, starts just below the line at 0.05 mm and 0.27 m/s, falls "
       "further below it as the radius grows, and levels off near 9 m/s at a radius near 3 mm.")

CSV = os.path.join(HERE, "..", "..", "data", "M1", "gunn-kinzer-1949", "extract", "raindrops.csv")
with open(CSV, newline="") as fh:
    ROWS = [(float(r["d_mm"]) / 2, float(r["v_t_m_s"])) for r in csv.DictReader(fh)]
assert len(ROWS) == 34 and dict(ROWS)[1.0] == 6.49
STOKES = 2 * (998.2 - 1.20) * G / (9 * 1.81e-5)      # v_t / r^2, in SI units
assert round(STOKES * (1.0e-5) ** 2, 4) == 0.0120
assert round(STOKES * (1.0e-3) ** 2) == 120


def stokes(r_mm):
    return STOKES * (r_mm * 1e-3) ** 2


X0, X1, Y0, Y1 = -3, 1, -4, 2
XT = ["10^{-3}", "10^{-2}", "0.1", "1", "10"]
YT = ["10^{-4}", "10^{-3}", "10^{-2}", "0.1", "1", "10", "10^{2}"]


def lg(r, v):
    return (math.log10(r), math.log10(v))


@figure("b1-08-terminal", size=(4.4, 2.8), aspect="auto", alt=ALT)
def terminal(c):
    ph.plot_frame(c, X0, X1, Y0, Y1, x="r", y="v_\\mathrm{t}", xunit="mm", yunit="m/s",
                  xticks=range(X0, X1 + 1), yticks=range(Y0, Y1 + 1), xticklabels=XT, yticklabels=YT, grid=True)
    r_top = math.sqrt(100 / STOKES) * 1e3                # mm, where the law reaches 100 m/s
    c.curve([lg(10 ** (X0 + k * (math.log10(r_top) - X0) / 60), stokes(10 ** (X0 + k * (math.log10(r_top) - X0)
             / 60))) for k in range(61)], color="accent", width=1.3)
    c.text(lg(0.03, stokes(0.03)), "Stokes's law", pos="above left", color="accent", halo=True)
    for r, v in ROWS:
        c.point(lg(r, v), color="ink", r=1.6)
    c.text(lg(0.5, 0.75), "Gunn and Kinzer", pos="right", halo=True)
    c.point(lg(0.010, stokes(0.010)), color="ink", hollow=True, r=2.4)
    c.text(lg(0.010, stokes(0.010)), "drop of fog", pos="below right", halo=True)
