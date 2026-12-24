"""R1, Chapter 1, fig:gal-arms and der:gal-arms. The two arms in the frame of the ether, where the apparatus moves to
the right at v = 0.3c and light moves at c. Units: L = 1, c = 1.

(a) Along: the light leaves the lamp at 0, meets the far mirror at t1 = L/(c - v) = 1.4286, where the mirror has moved
to 1.4286, and meets the lamp again at t1 + L/(c + v) = 2.1978 = t_par, at 0.659. The apparatus is drawn at the three
times, the first two grey. (b) Across: the light runs on a slant to meet the mirror at (v t_perp/2, L) and back to
the lamp at (v t_perp, 0), with t_perp = 2L/sqrt(c^2 - v^2) = 2.0966.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

BETA, L = 0.3, 1.0
T1 = L / (1 - BETA)
T2 = L / (1 + BETA)
TPAR = T1 + T2
TPERP = 2 * L / math.sqrt(1 - BETA ** 2)
assert abs(TPAR - 2 * L / (1 - BETA ** 2)) < 1e-12 and round(TPAR, 4) == 2.1978
assert round(TPERP, 4) == 2.0966
assert abs(math.hypot(BETA * TPERP / 2, L) - TPERP / 2) < 1e-12     # light covers c t_perp / 2 on each slant
S = 1.6                            # drawing units per unit of length

ALT = ("Two drawings of the arms of the apparatus seen from the ether, with an arrow v showing that the apparatus "
       "moves to the right. In the first, along the motion, the lamp and the far mirror are drawn at three times, "
       "the earlier ones in grey. An arrow of light runs from the lamp out to where the mirror has moved, a long "
       "way, and a shorter arrow runs back to where the lamp has moved. In the second, across the motion, the arm "
       "points up; the light runs on a slant up to the mirror, which has moved to the right, and on a slant down to "
       "the lamp, making a tall triangle. The arm has length L.")


def lamp(c, x, y, color):
    c.polygon([(x - 0.12, y - 0.08), (x, y - 0.08), (x, y + 0.08), (x - 0.12, y + 0.08)], color=color,
              width=ph.PART, fill="white")


def mirror(c, p, q, color):
    c.segment(p, q, color=color, width=2.0)


@figure("r1-01-arms", size=(FULL, 2.2), panels=2, alt=ALT)
def arms(a, b):
    # (a) along the motion
    for t, col in ((0.0, "muted"), (T1, "muted"), (TPAR, "ink")):
        x = BETA * t * S
        y = 0.0
        a.segment((x, y), (x + L * S, y), color=col, width=style.CONSTR)
        lamp(a, x, y, col)
        mirror(a, (x + L * S, y - 0.15), (x + L * S, y + 0.15), col)
    a.arrow((0.0, 0.35), (T1 * S, 0.35), color="accent", width=1.1)
    a.label((T1 * S / 2, 0.35), "c", pos="above", color="accent")
    a.arrow((T1 * S, -0.35), (BETA * TPAR * S, -0.35), color="accent", width=1.1)
    a.text((BETA * TPAR * S, -0.35), "back", pos="left", color="accent")
    a.text((0.0, 0.35), "out", pos="left", color="accent")
    a.arrow((0.2, 0.9), (0.2 + 0.6, 0.9), color="ink", width=1.1)
    a.label((0.5, 0.9), "v", pos="above")
    ph.dimension(a, (L * S, -0.75), (0.0, -0.75), "L", offset=0.0)
    a.caption = "along the motion"
    # (b) across the motion
    half = BETA * TPERP / 2 * S
    for x, col in ((0.0, "muted"), (half, "muted"), (2 * half, "ink")):
        a_ = (x, 0.0)
        b.segment(a_, (x, L * S), color=col, width=style.CONSTR)
        lamp(b, x, 0.0, col)
        mirror(b, (x - 0.15, L * S), (x + 0.15, L * S), col)
    b.arrow((0.0, 0.08), (half, L * S - 0.03), color="accent", width=1.1)
    b.arrow((half, L * S - 0.03), (2 * half, 0.08), color="accent", width=1.1)
    b.label((half / 2, L * S / 2), "c", pos="left", color="accent")
    b.arrow((-0.9, 1.4), (-0.3, 1.4), color="ink", width=1.1)
    b.label((-0.6, 1.4), "v", pos="above")
    ph.dimension(b, (2 * half + 0.45, L * S), (2 * half + 0.45, 0.0), "L", offset=0.0)
    b.caption = "across the motion"
