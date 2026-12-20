"""M2, Chapter 11, fig:wsp-mis-car-level. A car with a horn of 400 Hz comes at 30 m/s along a straight road and
passes the listener at the closest distance d = 10 m; v = 343 m/s. (a) The frequency heard against time
(_m2_11e.car_heard): it falls a little all the way in, from 438.3 Hz far away to 433.9 Hz when the car is 20 m
before the nearest point, and then quickly. (b) The level of the sound against time, 10 log10(I/I_0) in decibels, with I_0 the intensity
at the nearest point: 20 log10(R/d) for the distance R at the time the sound left the car (the inverse square law,
no absorption). It rises by about 26 dB in the 6 s before the pass, while the pitch falls by less than 4 Hz."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_11e import F_HORN, V_CAR, car_heard

ALT = ("Two graphs against time from minus 6 to 3 seconds, for a car that passes at 10 metres. Left: the frequency "
       "heard stays near 438 hertz while the car comes, falls a little, then drops to about 370 hertz in about a "
       "second around the pass. It never rises. Right: the level of the sound rises steadily by about 26 decibels "
       "while the car comes, peaks at the pass and falls after it.")

D = 10.0


@figure("m2-11-mis-car-level", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def level(a, b):
    ts = np.linspace(-6, 3, 901)
    fs, te = car_heard(ts, D)
    R = np.hypot(V_CAR * te, D)
    f = ph.Frame(a, (-6, 3), (360, 445), box=(0, 0, 3.6, 2.7))
    f.axes("t", "f'", "s", "Hz", xticks=[-6, -4, -2, 0, 2], yticks=[360, 380, 400, 420, 440], grid=False)
    f.curve((ts, fs), color="accent")
    a.caption = "the pitch"
    g = ph.Frame(b, (-6, 3), (-30, 2), box=(0, 0, 3.6, 2.7))
    g.axes("t", "10\\log_{10}(I/I_0)", "s", "dB", xticks=[-6, -4, -2, 0, 2], yticks=[-30, -20, -10, 0], grid=False)
    g.curve((ts, -20 * np.log10(R / D)), color="ink")
    b.caption = "the loudness"
    fi = car_heard(np.array([-6.0]), D)[0][0]
    assert fs.max() <= F_HORN / (1 - V_CAR / 343.0) + 1e-9 and np.all(np.diff(fs) <= 1e-12)
    assert abs(-20 * np.log10(np.hypot(V_CAR * car_heard(np.array([-6.0]), D)[1][0], D) / D) + 25.9) < 0.1, fi
