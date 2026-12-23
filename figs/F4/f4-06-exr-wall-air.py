"""F4, Chapter 6, fig:pde-exr-wall-air. The wall of ex:pde-wall between air at 20 C and air at 5 C (exr:pde-wall-air).

L = 0.20 m, k = 0.72 W/(m K), h = 8 W/(m^2 K) inside and 25 W/(m^2 K) outside. The resistances add to
R = 1/8 + 0.20/0.72 + 1/25 = 0.44278 m^2 K/W, so q = 15 K/R = 33.877 W/m^2 (asserted); the faces are at 15.765 C
and 6.3551 C (dots). The straight profile in the wall (accent), continued as dashed lines, reaches the air
temperatures (dotted levels) at k/h = 9.0 cm inside and 2.88 cm outside, at x = -9 cm and x = 22.88 cm.
"""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

L, K, HI, HO, TA, TB = 0.20, 0.72, 8.0, 25.0, 20.0, 5.0
R = 1 / HI + L / K + 1 / HO
Q = (TA - TB) / R
T0, TL = TA - Q / HI, TB + Q / HO
G = (T0 - TL) / (100 * L)       # K per cm
assert round(R, 5) == 0.44278 and round(Q, 3) == 33.877 and round(T0, 3) == 15.765 and round(TL, 4) == 6.3551
assert abs(T0 + G * 100 * K / HI - TA) < 1e-9 and abs(TL - G * 100 * K / HO - TB) < 1e-9
XI, XO = -100 * K / HI, 20 + 100 * K / HO
assert round(XI, 6) == -9.0 and round(XO, 6) == 22.88

ALT = ("A graph of temperature against the depth in a wall in centimetres, the wall a grey band from 0 to 20. A "
       "coloured straight line crosses the wall from about 15.8 degrees at the inner face to about 6.4 degrees at "
       "the outer face, with dots at both faces. Dashed lines continue it out of the wall until they meet dotted "
       "levels at 20 degrees, the room air, 9 centimetres inside the inner face, and 5 degrees, the outside air, "
       "about 3 centimetres beyond the outer face.")


@figure("f4-06-exr-wall-air", size=(WIDE, 1.75), alt=ALT)
def wall_air(c):
    f = ph.Frame(c, (-14, 30), (0, 25), box=(0, 0, 3.4, 1.5))
    c.region([f(0, 0), f(20, 0), f(20, 25), f(0, 25)], color="muted", k=0.85)
    f.axes("x", "T", "cm", "°C", xticks=[-10, 0, 10, 20, 30], yticks=[0, 5, 10, 15, 20], grid=False, yat=-14)
    for x in (0, 20):
        c.path([f(x, 0), f(x, 25)], color="ink", width=style.AXIS)
    x = np.linspace(0, 20, 201)
    f.curve((x, T0 - G * x), color="accent", width=style.CURVE)
    c.path([f(XI, TA), f(0, T0)], color="ink", width=style.CTRL, dash="dashed")
    c.path([f(20, TL), f(XO, TB)], color="ink", width=style.CTRL, dash="dashed")
    c.path([f(-14, TA), f(XI, TA)], color="ink", width=style.CTRL, dash="dotted")
    c.path([f(XO, TB), f(30, TB)], color="ink", width=style.CTRL, dash="dotted")
    f.point(0, T0, r=1.8)
    f.point(20, TL, r=1.8)
    c.label(f(0, T0), "15.8\\,\\mathrm{°C}", pos="above right", size="small", gap=3)
    c.label(f(20, TL), "6.36\\,\\mathrm{°C}", pos="below left", size="small", gap=3)
    c.text(f(-7, 22.5), "room air", pos="center", size="small")
    c.text(f(26, 12), "outside", pos="center", size="small")
