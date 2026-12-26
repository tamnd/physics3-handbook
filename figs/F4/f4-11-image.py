"""F4, Chapter 11, fig:grn-image. A charge above a grounded sheet, its image, and the charge on the sheet.

In units of z0. (a) A cut through the charge q at (0, 1), with the sheet at z = 0 hatched below: the lines of equal
potential of q and -q at (0, -1) above the sheet, at 1/r1 - 1/r2 = 0.25, 0.5, 1 and 2 (thin), and the image as a
dashed circle. (b) -sigma in units of q/z0^2 against s/z0 from 0 to 4: 1/(2 pi (s^2 + 1)^(3/2)), 1/(2 pi) = 0.159 at
the foot; the shaded part from 0 to sqrt 3 holds half of the charge, since 1 - 1/sqrt(s^2 + 1) = 1/2 there
(asserted).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SS = np.linspace(0, 4, 401)
SIG = 1 / (2 * math.pi * (SS ** 2 + 1) ** 1.5)
S3 = math.sqrt(3)
assert round(1 / (2 * math.pi), 3) == 0.159 and abs(1 - 1 / math.sqrt(S3 ** 2 + 1) - 0.5) < 1e-12

ALT = ("(a) A charge q a height z0 above a flat grounded sheet, drawn in a cut. Thin closed curves of equal "
       "potential surround the charge and flatten toward the sheet; below the sheet a dashed circle marks the image "
       "minus q at the same depth. (b) The charge on the sheet against the distance s from the foot of the charge: "
       "a bell that is 0.159 high at the foot and falls off over a few heights, with the part out to the square root "
       "of 3 times z0, half of the charge, shaded.")


@figure("f4-11-image", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def image(a, b):
    ph.equipotentials(a, [(1, (0, 1)), (-1, (0, -1))], [0.25, 0.5, 1.0, 2.0], box=(-2.6, 2.6, 0.0, 2.8),
                      dash="solid", width=style.CONSTR)
    ph.ground(a, -2.6, 2.6, 0.0)
    ph.charge(a, (0, 1), 1, r=0.16)
    a.label((0.13, 1.13), "q", pos="above right", color="accent", size="small", gap=2, halo=True)
    a.circle((0, -1), 0.16, color="ink", width=style.CTRL, dash="dashed")
    a.label((0.13, -0.87), "-q", pos="above right", size="small", gap=2)
    ph.dimension(a, (1.0, 0), (1.0, 1), offset=0.0)
    a.label((1.0, 0.5), "z_0", pos="right", size="small", gap=3, halo=True)
    a.label((-2.5, 0), "\\phi = 0", pos="above right", size="small", gap=3)
    a.caption = "the charge and its image"

    f = ph.Frame(b, (0, 4), (0, 0.18), box=(0, 0, 2.4, 1.6))
    f.axes("s/z_0", "-\\sigma z_0^2/q", "", "", xticks=[0, 1, S3, 2, 3, 4],
           xticklabels=["0", "1", "\\sqrt{3}", "", "3", "4"], yticks=[0, 0.159], grid=False)
    m = SS <= S3
    b.region(np.r_[f.pts(SS[m], SIG[m]), [f(S3, 0), f(0, 0)]], color="accent")
    f.curve((SS, SIG), color="accent")
    b.caption = "the charge on the sheet"
