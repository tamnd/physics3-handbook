"""A1, Chapter 2, fig:ems-shadow-readings. Simulated readings of the shadow part of lab:ems-shadows: the length of the
shadow of a stick 1.000 m tall in Hanoi on 15 October 2027, every 10 minutes from 11:00 to 12:30, with bars of 3 mm,
the parabola fitted to them with its lowest point, and the length of the shadow for the Sun of skychart
(dashed).

The readings are made as in the calculation script lab.py: the Sun of skychart for Hanoi (latitude 21.0285 degrees,
local noon 11:42:28, declination -8.4209 degrees), the shadow L tan z of a stick L = 1.000 m, plus a normal error of
3 mm from the fixed seed 20271015, rounded to the millimetre. The program checks them against the table of the lab
and checks the fit of the text: the lowest point s0 = 0.5647 m with the uncertainty 0.0013 m, at 11:42.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

PHI, DEC, NOON = 21.0285, -8.4209, 11 + 42 / 60 + 28 / 3600      # Hanoi, 15 October 2027, from skychart
L = 1.000                                                         # the height of the tip, m
TIMES = np.array([11 + i / 6 for i in range(10)])                 # 11:00 to 12:30, hours of local time


def shadow(t: float) -> float:
    """The length of the shadow at the local time t (hours) for the model Sun, m."""
    H = math.radians(15 * (t - NOON))
    cz = (math.sin(math.radians(PHI)) * math.sin(math.radians(DEC))
          + math.cos(math.radians(PHI)) * math.cos(math.radians(DEC)) * math.cos(H))
    return L * math.tan(math.acos(cz))


TRUE = np.array([shadow(t) for t in TIMES])
READ = np.round(TRUE + np.random.default_rng(20271015).normal(0, 0.003, len(TIMES)), 3)
TABLE = [0.605, 0.588, 0.574, 0.571, 0.569, 0.564, 0.569, 0.583, 0.595, 0.619]
assert np.allclose(READ, TABLE, atol=1e-9)

# the least squares parabola in t, its lowest point and the uncertainty of s0 from the scatter
A = np.vstack([TIMES ** 2, TIMES, np.ones_like(TIMES)]).T
CF = np.linalg.lstsq(A, READ, rcond=None)[0]
T0 = -CF[1] / (2 * CF[0])
S0 = CF[2] - CF[1] ** 2 / (4 * CF[0])
SRES = math.sqrt(((READ - A @ CF) ** 2).sum() / (len(TIMES) - 3))
G = np.array([CF[1] ** 2 / (4 * CF[0] ** 2), -CF[1] / (2 * CF[0]), 1.0])
U_S0 = math.sqrt(G @ (SRES ** 2 * np.linalg.inv(A.T @ A)) @ G)
assert round(S0, 4) == 0.5647 and round(U_S0, 4) == 0.0013
assert int(T0) == 11 and int(T0 % 1 * 60) == 42                  # 11:42 (11:42:13)
assert abs(math.degrees(math.atan(S0 / L)) - 29.455) < 5e-4

ALT = ("A graph of simulated readings, not measurements: the length of the shadow of a stick 1.000 metre tall in "
       "Hanoi on 15 October 2027, in metres, against the local time, every 10 minutes from 11:00 to 12:30. The ten "
       "dots, with error bars of 3 millimetres, fall from 0.605 metres to about 0.564 metres and rise again to 0.619 "
       "metres. A parabola fitted to them has its lowest point at 11:42, with the shortest shadow 0.5647 metres. A "
       "dashed line, the length of the shadow for the Sun of skychart, runs close to the parabola.")


def hm(t: float) -> str:
    """The clock time of t hours as a math label, \\text{11:30}."""
    m = round(t * 60)
    return f"\\text{{{m // 60}:{m % 60:02d}}}"


@figure("a1-02-shadow-readings", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def shadow_readings(c):
    x0, x1, y0, y1 = 10.85, 12.65, 0.555, 0.625
    ticks = [11.0, 11.5, 12.0, 12.5]
    ph.plot_frame(c, x0, x1, y0, y1, x="", y="s", yunit="m", xticks=ticks, xticklabels=[hm(t) for t in ticks],
                  yticks=[0.56, 0.58, 0.60, 0.62], yticklabels=["0.56", "0.58", "0.60", "0.62"])
    c.text(((x0 + x1) / 2, y0), "local time", pos="below", gap=13)
    ts = np.linspace(10.92, 12.56, 120)
    c.path([(t, CF[0] * t * t + CF[1] * t + CF[2]) for t in ts], color="accent", width=1.2)
    c.path([(t, shadow(t)) for t in ts], color="ink", width=0.7, dash="dashed")
    ph.errorbars(c, TIMES, READ, yerr=0.003, r=1.8)
    # the lowest point of the parabola
    c.path([(T0, y0), (T0, S0)], color="muted", width=0.5, dash="dotted")
    c.point((T0, S0), color="accent", r=2.2, hollow=True)
    c.label((T0, y0), r"t_0 = " + hm(T0), pos="above right", gap=2, halo=True)
    c.label((T0 - 0.03, S0 - 0.001), r"s_0 = 0.5647\ \mathrm{m}", pos="below left", gap=2, color="accent", halo=True)
