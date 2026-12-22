"""B1, Chapter 1, fig:kck-exr-net, for exr:kck-net-clear. A level tennis shot with no air and no spin, seen from the
side: the ball is a point hit level at 40 m/s from 1.0 m above the baseline. The net is 0.914 m high at the centre,
11.89 m from the baseline, and the court is 23.77 m long (ITF Rule 1). The path is drawn up to the net, which it
meets. The asserts check its height at the net."""

from phb.figlib import figure
from phb.figlib import physics as ph

G, V0, Z0, NET_X, NET_H, COURT = 9.80665, 40.0, 1.0, 11.89, 0.914, 23.77


def z(x):
    return Z0 - G * x * x / (2 * V0 * V0)


assert abs(z(NET_X) - 0.567) < 1e-3 and z(NET_X) < NET_H

ALT = ("A side view of a tennis court, with the distance x in metres from 0 to 25 and the height z in metres from 0 "
       "to 1.2. The net stands at 11.89 metres, 0.914 metres high, and a short post marks the far baseline at 23.77 "
       "metres. A curve starts level at 1 metre above the baseline at 0, falls slowly, and meets the net about 0.57 "
       "metres up.")


@figure("b1-01-exr-net", size=(4.4, 1.9), aspect="auto", alt=ALT)
def net(c):
    ph.plot_frame(c, 0, 25, 0, 1.2, x="x", xunit="m", y="z", yunit="m", xticks=[0, 5, 10, 15, 20],
                  yticks=[0, 0.5, 1])
    c.segment((NET_X, 0), (NET_X, NET_H), color="ink", width=1.4)
    c.text((NET_X, NET_H), "net", pos="above")
    c.segment((COURT, 0), (COURT, 0.2), color="ink", width=1.4)
    c.text((COURT, 0.2), "baseline", pos="above")
    c.curve([(x, z(x)) for x in [NET_X * k / 100 for k in range(101)]], color="accent")
    c.point((0, Z0), color="accent", r=2.2)
