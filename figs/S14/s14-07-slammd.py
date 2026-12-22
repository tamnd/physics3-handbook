"""S14, Chapter 7, fig:snd-slammd. A sketch of SLAMMD (nlsp2026), not to scale, no numbers. (a) A rack with a drawer
that holds the springs; the guide arm comes out of the drawer and carries a frame with a belly pad, a head rest and a
leg support. The astronaut holds on to the frame. The pull of the arm on the astronaut points toward the drawer
(accent), and so does the acceleration (thin arrow). (b) The position of the arm against the time, as the optical
sensor records it: dots on a parabola x = a t^2 / 2, with the fitted curve.
"""

import numpy as np

from _s14_03a import acc_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. (a) A sketch: a tall rack on the left with a drawer that holds a spring. A guide arm comes out of "
       "the drawer to a frame with a belly pad, a head rest and a leg support. An astronaut holds on to the frame, "
       "the legs around the support. A solid arrow from the astronaut toward the drawer is marked pull of the arm, "
       "and a thin arrow above in the same direction is marked a. (b) A graph of the position x of the arm against "
       "the time t, with no numbers: dots on a curve that bends upward.")


@figure("s14-07-slammd", size=(5.2, 2.3), panels=2, ratios=(1.25, 1.0), alt=ALT)
def slammd(a, b):
    # the rack, the drawer and a spring in it
    a.rounded_rect(0.0, 0.0, 0.6, 2.1, 0.03, color="ink", width=style.VECTOR, fill="muted!25")
    a.rounded_rect(0.05, 0.5, 0.6, 0.85, 0.02, color="ink", width=style.CTRL, fill="white")
    zz = [(0.1 + 0.04 * k, 0.675 + (0.05 if k % 2 else -0.05) * (0 < k < 10)) for k in range(11)]
    a.path(zz, color="ink", width=style.CTRL)
    a.text((0.3, 2.1), "rack", pos="above", gap=3)
    a.text((0.7, 0.98), "drawer", pos="right", gap=1)
    a.path([(0.72, 0.93), (0.58, 0.83)], color="ink", width=style.CTRL)
    # the guide arm and its frame
    a.path([(0.5, 0.675), (1.4, 0.675)], color="ink", width=2.2)
    a.path([(1.4, 0.35), (1.4, 1.75)], color="ink", width=2.2)
    a.rounded_rect(1.42, 0.95, 1.52, 1.35, 0.03, color="ink", width=style.CTRL, fill="muted!60")
    a.rounded_rect(1.42, 1.55, 1.52, 1.75, 0.03, color="ink", width=style.CTRL, fill="muted!60")
    a.path([(1.4, 0.45), (1.62, 0.45)], color="ink", width=2.2)
    a.circle((1.62, 0.45), 0.04, color="ink", width=style.CTRL, fill="muted!60")
    a.text((0.66, 0.15), "guide arm", pos="right", gap=1)
    a.path([(0.9, 0.23), (0.9, 0.64)], color="ink", width=style.CTRL)
    # the astronaut, facing the pad
    a.circle((1.68, 1.62), 0.12, color="ink", width=style.VECTOR, fill="white")
    a.path([(1.66, 1.48), (1.7, 0.95)], color="ink", width=style.CURVE)
    a.path([(1.7, 0.95), (1.85, 0.62), (1.55, 0.5)], color="ink", width=style.CURVE)
    a.path([(1.7, 0.95), (1.9, 0.7), (1.6, 0.38)], color="ink", width=style.CURVE)
    a.path([(1.67, 1.38), (1.5, 1.22), (1.44, 1.45)], color="ink", width=style.CURVE)
    # the pull of the arm and the acceleration
    ph.force(a, (1.95, 1.15), (-0.75, 0.0))
    a.text((2.0, 1.15), "pull of the arm", pos="right", gap=3)
    acc_arrow(a, (2.0, 1.95), (1.4, 1.95), label=r"\mathbf{a}", pos="left")

    # (b) the position of the arm against the time
    f = ph.Frame(b, (0, 1), (0, 1))
    b.path([f(0, 0), f(1.08, 0)], color="ink", width=style.AXIS, arrow="->")
    b.path([f(0, 0), f(0, 1.08)], color="ink", width=style.AXIS, arrow="->")
    b.label(f(1.08, 0), "t", pos="right", gap=2)
    b.label(f(0, 1.08), "x", pos="right", gap=3)
    b.label(f(0, 0), "0", pos="below left", size="footnotesize", gap=2)
    f.curve(lambda t: 0.9 * t * t, 0, 1.0, color="accent")
    ts = np.linspace(0.1, 1.0, 10)
    f.errorbars(ts, 0.9 * ts * ts + 0.012 * np.array([1, -1, 0, 1, -1, 1, 0, -1, 1, 0]), r=1.6)
