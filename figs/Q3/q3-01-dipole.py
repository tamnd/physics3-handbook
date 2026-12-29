"""Q3, Chapter 1, fig:sym-dipole. An electron with a spin and an imagined dipole, after the inversion of space and after the reversal of time.
"""

import math

from phb.figlib import FULL, figure, style

CASES = [(1, 1, "the electron"), (1, -1, "space inverted"), (-1, 1, "time reversed")]
assert [s * d for s, d, _ in CASES] == [1, -1, -1]
ALT = ("Three pictures of a ball with two upright arrows, a red one marked S on the left and a dark one marked d on the right. A small curved arrow at the "
       "front of the ball shows its turning. Picture a: both arrows point up, and the ball has a plus sign at the top and a minus sign at the bottom. "
       "Picture b: S and the turning are as before. The dark arrow points down, and the two signs have changed their places. Picture c: S points down, the turning has the other sense, and the "
       "dark arrow and the signs are as in the first picture.")


@figure("q3-01-dipole", size=(FULL, 2.3), panels=3, share=True, alt=ALT)
def dipole(*cs):
    for c, (s, d, words) in zip(cs, CASES, strict=True):
        c.circle((0, 0), 1.0, color="ink", width=style.VECTOR, fill="light")
        for y, name in ((0.68 * d, "+"), (-0.68 * d, "-")):
            c.label((0.0, y), name, pos="center")
        c.arrow((-0.3, -1.45 * s), (-0.3, 1.45 * s), color="accent", width=1.3 * style.CURVE)
        c.label((-0.3, 1.45 * s), r"\mathbf{S}", pos="left", color="accent", gap=5)
        c.arrow((0.3, -1.45 * d), (0.3, 1.45 * d), color="ink", width=1.3 * style.CURVE)
        c.label((0.3, 1.45 * d), r"\mathbf{d}", pos="right", gap=5)
        arc = [(1.35 * math.sin(math.radians(t)), 0.1 - 0.36 * math.cos(math.radians(t))) for t in range(-70, 71, 5)][::s]
        c.path(arc[:-3], color="muted", width=style.VECTOR)
        c.arrow(arc[-6], arc[-1], color="muted", width=style.VECTOR)
        c.caption = words
        c.view(-1.6, 1.6, -1.8, 1.8)
