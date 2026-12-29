"""S15, Chapter 12, fig:amo-opening (the opening and the Predict). A skater in a spin on one skate, seen from the
front, drawn to a rough scale in metres: (a) with the arms out to the sides, (b) with the arms folded across the
chest. A dashed upright line through the body marks the axis of the spin. Over the head, an arrow round the axis,
in the accent, marks the turn: one arrow with the arms out, labelled slow, and two with the arms in, labelled fast.
The ice is a line under the skate. No numbers.
"""

from _s15_12a import axis_line, skater, spin_arrow

from phb.figlib import figure, style

ALT = ("Two panels, each with a skater seen from the front, spinning on one skate on a line of ice. A dashed upright "
       "line through the body marks the axis. (a) Arms out: the arms stretch straight out to the sides. Over the "
       "head, one curved arrow in colour goes round the axis, labelled slow. (b) Arms in: the arms are folded "
       "across the chest. Over the head, two curved arrows in colour go round the axis, labelled fast.")


def panel(c, arms):
    c.segment((-0.95, 0.0), (0.95, 0.0), color="muted", width=style.VECTOR)
    axis_line(c, 0.0, -0.08, 2.08)
    skater(c, 0.0, arms)
    if arms == "out":
        spin_arrow(c, (0.0, 1.88), 0.42, 0.09)
        c.text((0.47, 1.90), "slow", pos="right", color="accent")
    else:
        spin_arrow(c, (0.0, 1.80), 0.42, 0.09, width=1.2)
        spin_arrow(c, (0.0, 1.96), 0.42, 0.09, width=1.2)
        c.text((0.47, 1.90), "fast", pos="right", color="accent")


@figure("s15-12-opening", size=(4.6, 2.3), panels=2, ratios=(1.0, 1.0), alt=ALT)
def opening(a, b):
    a.caption = "arms out"
    b.caption = "arms in"
    panel(a, "out")
    panel(b, "in")
