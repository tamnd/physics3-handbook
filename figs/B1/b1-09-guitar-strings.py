"""B1, Chapter 9, fig:mus-guitar-strings, Section 2 (the six strings of a guitar). The mass per length mu =
F_T / (2 L f_1)^2 of each string of a guitar of L = 650 mm at F_T = 70 N (tbl:mus-strings, _b1_09), on a log axis:
0.381, 0.679, 1.078, 1.921, 3.423 and 6.099 g/m for E4, B3, G3, D3, A2 and E2. The factors between neighbours are
(f/f')^2: 1.78, except 1.59 from B3 to G3. The top three are plain steel, the low three wound."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_09 import MU, NOTES

ALT = ("A graph of the mass per length in grams per metre, on a log axis from 0.2 to 10, for the six strings of a "
       "guitar, from E4 on the left to E2 on the right. Six dots rise along a nearly straight line: 0.381, 0.679, "
       "1.078, 1.921, 3.423 and 6.099. The steps between neighbours are labelled times 1.78, except times 1.59 from "
       "B3 to G3. A dashed vertical line splits the three plain strings on the left from the three wound strings on "
       "the right, and the two groups are labelled plain and wound.")

ORDER = [n for n, _ in NOTES][::-1]          # E4 B3 G3 D3 A2 E2
F = dict(NOTES)
G = [MU[n] * 1000 for n in ORDER]
FAC = [(F[ORDER[i]] / F[ORDER[i + 1]]) ** 2 for i in range(5)]
assert [round(x, 2) for x in FAC] == [1.78, 1.59, 1.78, 1.78, 1.78]
assert round(G[-1] / G[0], 1) == 16.0
YT = [0.2, 0.5, 1, 2, 5, 10]


@figure("b1-09-guitar-strings", size=(4.4, 2.7), aspect="auto", alt=ALT)
def guitar_strings(c):
    ph.plot_frame(c, 0, 6.8, math.log10(0.2), 1.0, x="", y=r"\mu", yunit="g/m", xticks=range(1, 7),
                  xticklabels=[r"\mathrm{%s}" % n for n in ORDER], yticks=[math.log10(y) for y in YT],
                  yticklabels=["%g" % y for y in YT], grid=False)
    c.segment((3.5, math.log10(0.2)), (3.5, 1.0), color="muted", width=0.7, dash="dashed")
    c.text((2.0, 0.85), "plain", pos="center", halo=True)
    c.text((5.0, 0.85), "wound", pos="center", halo=True)
    pts = [(i + 1, math.log10(g)) for i, g in enumerate(G)]
    c.polyline(pts, color="accent", width=0.9)
    for (x, y), g in zip(pts, G):
        c.point((x, y), color="ink", r=2.0)
        if x == 4:      # D3: centred above, clear of the dashed line at 3.5 and of the rising line
            c.text((3.9, y + 0.06), "%.3f" % g, pos="above")
        else:
            c.text((x - 0.06, y + 0.02), "%.3f" % g, pos="above left")
    for i, f in enumerate(FAC):
        (xa, ya), (xb, yb) = pts[i], pts[i + 1]
        c.text(((xa + xb) / 2 + 0.04, (ya + yb) / 2 - 0.03), r"$\times$%.2f" % f, pos="below right")
