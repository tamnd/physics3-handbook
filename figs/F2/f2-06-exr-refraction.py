"""F2, Chapter 6, fig:prp-exr-refraction (exr:prp-refraction). A ray from the upper left meets the flat top face of a
glass block and goes on, bent toward the normal, inside the glass. The dashed normal stands at the point where the
ray meets the face. The angle i is marked between the ray and the normal in the air, and r between the ray and the
normal in the glass. The rays are drawn at 40 and 25 degrees, the angles of the exercise, but no numbers are printed;
the asserts check that the drawn angles match them.
"""

import math

from phb.figlib import WIDE, figure, style, tint

I, R, L = 40.0, 25.0, 1.35
P_IN = (-L * math.sin(math.radians(I)), L * math.cos(math.radians(I)))
P_OUT = (L * math.sin(math.radians(R)), -L * math.cos(math.radians(R)))
assert abs(math.degrees(math.atan2(-P_IN[0], P_IN[1])) - I) < 1e-9
assert abs(math.degrees(math.atan2(P_OUT[0], -P_OUT[1])) - R) < 1e-9

ALT = ("A glass block seen from the side, its flat top face level, with air above. A ray comes down from the upper "
       "left and meets the top face at a point, where a dashed normal stands upright through the face. Inside the "
       "glass the ray goes on down to the right, closer to the normal. The angle between the ray and the normal in "
       "the air is marked i, and the angle between the ray and the normal in the glass is marked r.")


@figure("f2-06-exr-refraction", size=(WIDE, 2.0), alt=ALT)
def exr_refraction(c):
    c.polygon([(-1.7, -1.4), (1.7, -1.4), (1.7, 0), (-1.7, 0)], color="ink", width=style.CURVE,
              fill=tint("muted", 0.85))
    c.segment((0, -1.35), (0, 1.3), color="muted", width=style.CTRL, dash="dashed")
    c.path([P_IN, (0, 0)], color="accent", width=style.CURVE, arrow="->")
    c.path([(0, 0), P_OUT], color="accent", width=style.CURVE, arrow="->")
    c.angle((0, 0), (0, 1), P_IN, "i", r=26)
    c.angle((0, 0), (0, -1), P_OUT, "r", r=30)
    c.label((1.6, 0.05), r"\text{air}", pos="above left", gap=2)
    c.label((1.6, -0.05), r"\text{glass}", pos="below left", gap=2)
