"""S14, Chapter 1, fig:msr-time-ladder. Times from 1 ms to one year on a log scale.

The marks: a camera shutter, 1 ms; the reaction of Bolt at the start in Berlin, 0.146 s (Graubner and Nixdorf 2011);
a blink, about 0.3 s; the 100 m of Bolt, 9.58 s; a school lesson, 45 min; a day, 86 400 s; a year, 365.25 days. Each
step of the axis multiplies the time by 10. The interactive figure msr-powers-of-ten zooms along this axis.
"""

from _s14_01 import log_axis

from phb.figlib import FULL, figure, style

DAY = 86400.0
EVENTS = [(1e-3, "camera shutter", 1, "above"), (0.146, "reaction at the start", 2, "above left"),
          (0.3, "blink", 1, "above right"), (9.58, "100 m of Bolt", 2, "above"), (45 * 60.0, "school lesson", 1, "above"),
          (DAY, "day", 2, "above"), (365.25 * DAY, "year", 1, "above")]
TIER = {1: 0.55, 2: 1.05}

ALT = ("A horizontal axis of time on a log scale from 10 to the minus 3 seconds to 10 to the 8 seconds, with a tick "
       "at each power of ten. Seven dots on the axis, from left to right: camera shutter, reaction at the start, "
       "blink, 100 m of Bolt, school lesson, day and year.")


@figure("s14-01-time-ladder", size=(FULL, 1.7), alt=ALT)
def ladder(c):
    X = log_axis(c, -3, 8, unit=0.5)
    c.label((8 * 0.5 + 0.2, 0), r"t\;(\mathrm{s})", pos="right", gap=4)
    for v, words, tier, pos in EVENTS:
        x = X(v)
        c.path([(x, 0), (x, TIER[tier] * 0.5)], color="muted", width=style.CONSTR)
        c.point((x, 0), color="accent", r=2.2)
        c.text((x, TIER[tier] * 0.5), words, pos=pos)
