"""M2, Chapter 6, fig:weq-speed-tension. The wave speed v = sqrt(F_T/mu) against the tension, on logarithmic scales.

Three strings of _m2_06: the steel guitar string (mu = 5.55e-4 kg/m), the lab rope (0.080 kg/m) and the heavy rope
(0.20 kg/m). On logarithmic scales each is a straight line of slope 1/2. The dots are the guitar string at 70 N
(355 m/s, ex:weq-guitar) and the heavy rope at 10 m/s (20 N, ex:weq-rope-tension).
"""

import math

from _m2_06 import FT_GUITAR, MU_GUITAR, MU_HEAVY, MU_LAB, S1, S2, S3, V_GUITAR

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the wave speed against the tension, both on logarithmic scales from 1 to 1000 newtons and from 1 "
       "to 3000 metres per second. Three parallel straight lines rise to the right: the guitar string at the top, "
       "the lab rope in the middle, and the heavy rope at the bottom. A dot on the top line marks the guitar string "
       "at 70 newtons, and a dot on the bottom line marks the heavy rope at 10 metres per second.")

LINES = ((MU_GUITAR, S1, "guitar string"), (MU_LAB, S2, "lab rope"), (MU_HEAVY, S3, "heavy rope"))


def lv(lf, mu):
    return 0.5 * (lf - math.log10(mu))


@figure("m2-06-speed-tension", size=(FULL * 0.8, 2.6), alt=ALT)
def speed_tension(c):
    f = ph.Frame(c, (0, 3), (0, 3.5), box=(0, 0, 3.6, 2.6))
    f.axes("F_\\mathrm{T}", "v", "N", "m/s", xticks=(0, 1, 2, 3), xticklabels=("1", "10", "100", "1000"),
           yticks=(0, 1, 2, 3), yticklabels=("1", "10", "100", "1000"), over=0.25)
    for mu, col, name in LINES:
        top = min(3.0, 2 * 3.5 + math.log10(mu))
        pts = f.curve(lambda lf, mu=mu: lv(lf, mu), 0, top, color=col)
        if mu == MU_HEAVY:
            c.text(f(2.6, lv(2.6, mu)), name, pos="below right", color=col)
        else:
            c.text(pts[-1], name, pos="right", color=col)
    f.point(math.log10(FT_GUITAR), math.log10(V_GUITAR), color=S1, r=2.4)
    f.point(math.log10(MU_HEAVY * 10.0 ** 2), 1.0, color=S3, r=2.4)
    c.segment(f(0, 1.0), f(math.log10(20), 1.0), color="muted", width=style.CONSTR, dash="dotted")
    c.segment(f(math.log10(20), 0), f(math.log10(20), 1.0), color="muted", width=style.CONSTR, dash="dotted")
