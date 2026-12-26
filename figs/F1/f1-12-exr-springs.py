"""F1, Chapter 12, fig:san-exr-springs (exr:san-springs). Two springs of stiffness k1 and k2 hanging one below the
other from a ceiling, with a block at the lower end, and the pair seen as one spring of stiffness k. Not to scale.
"""

from phb.figlib import HALF, figure, style
from phb.figlib import physics as ph

ALT = ("Left: a ceiling with a spring marked k1 hanging from it, a second spring marked k2 hanging from the lower end "
       "of the first, and a block at the bottom. Right: the same ceiling and block with one spring marked k between "
       "them. An arrow between the two pictures points from the left one to the right one.")


@figure("f1-12-exr-springs", size=(HALF, 2.4), alt=ALT)
def exr_springs(c):
    top = 2.2
    for x0 in (0.5, 1.9):
        ph.ceiling(c, x0 - 0.35, x0 + 0.35, top)
    ph.spring(c, (0.5, 1.4), (0.5, top), coils=5, label="k_1")  # drawn upwards, so the label goes on the left
    c.point((0.5, 1.4), color="ink", r=1.4)
    ph.spring(c, (0.5, 0.6), (0.5, 1.4), coils=5, label="k_2")
    ph.block(c, (0.5, 0.43), w=0.4, h=0.34)
    ph.spring(c, (1.9, top), (1.9, 0.6), coils=8, label="k", pos="right")
    ph.block(c, (1.9, 0.43), w=0.4, h=0.34)
    c.arrow((0.95, 1.4), (1.45, 1.4), color="muted", width=style.VECTOR)
