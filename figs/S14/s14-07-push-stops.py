"""S14, Chapter 7, fig:snd-push-stops. The cart of 2.0 kg pushed with 3.0 N for 2.0 s against a friction of 1.0 N
(STOP_* of _s14_07b, made-up values). Three graphs side by side against the time, 0 to 7 s: (a) the net force, +2.0 N
to 2.0 s, -1.0 N to 6.0 s, then 0 (the cart is at rest); (b) the acceleration, +1.0 m/s^2, -0.50 m/s^2, 0; (c) the
velocity (accent), up to 2.0 m/s at 2.0 s, down to 0 at 6.0 s, then 0.
"""

from _s14_07b import STOP_A1, STOP_A2, STOP_END, STOP_M, STOP_T, STOP_V

from phb.figlib import figure
from phb.figlib import physics as ph

W, H, GAP = 1.15, 1.05, 0.68

ALT = ("Three graphs side by side, each against the time t from 0 to 7 s. (a) The net force in newtons is +2 from 0 "
       "to 2 s, then -1 from 2 s to 6 s, then 0. (b) The acceleration in metres per second squared has the same "
       "shape, +1, then -0.5, then 0. (c) The velocity in metres per second rises in a straight line from 0 to 2 at "
       "2 s, falls in a straight line to 0 at 6 s, and stays at 0.")


def steps(t1, t2, v1, v2):
    return ([0, t1, t1, t2, t2, 7], [v1, v1, v2, v2, 0, 0])


@figure("s14-07-push-stops", size=(5.3, 1.65), alt=ALT)
def push_stops(c):
    f_net = (STOP_A1 * STOP_M, STOP_A2 * STOP_M)
    specs = [("(a)", r"F_\text{net}", "N", (-1.5, 2.5), [-1, 0, 1, 2], steps(STOP_T, STOP_END, *f_net), "ink"),
             ("(b)", "a", "m/s^2", (-0.75, 1.25), [-0.5, 0, 0.5, 1], steps(STOP_T, STOP_END, STOP_A1, STOP_A2), "ink"),
             ("(c)", "v", "m/s", (0, 2.5), [0, 1, 2], ([0, STOP_T, STOP_END, 7], [0, STOP_V, 0, 0]), "accent")]
    for k, (letter, name, unit, yr, yt, data, col) in enumerate(specs):
        x0 = k * (W + GAP)
        f = ph.Frame(c, (0, 7), yr, box=(x0, 0.0, x0 + W, H))
        f.axes("t", name, "s", unit, xticks=[0, 2, 4, 6], yticks=yt, over=(0.08, 0.06))
        f.curve(data, color=col)
        c.text((x0 - 0.35, H + 0.25), letter)
