"""Q1, Chapter 9, fig:frh-opening. Kurve 3 of Franck and Hertz (1914), Fig. 3 on page 462 of the paper, as read from
the scan (data/Q1/franck-hertz1914): the current to the collector in scale divisions of the galvanometer against the
accelerating voltage between the hot wire and the net. The readings are joined by straight lines. The maximum of each
hump is its highest reading (the mean of two equal readings), and the two spacings are marked.
The program checks the three maxima, 4.76 V, 9.55 V and 14.59 V, and the spacings 4.79 V and 5.04 V of the text.
"""

from _q1_01 import rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of a current in scale divisions from 0 to 350 against the accelerating voltage from 0 to 16 V. Dots "
       "joined by straight lines rise from 0 to a peak of about 168 at 4.76 V, fall to about 40 near 5.8 V, rise to a "
       "higher peak of about 270 at 9.55 V, fall to about 76 near 11.2 V and rise to a third peak of about 335 at 14.59 "
       "V before they fall again. Dashed vertical lines mark the three peaks. Double arrows between them are labelled "
       "4.79 V and 5.04 V.")

PTS = [(float(r["voltage_V"]), float(r["current_div"])) for r in rows("franck-hertz1914", "kurven")
       if r["curve"] == "3"]


def maxima(pts):
    """The voltage of the highest reading of each hump (the mean voltage of equal highest readings)."""
    out = []
    for i in range(1, len(pts) - 1):
        if pts[i][1] > pts[i - 1][1] and pts[i][1] >= pts[i + 1][1]:
            j = i
            while pts[j + 1][1] == pts[i][1]:
                j += 1
            out.append(sum(p[0] for p in pts[i:j + 1]) / (j + 1 - i))
    return out


PEAKS = maxima(PTS)
assert [f"{v:.2f}" for v in PEAKS] == ["4.76", "9.55", "14.59"]
GAPS = [b - a for a, b in zip(PEAKS, PEAKS[1:])]
assert [f"{v:.2f}" for v in GAPS] == ["4.79", "5.04"]
TOP = {round(v, 2): max(y for x, y in PTS if abs(x - v) < 0.1) for v in PEAKS}


@figure("q1-09-opening", size=(FULL, 2.9), alt=ALT)
def opening(c):
    g = ph.Frame(c, (0, 16), (0, 350), box=(0, 0, 8.0, 4.0))
    g.axes("V_\\mathrm{a}", "", "V", xticks=range(0, 17, 2), yticks=range(0, 351, 50), grid=False)
    c.text(g(0, 350) + (0.15, 0.3), "current (scale divisions)", pos="right", size="footnotesize")
    for v in PEAKS:
        c.segment(g(v, 0), g(v, 345), color="muted", width=style.CTRL, dash="dashed")
    g.curve(([x for x, _ in PTS], [y for _, y in PTS]), color="series1", width=style.CURVE)
    for x, y in PTS:
        c.point(g(x, y), color="series1", r=1.3)
    for (a, b), d in zip(zip(PEAKS, PEAKS[1:]), GAPS):
        y = 345
        c.path([g(a, y), g(b, y)], color="ink", width=style.CTRL, arrow="<->")
        c.label(g((a + b) / 2, y), rf"{d:.2f}\ \mathrm{{V}}", pos="above", size="footnotesize", gap=2)
