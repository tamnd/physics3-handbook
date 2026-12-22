"""S14, Chapter 6, fig:inr-exr-train-toy. The toy car of exr:inr-train-toy (TRAIN_* of _s14_06c, made up). (a) A
carriage seen from the side, with a toy car on its floor and the axis x' fixed to the carriage, from the first place of
the toy toward the front of the train. (b) The place x' of the toy against the time, every 0.5 s from 0 to 3.0 s:
zero until 1.0 s, then -0.5 a (t - 1 s)^2 with a = 0.40 m/s^2, down to -0.80 m at 3.0 s. Dots only, no line.
"""

from _s14_06c import TRAIN_T, TRAIN_X

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. (a) A train carriage seen from the side, with windows, on a track. A toy car stands on its "
       "floor. An axis marked x prime starts at the toy and points toward the front of the train, marked front. "
       "(b) A graph of x prime in m, from minus 0.8 to 0, against the time t in s, from 0 to 3. The first three dots, "
       "up to 1.0 s, lie at zero. Then the dots fall faster and faster, to minus 0.80 m at 3.0 s.")


@figure("s14-06-exr-train-toy", size=(4.6, 2.1), panels=2, ratios=(1.0, 1.1), alt=ALT)
def train_toy(a, b):
    L, H, y0 = 2.6, 1.0, 0.18
    a.path([(-0.2, 0.0), (L + 0.2, 0.0)], color="ink", width=style.VECTOR)
    for x in (0.4, 0.7, L - 0.7, L - 0.4):
        a.circle((x, 0.09), 0.09, color="ink", width=style.CTRL, fill="ink!70")
    a.rounded_rect(0.0, y0, L, y0 + H, 0.08, color="ink", width=style.VECTOR, fill="muted!20")
    fl = y0 + 0.12
    a.path([(0.08, fl), (L - 0.08, fl)], color="ink", width=style.CTRL)
    for k in range(4):
        xa = 0.2 + k * 0.6
        a.rounded_rect(xa, y0 + 0.55, xa + 0.42, y0 + 0.85, 0.03, color="ink", width=style.CTRL, fill="white")
    ph.cart(a, (1.6, fl), w=0.3, h=0.1, color="muted")
    a.path([(1.6, fl + 0.32), (2.4, fl + 0.32)], color="ink", width=style.AXIS, arrow="->")
    a.path([(1.6, fl + 0.27), (1.6, fl + 0.37)], color="ink", width=style.AXIS)
    a.label((2.4, fl + 0.32), "x'", pos="right", gap=2)
    a.label((1.6, fl + 0.32), "0", pos="above left", gap=2)
    a.text((L, y0 + H), "front", pos="above", gap=3)

    f = ph.Frame(b, (0, 3.0), (-0.9, 0.1), box=(0.0, 0.0, 2.4, 1.7))
    f.axes("t", "x'", "s", "m", xticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0],
           yticks=[-0.8, -0.6, -0.4, -0.2, 0.0], over=(0.12, 0.1))
    for t, x in zip(TRAIN_T, TRAIN_X, strict=True):
        f.point(t, x, color="accent", r=2.0)
