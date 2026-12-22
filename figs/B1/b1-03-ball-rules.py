"""B1, Chapter 3, fig:bnc-ball-rules, Section 1 (measuring e). The range of e that the drop test of each sport allows,
e = sqrt(h_1 / h_0) with no air (eq:e-from-heights), from the table of the section: tennis 134.62 to 147.32 cm from
254 cm, table tennis 240 to 260 mm from 305 mm, basketball 1035 to 1085 mm from 1800 mm, and the squash ball at 45 °C
25 to 30 percent of the drop. The squash ball at 23 °C has only a lower limit, 12 percent, so e of at least 0.346,
drawn as a dot with an arrow to the right. The asserts check the ranges of the table from the heights."""

import math

from phb.figlib import figure

ROWS = [("tennis", 134.62 / 254, 147.32 / 254, 0.728, 0.762),
        ("table tennis", 240 / 305, 260 / 305, 0.887, 0.923),
        ("basketball", 1035 / 1800, 1085 / 1800, 0.758, 0.776),
        (r"squash, 45 °C", 0.25, 0.30, 0.500, 0.548)]
for _, lo, hi, elo, ehi in ROWS:
    assert round(math.sqrt(lo), 3) == elo and round(math.sqrt(hi), 3) == ehi, (lo, hi)
E23 = math.sqrt(0.12)
assert round(E23, 3) == 0.346

NAMES = [r"\text{tennis}", r"\text{table tennis}", r"\text{basketball}", r"\text{squash, }45\ ^\circ\mathrm{C}",
         r"\text{squash, }23\ ^\circ\mathrm{C}"]
X0, X1 = 0.3, 1.0
TICKS = [0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]

ALT = ("A horizontal axis of e from 0.3 to 1, with five rows above it, each named on the left. Tennis: a box from "
       "about 0.73 to 0.76. Table tennis: a box from about 0.89 to 0.92. Basketball: a narrow box from about 0.76 to "
       "0.78. Squash at 45 degrees Celsius: a box from 0.50 to about 0.55. Squash at 23 degrees Celsius: a dot at "
       "about 0.35 with an arrow to the right.")


@figure("b1-03-ball-rules", size=(4.6, 1.9), aspect="auto", alt=ALT)
def ball_rules(c):
    c.path([(X0, 0), (X1 + 0.03, 0)], color="ink", width=0.6, arrow="->")
    for t in TICKS:
        c.path([(t, 0), (t, 5.6)], color="light", width=0.4)
        c.tick((t, 0), (0, 1))
        c.label((t, 0), f"{t:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((X1 + 0.03, 0), "e", pos="right", gap=3)
    h = 0.22
    for k, (name, (_, lo, hi, _, _)) in enumerate(zip(NAMES, ROWS)):
        y = 5 - k
        a, b = math.sqrt(lo), math.sqrt(hi)
        c.region([(a, y - h), (b, y - h), (b, y + h), (a, y + h)], color="accent", edge="accent")
        c.label((X0, y), name, pos="left")
    c.point((E23, 1), color="accent", r=2.4)
    c.arrow((E23, 1), (E23 + 0.12, 1), color="accent", width=1.2)
    c.label((X0, 1), NAMES[4], pos="left")
