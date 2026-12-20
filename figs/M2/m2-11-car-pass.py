"""M2, Chapter 11, fig:wsp-car-pass. (a) A car moves at v_src along a straight road; the listener L is at the closest
distance d. Only the part v_src cos(theta) of the velocity along the line from the car to the listener shifts the
frequency. (b) The frequency the listener hears against the time, for a horn of 400 Hz on a car at 30 m/s, v = 343 m/s,
for d = 3, 10 and 30 m. The car is nearest at t = 0. Computed with the delay of the sound (_m2_11e.car_heard). The
far limits are 438.3 Hz and 367.8 Hz; at t = 0 each listener hears 403.1 Hz, whatever d is; the horn's own 400 Hz
arrives d/v after t = 0."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_11e import F_HORN, V, V_CAR, car_heard, doppler

ALT = ("Two panels. Left: a car on a straight road moves to the right with velocity v src; a listener L stands at "
       "the distance d from the road. A line joins the car to the listener, at the angle theta to the velocity, and "
       "the part v src cos theta of the velocity along this line is drawn. Right: the frequency heard against time "
       "from minus 3 to 3 seconds for three closest distances, 3, 10 and 30 metres. Each curve starts near 438 "
       "hertz, falls smoothly through 400 hertz just after zero and ends near 368 hertz. The smaller the distance, "
       "the steeper the fall.")

DS = [(3.0, "ink", "solid"), (10.0, "accent", "solid"), (30.0, "ink", "dashed")]


@figure("m2-11-car-pass", size=(FULL, 2.7), panels=2, share=False, ratios=(1, 1.45), alt=ALT)
def car(a, b):
    a.path([(-0.3, 1.6), (3.3, 1.6)], color="muted", width=style.CONSTR)
    L = np.array([2.4, 0.0])
    C = np.array([0.7, 1.6])
    ph.particle(a, C, None, color="accent")
    a.text(C, "car", pos="above left")
    ph.particle(a, L, "L", pos="below")
    a.helper(L, (L[0], 1.6))
    a.label((L[0], 0.8), "d", pos="right")
    a.arrow(C, C + (1.0, 0), color="accent", width=1.2, label="v_\\mathrm{src}", pos="above")
    a.path([C, L], color="ink", width=style.CTRL)
    u = (L - C) / np.linalg.norm(L - C)
    cos = float(u @ np.array([1.0, 0.0]))
    comp = 1.0 * cos
    a.arrow(C, C + comp * u, color="ink", width=1.0)
    a.label(C + comp * u, "v_\\mathrm{src}\\cos\\theta", pos="below left")
    a.helper(C + (1.0, 0), C + comp * u)
    a.angle(C, C + u, C + (1, 0), r=16, label="\\theta")
    a.caption = "the line of sight"
    lo, hi = 355, 450
    f = ph.Frame(b, (-3, 3), (lo, hi), box=(0, 0, 4.6, 3.0))
    f.axes("t", "f'", "s", "Hz", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[360, 380, 400, 420, 440], grid=False)
    fa, fr = doppler(F_HORN, V_CAR), doppler(F_HORN, -V_CAR)
    assert abs(fa - 438.3) < 0.05 and abs(fr - 367.8) < 0.05
    for y in (fa, fr, F_HORN):
        b.path([f(-3, y), f(3, y)], color="muted", width=style.CONSTR, dash="dashed")
    b.path([f(0, lo), f(0, hi)], color="muted", width=style.CONSTR)
    for d, col, dash in DS:
        ts = np.linspace(-3, 3, 601)
        fs, _ = car_heard(ts, d)
        f.curve((ts, fs), color=col, width=style.CURVE if col == "accent" else style.VECTOR, dash=dash)
        f0, te0 = car_heard(np.array([0.0]), d)
        assert abs(f0[0] - F_HORN / (1 - (V_CAR / V) ** 2)) < 1e-9
        assert abs(car_heard(np.array([d / V]), d)[0][0] - F_HORN) < 1e-6
    # a key in the empty corner t > 0, f > 400, where no curve passes
    for (d, col, dash), y in zip(DS, (430, 421, 412)):
        b.path([f(0.5, y), f(1.1, y)], color=col, width=style.CURVE if col == "accent" else style.VECTOR, dash=dash)
        b.label(f(1.1, y), "d = %d\\ \\mathrm{m}" % d, pos="right", gap=4, color=col)
    b.label(f(3, fa), "438.3", pos="right")
    b.label(f(3, fr), "367.8", pos="right")
    b.label(f(3, F_HORN), "400", pos="right", color="mutedtext")
    b.caption = "the pitch heard"
