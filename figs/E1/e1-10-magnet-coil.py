"""E1, Chapter 10, fig:far-magnet-coil. A magnet, a coil and a meter: Faraday's experiment of 17 October 1831 in
the form of the school lab; not to scale.

In each panel the coil lies along the x axis and its two ends go down to a meter with a dial whose zero is in the
middle. (a) The north pole moves toward the coil: the flux through the coil grows and the needle swings to the right.
(b) The magnet rests inside the coil (its letters are left out under the turns; the tinted half is N): the flux
does not change and the needle stays at zero. (c) The magnet moves away: the flux falls and the needle swings to the
left. The side of the swing only has to be opposite in (a) and (c).
"""

import math

from _e1_10 import coil, magnet

from phb.figlib import FULL, figure, style

X0, X1, YC, RC = 0.95, 2.15, 0.6, 0.36     # the coil
LM, WM = 0.9, 0.3                          # the magnet
XM, YM, RD = 1.55, -0.55, 0.34             # the dial of the meter
SWING = {"toward": +1, "at rest": 0, "away": -1}     # the needle: right, zero, left
assert SWING["toward"] == -SWING["away"] != 0 and SWING["at rest"] == 0

ALT = ("Three panels, each with a bar magnet on the left, north pole to the right, a coil on the right and a meter "
       "with a dial below the coil. (a) The magnet moves toward the coil and the needle swings to the right. "
       "(b) The magnet rests inside the coil and the needle stays at zero. (c) The magnet moves away and the needle "
       "swings to the left.")


def dial(c, swing):
    """A meter: a box, a half-circle scale with its zero in the middle, and a needle turned by swing * 35 deg."""
    c.rounded_rect(XM - 0.5, YM - 0.14, XM + 0.5, YM + 0.48, 0.06, color="ink", width=style.CURVE, fill="white")
    c.arc((XM, YM), RD, 30, 150, color="ink", width=style.CONSTR)
    for a in range(30, 151, 20):
        k = 0.1 if a == 90 else 0.06
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        c.segment((XM + RD * u[0], YM + RD * u[1]), (XM + (RD + k) * u[0], YM + (RD + k) * u[1]), color="ink",
                  width=style.CONSTR)
    a = math.radians(90 - 35 * swing)
    c.segment((XM, YM), (XM + 0.95 * RD * math.cos(a), YM + 0.95 * RD * math.sin(a)), color="ink",
              width=style.VECTOR)
    c.circle((XM, YM), 0.03, color="ink", fill="ink")


def panel(c, case):
    if case == "at rest":
        magnet(c, (0.5 * (X0 + X1), YC), length=LM, width=WM, letters=False)     # the tint marks N
    else:
        xm = -0.2
        magnet(c, (xm, YC), length=LM, width=WM)
        d = 0.3 * SWING[case]
        c.arrow((xm - d, YC + 0.38), (xm + d, YC + 0.38), color="ink", width=style.VECTOR, label=r"\mathbf{v}",
                pos="above")
    coil(c, X0, X1, YC, RC, 6)
    xl, xr = X0 - 0.16, X1 + 0.16
    c.path([(X0, YC + RC), (xl, YC + RC), (xl, YM + 0.17), (XM - 0.5, YM + 0.17)], color="ink", width=style.CURVE)
    c.path([(X1, YC + RC), (xr, YC + RC), (xr, YM + 0.17), (XM + 0.5, YM + 0.17)], color="ink", width=style.CURVE)
    dial(c, SWING[case])
    c.caption = case


@figure("e1-10-magnet-coil", size=(FULL, 1.95), panels=3, alt=ALT)
def magnet_coil(a, b, c):
    for p, case in zip((a, b, c), SWING, strict=True):
        panel(p, case)
