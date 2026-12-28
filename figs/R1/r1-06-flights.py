"""R1, Chapter 6, fig:twn-flights. The flights of 1971 [hafele1972a, hafele1972b], from
data/R1/hafele-keating-1972/extract: the time gained by each of the four flown clocks (clocks.csv), their mean with
the spread the authors give (59 +- 10 ns lost east, 273 +- 7 gained west), the predicted sum of gravity and speed with
its error (predicted.csv: -40 +- 23 and 275 +- 21), and the effect of gravity only dashed (144 and 179).
"""

import csv
import os

from phb.figlib import figure, style
from phb.figlib import physics as ph

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.normpath(os.path.join(_HERE, "..", ".."))
DATA = os.path.join(_ROOT, "data/R1/hafele-keating-1972", "extract")

with open(os.path.join(DATA, "clocks.csv"), newline="", encoding="utf-8") as fh:
    CLOCKS = [(float(r["east_ns"]), float(r["west_ns"])) for r in csv.DictReader(fh)]
with open(os.path.join(DATA, "predicted.csv"), newline="", encoding="utf-8") as fh:
    PRED = {r["part"]: r for r in csv.DictReader(fh)}
assert len(CLOCKS) == 4
EAST = [e for e, _ in CLOCKS]
WEST = [w for _, w in CLOCKS]
MEAN = (sum(EAST) / 4, sum(WEST) / 4)
SPREAD = (10.0, 7.0)                       # the spread printed in hafele1972b
assert (round(MEAN[0]), round(MEAN[1])) == (-59, 273)
SUM = [(float(PRED["sum"][f"{t}_ns"]), float(PRED["sum"][f"{t}_err_ns"])) for t in ("east", "west")]
GRAV = [float(PRED["gravity"][f"{t}_ns"]) for t in ("east", "west")]
assert SUM == [(-40.0, 23.0), (275.0, 21.0)] and GRAV == [144.0, 179.0]

X0 = (0.95, 3.15)                           # the middle of each trip
ALT = ("A plot of the time gained by the flown clocks, in nanoseconds, from minus 150 to 350, for the trip east and the "
       "trip west. For the trip east four small dots lie between minus 74 and minus 51, the observed mean is minus 59 "
       "with a short bar, and the predicted value is minus 40 with a longer bar; a dashed line at 144 marks the "
       "effect of gravity only. For the trip west four small dots lie between 266 and 284, the observed mean is 273 "
       "and the predicted value 275, both above a dashed line at 179 for gravity only.")


@figure("r1-06-flights", size=(4.0, 2.6), aspect="auto", alt=ALT)
def flights(c):
    f = ph.Frame(c, (0, 4.4), (-150, 350), box=(0, 0, 3.3, 2.2))
    f.axes("", "", xticks=list(X0), xticklabels=["", ""], yticks=[-100, 0, 100, 200, 300], grid=False)
    for x, name in zip(X0, ("flown east", "flown west")):
        c.text(f(x, -150), name, pos="below", gap=5)
    c.text(f(0, 350) + (0, 0.25), "time gained (ns)", pos="right", gap=4)
    for i, x in enumerate(X0):
        c.path([f(x - 0.65, GRAV[i]), f(x + 0.65, GRAV[i])], color="ink", width=style.CTRL, dash="dashed")
        for j, (e, w) in enumerate(CLOCKS):
            f.point(x - 0.5 + 0.07 * j, (e, w)[i], color="ink", r=1.2)
        f.errorbars([x], [MEAN[i]], yerr=[SPREAD[i]], color="accent", r=2.2)
        f.errorbars([x + 0.5], [SUM[i][0]], yerr=[SUM[i][1]], color="ink", r=2.2, hollow=True)
    c.text(f(X0[0], MEAN[0] - SPREAD[0]), "observed", pos="below", color="accent", gap=4)
    c.text(f(X0[0] + 0.5, SUM[0][0] + SUM[0][1]), "predicted", pos="above", gap=4)
    c.text(f(X0[1], GRAV[1]), "gravity only", pos="below", gap=4)
