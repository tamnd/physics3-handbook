"""S15, Chapter 5, fig:pwr-saturn, from data/M1/saturn-v-as506 (msfc1969). The power P = F v of the thrust of the
first stage of the Saturn V of Apollo 11 at the events of the data (SV_POINTS of _s15_05a.py): 0 at liftoff, 66.5 GW
just before the centre engine cutoff and 53.3 GW just after it, 74.4 GW just before the outboard cutoff and 0 after
it. F is the sum of the sea-level thrusts of the engines that burn, and v the space-fixed speed of the report; the
thrust is taken along the velocity. Only the points are data; the dashed upright lines mark the cutoffs, where the
thrust falls at once. No line joins the points between the events, since the data hold nothing there.
"""

from _s15_05a import SV_POINTS, SV_TC, SV_TO

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert [round(p, 1) for _, p in SV_POINTS] == [0.0, 66.5, 53.3, 74.4, 0.0]

ALT = ("A graph of the power P in gigawatts, from 0 to 80, against the time t in seconds, from 0 to 180. A dot at 0 "
       "gigawatts near 0 seconds is marked liftoff. At 135 seconds a dot at about 66 gigawatts and a dot below it "
       "at about 53 gigawatts are joined by a dashed upright line, marked centre engine off. At 162 seconds a dot "
       "at about 74 gigawatts and a dot at 0 are joined by a dashed upright line, marked outer engines off.")


@figure("s15-05-saturn", size=(3.8, 2.1), alt=ALT)
def saturn(c):
    f = ph.Frame(c, (0, 180), (0, 80), box=(0, 0, 3.3, 1.75))
    f.axes("t", "P", "s", "GW", xticks=range(0, 181, 30), yticks=range(0, 81, 20), over=(0.2, 0.2))
    for t in (SV_TC, SV_TO):
        ps = [p for s, p in SV_POINTS if s == t]
        c.path([f(t, min(ps)), f(t, max(ps))], color="muted", width=style.CTRL, dash="dashed")
    for t, p in SV_POINTS:
        f.point(t, p, color="ink", r=2.2)
    c.text(f(SV_POINTS[0][0] + 4, 4), "liftoff", pos="above right")
    c.text(f(SV_TC - 3, 60), "centre engine off", pos="left")
    c.text(f(SV_TO + 3, 40), "outer engines off", pos="right")
