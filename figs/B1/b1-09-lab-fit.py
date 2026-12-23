"""B1, Chapter 9, fig:mus-lab-fit, Section 6 (the lab). Simulated readings of the string lab, not measurements: a
plain steel wire of 0.4318 mm (mu = 1.150 g/m for 7850 kg/m^3), L = 600 mm, an empty bucket of 0.40 kg and one to
five litres of water; the model pitch sqrt(F_T)/(2 L sqrt(mu)) plus a gaussian error of 0.6 Hz (seed 9), rounded to
0.1 Hz. The rows are typed here as printed in the table of the lab. The line is the least squares line through
zero, slope s = sum(x f)/sum(x^2) = 24.66 Hz/N^(1/2), with x = sqrt(m g), g = 9.81 m/s^2."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A graph of the frequency in hertz, from 0 to 200, against the square root of the tension in square root "
       "newtons, from 0 to 8. Five dots between about 3.7 and 7.3 on the horizontal axis and 91 and 180 hertz lie "
       "close to a straight line that starts at the origin. The line is labelled with its slope, 24.66 Hz per "
       "square root newton.")

G = 9.81
ROWS = [(1.42, 91.2), (2.40, 119.4), (3.41, 142.9), (4.43, 162.9), (5.40, 179.6)]     # m in kg, f simulated in Hz
X = [math.sqrt(m * G) for m, _ in ROWS]
assert [round(x, 3) for x in X] == [3.732, 4.852, 5.784, 6.592, 7.278]
S = sum(x * f for x, (_, f) in zip(X, ROWS)) / sum(x * x for x in X)
assert round(S, 2) == 24.66
MU = 1 / (4 * 0.600 ** 2 * S ** 2)
assert round(MU * 1000, 3) == 1.142


@figure("b1-09-lab-fit", size=(4.4, 2.6), aspect="auto", alt=ALT)
def lab_fit(c):
    ph.plot_frame(c, 0, 8.4, 0, 210, x=r"\sqrt{F_\mathrm{T}}", xunit=r"N^{1/2}", y=r"f_1", yunit="Hz",
                  xticks=[0, 2, 4, 6, 8], yticks=[0, 50, 100, 150, 200], grid=True)
    c.segment((0.0, 0.0), (8.2, 8.2 * S), color="accent", width=1.0)
    for x, (_, f) in zip(X, ROWS):
        c.point((x, f), color="ink", r=2.0)
    c.label((5.2, 5.2 * S - 8), r"\text{slope }24.66\,\mathrm{Hz/N^{1/2}}", pos="below right", halo=True)
