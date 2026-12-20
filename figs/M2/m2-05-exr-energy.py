"""M2, Chapter 5, fig:chn-exr-energy (exr:chn-energy-read). A chain of seven masses started from rest with block 2
displaced: the share of mode n is proportional to omega_n^2 u_{n2}^2, i.e. to sin^2(n pi/16) sin^2(n pi/4)
(eq:chn-omega-n, eq:chn-sine-shape): 1.0, 7.3, 7.7, 0.0, 17.3, 42.7 and 24.0 %. Block 6 gives the same shares."""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

ALT = ("A bar chart of the share of the energy in percent, for the modes 1 to 7 of a chain of seven masses: 1.0, "
       "7.3, 7.7, 0, 17.3, 42.7 and 24.0 percent. Mode 4 has no bar.")

N = 7
W = [math.sin(n * math.pi / 16) ** 2 * math.sin(n * math.pi / 4) ** 2 for n in range(1, N + 1)]
SHARE = [100 * w / sum(W) for w in W]


@figure("m2-05-exr-energy", size=(FULL * 0.75, 2.3), alt=ALT)
def exr_energy(c):
    f = ph.Frame(c, (0, 7.8), (0, 50), box=(0, 0, 3.2, 2.0))
    f.axes("n", r"\text{share of the energy}", "", r"\%", xticks=list(range(1, 8)),
           yticks=[0, 10, 20, 30, 40, 50], grid=False)
    for y in (10, 20, 30, 40, 50):
        c.path([f(0, y), f(7.8, y)], color="light", width=style.GRID)
    for n, s in enumerate(SHARE, start=1):
        if s < 1e-9:
            continue
        c.path([f(n - 0.3, 0), f(n + 0.3, 0), f(n + 0.3, s), f(n - 0.3, s)], color="ink", width=style.CTRL,
               closed=True, fill=tint("muted", 0.6))
        c.label(f(n, s), f"{s:.1f}", pos="above", size="footnotesize")
