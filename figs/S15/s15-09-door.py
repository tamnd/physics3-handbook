"""S15, Chapter 9, fig:trq-door, the still of the moving figure trq-door. A door 0.80 m wide seen from above, drawn
three times, with the hinge (the axis, end on) at its left end. The same push of 20 N acts at right angles to the
door at the handle (0.75 m from the hinge), at the middle (0.40 m) and at the hinge (0 m): torques of 15 N m, 8.0 N m
and 0 about the axis, counterclockwise seen from above (_s15_09a.DOOR_*). A curved arrow round each hinge shows the
turn; its span is in proportion to the torque. These are the start numbers of the moving version.
"""

from _s15_09a import DOOR_R, DOOR_TAU, DOOR_W, axis_mark, turn_arrow

from phb.figlib import figure, style

GAP = 1.3                      # from one door to the next, m of the drawing
T = 0.045                      # the thickness of the door
ARROW = 0.38                   # the length of the push arrow (not to scale)
WORDS = ("at the handle", "at the middle", "at the hinge")

ALT = ("Three copies of a door seen from above, each a long thin bar with its hinge, a small circle with a dot, at "
       "its left end against a short piece of wall. Under each door an arrow marked F pushes up on the door at "
       "right angles: on the first at the handle near the right end, on the second at the middle, and on the third "
       "at the hinge. A curved arrow turns counterclockwise round the first hinge, marked tau equals 15 N m, and a "
       "shorter one round the second hinge, marked tau equals 8.0 N m. The third door has no curved arrow and is "
       "marked tau equals 0.")


@figure("s15-09-door", size=(4.3, 1.55), alt=ALT)
def door(c):
    for k, (r, t) in enumerate(zip(DOOR_R, DOOR_TAU)):
        x0 = k * GAP
        c.polygon([(x0 - 0.3, -0.05), (x0 - 0.04, -0.05), (x0 - 0.04, 0.05), (x0 - 0.3, 0.05)], fill="light",
                  color="ink", width=style.VECTOR)
        c.polygon([(x0, -T / 2), (x0 + DOOR_W, -T / 2), (x0 + DOOR_W, T / 2), (x0, T / 2)], fill="white",
                  color="ink", width=style.VECTOR)
        c.segment((x0 + DOOR_R[0], -T / 2), (x0 + DOOR_R[0], -T / 2 - 0.05), color="ink", width=style.CURVE)
        axis_mark(c, (x0, 0.0), 0.03)
        c.arrow((x0 + r, -T / 2 - ARROW), (x0 + r, -T / 2 - 0.005), color="accent", width=style.CURVE, label="F",
                pos="right", at=0.3)
        c.text((x0 + 0.4, -T / 2 - ARROW - 0.04), WORDS[k], pos="below")
        if t > 0:
            turn_arrow(c, (x0, 0.0), 0.42, 12, 12 + 3.0 * t, ccw=True)
            v = f"{t:.0f}" if t >= 10 else f"{t:.1f}"
            c.label((x0 + 0.45, 0.32), rf"\tau = {v}\,\mathrm{{N\,m}}", pos="right", gap=2)
        else:
            c.label((x0 + 0.1, 0.12), r"\tau = 0", pos="above right", gap=2)
