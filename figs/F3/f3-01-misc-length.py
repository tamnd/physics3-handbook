"""F3, Chapter 1, fig:vec-misc-length. The size of the sum of two pulls of 30 N against the angle between them.

|F1 + F2| = 2 F cos(theta/2) with F = 30 N (@exr:vec-predict-check): 60 N at 0 degrees, 42.4 N at 90, 30 N at 120 and
zero at 180 (asserted). The dashed line is the sum of the sizes, 60 N, which the size of the sum reaches only at 0.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

F = 30.0


def size(th: float) -> float:
    """The size of the sum of two pulls of F at th degrees to each other."""
    return 2 * F * math.cos(math.radians(th) / 2)


assert abs(size(0) - 60) < 1e-9 and abs(size(90) - 42.43) < 0.01
assert abs(size(120) - 30) < 1e-9 and abs(size(180)) < 1e-9

ALT = ("A graph of the size of the sum, in newtons from 0 to 60, against the angle between the two pulls, in degrees "
       "from 0 to 180. The curve starts at 60 N at 0 degrees and falls ever faster, through 42.4 N at 90 degrees and "
       "30 N at 120 degrees, to zero at 180 degrees. Dots mark these four points. A dashed horizontal line at 60 N "
       "is the sum of the sizes; the curve touches it only at 0 degrees.")


@figure("f3-01-misc-length", size=(4.2, 2.2), aspect="auto", alt=ALT)
def misc(c):
    ph.plot_frame(c, 0, 180, 0, 72, x="\\theta", xunit="^\\circ", y="\\lvert \\mathbf{F}_1 + \\mathbf{F}_2 \\rvert",
                  yunit="N", xticks=[0, 30, 60, 90, 120, 150, 180], yticks=[0, 15, 30, 45, 60])
    c.segment((0, 2 * F), (180, 2 * F), color="muted", width=style.CTRL, dash="dashed")
    c.label((150, 2 * F), "F_1 + F_2 = 60\\ \\mathrm{N}", pos="above", color="mutedtext", gap=5)
    c.function(size, 0, 180, n=181)
    for th, pos in ((0, "below right"), (90, "above right"), (120, "above right"), (180, None)):
        v = size(th)
        c.point((th, v), f"{v:.1f}\\ \\mathrm{{N}}" if pos else None, pos=pos or "auto", color="accent", lcolor="ink")
