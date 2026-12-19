"""E1, Chapter 9, fig:mmt-exr-lox (exr:mmt-liquid-oxygen). Liquid oxygen poured from a cup falls between the two pole
pieces of an electromagnet; part of the stream is held across the gap between the poles, where the field is strong.
A sketch, not to scale; it shows the arrangement, not a computed shape of the liquid."""

import numpy as np

from phb.figlib import MAIN, figure, style, tint

ALT = ("Two pole pieces of an electromagnet, N at the left and S at the right, with tips that point at each other "
       "across a narrow gap. A cup above pours a thin stream of liquid oxygen down into the gap, and a drop of the "
       "liquid hangs between the two tips.")


@figure("e1-09-exr-lox", size=(MAIN, 2.2), alt=ALT)
def lox(c):
    c.view(-2.2, 2.2, -1.2, 1.7)
    fill = tint("accent", 0.55)
    c.polygon([(-2.0, -0.6), (-0.9, -0.6), (-0.3, -0.15), (-0.3, 0.15), (-0.9, 0.6), (-2.0, 0.6)], fill=fill,
              color="ink", width=style.CTRL)
    c.polygon([(2.0, -0.6), (0.9, -0.6), (0.3, -0.15), (0.3, 0.15), (0.9, 0.6), (2.0, 0.6)], fill="white",
              color="ink", width=style.CTRL)
    c.label((-1.45, 0), "N", pos="center", gap=0, math=False)
    c.label((1.45, 0), "S", pos="center", gap=0, math=False)
    # the cup, tipped
    c.polygon([(-0.55, 1.2), (-0.05, 1.0), (0.05, 1.25), (-0.45, 1.5)], fill=tint("muted", 0.8), color="ink",
              width=style.CTRL)
    # the stream and the held drop
    y = np.linspace(1.0, 0.16, 40)
    xs = 0.0 + 0.03 * np.sin(6 * y)
    c.path(list(zip(xs - 0.025, y)) + list(zip(xs[::-1] + 0.025, y[::-1])), closed=True, fill=tint("accent", 0.8),
           color="accent", width=style.GRID)
    c.polygon([(-0.3, 0.13), (0.3, 0.13), (0.3, -0.13), (0.15, -0.22), (-0.15, -0.22), (-0.3, -0.13)],
              fill=tint("accent", 0.8), color="accent", width=style.GRID)
    c.text((0.35, 0.75), "liquid oxygen", pos="right")
    c.path([(0.33, 0.75), (0.06, 0.6)], color="muted", width=style.GRID)
