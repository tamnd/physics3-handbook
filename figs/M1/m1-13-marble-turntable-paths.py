"""M1, Chapter 13, fig:marble-turntable-paths. Run 4 of the sample record of lab:rotating-marble (_m1_13.lab_record,
the same random numbers): the turntable turns anticlockwise at 1.92 rad/s and the marble rolls at 0.28 m/s.
(a) The frame of the room: a straight line, one dot each 1/30 s. (b) The frame of the turntable: the same dots, with
the noise of the tracking, on a curve that bends to the right. The grey disc is the window within 4 cm of the axis,
and the dashed curve is the parabola fitted in it."""

import math
import random

from phb.figlib import WIDE, figure, style, tint

from _m1_13 import LAB_RUNS, LAB_W_NOISE, LAB_WIN, lab_curvature, lab_record, lab_track, lstsq, rot

ALT = ("A simulated run, not a measurement. "
       "Two views of the paths of the marble, from above, on the same scale. Left, the frame of the room: equally "
       "spaced dots on a straight line from left to right, passing just below the cross of the axis. Right, the "
       "frame of the turntable: the same dots lie on a curve that bends to the right, clockwise, all along. A grey "
       "disc of 4 centimetres around the axis marks the part used for the fit, and a dashed parabola follows the "
       "dots in it.")

STEP = 4          # every fourth frame of 120 a second: one dot each 1/30 s


def run4():
    """The noisy track of run 4, with the random numbers of lab_record (seed 4, runs 1 to 3 first)."""
    rng = random.Random(4)
    for w, v, b in LAB_RUNS[:3]:
        lab_track(w, v, b, rng=rng)
        rng.gauss(0, LAB_W_NOISE)
    w, v, b = LAB_RUNS[3]
    return lab_track(w, v, b, rng=rng)


TRACK = run4()
_k, _sk, _n = lab_curvature(TRACK)
_rec = lab_record()[3]
assert abs(_k - _rec[2]) < 1e-9 and abs(_k - 14.4) < 0.05 and round(_rec[0], 2) == 1.92 and round(_rec[1], 2) == 0.28


def fitted_parabola():
    """The parabola of the analysis, fitted in the turned window and turned back into the frame of the turntable."""
    pts = [(p[3], p[4]) for p in TRACK if math.hypot(p[3], p[4]) < LAB_WIN]
    (ax, ay), (bx, by) = pts[0], pts[-1]
    a = math.atan2(by - ay, bx - ax)
    q = [rot(p, -a) for p in pts]
    c, _ = lstsq([[1.0, x, x * x] for x, _ in q], [y for _, y in q])
    assert abs(-2 * c[2] - _k) < 1e-9
    x0, x1 = q[0][0], q[-1][0]
    xs = [x0 + (x1 - x0) * i / 60 for i in range(61)]
    return [rot((x, c[0] + c[1] * x + c[2] * x * x), a) for x in xs]


S = 100.0        # cm in the drawing


def table(c):
    c.circle((0, 0), 15.0, color="muted", width=style.CTRL, fill=tint("muted", 0.92))
    c.label((0, 0), "\\times", pos="center", size="footnotesize")


@figure("m1-13-marble-turntable-paths", size=(WIDE, 2.3), panels=2, share=True, alt=ALT)
def paths(a, b):
    table(a)
    a.arc((0, 0), 16.5, 95, 145, color="ink", width=style.CTRL, arrow="->")
    a.label(rot((16.5, 0), math.radians(120)), "\\boldsymbol{\\Omega}", pos="above left")
    dots = TRACK[::STEP]
    a.segment((S * dots[0][1], S * dots[0][2]), (S * dots[-1][1], S * dots[-1][2]), color="accent",
              width=style.CTRL, dash="dashed")
    for p in dots:
        a.point((S * p[1], S * p[2]), color="accent", r=1.5)
    a.segment((5, -17), (15, -17), color="ink", width=style.VECTOR)
    a.tick((5, -17), (1, 0))
    a.tick((15, -17), (1, 0))
    a.label((10, -17), "10\\ \\mathrm{cm}", pos="below", gap=2)
    a.caption = "frame of the room"
    table(b)
    b.circle((0, 0), S * LAB_WIN, color=None, fill=tint("muted", 0.7))
    b.label((0, 0), "\\times", pos="center", size="footnotesize")
    for p in dots:
        b.point((S * p[3], S * p[4]), color="accent", r=1.5)
    b.curve([(S * x, S * y) for x, y in fitted_parabola()], color="ink", width=style.VECTOR, dash="dashed",
            layer=3)                                                 # over the dots (layer MARK)
    b.caption = "frame of the turntable"
