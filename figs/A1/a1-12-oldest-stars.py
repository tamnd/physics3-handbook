"""A1, Chapter 12, fig:bbg-oldest-stars. The ages of the oldest clusters and stars, with their uncertainties, against
the age of the universe in the Planck model, the Hubble time and the age of a universe of matter only.

The ages, in billions of years (Gyr), with the 1-sigma (68 %) uncertainty unless the line says otherwise:
- the oldest globular clusters: 13.32 +- 0.1 (stat) +- 0.5 (sys), Valcin and others 2020 (valcin2020), from 38
  clusters; drawn with the two added in quadrature, +- 0.51;
- the globular cluster M92: 13.80 +- 0.75, Ying and others 2023 (ying2023);
- the subgiant HD 140283 by Bond and others 2013 (bond2013): 14.46 +- 0.31 from the parallax only, and "about +- 0.8"
  with the other errors (models, composition); drawn +- 0.8;
- HD 140283 again by Tang and Joyce 2021 (tang2021), with new models and an interferometric radius: 12 +- 0.5;
- the white dwarfs of the globular cluster M4, Hansen and others 2004 (hansen2004): best fit 12.1, with a lower limit
  of 10.3 at 95 % confidence; the paper gives no 1-sigma bar, so the figure draws the point and the one-sided limit.
The lines: the age of the universe in the Planck model, 13.787 +- 0.020 Gyr (planck2020, Table 2, TT,TE,EE+lowE+
lensing+BAO, the value of refs/planck2020.yaml), drawn as a band of its true width; the Hubble time 1/H0 for
H0 = 67.4 km/s/Mpc, 14.51 Gyr; the age of a universe of matter only with the same H0, (2/3)/H0 = 9.67 Gyr (dashed).

Numbers checked below: 1/H0 = 14.51 Gyr and (2/3)/H0 = 9.67 Gyr (977.79 Gyr km/s/Mpc / H0); every object with a
1-sigma bar is within 1 sigma of 13.79 Gyr or younger (Bond 2013 is 0.84 sigma above, M92 0.02 sigma above); every
object, and the 95 % limit of M4, is older than the matter-only age.
"""

import math

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

import _a1_12 as s

H0 = 67.4
T_H = s.MPC / (H0 * 1000) / s.GYR          # the Hubble time in Gyr
T_M = 2 / 3 * T_H                          # matter only
AGE, AGE_ERR = 13.787, 0.020               # planck2020, with BAO
assert abs(T_H - 14.51) < 0.005 and abs(T_M - 9.67) < 0.005, (T_H, T_M)

# label, age, error (None for a one-sided limit), the 95 % lower limit or None
OBJECTS = [
    ("oldest globular clusters, 2020", 13.32, math.hypot(0.1, 0.5), None),
    ("globular cluster M92, 2023", 13.80, 0.75, None),
    ("star HD 140283, 2013", 14.46, 0.8, None),
    ("star HD 140283, 2021", 12.0, 0.5, None),
    ("white dwarfs of M4, 2004", 12.1, None, 10.3),
]
assert abs(OBJECTS[0][2] - 0.51) < 0.005
for _, t, e, lo in OBJECTS:
    assert t > T_M and (lo or t - e) > T_M
    if e:
        assert (t - AGE) / e < 0.85, (t, e)
assert abs((14.46 - AGE) / 0.8 - 0.84) < 0.01 and abs((13.80 - AGE) / 0.75 - 0.02) < 0.01

XR = (9.0, 16.0)
ROW = 0.62                                 # the rows, top to bottom, in cm

ALT = ("A chart of the ages of five old objects in billions of years, on a scale from 9 to 16, against three vertical "
       "lines. The oldest globular clusters are 13.3 plus or minus 0.5; the cluster M92 is 13.8 plus or minus 0.8; "
       "the star HD 140283 is 14.5 plus or minus 0.8 in a study of 2013 and 12.0 plus or minus 0.5 in one of 2021; "
       "the white dwarfs of M4 give 12.1, with a lower limit of 10.3. The age of the universe, 13.79, is a thin band; "
       "the Hubble time, 14.5, is a solid line; the age of a universe of matter only, 9.7, is a dashed line, younger "
       "than every object.")


@figure("a1-12-oldest-stars", size=(WIDE, 2.55), aspect="auto", alt=ALT)
def oldest_stars(c):
    n = len(OBJECTS)
    top = (n + 0.9) * ROW
    f = ph.Frame(c, XR, (0, top), box=(4.0, 0, 10.6, top))
    # the x axis only, with its name below the numbers, so that en and vi take the same width
    c.path([f(XR[0], 0), f(XR[1], 0) + (0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    for t in range(9, 17):
        c.tick(f(t, 0), (0, 1))
        c.label(f(t, 0), f"{t}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(f(sum(XR) / 2, 0) + (0, -0.42), r"\text{age}\;(\mathrm{Gyr})", pos="below", size="footnotesize")
    # the three lines, from the axis to the top
    c.path([f(AGE - AGE_ERR, 0), f(AGE + AGE_ERR, 0), f(AGE + AGE_ERR, top), f(AGE - AGE_ERR, top)], closed=True,
           fill=tint("accent", 0.35), color=None)
    c.path([f(AGE, 0), f(AGE, top)], color="accent", width=style.CURVE)
    c.path([f(T_H, 0), f(T_H, top)], color="ink", width=style.CONSTR)
    c.path([f(T_M, 0), f(T_M, top)], color="ink", width=style.CONSTR, dash="dashed")
    c.text(f(AGE, top) + (-0.05, 0.08), "age 13.79", pos="above left", size="footnotesize")
    c.label(f(T_H, top) + (0.05, 0.08), r"1/H_0 = 14.5", pos="above right", size="footnotesize")
    c.text(f(T_M, (n + 0.45) * ROW) + (0.08, 0), "matter only 9.7", pos="right", size="footnotesize")
    for i, (name, t, e, lo) in enumerate(OBJECTS):
        y = (n - i - 0.4) * ROW
        c.text((0.0, f(XR[0], y)[1]), name, pos="right", size="footnotesize", gap=0)
        if e:
            f.errorbars([t], [y], None, [e], color="ink", r=1.8, cap=2.4)
        else:
            c.path([f(lo, y), f(t, y)], color="ink", width=style.CTRL, dash="dotted")
            c.path([f(lo, y) + (0, -0.08), f(lo, y) + (0, 0.08)], color="ink", width=style.CTRL)
            f.point(t, y, color="ink", r=1.8)
            c.text(f((lo + t) / 2, y) + (0, 0.03), r"95 \% lower limit", pos="above", size="footnotesize")
