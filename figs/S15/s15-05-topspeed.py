"""S15, Chapter 5, fig:pwr-topspeed (ex:pwr-topspeed, interactive=pwr-topspeed; this is the still). (a) A car at its
top speed on a level road, with the forward push F and the drag F_D of the same length (they balance), the open
arrow of its velocity, and P = F v. (b) The power P = b v^3 against the top speed v for b = 0.40 kg/m, from 0 to
70 m/s, with the points of 50 kW at 50.0 m/s and of 100 kW at 63.0 m/s (TS_* of _s15_05a.py) and dashed lines from
them to the axes.
"""

from _s15_03a import car, open_arrow
from _s15_05a import B, TS_P1, TS_P2, TS_V1, TS_V2

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (TS_P1, TS_P2) == (50e3, 100e3) and f"{TS_V1:.1f}" == "50.0" and f"{TS_V2:.1f}" == "63.0"

ALT = ("Two panels. (a) A car on a level road facing right, with an open arrow v above it. A forward arrow F from "
       "the bottom of the car and a backward arrow F_D from its front have the same length, and a label reads P = "
       "F v. (b) A graph of the power P in kilowatts, from 0 to 150, against the top speed v in metres per second, "
       "from 0 to 70. A curve P = b v cubed rises slowly and then steeply. A dot at 50 kW and 50 m/s and a dot at "
       "100 kW and 63 m/s have dashed lines down to the speed axis and across to the power axis.")


@figure("s15-05-topspeed", size=(5.3, 1.95), panels=2, ratios=(1, 1.25), alt=ALT)
def topspeed(a, b):
    a.caption = "at the top speed"
    b.caption = "power and top speed"
    ph.ground(a, -0.1, 2.3, 0.0)
    xf = 1.5
    car(a, xf, 0.0, s=1.3, fill="muted!25")
    open_arrow(a, (0.3, 0.9), (1.2, 0.9))
    a.label((0.75, 0.95), "v", pos="above", gap=4)
    tip = ph.force(a, (xf - 0.3, 0.06), (0.6, 0.0), kind="push")
    a.label(tip, "F", pos="above", gap=3)
    tip = ph.force(a, (xf, 0.25), (-0.6, 0.0), kind="drag")
    a.label(tip, "F_D", pos="above left", gap=2, color="series5")
    a.label((1.1, -0.3), "P = F v", pos="below", gap=0)
    f = ph.Frame(b, (0, 70), (0, 150), box=(0, 0, 2.6, 1.6))
    f.axes("v", "P", "m/s", "kW", xticks=range(0, 71, 10), yticks=(0, 50, 100, 150), over=(0.2, 0.2))
    f.curve(lambda v: B * v ** 3 / 1000, 0, 72.0, color="ink", label="P = b v^3", at=0.97, pos="right")
    for p, v, lab in ((TS_P1, TS_V1, r"50\,\mathrm{kW},\ 50\,\mathrm{m/s}"),
                      (TS_P2, TS_V2, r"100\,\mathrm{kW},\ 63\,\mathrm{m/s}")):
        q = p / 1000
        b.path([f(v, 0), f(v, q), f(0, q)], color="muted", width=style.CONSTR, dash="dashed")
        f.point(v, q, color="ink", r=2.0)
        b.label(f(v, q), lab, pos="above left", gap=3)
