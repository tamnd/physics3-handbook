"""S15, Chapter 12, fig:amo-chair (lab:amo-chair, sec:amo-chair-lab), the still of the moving figure amo-chair. A
person sits on a swivel chair, seen from the front, with the feet off the floor and a phone flat on the lap, its z
axis up. The upright axis of the chair is a dashed line, and a curved arrow round it shows the counterclockwise
turn. (a) Arms out: a bottle in each hand at CH_R_OUT = 0.70 m from the axis. (b) Arms in: the bottles at the
chest, CH_R_IN = 0.20 m from the axis. The sizes are rough, in metres, and the drawing is not to scale with the
model of _s15_12d.py except for the two distances r. The numbers of the model (CH_* of _s15_12d.py) are the start
numbers of amo-chair.
"""

from _s15_12a import axis_line, spin_arrow
from _s15_12d import CH_R_IN, CH_R_OUT, s

from phb.figlib import figure, style
from phb.figlib import physics as ph

SH_X, SH_Y = 0.17, 1.00       # m, the shoulders
DIM_Y = 1.34                  # m, the height of the line that marks r
R_TXT = {"out": s(CH_R_OUT, ".2f"), "in": s(CH_R_IN, ".2f")}
assert R_TXT == {"out": "0.70", "in": "0.20"}

ALT = ("Two drawings of a person on a swivel chair, seen from the front. The chair has a base on small wheels, a "
       "column, a seat and a back. The person sits upright with the feet off the floor. A phone lies flat on one "
       "knee, and an arrow from it points straight up, marked z. A dashed upright line through the column and the "
       "head is the axis of the chair, and a curved arrow round its top shows a counterclockwise turn seen from "
       "above. (a) Arms out: the arms reach straight out to the sides, with a bottle in each hand. A line from the "
       "axis to one bottle is marked r = 0.70 m. (b) Arms in: the elbows are bent, and the bottles are at the chest. "
       "The line from the axis to one bottle is marked r = 0.20 m.")


def bottle(c, x, y):
    """A small bottle held upright, its middle at (x, y)."""
    c.rounded_rect(x - 0.035, y - 0.10, x + 0.035, y + 0.08, 0.015, color="ink", width=style.CTRL,
                   fill="accent!25")
    c.path([(x - 0.018, y + 0.08), (x + 0.018, y + 0.08), (x + 0.018, y + 0.11), (x - 0.018, y + 0.11)],
           color="ink", width=style.CTRL, closed=True, fill="accent")


def chair_and_person(c, arms):
    ph.ground(c, -0.9, 0.9, 0.0)
    for x in (-0.30, 0.0, 0.30):                                              # the wheels
        c.circle((x, 0.035), 0.035, color="ink", width=style.CTRL, fill="white")
    c.path([(-0.32, 0.07), (0.32, 0.07), (0.30, 0.10), (-0.30, 0.10)], color="ink", width=style.CTRL,
           closed=True, fill="muted!35")                                       # the base
    c.path([(-0.025, 0.10), (0.025, 0.10), (0.025, 0.44), (-0.025, 0.44)], color="ink", width=style.CTRL,
           closed=True, fill="muted!35")                                       # the column
    c.rounded_rect(-0.21, 0.62, 0.21, 1.02, 0.04, color="ink", width=style.CTRL, fill="muted!35")   # the back
    c.rounded_rect(-0.26, 0.44, 0.26, 0.51, 0.025, color="ink", width=style.CTRL, fill="muted!35")  # the seat
    c.rounded_rect(-SH_X, 0.50, SH_X, 1.06, 0.06, color="ink", width=style.VECTOR, fill="light")    # the body
    c.circle((0.0, 1.17), 0.10, color="ink", width=style.VECTOR, fill="white")                       # the head
    for sx in (-1, 1):
        c.rounded_rect(min(sx * 0.02, sx * 0.17), 0.49, max(sx * 0.02, sx * 0.17), 0.60, 0.04, color="ink",
                       width=style.VECTOR, fill="light")                       # a knee, the thigh toward us
        c.path([(sx * 0.10, 0.50), (sx * 0.11, 0.30), (sx * 0.09, 0.22)], color="ink", width=1.6)    # a shin
        c.path([(sx * 0.09, 0.22), (sx * 0.15, 0.19)], color="ink", width=1.6)                     # a foot, lifted
    c.path([(0.03, 0.60), (0.17, 0.60), (0.17, 0.625), (0.03, 0.625)], color="ink", width=style.CTRL,
           closed=True, fill="ink")                                            # the phone, flat on a knee
    c.path([(0.10, 0.625), (0.10, 0.88)], color="accent", width=style.AXIS, arrow="->")
    c.label((0.10, 0.88), "z", pos="right", gap=2)
    c.text((0.19, 0.58), "phone", pos="right")
    r = CH_R_OUT if arms == "out" else CH_R_IN
    for sx in (-1, 1):
        sh = (sx * SH_X, SH_Y)
        if arms == "out":
            hand = (sx * r, SH_Y - 0.01)
            bottle(c, hand[0], hand[1])
            c.segment(sh, hand, color="ink", width=1.6)
        else:
            elbow = (sx * 0.33, 0.80)
            hand = (sx * r, 0.93)
            bottle(c, hand[0], hand[1])
            c.path([sh, elbow, hand], color="ink", width=1.6)
        c.circle(hand, 0.028, color="ink", width=style.CTRL, fill="white")
    axis_line(c, 0.0, 0.0, 1.66)
    spin_arrow(c, (0.0, 1.58), 0.13, 0.04)
    top = SH_Y + 0.11 if arms == "out" else 1.05
    c.segment((r, top + 0.02), (r, DIM_Y + 0.05), color="muted", width=style.CTRL)
    c.path([(0.0, DIM_Y), (r, DIM_Y)], color="ink", width=style.CTRL, arrow="<->")
    txt = r"r = " + R_TXT[arms] + r"\,\mathrm{m}"
    if arms == "out":
        c.label((r / 2 + 0.06, DIM_Y), txt, pos="above", gap=2)
    else:
        c.label((r, DIM_Y), txt, pos="right", gap=3)


def panel(c, arms):
    c.view(-0.92, 0.92, -0.08, 1.70)
    chair_and_person(c, arms)


@figure("s15-12-chair", size=(4.6, 2.3), panels=2, share=False, alt=ALT)
def chair_still(a, b):
    a.caption = "arms out"
    b.caption = "arms in"
    panel(a, "out")
    panel(b, "in")
