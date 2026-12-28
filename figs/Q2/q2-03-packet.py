"""Q2, Chapter 3, fig:tnl-packet. One electron of 1.0 eV in a packet of 1.5 nm meets a barrier of 2.0 eV and 0.30 nm.
The packet starts at -6 nm. The density at four times, summed from 600 waves with their exact amplitudes.
"""

import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03b import Packet  # noqa: E402

P = Packet(2.0, 0.3, 1.5, -6.0)
TIMES = (0, 8, 12, 24)
STEP = 0.05
BACK, ON = (sum(P.density(x0 + STEP * i, 24) for i in range(600)) * STEP for x0 in (-30, 0.3))
assert f"{BACK:.2f} {ON:.2f} {P.t:.3f}" == "0.83 0.17 0.171"
ALT = ("Four graphs of the density above each other, for x from minus 14 to 14 nanometres. A thin grey stripe, the "
       "barrier, stands at zero. At 0 femtoseconds a smooth hill stands at minus 6. At 8 it has reached the barrier, "
       "and stripes appear in front of it. At 12 the stripes are strongest, and a small hill has come out behind. At "
       "24 a large hill is on its way back at minus 8 and a small one goes on at plus 8.")


@figure("q2-03-packet", size=(FULL, 4.2), alt=ALT)
def packet(c):
    for n, t in enumerate(TIMES):
        g = ph.Frame(c, (-14, 14), (0, 0.8), box=(0, (3 - n) * 1.95, 9.4, (3 - n) * 1.95 + 1.55))
        c.region([g(0, 0), g(0.3, 0), g(0.3, 0.8), g(0, 0.8)], color="muted", k=0.6)
        if n == 3:
            g.axes("x", r"|\psi|^2", "nm", r"nm^{-1}", xticks=[-10, -5, 0, 5, 10], yticks=[0, 0.4, 0.8],
                   over=(0.12, 0.1))
        else:
            g.axes("", "", "", "", xticks=[], yticks=[0, 0.4, 0.8], over=(0.12, 0.1))
        g.curve(lambda x, t=t: P.density(x, t), n=560, color="accent")
        c.segment(g(-14, 0), g(14, 0), color="ink", width=style.AXIS)
        c.label(g(14, 0.8), rf"{t}\,\mathrm{{fs}}", pos="below left", gap=2)
