"""M2, Chapter 11, exercise exr:wsp-bat-echo. A bat flies at 5.0 m/s straight toward a wall and sends out a call at
40.0 kHz. The wall receives the call as an observer at rest, then sends it back as a source at rest; the bat hears
the echo as a moving observer. Crests drawn ahead of the bat are closer together than those behind it."""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A bat at the left flies to the right toward a vertical wall with the speed 5.0 metres per second. Arcs of "
       "the call spread to the right from the bat toward the wall. Arcs of the echo come back to the left from the "
       "wall toward the bat.")


@figure("m2-11-exr-bat-wall", size=(WIDE, 1.9), alt=ALT)
def bat(c):
    B = np.array([0.0, 0.0])
    W = 5.0
    ph.wall(c, W, -1.1, 1.1, side="right")
    # call: arcs centred at earlier positions of the bat (source speed exaggerated to show the crowding)
    U = 0.35
    for n in range(1, 4):
        cx = -U * n * 0.55
        r = n * 0.55
        c.arc((cx, 0), r, -30, 30, color="accent", width=style.VECTOR)
    for n in range(1, 4):
        c.arc((2 * W, 0), W + 0.6 * n, 168, 192, color="ink", width=style.VECTOR, dash="dashed")
    ph.particle(c, B, None, color="accent")
    c.text(B, "bat", pos="left", color="ink")
    c.arrow(B + (0, 1.15), B + (1.0, 1.15), color="accent", width=1.2, label="5.0\\ \\mathrm{m/s}", pos="above")
    c.text((1.25, 0), "call", pos="right", color="accent")
    c.text((4.1, -1.65), "echo", pos="center")
    c.text((W, 1.25), "wall", pos="above")
