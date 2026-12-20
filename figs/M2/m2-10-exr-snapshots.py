"""M2, Chapter 10, fig:dsp-exr-snapshots, for exr:dsp-snapshots. Two snapshots, 0.10 s apart, of the sum of two
waves y = 2 cos(dk (x - 40 cm - v_g t)/2) cos(kbar (x - v_p t)) with the carrier wavelength 8 cm, the distance
2 pi/dk = 40 cm between nodes of the envelope, v_p = 20 cm/s and v_g = 30 cm/s (v_g/v_p = 3/2, as for capillary
ripples). A dot marks one crest (at 40 cm, then 42 cm); open circles mark the nodes (at 20 and 60 cm, then 23 and
63 cm). Small ticks every 1 cm."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LAM, NODE, VP, VG, DT = 8.0, 40.0, 20.0, 30.0, 0.10
KB, DK = 2 * math.pi / LAM, 2 * math.pi / NODE


def y(x, t):
    return 2 * np.cos(DK * (x - 40 - VG * t) / 2) * np.cos(KB * (x - VP * t))


# the marked points: a crest (maximum, +2 at t = 0) and the nodes of the envelope
assert abs(y(40.0, 0) - 2) < 1e-12 and abs(y(40 + VP * DT, DT) - 2 * math.cos(math.pi / 40)) < 1e-12
assert all(abs(math.cos(DK * (xn - 40 - VG * t) / 2)) < 1e-12 for xn, t in ((20, 0), (60, 0), (23, DT), (63, DT)))
# y is the sum of two cosine waves of wave numbers kbar +- dk/2
XT = np.linspace(0, 70, 701)
assert np.allclose(y(XT, DT), np.cos((KB + DK / 2) * XT - (KB * VP + DK * VG / 2) * DT - DK * 20)
                   + np.cos((KB - DK / 2) * XT - (KB * VP - DK * VG / 2) * DT + DK * 20))

ALT = ("Two snapshots of a wave on a scale in centimetres, the top one at time zero and the bottom one 0.10 "
       "seconds later. The wave comes in groups. A dot marks one crest: it is at 40 centimetres at first and at 42 "
       "centimetres later. Open circles mark the points where the groups have zero height: they are at 20 and 60 "
       "centimetres at first and at 23 and 63 centimetres later.")


@figure("m2-10-exr-snapshots", size=(FULL, 2.9), alt=ALT)
def snapshots(c):
    xs = np.linspace(0, 70, 1400)
    for row, (t, name) in enumerate(((0.0, "t = 0"), (DT, "t = 0.10\\ \\mathrm{s}"))):
        y0 = 2.3 - 2.3 * row
        f = ph.Frame(c, (0, 70), (-2.4, 2.4), box=(0, y0, 11.0, y0 + 1.75))
        if row == 1:
            f.axes("x", "", "cm", "", xticks=list(range(0, 71, 10)), yticks=[], grid=False, xat=-2.4, yat=0,
                   over=0.3)
        else:
            c.path([f(0, -2.4), f(70, -2.4)], color="ink", width=style.AXIS)
        for xm in range(0, 71):
            c.tick(f(xm, -2.4), direction=(0, 1), length=2.0 if xm % 10 else 4.0, width=style.CONSTR)
        for xg in range(10, 71, 10):
            c.path([f(xg, -2.4), f(xg, 2.4)], color="muted", width=style.CONSTR)
        f.curve((xs, y(xs, t)), color="ink", width=style.VECTOR)
        f.point(40 + VP * t, y(40 + VP * t, t), color="accent", r=2.2)
        for xn in (20, 60):
            f.point(xn + VG * t, 0, color="ink", hollow=True, r=2.4)
        c.label(f(70, 1.2), name, pos="right", gap=6)
