"""E1, Chapter 11, fig:lac-power-triangle. The power triangle of the motor of ex:lac-motor: 1.50 kW at 230 V with the
power factor 0.80. The long side is the apparent power V_rms I_rms = 1875 V A, the side along the real axis the mean
power P = 1500 W, at the angle phi = 36.9 degrees, and the third side the reactive power 1125 V A. Drawn to scale."""

import math

from phb.figlib import WIDE, figure, style

P, PF = 1500.0, 0.80
S = P / PF
QR = math.sqrt(S ** 2 - P ** 2)
PHI = math.degrees(math.acos(PF))
assert (round(S), round(QR), round(PHI, 1)) == (1875, 1125, 36.9)
K = 1 / 600                     # drawing units per V A

ALT = ("A right triangle drawn to scale. The bottom side, 1500 watts, is the mean power. The vertical side on the "
       "right, 1125 volt amperes, is the reactive power. The long side from the bottom left corner, 1875 volt amperes, "
       "is the apparent power. The angle phi at the bottom left corner is 36.9 degrees.")


@figure("e1-11-power-triangle", size=(WIDE, 1.9), alt=ALT)
def power_triangle(c):
    o, p, q = (0, 0), (P * K, 0), (P * K, QR * K)
    c.region([o, p, q], color="accent", k=0.88)
    c.arrow(o, p, color="ink", width=1.3)
    c.arrow(p, q, color="ink", width=1.3)
    c.arrow(o, q, color="accent", width=1.3)
    c.right_angle(p, o, q)
    c.angle(o, p, q, label=r"\varphi", r=20)
    c.label((P * K / 2, 0), r"P = 1500\ \mathrm{W}", pos="below")
    c.text((P * K / 2, -0.28), "mean power", pos="below", size="small")
    c.label((P * K, QR * K / 2), r"1125\ \mathrm{V\,A}", pos="right")
    c.text((P * K + 0.1, QR * K / 2 - 0.25), "reactive power", pos="right", size="small")
    c.label((P * K / 2, QR * K / 2), r"V_\mathrm{rms}I_\mathrm{rms} = 1875\ \mathrm{V\,A}", pos="above left",
            color="accent")
    c.text((P * K / 2 - 0.35, QR * K / 2 + 0.3), "apparent power", pos="above left", size="small", color="accent")
