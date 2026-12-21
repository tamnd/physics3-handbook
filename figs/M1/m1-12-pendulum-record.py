"""M1, Chapter 12, fig:pendulum-record. The sample record of the home lab lab:spherical-pendulum against the model.

The table of the lab gives, for four loops, the fitted semi-axes A and B, the area swept in each tenth of a period
with its spread (one standard deviation of the ten areas of one period), and the turn of the long axis in each
period. (a) The simulated area over the area pi A B / 10 of the model, with its spread, against A B: the four
points sit on 1 within their bars. (b) The turn of the long axis in each period against A B, with the line of the
theory of the next order, (3 pi / 4) A B / l^2 radians with l = 70.0 cm [olsson1981]. The program checks the numbers
that the text prints: pi A B / 10 = 12.42 cm^2 for the first loop, and the turns 1.09, 2.18, 1.21 and 4.04 degrees.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ELL = 70.0                                           # cm
A = np.array([9.96, 9.99, 14.80, 14.94])             # cm, the table of the lab
B = np.array([3.97, 7.91, 2.98, 9.81])
AREA = np.array([12.38, 24.81, 13.99, 46.24])        # cm^2, area per tenth of a period
SPREAD = np.array([0.57, 0.47, 0.57, 1.09])
TURN = np.array([1.09, 2.25, 1.23, 4.04])            # degrees per period, simulated
AB = A * B
MODEL = math.pi * AB / 10
THEORY = np.degrees(0.75 * math.pi * AB / ELL ** 2)
assert abs(MODEL[0] - 12.42) < 0.005
assert np.allclose(THEORY, [1.09, 2.18, 1.21, 4.04], atol=0.006)   # the third loop gives 1.2151
RATIO, DR = AREA / MODEL, SPREAD / MODEL
assert np.all(np.abs(RATIO - 1) < DR)                # each area agrees with the model within its spread

ALT = ("A simulated record, not a measurement. "
       "Two graphs against the product A B of the semi-axes, from 0 to 160 square centimetres, for the four loops of "
       "the lab. Left: the area per tenth of a period in the simulated record divided by pi A B over 10, with error bars; the four "
       "points lie on the dashed line at 1, within their bars. Right: the turn of the long axis in each period, in "
       "degrees; a straight line from the origin, the theory, rises to about 4.4 degrees, and the four points lie "
       "on it.")


@figure("m1-12-pendulum-record", size=(FULL, 2.4), panels=2, share=False, aspect="auto", alt=ALT)
def pendulum_record(pa, pb):
    fa = ph.Frame(pa, (0, 160), (0.9, 1.1))
    fa.axes(r"AB", r"\text{area}/(\pi AB/10)", r"cm^2", xticks=(0, 40, 80, 120, 160),
            yticks=(0.9, 0.95, 1.0, 1.05, 1.1), yticklabels=["0.90", "0.95", "1.00", "1.05", "1.10"], over=(6, 0.006))
    fa.curve(lambda x: 1.0, 0, 160, color="muted", width=style.CONSTR, dash="dashed")
    fa.errorbars(AB, RATIO, yerr=DR, color="accent")
    pa.caption = "the area per tenth of a period"

    fb = ph.Frame(pb, (0, 160), (0, 5))
    fb.axes(r"AB", r"\text{turn per period}\ (^\circ)", r"cm^2", xticks=(0, 40, 80, 120, 160),
            yticks=(0, 1, 2, 3, 4, 5), over=(6, 0.15))
    fb.curve(lambda x: math.degrees(0.75 * math.pi * x / ELL ** 2), 0, 160, color="ink", width=style.CTRL,
             label=r"(3\pi/4)\,AB/\ell^2", at=0.55, pos="above left")
    fb.errorbars(AB, TURN, color="accent")
    pb.caption = "the turn of the long axis"
