"""S14, Chapter 12, fig:spr-wire (sec:spr-materials; the still of the moving figure spr-wire; ex:spr-steel-wire).
A uniform wire hangs from a ceiling, and a load pulls its lower end down with the force F (an arrow from the end of
the wire). The dashed line marks the lower end with no load. Double arrows mark the length L (from the ceiling to the
dashed line) and the extension Delta L (from the dashed line to the end), drawn much larger than it is. A circle to
the right, joined to the wire by two thin lines, is the cross-section of area A. No numbers.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

LD = 2.0                 # the length with no load, in units of the drawing
DL = 0.36                # the extension, drawn much larger than it is
W = 0.06                 # the width of the wire
YC, RC, XC = -0.75, 0.24, 1.05      # the cross-section: height of the cut, radius, centre

ALT = ("A thin upright wire hangs from a hatched ceiling. Its lower end lies a little below a short dashed line. An "
       "arrow points down from the lower end, marked F. On the left a double arrow from the ceiling to the dashed line "
       "is marked L. On the right a short double arrow from the dashed line to the end of the wire is marked delta L. "
       "Two thin lines go from the wire to a shaded circle on the right, marked A, with the words cross-section "
       "below it.")


@figure("s14-12-wire", size=(3.2, 2.6), aspect="equal", alt=ALT)
def wire(c):
    ph.ceiling(c, -0.55, 0.55, 0.0)
    yb = -LD - DL
    c.path([(-W / 2, 0.0), (W / 2, 0.0), (W / 2, yb), (-W / 2, yb)], color="ink", width=style.CTRL, closed=True,
           fill="muted!35")
    c.path([(-0.35, -LD), (0.35, -LD)], color="muted", width=style.CTRL, dash="dashed")
    ph.force(c, (0.0, yb), (0.0, -0.55), kind="tension")
    c.label((0.0, yb - 0.55), "F", pos="right", gap=4, color=ph.FORCES["tension"])
    ph.dimension(c, (-0.5, -LD), (-0.5, 0.0), None)
    c.label((-0.5, -LD / 2), "L", pos="left", gap=4)
    ph.dimension(c, (0.3, yb), (0.3, -LD), None)
    c.label((0.3, -LD - DL / 2), r"\Delta L", pos="right", gap=4)
    # the cross-section
    for s in (1, -1):
        c.path([(W / 2, YC + s * 0.03), (XC, YC + s * RC)], color="muted", width=style.GRID)
    c.circle((XC, YC), RC, color="ink", width=style.CTRL, fill="muted!35")
    c.label((XC, YC), "A", pos="center")
    c.text((XC, YC - RC), "cross-section", pos="below", gap=4)
