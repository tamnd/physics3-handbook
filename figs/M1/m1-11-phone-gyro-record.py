"""M1, Chapter 11, fig:phone-gyro-record. The record of the gyroscope of the phone in lab:phone-pendulum-g, computed for
step (2) of the method: L = 0.6 m, an amplitude of 5 degrees, g = 9.80 m/s^2 and a radius of gyration of 4.5 cm (as in
fig:pendulum-lab), so T = 2 pi sqrt((L^2 + r_g^2)/(g L)) = 1.559 s. The phone is let go at t = 4 s. The rate of turn
omega goes through zero at each end of a swing. The dots mark the zeros of one kind, where omega goes from plus to
minus; from the first marked zero to the last there are 20 swings, 20 T = 31.18 s. It is simulated, not measured."""

import math

from _m1_11 import Frame

from phb.figlib import FULL, figure, style

GL, RG, L = 9.80, 0.045, 0.6
TH0 = math.radians(5)
T = 2 * math.pi * math.sqrt((L * L + RG * RG) / (GL * L))
W = TH0 * 2 * math.pi / T      # the largest rate of turn, rad/s
T0 = 4.0                       # the phone is let go, s
N = 20
assert f"{T:.3f}" == "1.559" and f"{N * T:.2f}" == "31.18" and f"{W:.2f}" == "0.35"
assert abs(math.degrees(math.atan(0.05 / L)) - 5) < 0.3     # 5 cm to one side is about 5 degrees at L = 0.6 m


def omega(t):
    return 0.0 if t < T0 else -W * math.sin(2 * math.pi * (t - T0) / T)


ZEROS = [T0 + k * T for k in range(1, N + 2)]               # where omega goes from plus to minus
assert all(omega(z - 0.05) > 0 > omega(z + 0.05) for z in ZEROS)

ALT = ("A simulated record, not a measurement. "
       "A graph of the rate of turn of the phone, in radians per second, against the time in seconds, from 0 to 40. "
       "After the release at 4 seconds it swings between plus and minus 0.35. Dots mark every second zero. A "
       "double arrow from the first marked zero to the last spans 20 periods, 31.18 seconds, so T is 1.559 seconds.")


@figure("m1-11-phone-gyro-record", size=(FULL, 2.1), alt=ALT)
def record(c):
    F = Frame(c, (0, 40), (-0.45, 0.7), (0, 0, 4.3, 1.9))
    F.axes(xlabel=r"t/\mathrm{s}", ylabel=r"\omega/(\mathrm{rad/s})", xticks=[0, 5, 10, 15, 20, 25, 30, 35, 40],
           yticks=[-0.4, -0.2, 0, 0.2, 0.4], yticklabels=["-0.4", "-0.2", "0", "0.2", "0.4"], over=0.2)
    c.path([F(0, 0), F(40, 0)], color="muted", width=style.CONSTR)
    c.path(F.fn(omega, 0, 40, n=2400), color="accent", width=style.VECTOR)
    for z in ZEROS:
        c.point(F(z, 0), color="ink", r=1.8)
    c.arrow(F(ZEROS[0], 0.45), F(ZEROS[-1], 0.45), color="ink", width=style.CTRL, both=True)
    c.helper(F(ZEROS[0], 0), F(ZEROS[0], 0.45))
    c.helper(F(ZEROS[-1], 0), F(ZEROS[-1], 0.45))
    c.label(F((ZEROS[0] + ZEROS[-1]) / 2, 0.45), rf"20\,T = {N * T:.2f}\ \mathrm{{s}}", pos="above", size="small",
            gap=2)
    c.text(F(0.6, 0.57), "release", pos="right", size="small", color="mutedtext")
    c.arrow(F(2.6, 0.5), F(T0 - 0.05, 0.04), color="muted", width=style.CTRL)
    c.text(F(39.5, 0.7), "simulated, not measured", pos="below left", size="small", color="mutedtext")
