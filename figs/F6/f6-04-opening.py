"""F6, Chapter 4, fig:bay-opening. The Hubble diagram of the 197 supernovae of DES-SN5YR below z = 0.1.

(a) The standardised peak magnitude m = MU + M70 of each supernova against its redshift zHD, on a logarithmic axis,
with its uncertainty MUERR_FINAL. The three lines are m = M + mu(z) for H0 = 65, 70 and 75 km/s/Mpc, all with the
absolute magnitude M = -19.253 of Riess and others (2022) and the deceleration q0 = -0.55. (b) The same points less
the line of H0 = 70, with their means in six bins of log z (larger dots, with the standard error of each mean).
The lines of 65 and 75 lie 0.161 above and 0.150 below. A change of M by the same amounts moves every line in the
same way, so the points alone cannot tell H0 from M: they fix M - 5 log10 H0.
"""
import math

import numpy as np

from _f6_04 import M70, MB_RIESS, mu70, read_sn

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SURV, Z, MU, U = read_sn(0.1)
M = MU + M70
LZ = np.log10(Z)
RES = M - (MB_RIESS + mu70(Z, -0.55))
EDGES = np.linspace(math.log10(0.025), -1.0, 7)
BINS = []
for lo, hi in zip(EDGES[:-1], EDGES[1:]):
    s = (LZ >= lo) & (LZ < hi)
    w = 1 / U[s] ** 2
    BINS.append(((lo + hi) / 2, float((RES[s] * w).sum() / w.sum()), 1 / math.sqrt(w.sum())))
LINES = {65: -5 * math.log10(65 / 70), 70: 0.0, 75: -5 * math.log10(75 / 70)}
W = 1 / U ** 2
MEAN = float((RES * W).sum() / W.sum())
assert len(Z) == 197 and round(LINES[65], 3) == 0.161 and round(LINES[75], 3) == -0.150
assert -0.05 < MEAN < -0.02  # the points sit between the lines of 70 and 75, nearer 70

ALT = ("Two graphs against redshift on a logarithmic axis from 0.025 to 0.1. (a) The magnitude of 197 supernovae, "
       "from about 15.8 to 19, rises along three nearly straight close parallel lines marked H0 = 65, 70 and 75; "
       "the points scatter about the middle line by about 0.15. (b) The same points less the middle line scatter "
       "about zero between -0.5 and 0.5; three flat lines sit at 0.16, 0 and -0.15, and six larger dots, the "
       "means in bins, lie near zero, five of them a little below it.")

XT = [0.03, 0.05, 0.1]


@figure("f6-04-opening", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def opening(a, b):
    f = ph.Frame(a, (math.log10(0.024), -0.99), (15.5, 19.5), box=(0, 0, 2.3, 2.0))
    f.axes("z", "m", "", "", xticks=[math.log10(t) for t in XT], xticklabels=["0.03", "0.05", "0.1"],
           yticks=[16, 17, 18, 19], grid=False, over=0.1)
    f.errorbars(LZ, M, yerr=U, color="muted", r=0.9, cap=0)
    zz = np.linspace(0.024, 0.102, 120)
    for h0, dm in LINES.items():
        f.curve((np.log10(zz), MB_RIESS + mu70(zz, -0.55) + dm), color="accent" if h0 == 70 else "ink",
                width=style.CTRL)
    top = MB_RIESS + float(mu70(0.1, -0.55))
    a.label(f(-1.0, top + LINES[65]), "H_0 = 65", pos="above left", size="footnotesize")
    a.label(f(-1.0, top + LINES[75]), "75", pos="below right", size="footnotesize")
    a.caption = "the diagram"
    g = ph.Frame(b, (math.log10(0.024), -0.99), (-0.6, 0.6), box=(0, 0, 2.3, 2.0))
    g.axes("z", "m - m_{70}", "", "", xticks=[math.log10(t) for t in XT], xticklabels=["0.03", "0.05", "0.1"],
           yticks=[-0.5, 0, 0.5], grid=False, over=0.1, xat=-0.6)
    g.errorbars(LZ, RES, yerr=U, color="muted", r=0.9, cap=0)
    for h0, dm in LINES.items():
        g.curve(([math.log10(0.024), -0.99], [dm, dm]), color="accent" if h0 == 70 else "ink", width=style.CTRL)
        b.label(g(-0.99, dm), f"{h0}", pos="right", size="footnotesize")
    x, y, e = zip(*BINS)
    g.errorbars(x, y, yerr=e, color="accent", r=1.8, cap=2)
    b.caption = "less the line of 70"
