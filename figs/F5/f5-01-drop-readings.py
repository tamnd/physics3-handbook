"""F5, Chapter 1, fig:gop-drop-readings. The simulated readings of the lab of a phone in free fall.

The readings are simulated, not measured (_f5_01_drop, seed 1224). (a) The magnitude of the acceleration in the
first of five drops, at 400 Hz for 1.5 s: 9.81 m/s² in the hand, close to zero in flight from 0.5875 to 0.9950 s
(the run that interval finds below the threshold of 3 m/s², shaded), then the cushion. (b) The intervals of the five
drops against the number of the drop, with sqrt(2h/g) = 0.403924 s for h = 0.800 m and a band of plus or minus
0.76 ms, the uncertainty that the reading of the mark gives it.
"""

from _f5_01_drop import EDGES, RECORDS, TF, THR, TIMES, UT_H

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T1, A1 = RECORDS[0][0], RECORDS[0][1]
S1, E1 = EDGES[0]
assert f"{S1:.4f}" == "0.5875" and f"{E1:.4f}" == "0.9950" and 44 < max(A1) < 46

ALT = ("Two graphs. (a) The magnitude of the acceleration, from 0 to 50 m/s², against time from 0 to 1.5 s. A trace "
       "runs level at about 10 until 0.59 s, drops to near zero until 0.99 s, where a shaded strip marks the fall, "
       "then rises to a peak near 45 and rings down to about 10. A dashed line at 3 is labelled threshold. (b) The "
       "interval of free fall, from 0.400 to 0.410 s, against the drop, 1 to 5. Five dots stand at 0.4075, 0.4025, "
       "0.4050, 0.4050 and 0.4050 s. A straight line at 0.4039 s runs inside a narrow shaded band; the dot at 0.4025 s"
       " lies below the band and the other four above it.")


@figure("f5-01-drop-readings", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def drop_readings(a, b):
    f = ph.Frame(a, (0, 1.5), (-9, 50), box=(0, 0, 2.3, 1.7))
    f.axes("t", "|a|", "s", "m/s^2", xticks=[0, 0.5, 1, 1.5], yticks=[0, 10, 20, 30, 40, 50], grid=False,
           xat=-9)
    a.region([f(S1, 0), f(E1, 0), f(E1, 48), f(S1, 48)], color="accent", k=0.85)
    f.curve((list(T1), list(A1)), color="ink", width=style.CTRL)
    a.segment(f(0.02, THR), f(1.48, THR), color="accent", width=style.CONSTR, dash="dashed")
    a.text(f(0.3, THR), "threshold", pos="below", color="accent")
    a.text(f((S1 + E1) / 2, 48), "free fall", pos="below", color="accent")
    a.caption = "readings of drop 1"

    g = ph.Frame(b, (0.4, 5.6), (0.4, 0.41), box=(0, 0, 2.3, 1.7))
    g.axes("\\text{drop}", "\\text{interval}", "", "s", xticks=[1, 2, 3, 4, 5],
           yticks=[0.400, 0.402, 0.404, 0.406, 0.408, 0.410],
           yticklabels=["0.400", "0.402", "0.404", "0.406", "0.408", "0.410"], grid=False, xat=0.4)
    b.region([g(0.6, TF - UT_H), g(5.4, TF - UT_H), g(5.4, TF + UT_H), g(0.6, TF + UT_H)], color="accent", k=0.8)
    b.segment(g(0.6, TF), g(5.4, TF), color="accent", width=style.CTRL)
    for k, x in enumerate(TIMES):
        g.point(k + 1, x, r=1.8)
    b.label(g(5.4, TF - UT_H), "\\sqrt{2h/g}", pos="below left", color="accent")
    b.caption = "five intervals"
