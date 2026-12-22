"""B1, Chapter 2, fig:jmp-grf-speeds. The vertical ground force over one step of the model runner of the text at
three top speeds, 6.2, 9.3 and 11.1 m/s (6.2 and 11.1 m/s are the ends of the range of the 33 runners of Weyand and
others, J Appl Physiol 89 (2000) 1991). The model: a fixed contact length L_c = 1.0 m, so t_c = L_c/v; a fixed swing
time t_sw = 0.34 s, so t_a = (t_sw - t_c)/2; the mean force over the contact from the balance of a step,
F/W = 1 + t_a/t_c; and a half sine in the contact, with peak (pi/2) F/W. The swing time comes from the means of Weyand
and others, J Appl Physiol 108 (2010) 950: F/W = 2.08 and t_c = 0.108 s give t_a = 0.117 s and t_sw = 0.341 s. The
asserts check the numbers that the text prints."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

LC, TSW = 1.0, 0.34


def step(v):
    """Contact time, aerial time, mean force per weight in the contact, peak of the half sine."""
    tc = LC / v
    ta = (TSW - tc) / 2
    mean = 1 + ta / tc
    return tc, ta, mean, math.pi / 2 * mean


SPEEDS = [(6.2, "series1"), (9.3, "series2"), (11.1, "series3")]
for v, want in ((6.2, (0.161, 0.0894, 1.55, 2.44)), (9.3, (0.108, 0.116, 2.08, 3.27)),
                (11.1, (0.0901, 0.125, 2.39, 3.75))):
    got = step(v)
    assert all(abs(a - b) < 0.006 * b for a, b in zip(got, want)), (v, got)
ta10 = (2.08 - 1) * 0.108                             # the 2010 means give the swing time
assert abs(0.108 + 2 * ta10 - TSW) < 0.002


def trace(v):
    """The force per weight against time in ms over one step: the half sine, then zero in the flight."""
    tc, ta, _, peak = step(v)
    pts = [(1000 * tc * k / 60, peak * math.sin(math.pi * k / 60)) for k in range(61)]
    return pts + [(1000 * (tc + ta), 0.0)]


ALT = ("A graph of the vertical ground force divided by the weight, from 0 to 4, against the time in milliseconds, "
       "from 0 to 250. A dashed level line marks 1, the weight. Three humps start at zero time: for 6.2 metres per "
       "second the widest and lowest, lasting about 160 milliseconds with a peak near 2.4; for 9.3 metres per second "
       "about 110 milliseconds with a peak near 3.3; for 11.1 metres per second the narrowest, about 90 "
       "milliseconds, with a peak near 3.7. After each hump the force stays at zero until the step ends, at 250, 224 "
       "and 215 milliseconds.")


@figure("b1-02-grf-speeds", size=(4.6, 2.4), aspect="auto", alt=ALT)
def grf_speeds(c):
    ph.plot_frame(c, 0, 260, 0, 4, x="t", xunit="ms", y="F_\\mathrm{N}/W", xticks=[0, 50, 100, 150, 200, 250],
                  yticks=[0, 1, 2, 3, 4])
    c.segment((0, 1), (260, 1), color="muted", dash="dashed")
    for v, col in SPEEDS:
        pts = trace(v)
        c.curve(pts, color=col)
        c.point(pts[-1], color=col)
        c.label(pts[40], rf"{v}\ \mathrm{{m/s}}", pos="right", color=col)
