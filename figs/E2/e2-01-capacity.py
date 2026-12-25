"""E2, Chapter 1, fig:ckt-capacity. The charge of an Energizer 522 against its steady current.

The points are read from the curves of service time of the data sheet [energizer2019], down to 4.8 V at 21 degC:
about 600 mA h at 10 mA (60 h), 560 mA h at 25 mA (22.4 h) and 440 mA h at 50 mA (8.8 h). The dashed line is a
fixed store of 600 mA h, which would run 12 h at 50 mA. At five times the current the battery gives 440/600, about
three quarters, of the charge.
"""

from _e2_01 import CAPACITY

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

HOURS = [q / i for i, q in CAPACITY]
assert [round(h, 1) for h in HOURS] == [60.0, 22.4, 8.8]
assert abs(CAPACITY[0][1] / CAPACITY[2][0] - 12.0) < 1e-12 and abs(CAPACITY[2][1] / CAPACITY[0][1] - 0.733) < 1e-3

ALT = ("A graph of the charge that the battery gives, in milliampere hours, against the steady current, from 0 to "
       "60 milliamperes. Three points read from the data sheet: 600 at 10 milliamperes, run time 60 hours; 560 at "
       "25 milliamperes, 22.4 hours; 440 at 50 milliamperes, 8.8 hours. A dashed level line at 600 marks a fixed "
       "store of charge. The points fall below it as the current rises.")


@figure("e2-01-capacity", size=(WIDE, 2.2), alt=ALT)
def capacity(c):
    f = ph.Frame(c, (0, 60), (0, 700), box=(0, 0, 3.4, 2.0))
    f.axes("I", "Q", "mA", r"mA\,h", xticks=[0, 10, 20, 30, 40, 50, 60], yticks=[0, 200, 400, 600])
    f.curve(([0, 60], [600, 600]), color="muted", width=style.CTRL, dash="dashed")
    c.text(f(36, 600), "a fixed store", pos="above", size="footnotesize", color="muted")
    xs, ys = zip(*CAPACITY, strict=True)
    f.curve((xs, ys), color="accent", width=style.VECTOR)
    for (i, q), h in zip(CAPACITY, HOURS, strict=True):
        f.point(i, q, color="accent")
        c.label(f(i, q), rf"{h:.3g}\ \mathrm{{h}}", pos="below", size="footnotesize")
    c.text(f(30, 150), "read from the data sheet", pos="center", size="footnotesize", color="muted")
