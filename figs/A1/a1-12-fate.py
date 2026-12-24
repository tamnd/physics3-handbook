"""A1, Chapter 12, fig:bbg-fate. The scale factor from the Big Bang to 100 Gyr, on a scale of powers of ten, for the
Planck model, a universe of matter only and a closed universe of matter only with Omega_m = 2, all with a = 1 today
and H0 = 67.4 km/s/Mpc (planck2020).

The curves are the Friedmann equation integrated (figs/A1/_a1_12b.py); the styles follow fig:bbg-scale-factor.
- Planck (Omega_m = 0.315, Omega_Lambda = 0.685, Omega_r = 9.1e-5): age 13.79 Gyr, a = 2.68 at 30 Gyr and a = 146
  at 100 Gyr. Once dark energy rules, H tends to H0 sqrt(Omega_Lambda) and a grows as exp(H0 sqrt(Omega_Lambda) t):
  it doubles every ln 2 / (H0 sqrt(Omega_Lambda)) = 12.15 Gyr. The program checks the doubling time of the curve
  from a = 32 to a = 64 against this.
- Matter only: a = (t / t0)^(2/3), t0 = 9.67 Gyr, a = 4.75 at 100 Gyr.
- Closed, Omega_m = 2: age 8.28 Gyr, the top a = 2 at 45.6 Gyr, and the crunch, a = 0, at 2 pi / H0 = 91.2 Gyr.
On a scale of powers of ten the exponential growth is a straight line.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

from _a1_04 import legend
from _a1_12b import CLOSED, H0_GYR, MATTER, OL, PLANCK, T_HUBBLE, age, history, time

T_END = 100.0
L0, L1 = -1.0, math.log10(300.0)
DOUBLE = math.log(2) / (H0_GYR * math.sqrt(OL))
MODELS = [(PLANCK, "series1", "solid", "matter and dark energy"),
          (MATTER, "series2", "dashed", "matter only"),
          (CLOSED, "series4", "dash dot", r"closed, $\Omega_\mathrm{m} = 2$")]
AGES = [age(m) for m, *_ in MODELS]


def planck_curve():
    aa = np.geomspace(0.1, 160.0, 900)
    tt = np.array([time(a, PLANCK) for a in aa])
    keep = tt < T_END
    a_end = float(np.exp(np.interp(T_END, tt, np.log(aa))))
    return np.append(tt[keep], T_END), np.append(aa[keep], a_end)


def matter_curve():
    tt = np.linspace(0, T_END, 600)[1:]
    aa = (tt / AGES[1]) ** (2 / 3)
    keep = aa >= 0.1
    return tt[keep], aa[keep]


def closed_curve():
    t, a = history(CLOSED, 200.0, n=900)
    keep = a >= 0.1
    return t[keep], a[keep]


CURVES = [planck_curve(), matter_curve(), closed_curve()]
T32, T64 = time(32.0, PLANCK), time(64.0, PLANCK)
TC, AC = history(CLOSED, 200.0, n=900)

assert [round(x, 2) for x in AGES] == [13.79, 9.67, 8.28]
assert abs(DOUBLE - 12.15) < 0.005 and abs((T64 - T32) - DOUBLE) < 0.01
assert abs(np.interp(T_END, *CURVES[0]) - 146) < 1 and abs(CURVES[1][1][-1] - 4.75) < 0.01
assert abs(TC[np.argmax(AC)] - math.pi * T_HUBBLE) < 0.01 and abs(TC[-1] - 2 * math.pi * T_HUBBLE) < 0.01
assert CURVES[0][1].max() < 10 ** L1

ALT = ("A graph of the scale factor a, on a scale of powers of ten from 0.1 to 300, against the time since the Big "
       "Bang, from 0 to 100 billion years, for three models that all have a = 1 today, marked with dots. The model "
       "of the Planck satellite, with matter and dark energy, rises steeply at first and then settles into a "
       "straight line, which on this scale means exponential growth: a doubles every 12 billion years and "
       "reaches about 150 at 100 billion years. The model with matter only keeps growing ever more slowly and "
       "reaches about 5. The closed model with twice the matter reaches a = 2 at 46 billion years, falls back, "
       "and ends in a crunch at 91 billion years.")


@figure("a1-12-fate", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def fate(c):
    f = ph.Frame(c, (0, T_END), (L0, L1), box=(0, 0, 4.0, 2.4))
    f.axes("t", "a", "Gyr", "", xticks=[0, 20, 40, 60, 80, 100], yticks=[-1, 0, 1, 2],
           yticklabels=["0.1", "1", "10", "100"], over=(0.2, 0.15))
    for (_, col, dash, _), (t, a), t0 in zip(MODELS, CURVES, AGES):
        f.curve((t, np.log10(a)), color=col, dash=dash, width=style.CURVE)
        c.point(f(t0, 0), color=col, r=2.0)
    c.path([f(AGES[0], L0), f(AGES[0], 0)], color="muted", width=style.CONSTR, dash="dashed")
    c.text(f(AGES[0], -0.8), "today", pos="right", gap=2, color="muted")
    y32, y64 = math.log10(32), math.log10(64)
    c.path([f(T32, y32), f(T64, y32), f(T64, y64)], color="ink", width=style.CONSTR)
    c.label(f(T64, (y32 + y64) / 2), r"\times 2", pos="right", gap=2)
    c.text(f((T32 + T64) / 2, y32), "12.2 Gyr", pos="below", gap=2)
    c.text(f(2 * math.pi * T_HUBBLE, -0.75), "crunch", pos="right", gap=3, color="series4")
    legend(c, f(4, 2.2), [(name, col, dash, style.CURVE) for _, col, dash, name in MODELS], step=0.2,
           length=0.35)
