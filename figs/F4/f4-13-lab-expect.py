"""F4, Chapter 13, fig:var-lab-expect. What the marble race lab should give.

(a) The distance along x (cm) against the time for a rolling marble (factor 7/5) on the lab cycloid (accent) and on
the lab ramp (ink), from the energy along each track. The ramp marble leads until 0.225 s, where the cycloid marble
passes it 7.1 cm from the start; the arrivals are at 0.603 s and 0.756 s.
(b) The five simulated times on each track (dots), with the computed times for a rolling marble (solid) and a
sliding bead (dashed): 0.603 and 0.509 s on the cycloid, 0.756 and 0.639 s on the ramp.
"""

import numpy as np
from _f4_13 import K_ROLL, walk
from _f4_13b import CYC_RUNS, DL, RAMP_RUNS, T_ROLL_C, T_ROLL_R, T_SLIDE_C, T_SLIDE_R, lab_cycloid, lab_ramp

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XC, YC = lab_cycloid()
XR, YR = lab_ramp()
TC, TR = walk(XC, YC, K_ROLL), walk(XR, YR, K_ROLL)
T_GRID = np.linspace(0.005, 0.5, 4000)
GAP = np.interp(T_GRID, TC, XC) - np.interp(T_GRID, TR, XR)
K = int(np.argmax(GAP > 0))
T_PASS = float(np.interp(0.0, GAP[K - 1:K + 1], T_GRID[K - 1:K + 1]))
X_PASS = float(np.interp(T_PASS, TC, XC))
assert round(T_PASS, 3) == 0.225 and round(X_PASS * 100, 1) == 7.1
assert abs(TC[-1] - T_ROLL_C) < 3e-4 and abs(TR[-1] - T_ROLL_R) < 3e-4 and round(T_ROLL_R - T_ROLL_C, 3) == 0.153

ALT = ("(a) A graph of the distance along the table against the time for the two rolling marbles. The ramp marble "
       "moves ahead at first while the cycloid marble drops; the cycloid marble passes it at 0.225 seconds, 7 "
       "centimetres from the start, and reaches the end, 80 centimetres along, at 0.603 seconds, against 0.756 for "
       "the ramp. (b) Five dots for each track: those of the cycloid lie near 0.62 seconds and those of the ramp "
       "near 0.78. A solid line under each group marks the rolling time and a dashed line lower down the "
       "sliding time.")


@figure("f4-13-lab-expect", size=(FULL, 2.4), panels=2, ratios=(1.3, 1.0), share=False, alt=ALT)
def expect(a, b):
    f = ph.Frame(a, (0, 0.8), (0, 85), box=(0, 0, 2.8, 2.0))
    f.axes("t", "x", "s", "cm", xticks=(0, 0.2, 0.4, 0.6, 0.8), yticks=(0, 20, 40, 60, 80))
    f.curve((TR[::20], XR[::20] * 100), color="ink")
    f.curve((TC[::200], XC[::200] * 100), color="accent")
    a.label(f(0.50, float(np.interp(0.50, TR, XR)) * 100), "ramp", math=False, pos="below right", gap=3)
    a.label(f(0.40, float(np.interp(0.40, TC, XC)) * 100), "cycloid", math=False, pos="above left", gap=3,
            color="accent")
    f.point(T_PASS, X_PASS * 100, r=2.2)
    a.label(f(T_PASS, X_PASS * 100), "passes", math=False, pos="above left", size="small", gap=4)
    for t, col in ((T_ROLL_C, "accent"), (T_ROLL_R, "ink")):
        f.point(t, DL * 100, r=2.2, color=col)
        a.path(f.pts([t, t], [0, DL * 100]), color=col, width=style.GRID, dash="dashed")
    a.label(f(T_ROLL_C, DL * 100), f"{T_ROLL_C:.3f}", pos="above", gap=4, color="accent")
    a.label(f(T_ROLL_R, DL * 100), f"{T_ROLL_R:.3f}", pos="above", gap=4)
    a.caption = "the race, computed"

    g = ph.Frame(b, (0.3, 2.7), (0.45, 0.85), box=(0, 0, 2.2, 2.0))
    g.axes("", "t", "", "s", xticks=[], yticks=(0.5, 0.6, 0.7, 0.8))
    offs = (-0.16, -0.08, 0.0, 0.08, 0.16)
    for x0, runs, roll, slide, col in ((1.0, CYC_RUNS, T_ROLL_C, T_SLIDE_C, "accent"),
                                       (2.0, RAMP_RUNS, T_ROLL_R, T_SLIDE_R, "ink")):
        b.path(g.pts([x0 - 0.35, x0 + 0.35], [roll, roll]), color=col, width=style.CTRL)
        b.path(g.pts([x0 - 0.35, x0 + 0.35], [slide, slide]), color=col, width=style.CTRL, dash="dashed")
        for dx, t in zip(offs, runs):
            g.point(x0 + dx, t, r=2.0, color=col)
    b.label(g(1.35, T_ROLL_C), "rolling", math=False, pos="right", size="small", gap=3, color="accent")
    b.label(g(1.35, T_SLIDE_C), "sliding", math=False, pos="right", size="small", gap=3, color="accent")
    b.label(g(1.0, 0.45), "cycloid", math=False, pos="below", size="small", gap=4, color="accent")
    b.label(g(2.0, 0.45), "ramp", math=False, pos="below", size="small", gap=4)
    b.caption = "five runs on each track"
