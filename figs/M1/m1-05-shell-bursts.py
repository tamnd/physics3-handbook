"""M1, Chapter 5, fig:shell-bursts. A shell bursts at the top of its path into two equal halves; the centre of
mass goes on along the parabola. Moving figure: shell-bursts."""

from phb.figlib import FULL, figure, tint

from _m1_05 import G, SHELL_R, ball, cm_mark, shell_parts

ALT = ("The parabola of a shell fired at 40 m/s at 60 degrees. At the top, 61 m high and 71 m along, it bursts "
       "into two equal halves. One half falls straight down from rest. The other flies on with twice the speed "
       "and lands at 212 m. Their centre of mass, at the midpoint between them, follows the dashed rest of the "
       "parabola and lands at 141 m.")


@figure("m1-05-shell-bursts", size=(FULL, 2.4), alt=ALT)
def shell(c):
    vx, vy, tt, R = shell_parts()
    H = vy * vy / (2 * G)
    s = 1 / 25  # units of the drawing for 1 m
    c.segment((-0.2, 0), (s * 1.6 * R, 0), color="ink", width=0.5)
    up = [(vx * t, vy * t - G * t * t / 2) for t in [tt * i / 60 for i in range(61)]]
    c.curve([(s * x, s * y) for x, y in up], color="ink", width=0.8)
    cmp = [(vx * t, vy * t - G * t * t / 2) for t in [tt + tt * i / 60 for i in range(61)]]
    c.path([(s * x, s * y) for x, y in cmp], color="muted", dash="dashed")
    frag = [(R / 2 + 2 * vx * u, H - G * u * u / 2) for u in [tt * i / 60 for i in range(61)]]
    c.curve([(s * x, s * y) for x, y in frag], color="accent")
    c.path([(s * R / 2, s * H), (s * R / 2, 0)], color="accent", dash="dashed", width=0.8)
    for u in (0.4 * tt, 0.75 * tt):
        p1 = (R / 2, H - G * u * u / 2)
        p2 = (R / 2 + 2 * vx * u, H - G * u * u / 2)
        ball(c, (s * p1[0], s * p1[1]), 0.08)
        ball(c, (s * p2[0], s * p2[1]), 0.08)
        c.segment((s * p1[0], s * p1[1]), (s * p2[0], s * p2[1]), color="light", width=0.4)
        cm_mark(c, (s * (p1[0] + p2[0]) / 2, s * p1[1]), r=0.08)
    c.point((s * R / 2, s * H), color="ink", r=2.0)
    c.text((s * R / 2, s * H), "burst", pos="above", size="footnotesize")
    for x, lab in ((R / 2, "R/2"), (R, "R"), (1.5 * R, "3R/2")):
        c.tick((s * x, 0))
        c.label((s * x, 0), lab, pos="below")
    assert abs(R - SHELL_R) < 1e-9 and abs(H - 61.16) < 0.01
