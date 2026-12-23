"""A1, Chapter 9, fig:die-core-history. The model of a star of one solar mass of data/A1/mist-tracks (MIST v1.2,
choi2016, dotter2016), from the zero-age main sequence to the start of the white dwarf: (a) the mass fraction of
hydrogen at the centre against the age; (b) the luminosity on a log scale against the age. A dashed line marks the
age at which the hydrogen at the centre falls below 1 percent, and a dot the Sun today, at 4.57 billion years.

The program checks the numbers of the text and the caption: the main sequence starts 42 million years after the
start of the model, with the centre at X = 0.71 at first; the centre falls below 1 percent of hydrogen at 7.9 billion
years; the luminosity has doubled by 10 billion years and climbs past 1000 suns on the red giant branch.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _a1_09 import events, track

T = track(1.0)
E = events(1.0)
ZAMS, TAMS = E["ZAMS"]["star_age"], E["TAMS"]["star_age"]
assert round(ZAMS / 1e6) == 42 and round(TAMS / 1e9, 1) == 9.9
assert round(E["ZAMS"]["center_h1"], 2) == 0.71
assert 10 ** E["TAMS"]["log_L"] / 10 ** E["ZAMS"]["log_L"] > 2.0
assert 10 ** E["RGB_tip"]["log_L"] > 1000
KEEP = (T["star_age"] >= ZAMS) & (T["eep"] <= E["RGB_tip"]["eep"])
AGE = T["star_age"][KEEP] / 1e9
XC = T["center_h1"][KEEP]
LL = T["log_L"][KEEP]
NOW = 4.57
L_NOW = float(np.interp(NOW, AGE, LL))
OUT = float(AGE[np.argmax(XC < 0.01)])     # Gyr, the centre falls below 1 percent of hydrogen
assert round(OUT, 1) == 7.9
assert 10 ** float(np.interp(10.5, AGE, LL)) < 2.5 < 10 ** float(np.interp(11.0, AGE, LL))   # the climb starts
assert 1.0 < 10 ** L_NOW < 1.2

ALT = ("Two plots against the age of a model star of one solar mass, from 0 to 12 billion years. Left: the fraction "
       "of hydrogen at the centre falls along a nearly straight line from 0.71 to almost zero at 8 billion years, "
       "marked by a dashed line. Right: the luminosity on a log scale rises slowly from 0.75 to about 2 times the "
       "Sun's by 10 billion years, then shoots up past a thousand after 11 billion years. "
       "A dot marks the Sun today at 4.57 billion years in both plots.")


@figure("a1-09-core-history", size=(FULL, 2.2), aspect="auto", alt=ALT)
def core_history(c):
    fa = ph.Frame(c, (0.0, 12.0), (0.0, 0.8), box=(0, 0, 3.2, 2.4))
    fa.axes(r"t\ (\mathrm{Gyr})", r"X_\mathrm{c}", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[0, 0.2, 0.4, 0.6, 0.8],
            grid=False, over=(0.2, 0.15))
    fa.curve((AGE, XC), color="accent", width=style.CURVE)
    c.path([fa(OUT, 0), fa(OUT, 0.8)], color="ink", width=style.CTRL, dash="dashed")
    fa.point(NOW, float(np.interp(NOW, AGE, XC)), color="ink")
    c.text(fa(NOW, float(np.interp(NOW, AGE, XC))), "Sun today", pos="below left", gap=4)
    c.text(fa(OUT, 0.72), "hydrogen gone", pos="left", gap=3)
    c.text(fa(0, 0.8) + (-0.2, 0.55), "(a)", pos="right", gap=0)

    fb = ph.Frame(c, (0.0, 12.0), (-0.5, 3.5), box=(5.4, 0, 8.6, 2.4))
    fb.axes(r"t\ (\mathrm{Gyr})", r"L / L_\odot", xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[0, 1, 2, 3],
            yticklabels=["1", "10", "100", "1000"], grid=False, over=(0.2, 0.15))
    fb.curve((AGE, LL), color="accent", width=style.CURVE)
    c.path([fb(OUT, -0.5), fb(OUT, 3.5)], color="ink", width=style.CTRL, dash="dashed")
    fb.point(NOW, L_NOW, color="ink")
    c.text(fb(NOW, L_NOW), "Sun today", pos="above", gap=4)
    c.text(fb(0, 3.5) + (-0.2, 0.55), "(b)", pos="right", gap=0)
