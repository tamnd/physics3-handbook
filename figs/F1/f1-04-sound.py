"""F1, Chapter 4, fig:dan-sound. The speed of sound in dry air from 0 to 30 degrees C, every 5 degrees, from the
formula of Cramer (data/M2/speed-of-sound-air), against two lines of c = C sqrt(p/rho) for an ideal gas, where
p/rho = R T/M: Newton's line with C = 1 and Laplace's line with C = sqrt(1.40).
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_04 import SOUND, laplace, newton

XR, YR = (0, 30), (270, 360)
POINTS = [(t, v) for t, v in SOUND if t % 5 == 0]
assert len(POINTS) == 7 and all(abs(v - laplace(t)) < 0.6 for t, v in POINTS)
assert abs(newton(0) - 280.0) < 0.1 and abs(laplace(30) - 349.0) < 0.1

ALT = ("A graph of speed in metres per second, from 270 to 360 up, against temperature in degrees Celsius, from 0 "
       "to 30 across. Two straight, slightly rising lines: a grey lower line near 280 to 295 marked Newton, C = 1, "
       "and an upper line in the accent near 331 to 349 marked Laplace, C = square root of 1.40. Seven black dots, "
       "one every 5 degrees and marked dry air, lie on the upper line.")


@figure("f1-04-sound", size=(WIDE, 2.6), alt=ALT)
def sound(c):
    f = Frame(c, XR, YR, (0, 0, 3.3, 2.1))
    f.axes(xlabel="t (°C)", ylabel="speed (m/s)", xticks=[0, 10, 20, 30], yticks=[270, 300, 330, 360])
    c.path([f(t, newton(t)) for t in (0, 30)], color="muted", width=1.0)
    c.path([f(t, laplace(t)) for t in (0, 30)], color="accent", width=1.0)
    for t, v in POINTS:
        f.mark(t, v, color="ink", r=2.0)
    c.text(f(15, newton(15)), "Newton, $C = 1$", pos="above", gap=4, color="mutedtext")
    c.text(f(20, laplace(20)), r"Laplace, $C = \sqrt{1.40}$", pos="below right", gap=5, color="accent")
    c.text(f(10, laplace(10)), "dry air", pos="above left", gap=5)
