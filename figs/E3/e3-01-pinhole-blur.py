"""E3, Chapter 1, fig:lit-pinhole-blur. The blur of a pinhole camera against the size of the hole.

A point far away makes a patch on the screen of width b = a + 2.44 lam d'/a (eq:lit-pinhole-blur): the hole a itself
(the geometric patch) plus the diffraction spot (a dashed curve each). For d' = 1.0 m and lam = 550 nm the blur is least,
2.32 mm, for a = sqrt(2.44 lam d') = 1.16 mm (asserted in _e3_01). The image of the Sun in this camera is 9.3 mm wide.
"""

from _e3_01 import A_BEST, pinhole_blur
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the blur in millimetres against the width of the hole in millimetres, from 0.2 to 4. A straight "
       "dashed line rises as the hole: the geometric patch. A dashed curve falls as one over the hole: the diffraction "
       "spot. Their sum, a solid curve, has a lowest point of 2.32 millimetres at a hole of 1.16 millimetres, marked "
       "with a dot.")


@figure("e3-01-pinhole-blur", size=(FULL * 0.75, 2.3), alt=ALT)
def blur(c):
    f = ph.Frame(c, (0.0, 4.0), (0.0, 7.0), box=(0.0, 0.0, 6.0, 3.6))
    f.axes("a", "b", "mm", "mm", xticks=[0, 1, 2, 3, 4], yticks=[0, 2, 4, 6])
    f.curve(lambda a: a, 0.0, 4.0, color="muted", width=style.VECTOR, dash="dashed", label=r"\text{hole}", at=0.85,
            pos="below right")
    f.curve(lambda a: 2.44 * 550e-9 * 1.0 / (a * 1e-3) * 1e3, 0.2, 4.0, color="muted", width=style.VECTOR,
            dash="dashed", label=r"\text{diffraction}", at=0.7, pos="above")
    f.curve(lambda a: pinhole_blur(a * 1e-3) * 1e3, 0.25, 4.0, label=r"\text{blur}", at=0.97, pos="above left")
    f.point(A_BEST * 1e3, pinhole_blur(A_BEST) * 1e3, r"1.16\ \mathrm{mm}", pos="below", color="accent")
