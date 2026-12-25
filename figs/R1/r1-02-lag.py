"""R1, Chapter 2, fig:pst-lag. The lag Lv/c^2 of eq:pst-lag against v from 1 m/s to 1e8 m/s, on log scales, for a
coach of 24 m, a train of 200 m and the diameter of the Earth, 12 742 km. Each is a line of slope 1. The dot is the
train of ex:pst-train-lag at 300 km/h: 0.185 ps (_r1_02).
"""

import math

from _r1_02 import V_TRAIN, lag

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

LENGTHS = ((24.0, r"24\ \mathrm{m}"), (200.0, r"200\ \mathrm{m}"), (12742e3, r"12\,742\ \mathrm{km}"))
YMIN, YMAX = -16, -1
assert YMIN < math.log10(lag(24.0, 1.0)) and math.log10(lag(12742e3, 10 ** 7.8)) < YMAX
assert round(math.log10(lag(200.0, V_TRAIN)), 2) == -12.73
# the Earth at 30 km/s, as in the text: about 4 us
assert round(lag(12742e3, 30e3) * 1e6) == 4

ALT = ("A graph on log scales of the lag L v over c squared, in seconds from 10 to the minus 16 to 10 to the minus 2, "
       "against the speed v from 1 metre per second to 10 to the 8 metres per second. Three parallel straight lines "
       "of slope 1 rise to the right, for a coach of 24 metres, a train of 200 metres, and the diameter of the "
       "Earth, 12 742 kilometres, which is highest. A dot on the 200 metre line marks the train at 300 kilometres "
       "per hour, at 0.185 picoseconds.")


def ly(L: float, lv: float) -> float:
    return math.log10(lag(L, 10 ** lv))


@figure("r1-02-lag", size=(WIDE, 2.8), aspect="auto", alt=ALT)
def lag_plot(c):
    f = ph.Frame(c, (0, 8), (YMIN, YMAX), box=(0, 0, 3.0, 2.4))
    f.axes("v", r"Lv/c^2", xunit="m/s", yunit="s", xticks=[0, 2, 4, 6, 8],
           xticklabels=["1", r"10^{2}", r"10^{4}", r"10^{6}", r"10^{8}"],
           yticks=[-16, -14, -12, -10, -8, -6, -4, -2],
           yticklabels=[r"10^{-16}", r"10^{-14}", r"10^{-12}", r"10^{-10}", r"10^{-8}", r"10^{-6}", r"10^{-4}",
                        r"10^{-2}"])
    for (L, name), col in zip(LENGTHS, ("mutedtext", "accent", "ink")):
        x1 = min(8.0, YMAX - 0.05 - math.log10(L / 299792458.0 ** 2))
        f.curve(lambda x, L=L: ly(L, x), 0, x1, color=col, n=2)
    c.label(f(5.6, ly(200.0, 5.6)), LENGTHS[1][1], pos="above left", color="accent")
    c.label(f(6.4, ly(24.0, 6.4)), LENGTHS[0][1], pos="below right", color="mutedtext")
    c.label(f(3.0, ly(12742e3, 3.0)), LENGTHS[2][1], pos="above left", color="ink")
    lv = math.log10(V_TRAIN)
    f.point(lv, ly(200.0, lv), color="accent", r=2.6)
    c.label(f(lv, ly(200.0, lv)), r"0.185\ \mathrm{ps}", pos="above left", color="accent")
