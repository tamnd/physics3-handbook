"""M1, Chapter 1, fig:exr-lift-record. The vertical acceleration of a lift for Problem exr:lift-record.

+0.80 m/s^2 for 2.5 s, 0 for 10 s, -0.80 m/s^2 for 2.5 s (offset of the sensor removed). The top speed is 2.0 m/s and the
climb 25 m.
"""

from _m1_01 import Frame

from phb.figlib import WIDE, figure

STEPS = [(0, 2.5, 0.8), (2.5, 12.5, 0.0), (12.5, 15.0, -0.8)]
assert abs(sum((b - a) * v for a, b, v in STEPS)) < 1e-12 and abs(0.8 * 2.5 - 2.0) < 1e-12

ALT = ("An acceleration graph against time from 0 to 15 seconds: 0.8 metres per second squared from 0 to 2.5 "
       "seconds, zero from 2.5 to 12.5 seconds, and minus 0.8 from 12.5 to 15 seconds.")


@figure("m1-01-exr-lift-record", size=(WIDE, 2.0), alt=ALT)
def lift(c):
    f = Frame(c, (0, 16.5), (-1.0, 1.0), (0, 0, 9.0, 3.2))
    f.axes(ylabel="a\\,(\\mathrm{m/s^2})", xticks=[2.5, 12.5, 15], yticks=[-0.8, 0.8],
           xticklabels=["2.5", "", ""], yticklabels=["-0.8", "0.8"], xat=0.0)
    pts = []
    for a, b, v in STEPS:
        pts += [f(a, v), f(b, v)]
    pts.append(f(16.0, 0))
    c.curve([f(-0.0, 0)] + pts[:-1] + [f(15.0, 0), f(16.0, 0)], color="accent")
    # the step lines at 12.5 s and 15 s go below the axis, so their numbers go above it
    for t, lab in ((12.5, "12.5"), (15.0, "15")):
        c.label(f(t, 0), lab, pos="above", size="footnotesize", gap=2.6, tick=True)
