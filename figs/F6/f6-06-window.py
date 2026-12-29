"""F6, Chapter 6, fig:mce-window. The sum of the autocorrelation as the window grows.

The sum tau(W) = 1/2 + sum of rho(k) for k = 1 to W, for the AR(1) chain of 2^20 steps with phi = 0.9, from
sims/F6/bootstrap/out/ar1-window.csv, as dots for W from 1 to 400, and the exact 1/2 + 9 (1 - 0.9^W) as a line. The
dashed line is the exact 9.5 and the rising line W/5. Sokal's window is the first W with W >= 5 tau(W): W = 47, with
tau = 9.278. For windows from 50 to 400 the sum stays between 8.96 and 9.34.
"""
import numpy as np

from _f6_06 import AR, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = table("ar1-window.csv")
W, TAU = T["w"], T["tau"]
assert len(W) == 400 and np.allclose(T["exact"], 0.5 + 9 * (1 - 0.9 ** W), atol=6e-5)
STOP = int(W[np.argmax(W >= 5 * TAU)])
assert STOP == AR["window"] == 47 and round(TAU[STOP - 1], 3) == AR["tau"]
LATE = TAU[W >= 50]
assert (round(float(LATE.min()), 2), round(float(LATE.max()), 2)) == (8.96, 9.34)

ALT = ("A graph of the summed autocorrelation, from 0 to 12, against the window from 0 to 400 steps. The dots "
       "rise steeply from 1.4 along a smooth exact curve and level off near 9.3 by a window of about 40, just "
       "below a dashed line at 9.5, then wander slowly between 8.96 and 9.34. A straight line rises from the origin "
       "with the slope 1/5 and crosses the dots at a window of 47, marked with a larger dot labelled W = 47.")


@figure("f6-06-window", size=(FULL, 2.2), aspect="auto", alt=ALT)
def window(c):
    f = ph.Frame(c, (0, 400), (0, 12), box=(0, 0, 4.4, 1.8))
    f.axes("W", "\\hat\\tau(W)", "", "", xticks=[0, 100, 200, 300, 400], yticks=[0, 3, 6, 9, 12], grid=False,
           over=0.1)
    c.segment(f(0, 9.5), f(400, 9.5), color="muted", width=style.GRID, dash="dashed")
    c.label(f(400, 9.5), "9.5", pos="above left", size="footnotesize")
    f.curve(lambda w: w / 5, 0, 60, color="ink", width=style.CTRL)
    f.curve(lambda w: 0.5 + 9 * (1 - 0.9 ** w), 1, 400, color="accent", width=style.VECTOR)
    for w, t in zip(W, TAU):
        f.point(float(w), float(t), r=0.7, color="ink")
    f.point(STOP, float(TAU[STOP - 1]), r=2.2, color="accent", label="W = 47", pos="below right")
    c.label(f(60, 12), "W/5", pos="right", size="footnotesize")
