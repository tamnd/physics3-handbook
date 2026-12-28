"""Q1, Chapter 11, fig:dbw-dg-grating-data. The plane grating beams of Davisson and Germer (Phys. Rev. 30, 705,
1927, Table II; data/Q1/davisson-germer1927): sin theta against 1/sqrt(V) for the azimuths {100} (dots), {111}
(open circles) and {110} (dark dots). The lines through the origin are eq:dbw-sqrtv-sin,
sin theta = K/(d sqrt V), with K = h/sqrt(2 m e) = 1.2264 nm V^(1/2) and the X-ray row spacings d = 0.215 nm
(slope 5.70 V^(1/2)) and 0.124 nm (slope 9.89 V^(1/2)). The program checks the printed products sqrt(V) sin theta
of the table, the two slopes and that the points lie about 1 percent below their lines.
"""

import math

from _q1_01 import E, H, M_E, rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of sine theta, from 0.80 to 1.05, against 1 over the square root of V, from 0.09 to 0.19. Two groups "
       "of points: eleven near 1 over root V of 0.15 to 0.18, from the azimuths 100 and 111, and five near 0.094 to "
       "0.101, from the azimuth 110. Each group has a straight line through the origin, labelled d equals 0.215 nm "
       "and d equals 0.124 nm, with slopes 5.70 and 9.89. Most points lie a little below their line; one open "
       "circle at 0.169 lies further below.")

K = H / math.sqrt(2 * M_E * E) * 1e9
GR = rows("davisson-germer1927", "grating")
PTS = {az: [(1 / math.sqrt(float(r["V"])), math.sin(math.radians(float(r["colatitude_deg"])))) for r in GR
            if r["azimuth"] == az] for az in ("100", "111", "110")}
for r in GR:
    prod = math.sqrt(float(r["V"])) * math.sin(math.radians(float(r["colatitude_deg"])))
    assert abs(prod - float(r["sqrtV_sin_printed"])) < 0.011, r
SL = {0.215: K / 0.215, 0.124: K / 0.124}
assert [round(s, 2) for s in SL.values()] == [5.70, 9.89]
M100 = sum(y / x for x, y in PTS["100"]) / 6
M110 = sum(y / x for x, y in PTS["110"]) / 5
assert round(M100, 3) == 5.652 and round(M110, 3) == 9.778
assert round(1 - M100 / SL[0.215], 3) == 0.009 and round(1 - M110 / SL[0.124], 3) == 0.011


@figure("q1-11-dg-grating-data", size=(FULL, 2.5), alt=ALT)
def dg_grating_data(c):
    g = ph.Frame(c, (0.09, 0.19), (0.8, 1.05), box=(0, 0, 4.6, 2.3))
    g.axes(r"1/\sqrt{V}", r"\sin\theta", r"V^{-1/2}", "", xticks=(0.09, 0.11, 0.13, 0.15, 0.17, 0.19),
           yticks=(0.8, 0.85, 0.9, 0.95, 1.0, 1.05), grid=False)
    for d, x0, x1, at, pos in ((0.215, 0.14, 0.184, 1, "right"), (0.124, 0.09, 0.106, 1, "right")):
        s = SL[d]
        lo = max(x0, 0.8 / s)
        hi = min(x1, 1.05 / s)
        g.curve(([lo, hi], [s * lo, s * hi]), color="muted", width=style.VECTOR)
        x = hi if at else lo
        c.label(g(x, s * x), rf"d = {d}\ \mathrm{{nm}}", pos=pos, size="footnotesize", gap=4)
    for az, hollow in (("100", False), ("111", True)):
        xs, ys = zip(*PTS[az], strict=True)
        for x, y in zip(xs, ys, strict=True):
            g.point(x, y, color="accent", hollow=hollow, r=2.0)
    for x, y in PTS["110"]:
        g.point(x, y, color="ink", r=2.0)
    c.text(g(0.155, 0.995), r"\{100\} and \{111\}", pos="above", size="footnotesize", gap=4)
    c.text(g(0.101, 0.9), r"\{110\}", pos="right", size="footnotesize", gap=4)
