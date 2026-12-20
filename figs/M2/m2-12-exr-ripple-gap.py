"""M2, Chapter 12, exercise exr:itf-ripple-gap. A ripple tank seen from above: straight crests lambda = 1.5 cm apart
arrive head on at a barrier with a gap of width a (the problem tries a = 1.0, 3.0 and 6.0 cm). Drawn to scale for
a = 3.0 cm; the water behind the barrier is left empty (the problem asks what happens there)."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A top view of a ripple tank. Straight crests, 1.5 centimetres apart, move up toward a barrier that crosses "
       "the tank. The barrier has a gap of width a in the middle. The water above the barrier is empty, with a "
       "question mark.")

LAM, A, W = 1.5, 3.0, 6.0


@figure("m2-12-exr-ripple-gap", size=(0.6 * FULL, 2.0), alt=ALT)
def ripple(c):
    for j in range(4):
        y = -0.8 - j * LAM
        c.path([(-W, y), (W, y)], color="accent", width=style.VECTOR)
    c.arrow((W - 0.8, -5.6), (W - 0.8, -4.1), color="ink", width=style.VECTOR)
    for x0, x1 in ((-W, -A / 2), (A / 2, W)):
        c.path([(x0, -0.25), (x1, -0.25), (x1, 0.25), (x0, 0.25)], color="ink", width=style.VECTOR, closed=True,
               fill="light")
    ph.dimension(c, (-A / 2, 0.0), (A / 2, 0.0), "a", offset=0.0, ext=False)
    ph.dimension(c, (-W + 1.0, -0.8 - LAM), (-W + 1.0, -0.8), "1.5\\ \\mathrm{cm}", offset=-0.2)
    c.text((0, 3.0), "?", pos="center", size="large")
    c.text((W, 0.25), "barrier", pos="above left", gap=2)
