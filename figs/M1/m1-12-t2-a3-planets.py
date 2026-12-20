"""M1, Chapter 12, fig:t2-a3-planets. Kepler's third law for the eight planets, and what is left over.

The periods T and the semi-major axes a are the means over the orbits in _m1_12_data.py, measured from the
heliocentric positions of JPL Horizons (DE441), with their standard errors (the standard deviation over the square
root of the number of orbits). (a) log T against log a: the points lie on a line of slope 3/2. (b) The ratio
K / k^2 - 1, in units of 1e-3, where K = 4 pi^2 a^3 / T^2 in au^3/day^2 and k is the Gaussian constant, so that
k^2 is GM of the Sun in these units.
The bars are one standard error. The hollow marks are the mass of the planet and of all planets inside its orbit, as
a fraction of the mass of the Sun (IAU 2009). The program fits the slope of (a) and checks it is 1.5 to 1e-3.
"""

import math

import numpy as np
from _m1_12 import K_GAUSS, MASS_RATIO
from _m1_12_data import DATA

from phb.figlib import FULL, figure, style

P = DATA["planets"]
NAMES = ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"]
LA = np.array([math.log10(P[n]["a"]) for n in NAMES])
LT = np.array([math.log10(P[n]["T"] / 365.25) for n in NAMES])
slope = np.polyfit(LA, LT, 1)[0]
assert abs(slope - 1.5) < 1e-3
RES, ERR, INSIDE = [], [], []
cum = 0.0
for n in NAMES:
    d = P[n]
    K = 4 * math.pi ** 2 * d["a"] ** 3 / d["T"] ** 2
    RES.append((K / K_GAUSS ** 2 - 1) * 1e3)
    rel = math.hypot(3 * d["a_sd"] / d["a"], 2 * d["T_sd"] / d["T"]) / math.sqrt(d["n"])
    ERR.append(rel * 1e3)
    cum += MASS_RATIO[n]
    INSIDE.append(cum * 1e3)
assert abs(RES[4] - 0.597) < 0.01 and abs(ERR[4] - 0.056) < 0.01
assert all(abs(r) < 0.02 for r in RES[:4])

ALT = ("Two graphs against the logarithm of the semi-major axis. Left: the logarithm of the period; the eight planets "
       "lie on a straight line of slope three halves. Right: the small departure of a cubed over T squared from the "
       "value for the Sun with no planet mass, in thousandths, with error bars. The four inner planets sit on zero. "
       "The four giant planets sit about one half to two thousandths above zero. Saturn, Uranus and Neptune sit near "
       "hollow marks that give the mass of the planet and of the planets inside its orbit, as a fraction of the mass "
       "of the Sun. Jupiter sits below its mark.")

XT = [math.log10(v) for v in (0.5, 1, 2, 5, 10, 20)]
XL = ["0.5", "1", "2", "5", "10", "20"]


@figure("m1-12-t2-a3-planets", size=(FULL, 2.6), panels=2, share=False, aspect="auto", alt=ALT)
def t2_a3(pa, pb):
    pa.view(-0.75, 1.75, -1.05, 2.6)
    pa.axes(-0.6, 1.5, -0.8, 2.3, xlabel=r"a\ (\mathrm{au})", ylabel=r"T\ (\mathrm{yr})", xticks=XT,
            xticklabels=XL, yticks=(math.log10(0.3), 0, 1, 2), yticklabels=["0.3", "1", "10", "100"],
            origin=(-0.6, -0.8), over=0.12)
    pa.function(lambda x: 1.5 * x, -0.55, 1.55, color="muted", width=style.CONSTR, dash="dashed")
    for x, y in zip(LA, LT):
        pa.point((x, y), r=1.8, color="accent")
    for i, n in enumerate(NAMES):
        if n in ("Mercury", "Earth", "Jupiter", "Neptune"):
            pa.label((LA[i], LT[i]), n, pos="right" if n == "Mercury" else "below right", size="scriptsize", math=False)
    pa.label((-0.5, 1.55), r"\text{slope } 3/2", pos="right", size="footnotesize", color="muted")
    pa.caption = "the periods"

    pb.view(-0.75, 1.75, -0.75, 2.75)
    pb.axes(-0.6, 1.5, -0.5, 2.5, xlabel=r"a\ (\mathrm{au})",
            ylabel=r"4\pi^2a^3/(T^2GM_\odot)-1\ (10^{-3})", xticks=XT,
            xticklabels=XL, yticks=(0, 1, 2), origin=(-0.6, -0.5), over=0.12)
    pb.segment((-0.6, 0), (1.5, 0), color="muted", width=style.CONSTR, dash="dashed")
    for x, y, s, m in zip(LA, RES, ERR, INSIDE):
        if m > 0.02:
            pb.point((x + 0.035, m), r=1.8, hollow=True)
        pb.segment((x, y - s), (x, y + s), color="accent", width=style.VECTOR)
        for yy in (y - s, y + s):
            pb.segment((x - 0.02, yy), (x + 0.02, yy), color="accent", width=style.VECTOR)
        pb.point((x, y), r=1.8, color="accent")
    pb.label((LA[0], -0.08), "inner planets", pos="below right", size="scriptsize", math=False)
    pb.label((LA[4], RES[4]), "Jupiter", pos="below", size="scriptsize", math=False)
    pb.caption = "what is left over"
