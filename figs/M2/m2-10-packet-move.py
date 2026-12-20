"""M2, Chapter 10, fig:dsp-packet-move. A Gaussian packet at the times 0, tau and 2 tau, computed as a sum of 801
waves (_m2_10a.packet). Units: lambda_0 = 1 (k_0 = 2 pi), g = 1, w_0 = 1.5. (b) Deep water, omega = sqrt(g k):
v_g = 0.199, omega'' = -0.0159, tau = w_0^2/(2|omega''|) = 70.9. The width grows to w_0 sqrt(2) and w_0 sqrt(5), and
the peak falls as sqrt(w_0/w). (a) omega = v k with v equal to the v_g of (b): the packet keeps its shape."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_10a import packet, width_at

K0, W0, GG = 2 * math.pi, 1.5, 1.0
VG = 0.5 * math.sqrt(GG / K0)
WPP = -0.25 * math.sqrt(GG) * K0 ** -1.5
TAU = W0 ** 2 / (2 * abs(WPP))
TIMES = (0.0, TAU, 2 * TAU)
assert f"{VG:.3f}" == "0.199" and f"{WPP:.4f}" == "-0.0159" and f"{TAU:.1f}" == "70.9"

XS = np.linspace(-5, 35, 2400)


def deep(k):
    return np.sqrt(GG * np.abs(k))


def lin(k):
    return VG * k


# the computed packet agrees with the Gaussian width formula at t = 2 tau
_y, _e = packet(XS, 2 * TAU, K0, W0, deep)
_ipk = int(np.argmax(_e))
_half = XS[_e > _e[_ipk] / math.e]
assert abs((_half[-1] - _half[0]) / 2 / width_at(2 * TAU, W0, WPP) - 1) < 0.05
assert abs(_e[_ipk] - math.sqrt(W0 / width_at(2 * TAU, W0, WPP))) < 0.03

ALT = ("Two sets of three snapshots of a packet of waves, at three equal steps of time, each snapshot further to "
       "the right. Top: when the angular frequency is proportional to the wave number, the packet keeps its shape. "
       "Bottom: on deep water the packet moves the same distance but grows wider and lower, and its waves are "
       "longer at the front than at the back.")


def panel(c, omega):
    f = ph.Frame(c, (-5, 35), (-1.2, 7.8), box=(0, 0, 11.0, 3.0))
    for i, t in enumerate(TIMES):
        y0 = 6.4 - 3.0 * i
        y, e = packet(XS, t, K0, W0, omega)
        c.path([f(-5, y0), f(35, y0)], color="mutedtext", width=style.CONSTR, dash="dotted")
        f.curve((XS, y0 + y), color="accent", width=style.CTRL)
        f.curve((XS, y0 + e), color="ink", width=style.CONSTR, dash="dashed")
        c.path([f(VG * t, y0 - 1.2), f(VG * t, y0 + 1.25)], color="ink", width=style.CONSTR)
        c.label(f(-5, y0), ["t = 0", "t = t_\\mathrm{s}", "t = 2t_\\mathrm{s}"][i], pos="left", gap=3)
    c.path([f(0, 6.4 + 1.25), f(VG * 2 * TAU, 0.4 + 1.25)], color="ink", width=style.CTRL, dash="dashed")
    return f


@figure("m2-10-packet-move", size=(FULL, 3.5), panels=2, cols=1, share=True, alt=ALT)
def packet_move(a, b):
    panel(a, lin)
    a.caption = "$\\omega = vk$: no dispersion"
    panel(b, deep)
    b.caption = "deep water, $\\omega = \\sqrt{gk}$"
