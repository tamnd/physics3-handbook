"""M1, Chapter 13, fig:microscope-satellite. (a) The orbit of MICROSCOPE, 710 km above the Earth, to scale.
(b) The two test masses of the test of the equivalence principle, coaxial hollow cylinders, cut along the axis (not
to scale): the inner one of a platinum alloy, the outer one of a titanium alloy."""

import math

from phb.figlib import WIDE, figure, style, tint

from _m1_13 import G_MICRO, H_MICRO, R_E, box

ALT = ("Left: the Earth as a disc and the circular orbit of the satellite just outside it, at 710 kilometres, to "
       "scale; an arrow at the satellite points to the centre of the Earth. Right: a cut along the axis of the two "
       "test masses, a hollow cylinder of platinum alloy inside a hollow cylinder of titanium alloy, with the same "
       "axis. Both fall around the Earth together; the satellite measures the force needed to keep them on the "
       "same axis.")


@figure("m1-13-microscope-satellite", size=(WIDE, 2.2), panels=2, ratios=(1, 1.25), share=False, alt=ALT)
def satellite(a, b):
    r = (R_E + H_MICRO) / R_E
    a.circle((0, 0), 1.0, color="ink", width=style.VECTOR, fill=tint("muted", 0.8))
    a.circle((0, 0), r, color="accent", width=style.VECTOR)
    s = (r * math.cos(math.radians(50)), r * math.sin(math.radians(50)))
    a.point(s, color="accent", r=2.6)
    a.arrow(s, (s[0] * 0.55, s[1] * 0.55), color="ink", label="\\mathbf{g}", pos="left")
    a.text((0, 0), "Earth")
    a.caption = "710 km up, to scale"
    assert abs(G_MICRO - 7.93) < 0.01
    for y0, y1 in ((0.0, 0.25), (1.55, 1.8)):
        box(b, 0.0, y0, 3.0, y1, fill=tint("muted", 0.7))
    for y0, y1 in ((0.45, 0.68), (1.12, 1.35)):
        box(b, 0.5, y0, 2.5, y1, fill=tint("accent", 0.55))
    for x0, x1 in ((-0.35, 0.4), (2.6, 3.35)):
        b.helper((x0, 0.9), (x1, 0.9))
    b.text((1.5, 2.05), "titanium alloy")
    b.text((1.5, 0.9), "platinum alloy")
    b.caption = "the two test masses"
