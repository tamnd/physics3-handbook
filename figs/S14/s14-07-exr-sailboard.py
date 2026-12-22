"""S14, Chapter 7, fig:snd-exr-sailboard. The windsurfer of exr:snd-sailboard (SAIL_* of _s14_07c, made up: 90 kg,
the push of the wind 240 N forward, the drag of the water 150 N backward). One canvas in inches. (a) The scene from
the side: the water, the board, the mast and the sail, the windsurfer holding the boom, and a thin arrow marked
forward. (b) The forces on the windsurfer and the board as arrows from one point. Along the water the arrows are to
scale (K in for each newton); the weight and the push of the water up are equal and not to scale.
"""

import numpy as np
from _s14_07c import SAIL_DRAG, SAIL_WIND

from phb.figlib import figure, style
from phb.figlib import physics as ph
from phb.figlib.style import tint

K = 0.85 / SAIL_WIND        # in for each newton along the water
UP = 0.42                   # the length of the up and down arrows (not to scale)
MB = (3.05, 0.75)           # the point of (b)
assert (SAIL_WIND, SAIL_DRAG) == (240.0, 150.0)

ALT = ("Two drawings. (a) A windsurfer stands on a board on the water, seen from the side, and holds the boom of a "
       "sail on a mast. A thin arrow below points to the right, marked forward. (b) A dot with four arrows. A long "
       "arrow marked push of the wind points forward. A shorter arrow marked drag of the water points backward, "
       "about six tenths as long. An arrow marked push of the water points up, and an arrow of the same length "
       "marked weight points down.")


@figure("s14-07-exr-sailboard", size=(4.6, 1.75), alt=ALT)
def sailboard(c):
    c.text((-0.05, 1.55), "(a)")
    xs = np.linspace(-0.05, 1.75, 91)
    c.path(np.stack([xs, 0.25 + 0.025 * np.sin(xs * 18)], axis=1), color="muted", width=style.CTRL)
    ph.block(c, (0.8, 0.31), w=1.2, h=0.07, fill="muted")
    c.path([(0.95, 0.35), (0.95, 1.55)], color="ink", width=style.CURVE)
    c.polygon([(0.97, 0.42), (0.97, 1.53), (1.55, 0.55)], fill=tint("muted", 0.8), color="ink", width=style.CTRL)
    c.path([(0.97, 0.95), (1.4, 0.75)], color="ink", width=style.CTRL)
    ph.person(c, (0.55, 0.35), h=0.85, arm=10.0, lean=0.06)
    c.arrow((0.45, 0.05), (1.05, 0.05), color="muted", width=style.CTRL)
    c.text((1.05, 0.05), "forward", pos="right", color="muted")

    c.text((2.1, 1.55), "(b)")
    ph.particle(c, MB)
    w = ph.force(c, MB, (K * SAIL_WIND, 0.0), kind="push")
    d = ph.force(c, MB, (-K * SAIL_DRAG, 0.0), kind="drag")
    u = ph.force(c, MB, (0.0, UP), kind="normal")
    g = ph.force(c, MB, (0.0, -UP), kind="weight")
    c.text(w, "push of the wind", pos="below left", gap=3)
    c.text(d, "drag of the water", pos="above", gap=3, color="series5")
    c.text(u, "push of the water", pos="right", gap=3, color="series3")
    c.text(g, "weight", pos="right", gap=3, color="series1")
