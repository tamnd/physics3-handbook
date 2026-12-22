"""B1, Chapter 2, fig:jmp-exr-hang, for exr:jmp-hang-time. The height of the centre of mass above its take-off
height against the time, for a jump that rises 0.90 m and lands in the posture of take-off, with no air. The band
marks the top 0.30 m of the rise. The asserts check the flight time, the take-off speed and the time in the band
that the solution prints."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

G, H, TOP = 9.81, 0.90, 0.30
V0 = math.sqrt(2 * G * H)
TF = 2 * V0 / G
T_TOP = 2 * math.sqrt(2 * TOP / G)          # the time above H - TOP
T_IN = (TF - T_TOP) / 2                     # the time at which the band starts


def y(t):
    return V0 * t - G * t * t / 2


assert abs(TF - 0.857) < 5e-4 and abs(V0 - 4.20) < 5e-3
assert abs(T_TOP - 0.495) < 5e-4 and abs(T_TOP / TF - 0.577) < 5e-4
assert abs(y(T_IN) - (H - TOP)) < 1e-9

ALT = ("A graph of the height y in metres, from 0 to 1, against the time t in seconds, from 0 to 0.9. A curve rises "
       "from 0 at time 0 to a top of 0.9 metres at about 0.43 seconds and falls back to 0 at about 0.86 seconds. A "
       "shaded band covers the heights from 0.6 to 0.9 metres. The curve stays inside the band from about 0.18 to "
       "about 0.68 seconds, and two arrows that point out from the middle mark this time, t top.")


@figure("b1-02-exr-hang", size=(3.4, 2.0), aspect="auto", alt=ALT)
def hang(c):
    ph.plot_frame(c, 0, 0.9, 0, 1.0, x="t", xunit="s", y="y", yunit="m", xticks=[0, 0.2, 0.4, 0.6, 0.8],
                  yticks=[0, 0.3, 0.6, 0.9])
    c.region([(0, H - TOP), (0.9, H - TOP), (0.9, H), (0, H)], color="accent")
    n = 200
    c.curve([(TF * k / n, y(TF * k / n)) for k in range(n + 1)], color="accent")
    c.segment((T_IN, 0), (T_IN, H - TOP), color="muted", dash="dashed")
    c.segment((T_IN + T_TOP, 0), (T_IN + T_TOP, H - TOP), color="muted", dash="dashed")
    c.arrow((TF / 2, 0.45), (T_IN, 0.45), color="ink")
    c.arrow((TF / 2, 0.45), (T_IN + T_TOP, 0.45), color="ink")
    c.label((TF / 2, 0.45), r"t_\mathrm{top}", pos="below")
