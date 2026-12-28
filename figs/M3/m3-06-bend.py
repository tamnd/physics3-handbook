"""M3, Chapter 6, fig:sml-bend. (a) The bend of CO2 in its plane: the atoms, a distance l apart on the x axis, move
across it by y1, y2 and y3 (drawn much larger than small: 0.5, -0.4 and 0.4 for l = 1.2), and the line bends at
the carbon by the angle delta between the first bond produced and the second bond. (b) The shape of the bend, (1,
-2 mO/mC, 1) = (1, -2.67, 1), with arrows of 0.3 units for a shift of 1, and the bent molecule dashed at the tips of
the arrows."""

import numpy as np

import _m3_06 as k
from phb.figlib import figure, style
from phb.figlib import physics as ph

YS = (0.5, -0.4, 0.4)
MODE = (1.0, -2 * k.MO / k.MC, 1.0)
assert round(MODE[1], 2) == -2.67
ALT = ("Two panels. (a) A dashed horizontal axis. Three atoms O, C, O sit off it: the left oxygen above, the carbon a "
       "little below, the right oxygen above, so that the molecule is bent at the carbon. Upright arrows from the axis "
       "to the atoms are marked y 1, y 2 and y 3, and the gaps between the atoms along the axis are marked l. The "
       "angle delta at the carbon lies between the first bond produced and the second bond. (b) A straight molecule "
       "with short arrows up on the two oxygen atoms and a long arrow down on the carbon, and a dashed bent line "
       "through the tips of the arrows.")


@figure("m3-06-bend", size=(4.5, 1.9), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def bend(a, b):
    a.segment((-1.75, 0), (1.75, 0), color="muted", width=style.CTRL, dash="dashed")
    pts = k.molecule(a, ys=YS)
    for i, (p, name) in enumerate(zip(pts, ("y_1", "y_2", "y_3"))):
        side = 1 if i == 2 else -1
        x = p[0] + side * (k.RAD[i] + 0.1)
        a.arrow((x, 0.0), (x, p[1]), color="ink", width=style.CTRL)
        a.label((x, p[1] / 2), name, pos="right" if i == 2 else "left", gap=2)
    c, o1, o3 = pts[1], pts[0], pts[2]
    d = (c - o1) / np.linalg.norm(c - o1)
    a.segment(tuple(c + k.RAD[1] * d), tuple(c + 0.8 * d), color="muted", width=style.CTRL, dash="dashed")
    a.angle(tuple(c), tuple(c + d), tuple(o3), r"\delta", r=20)
    for x0, x1 in ((-1.2, 0.0), (0.0, 1.2)):
        ph.dimension(a, (x0, -1.15), (x1, -1.15), "l", offset=0.0)
    a.view(-1.9, 1.9, -1.4, 0.9)
    a.caption = "the angle of the bend"
    pts = k.molecule(b, shift=MODE, across=True)
    tips = [p + (0, k.SC * s + np.sign(s) * k.RAD[i]) for i, (p, s) in enumerate(zip(pts, MODE))]
    b.path([tuple(t) for t in tips], color="muted", width=style.CTRL, dash="dashed")
    b.label(tuple(tips[0]), "1", pos="above", gap=2)
    b.label(tuple(tips[2]), "1", pos="above", gap=2)
    b.label(tuple(tips[1]), r"-2m_\mathrm{O}/m_\mathrm{C}", pos="right", gap=3)
    b.view(-1.9, 1.9, -1.4, 0.9)
    b.caption = "the shape of the bend"
