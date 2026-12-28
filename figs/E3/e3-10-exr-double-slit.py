"""E3, Chapter 10, fig:dif-exr-double-slit. Two slits of finite width: the fringes inside the pattern of one slit.

Two slits a = 0.040 mm wide with centres d = 0.120 mm apart, a wall L = 2.0 m away, red light of lambda = 650 nm.
On the wall at the height y (small angles, sin theta = y / L) the irradiance is
I / I_0 = cos^2(pi d y / (lambda L)) sinc^2(pi a y / (lambda L)), sinc b = sin b / b, from -75 to 75 mm (accent).
The dashed curve is the envelope sinc^2(pi a y / (lambda L)), the pattern of one slit (eq:dif-slit).

Asserted: the fringes are lambda L / d = 10.83 mm apart and the envelope falls to zero at lambda L / a = 32.5 mm;
since d = 3 a, the orders m = +-3 of the fringes land on those zeros, and the bright fringes inside the central band
are the five orders -2 to 2. No numbers are printed (the exercise asks for them).
"""

import numpy as np

from _e3_10b import W, sinc2
from phb.figlib import figure, style
from phb.figlib import physics as ph

LAM, L = 650e-6, 2000.0     # mm
A, D = 0.040, 0.120         # mm
YM = 75.0
DY = LAM * L / D            # the spacing of the fringes
Y0 = LAM * L / A            # the first zero of the envelope
assert round(DY, 2) == 10.83 and round(Y0, 1) == 32.5
assert abs(3 * DY - Y0) < 1e-9
INSIDE = [m for m in range(-10, 11) if abs(m * DY) < Y0 - 1e-9]
assert INSIDE == [-2, -1, 0, 1, 2]

YS = np.linspace(-YM, YM, 3001)


def env(y):
    return sinc2(np.pi * A * np.asarray(y, float) / (LAM * L))


def pattern(y):
    return np.cos(np.pi * D * np.asarray(y, float) / (LAM * L)) ** 2 * env(y)


assert float(pattern(0.0)) == 1.0 and abs(float(pattern(3 * DY))) < 1e-20 and abs(float(env(Y0))) < 1e-20

ALT = ("A graph of irradiance against the height y on the wall, in millimetres from minus 75 to 75. A dashed "
       "envelope, the pattern of one slit, has a tall central band and small side bands. Inside it a solid curve "
       "rises and falls in narrow fringes of equal spacing, their tops touching the dashed curve: five bright "
       "fringes fill the central band, and the fringes on either side of it are faint.")


@figure("e3-10-exr-double-slit", size=(W(0.75), 1.9), alt=ALT)
def exr_double_slit(c):
    f = ph.Frame(c, (-YM, YM), (0.0, 1.05), box=(0, 0, 3.2, 1.9))
    f.axes("y", r"I/I_0", xunit="mm", xticks=[-75, -50, -25, 0, 25, 50, 75], yticks=[0, 0.5, 1], grid=False,
           over=0.12)
    f.curve((YS, env(YS)), color="ink", width=style.CTRL, dash="dashed")
    f.curve((YS, pattern(YS)), color="accent", width=style.CURVE)
