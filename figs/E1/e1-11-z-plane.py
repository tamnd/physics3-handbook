"""E1, Chapter 11, fig:lac-z-plane. The impedance Z = R + i(wL - 1/(wC)) of the circuit of ex:lac-driven (R = 10 ohm,
L = 10 mH, C = 1.0 uF) as an arrow in the complex plane, to scale, at 1.00 kHz (X = -96.3 ohm), at f0 = 1.59 kHz
(X = 0) and at 2.00 kHz (X = +46.1 ohm). The tips lie on the line Re Z = R. The angle phi of each arrow from the real
axis is the lag of the current: -84.1 degrees at 1.00 kHz, 0 at f0 and +77.8 degrees at 2.00 kHz."""

import math

from _e1_11_ac import F0, R, z_series

from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph

ZS = [(1.00e3, z_series(2 * math.pi * 1.00e3)), (F0, z_series(2 * math.pi * F0)), (2.00e3, z_series(2 * math.pi * 2.00e3))]
assert [round(z.imag, 1) for _, z in ZS] == [-96.3, 0.0, 46.1]
assert [round(math.degrees(math.atan2(z.imag, z.real)), 1) for _, z in ZS] == [-84.1, 0.0, 77.8]
S = 1 / 50                      # drawing units per ohm

ALT = ("The complex plane of impedance, with the real part across and the imaginary part up, in ohms, drawn to "
       "scale. A dashed vertical line at a real part of 10 ohms. Three arrows start at the origin and end on this "
       "line: one at minus 96 ohms for 1 kilohertz, pointing steeply down; one along the real axis, of length 10 "
       "ohms, for 1.59 kilohertz; and one at plus 46 ohms for 2 kilohertz, pointing steeply up. The angle phi of the "
       "upper arrow from the real axis is marked.")


@figure("e1-11-z-plane", size=(HALF + 0.6, 3.1), alt=ALT)
def z_plane(c):
    f = ph.Frame(c, (-20, 60), (-110, 60), box=(-20 * S, -110 * S, 60 * S, 60 * S))
    f.axes(r"\mathrm{Re}\,Z\;(\Omega)", r"\mathrm{Im}\,Z\;(\Omega)", xticks=[0, 50],
           yticks=[-100, -50, 0, 50], grid=False, xat=0, yat=0, over=(0.1, 0.1))
    c.segment(f(R, -110), f(R, 60), color="muted", width=style.CONSTR, dash="dashed")
    c.label(f(R, -110), r"\mathrm{Re}\,Z = R", pos="right", color="muted")
    names = [r"1.00\ \mathrm{kHz}", r"f_0", r"2.00\ \mathrm{kHz}"]
    for (fr, z), name, pos in zip(ZS, names, ("right", "below right", "right")):
        col = "accent" if abs(fr - 2.00e3) < 1 else "ink"
        c.arrow(f(0, 0), f(z.real, z.imag), color=col, width=1.3)
        c.label(f(z.real, z.imag), name, pos=pos, color=col)
    z2 = ZS[2][1]
    c.angle(f(0, 0), f(1, 0), f(z2.real, z2.imag), label=r"\varphi", r=16)
