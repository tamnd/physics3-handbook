"""F2, Chapter 6, fig:prp-tile (ex:prp-tile). Why the area of a square changes by 2 a delta.

A square of side a grows by delta on two sides, drawn not to scale. The change of area is two strips a by delta,
shaded and kept by the first-order rule, and a corner square delta by delta, dashed and dropped. The numbers for
a = 300 mm and delta = u(a) = 0.5 mm (_f2_06): the strips are 300 mm^2 together, the corner 0.25 mm^2. The asserts
check them against the steps of ex:prp-tile.
"""

from _f2_06 import A_SIDE, TILE_DN, TILE_UP, U_SIDE, U_TILE

from phb.figlib import figure, style, tint

STRIPS, CORNER = 2 * A_SIDE * U_SIDE, U_SIDE ** 2
assert STRIPS == U_TILE and f"{STRIPS:g}" == "300" and f"{CORNER:g}" == "0.25"
assert abs(TILE_UP - (STRIPS + CORNER)) < 1e-9 and abs(TILE_DN - (STRIPS - CORNER)) < 1e-9

ALT = ("A square with both sides labelled a, and a thin strip of width delta added along its right side and along "
       "its top, each labelled a delta and shaded. A small dashed square of side delta fills the corner between "
       "the strips, labelled delta squared. To the right: kept, 2 a delta = 300 square millimetres; dropped, "
       "delta squared = 0.25 square millimetres.")

S, D = 2.0, 0.32       # the side and the growth in the drawing, not to scale


@figure("f2-06-tile", size=(4.25, 2.6), alt=ALT)
def tile(c):
    c.polygon([(0, 0), (S, 0), (S, S), (0, S)], color="ink", width=style.CURVE, fill=tint("muted", 0.92))
    c.polygon([(S, 0), (S + D, 0), (S + D, S), (S, S)], color="accent", width=style.VECTOR, fill=tint("accent", 0.6))
    c.polygon([(0, S), (S, S), (S, S + D), (0, S + D)], color="accent", width=style.VECTOR, fill=tint("accent", 0.6))
    c.polygon([(S, S), (S + D, S), (S + D, S + D), (S, S + D)], color="muted", width=style.CTRL, dash="dashed")
    c.label((S / 2, 0), "a", pos="below", gap=3)
    c.label((0, S / 2), "a", pos="left", gap=3)
    c.arrow((S, -0.22), (S + D, -0.22), both=True, color="ink", width=style.CTRL)
    c.label((S + D, -0.22), r"\delta", pos="right", gap=2)
    c.arrow((-0.22, S), (-0.22, S + D), both=True, color="ink", width=style.CTRL)
    c.label((-0.22, S + D / 2), r"\delta", pos="left", gap=2)
    c.label((S + D, S / 2), r"a\delta", pos="right", gap=3, color="accent")
    c.label((S / 2, S + D), r"a\delta", pos="above", gap=3, color="accent")
    c.label((S + D, S + D), r"\delta^2", pos="above right", gap=2)
    c.label((S + D + 0.6, S * 0.62), rf"\text{{kept: }} 2a\delta = {STRIPS:g}\ \mathrm{{mm^2}}", pos="right",
            gap=0, color="accent")
    c.label((S + D + 0.6, S * 0.32), rf"\text{{dropped: }} \delta^2 = {CORNER:g}\ \mathrm{{mm^2}}", pos="right",
            gap=0)
