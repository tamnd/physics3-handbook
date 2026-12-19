"""M1, Chapter 4, fig:tilt-angle-record. The record of lab:friction-tilt: the angle that a phone reads on a tilting board.

A simulated run, not a measurement. Left: one run. The board rests flat for 1 s, then a hand lifts it at about
1.5 degrees per second, a little faster and slower as hands do. The phone in its case starts to slide at 25.1 degrees.
While it slides, the phone reads a smaller angle: its accelerometer feels gravity minus the acceleration of the slide,
g (sin theta - mu_k cos theta) down the board, so the reading along the board falls to mu_k g cos theta and the
reading is arctan(mu_k) = 19.5 degrees for mu_k = 0.355. After 0.89 s (a slide of 0.40 m) the phone stops on the soft
catch, with a short jolt, and reads the angle of the board again. The reading noise is 0.1 degree, 20 samples a
second.

Right: the slip angles of ten runs, drawn from 24.6 + 1.0 N(0, 1) degrees (Noise(278)), each with an error bar of
0.3 degree for the reading at the slip. The mean is 24.6 degrees, the standard deviation 1.2 degrees and the standard
error of the mean 0.4 degree,
so mu_s = tan(24.6 deg) = 0.46 +- 0.01, the values of the lab.
"""

import math

from _m1_04 import G, Frame, Noise

from phb.figlib import FULL, figure, style

MU_K = 0.355
THETA_RUN = 25.1                       # the slip angle of the run of the left panel
SLIDE = 0.40                           # m, from the start of the slide to the catch
ACC = G * (math.sin(math.radians(THETA_RUN)) - MU_K * math.cos(math.radians(THETA_RUN)))
T_SLIDE = math.sqrt(2 * SLIDE / ACC)
READ_SLIDE = math.degrees(math.atan(MU_K))
assert abs(T_SLIDE - 0.89) < 0.01 and abs(READ_SLIDE - 19.5) < 0.05, (T_SLIDE, READ_SLIDE)


def lift(t):
    """The angle of the board: flat until 1 s, then lifted at about 1.5 degrees per second."""
    if t < 1.0:
        return 0.0
    s = t - 1.0
    return 1.5 * s + 0.6 * math.sin(0.9 * s)


# the time of the slip: the first time the board reaches THETA_RUN
T_SLIP = 1.0
while lift(T_SLIP) < THETA_RUN:
    T_SLIP += 0.001
T_STOP = T_SLIP + T_SLIDE
T_END = 22.0
assert abs(T_SLIP - 17.4) < 0.05, T_SLIP          # "about 17 seconds" in the ALT


def reading(t, rng):
    if t < T_SLIP:
        return lift(t) + rng.normal(0.1)
    if t < T_STOP:
        return READ_SLIDE + rng.normal(0.4)
    if t < T_STOP + 0.25:                 # the jolt at the catch
        return THETA_RUN + rng.normal(2.5)
    return THETA_RUN + rng.normal(0.1)    # the hand holds the board still


RUN = Noise(5)
TS = [0.05 * i for i in range(int(T_END / 0.05) + 1)]
RD = [reading(t, RUN) for t in TS]

# ten runs, the slip angle of each
rng = Noise(278)
SLIPS = [24.6 + rng.normal(1.0) for _ in range(10)]
N = len(SLIPS)
MEAN = sum(SLIPS) / N
SD = math.sqrt(sum((a - MEAN) ** 2 for a in SLIPS) / (N - 1))
SEM = SD / math.sqrt(N)
MU_S = math.tan(math.radians(MEAN))
DMU_S = SEM * math.pi / 180 / math.cos(math.radians(MEAN)) ** 2
assert abs(MEAN - 24.6) < 0.05 and abs(SEM - 0.4) < 0.05, (MEAN, SD, SEM)
assert abs(MU_S - 0.46) < 0.005 and abs(DMU_S - 0.01) < 0.004, (MU_S, DMU_S)

ALT = ("Left: a graph of the angle that the phone reads, in degrees, against time from 0 to 22 seconds. The angle is 0 "
       "for 1 second, then rises steadily to 25.1 degrees at about 17 seconds, where the phone starts to slide. "
       "During the slide of 0.9 seconds the reading drops to about 19.5 degrees; then a short jolt at the catch, and "
       "the reading returns to 25.1 degrees. Right: the slip angles of ten runs, between about 22.5 and 26.3 degrees, "
       "each with an error bar of 0.3 degree, and a horizontal line at their mean of 24.6 degrees. A note says that "
       "the runs are simulated.")


@figure("m1-04-tilt-angle-record", size=(FULL, 2.5), panels=2, ratios=(1.45, 1.0), share=False, alt=ALT)
def tilt_record(a, b):
    f = Frame(a, (0, 22), (0, 30), (0, 0, 8.4, 4.2))
    f.axes(xlabel="t\\,(\\mathrm{s})", ylabel="\\theta\\,(^\\circ)", xticks=[0, 5, 10, 15, 20],
           yticks=[0, 10, 20, 30])
    a.curve([f(t, r) for t, r in zip(TS, RD)], color="series1", width=style.CURVE)
    a.helper(f(0, THETA_RUN), f(T_SLIP, THETA_RUN))
    a.point(f(T_SLIP, THETA_RUN), color="series5", r=2.2)
    a.text(f(T_SLIP - 0.3, THETA_RUN + 1.0), "slip", pos="above left", size="small")
    a.text(f(T_STOP + 0.8, READ_SLIDE - 0.5), "sliding", pos="below right", size="small")
    a.segment(f(T_STOP + 0.9, READ_SLIDE - 1.6), f(T_SLIP + 0.5, READ_SLIDE - 0.3), color="ink", width=style.CTRL)
    a.text(f(21.5, 2.0), "simulated run", pos="left", size="small", color="mutedtext")

    g = Frame(b, (0, 11), (22, 27), (0, 0, 5.6, 4.2))
    g.axes(xlabel="\\text{run}", ylabel="\\theta_s\\,(^\\circ)", xticks=list(range(1, 11)),
           xticklabels=["1", "", "", "", "5", "", "", "", "", "10"], yticks=[22, 23, 24, 25, 26, 27],
           yat=0)
    b.segment(g(0, MEAN), g(11, MEAN), color="series2", width=style.CTRL, dash="dashed")
    for i, s in enumerate(SLIPS):
        g.errbar(i + 1, s, sy=0.3)
        g.point(i + 1, s)
    b.label(g(6.3, MEAN - 0.1), "\\bar\\theta_s = 24.6^\\circ", pos="below right", size="small",
            color="series2")
