"""T1, Chapter 8, fig:ent-predict. The question before the chapter: two ways to double the volume of a gas at 300 K.

(a) A cylinder in a water bath: the piston moves slowly from its first place, dashed, to twice the volume, and heat
comes in from the bath. (b) Two vessels of the same size with a valve between them, one with gas and one empty, and a
wall of insulation all round. A drawing, not to scale. Asserted: in both the volume of the gas doubles.
"""

from _t1_08 import GREY, PALE, rect

from phb.figlib import FULL, figure, style, tint

V0, V1 = 0.75, 1.5                 # the length of the gas in (a); the area of the cylinder is fixed
SIDE = 0.8                         # each vessel of (b)
assert V1 / V0 == 2.0 and (SIDE + SIDE) / SIDE == 2.0

ALT = ("Two drawings. (a) A cylinder lies in a water bath at 300 kelvins. Its piston has moved to the right from a "
       "dashed first place, so that the gas now fills twice the length, and arrows show heat that comes in from the "
       "bath. (b) Two boxes of the same size stand side by side with a valve between them and a thick wall of "
       "insulation round both. The left box holds the gas at 300 kelvins, the right box is empty, and an arrow "
       "through the valve shows where the gas will rush.")


@figure("t1-08-predict", size=(FULL, 1.9), panels=2, alt=ALT)
def predict(a, b):
    rect(a, -0.25, -0.35, 2.15, 0.95, tint("muted", 0.88), width=style.VECTOR)
    rect(a, 0.0, 0.05, V1, 0.65, PALE, color=None)
    a.path([(1.95, 0.65), (0.0, 0.65), (0.0, 0.05), (1.95, 0.05)], color="ink", width=style.CURVE)
    a.path([(V0, 0.05), (V0, 0.65)], color="ink", width=style.CTRL, dash="dashed")
    rect(a, V1, 0.05, V1 + 0.09, 0.65, tint("muted", 0.4), width=style.VECTOR)
    rect(a, V1 + 0.09, 0.31, 2.35, 0.39, tint("muted", 0.4), width=style.CTRL)
    a.arrow((V0 + 0.1, 0.35), (V1 - 0.12, 0.35), color="ink", width=style.VECTOR)
    a.text((0.37, 0.35), "gas", pos="center", size="footnotesize")
    for x in (0.35, 0.75, 1.15):
        a.arrow((x, -0.22), (x, 0.13), color="accent", width=style.VECTOR)
    a.label((1.2, -0.12), r"300\,\mathrm{K}", pos="right", size="footnotesize", gap=2)
    a.text((-0.2, 0.81), "water bath", pos="right", size="footnotesize", gap=0)
    a.caption = "slowly, against a piston"

    g, w = 0.3, 0.13
    x1 = 2 * SIDE + g
    rect(b, -w, -w - 0.05, x1 + w, SIDE + w - 0.05, GREY, width=style.CTRL)
    y0, y1 = -0.05, SIDE - 0.05
    rect(b, 0, y0, SIDE, y1, PALE, width=style.VECTOR)
    rect(b, SIDE + g, y0, x1, y1, "white", width=style.VECTOR)
    m = (y0 + y1) / 2
    rect(b, SIDE, m - 0.06, SIDE + g, m + 0.06, "white", color=None)
    b.path([(SIDE, m - 0.06), (SIDE + g, m - 0.06)], color="ink", width=style.VECTOR)
    b.path([(SIDE, m + 0.06), (SIDE + g, m + 0.06)], color="ink", width=style.VECTOR)
    b.path([(SIDE + g / 2, m + 0.06), (SIDE + g / 2, m + 0.2)], color="ink", width=style.VECTOR)
    b.path([(SIDE + g / 2 - 0.08, m + 0.2), (SIDE + g / 2 + 0.08, m + 0.2)], color="ink", width=style.CURVE)
    b.arrow((SIDE - 0.2, m), (SIDE + g + 0.25, m), color="ink", width=style.VECTOR)
    b.text((SIDE / 2 - 0.1, m + 0.18), "gas", pos="center", size="footnotesize")
    b.label((SIDE / 2 - 0.05, m - 0.2), r"300\,\mathrm{K}", pos="center", size="footnotesize")
    b.text((SIDE * 1.5 + g + 0.05, m + 0.2), "empty", pos="center", size="footnotesize")
    b.caption = "at once, through a valve"
