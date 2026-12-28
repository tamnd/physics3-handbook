"""S15, Chapter 7, fig:mom-cars-setup (lab:mom-cars, sec:mom-cars-lab). The set-up of the toy-car lab, not to scale.
(a) What the phone sees: a table with a book standing at each end as a stop, two toy cars with a dot on the side of
each, car 1 moving to the right (open arrow v_1) towards car 2 at rest, a strip of Velcro on the front of car 1 and on
the back of car 2, and a metre stick in front of the cars along their path; the positive direction to the right.
(b) Seen from above: the table, the two stops, the two cars on their path, the metre stick beside the path on the
side of the phone, and the phone about 1 m away, square onto the path, with two dashed lines of view to the stops.
"""

from _s15_03a import open_arrow
from _s15_06a import crash_car, positive

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = 0.7                                  # (a): the length of a car
R1, R2 = 0.2, 1.15                      # (a): the rears of the cars
YP = 0.15                               # (b): the phone
YT = 1.0                                 # (b): the path

ALT = ("Two parts, not to scale. (a) What the phone sees: a table with an upright book at each end, each marked "
       "stop. Two toy cars stand on the table, each with a dot on its side. Above the left car, car 1, an open arrow "
       "marked v 1 points to the right, towards the right car, car 2, which is marked at rest. A small strip of "
       "Velcro sits on the front of car 1 and on the back of car 2. A metre stick with ticks lies in front of the "
       "cars along their path. A thin arrow at the top, marked positive, points to the right. (b) Seen from above: "
       "the table as a rectangle with a stop at each end, two small rectangles for car 1 and car 2 on their path, "
       "and the metre stick beside the path. A phone sits about 1 m below the path, square onto it, with two thin "
       "dashed lines from the phone to the stops. A double arrow at the side marks the distance of about 1 m.")


def box(c, x0, y0, x1, y1, fill, color="ink"):
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, width=style.CTRL, closed=True, fill=fill)


@figure("s15-07-lab-setup", size=(5.0, 1.8), panels=2, ratios=(1.35, 1), alt=ALT)
def lab_setup(a, b):
    a.caption = "what the phone sees"
    x0, x1 = 0.0, 3.0
    ph.ground(a, x0 - 0.05, x1 + 0.05, 0.0)
    for xs in (x0, x1 - 0.1):
        box(a, xs, 0.0, xs + 0.1, 0.5, "muted!30")
        a.text((xs + 0.05, 0.52), "stop", pos="above")
    f1 = crash_car(a, R1, 0.0, s=S, zone=None)
    crash_car(a, R2, 0.0, s=S, zone=None)
    box(a, f1, 0.12 * S, f1 + 0.025, 0.23 * S, "accent", color="accent")
    box(a, R2 - 0.025, 0.12 * S, R2, 0.23 * S, "accent", color="accent")
    for r in (R1, R2):
        a.circle((r + 0.32 * S, 0.2 * S), 0.022, color="ink", width=style.CTRL, fill="ink")
    xs0, xs1 = 0.15, 2.8                      # the metre stick, in front of the cars
    box(a, xs0, 0.0, xs1, 0.045, "white")
    for i in range(26):
        x = xs0 + i * (xs1 - xs0) / 25
        a.path([(x, 0.045), (x, 0.045 - (0.03 if i % 5 == 0 else 0.015))], color="ink", width=style.CONSTR)
    a.text((2.42, 0.06), "metre stick", pos="above")
    open_arrow(a, (R1 + 0.15, 0.47), (f1 + 0.05, 0.47))
    a.label((R1 + 0.45, 0.51), "v_1", pos="above", gap=2)
    a.text((R2 + S / 2, 0.38), "at rest", pos="above")
    positive(a, (1.9, 0.72), 0.4)
    b.caption = "seen from above"
    box(b, -0.9, 0.72, 0.9, 1.25, None)
    for xs in (-0.86, 0.8):
        box(b, xs, 0.8, xs + 0.06, 1.18, "muted!30")
    box(b, -0.62, 0.94, -0.32, 1.08, "white")
    box(b, -0.06, 0.94, 0.22, 1.08, "white")
    b.text((-0.47, 1.27), "car 1", pos="above")
    b.text((0.08, 1.27), "car 2", pos="above")
    box(b, -0.72, 0.8, 0.72, 0.86, "white")
    for xe in (-0.83, 0.83):
        b.path([(0.0, YP + 0.05), (xe, 0.79)], color="muted", width=style.CONSTR, dash="dashed")
    box(b, -0.15, YP - 0.03, 0.15, YP + 0.03, "ink")
    b.text((0.0, YP - 0.08), "phone", pos="below")
    ph.dimension(b, (1.05, YP), (1.05, YT), None, ext=False)
    b.text((1.1, (YP + YT) / 2), "about 1 m", pos="right")
