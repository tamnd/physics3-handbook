"""B1, Chapter 1, fig:kck-shot. The best angle of a shot put. (a) The release speed against the release angle for
Athlete 1 of Linthorne (2001), from his Model B, equation (11), with his fitted values F0 = 462 N and a = 3.2 N per
degree, l = 1.65 m, v_i = 2.5 m/s and m = 7.26 kg. (b) The flight distance, equation (1) of Linthorne, against the
release angle: for Athlete 1, with the speed of (a) and the release height h = 1.68 m + (0.87 m) sin(theta) of his
Table 2, less the radius 0.06 m of the shot (solid); and for a fixed speed of 13 m/s and a fixed height of 2.1 m
(dashed). Air is left out: for a 7.26 kg shot it changes the distance by less than 1 percent, by the table of the text. The asserts check the
optimum angles and distances of the text."""

import math

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

G, MASS, F0, A, L, VI = 9.81, 7.26, 462.0, 3.2, 1.65, 2.5


def speed(deg):
    """Linthorne's Model B: the release speed for the release angle deg, in degrees."""
    f, th = F0 - A * deg, math.radians(deg)
    return math.sqrt(2 * f * L / MASS * math.sqrt(1 - (MASS * G / f) ** 2 * math.cos(th) ** 2)
                     - 2 * G * L * math.sin(th) + VI ** 2)


def height(deg):
    return 1.68 + 0.87 * math.sin(math.radians(deg)) - 0.06


def dist(v, deg, h):
    th = math.radians(deg)
    return v * math.cos(th) / G * (v * math.sin(th) + math.sqrt((v * math.sin(th)) ** 2 + 2 * G * h))


ANG = [k / 10 for k in range(0, 701)]
ATH = [(t, dist(speed(t), t, height(t))) for t in ANG]
FIX = [(t, dist(13.0, t, 2.1)) for t in ANG]
BEST_ATH, BEST_FIX = max(ATH, key=lambda p: p[1]), max(FIX, key=lambda p: p[1])
assert abs(BEST_ATH[0] - 31.2) < 0.06 and abs(BEST_ATH[1] - 16.54) < 0.005, BEST_ATH
assert abs(BEST_FIX[0] - 41.9) < 0.06 and abs(BEST_FIX[1] - 19.21) < 0.005, BEST_FIX
assert abs(speed(0) - 14.62) < 0.005 and abs(speed(60) - 9.99) < 0.005
assert abs(dist(speed(34.1), 34.1, height(34.1)) - 16.46) < 0.005

ALT = ("Two graphs against the release angle in degrees, from 0 to 70. The left graph shows the release speed of "
       "a shot-putter in metres per second, falling along a gentle curve from about 14.6 at 0 degrees to about 10 "
       "at 60 degrees and about 9 at 70 degrees. The right graph shows the distance of the throw in metres, from 4 "
       "to 20. A solid curve for the athlete peaks at about 16.5 metres near 31 degrees. A dashed curve for a fixed "
       "speed of 13 metres per second peaks higher, at about 19.2 metres, near 42 degrees. A dot marks each peak.")


@figure("b1-01-shot", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def shot(a, b):
    ph.plot_frame(a, 0, 70, 8, 16, x=r"\theta", xunit=r"^\circ", y="v", yunit="m/s", xticks=[0, 20, 40, 60],
                  yticks=[8, 10, 12, 14, 16])
    a.curve([(t, speed(t)) for t in ANG], color="series1")
    a.caption = "release speed"
    ph.plot_frame(b, 0, 70, 4, 20, x=r"\theta", xunit=r"^\circ", y="d", yunit="m", xticks=[0, 20, 40, 60],
                  yticks=[4, 8, 12, 16, 20])
    b.curve(ATH, color="series1")
    b.curve(FIX, color="series2", dash="dashed")
    for p, col in ((BEST_ATH, "series1"), (BEST_FIX, "series2")):
        b.point(p, color=col, r=2.2)
    b.text((BEST_ATH[0], BEST_ATH[1] - 0.4), "athlete", pos="below")
    b.label((BEST_FIX[0], BEST_FIX[1]), r"13\ \mathrm{m/s}", pos="above right", color="series2")
    b.caption = "distance"
