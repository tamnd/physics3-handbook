"""F6, Chapter 1, fig:prb-ligo-noise. The noise of LIGO Hanford in the hour around GW150914, against a Gaussian.

The extract of data/F6/gwosc-gw150914: 4080 s of the strain of H1 at 4096 samples a second, whitened, kept from 20
to 1000 Hz, and divided by its robust standard deviation, z = x / sigma. (a) The number of samples in bins of 0.25 in
z, on a logarithmic axis, against the count that a Gaussian expects, N (Phi(hi) - Phi(lo)). The core follows the
Gaussian over six powers of ten; three samples lie at -8 to -12, in one glitch. (b) The largest |z| in each stretch of
8 s against the time from the start of the file. The glitch, 261 s after the event, reaches 11.7; the gravitational
wave GW150914 itself reaches 5.3, no higher than the noise does a few times an hour.
"""
import csv
import math
import os

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
EXTRACT = os.path.join(HERE, "..", "..", "data", "F6", "gwosc-gw150914", "extract")

with open(os.path.join(EXTRACT, "hist.csv"), encoding="utf-8") as fh:
    HIST = [(float(r["lo"]), float(r["hi"]), int(r["count"])) for r in csv.DictReader(fh)]
with open(os.path.join(EXTRACT, "seconds.csv"), encoding="utf-8") as fh:
    SECS = [(int(r["second"]), float(r["max_abs_z"])) for r in csv.DictReader(fh)]
N = sum(n for _, _, n in HIST)
EVENT = 2047.4   # s from the start of the file, GPS 1126259462.4


def phi(z):
    return 0.5 * math.erfc(-z / math.sqrt(2))


def expected(lo, hi):
    return N * (phi(hi) - phi(lo))


STRETCH = [(SECS[i][0], max(v for _, v in SECS[i:i + 8])) for i in range(0, len(SECS), 8)]
TOP = max(SECS, key=lambda s: s[1])
assert N == 16711680 and len(SECS) == 4080 and len(STRETCH) == 510
assert TOP == (2308, 11.694) and round(TOP[0] - EVENT) == 261
assert dict(SECS)[2047] == 5.321
assert sum(n for lo, hi, n in HIST if hi <= -8) == 3 and sum(n for lo, hi, n in HIST if lo >= 6) == 0
assert round(expected(-0.25, 0)) == 1649549 and [n for lo, _, n in HIST if lo == -0.25] == [1649714]

ALT = ("Two graphs. (a) The number of samples, on a logarithmic axis from 1 to 10 million, against z, the noise in "
       "standard deviations, from -12 to 12. Dots of the data lie on a Gaussian curve from about 1.6 million samples "
       "at the centre down to a few samples near plus and minus 5. Three more dots, at about -8, -10 and -12, "
       "stand alone at one sample each, labelled glitch. (b) The largest size of z in each 8 seconds, from 0 to "
       "12, against the time from 0 to 4096 seconds. The line wavers between about 4 and 5.5. It rises once to "
       "11.7, labelled glitch, a little after a dot at 5.3 labelled GW150914.")


@figure("f6-01-ligo-noise", size=(FULL, 3.5), panels=2, cols=1, share=False, aspect="auto", alt=ALT)
def ligo(a, b):
    f = ph.Frame(a, (-12.5, 12.5), (-0.5, 7), box=(0, 0, 5.0, 1.75))
    f.axes("z", "\\text{samples per bin}", "", "", xticks=[-12, -8, -4, 0, 4, 8, 12], yticks=[], grid=False,
           over=0.1)
    for e in (0, 2, 4, 6):
        p = f(-12.5, e)
        a.tick(p, (1, 0))
        a.label(p, "1" if e == 0 else f"10^{{{e}}}", pos="left", size="footnotesize", gap=2.6, tick=True)
    f.curve(lambda z: math.log10(expected(z - 0.125, z + 0.125)), -5.3, 5.3, color="accent")
    for lo, hi, n in HIST:
        if n > 0:
            f.point((lo + hi) / 2, math.log10(n), r=1.2, color="ink")
    a.text(f(-10, 0) + (0, 0.25), "glitch", pos="above")
    a.text(f(3.6, 4.4), "Gaussian", pos="right", color="accent")

    g = ph.Frame(b, (0, 4096), (0, 13), box=(0, 0, 5.0, 1.75))
    g.axes("t", "\\max |z|", "s", "", xticks=[0, 1000, 2000, 3000, 4000], yticks=[0, 4, 8, 12], grid=False,
           over=0.1)
    g.curve(([s + 4 for s, _ in STRETCH], [v for _, v in STRETCH]), color="ink", width=style.CTRL)
    g.point(EVENT, 5.321, r=1.8, color="accent")
    b.segment(g(EVENT, 5.321) + (-0.03, 0.05), g(1700, 9.0), color="accent", width=style.CONSTR)
    b.text(g(1700, 9.0), "GW150914", pos="left", color="accent")
    b.text(g(TOP[0], TOP[1]), "glitch", pos="right")
