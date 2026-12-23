"""F2, Chapter 13, fig:rpt-overlap. Overlapping bars are not the test of compatibility.

Two independent results with the same standard uncertainty u on a line marked in units of u. (a) A gap of OV_A u
with bars of +- u: the bars miss each other, yet zeta = OV_A/sqrt(2) is below 2. (b) A gap of OV_B u with bars of
+- 2u: the bars overlap, yet zeta = OV_B/sqrt(2) is above 2.
"""

from _f2_13 import OV_A, OV_B, OV_ZA, OV_ZB

from phb.figlib import FULL, figure, style

assert OV_A > 2 and OV_ZA < 2 and OV_B < 4 and OV_ZB > 2
assert f"{OV_ZA:.2f}" == "1.70" and f"{OV_ZB:.2f}" == "2.40"

ALT = ("Two panels, one above the other, each a horizontal line marked from -2 to 6 in units of u with two dots on "
       "it. (a) Dots at 0 and 2.4, each with a bar of plus or minus 1; the bars leave a gap. The panel reads zeta = "
       "1.70, compatible. (b) Dots at 0 and 3.4, each with a bar of plus or minus 2; the bars overlap. The panel "
       "reads zeta = 2.40, not compatible.")

X0, SC = 0.9, 0.42          # the drawing x of the value 0 and the length of one u


def X(v):
    return X0 + SC * v


def result(c, v, w, y, color):
    p, q = (X(v - w), y), (X(v + w), y)
    c.segment(p, q, color=color, width=style.CURVE)
    for x in (p[0], q[0]):
        c.segment((x, y - 0.07), (x, y + 0.07), color=color, width=style.VECTOR)
    c.point((X(v), y), color=color, r=2.0)


def panel(c, y, tag, gap, w, z, verdict):
    c.label((0.0, y + 0.25), tag, pos="right")
    c.segment((X(-2.3), y - 0.35), (X(6.3), y - 0.35), color="ink", width=style.AXIS)
    for v in range(-2, 7):
        c.tick((X(v), y - 0.35))
        c.label((X(v), y - 0.35), f"{v}", pos="below", tick=True)
    c.label((X(6.3), y - 0.35), r"\text{units of } u", pos="right")
    result(c, 0.0, w, y + 0.06, "accent")
    result(c, gap, w, y - 0.06, "ink")
    c.label((X(6.6), y + 0.22), z, pos="right")
    c.label((X(6.6), y - 0.02), verdict, pos="right")


@figure("f2-13-overlap", size=(FULL, 2.2), aspect="auto", alt=ALT)
def overlap(c):
    panel(c, 1.4, r"\text{(a)}", OV_A, 1.0, rf"\zeta = {OV_ZA:.2f}", r"\text{compatible}")
    panel(c, 0.0, r"\text{(b)}", OV_B, 2.0, rf"\zeta = {OV_ZB:.2f}", r"\text{not compatible}")
