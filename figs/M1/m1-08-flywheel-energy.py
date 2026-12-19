"""M1, Chapter 8, fig:flywheel-energy. The kinetic energy K = I omega^2 / 2 of three wheels of 100 kg and radius 0.50 m
against omega: a thin ring (I = M R^2 = 25 kg m^2), a uniform disc (I = M R^2 / 2 = 12.5 kg m^2, the flywheel of
ex:flywheel) and a disc of 40 kg with a hub of 60 kg, a solid cylinder of radius 0.15 m (I = 5.675 kg m^2). At 3000 rpm
(314 rad/s) the disc stores 0.62 MJ and the ring 1.23 MJ."""

import math

from _m1_08 import Frame

from phb.figlib import WIDE, figure, style

M, R = 100.0, 0.50
I_RING = M * R ** 2
I_DISC = 0.5 * M * R ** 2
I_HUB = 0.5 * 40.0 * R ** 2 + 0.5 * 60.0 * 0.15 ** 2
W = 3000 * 2 * math.pi / 60
K_DISC = 0.5 * I_DISC * W ** 2
assert abs(I_HUB - 5.675) < 1e-9 and abs(W - 314.16) < 0.01
assert abs(K_DISC - 6.17e5) < 1e3 and abs(0.5 * I_RING * W ** 2 / 1e6 - 1.234) < 1e-3

ALT = ("A graph of kinetic energy in megajoules against the rate of turn omega in radians per second, from 0 to 380. "
       "Three curves of three wheels of 100 kg and radius 0.50 m rise as parabolas from zero. The ring is the "
       "steepest and reaches 1.23 MJ at 314 rad per second, which is 3000 rpm. The uniform disc reaches 0.62 MJ "
       "there, a dot marks it. The disc with a heavy hub is the lowest, at 0.28 MJ.")


@figure("m1-08-flywheel-energy", size=(WIDE, 2.3), alt=ALT)
def flywheel(c):
    f = Frame(c, (0, 380), (0, 1.6), (0, 0, 6.0, 3.0))
    f.axes(xlabel=r"\omega\ (\mathrm{rad/s})", ylabel=r"K\ (\mathrm{MJ})", xticks=(100, 200, 300),
           yticks=(0.5, 1.0, 1.5))
    for i, (inertia, name) in enumerate(((I_RING, "ring"), (I_DISC, "disc"), (I_HUB, "heavy hub"))):
        k = lambda w, inertia=inertia: 0.5 * inertia * w * w / 1e6
        wmax = min(380.0, math.sqrt(2 * 1.6e6 / inertia))
        c.curve(f.fn(k, 0, wmax), color=f"series{i + 1}", dash=("solid", "dashed", "dotted")[i])
        c.text(f(wmax, k(wmax)), name, pos="right" if wmax >= 379 else "above", color=f"series{i + 1}")
    c.helper(f(W, 0), f(W, 0.5 * I_RING * W ** 2 / 1e6))
    c.label(f(W, 0), r"3000\ \mathrm{rpm}", pos="above left", size="footnotesize")
    c.point(f(W, K_DISC / 1e6), color="series2")
    c.label(f(W, K_DISC / 1e6), r"0.62\ \mathrm{MJ}", pos="left", size="footnotesize")
