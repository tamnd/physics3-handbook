"""E1, Chapter 13, fig:emw-lab-result. The speed of light from the three bars of the simulated run and their mean.

c = 2 d f with f = 2.45 GHz. The error of d is sqrt(2) x 0.3 cm/(n - 1) for n spots; the frequency adds 1 percent in
squares. The mean has the error of the mean of the three d, with the same 1 percent. Simulated, not measured.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C = 299792458.0
F = 2.45e9
BARS = [(2.1, 8.4, 14.3, 20.9), (3.2, 9.1, 15.6), (1.6, 7.6, 13.8)]
ROWS = []
DS, DERR = [], []
for spots in BARS:
    d = (spots[-1] - spots[0]) / (len(spots) - 1)
    de = math.sqrt(2) * 0.3 / (len(spots) - 1)
    DS.append(d)
    DERR.append(de)
    ROWS.append((2 * d / 100 * F / 1e8, 2 * d / 100 * F / 1e8 * math.hypot(de / d, 0.01)))
DM = sum(DS) / 3
DME = math.sqrt(sum(e * e for e in DERR)) / 3
CM = 2 * DM / 100 * F / 1e8
CME = CM * math.hypot(DME / DM, 0.01)
ROWS.append((CM, CME))
assert abs(DM - 6.189) < 0.001 and abs(DME - 0.111) < 0.001
assert abs(CM - 3.03) < 0.005 and abs(CME - 0.06) < 0.005
assert abs(CM - C / 1e8) < CME                     # the exact value lies inside one standard error
NAMES = ["bar 1", "bar 2", "bar 3", "mean"]

ALT = ("A graph with four rows, labelled bar 1, bar 2, bar 3 and mean from top to bottom, against the speed of light "
       "in units of ten to the 8 metres per second from 2.8 to 3.3. Each row has a dot with a horizontal error bar: "
       "bar 1 at about 3.07, bar 2 at 3.04, bar 3 at 2.99, each with an error of about 0.08 to 0.11, and the mean at "
       "3.03 with a shorter error bar of 0.06. A vertical dashed line at 2.998 is labelled c and passes through all "
       "four error bars.")


@figure("e1-13-lab-result", size=(FULL * 0.85, 1.9), aspect="auto", alt=ALT)
def lab_result(c):
    c.view(-1.3, 6.6, -0.8, 3.1)
    fr = ph.Frame(c, (2.8, 3.3), (0.4, 4.6), box=(0, 0, 5.5, 2.6))
    fr.axes("c", "", "10^8\\ m/s", "", xticks=(2.8, 2.9, 3.0, 3.1, 3.2, 3.3), yticks=(), grid=False)
    for i, ((v, e), name) in enumerate(zip(ROWS, NAMES, strict=True)):
        y = 4 - i
        fr.errorbars([v], [y], xerr=[e], color="ink" if i < 3 else "series1", r=2.0 if i < 3 else 2.4)
        c.text(fr(2.8, y), name, pos="left", size="small")
    c.segment(fr(C / 1e8, 0.4), fr(C / 1e8, 4.6), color="ink", width=style.CTRL, dash="dashed")
    c.label(fr(C / 1e8, 4.6), "c", pos="above")
