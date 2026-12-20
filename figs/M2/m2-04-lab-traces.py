"""M2, Chapter 4, fig:cpl-lab-traces (sec:cpl-coupled-pendulums). The simulated tracks of the beats for d = 0.50 m,
not a measurement, in the units of the picture (px), from 0 to 125 s. The model of the cord (_m2_04_lab.model, in
full precision from L = 0.50 m, D = 1.20 m, S = 1.22 m, d = 0.50 m and g = 9.81 m/s^2) gives h = 8.43 cm,
omega1 = 4.0976 rad/s and omega2 = 4.2817 rad/s, so T_b = 34.14 s. Bottle 1 starts aside by A = 120 px and bottle 2
at rest: x1 = A (cos omega1 t + cos omega2 t)/2 and x2 = A (cos omega1 t - cos omega2 t)/2 (eq:cpl-beats), and both
modes decay as exp(-gamma t/2) with Q = 800. The marks on the time axes are the four times of rest of bottle 1 that
were read (data/M2/cpl-coupled-pendulums/extract/rest.csv): each has the reading error of 0.5 s."""

import numpy as np

from _m2_04_lab import model, rest_times
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("Two graphs of simulated position, not a measurement, in the units of the picture against time from 0 to 125 "
       "seconds. Top, bottle 1: fast swings that start large, shrink to zero near 17 seconds, grow, shrink to zero "
       "near 51 seconds, and so on, with zeros also near 85 and 119 seconds, marked on the time axis. Bottom, bottle "
       "2: no swing at the start, its largest swings at the zeros of bottle 1, and zeros between them. The largest "
       "swings shrink a little over the two minutes.")

H, W1, W2, TB = model(0.50)
GAMMA = (W1 + W2) / 2 / 800
A = 120.0
REST = rest_times(0.50)


@figure("m2-04-lab-traces", size=(FULL, 3.2), alt=ALT)
def lab_traces(c):
    c.view(0, 10.6, 0, 6.4)
    t = np.linspace(0, 125, 5000)
    decay = A * np.exp(-GAMMA * t / 2)
    x1 = decay * (np.cos(W1 * t) + np.cos(W2 * t)) / 2
    x2 = decay * (np.cos(W1 * t) - np.cos(W2 * t)) / 2
    for (y0, y1), x, name, title in (((3.55, 5.75), x1, "x_1", "(a)"), ((0.45, 2.65), x2, "x_2", "(b)")):
        f = ph.Frame(c, (0, 125), (-150, 150), box=(1.0, y0, 9.6, y1))
        f.axes("t", name, "s", "px", xticks=list(range(0, 121, 20)), yticks=[-100, 0, 100], xat=-150, grid=False)
        c.path([f(0, 0), f(125, 0)], color="muted", width=0.4)
        f.curve((t, x), color="ink", width=0.45)
        for r in REST:
            c.path([f(r, -150), f(r, 150)], color="accent", width=0.4, dash="dotted")
            c.tick(f(r, -150), (0, 1), length=5.0, color="accent", width=1.0)
        c.text((0.15, y1 + 0.3), title, pos="right")
