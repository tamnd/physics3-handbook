"""B1, Chapter 12, fig:saf-crash-pulse, Section 2 (crumple zones). The deceleration of the cabin of the Camry in
NHTSA test 10146, the mean of four accelerometers (_b1_12.car), in units of g. (a) Against the time after contact,
0 to 100 ms; the dashed line is the mean over the 74 ms of the stop, v0 / 0.074 s = 21.9 g. (b) Against the distance
that the cabin moved, up to the stop at 0.741 m; the shaded rectangle has the height of the mean over the distance,
v0^2 / (2 d) = 17.3 g, and so the same area as the curve. The peak is 41.7 g at 64 ms."""

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_12 import G, V0, car

T, A, V, X = car()
STOP = int(np.argmax(V <= 0))
D = float(X[STOP])
MEAN_T = V0 / T[STOP] / G
MEAN_X = V0 ** 2 / (2 * D) / G
AREA = float(np.sum(0.5 * (A[1:STOP + 1] + A[:STOP]) * np.diff(X[:STOP + 1]))) / G
assert STOP == 74 and round(D, 2) == 0.74 and round(MEAN_T, 1) == 21.9 and round(MEAN_X, 1) == 17.3
assert abs(AREA - MEAN_X * D) / (MEAN_X * D) < 0.01
assert round(float(A.max()) / G, 1) == 41.7

ALT = ("Two graphs of the deceleration in units of g, 0 to 45. Left: against the time in milliseconds, 0 to 100. "
       "The curve rises with wiggles, with peaks of about 25 near 14 ms, 28 near 25 ms and 31 near 43 ms and dips "
       "between them, climbs to a peak of about 42 at 64 ms and falls to zero near 90 ms. A dashed horizontal "
       "line at 21.9, labelled below it near 55 ms, runs from 0 to 74 ms. Right: the same deceleration against the "
       "distance in metres, 0 to 0.8. The curve shows the same three wiggles between 0.1 and 0.6 m, climbs to its "
       "peak near 0.72 m and drops at its end, 0.74 m. A shaded rectangle of height 17.3, labelled, runs from 0 "
       "to 0.74 m.")


@figure("b1-12-crash-pulse", size=(5.3, 2.3), panels=2, cols=2, share=False, aspect="auto", alt=ALT)
def crash_pulse(a, b):
    ph.plot_frame(a, 0, 100, -5, 45, x="t", y=r"a/g", xunit="ms", xticks=[0, 20, 40, 60, 80, 100],
                  yticks=[0, 10, 20, 30, 40], grid=False)
    j = T <= 0.100
    a.curve(np.stack([T[j] * 1000, A[j] / G], axis=1), color="accent", width=1.1)
    a.segment((0, MEAN_T), (74, MEAN_T), color="ink", width=0.8, dash="dashed")
    a.label((55, MEAN_T), r"21.9", pos="below", halo=True)
    a.caption = "against time"
    ph.plot_frame(b, 0, 0.8, -5, 45, x="x", y=r"a/g", xunit="m", xticks=[0, 0.2, 0.4, 0.6, 0.8],
                  yticks=[0, 10, 20, 30, 40], grid=False)
    b.region([(0, 0), (D, 0), (D, MEAN_X), (0, MEAN_X)], color="muted", k=0.7, edge="ink", width=0.5)
    b.curve(np.stack([X[:STOP + 1], A[:STOP + 1] / G], axis=1), color="accent", width=1.1)
    b.label((0.12, MEAN_X), r"17.3", pos="above", halo=True)
    b.caption = "against distance"
