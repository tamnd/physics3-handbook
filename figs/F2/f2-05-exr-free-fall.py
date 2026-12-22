"""F2, Chapter 5, fig:bdg-exr-free-fall (exr:bdg-free-fall). The free-fall route of Chapter 1, in side view and not
to scale. A ball is held against the edge of a table and released; it falls through the height H to the floor, drawn
again where it lands. A phone lies on the floor near the point of landing and records the sounds of the release and of
the landing. The figure draws no paths of sound and no times, since the exercise asks which sound arrives late. The
height drawn is 1.50 m at 1.1 inches per metre, as in the exercise.
"""

from phb.figlib import figure, style, tint
from phb.figlib import physics as ph

H = 1.50
S = 1.1                                   # inches per metre
assert round(H * S, 2) == 1.65

ALT = ("A side view. A table stands on the floor at the left. At the edge of its top a hand holds a ball; a dotted "
       "line runs down from it to the same ball lying on the floor. A double arrow beside the fall is labelled H. A "
       "phone lies flat on the floor a little to the right of the ball. Labels name the release and the phone.")


@figure("f2-05-exr-free-fall", size=(4.1, 2.2), alt=ALT)
def exr_free_fall(c):
    top = H * S
    ph.ground(c, -2.3, 1.7, 0.0)
    # the table, its top at the height of the release
    c.polygon([(-2.2, top - 0.08), (0.0, top - 0.08), (0.0, top), (-2.2, top)], color="ink", width=style.CURVE,
              fill="light")
    for x in (-2.05, -0.15):
        c.segment((x, 0.0), (x, top - 0.08), color="ink", width=style.CURVE)
    r = 0.07
    c.rounded_rect(0.0, top + 0.02, 0.3, top + 0.14, 0.04, color="ink", width=style.VECTOR,
                   fill=tint("muted", 0.85))
    c.circle((r, top - r + 0.02), r, color="ink", width=style.VECTOR, fill=tint("accent", 0.6))
    c.circle((r, r), r, color="ink", width=style.VECTOR, fill=tint("accent", 0.6))
    c.segment((r, top - 2 * r), (r, 2 * r + 0.02), color="muted", width=style.CTRL, dash="dotted")
    c.arrow((0.42, top - r + 0.02), (0.42, r), color="muted", width=style.CTRL, both=True)
    c.label((0.42, top / 2), "H", pos="right", gap=3)
    c.label((0.3, top + 0.08), r"\text{release}", pos="right", gap=3)
    c.polygon([(0.75, 0.0), (1.25, 0.0), (1.25, 0.05), (0.75, 0.05)], color="ink", width=style.VECTOR,
              fill=tint("muted", 0.85))
    c.label((1.0, 0.05), r"\text{phone}", pos="above", gap=3)
