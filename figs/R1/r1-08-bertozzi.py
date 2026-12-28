"""R1, Chapter 8, fig:emc-bertozzi. The speed and the time of flight of Bertozzi's electrons [bertozzi1964], from
data/Q1/bertozzi1964/extract/runs.csv, against the kinetic energy on a log scale from 0.05 to 20 MeV.

(a) u/c by eq:emc-beta-k, solid, and Newton's sqrt(2K/mc^2), dashed, which reaches 1 at K = mc^2/2 = 0.255 MeV and
leaves the panel at 1.25. The dotted line is u = c. (b) The time of flight t = L/(beta c) over L = 8.4 m in units of
1e-8 s, the same two curves cut at 6, and the time of light L/c = 2.802e-8 s, dotted. The dots are the five runs:
the measured t, and u/c = L/(c t).
"""

import csv
import math
import os

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C = 299792458.0
MC2 = 0.51099895                  # MeV, the electron
L = 8.4                           # m
_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.normpath(os.path.join(_HERE, "..", ".."))
DATA = os.path.join(_ROOT, "data/Q1/bertozzi1964", "extract", "runs.csv")

with open(DATA, newline="", encoding="utf-8") as fh:
    RUNS = [(float(r["K_MeV"]), float(r["t_1e-8_s"])) for r in csv.DictReader(fh)]
assert [k for k, _ in RUNS] == [0.5, 1.0, 1.5, 4.5, 15.0]


def beta(k: float) -> float:
    """eq:emc-beta-k."""
    return math.sqrt(k * (k + 2 * MC2)) / (k + MC2)


def beta_newton(k: float) -> float:
    return math.sqrt(2 * k / MC2)


def tof(b: float) -> float:
    """The time of flight over L in units of 1e-8 s."""
    return L / (b * C) * 1e8


K0, K1 = 0.05, 20.0
LX0, LX1 = math.log10(K0), math.log10(K1)
B_TOP, T_TOP = 1.25, 6.0
K_NEWTON_TOP = 0.5 * B_TOP ** 2 * MC2                      # Newton's u/c = 1.25
B_T_TOP = L / (T_TOP * 1e-8 * C)                            # the speed with t = 6e-8 s
K_EIN_T = MC2 * (1 / math.sqrt(1 - B_T_TOP ** 2) - 1)       # where the solid curve of (b) enters
K_NEW_T = 0.5 * B_T_TOP ** 2 * MC2                          # where the dashed curve of (b) enters
T_LIGHT = tof(1.0)
assert round(0.5 * MC2, 3) == 0.255 and round(T_LIGHT, 3) == 2.802
assert abs(beta(4.5) - 0.99479) < 5e-6 and abs(tof(beta(4.5)) - 2.817) < 5e-4
assert round(beta(1.0), 3) == 0.941 and round(beta_newton(15.0), 2) == 7.66
assert K_NEW_T < K_EIN_T < 0.07

TICKS = [0.1, 0.2, 0.5, 1, 2, 5, 10, 20]
LTICKS = [math.log10(t) for t in TICKS]
LABELS = [f"{t:g}" for t in TICKS]

ALT = ("Two graphs side by side against the kinetic energy of an electron on a log scale, from 0.05 to 20 MeV. The "
       "first shows the speed over c. Newton's dashed curve rises steeply, crosses 1 at 0.255 MeV and leaves "
       "the top. Einstein's solid curve rises more slowly and bends over below the dotted line at 1. Five dots, at "
       "0.5, 1, 1.5, 4.5 and 15 MeV, lie on or near the solid curve, from 0.87 to 1.00. The second shows the time "
       "of flight over 8.4 metres, in units of 10 to the minus 8 seconds. The solid curve falls towards the dotted "
       "line of light at 2.80, the dashed curve of Newton falls far below it, and the five dots lie near the solid "
       "curve, from 3.23 to 2.80.")


def frame(c, top, yticks, name, unit):
    f = ph.Frame(c, (LX0, LX1), (0.0, top), box=(0.0, 0.0, 2.3, 1.7))
    f.axes(r"K", name, xunit="MeV", yunit=unit, xticks=LTICKS, xticklabels=LABELS, yticks=yticks, grid=False)
    return f


@figure("r1-08-bertozzi", size=(FULL, 2.6), panels=2, aspect="auto", share=False, alt=ALT)
def bertozzi(a, b):
    f = frame(a, B_TOP, [0, 0.25, 0.5, 0.75, 1], r"u/c", "")
    f.curve(([LX0, LX1], [1.0, 1.0]), color="ink", width=style.CTRL, dash="dotted")
    f.curve(lambda x: beta(10 ** x), LX0, LX1, color="accent")
    f.curve(lambda x: beta_newton(10 ** x), LX0, math.log10(K_NEWTON_TOP), color="ink", dash="dashed")
    for k, t in RUNS:
        f.point(math.log10(k), L / (C * t * 1e-8), color="ink", r=2.2)
    a.text(f(math.log10(0.3), 1.2), "Newton", pos="right", gap=4)
    a.text(f(math.log10(3.0), 0.9), "Einstein", pos="below", color="accent", gap=5)
    a.caption = "speed"
    g = frame(b, T_TOP, [0, 2, 4, 6], r"t", r"10^{-8}\,s")
    g.curve(([LX0, LX1], [T_LIGHT, T_LIGHT]), color="ink", width=style.CTRL, dash="dotted")
    g.curve(lambda x: tof(beta(10 ** x)), math.log10(K_EIN_T), LX1, color="accent")
    g.curve(lambda x: tof(beta_newton(10 ** x)), math.log10(K_NEW_T), LX1, color="ink", dash="dashed")
    for k, t in RUNS:
        g.point(math.log10(k), t, color="ink", r=2.2)
    b.text(g(0.0, 2.802 / math.sqrt(2.0 / MC2)), "Newton", pos="below left", gap=6)
    b.text(g(math.log10(0.12), 4.6), "Einstein", pos="right", color="accent", gap=5)
    b.text(g(LX1, T_LIGHT), "light", pos="above left", gap=3)
    b.caption = "time of flight"
