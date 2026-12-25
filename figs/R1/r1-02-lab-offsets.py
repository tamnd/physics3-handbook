"""R1, Chapter 2, fig:pst-lab-offsets and lab:pst-sync. Simulated readings, not a measurement.

The model: board A counts floor(f_A t) and board B counts floor(f_B t + phi), with f_A = 125 MHz and f_B 12.4 parts
per million faster. In each exchange A notes t1 and sends an edge, which reaches B after the delay d1; B notes t2,
waits 1000 counts, notes t3 and sends an edge, which reaches A after d2; A notes t4. The offset is eq:pst-ntp. There
are 500 exchanges at random moments in one second, and a straight line is fitted to the offsets against t1/f_A.
At 8 presses of the button both boards note their counts at the same moment, and the test is the difference of the
two counts minus the offset of the line at that moment, in ns.

(a) The offsets with the long cable both ways (d1 = d2 = 50 m at 0.66c, 252.7 ns), after the first is taken away,
against the time; one exchange in 25 is drawn (20 open dots), with the line, a drift of 12.4 us each second, on
top. The unit sits in the axis name, so that the mu is set in math.
(b) The test at each press: within one count of zero with the long cable both ways, and near -124 ns, half the
difference of the two delays, when B answers over the short cable (d2 = 5.1 ns). The band of one count is a light
fill.
"""

import math
import random

from _r1_02 import COUNT, D_LONG, D_SHORT

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

FA = 1 / COUNT                    # Hz, 125 MHz
DRIFT = 12.4e-6
FB = FA * (1 + DRIFT)
PHI = 5_351_290.3                 # counts, how far B is ahead at t = 0
N, PRESSES = 500, 8
EVERY = 25                        # one exchange in 25 is drawn
assert N // EVERY == 20


def run(d1: float, d2: float, seed: int):
    """The offsets (t, delta in counts) of N exchanges, and the tests (ns) at the presses, for the delays d1 and d2."""
    rng = random.Random(seed)
    pts = []
    for _ in range(N):
        tau = rng.uniform(0.0, 1.0)
        t1 = math.floor(FA * tau)
        t2 = math.floor(FB * (tau + d1) + PHI)
        t3 = t2 + 1000
        tau3 = (t3 - PHI) / FB
        t4 = math.floor(FA * (tau3 + d2))
        pts.append((t1 / FA, ((t2 - t1) - (t4 - t3)) / 2))
    pts.sort()
    n = len(pts)
    mx = sum(p[0] for p in pts) / n
    my = sum(p[1] for p in pts) / n
    slope = sum((p[0] - mx) * (p[1] - my) for p in pts) / sum((p[0] - mx) ** 2 for p in pts)
    tests = []
    for k in range(PRESSES):
        tau = (k + 0.5) / PRESSES + rng.uniform(-0.03, 0.03)
        ca, cb = math.floor(FA * tau), math.floor(FB * tau + PHI)
        tests.append(((cb - ca) - (my + slope * (ca / FA - mx))) * COUNT * 1e9)
    return pts, slope, tests


PTS, SLOPE, TESTS = run(D_LONG, D_LONG, 1)
_, _, LOP = run(D_LONG, D_SHORT, 2)
assert round(SLOPE * COUNT * 1e6, 1) == 12.4                   # us each second
assert all(abs(x) <= 8.0 for x in TESTS)                       # within one count
assert all(abs(x + (D_LONG - D_SHORT) / 2 * 1e9) <= 8.0 for x in LOP)
assert round((D_LONG - D_SHORT) / 2 * 1e9) == 124

ALT = ("Simulated readings, two graphs side by side. The first shows the offset of board B, after the first value "
       "is taken away, in microseconds from 0 to 14, against the time from 0 to 1 second. Twenty open dots, one "
       "exchange in 25, lie on a straight line that rises by 12.4 microseconds in one second. The second shows the test at 8 presses of the button, "
       "in nanoseconds from minus 160 to 40. With the long cable both ways the filled dots lie within 8 nanoseconds "
       "of zero, inside a light band of one count. With the lopsided link the open dots lie near minus 124 nanoseconds.")


@figure("r1-02-lab-offsets", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def lab_offsets(a, b):
    f = ph.Frame(a, (0, 1), (0, 14), box=(0, 0, 2.2, 1.8))
    f.axes("t", r"\delta - \delta_1\;(\mu\mathrm{s})", "s", "", xticks=[0, 0.5, 1.0], yticks=[0, 4, 8, 12])
    d0 = PTS[0][1]
    for t, d in PTS[::EVERY]:
        f.point(t, (d - d0) * COUNT * 1e6, color="ink", r=1.6, hollow=True)
    a.path([f(0.0, SLOPE * (0.0 - PTS[0][0]) * COUNT * 1e6), f(1.0, SLOPE * (1.0 - PTS[0][0]) * COUNT * 1e6)],
           color="accent", width=style.VECTOR)
    a.label(f(0.55, 9.5), r"12.4\ \mu\mathrm{s/s}", pos="above left", color="accent")
    a.caption = "the drift of the offset"
    g = ph.Frame(b, (0.5, PRESSES + 0.5), (-160, 40), box=(0, 0, 2.2, 1.8))
    g.axes(r"\text{press}", r"\text{difference}", "", "ns", xticks=[1, 2, 3, 4, 5, 6, 7, 8], yticks=[-160, -120, -80, -40, 0, 40])
    b.region([g(0.5, -8.0), g(PRESSES + 0.5, -8.0), g(PRESSES + 0.5, 8.0), g(0.5, 8.0)], color="muted", k=0.7)
    b.path([g(0.5, -124.0), g(PRESSES + 0.5, -124.0)], color="muted", width=style.CONSTR, dash="dashed")
    for k, (x, y) in enumerate(zip(TESTS, LOP)):
        g.point(k + 1, x, color="accent", r=2.0)
        g.point(k + 1, y, color="ink", r=2.0, hollow=True)
    b.text(g(4.5, 8.0), "same cable both ways", pos="above", gap=3, color="accent")
    b.text(g(4.5, -124.0), "lopsided link", pos="above", gap=6)
    b.caption = "the test with the button"
