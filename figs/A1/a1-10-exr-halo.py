"""A1, Chapter 10, fig:mwy-exr-halo (problem 10.11, a disk needs a halo). The rotation curve that the stars of the
disk would give alone, against the measured curve of the Milky Way.

The curve is that of a thin exponential disk (Freeman 1970) of mass 5e10 solar masses (blandhawthorn2016) and scale
length 2.6 kpc, alone: v^2 = 4 pi G Sigma0 Rd y^2 [I0(y) K0(y) - I1(y) K1(y)], y = R / (2 Rd), Sigma0 = M / (2 pi Rd^2),
from freeman() of _a1_10b.py. It peaks at 179 km/s at R = 5.6 kpc (2.15 Rd), gives 170 km/s at the Sun and 159 at 10
kpc, and falls to 96 km/s at 25 kpc, near the 93 km/s of a point mass of 5e10. The dots with error bars are the 38
points of Eilers et al. 2019 (eilers2019): 229 km/s at 8.2 kpc and 198 km/s at 24.8 kpc, twice the speed of the disk.
"""

import numpy as np

from _a1_10b import M_STARS, eilers, freeman
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

RD = 2.6
RS = np.linspace(0.0, 25.5, 256)
VS = np.array([freeman(r, M_STARS, RD) for r in RS])
FINE = np.linspace(4.5, 7.0, 251)
VF = np.array([freeman(r, M_STARS, RD) for r in FINE])
R_PEAK, V_PEAK = float(FINE[VF.argmax()]), float(VF.max())
ER, EV, ELO, EHI = eilers()
assert round(V_PEAK) == 179 and round(R_PEAK, 1) == 5.6 and round(R_PEAK / RD, 2) == 2.15, (R_PEAK, V_PEAK)
assert round(freeman(8.2, M_STARS, RD)) == 170 and round(freeman(10, M_STARS, RD)) == 159
assert round(freeman(25, M_STARS, RD)) == 96
assert all(EV[ER > 10] - [freeman(r, M_STARS, RD) for r in ER[ER > 10]] > 60)

ALT = ("A graph of the circular speed, from 0 to 250 kilometres per second, against the distance from the centre of "
       "the Galaxy, from 0 to 26 kiloparsecs. A smooth curve for a disk of stars only, of 5 times 10 to the 10 "
       "solar masses, rises from 0 to a peak of 179 kilometres per second at 5.6 kiloparsecs and then falls slowly, "
       "to 96 at 25 kiloparsecs. Black dots with error bars, the measured speeds, run from 5 to 25 kiloparsecs "
       "between about 230 and 200 kilometres per second, above the curve everywhere and about twice as high at the "
       "far end.")


@figure("a1-10-exr-halo", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def exr_halo(c):
    f = ph.Frame(c, (0, 26), (0, 250), box=(0.0, 0.0, 3.4, 2.1))
    f.axes("R", "v_c", r"\mathrm{kpc}", r"\mathrm{km/s}", xticks=[0, 5, 10, 15, 20, 25],
           yticks=[0, 50, 100, 150, 200, 250], over=(0.12, 0.12))
    f.curve((RS, VS), color="accent", width=style.CURVE)
    for r, v, lo, hi in zip(ER, EV, ELO, EHI):
        c.segment(f(r, v - lo), f(r, v + hi), color="ink", width=style.CTRL)
        c.point(f(r, v), color="ink", r=1.2)
    c.text(f(12.5, 221), "measured", pos="below", gap=6)
    c.text(f(17, freeman(17, M_STARS, RD)), "disk of stars only", pos="below left", gap=2, color="accent")
