"""R1, Chapter 8, fig:emc-triangle. The energy, the momentum and the mass of an electron, in MeV.

(a) The right triangle of eq:emc-relation for an electron with K = 1 MeV: the legs mc^2 = 0.511 MeV (upright) and
pc = 1.422 MeV (across), the long side E = 1.511 MeV, and the angle theta at the top between mc^2 and E, with
sin theta = pc/E = beta = 0.941 and cos theta = 1/gamma (ex:emc-electron-mev).
(b) E against pc: the electron, E = sqrt((pc)^2 + (mc^2)^2), solid; a particle of zero mass, E = pc, dashed; and
Newton's E = mc^2 + p^2/2m = mc^2 + (pc)^2/(2 mc^2), dotted, cut at the top. At the pc of the dot Newton gives
2.490 MeV.
"""

import math

from phb.figlib import FULL, figure, style

MC2 = 0.51099895                 # MeV [navas2024]
E = MC2 + 1.0
PC = math.sqrt(E ** 2 - MC2 ** 2)
BETA = PC / E
THETA = math.degrees(math.asin(BETA))
assert round(PC, 3) == 1.422 and round(E, 3) == 1.511
assert round(BETA, 3) == 0.941 and round(THETA, 1) == 70.2
NEWTON = MC2 + PC ** 2 / (2 * MC2)
assert round(NEWTON, 2) == 2.49

SPAN, TOP = 3.0, 3.25

ALT = ("Two panels. The first is a right triangle with the right angle at the lower left. Its upright side is "
       "m c squared, 0.511 MeV, its bottom side is p c, 1.422 MeV, and its long side is E, 1.511 MeV. The angle "
       "theta at the top, between the upright side and the long side, is 70.2 degrees. The second is a graph "
       "of the energy against p c, both in MeV, from 0 to 3. The solid curve of the electron starts at 0.511 on "
       "the upright axis and bends over toward the dashed line E equals p c of a particle of zero mass, staying "
       "above it. A dot on the solid curve at 1.422 and 1.511 marks the electron of the first panel. Newton's "
       "dotted parabola starts at the same point on the axis and rises far above the solid curve.")


@figure("r1-08-triangle", size=(FULL, 2.9), panels=2, share=False, alt=ALT)
def triangle(a, b):
    # (a) the triangle
    a.view(-0.5, 1.75, -0.32, 0.75)
    corner, foot, top = (0.0, 0.0), (PC, 0.0), (0.0, MC2)
    a.path([corner, foot, top], color="accent", width=style.CURVE, closed=True)
    a.right_angle(corner, foot, top)
    a.angle(top, corner, foot, label="\\theta", r=14.0)
    a.label((0.0, 0.5 * MC2), "mc^2 = 0.511", pos="left", gap=4)
    a.label((0.5 * PC, 0.0), "pc = 1.422", pos="below", gap=4)
    a.label((0.5 * PC, 0.5 * MC2), "E = 1.511", pos="above right", gap=3)
    a.caption = "an electron with $K = 1$ MeV"
    # (b) E against pc
    b.view(-0.75, SPAN + 0.45, -0.5, TOP + 0.3)
    b.path([(0.0, 0.0), (SPAN + 0.25, 0.0)], color="ink", width=style.AXIS, arrow="->")
    b.path([(0.0, 0.0), (0.0, TOP)], color="ink", width=style.AXIS, arrow="->")
    for v in (1, 2, 3):
        b.tick((v, 0.0), (0, 1))
        b.label((v, 0.0), f"{v}", pos="below", size="footnotesize", gap=2.6, tick=True)
        b.tick((0.0, v), (1, 0))
        b.label((0.0, v), f"{v}", pos="left", size="footnotesize", gap=2.6, tick=True)
    b.label((0.0, 0.0), "0", pos="below left", size="footnotesize", gap=2.6, tick=True)
    b.function(lambda x: math.sqrt(x * x + MC2 * MC2), 0.0, SPAN, n=200, color="accent")
    b.path([(0.0, 0.0), (SPAN, SPAN)], color="ink", width=style.CURVE, dash="dashed")
    top_n = math.sqrt((TOP - 0.15 - MC2) * 2 * MC2)
    b.function(lambda x: MC2 + x * x / (2 * MC2), 0.0, top_n, n=100, color="ink", width=style.CURVE,
               dash="dotted")
    b.point((PC, E), color="accent", r=2.4)
    b.text((SPAN, math.sqrt(SPAN ** 2 + MC2 ** 2)), "electron", pos="above left", color="accent", gap=4)
    b.label((2.2, 2.2), "m = 0", pos="below right", gap=4)
    b.text((top_n, TOP - 0.15), "Newton", pos="right", gap=4)
    b.text((SPAN + 0.25, 0.0), "$pc$ (MeV)", pos="above left", gap=4)
    b.text((0.0, TOP), "$E$ (MeV)", pos="right", gap=5)
    b.caption = "energy against momentum"
