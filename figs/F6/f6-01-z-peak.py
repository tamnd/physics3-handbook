"""F6, Chapter 1, fig:prb-z-peak. The Z peak of the four-lepton events, against the natural line of the Z and the
line smeared by the resolution of the detector.

The 47 events of data/F6/cms-higgs4l from 80 to 100 GeV in bins of 2 GeV. The dashed curve is the Breit-Wigner line
of the Z, with the mass 91.1876 GeV and the width 2.4955 GeV [navas2024], scaled to 47 events in the range. The solid
curve is the same line smeared by a Gaussian of sigma 1.5 GeV, the resolution that gives the robust sigma of the
data, 2.49 GeV (TestPeakToys and TestZPeak in examples/F6/fourlep).
"""
import math

from _f6_01 import count, hbar

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

MZ, GZ, SDET = 91.1876, 2.4955, 1.5
LO, HI, W = 80.0, 100.0, 2.0
BINS = [(LO + i * W, count(LO + i * W, LO + (i + 1) * W)) for i in range(10)]
NZ = sum(n for _, n in BINS)
assert NZ == 47 and [n for _, n in BINS] == [0, 0, 3, 7, 8, 13, 7, 4, 5, 0]

STEP = 0.02
GRID = [50 + STEP * i for i in range(int(round(80 / STEP)) + 1)]


def bw(m):
    return (GZ / 2 / math.pi) / ((m - MZ) ** 2 + GZ ** 2 / 4)


def smeared(m):
    return sum(bw(x) * math.exp(-(m - x) ** 2 / (2 * SDET ** 2)) for x in GRID) * STEP / (SDET * math.sqrt(2 * math.pi))


def inside(p):
    """The fraction of a density p that lies from LO to HI."""
    return sum(p(LO + STEP * (i + 0.5)) for i in range(int(round((HI - LO) / STEP)))) * STEP


K_BW, K_SM = NZ * W / inside(bw), NZ * W / inside(smeared)
assert 25 < K_BW * bw(MZ) < 27 and 15 < K_SM * smeared(MZ) < 17

ALT = ("A histogram of events in bins of 2 GeV against the mass of four leptons, from 80 to 100 GeV. The bars rise "
       "from 3 events at 84 GeV to 13 at 90 GeV and fall to 5 at 96 GeV. A dashed curve, the natural line of the Z, "
       "peaks at about 26 events near 91 GeV and is much narrower than the bars. A solid curve, the same line "
       "smeared by 1.5 GeV, peaks at about 16 and follows the bars.")


@figure("f6-01-z-peak", size=(FULL, 2.4), aspect="auto", alt=ALT)
def zpeak(c):
    f = ph.Frame(c, (LO, HI), (0, 28), box=(0, 0, 5.0, 1.9))
    f.axes("m_{4\\ell}", "\\text{events per 2 GeV}", "GeV", "", xticks=[80, 85, 90, 95, 100],
           yticks=[0, 5, 10, 15, 20, 25], grid=False, over=0.1)
    for x, n in BINS:
        hbar(c, f, x, x + W, n, color="ink", k=0.8)
    f.curve(lambda m: K_BW * bw(m), color="ink", width=style.CTRL, dash="dashed")
    f.curve(lambda m: K_SM * smeared(m), color="accent", n=120)
    c.text(f(92.2, 25), "natural line", pos="right")
    c.text(f(81, 20), "smeared by 1.5 GeV", pos="right", color="accent")
