"""F1, Chapter 11, fig:phe-power. The most power that a fit adult gives on a bicycle against the time of the effort,
from the model _f1_11.power_model (typical values, not a measurement), on log axes, with the points at 10 s and at
one hour. The dotted line is the power of the food of a day, _f1_11.P_PERSON.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_11 import P_PERSON, power_model

XR, YR = (1, 1e5), (50, 3000)

ALT = ("A graph on log axes of the power in watts, from 50 to 3000 up, against the time of the effort in seconds, "
       "from 1 to 100 000 across. A curve in the accent falls from near 1500 W at 1 s, through a dot at 1050 W at "
       "10 s, and levels out toward 250 W, with a dot at 256 W at 3600 s. A dotted level line near 100 W is marked "
       "food of a day, 97 W.")


def samples(n: int = 120):
    return [10 ** (5 * i / n) for i in range(n + 1)]


@figure("f1-11-power", size=(WIDE, 2.7), alt=ALT)
def power(c):
    f = Frame(c, XR, YR, (0.55, 0.35, 3.75, 2.3), logx=True, logy=True)
    f.axes(xlabel=r"$t$ (s)", ylabel=r"$P$ (W)", xticks=[1, 10, 100, 1000, 1e4, 1e5],
           yticks=[50, 100, 200, 500, 1000, 2000], xticklabels=["1", "10", "100", "1000", r"10^{4}", r"10^{5}"],
           yticklabels=["50", "100", "200", "500", "1000", "2000"])
    ts = samples()
    c.curve(f.pts(ts, [power_model(t) for t in ts]))
    f.hline(P_PERSON, color="muted", width=0.8, dash="dotted")
    c.text(f(1e5, P_PERSON), "food of a day, 97 W", pos="above left", gap=3)
    for t, words, pos in ((10, "1050 W at 10 s", "above right"), (3600, "256 W at 1 h", "below")):
        f.mark(t, power_model(t), color="accent", r=2.2)
        c.text(f(t, power_model(t)), words, pos=pos, gap=5)
