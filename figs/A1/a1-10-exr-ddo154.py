"""A1, Chapter 10, fig:mwy-exr-ddo154, for a problem of section 05. The dwarf galaxy DDO 154: its observed rotation
curve and the curve that its gas and stars give, for a problem on how much of the mass they hold at the last point.

The 12 points of DDO 154 in SPARC (Lelli, McGaugh and Schombert 2016, lelli2016), from 0.49 to 5.92 kpc: V_obs with
its error, and V_bar^2 = V_gas |V_gas| + 0.5 V_disk^2, the gas (with helium) and the stellar disk at the mass-to-light
ratio 0.5 (DDO 154 has no bulge). At the last point V_obs = 45.5 km/s and V_bar = 16.3 km/s (of it 15.6 from the gas),
so the gas and the stars hold (16.3 / 45.5)^2 = 13 per cent of the mass inside 5.92 kpc. The grid lets the reader read
the two speeds.
"""

import numpy as np

from _a1_10b import sparc
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

D = sparc("DDO 154")
R, V, EV, BAR = D["R_kpc"], D["V_obs"], D["err_V"], D["V_bar"]
assert len(R) == 12 and R[-1] == 5.92 and V[-1] == 45.5 and abs(D["V_bul"]).max() == 0
assert round(BAR[-1], 1) == 16.3 and round(100 * (BAR[-1] / V[-1]) ** 2) == 13 and D["V_gas"][-1] == 15.64
assert (D["V_gas"] > 0).all()

ALT = ("A graph of the rotation speed of the dwarf galaxy DDO 154, from 0 to 60 kilometres per second, against the "
       "radius, from 0 to 6.5 kiloparsecs, with grid lines every 10 kilometres per second and every kiloparsec. "
       "Black dots with error bars, the observed speeds, rise from 14 kilometres per second at 0.5 kiloparsec to "
       "48 at 4.9 kiloparsecs and end at 45.5 at 5.9 kiloparsecs. A curve for the gas and the stars together rises "
       "from 9 to a broad top of 19 near 4 kiloparsecs and ends at 16 at the last point.")


@figure("a1-10-exr-ddo154", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def exr_ddo154(c):
    f = ph.Frame(c, (0, 6.5), (0, 60), box=(0.0, 0.0, 3.4, 2.0))
    f.axes("R", "V", r"\mathrm{kpc}", r"\mathrm{km/s}", xticks=[0, 1, 2, 3, 4, 5, 6],
           yticks=[0, 10, 20, 30, 40, 50, 60], over=(0.12, 0.12))
    f.curve((np.concatenate([[0.0], R]), np.concatenate([[0.0], BAR])), color="accent", width=style.CURVE)
    for r, v, e in zip(R, V, EV):
        c.segment(f(r, v - e), f(r, v + e), color="ink", width=style.CTRL)
        c.point(f(r, v), color="ink", r=1.4)
    c.text(f(2.0, 36), "observed", pos="above left", gap=3)
    c.text(f(3.0, 18), "gas + stars", pos="above", gap=5, color="accent")
