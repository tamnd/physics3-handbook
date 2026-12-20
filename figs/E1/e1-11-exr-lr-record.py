"""E1, Chapter 11, fig:lac-exr-lr-record (exr:lac-lr-record). A record of the current of a coil that dies away through
a resistance of 50 ohm, read every 2 ms. The data are made by a model, I = 100 mA exp(-t / 6.0 ms) with a random
error of 1 percent (seed 1111), rounded to 0.1 mA. A fit of ln I against t gives tau = 6.00 ms, so L = 0.300 H."""

import math

import numpy as np

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

T = np.arange(0, 21, 2.0)
I = np.array([101.4, 72.0, 50.5, 37.0, 26.5, 18.9, 13.7, 9.8, 6.9, 5.0, 3.6])     # mA, as printed in the problem
_rng = np.random.default_rng(1111)
_model = np.round(100 * np.exp(-T / 6.0) * (1 + 0.01 * _rng.standard_normal(T.size)), 1)
assert np.allclose(_model, I)
_slope = np.polyfit(T, np.log(I), 1)[0]
assert round(-1 / _slope, 2) == 6.00

ALT = ("A graph of current in milliamperes against time in milliseconds. Eleven dots, one every 2 milliseconds from "
       "0 to 20, fall from about 100 milliamperes along a curve that flattens toward zero, to about 4 milliamperes "
       "at 20 milliseconds.")


@figure("e1-11-exr-lr-record", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def exr_lr_record(c):
    f = ph.Frame(c, (0, 21), (0, 110), box=(0, 0, 3.6, 2.0))
    f.axes("t", "I", xunit="ms", yunit="mA", xticks=[0, 4, 8, 12, 16, 20], yticks=[0, 25, 50, 75, 100])
    for t, i in zip(T, I):
        f.point(t, i, color="accent", r=2.0)
    assert math.isclose(I[0], 101.4)
