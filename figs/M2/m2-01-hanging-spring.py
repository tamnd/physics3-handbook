"""M2, Chapter 1, fig:sho-hanging-spring. A body on a vertical spring (der:sho-hanging), in three panels at one scale.

The axis y points up, with y = 0 at the lower end of the spring with no load. (a) No load. (b) The body at rest: the
spring is stretched by Delta = mg/k, and the spring force k Delta balances the weight mg. (c) The body moved up by x
from its position of rest: the spring is stretched by Delta - x, its force k(Delta - x) is smaller than mg, and the
net force points down, back toward the position of rest. Drawn with Delta = 0.8 and x = 0.35 (units of the drawing).
"""

from _m2_01 import BODY

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

L0, D, XU, H = 2.0, 0.8, 0.35, 0.5
TOP = L0
ALT = ("Three drawings side by side of the same spring hanging from a shelf, with a dashed line across all three at "
       "the height y = 0, the lower end of the spring with no load. (a) The spring with nothing on it ends at the "
       "dashed line. (b) A block hangs on it at rest; the spring is longer by Delta. Beside it, its free-body "
       "diagram: an arrow k Delta points up and an arrow m g points down, of the same length. (c) The block is moved "
       "up by x from its "
       "position of rest, which a second dashed line marks. In its free-body diagram the up arrow k "
       "times Delta minus x is now shorter than the down arrow m g.")


def frame(c, word):
    ph.ceiling(c, -0.7, 0.7, TOP)
    c.segment((-0.9, 0), (1.3, 0), color="muted", width=style.CTRL, dash="dashed")
    c.caption = word
    c.path([(-0.9, -2.45), (1.3, -2.45)], color=None)  # the same box in each panel, so the shelves line up


def fbd(c, y, up, label):
    """The free-body diagram of the block beside it: a dot at the height y of the centre of the block."""
    p = (1.0, y)
    c.point(p, r=1.6)
    ph.force(c, p, (0, up), label, kind="spring", pos="right")
    ph.force(c, p, (0, -1.0), "mg", kind="weight", pos="right")


@figure("m2-01-hanging-spring", size=(FULL, 2.9), panels=3, share=True, alt=ALT)
def hanging(a, b, c):
    frame(a, "no load")
    ph.spring(a, (0, TOP), (0, 0), coils=8, width=0.22)
    a.point((0, 0), r=1.4)
    a.label((-0.9, 0), "y = 0", pos="left")
    a.arrow((0.6, 0), (0.6, 0.8), color="ink", width=style.CTRL)
    a.label((0.6, 0.8), "y", pos="right")

    frame(b, "at rest")
    end = -D
    ph.spring(b, (0, TOP), (0, end), coils=8, width=0.22)
    ph.block(b, (0, end - H / 2), 0.6, H, label="m", fill="ink")
    b.segment((-0.55, end), (-0.55, 0), color="ink", width=style.CTRL, arrow="<->")
    b.label((-0.55, end / 2), "\\Delta", pos="left", gap=2)
    fbd(b, end - H / 2, 1.0, "k\\Delta")

    frame(c, "moved up by $x$")
    c.segment((-0.9, end), (0.9, end), color="muted", width=style.CTRL, dash="dashed")
    e2 = end + XU
    ph.spring(c, (0, TOP), (0, e2), coils=8, width=0.22)
    ph.block(c, (0, e2 - H / 2), 0.6, H, label="m", fill="ink")
    c.segment((-0.55, end), (-0.55, e2), color="ink", width=style.CTRL, arrow="->")
    c.label((-0.55, end + XU / 2), "x", pos="left", gap=2)
    fbd(c, e2 - H / 2, (D - XU) / D, "k(\\Delta - x)")
