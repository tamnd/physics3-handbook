"""A1, Chapter 6, fig:dst-inverse-bias. A model of the distance from a parallax with a relative error of 30 percent:
(a) the normal distribution of the measured parallax of a star at 1 kpc (parallax 1 mas, error 0.3 mas), with the band
of one standard deviation on each side; (b) the distribution of the distance 1/parallax that follows, with the same
band carried over, from 0.77 to 1.43 kpc, and the true distance.

The density of r = 1/parallax is N(1/r; 1, 0.3)/r^2 (_a1_06.r_density). The program checks the numbers of the text:
the peak of (b) is at 0.87 kpc, the band runs from 0.77 to 1.43 kpc, 4.8 percent of the measurements give more than
2 kpc, and 0.04 percent give a negative parallax.
"""

import math

import numpy as np

import _a1_06 as k
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

P0, S = k.BIAS_PLX, k.BIAS_SIG
R = np.linspace(0.3, 3.0, 541)
F = k.r_density(R)
RFINE = np.linspace(0.3, 3.0, 270001)
MODE = RFINE[k.r_density(RFINE).argmax()]
LO, HI = 1 / (P0 + S), 1 / (P0 - S)


def phi(x: float) -> float:
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


assert round(MODE, 2) == 0.87 and round(LO, 2) == 0.77 and round(HI, 2) == 1.43
assert round(100 * phi((0.5 - P0) / S), 1) == 4.8 and round(100 * phi(-P0 / S), 2) == 0.04

ALT = ("Two graphs of a model. (a) A symmetric bell curve of the measured parallax, from 0 to 2 milliarcseconds, "
       "centred on the true value of 1 mas, with a shaded band from 0.7 to 1.3 mas. (b) The curve of the distance "
       "that these parallaxes give, from 0.3 to 3 kiloparsecs. It is lopsided: it rises steeply to a peak at 0.87 kpc, "
       "left of the true distance of 1 kpc marked by a dashed line, and falls in a long tail to the right. The same "
       "band now runs from 0.77 to 1.43 kpc, 0.23 kpc to the left of the true distance and 0.43 kpc to the right.")


def gauss(x):
    return np.exp(-((x - P0) / S) ** 2 / 2) / (S * math.sqrt(2 * math.pi))


@figure("a1-06-inverse-bias", size=(WIDE, 2.2), panels=2, share=False, ratios=(1.0, 1.25), alt=ALT)
def inverse_bias(a, b):
    fa = ph.Frame(a, (0, 2.1), (0, 1.5), box=(0, 0, 2.0, 2.0))
    fa.axes(r"\varpi", "", xunit="mas", xticks=[0, 0.5, 1, 1.5, 2], yticks=[], xticklabels=["0", "0.5", "1", "1.5", "2"])
    xs = np.linspace(0.7, 1.3, 61)
    a.region([fa(0.7, 0)] + [fa(x, gauss(x)) for x in xs] + [fa(1.3, 0)], color="accent")
    a.path([fa(x, gauss(x)) for x in np.linspace(0, 2, 201)], color="accent", width=1.2)
    fb = ph.Frame(b, (0.3, 3.1), (0, 1.75), box=(0, 0, 2.5, 2.0))
    fb.axes("d", "", xunit="kpc", xticks=[0.5, 1, 1.5, 2, 2.5, 3], yticks=[],
            xticklabels=["0.5", "1", "1.5", "2", "2.5", "3"])
    rs = np.linspace(LO, HI, 121)
    b.region([fb(LO, 0)] + [fb(r, k.r_density(r)) for r in rs] + [fb(HI, 0)], color="accent")
    b.path([fb(r, f) for r, f in zip(R, F)], color="accent", width=1.2)
    b.path([fb(1.0, 0), fb(1.0, 1.62)], color="ink", width=0.7, dash="dashed")
    b.text(fb(1.0, 1.62), "true distance", pos="above right", gap=2)
