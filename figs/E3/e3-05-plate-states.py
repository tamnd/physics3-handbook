"""E3, Chapter 5, fig:pol-plate-states. The state behind a plate with its fast axis along x for linear light at 45
degrees in front of it, as the receiver sees it (x to the right, y up). The output is (1, e^{-i Gamma})/sqrt 2, so
E_x = cos(wt), E_y = cos(wt - Gamma), delta = -Gamma (tip of _e3_05 with E0x = E0y = 1). From left to right
Gamma = 0, 45, 90, 135 and 180 degrees:
linear at 45 degrees (a double arrow line), left elliptical with its major axis at +45 degrees, left circular,
left elliptical with its major axis at -45 degrees, and linear at -45 degrees. The senses are asserted with sense()
of _e3_05 (+1 anticlockwise, 0 linear) and the tilts of the major axes with tilt(); the circle has radius 1 and the
ellipse of 45 degrees has the half axes sqrt(1 + cos 45) and sqrt(1 - cos 45) (asserted). The dot is the tip at
t = 0, on the line x = 1, and the arrow head points the way the tip goes.
"""

import math

import numpy as np

from _e3_05 import tilt
from _e3_05b import W, receiver_frame, sense, tip, tip_path
from phb.figlib import figure

GAMMAS = (0, 45, 90, 135, 180)
SENSES = (0, 1, 1, 1, 0)
for _g, _s in zip(GAMMAS, SENSES, strict=True):
    assert sense(1, 1, -_g) == _s
assert abs(tilt(1, 1, -45) - 45) < 1e-9 and abs(tilt(1, 1, -135) + 45) < 1e-9
assert np.allclose(tip(1, 1, -180, 0.0), (1, -1)) and np.allclose(tip(1, 1, 0, 0.0), (1, 1))
_wt = np.linspace(0, 2 * math.pi, 3601)
_r = np.hypot(*tip(1, 1, -45, _wt).T)
assert abs(_r.max() - math.sqrt(1 + math.cos(math.radians(45)))) < 1e-6
assert abs(_r.min() - math.sqrt(1 - math.cos(math.radians(45)))) < 1e-6
assert np.allclose(np.hypot(*tip(1, 1, -90, _wt).T), 1)

ALT = ("Five small panels in a row, each with an x axis to the right and a y axis up, showing the path of the tip "
       "of the field behind the plate. Gamma 0: a straight line at 45 degrees, with arrow heads at both ends. "
       "Gamma 45 degrees: a narrow ellipse along the 45 degree line, going round anticlockwise. Gamma 90 "
       "degrees: a circle, anticlockwise. Gamma 135 degrees: a narrow ellipse along the minus 45 degree line, "
       "anticlockwise. Gamma 180 degrees: a straight line at minus 45 degrees, with arrow heads at both ends. "
       "In the panels with an ellipse or a circle, a dot marks the tip at time zero.")


def _cap(g):
    return r"$\Gamma = 0$" if g == 0 else rf"$\Gamma = {g}^\circ$"


@figure("e3-05-plate-states", size=(W(1.0), 1.35), panels=5, alt=ALT)
def plate_states(*cs):
    for c, g, s in zip(cs, GAMMAS, SENSES, strict=True):
        receiver_frame(c, lo=-1.3, hx=1.7, hy=1.6, names=False)
        # the arrow head on the path a little after the dot of t = 0, clear of the dot and of the axes
        assert tip_path(c, -g, t_arrow=0.55 if g == 90 else 0.9, dt=0.35) == s
        c.caption = _cap(g)
