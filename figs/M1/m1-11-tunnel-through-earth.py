"""M1, Chapter 11, fig:tunnel-through-earth. A ball dropped into a straight tunnel through the Earth, with no friction
and no air. (a) A tunnel that misses the centre: inside a uniform Earth the force along the tunnel is -(mg/R) x, so the
ball moves in simple harmonic motion; the dots are its positions at equal times, T/16 apart. (b) The position along a
tunnel through the centre against time: for a uniform Earth x = R cos(omega t) with T = 2 pi sqrt(R^3/GM) = 84.3 min;
for PREM (velocity Verlet with g(r) of _m1_11.prem_profile, 1 s steps) the ball crosses in 38.2 min, not 42.2."""

import bisect
import math

from _m1_11 import GM_E, R_MEAN, Frame, earth, prem_profile

from phb.figlib import FULL, figure, style

W = math.sqrt(GM_E / R_MEAN ** 3)
T_UNI = 2 * math.pi / W
assert abs(T_UNI / 60 - 84.3) < 0.05

RS, _, GS = prem_profile()


def g_prem(r):
    i = min(max(bisect.bisect_left(RS, r), 1), len(RS) - 1)
    r0, r1 = RS[i - 1], RS[i]
    return GS[i - 1] + (GS[i] - GS[i - 1]) * (r - r0) / (r1 - r0)


def prem_run(dt=1.0):
    x, v, t = RS[-1], 0.0, 0.0
    out = [(t, x)]
    a = -g_prem(abs(x)) * math.copysign(1, x)
    while t < 6000:    # until the ball stops at the far end
        v += 0.5 * dt * a
        x += dt * v
        a = -g_prem(abs(x)) * math.copysign(1, x)
        v += 0.5 * dt * a
        t += dt
        out.append((t, x))
        if v >= 0 or x <= -RS[-1]:
            break
    return out


RUN = prem_run()
T_PREM = RUN[-1][0]
assert abs(T_PREM / 60 - 38.2) < 0.1, T_PREM / 60

ALT = ("(a) A cross-section of the Earth with a straight tunnel that does not pass through the centre. Dots along the "
       "tunnel show the ball at equal times: close together near the ends, where it is slow, and far apart in the "
       "middle, where it is fast. (b) A graph of the position along a tunnel through the centre against time, in "
       "minutes. For a uniform Earth the curve is a cosine that reaches the far side after 42.2 minutes. For the PREM "
       "model of the Earth the ball arrives earlier, after 38.2 minutes.")


@figure("m1-11-tunnel-through-earth", size=(FULL, 2.4), panels=2, ratios=(0.8, 1.2), share=False, alt=ALT)
def tunnel(a, b):
    earth(a, (0, 0), 1.0)
    d = 0.45
    h = math.sqrt(1 - d * d)
    a.segment((-h, d), (h, d), color="ink", width=2.6)
    a.helper((0, 0), (0, d))
    a.point((0, 0), color="ink")
    for k in range(9):
        x = h * math.cos(math.pi * k / 8)
        a.point((x, d), color="accent", r=2.0)
    a.label((0, d / 2), "d", pos="right", size="small")
    F = Frame(b, (0, 45), (-1.1, 1.1), (0, 0, 3.0, 2.0))
    F.axes(xlabel=r"t / \mathrm{min}", ylabel=r"x/R", xticks=[0, 10, 20, 30, 40], yticks=[-1, 0, 1], grid=True,
           over=0.25)
    b.path(F.fn(lambda t: math.cos(W * t * 60), 0, T_UNI / 120), color="muted", width=style.VECTOR, dash="dashed")
    b.curve([F(t / 60, x / RS[-1]) for t, x in RUN[::20]] + [F(T_PREM / 60, -1)], color="accent")
    b.text(F(30, 0.5), "uniform: 42.2 min", pos="right", size="small", color="mutedtext")
    b.text(F(24, -0.72), "PREM: 38.2 min", pos="left", size="small", color="accent")
