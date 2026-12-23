"""F4, Chapter 7, fig:sep-exr-struck (exr:sep-struck). A plucked and a struck string compared, both at L/8.

The guitar string of _f4_07. The pluck at d = L/8 gives E_n proportional to sin^2(n pi/8)/n^2. A hammer of the width
w = 1 cm at d = L/8 gives omega_n B_n = (4 v0/(n pi)) sin(n pi d/L) sin(n pi w/(2L)) and E_n = mu L (omega_n B_n)^2/4.
The energies relative to the first mode for n = 1 to 12: the pluck 1, 0.854, 0.648, 0.427, ...; the strike 1, 3.412,
5.819, 6.808, ... (asserted); mode 8 has a node at the hammer and gets nothing in either.
"""

import math

import numpy as np
from _f4_07 import L_G

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

D, W = L_G / 8, 0.01
N = np.arange(1, 13)
PL = np.array([math.sin(n * math.pi / 8) ** 2 / n ** 2 for n in N])
ST = np.array([(math.sin(n * math.pi * D / L_G) * math.sin(n * math.pi * W / (2 * L_G)) / n) ** 2 for n in N])
PL, ST = PL / PL[0], ST / ST[0]
assert [round(float(v), 3) for v in PL[:4]] == [1.0, 0.854, 0.648, 0.427]
assert [round(float(v), 3) for v in ST[:4]] == [1.0, 3.412, 5.819, 6.808]
assert PL[7] < 1e-20 and ST[7] < 1e-20 and int(ST.argmax()) == 3

ALT = ("Bars of the energy of each mode, relative to mode 1, for the modes 1 to 12 of a guitar string, all excited at "
       "an eighth of the length. Highlighted bars for a strike rise from 1 at mode 1 to a peak of 6.8 at mode 4, fall "
       "to zero at mode 8, and rise again to 6.6 at mode 12. Dots for a pluck fall from 1 at mode 1 to below 0.05 "
       "from mode 7 on.")


@figure("f4-07-exr-struck", size=(WIDE, 1.9), alt=ALT)
def exr_struck(c):
    f = ph.Frame(c, (0.3, 12.7), (0, 7.5), box=(0, 0, 3.0, 1.6))
    f.axes("n", "E_n/E_1", "", "", xticks=[1, 2, 4, 6, 8, 10, 12], yticks=[0, 2, 4, 6], grid=False)
    for n, v in zip(N, ST):
        if v > 1e-9:
            c.polygon([f(n - 0.3, 0), f(n + 0.3, 0), f(n + 0.3, v), f(n - 0.3, v)], fill="accent", color="accent",
                      width=style.CTRL)
    for n, v in zip(N, PL):
        f.point(float(n), float(v), r=2.0)
    c.text(f(4, ST[3]), "struck", pos="above", size="small", color="accent", gap=2)
    c.text(f(8, 0), "plucked", pos="above", size="small", gap=22)
