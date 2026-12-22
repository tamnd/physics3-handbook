"""S14, Chapter 4, fig:ffa-odd-gaps. The gaps of the strobe of fig:ffa-strobe-ruler. (a) The distance fallen in each
0.1 s, 4.9, 14.7, 24.5, 34.3 and 44.1 cm; each bar is g (0.1 s)^2 = 9.81 cm taller than the one before. (b) Each gap
divided by the first: 1, 3, 5, 7 and 9 (bars), with Galileo's odd numbers for a motion from rest with a
constant acceleration, 1, 3, 5 and 7 (dots; Two New Sciences, Third Day, Theorem II, Corollary I, Crew and de Salvio 1914, p. 175;
data/S14/galileo-1638-ramp, extract/odd_numbers.csv).
"""

import csv
import os

from _s14_04a import G, STROBE_DT, STROBE_GAPS

from phb.figlib import figure, style
from phb.figlib import physics as ph

HERE = os.path.dirname(os.path.abspath(__file__))
ODD_CSV = os.path.join(HERE, "..", "..", "data", "S14", "galileo-1638-ramp", "extract", "odd_numbers.csv")
with open(ODD_CSV, newline="") as fh:
    GALILEO = [int(r["distance_in_interval"]) for r in csv.DictReader(fh)]
assert GALILEO == [1, 3, 5, 7]
RATIOS = [g / STROBE_GAPS[0] for g in STROBE_GAPS]
STEP_CM = 100 * G * STROBE_DT ** 2
assert f"{STEP_CM:.2f}" == "9.81"

ALT = ("Two bar charts side by side, each with five bars for the first to the fifth interval of 0.1 s. Left: the "
       "gap, the distance fallen in each interval, in centimetres from 0 to 50, with bars of 4.9, 14.7, 24.5, 34.3 and 44.1 "
       "that grow by equal steps. Right: the gap divided by the first gap, from 0 to 10, with bars of 1, 3, 5, 7 "
       "and 9. Dots on the tops of the first four bars mark Galileo's numbers 1, 3, 5 and 7, with a key that says "
       "Galileo, 1638.")


def bars(c, f, values, w=0.32):
    for k, v in enumerate(values, start=1):
        pts = [f(k - w, 0), f(k + w, 0), f(k + w, v), f(k - w, v)]
        c.region(pts, color="accent", k=0.55, edge="ink", width=style.CTRL)


@figure("s14-04-odd-gaps", size=(4.6, 2.0), panels=2, aspect="auto", alt=ALT)
def odd_gaps(a, b):
    f = ph.Frame(a, (0.4, 5.6), (0, 50), box=(0.0, 0.0, 1.9, 1.5))
    f.axes("", "", "", "", xticks=[1, 2, 3, 4, 5], yticks=[0, 10, 20, 30, 40, 50], grid=False)
    bars(a, f, STROBE_GAPS)
    a.text(f(0.4, 50) + (0.05, 0.12), "gap (cm)", pos="right")
    a.text(f(3.0, 0) - (0, 0.28), "interval of 0.1 s", pos="center")
    for k, v in enumerate(STROBE_GAPS, start=1):
        a.label(f(k, v), f"{v:.1f}", pos="above", size="footnotesize", tick=True, gap=2)
    g = ph.Frame(b, (0.4, 5.6), (0, 10), box=(0.0, 0.0, 1.9, 1.5))
    g.axes("", "", "", "", xticks=[1, 2, 3, 4, 5], yticks=[0, 2, 4, 6, 8, 10], grid=False)
    bars(b, g, RATIOS)
    for k, n in enumerate(GALILEO, start=1):
        g.point(k, n, r=2.6)
    b.text(g(3.0, 0) - (0, 0.28), "interval of 0.1 s", pos="center")
    b.text(g(0.4, 10) + (0.05, 0.12), "gap divided by the first gap", pos="right")
    b.point(g(0.9, 8.8), r=2.6)
    b.text(g(1.1, 8.8), "Galileo, 1638", pos="right")
