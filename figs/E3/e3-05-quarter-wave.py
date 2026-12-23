"""E3, Chapter 5, fig:pol-quarter-wave. A quarter-wave plate (Gamma = 90 degrees) with its fast axis along x, seen by
the receiver (x to the right, y up, the light out of the page), for linear light at 45 degrees in front of it,
E0x = E0y = 1:
(a) in front of the plate: E_x = E_y = cos(wt), delta = 0, the tip swings along the line at 45 degrees (a double
arrow); its two parts along the fast axis (x) and the slow axis (y) are equal, double arrows from -1 to 1 on the axes;
(b) behind the plate: W(90) = diag(1, -i) holds the slow part back by a quarter of a period, E_x = cos(wt),
E_y = cos(wt - 90 deg), drawn against wt from 0 to 360 degrees; the peak of E_y comes 90 degrees (T/4) after that
of E_x (asserted);
(c) behind the plate the tip goes round the unit circle anticlockwise, delta = -90 degrees, sense() = +1 of _e3_05:
left circular light (asserted). The dot is the tip at t = 0, on +x.
"""

import math

import numpy as np

from _e3_04 import leader
from _e3_05b import W, receiver_frame, sense, tip, tip_path
from phb.figlib import figure, style
from phb.figlib import physics as ph

DELTA = -90.0                                       # the y part lags by Gamma = 90 degrees
assert sense(1, 1, DELTA) == 1                      # anticlockwise: left circular
assert sense(1, 1, 0.0) == 0
# the Jones vector behind the plate: W(90) (1, 1)/sqrt 2 = (1, -i)/sqrt 2, so E_y = Re(-i e^{i wt}) = cos(wt - 90)
_J = np.array([[1, 0], [0, -1j]]) @ np.array([1, 1]) / math.sqrt(2)
assert np.allclose(_J, np.array([1, -1j]) / math.sqrt(2))
assert abs(math.degrees(np.angle(_J[1] / _J[0])) - DELTA) < 1e-9
_wt = np.radians(np.arange(0, 360.5, 0.5))
assert abs(math.degrees(_wt[np.argmax(tip(1, 1, DELTA, _wt)[:, 1])]) - 90) < 1e-9
assert abs(math.degrees(_wt[np.argmax(tip(1, 1, DELTA, _wt)[:, 0])])) < 1e-9
assert np.allclose(np.hypot(*tip(1, 1, DELTA, _wt).T), 1)        # a circle of radius 1

ALT = ("Three panels. (a) In front of the plate, as the receiver sees the light: the x axis to the right, marked fast "
       "axis, and the y axis up, marked slow axis. The tip of the field swings both ways along a line at 45 "
       "degrees, and its two equal parts, E x and E y, swing along the two axes. (b) The two parts against the "
       "phase omega t from 0 to 360 degrees: two cosine curves of the same height, the slow part E y a quarter "
       "of a period, 90 degrees, behind the fast part E x. (c) Behind the plate, in the same view: the tip goes "
       "round a circle anticlockwise, starting on the x axis; the light is left circular.")

HX, HY = 1.62, 1.62


@figure("e3-05-quarter-wave", size=(W(1.0), 1.7), panels=3, ratios=(1.0, 1.3, 1.15), share=False, alt=ALT)
def quarter_wave(a, b, c):
    # (a) linear light at 45 degrees and its two equal parts
    receiver_frame(a, hx=HX, hy=HY)
    p = tip(1.0, 1.0, 0.0, 0.0)
    assert np.allclose(p, (1, 1))
    a.path([(1, 0), (1, 1), (0, 1)], color="muted", width=style.CTRL, dash="dashed")
    a.arrow((-1, 0), (1, 0), color="ink", width=style.VECTOR, both=True)
    a.arrow((0, -1), (0, 1), color="ink", width=style.VECTOR, both=True)
    tip_path(a, 0.0)
    a.label((-0.68, 0.0), "E_x", pos="above", gap=2.5)
    a.label((0.0, 0.82), "E_y", pos="left", gap=2.5)
    a.arc((0.0, 0.0), 0.42, 0.0, 45.0, color="ink", width=style.CTRL)
    a.label(0.42 * np.array([math.cos(math.radians(22.5)), math.sin(math.radians(22.5))]), r"45^\circ",
            pos=22.5, gap=2.0)
    a.caption = "in front of the plate"

    # (b) the two parts against the phase
    f = ph.Frame(b, (0, 360), (-1.3, 1.3), box=(0, 0, 2.9, 2.6))
    f.axes(r"\omega t", "", xticks=range(0, 361, 90), yticks=(-1, 0, 1),
           xticklabels=[f"{t}^\\circ" for t in range(0, 361, 90)], over=0.2)
    b.segment(f(0, 0), f(360, 0), color="muted", width=style.CONSTR)
    f.curve(lambda t: math.cos(math.radians(t)), color="ink", width=style.VECTOR, dash="dashed")
    f.curve(lambda t: tip(1, 1, DELTA, math.radians(t))[1])
    b.label(f(360, 1), "E_x", pos="right", gap=2.5)
    b.label(f(360, 0), "E_y", pos="right", gap=2.5)
    # the quarter period between the two peaks; its label a little to the right, clear of the arrow of the axis
    ph.dimension(b, f(0, 1), f(90, 1), None, offset=0.16)
    b.label(f(54, 1) + (0, 0.16), r"T/4", pos="above", gap=1.5)
    b.caption = "the slow part held back"

    # (c) behind the plate: left circular
    receiver_frame(c, hx=HX, hy=HY, names=False)
    s = tip_path(c, DELTA)
    assert s == 1
    leader(c, (math.cos(math.radians(52)), math.sin(math.radians(52))), (0.78, 1.25), "left circular",
           pos="right")
    c.caption = "behind the plate"
