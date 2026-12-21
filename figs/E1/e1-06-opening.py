"""E1, Chapter 6, fig:cur-opening. A lamp lights at once, but the electrons in its wire drift slowly.

Left: a battery and a lamp in a loop of wire, with the current I round the loop, out of the + terminal. A circle
marks a short piece of the top wire. Right: that piece, magnified. The copper ions sit in a regular array; the free
electrons move fast in random directions (thin grey arrows) and, all together, drift slowly against the current.
The numbers are those of Example ex:cur-drift-copper: 1 A in a wire of 1 mm^2 gives v_d = 0.074 mm/s.
"""

import numpy as np

from _e1_06 import drift_speed, electron, lattice

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

VD = drift_speed(1.0, 1e-6)
assert abs(VD * 1e3 - 0.0737) < 0.0005          # mm/s

ALT = ("On the left, a battery and a lamp in a loop of wire. An arrow marks the current I that leaves the plus "
       "terminal and goes round the loop through the lamp. A small circle on the top wire is joined by two lines to "
       "a large box on the right, which shows the inside of the wire magnified. Positive copper ions sit in a "
       "regular grid. Free electrons, drawn as small dots, move between them in random directions, shown by short "
       "grey arrows. Below, an arrow shows the field E and the current I pointing right, and the slow drift of the "
       "electrons pointing left, with the drift speed of about 0.07 millimetres per second for 1 ampere in a wire "
       "of 1 square millimetre.")


@figure("e1-06-opening", size=(FULL, 2.6), alt=ALT)
def opening(c):
    # the circuit
    ph.battery(c, (0, 0.3), (0, 1.5), r"\mathcal{E}", size=0.12, plate=0.22, side=1)
    ph.wire(c, [(0, 1.5), (0, 2.0), (2.2, 2.0), (2.2, 0.95)])
    ph.lamp(c, (2.2, 0.95), (2.2, 0.25), r"\text{lamp}", r=0.22, side=-1)
    ph.wire(c, [(2.2, 0.25), (2.2, 0.0), (0, 0.0), (0, 0.3)])
    ph.current(c, (0.2, 2.0), (1.0, 2.0), "I", t=0.5, side=1)
    ph.current(c, (1.8, 0.0), (0.6, 0.0), "I", t=0.5, side=-1)
    m = np.array([1.6, 2.0])
    c.circle(m, 0.16, color="accent", width=style.VECTOR)
    # the magnified wire
    x0, y0, x1, y1 = 3.0, 0.35, 5.9, 2.35
    c.rounded_rect(x0, y0, x1, y1, 0.08, color="ink", width=style.VECTOR, fill=tint("muted", 0.92))
    c.path([m + (0.11, 0.115), (x0, y1)], color="muted", width=style.CONSTR)
    c.path([m + (0.11, -0.115), (x0, y0)], color="muted", width=style.CONSTR)
    ions = lattice(c, x0 + 0.27, y0 + 0.3, 6, 4, 0.47, r=0.1)
    rng = np.random.default_rng(6)
    for cell in rng.choice(15, 13, replace=False):
        i, j = divmod(int(cell), 3)
        p = np.array(ions[i * 4 + j]) + (0.235, 0.235) + rng.uniform(-0.07, 0.07, 2)
        electron(c, p)
        ang = rng.uniform(0, 2 * np.pi)
        c.arrow(p, p + 0.2 * np.array([np.cos(ang), np.sin(ang)]), color="muted", width=style.CTRL)
    c.text(((x0 + x1) / 2, y1), "inside the wire, magnified", pos="above", size="footnotesize")
    # the directions
    yb = y0 - 0.25
    c.arrow((x0 + 0.1, yb), (x0 + 0.9, yb), color="ink", width=style.VECTOR, label=r"\mathbf{E}", pos="above",
            at=0.5)
    c.arrow((x0 + 1.1, yb), (x0 + 1.9, yb), color="accent", width=style.VECTOR, label="I", pos="above", at=0.5)
    c.arrow((x1 - 0.1, yb - 0.32), (x1 - 0.9, yb - 0.32), color="accent", width=style.VECTOR)
    c.label((x1 - 0.95, yb - 0.32), r"\text{drift of the electrons, } v_\mathrm{d} \approx 0.07\ \mathrm{mm/s}",
            pos="left", size="footnotesize")
