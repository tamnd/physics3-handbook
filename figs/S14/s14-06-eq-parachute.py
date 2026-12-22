"""S14, Chapter 6, fig:fst-eq-parachute. A parachutist at a steady 5.0 m/s straight down (ex:fst-parachute, made-up
values: PARA_M = 75 kg, PARA_V = 5.0 m/s of _s14_06b, weight 736 N).

(a) The parachute, its lines and the parachutist, with her velocity (open arrow). (b) The parachutist as a box, with
the two forces on her drawn from her centre: the pull of the lines up and her weight down, with the same length
(equilibrium). The small push of the air on her body is left out, as in the example.
"""

import math

from _s14_02a import open_arrow
from _s14_06b import PARA_V

from phb.figlib import figure
from phb.figlib import physics as ph

assert PARA_V == 5.0
CX, CY, CW, CH = 0.0, 1.55, 0.62, 0.32   # the canopy: centre of its rim, half width, height
L = 0.6                                  # the length of the two force arrows

ALT = ("Two drawings. (a) A parachute canopy, shaped like a dome, with four lines that run down from its rim to a "
       "stick figure of the parachutist. To the right, an open arrow points straight down, marked 5.0 m/s. (b) The "
       "parachutist as a box. An arrow marked pull of the lines points up from the centre of the box, and an arrow "
       "marked weight points down from the centre. The two arrows have the same length.")


@figure("s14-06-eq-parachute", size=(4.2, 2.3), panels=2, share=True, alt=ALT)
def eq_parachute(a, b):
    n = 40
    dome = [(CX + CW * math.cos(math.pi * k / n), CY + CH * math.sin(math.pi * k / n)) for k in range(n + 1)]
    rim = [(CX - CW + 2 * CW * k / n, CY + 0.06 * math.sin(math.pi * k / n)) for k in range(n + 1)]
    a.path(dome + rim, color="ink", closed=True, fill="muted!35")
    ph.person(a, (0.0, 0.05), h=0.85)
    harness = (0.0, 0.66)
    for x in (-CW, -0.22, 0.22, CW):
        a.path([(x, CY), harness], color="muted", width=0.5)
    open_arrow(a, (0.95, 1.25), (0.95, 0.45), color="ink", w=0.035, head=0.13)
    a.label((0.95, 0.85), r"5.0\ \mathrm{m/s}", pos="right", gap=4)
    ph.block(b, (0.0, 0.8), w=0.3, h=0.4, fill="muted")
    up = ph.force(b, (0.0, 0.8), (0.0, L), kind="tension")
    dn = ph.force(b, (0.0, 0.8), (0.0, -L), kind="weight")
    b.text(up, "pull of the lines", pos="right", gap=4, color="series4")
    b.text(dn, "weight", pos="right", gap=4, color="series1")
