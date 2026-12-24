"""S15, Chapter 3, fig:kpe-exr-overtake (exr:kpe-overtake). The kinetic energy of a car of 1500 kg (OV_M of
_s15_03c.py) in kilojoules against its speed in km/h, from rest to 120 km/h: a parabola in the colour of K. Dashed
grey lines go up from 60, 80 and 100 km/h to dots on the curve. The reader draws the two rises of K (0 to 60 and
80 to 100 km/h), which are equal, 208 kJ each.
"""

from _s15_03a import COL_K
from _s15_03c import KMH, OV_K, OV_M, kin

from phb.figlib import figure
from phb.figlib import physics as ph


def k_kj(v_kmh):
    return kin(OV_M, v_kmh * KMH) / 1000


assert all(abs(k_kj(v) - OV_K[v] / 1000) < 1e-9 for v in (60, 80, 100)) and 830 < k_kj(120) < 835

ALT = ("A graph of the kinetic energy K of a car in kilojoules, from 0 to 900, against its speed v in kilometres per "
       "hour, from 0 to 125. A curve rises from the origin, slowly at first and then more and more steeply, to "
       "about 830 kilojoules at 120 kilometres per hour. Dashed vertical lines go up from 60, 80 and 100 kilometres "
       "per hour to dots on the curve.")


@figure("s15-03-exr-overtake", size=(4.2, 2.5), aspect="auto", alt=ALT)
def overtake(c):
    f = ph.Frame(c, (0, 125), (0, 900))
    f.axes("v", "K", "km/h", "kJ", xticks=[0, 20, 40, 60, 80, 100, 120], yticks=[0, 200, 400, 600, 800],
           grid=False, over=(6, 60))
    f.curve(k_kj, 0, 120, color=COL_K)
    for v in (60, 80, 100):
        c.helper(f(v, 0), f(v, k_kj(v)))
        f.point(v, k_kj(v), color=COL_K, r=2.0)
