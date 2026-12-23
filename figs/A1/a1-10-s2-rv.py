"""A1, Chapter 10, fig:mwy-s2-rv. The radial velocity of S2 against time, the measured points and the Kepler orbit.

The points are the 44 radial velocities of S2 of gillessen2017 (Table 5, data/A1/gravity-s2): 3 with Keck (hollow)
and 41 with the VLT (SINFONI, filled), from 2000.5 to 2016.5, with their errors. Positive is away from us. VizieR
labels the column heliocentric while the paper fits in the local standard of rest; toward the Galactic centre the two
differ by about 11 km/s, a tenth of the width of a dot here. The curve is the radial velocity of the elements of S2
in Table 3 of the same paper, at the distance R0 = 8.32 kpc of that fit (_a1_10c.radial_velocity). After the last
point, 2016.5, it is dashed: the swing of 2018 was predicted by these elements and measured in 2018 by GRAVITY
(gravity2018), whose velocities are not published as a table. At each pericentre (2002.33 and 2018.33) the velocity
swings within months from about +4000 km/s, receding, to about -2000 km/s, approaching.

The program checks that the curve passes the data: the rms of the residuals is under 45 km/s, and the model of 2018
peaks at +4070 km/s in 2018.2 and dips to -1890 km/s in 2018.7.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _a1_10c import elements, radial_velocity, stars, velocities

S2 = elements(stars()["S2"])
R0_FIT = 8320.0                      # pc, the distance of the fit of gillessen2017
OBS = velocities()
T = np.array([r["epoch_yr"] for r in OBS])
V = np.array([r["rv_kms"] for r in OBS])
EV = np.array([r["e_rv_kms"] for r in OBS])
INST = [r["instrument"] for r in OBS]
RMS = float(np.sqrt(np.mean((radial_velocity(S2, T, R0_FIT) - V) ** 2)))
TT = np.linspace(2017.5, 2019.5, 20001)
VV = radial_velocity(S2, TT, R0_FIT)
assert len(OBS) == 44 and INST.count("Keck") == 3 and T.max() < 2016.6
assert RMS < 45, RMS
assert abs(VV.max() - 4070) < 10 and abs(TT[VV.argmax()] - 2018.22) < 0.01
assert abs(VV.min() + 1890) < 10 and abs(TT[VV.argmin()] - 2018.69) < 0.01

ALT = ("A graph of the velocity of S2 along the line of sight, in kilometres per second, against the year, from "
       "2000 to 2020. Points with error bars, from 2000 to 2016, follow a curve that stays between about minus 400 "
       "and plus 400 for most of the orbit, falling slowly, and swings sharply near 2002: up to about plus 1200 in "
       "2000 and down to about minus 1500 in 2003. The curve continues dashed past the last point to the next "
       "pericentre in 2018, where it shoots up to about plus 4000 and then down to about minus 1900 within a few "
       "months. Dashed vertical lines mark the pericentres of 2002 and 2018.")


@figure("a1-10-s2-rv", size=(FULL, 2.7), aspect="auto", alt=ALT)
def s2_rv(c):
    f = ph.Frame(c, (2000, 2020), (-2500, 4500), box=(0.0, 0.0, 4.6, 2.3))
    f.axes("t", r"v_r", r"\mathrm{yr}", r"\mathrm{km/s}", xticks=[2000, 2004, 2008, 2012, 2016, 2020],
           yticks=[-2000, 0, 2000, 4000], grid=True, over=(0.12, 0.1))
    for tp in (S2[5], S2[5] + S2[6]):
        c.segment(f(tp, -2500), f(tp, 4500), color="muted", width=style.CTRL, dash="dashed")
    c.text(f(S2[5], -2500), "pericentre", pos="above right", gap=2, color="muted")
    c.text(f(S2[5] + S2[6], -2500), "pericentre", pos="above left", gap=2, color="muted")
    t1 = np.linspace(2000.0, T.max(), 3001)
    c.curve(f.pts(t1, radial_velocity(S2, t1, R0_FIT)), color="accent")
    t2 = np.linspace(T.max(), 2020.0, 1001)
    c.curve(f.pts(t2, radial_velocity(S2, t2, R0_FIT)), color="accent", dash="dashed")
    for t, v, e, inst in zip(T, V, EV, INST, strict=True):
        c.segment(f(t, v - e), f(t, v + e), color="ink", width=style.CONSTR)
        c.point(f(t, v), color="ink", hollow=inst == "Keck", r=1.5 if inst == "Keck" else 1.1)
    c.text(f(2017.4, 4070), "predicted", pos="left", gap=0, color="accent")
    # the legend
    for j, (name, hollow) in enumerate((("VLT", False), ("Keck", True))):
        p = f(2009.0, 3800 - 600 * j)
        c.point(p, color="ink", hollow=hollow, r=1.5 if hollow else 1.1)
        c.text(p, name, pos="right", gap=4)
