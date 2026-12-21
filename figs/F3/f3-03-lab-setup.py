"""F3, Chapter 3, fig:itg-lab-setup. The rubber band of @lab:itg-rubber-band, and the scale that sets the loads.

Drawn to no scale, in units of about 10 cm. (a) The band hangs from a hook under a shelf, with a plastic bottle on an
S hook (a bent paper clip) under the ring of its neck. A strip of tape round the bottom of the band is the mark; a
ruler taped upright beside it reads the mark against its zero, the position of the mark with the empty bottle,
shown dashed. The stretch x is marked from the zero to the mark. A towel lies on the floor below. (b) The kitchen
scale, set to zero with the empty bottle on it, reads 200 g while water is poured in from a jug.
"""

import numpy as np
from _f3_03 import BODY

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

WATER = tint("accent", 0.75)


def bottle(c, x, y0, h=1.25, w=0.22, fill_to=0.45):
    """A plastic bottle standing (or hanging) with its base at y0, its neck ring at the top; filled with water to
    the fraction fill_to of its body. Gives back the top of the cap."""
    body = y0 + 0.72 * h
    c.polygon([(x - w, y0), (x + w, y0), (x + w, body), (x - w, body)], fill="white", width=style.VECTOR)
    c.polygon([(x - w, y0), (x + w, y0), (x + w, y0 + fill_to * 0.72 * h), (x - w, y0 + fill_to * 0.72 * h)],
              fill=WATER, color="ink", width=style.CONSTR)
    neck = y0 + 0.9 * h
    c.path([(x - w, body), (x - 0.06, neck), (x + 0.06, neck), (x + w, body)], width=style.VECTOR)
    c.segment((x - 0.09, neck), (x + 0.09, neck), width=1.4)
    c.polygon([(x - 0.06, neck), (x + 0.06, neck), (x + 0.06, y0 + h), (x - 0.06, y0 + h)], fill=BODY,
              width=style.VECTOR)
    return np.array([x, y0 + h])


ALT = ("Two drawings. (a) A rubber band hangs from a hook under a shelf. A plastic bottle, partly filled with water, "
       "hangs from the lower end of the band on an S hook made from a paper clip. A strip of tape round the bottom "
       "of the band is the mark. A ruler stands upright to the left of the band; a dashed line marks its zero, "
       "where the mark was with the empty bottle, and a double arrow x marks how far the mark is now below the "
       "zero. A towel lies on the floor below the bottle. (b) A kitchen scale with the bottle on it; its display "
       "reads 200 g, and a jug pours water into the bottle.")


@figure("f3-03-lab-setup", size=(FULL, 2.8), panels=2, ratios=(1.0, 1.0), share=True, alt=ALT)
def setup(a, b):
    a.polygon([(-0.8, 3.0), (0.9, 3.0), (0.9, 3.12), (-0.8, 3.12)], fill=BODY, width=style.VECTOR)
    a.text((-0.55, 3.12), "shelf", pos="above", size="footnotesize", gap=2)
    a.segment((0, 3.0), (0, 2.9), width=style.CURVE)
    a.arc((0, 2.84), 0.06, 90, 360, width=style.CURVE)
    a.text((0.06, 2.9), "hook", pos="right", size="footnotesize", gap=4)
    a.rounded_rect(-0.05, 1.82, 0.05, 2.84, 0.05, color="ink", width=1.4)
    a.text((0.05, 2.4), "band", pos="right", size="footnotesize", gap=4)
    a.polygon([(-0.07, 1.86), (0.07, 1.86), (0.07, 1.92), (-0.07, 1.92)], fill="ink", width=style.CONSTR)
    a.text((0.07, 1.89), "mark", pos="right", size="footnotesize", gap=4)
    # the S hook from the band to the neck of the bottle
    a.arc((0, 1.76), 0.06, 90, 270, width=style.VECTOR)
    a.arc((0, 1.64), 0.06, -90, 90, width=style.VECTOR)
    a.text((0.06, 1.64), "S hook", pos="right", size="footnotesize", gap=4)
    top = bottle(a, 0.0, 0.33, fill_to=0.55)
    assert top[1] < 1.62
    a.text((0.22, 0.75), "bottle", pos="right", size="footnotesize", gap=4)
    # the ruler on the left, zero at the mark with the empty bottle
    zero = 2.25
    a.polygon([(-0.46, 1.3), (-0.32, 1.3), (-0.32, 2.6), (-0.46, 2.6)], fill="white", width=style.VECTOR)
    for k in range(13):
        y = 2.6 - 0.1 * k
        a.segment((-0.32, y), (-0.32 - (0.07 if k % 5 == 0 else 0.04), y), color="ink", width=style.CONSTR)
    a.segment((-0.32, zero), (0.12, zero), color="muted", width=style.CTRL, dash="dashed")
    a.segment((-0.32, 1.89), (-0.08, 1.89), color="muted", width=style.CONSTR)
    ph.dimension(a, (-0.6, 1.89), (-0.6, zero), "x")
    a.text((-0.39, 2.6), "ruler", pos="above", size="footnotesize", gap=3)
    ph.ground(a, -0.75, 0.85, 0.0)
    a.polygon([(-0.45, 0.0), (0.45, 0.0), (0.45, 0.06), (-0.45, 0.06)], fill=BODY, width=style.CONSTR)
    a.text((0.45, 0.06), "towel", pos="above right", size="footnotesize", gap=4)
    a.caption = "band, bottle and ruler"
    a.view(-0.85, 1.05, -0.1, 3.3)

    b.polygon([(-0.7, 0.0), (0.6, 0.0), (0.6, 0.22), (-0.7, 0.22)], fill=BODY, width=style.VECTOR)
    b.polygon([(-0.62, 0.03), (-0.04, 0.03), (-0.04, 0.19), (-0.62, 0.19)], fill="white", width=style.CONSTR)
    b.text((-0.33, 0.11), "200 g", pos="center", size="footnotesize")
    b.text((0.6, 0.11), "scale", pos="right", size="footnotesize", gap=4)
    mouth = bottle(b, 0.25, 0.22, fill_to=0.25)
    # the jug, tilted, pouring into the mouth of the bottle
    th = np.radians(-35)
    rot = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
    jug = np.array([(-0.25, -0.35), (0.25, -0.35), (0.25, 0.3), (0.32, 0.38), (-0.25, 0.3)]) @ rot.T
    spout = np.array([0.32, 0.38]) @ rot.T
    shift = mouth + (0.0, 0.25) - spout
    b.polygon(jug + shift, fill=WATER, width=style.VECTOR)
    b.path([spout + shift, mouth + (0.0, 0.02)], color="accent", width=style.CURVE)
    b.text(tuple(jug[0] + shift), "jug", pos="below left", size="footnotesize", gap=3)
    b.caption = "setting the load"
    b.view(-0.85, 1.05, -0.1, 3.3)
