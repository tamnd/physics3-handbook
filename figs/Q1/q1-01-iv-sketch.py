"""Q1, Chapter 1, fig:cri-iv-sketch. A sketch, not data, of the current against the voltage that slows the
electrons in an apparatus as fig:cri-lenard. Bright and dim light of one colour reach zero at the same stopping
voltage; light of a shorter wavelength needs a larger one. The shape tanh(1.5 (1 - V/V_0))^2 is only a sketch."""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A sketch of the current against the voltage that slows the electrons. Two curves for bright and dim "
       "light of the same colour: both are flat at large negative voltage, where every electron reaches the "
       "collector, with the bright curve higher, and both fall to zero at the same voltage. A third curve for "
       "light of a shorter wavelength falls to zero at a larger voltage.")

V0, V1 = 1.0, 1.6
CURVES = (("bright", 1.0, V0, "series1"), ("dim", 0.5, V0, "series2"), ("shorter wavelength", 0.7, V1, "series3"))


def shape(v, i_sat, v_stop):
    """The sketch: flat at large negative v, zero at v_stop and beyond."""
    if v >= v_stop:
        return 0.0
    return i_sat * math.tanh(1.5 * (1 - v / v_stop)) ** 2


assert shape(V0, 1.0, V0) == 0.0 and shape(-2.0, 1.0, V0) > 0.99
assert shape(-2.0, 1.0, V0) > shape(-2.0, 0.7, V1) > shape(-2.0, 0.5, V0)


@figure("q1-01-iv-sketch", size=(WIDE, 2.2), alt=ALT)
def iv(c):
    g = ph.Frame(c, (-2.0, 2.0), (0, 1.15), box=(0, 0, 5.0, 2.6))
    g.axes("V", "I", "", "", xticks=[0, V0, V1], xticklabels=["0", r"V_0", r"V_0'"], yticks=[], grid=False,
           yat=0.0)
    for name, i_sat, v_stop, col in CURVES:
        g.curve(lambda v, a=i_sat, b=v_stop: shape(v, a, b), -2.0, 2.0, color=col, n=400)
        c.text(g(-1.95, i_sat * 0.995), name, pos="above right", color=col)
