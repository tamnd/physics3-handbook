"""A1, Chapter 10, fig:mwy-ngc3198. The mass model of NGC 3198: what the gas and the stars can hold up, and the dark
halo that the rest needs (the still picture of the moving figure mwy-halo).

The data are the 43 points of NGC 3198 in SPARC (Lelli, McGaugh and Schombert 2016, lelli2016), from 0.3 to 44.1 kpc:
the observed speed V_obs with its error, and the speeds V_gas and V_disk that the gas (with helium) and the stellar
disk would give alone (NGC 3198 has no bulge). V_disk is scaled to the mass-to-light ratio Y = 0.5 at 3.6 micrometres,
V_bar^2 = V_gas |V_gas| + 0.5 V_disk^2 is the speed of the gas and the stars together, and the halo must give the rest,
V_halo^2 = V_obs^2 - V_bar^2 (the accent dots). In the inner 1 kpc (three points) V_bar is a little more than V_obs,
within the large errors there, and V_halo is not drawn; V_gas, which is a little negative inside 3.5 kpc where the
ring of gas pulls outward, is drawn as 0 there. At the last point V_obs = 149 km/s and V_bar = 64.7 km/s, so the gas
and the stars give (64.7 / 149)^2 = 19 per cent of the pull, and V_halo = 134 km/s.
"""

import math

import numpy as np

from _a1_10b import Y_DISK, sparc
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N = sparc("NGC 3198")
R, V, EV = N["R_kpc"], N["V_obs"], N["err_V"]
GAS = np.sqrt(np.clip(N["V_gas"] * np.abs(N["V_gas"]), 0, None))
DISK = math.sqrt(Y_DISK) * N["V_disk"]
BAR = N["V_bar"]
H2 = V ** 2 - N["V_bar2"]
HALO_R, HALO_V = R[H2 > 0], np.sqrt(H2[H2 > 0])
assert len(R) == 43 and abs(R[-1] - 44.08) < 1e-9 and abs(N["V_bul"]).max() == 0
assert round(BAR[-1], 1) == 64.7 and V[-1] == 149.0 and round(100 * (BAR[-1] / V[-1]) ** 2) == 19
assert round(HALO_V[-1]) == 134 and len(HALO_R) == 40 and list(R[H2 <= 0]) == [0.32, 0.64, 0.96]

ALT = ("A graph of the rotation speed of the galaxy NGC 3198, from 0 to 180 kilometres per second, against the "
       "radius, from 0 to 45 kiloparsecs. Black dots with error bars, the observed speeds, rise to about 150 "
       "kilometres per second by 10 kiloparsecs and stay there out to 44 kiloparsecs. A grey curve for the stars "
       "of the disk rises to 100 at 7 kiloparsecs and then falls to 44. A grey dashed curve for the gas rises "
       "slowly to about 48. A black curve for the gas and the stars together peaks at 101 near 7 kiloparsecs and "
       "falls to 65 at the last point, far below the observed speeds. Red dots for the dark halo, the speed that "
       "is missing, rise steadily from near 0 at 1.3 kiloparsecs to 134 at the last point.")


@figure("a1-10-ngc3198", size=(FULL, 2.8), aspect="auto", alt=ALT)
def ngc3198(c):
    f = ph.Frame(c, (0, 46), (0, 180), box=(0.0, 0.0, 4.6, 2.4))
    f.axes("R", "V", r"\mathrm{kpc}", r"\mathrm{km/s}", xticks=list(range(0, 46, 5)),
           yticks=[0, 25, 50, 75, 100, 125, 150, 175], yticklabels=["0", "", "50", "", "100", "", "150", ""],
           over=(0.15, 0.15))
    f.curve((R, GAS), color="muted", width=style.CURVE, dash="dashed")
    f.curve((R, DISK), color="muted", width=style.CURVE)
    f.curve((R, BAR), color="ink", width=style.CURVE)
    for r, v in zip(HALO_R, HALO_V):
        c.point(f(r, v), color="accent", r=1.4)
    for r, v, e in zip(R, V, EV):
        c.segment(f(r, max(v - e, 0)), f(r, v + e), color="ink", width=style.CTRL)
        c.point(f(r, v), color="ink", r=1.3)
    c.text(f(30, 148), "observed", pos="above", gap=4)
    c.text(f(38, 133), "dark halo", pos="below", gap=4, color="accent")
    c.text(f(27, 72), "gas + stars", pos="above", gap=3)
    c.text(f(13, 0.707 * 124), "stars", pos="below left", gap=2, color="mutedtext")
    c.text(f(22, 41), "gas", pos="below", gap=3, color="mutedtext")
