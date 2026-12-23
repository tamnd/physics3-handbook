"""A1, Chapter 4, fig:tel-pupil. The pupil of the eye in bright light and in the dark, to scale.

The human pupil changes its diameter from 8 mm to 1.5 mm, about 28 times in area (McDougal and Gamlin 2015, quoted in
the text). The program draws the two pupils as ink discs of these diameters with a scale bar of 5 mm, and checks the
ratio of the areas, (8/1.5)^2 = 28.4. The iris around each pupil is a tinted ring of the same size in both panels; its
size is a sketch, not a measurement.
"""

from phb.figlib import WIDE, figure, tint
from phb.figlib import physics as ph

D_BRIGHT, D_DARK = 1.5, 8.0        # mm
IRIS = 11.0                        # mm, the outer diameter of the tinted ring, a sketch
assert round((D_DARK / D_BRIGHT) ** 2, 1) == 28.4

ALT = ("Two eyes seen from the front, drawn to scale with a scale bar of 5 millimetres. In bright light the pupil "
       "is a small black disc 1.5 millimetres across inside the coloured iris. In the dark the pupil opens to a "
       "disc 8 millimetres across that fills most of the iris. The diameter of each pupil is marked D.")


def eye(c, d, caption, scale_bar):
    c.circle((0, 0), IRIS / 2, color="muted", width=0.5, fill=tint("accent", 0.8))
    c.circle((0, 0), d / 2, color=None, fill="ink")
    ph.dimension(c, (-d / 2, -IRIS / 2 - 1.2), (d / 2, -IRIS / 2 - 1.2), None, ext=True)
    c.label((0, -IRIS / 2 - 1.2), "D", pos="below", gap=2)
    if scale_bar:
        y = IRIS / 2 + 1.2
        c.path([(-2.5, y), (2.5, y)], color="ink", width=1.0)
        c.text((0, y), "5 mm", pos="above", gap=1.5)
    else:
        c.path([(-2.5, IRIS / 2 + 1.2), (2.5, IRIS / 2 + 1.2)], color=None)     # the same height in both panels
    c.caption = caption


@figure("a1-04-pupil", size=(WIDE, 1.9), panels=2, alt=ALT)
def pupil(a, b):
    eye(a, D_BRIGHT, "bright light", True)
    eye(b, D_DARK, "in the dark", False)
