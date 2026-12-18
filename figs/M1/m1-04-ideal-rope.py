"""M1, Chapter 4, fig:ideal-rope. A short piece of rope with the pulls on its two ends, and a heavy hanging rope.

Left: a piece of rope of mass Delta m, cut out of a longer rope (the grey dashed parts). The rope on the left pulls it
with F_T,1 and the rope on the right with F_T,2; F_T,2 - F_T,1 = Delta m a, so for a rope with no mass the two pulls
are equal and the arrows have one length. Right: a heavy rope of weight W hangs from a hook. The tension at a point
holds the rope below it, so it grows linearly from zero at the free end to W at the top; the shaded wedge beside the
rope has the width F_T at each height.
"""

from _m1_04 import TENSION, ceiling, force

from phb.figlib import WIDE, figure, style, tint

ROPE = tint("series2", 0.35)

ALT = ("Left: a short piece of rope, cut out of a longer rope shown dashed, with an arrow at each end pulling outward: "
       "the tension F T 1 to the left and the tension F T 2 to the right, of equal length. Right: a thick rope hangs "
       "from a hook in a ceiling. Beside it a shaded triangle shows the tension: zero at the free lower end, growing "
       "steadily to the full weight W of the rope at the top.")


@figure("m1-04-ideal-rope", size=(WIDE, 2.2), panels=2, ratios=(1.3, 1.0), share=False, alt=ALT)
def ideal_rope(a, b):
    a.segment((-2.6, 0), (-0.8, 0), color="muted", width=style.CURVE, dash="dashed")
    a.segment((0.8, 0), (2.6, 0), color="muted", width=style.CURVE, dash="dashed")
    a.segment((-0.8, 0), (0.8, 0), color=ROPE, width=3.0)
    a.label((0, 0.05), "\\Delta m", pos="above")
    force(a, (-0.8, 0), (-1.4, 0), "\\mathbf{F}_{T,1}", color=TENSION, pos="below")
    force(a, (0.8, 0), (1.4, 0), "\\mathbf{F}_{T,2}", color=TENSION, pos="below")

    ceiling(b, -0.8, 0.3, 0)
    b.segment((0, 0), (0, -3.0), color=ROPE, width=3.0)
    b.region([(0.4, 0), (1.6, 0), (0.4, -3.0)], color=TENSION, k=0.75, edge=TENSION, width=style.CTRL)
    b.label((1.6, 0), "F_T = W", pos="below right", size="footnotesize")
    b.label((0.4, -3.0), "F_T = 0", pos="right", size="footnotesize")
    b.text((0, -3.0), "free end", pos="left", size="footnotesize")
