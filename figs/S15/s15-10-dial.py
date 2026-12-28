"""S15, Chapter 10, fig:rot-dial (ex:rot-convert). (a) A dial with a tick every 45 degrees: the degrees outside
and the radians inside, from 0 to 7 pi/4, and the angle of 45 degrees (pi/4 rad) shaded in the accent; under it,
360 degrees = 2 pi rad = 1 turn. (b) A spiral that turns counterclockwise from the right through 2.5 turns,
_s15_10a.CV_RAD2 = 5 pi rad, and ends pointing left, at the mark pi of the dial; the marks 2 pi and 4 pi sit where
it crosses the line to the right, after one and two full turns.
"""

import math

from _s15_10a import CV_DEG, CV_RAD2, axis_mark, unit

from phb.figlib import figure, style

import numpy as np

R = 1.0
RAD = ("0", r"\pi/4", r"\pi/2", r"3\pi/4", r"\pi", r"5\pi/4", r"3\pi/2", r"7\pi/4")
R0, R1 = 0.14, 1.05        # the spiral from R0 to R1
K = (R1 - R0) / CV_RAD2
WINDOW = (-1.55, 1.55, -1.72, 1.35)   # the same window, so the same scale, in both panels

ALT = ("Two panels. (a) A circular dial with a tick every 45 degrees. Outside the circle the ticks are marked 0, "
       "45, 90 and so on up to 315 degrees, counterclockwise from the right; inside they are marked 0, pi/4, pi/2, "
       "3 pi/4, pi, 5 pi/4, 3 pi/2 and 7 pi/4. The wedge between 0 and 45 degrees is shaded in colour. Under the "
       "dial: 360 degrees equals 2 pi rad equals 1 turn. (b) A spiral in colour starts near the centre on the "
       "right and turns counterclockwise outward through two and a half turns. A dashed line runs from the centre "
       "to the right; the spiral crosses it at marks 2 pi and 4 pi. The spiral ends with an arrow on the left, "
       "marked 5 pi rad.")


@figure("s15-10-dial", size=(4.45, 2.25), panels=2, ratios=(1.0, 1.0), alt=ALT)
def dial(a, b):
    a.caption = "a dial"
    a.view(*WINDOW)
    b.view(*WINDOW)
    b.caption = "2.5 turns"
    a.region([(0.0, 0.0)] + [tuple(0.5 * R * unit(t)) for t in np.linspace(0.0, CV_DEG, 16)])
    a.circle((0.0, 0.0), R, color="ink", width=style.CURVE)
    for k in range(8):
        t = 45 * k
        u = unit(t)
        a.segment(tuple(0.92 * R * u), tuple(1.08 * R * u), color="ink", width=style.VECTOR)
        a.label(tuple(1.08 * R * u), rf"{t}^\circ", pos=t, gap=1.5)
        a.label(tuple(0.9 * R * u), RAD[k], pos=t + 180, gap=1.5)
    axis_mark(a, (0.0, 0.0), 0.05)
    a.label((0.0, -1.56 * R), r"360^\circ = 2\pi\ \mathrm{rad} = 1\ \text{turn}", pos="center")

    t = np.linspace(0.0, CV_RAD2, 400)
    r = R0 + K * t
    b.curve(np.stack([r * np.cos(t), r * np.sin(t)], axis=1), arrow="->", width=style.CURVE)
    b.helper((0.0, 0.0), (1.15 * R, 0.0))
    axis_mark(b, (0.0, 0.0), 0.05)
    b.point((R0, 0.0), r=1.6)
    for n, s in ((1, r"2\pi"), (2, r"4\pi")):
        b.point((R0 + K * 2 * math.pi * n, 0.0), s, pos="below right", r=1.6)
    b.label((-R1, 0.0), r"5\pi\ \mathrm{rad}", pos="left", gap=3)
