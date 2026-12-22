"""S14, Chapter 6, fig:fst-galileo-ramps (the still of the interactive fst-galileo-ramps). Galileo's two ramps
[galilei1914, p. 217]: a ball starts from rest on the left ramp at the height H and rolls up a second ramp to the same
height, whatever its slope. Three second ramps reach the height H at the run RUNS (the first has the slope of the
left ramp); the flat fourth ramp never reaches it, and the ball rolls on. No friction, a sketch (no scale).
"""


import numpy as np
from _s14_06a import open_arrow

from phb.figlib import figure, style
from phb.figlib import physics as ph

H = 1.0             # the height of the start
LEFT = 1.6          # the run of the left ramp
RUNS = (1.6, 2.6, 3.6)
END = 4.9           # the end of the flat ramp
R = 0.09            # the ball

ALT = ("A ramp on the left goes down to a low point, and from the same point four second ramps go up to the right: a "
       "steep one, a less steep one, a gentle one and a flat one. A ball starts at the top of the left ramp. A dashed "
       "line at the height of the start meets each sloped ramp, and a ball is drawn there, farther and farther away. "
       "On the flat ramp the ball has an arrow to the right, and it rolls on.")


def ball_on(c, p, q, s, fill="muted!50", dash="solid"):
    """A ball on the ramp from p to q, at the fraction s of the way, resting on its upper side."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.hypot(*(q - p))
    n = np.array([-u[1], u[0]])
    if n[1] < 0:
        n = -n
    m = p + s * (q - p) + R * n
    c.circle(tuple(m), R, color="ink", width=style.CTRL, fill=fill, dash=dash)
    return m


@figure("s14-06-galileo-ramps", size=(5.2, 1.9), alt=ALT)
def ramps(c):
    top = (-LEFT, H)
    ph.surface(c, top, (0.0, 0.0))
    ph.ground(c, 0.0, END, 0.0)
    c.path([(-LEFT - 0.2, H + R), (RUNS[-1] + 0.35, H + R)], color="muted", width=style.CONSTR, dash="dashed")
    m = ball_on(c, top, (0.0, 0.0), 0.03, fill="ink!70")
    c.text((m[0], m[1] + R), "start", pos="above")
    for k, run in enumerate(RUNS):
        q = (run * 1.18, H * 1.18)          # the ramp goes a little past the height
        c.path([(0.0, 0.0), q], color="ink", width=ph.PART)
        ball_on(c, (0.0, 0.0), q, 1 / 1.18)
    c.text((RUNS[-1] + 0.4, H + R), "same height", pos="right", color="muted")
    b = ball_on(c, (0.0, 0.0), (END, 0.0), 0.8)
    open_arrow(c, (b[0] + 0.15, b[1]), (b[0] + 0.6, b[1]), w=0.03, head=0.13)
    c.text((b[0] - 0.15, b[1] + R), "rolls on", pos="above left")
