"""E1, Chapter 1, fig:chg-drop-forces. The forces on one oil drop at constant speed.

(a) Falling at speed v_1 with the plates off: the weight mg down, the Stokes drag 6 pi eta a v_1 up, of equal length.
(b) Rising at speed v_2 with the plates on: the electric force qV/d up; the weight and the drag 6 pi eta a v_2 down.
The up arrow is as long as the two down arrows together, so the net force is zero in both panels. The lengths are
drawn for v_2 = 0.6 v_1, an example, not a measured drop.
"""

from _e1_01 import force

from phb.figlib import WIDE, figure, style, tint

W = 1.0                  # the weight, in drawing units
V2 = 0.6                 # v_2 / v_1 in the drawing
DRAG1 = W                # (a) the drag balances the weight
DRAG2 = V2 * DRAG1       # Stokes: the drag is proportional to the speed
EL = W + DRAG2           # (b) the electric force balances weight and drag
R = 0.16

assert abs(DRAG1 - W) < 1e-12 and abs(EL - (W + DRAG2)) < 1e-12

ALT = ("Two free-body diagrams of an oil drop. In the first, the drop falls at speed v1: the weight mg points down and "
       "the drag 6 pi eta a v1 points up, with equal lengths. In the second, the drop rises at speed v2: the electric "
       "force qV/d points up; the weight mg and the drag 6 pi eta a v2 both point down, and the up arrow equals the "
       "two down arrows together.")


def drop(c, v, name):
    c.view(-1.4, 1.6, -1.6, 2.0)
    c.circle((0, 0), R, color="ink", width=style.CTRL, fill=tint("muted", 0.75))
    x = -0.75
    c.arrow((x, -0.3 * v), (x, 0.3 * v), color="muted", width=style.CONSTR)
    c.label((x, 0), name, pos="left", color="muted", size="footnotesize")


@figure("e1-01-drop-forces", size=(WIDE, 2.6), panels=2, alt=ALT)
def drop_forces(a, b):
    drop(a, -1, "v_1")
    force(a, (0, -R), (0, -W), "mg", pos="right")
    force(a, (0, R), (0, DRAG1), "6\\pi\\eta a v_1", pos="right")
    a.text((0, -R - W - 0.15), "plates off", pos="below", size="footnotesize", color="muted")
    a.caption = "falling"
    drop(b, +1, "v_2")
    force(b, (0, R), (0, EL), "qV/d", pos="right")
    force(b, (-0.07, -R), (0, -W), "mg", pos="left")
    force(b, (0.07, -R), (0, -DRAG2), "6\\pi\\eta a v_2", pos="right")
    b.text((0, -R - W - 0.15), "plates on", pos="below", size="footnotesize", color="muted")
    b.caption = "rising"
