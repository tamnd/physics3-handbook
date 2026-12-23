"""F2, Chapter 5, fig:bdg-exr-many-lines (exr:bdg-many-lines). A student's budget of the simulated phone pendulum, as
ten horizontal bars of the contributions to g in m/s^2. The student took L = 0.804 m to the middle of the phone and
g = 4 pi^2 L / T^2 with the mean period of the simulated runs of _f2_05, and listed: the class of the tape and the
readings at its two ends (0.5 mm / sqrt 3 each, through g/L); the temperature of the tape (5 K on steel, over the
0.704 m of thread); the clock (50 ppm); the sampling (0.010 s over 20 periods, triangular, for the mean of five runs);
the scatter of the five runs; the mass of the thread (0.00066 m/s^2); the damping (5e-7 of g) and the tides (3e-7 of
g). The figure prints only what the caption says: the three tape bars of 0.0035, and the combined value 0.0064 that the
student wrote. The asserts check those numbers and that the other bars lie below 0.0013.
"""

import math

from _f2_05 import PI, R3, S_MEAN, TBAR

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

LS = 0.804
GS = 4 * PI ** 2 * LS / TBAR ** 2
LINES = [
    ("the class of the tape", GS * (0.5e-3 / R3) / LS),
    ("the reading at the top", GS * (0.5e-3 / R3) / LS),
    ("the reading at the bottom", GS * (0.5e-3 / R3) / LS),
    ("the temperature of the tape", GS * 11.5e-6 * 5 / R3 * 0.704 / LS),
    ("the clock", 2 * GS * 50e-6 / R3),
    ("the sampling", 2 * GS * (0.010 / (20 * math.sqrt(6)) / math.sqrt(5)) / TBAR),
    ("the scatter of the runs", 2 * GS * S_MEAN / TBAR),
    ("the mass of the thread", 0.00066),
    ("the damping", GS * 5e-7),
    ("the tides", GS * 3e-7),
]
UC = math.sqrt(sum(v * v for _, v in LINES))
assert round(GS, 4) == 9.7940 and round(UC, 4) == 0.0064
assert all(round(v, 4) == 0.0035 for _, v in LINES[:3])
assert all(v < 0.0013 for _, v in LINES[3:]) and all(v < 1e-5 for _, v in LINES[-2:])

ALT = ("Ten horizontal bars on an axis of contribution to g in metres per second squared, from 0 to 0.004. From the "
       "top: the class of the tape, the reading at the top and the reading at the bottom, each reaching 0.0035; the "
       "temperature of the tape, the clock, the sampling, the scatter of the runs and the mass of the thread, all "
       "shorter than 0.0013; the damping and the tides, with no visible bar. Below the bars the student has written "
       "u_c = 0.0064.")


@figure("f2-05-exr-many-lines", size=(FULL, 2.6), alt=ALT)
def exr_many_lines(c):
    n = len(LINES)
    f = ph.Frame(c, (0, 0.0042), (-0.6, n), box=(0, 0, 3.0, 2.25))
    f.axes(r"u_i(g)\ (\mathrm{m/s^2})", "", "", "", xticks=(0, 0.001, 0.002, 0.003, 0.004), yticks=(),
           grid=False, over=0.05)
    for j, (name, v) in enumerate(LINES):
        y = n - 0.5 - j
        if v > 1e-5:
            c.polygon([f(0, y - 0.3), f(v, y - 0.3), f(v, y + 0.3), f(0, y + 0.3)], color="accent", width=0.5,
                      fill="accent")
        c.label(f(0, y), r"\text{%s}" % name, pos="left", gap=4)
        if j < 3:
            c.label(f(v, y), "0.0035", pos="right", gap=3)
    c.label(f(0.0042, 1.0), r"u_\mathrm{c} = 0.0064", pos="left", gap=2)
