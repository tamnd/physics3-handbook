"""M2, Chapter 10, fig:dsp-water-speeds. The phase velocity (accent) and the group velocity (dashed) of waves on deep
water against the wavelength, on a log axis from 1 mm to 30 cm. The phase velocity has its least value 0.231 m/s at
lambda = 1.71 cm, where v_g = v_p. To the left, capillary waves (v_g -> 3 v_p/2); to the right, gravity waves
(v_g -> v_p/2)."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_10b import LAM_MIN, V_MIN, vg_w, vp_w

ALT = ("The phase velocity and the group velocity of waves on deep water against the wavelength, from 1 millimetre "
       "to 30 centimetres on a logarithmic scale. The phase velocity falls from about 0.68 metres per second at 1 "
       "millimetre to a least value of 0.231 metres per second at 1.71 centimetres, and then rises again. The group "
       "velocity crosses the phase velocity at that lowest point. To the left it is larger than the phase velocity, "
       "to the right it is about half of it.")


def lg(x):
    return math.log10(x)


def at(x):
    return 2 * math.pi / (10 ** x / 100)       # k (rad/m) at lambda = 10^x cm


@figure("m2-10-water-speeds", size=(FULL, 2.7), alt=ALT, aspect="auto")
def speeds(c):
    f = ph.Frame(c, (-1, lg(30)), (0, 1.0), box=(0, 0, 8.0, 3.6))
    ticks = (0.1, 0.3, 1, 3, 10, 30)
    f.axes("\\lambda", "v", "cm", "m/s", xticks=[lg(t) for t in ticks], xticklabels=("0.1", "0.3", "1", "3", "10", "30"),
           yticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0), over=0.3)
    f.curve(lambda x: vp_w(at(x)), -1, lg(30))
    f.curve(lambda x: vg_w(at(x)), lg(0.165), lg(30), color="ink", width=style.VECTOR, dash="dashed")
    xm = lg(100 * LAM_MIN)
    f.point(xm, V_MIN, color="accent", r=2.2)
    c.path([f(xm, 0), f(xm, V_MIN)], color="mutedtext", width=style.CONSTR, dash="dotted")
    c.label(f(xm, V_MIN), "0.231\\ \\mathrm{m/s}", pos="below left", gap=4)
    c.label(f(lg(30), vp_w(at(lg(30)))), "v_\\mathrm{p}", pos="above left", color="accent", gap=4)
    c.label(f(lg(30), vg_w(at(lg(30)))), "v_\\mathrm{g}", pos="above left", gap=4)
    c.label(f(-0.75, 0.12), "\\text{capillary}", pos="right", gap=0)
    c.label(f(0.75, 0.12), "\\text{gravity}", pos="right", gap=0)
    assert abs(vp_w(at(-1)) - 0.677) < 0.002 and vg_w(at(lg(0.165))) < 1.0
