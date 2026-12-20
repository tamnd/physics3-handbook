"""M1, Chapter 10, fig:equilibrium-two-conditions. A ruler on a smooth table, seen from above, with two forces of the
same size F and opposite directions. (a) The forces act along one line, the axis of the ruler: no net force, no net
torque. (b) The forces act at a right angle to the ruler at its two ends, on two parallel lines a distance d apart: no
net force, but the torque F d about the centre (here counterclockwise), so the ruler turns."""

from _m1_10 import PUSH, add, force, polar

from phb.figlib import FULL, figure, style, tint

LR = 2.0   # the length of the ruler
F = 0.75   # the length of each force arrow

ALT = ("Two drawings of a ruler seen from above. (a) Two equal arrows pull on the ends of the ruler along its axis, "
       "one to the left and one to the right; the ruler stays at rest. (b) An arrow pushes up at the right end of the "
       "ruler and an equal arrow pushes down at the left end. Dashed lines through the arrows are a distance d apart, "
       "and a curved arrow around the centre shows that the ruler turns counterclockwise.")


def ruler(c, x0):
    c.polygon([(x0, -0.08), (x0 + LR, -0.08), (x0 + LR, 0.08), (x0, 0.08)], fill=tint("ink", 0.85), color="ink",
              width=style.VECTOR)
    c.point((x0 + LR / 2, 0), r=1.8)


@figure("m1-10-equilibrium-two-conditions", size=(FULL, 1.9), alt=ALT)
def two_conditions(c):
    ruler(c, 0.0)
    c.segment((-F - 0.2, 0), (LR + F + 0.2, 0), color="muted", width=style.CONSTR, dash="dashed")
    force(c, (0.0, 0.0), (-F, 0), r"-\mathbf{F}", color=PUSH, pos="above")
    force(c, (LR, 0.0), (F, 0), r"\mathbf{F}", color=PUSH, pos="above")
    c.text((LR / 2, -0.95), "(a) at rest", pos="center")
    x0 = LR + 2 * F + 1.0
    ruler(c, x0)
    for x in (x0, x0 + LR):
        c.segment((x, -F - 0.15), (x, F + 0.15), color="muted", width=style.CONSTR, dash="dashed")
    force(c, (x0 + LR, 0.0), (0, F), r"\mathbf{F}", color=PUSH, pos="right")
    force(c, (x0, 0.0), (0, -F), r"-\mathbf{F}", color=PUSH, pos="left")
    c.arrow((x0, F + 0.1), (x0 + LR, F + 0.1), color="mutedtext", width=style.CTRL, both=True)
    c.label((x0 + LR / 2, F + 0.1), "d", pos="above", color="mutedtext")
    c.arc((x0 + LR / 2, 0), 0.45, -60, 60, color="mutedtext", width=style.VECTOR, arrow="->")
    c.label(add((x0 + LR / 2, 0), polar(0.45, -60)), "\\tau = Fd", pos="below right")
    c.text((x0 + LR / 2, -0.95), "(b) turns", pos="center")
