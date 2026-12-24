"""S15, Chapter 3, fig:kpe-k-against-v (sec:kpe-kinetic-energy, eq:kpe-kinetic). The kinetic energy of a body of
2.0 kg (KV_M of _s15_03a.py) against its speed, K = v^2 in joules for v in m/s, from 0 to 4.2 m/s: a parabola in
the colour of K. Dashed grey lines go up from 1, 2 and 3 m/s to the curve and across to the axis, where K is 1, 4
and 9 J (KV_K); the ticks of K are at 0, 1, 4, 9 and 16 J so that the steps can be read.
"""

from _s15_03a import COL_K, KV_K, KV_M, KV_V

from phb.figlib import figure
from phb.figlib import physics as ph


def kin(v):
    return 0.5 * KV_M * v * v


assert [kin(v) for v in KV_V] == KV_K == [1.0, 4.0, 9.0, 16.0]

ALT = ("A graph of the kinetic energy K in joules, from 0 to 18, against the speed v in metres per second, from 0 to "
       "4.4. A curve rises from the origin, slowly at first and then more and more steeply. Dashed lines go up from "
       "the speeds 1, 2 and 3 metres per second to dots on the curve, and across to the energies 1, 4 and 9 joules "
       "on the vertical axis, which has ticks at 0, 1, 4, 9 and 16.")


@figure("s15-03-k-against-v", size=(4.2, 2.6), aspect="auto", alt=ALT)
def k_against_v(c):
    f = ph.Frame(c, (0, 4.4), (0, 18))
    f.axes("v", "K", "m/s", "J", xticks=[0, 1, 2, 3, 4], yticks=[0, 1, 4, 9, 16], grid=False, over=(0.2, 1.2))
    f.curve(kin, 0, 4.2, color=COL_K)
    for v, k in zip(KV_V[:3], KV_K[:3], strict=True):
        c.helper(f(v, 0), f(v, k))
        c.helper(f(0, k), f(v, k))
        f.point(v, k, color=COL_K, r=2.0)
