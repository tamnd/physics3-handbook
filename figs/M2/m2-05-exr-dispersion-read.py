"""M2, Chapter 5, fig:chn-exr-dispersion-read (exr:chn-dispersion-read). Made-up readings for the exercise: the
angular frequencies of the eleven modes of a chain of gliders 0.20 m apart with fixed ends L = 2.40 m apart, against
k_n = n pi/L. They are omega_n = 2 omega_0 sin(n pi/24) for omega_0 = 4.0 rad/s (1.04, 2.07, 3.06, 4.00, 4.87, 5.66,
6.35, 6.93, 7.39, 7.73, 7.93 rad/s), each moved by up to 0.04 rad/s, with error bars of 0.10 rad/s. The solution reads
1.04 and 2.09 rad/s for the first two points and 5.68 rad/s for the sixth. The grid is every 1 rad/m and 0.5 rad/s."""

import math

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("A graph of the angular frequency omega in radians per second, from 0 to 9, against the wave number k in "
       "radians per metre, from 0 to 16, on a fine grid. Eleven dots with small error bars, at k equals 1.31, 2.62 "
       "and so on up to 14.4, have omega equal to 1.04, 2.09, 3.03, 4.02, 4.85, 5.68, 6.31, 6.95, 7.38, 7.75 and "
       "7.92. The first dots lie on a straight line from the origin, and the later ones bend over and flatten out "
       "near 8.")

OMEGA = [1.04, 2.09, 3.03, 4.02, 4.85, 5.68, 6.31, 6.95, 7.38, 7.75, 7.92]
K = [n * math.pi / 2.40 for n in range(1, 12)]


@figure("m2-05-exr-dispersion-read", size=(FULL * 0.75, 2.5), alt=ALT)
def exr_dispersion_read(c):
    f = ph.Frame(c, (0, 16), (0, 9), box=(0, 0, 3.2, 2.2))
    f.axes("k", r"\omega", "rad/m", "rad/s", xticks=list(range(17)),
           xticklabels=[str(k) if k % 2 == 0 else "" for k in range(17)],
           yticks=[0.5 * i for i in range(19)], yticklabels=[str(i // 2) if i % 2 == 0 else "" for i in range(19)],
           grid=True)
    f.errorbars(K, OMEGA, yerr=0.10, r=1.4, cap=3.0)
