"""A1, Chapter 8, fig:hrd-line-strength. A model of how the strength of five kinds of absorption line changes with the
temperature of a star (level_fraction of _a1_08): the fraction of the atoms of an element that are in the right stage
of ionization (the Saha equation, saha1921) and in the lower level of the line (the Boltzmann factor). Each curve is
scaled to its own peak, so the heights of two curves cannot be compared. The electron pressure is held at 20 Pa at
every temperature and each partition function is taken as the weight of the ground state: a sketch of the trend, not
a model atmosphere. The lines: H I from the level n = 2 (the Balmer lines, as 656.3 nm), He I from 2 3P (447.1 nm),
He II from n = 3 (468.6 nm), Ca II from the ground state (393.4 nm, the K line) and Ca I from the ground state
(422.7 nm).

The letters on top mark the spectral classes over the temperature ranges of Fraknoi et al. (2022), table 17.2. The
program checks that the hydrogen curve peaks between 9500 and 10 500 K (in class A), He I between 14 000 and 20 000 K
(class B), He II above 30 000 K (class O) and Ca II between 5000 and 7500 K.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_08 as t

XR, YR = (math.log10(50000), math.log10(2500)), (0.0, 1.25)
BOX = (0.0, 0.0, 4.6, 2.5)
TT = (40000, 20000, 10000, 5000, 3000)
X = np.linspace(XR[1], XR[0], 400)
CURVES = [("H", "series1", "solid", "H I"), ("He I", "series2", "dashed", "He I"),
          ("He II", "series3", "dotted", "He II"), ("Ca II", "series4", "dash dot", "Ca II"),
          ("Ca I", "series5", "densely dashed", "Ca I")]
Y = {}
for name, *_ in CURVES:
    v = np.array([t.level_fraction(name, 10 ** x) for x in X])
    Y[name] = v / v.max()


def peak(name: str) -> float:
    return 10 ** X[int(np.argmax(Y[name]))]


assert 9500 < peak("H") < 10500
assert 14000 < peak("He I") < 20000
assert peak("He II") > 30000
assert 5000 < peak("Ca II") < 7500

ALT = ("A graph of the strength of five kinds of absorption line, each scaled to a peak of 1, against temperature on a "
       "log scale from 50 000 kelvin at the left to 2500 kelvin at the right. The letters O, B, A, F, G, K and M run "
       "along the top from left to right over their ranges of temperature. Ionized helium peaks near 34 000 kelvin, "
       "in O. Neutral helium peaks near 16 000 kelvin, in B. Hydrogen peaks near 10 000 kelvin, at the border of A "
       "and B. Ionized calcium peaks near 6300 kelvin, in F, and is strong from 4500 to 8500 kelvin. Neutral calcium "
       "grows towards the coolest stars and is largest at the right edge, in M.")


@figure("a1-08-line-strength", size=(4.6, 3.0), aspect="auto", alt=ALT)
def line_strength(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    f.axes(r"T", r"\text{strength}", r"\mathrm{K}", "", xticks=[math.log10(x) for x in TT],
           xticklabels=[r"40\,000", r"20\,000", r"10\,000", "5000", "3000"], yticks=[0, 0.5, 1], grid=False,
           over=(0.2, 0.12))
    for name, col, dash, lab in CURVES:
        c.path([f(x, y) for x, y in zip(X, Y[name])], color=col, width=style.CURVE, dash=dash)
        k = int(np.argmax(Y[name]))
        x = min(X[k], XR[0] - 0.02)
        c.label(f(x, 1.0), lab, pos="above" if name != "Ca I" else "above left", gap=1.5, color=col,
                size="footnotesize", math=False)
    for letter, lo, hi in t.CLASSES:
        a, b = math.log10(min(hi, 50000)), math.log10(max(lo, 2500))
        if lo > 2500:
            c.path([f(b, 1.12), f(b, 1.25)], color="muted", width=style.CONSTR)
        c.label(f((a + b) / 2, 1.185), letter, pos="center", gap=0, size="small", math=False)
