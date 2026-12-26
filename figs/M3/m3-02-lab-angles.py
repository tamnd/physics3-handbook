"""M3, Chapter 2, fig:lag-lab-angles. Simulated readings of the lab of @sec:lag-double-pendulum-lab, not a
measurement: the lab model of _m3_02b (rulers of 0.300 m with holes 0.280 m apart, m = 26 g, a joint of 13 g, bolt
friction with Gamma_2 = 0.5 per second). (a) Run 1, the slow mode from rest at theta_1 = 6 degrees and theta_2 =
1.59 x 6 = 9.54 degrees: every eighth frame of a video at 240 frames a second (dots), with a scatter of 0.2 degrees
(seeded) for the reading of the marks, and the model (curves), for the first 2.5 s. (b) Two large runs from rest at
theta_1 = theta_2 = 120 degrees and at theta_1 = 120, theta_2 = 121 degrees: theta_2 against time, not wrapped. They
differ by more than 10 degrees from 1.46 s on and by more than 30 degrees from 1.87 s on."""

import math

import numpy as np

import _m3_02b as kb
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T1, Y1 = kb.lab_run(math.radians(6), math.radians(6 * 1.59), 2.5, h=1 / 2400, every=10)
FR = np.arange(0, len(T1), 8)
RNG = np.random.default_rng(1225)
NOISE = RNG.normal(0, 0.2, (len(FR), 2))
TA, YA = kb.lab_run(math.radians(120), math.radians(120), 3.0, h=2e-4, every=10)
_, YB = kb.lab_run(math.radians(120), math.radians(121), 3.0, h=2e-4, every=10)
GAP = np.degrees(np.abs(YA[:, 1] - YB[:, 1]))
assert abs(TA[np.argmax(GAP > 10)] - 1.46) < 0.02 and abs(TA[np.argmax(GAP > 30)] - 1.87) < 0.02
assert abs(np.degrees(Y1[:, 1]).max() - 9.54) < 0.01
ALT = ("Two panels. (a) A graph of the two angles in degrees, from minus 10 to 10, against the time from 0 to 2.5 "
       "seconds. Two smooth curves swing together with a period of about 1.2 seconds, theta 2 between about plus "
       "and minus 9.5 degrees and theta 1 between plus and minus 6. Dots of the readings sit on the curves. (b) A "
       "graph of theta 2 in degrees, from minus 540 to 360, against the time from 0 to 3 seconds, for two runs "
       "that start at 120 and 121 degrees. A solid and a dashed curve lie on top of each other for about a "
       "second, then part, and after 1.5 seconds they have nothing in common.")


@figure("m3-02-lab-angles", size=(FULL, 2.4), panels=2, alt=ALT)
def lab_angles(a, b):
    f = ph.Frame(a, (0, 2.5), (-10, 10), box=(0, 0, 3.0, 2.0))
    f.axes("t", r"\theta", xunit="s", yunit=r"^\circ", xticks=[0, 0.5, 1, 1.5, 2, 2.5], yticks=[-10, -5, 0, 5, 10],
           xat=-10)
    a.segment(f(0, 0), f(2.5, 0), color="ink", width=style.CTRL)
    for j, col, dash in ((1, "series1", "solid"), (0, "series2", "dashed")):
        f.curve((T1, np.degrees(Y1[:, j])), color=col, width=style.VECTOR, dash=dash)
        for i, n in enumerate(FR):
            f.point(T1[n], math.degrees(Y1[n, j]) + NOISE[i, j], color=col, r=1.3)
    # at the right ends of the curves, clear of the title of the axis
    a.label(f(2.5, math.degrees(Y1[-1, 1])), r"\theta_2", pos="right", gap=4, color="series1")
    a.label(f(2.5, math.degrees(Y1[-1, 0])), r"\theta_1", pos="right", gap=4, color="series2")
    a.caption = "run 1, the slow mode"
    g = ph.Frame(b, (0, 3), (-540, 360), box=(0, 0, 3.0, 2.0))   # run A goes down to -439 degrees
    g.axes("t", r"\theta_2", xunit="s", yunit=r"^\circ", xticks=[0, 1, 2, 3], yticks=[-540, -360, -180, 0, 180, 360],
           xat=-540)
    out = (YB[:, 1] < math.radians(-540)) | (YB[:, 1] > math.radians(360))
    m = slice(0, int(np.argmax(out)) if out.any() else len(TA))   # run B up to where it first leaves the frame
    g.curve((TA, np.degrees(YA[:, 1])), color="series1", width=style.VECTOR)
    g.curve((TA[m], np.degrees(YB[m, 1])), color="series2", width=style.VECTOR, dash="dashed")
    b.caption = r"two large runs, $1^\circ$ apart"
