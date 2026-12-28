"""S15, Chapter 9, fig:trq-crank. The pedal crank of a bicycle (0.17 m) seen from the right side, the axis end on.
The foot pushes straight down on the pedal. (a) The crank points forward and 30 degrees up: the dashed line of the
push passes beside the axis, and the lever arm r_perp is the level distance from the axis to it (r cos 30, a little
less than r); the turn is clockwise. (b) The crank points straight down: the line of the push passes through the
axis, so the lever arm and the torque are zero. The push arrows start at the pedal and are not to scale.
"""

from _s15_09a import CR_R, CR_UP, axis_mark, turn_arrow, unit

from phb.figlib import figure, style

L = 0.15                       # the length of the push arrow in the drawing
W = 0.016                      # the width of the crank

ALT = ("Two panels, each with the chain wheel of a bicycle, a circle, round an axis marked by a small circle with a "
       "dot. A crank, marked r, runs from the axis to a pedal. An arrow marked F points straight down from the "
       "pedal, and a dashed vertical line runs along it. (a) The crank points to the right and a little up. A "
       "level line from the axis meets the dashed line at a right angle and is marked r perpendicular. A curved "
       "arrow turns clockwise round the axis. (b) The crank points straight down, and the dashed line passes "
       "through the axis. It is marked tau equals 0.")


def crank(c, angle):
    """The chain wheel, the crank at `angle` degrees and the pedal. Gives back the pedal."""
    u = unit(angle)
    n = W / 2 * unit(angle + 90)
    p = CR_R * u
    c.circle((0.0, 0.0), 0.085, color="muted", width=style.VECTOR)
    c.polygon([tuple(n), tuple(p + n), tuple(p - n), tuple(-n)], fill="light", color="ink", width=style.VECTOR)
    c.polygon([(p[0] - 0.035, p[1] - 0.008), (p[0] + 0.035, p[1] - 0.008), (p[0] + 0.035, p[1] + 0.008),
               (p[0] - 0.035, p[1] + 0.008)], fill="white", color="ink", width=style.VECTOR)
    axis_mark(c, (0.0, 0.0), 0.012)
    c.label(tuple(0.5 * p + 2.2 * n), "r", pos=angle + 90, gap=2)
    return p


@figure("s15-09-crank", size=(4.0, 2.0), panels=2, ratios=(1.25, 0.85), alt=ALT)
def crank_fig(a, b):
    a.caption = "beside the axis"
    b.caption = "through the axis"
    p = crank(a, CR_UP)
    a.helper((p[0], p[1] + 0.07), (p[0], -0.1))
    a.arrow((p[0], p[1] - 0.008), (p[0], p[1] - 0.008 - L), color="accent", width=style.CURVE, label="F",
            pos="right")
    a.path([(0.012, 0.0), (p[0], 0.0)], color="ink", width=style.VECTOR)
    a.right_angle((p[0], 0.0), (0.0, 0.0), (p[0], p[1]))
    a.label((p[0] / 2, 0.0), r"r_\perp", pos="below", gap=3)
    turn_arrow(a, (0.0, 0.0), 0.115, 120, 200, ccw=False)
    q = crank(b, -90.0)
    b.helper((0.0, 0.11), (0.0, q[1] - 0.008 - L - 0.04))
    b.arrow((q[0], q[1] - 0.008), (q[0], q[1] - 0.008 - L), color="accent", width=style.CURVE, label="F",
            pos="right")
    b.label((0.0, 0.11), r"\tau = 0", pos="above", gap=2)
