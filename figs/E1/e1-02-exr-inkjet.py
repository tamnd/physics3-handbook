"""E1, Chapter 2, fig:efl-exr-inkjet. The deflection of a charged ink drop in a continuous ink-jet printer, not to
scale: the nozzle sends drops to the right at 20 m/s, a ring electrode gives each drop a charge q, and the drop
passes between plates 1.0 cm long with E between them; it lands on the paper 1.0 cm beyond the plates."""

import numpy as np

from phb.figlib import WIDE, figure

ALT = ("A nozzle on the left sends a row of ink drops to the right through a ring that charges them. The drops then "
       "pass between two horizontal plates of length 1.0 cm with a field E between them, bend down on a curve, and go "
       "on in a straight line to a vertical sheet of paper 1.0 cm beyond the plates.")


@figure("e1-02-exr-inkjet", size=(WIDE, 1.7), alt=ALT)
def inkjet(c):
    c.view(-4.6, 7.8, -2.6, 1.9)
    c.polygon([(-4.4, 0.35), (-3.3, 0.35), (-2.9, 0.12), (-2.9, -0.12), (-3.3, -0.35), (-4.4, -0.35)],
              color="ink", width=0.8, fill="white")
    c.text((-3.8, -0.35), "nozzle", pos="below", gap=3)
    c.rounded_rect(-2.2, 0.25, -1.9, 0.55, 0.08, color="ink", width=0.8, fill="white")
    c.rounded_rect(-2.2, -0.55, -1.9, -0.25, 0.08, color="ink", width=0.8, fill="white")
    c.text((-2.05, -0.55), "ring", pos="below", gap=3)
    c.segment((0, 0.9), (3, 0.9), color="accent", width=2.0)
    c.segment((0, -0.9), (3, -0.9), color="ink", width=2.0)
    for x in (0.6, 1.5, 2.4):
        c.arrow((x, 0.7), (x, 0.4), color="muted", width=0.6)
    c.label((2.4, 0.55), r"\mathbf{E}", pos="right", gap=3, color="mutedtext")
    xs = np.linspace(0, 3, 40)
    ys = -0.45 * (xs / 3) ** 2
    c.path([(-2.9, 0), (0, 0)], color="muted", width=0.5, dash="dotted")
    c.path(np.stack([xs, ys], axis=1), color="muted", width=0.5, dash="dotted")
    c.path([(3, -0.45), (6, -0.45 - 3 * 0.3)], color="muted", width=0.5, dash="dotted")
    for x in (-2.6, -1.5, -0.8, 0.4, 1.4, 2.4, 3.6, 4.8):
        y = 0.0 if x <= 0 else (-0.45 * (x / 3) ** 2 if x <= 3 else -0.45 - 0.3 * (x - 3))
        c.circle((x, y), 0.09, color="accent", width=0.6, fill="accent")
    c.segment((6, -1.8), (6, 1.4), color="ink", width=1.6)
    c.text((6, 1.4), "paper", pos="above", gap=2)
    c.brace((0, 1.15), (3, 1.15), r"1.0\ \mathrm{cm}")
    c.brace((6, -2.05), (3, -2.05), r"1.0\ \mathrm{cm}")
    c.arrow((-1.5, 0.35), (-0.5, 0.35), color="ink", width=0.8, label=r"v", pos="above")
