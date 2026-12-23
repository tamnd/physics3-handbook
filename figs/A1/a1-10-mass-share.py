"""A1, Chapter 10, fig:mwy-mass-share. The masses of the parts of the Milky Way, on a log scale.

Horizontal bars from 1e5 solar masses: the black hole Sgr A*, about 4.3e6; all the stars, 5e10 (blandhawthorn2016);
all the mass inside the orbit of the Sun, v^2 R / G = 1.0e11 for 230 km/s at 8.2 kpc (eq:mwy-mass-inside); all the
mass inside 50 kpc if the curve stays flat at 230 km/s, 6.1e11 (6.15e11, just under 6.2); and the whole Galaxy, its
virial mass, about 1.3e12 (blandhawthorn2016), in the accent. The stars are 4 per cent of the whole, the black
hole less than a ten-thousandth of the stars.
"""

import math

from _a1_10 import R0, V0
from _a1_10b import M_SGRA, M_STARS, M_VIRIAL, mass_inside
from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

M_SUN_ORBIT = float(mass_inside(V0, R0))
M_50 = float(mass_inside(V0, 50.0))
BARS = [("black hole Sgr A*", M_SGRA, r"$4.3\times10^{6}$"),
        ("stars", M_STARS, r"$5\times10^{10}$"),
        ("all mass inside the Sun's orbit", M_SUN_ORBIT, r"$1.0\times10^{11}$"),
        ("all mass inside 50 kpc", M_50, r"$6.1\times10^{11}$"),
        ("the whole Galaxy", M_VIRIAL, r"$1.3\times10^{12}$")]
assert round(M_SUN_ORBIT / 1e11, 1) == 1.0 and round(M_50 / 1e11, 1) == 6.1
assert round(100 * M_STARS / M_VIRIAL) == 4 and M_SGRA / M_STARS < 1e-4

ALT = ("Five horizontal bars on a log scale of mass, from 10 to the 5 to 10 to the 13 solar masses. From the top: the "
       "black hole Sgr A*, 4.3 million solar masses, a short bar; all the stars, 5 times 10 to the 10; all the "
       "mass inside the orbit of the Sun, 1.0 times 10 to the 11; all the mass inside 50 kiloparsecs, 6.1 times 10 "
       "to the 11; and the whole Galaxy, about 1.3 times 10 to the 12 solar masses, the longest bar. The stars are "
       "about 4 per cent of the whole.")

LO, HI = 5, 13
H, STEP = 0.16, 0.42


@figure("a1-10-mass-share", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def mass_share(c):
    f = ph.Frame(c, (LO, HI), (0, 1), box=(0.0, 0.0, 3.5, 1.0))
    top = (len(BARS) - 1) * STEP + 0.3
    for k, (name, m, val) in enumerate(BARS):
        y = top - k * STEP
        col = "accent" if k == len(BARS) - 1 else "ink"
        x1 = f(math.log10(m), 0)[0]
        c.path([(0, y - H / 2), (x1, y - H / 2), (x1, y + H / 2), (0, y + H / 2)], closed=True, color=col,
               width=style.CTRL, fill=tint(col, 0.75 if col == "accent" else 0.8))
        c.text((0, y + H / 2), name, pos="above right", gap=1, color=col if col == "accent" else "ink")
        c.text((x1, y), val, pos="right", gap=3, color=col)
    c.path([(0, 0), (f(HI, 0)[0] + 0.12, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, 0), (0, top + 0.3)], color="ink", width=style.AXIS)
    for e in range(LO, HI + 1):
        x = f(e, 0)[0]
        c.tick((x, 0), (0, 1))
        c.label((x, 0), f"10^{{{e}}}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((f(HI, 0)[0] + 0.12, 0), r"M\;(M_\odot)", pos="right", gap=3)
