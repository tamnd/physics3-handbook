"""M3, Chapter 3, fig:act-exr-shelf. The ball of exr:act-gauge-throw, thrown from the hand at z = 0 at t = 0 onto a
shelf 1.0 m higher at T = 1.0 s: the height against time for the true path z = v0 t - (g/2) t^2 with v0 = 1.0 m/s +
gT/2 (ink), which rises above the shelf and falls onto it, and the paths with a straight rise and with a low arc,
z = t + 2 t (1 - t) in metres and seconds (grey), between the same ends."""

import _m3_03 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T, H = 1.0, 1.0
V0 = H / T + 0.5 * k.G * T


def z_true(t):
    return V0 * t - 0.5 * k.G * t * t


assert abs(z_true(T) - H) < 1e-12
ALT = ("A graph of the height in metres, from 0 to 2, against the time from 0 to 1 second. A short thick line at "
       "1 metre near the right end marks the shelf. A solid arch starts at 0, rises to about 1.8 metres and comes "
       "down onto the shelf. A grey straight line and a grey low arc join the same two ends.")


@figure("m3-03-exr-shelf", size=(0.5 * FULL, 2.2), alt=ALT)
def shelf(c):
    f = ph.Frame(c, (0, 1.2), (0, 2.0), box=(0, 0, 3.0, 2.0))
    f.axes("t", "z", xunit="s", yunit="m", xticks=[0, 0.5, 1], yticks=[0, 1, 2])
    c.segment(f(0.9, H), f(1.15, H), color="ink", width=2 * style.VECTOR)
    c.text(f(1.15, H), "shelf", pos="below left", gap=4)
    f.curve(lambda t: H * t / T, 0, T, color="muted", width=style.CTRL)
    f.curve(lambda t: H * t / T + 2 * t * (T - t), 0, T, color="muted", width=style.CTRL)
    f.curve(z_true, 0, T, color="ink", width=style.VECTOR)
    for t, z in ((0, 0), (T, H)):
        f.point(t, z, color="ink", r=2.0)
