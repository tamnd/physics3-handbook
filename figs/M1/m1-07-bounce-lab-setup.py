"""M1, Chapter 7, fig:bounce-lab-setup. The set-up of lab:bounce-restitution: a ball held with its bottom at h0 = 1.00 m
above a hard floor, and a phone on the floor about 50 cm from the drop point. At the right, the height of the ball
against time from bounce_path (_m1_07.py) for h0 = 1.00 m and e = 0.77, near e_1 of the tennis ball of the sample
record. Each landing makes a click; the time between two clicks is tau_n. The left part is drawn to scale in metres
(2 units of the drawing for 1 m), the right part has the same scale of height."""

from _m1_07 import bounce_path, bounce_times, click, ground

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

H0, E = 1.00, 0.77
S = 2.0                                          # units of the drawing for 1 m
RB = 0.1                                         # the radius of the ball in the drawing
ARCS = bounce_path(H0, E, nmax=16)
T = bounce_times(H0, E, 16)
assert abs(T[0] - 0.4515) < 1e-3                 # the first fall takes sqrt(2 h0 / g)
N = 2                                            # the interval that is marked: tau_2, between clicks 2 and 3

ALT = ("At the left, a ball is held at the height h0 above a hard floor, and a dashed line shows its fall. A phone lies "
       "on the floor beside the drop point, and short arcs show the sound of the bounce that reaches it. At the "
       "right, a graph of the height of the ball against the time t in seconds: the ball falls from 1 metre and "
       "bounces lower and lower. A click marks each landing, and the time between two clicks is marked tau n.")


@figure("m1-07-bounce-lab-setup", size=(FULL, 2.2), alt=ALT)
def setup(c):
    # the set-up, to scale
    ground(c, -1.0, 1.7)
    ph.ball(c, (0, S * H0 + RB), RB, color="ink", fill="accent", k=0.55)
    c.segment((0, S * H0), (0, 0.02), color="muted", width=style.CTRL, dash="dashed", arrow="->")
    ph.dimension(c, (-0.45, 0), (-0.45, S * H0), "h_0")
    xp = S * 0.50                                # the phone, 50 cm from the drop point
    c.rounded_rect(xp - 0.3, 0.0, xp + 0.3, 0.07, 0.03, color="ink", width=style.VECTOR, fill=tint("muted", 0.5))
    for r in (0.25, 0.4, 0.55):
        c.arc((0, 0), r, 18, 52, color="muted", width=style.CTRL)
    c.text((xp + 0.12, 0.07), "phone", pos="above", size="footnotesize", gap=3)
    # the height of the ball against time, with the clicks at the landings
    f = ph.Frame(c, (0, 3.2), (0, 1.15), box=(2.6, 0, 9.2, S * 1.15))
    f.axes("t", "h", "s", "m", xticks=(0, 1, 2, 3), yticks=(0, 0.5, 1.0), over=0.3)
    for arc in ARCS:
        pts = [(t, y) for t, y in arc if t <= 3.2]
        if len(pts) > 1:
            c.curve(f.pts(*zip(*pts)), color="ink", width=style.VECTOR)
    for k, t in enumerate(T):
        if t < 3.1:
            click(c, f(t, 0)[0] - 0.02, f(0, 0)[1], 0.3 * E ** k, width=0.1, color="accent")
    a, b = T[N], T[N + 1]
    top = E ** (2 * (N + 1)) * H0                # the top of the flight between clicks N and N + 1
    ph.dimension(c, f(a, top + 0.12), f(b, top + 0.12), r"\tau_n")
    for t in (a, b):
        c.segment(f(t, 0.08), f(t, top + 0.16), color="muted", width=style.CONSTR)
