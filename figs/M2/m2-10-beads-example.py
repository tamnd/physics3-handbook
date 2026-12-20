"""M2, Chapter 10, fig:dsp-beads-example, for ex:dsp-beads. A cord with nuts of m = 10 g every a = 10 cm. For
small sideways motion each link acts as a spring of kappa = F_T/a. omega(k) for F_T = 10, 20 and 40 N, from k = 0
to pi/a = 31.4 rad/m. On the 20 N curve (kappa = 200 N/m, sqrt(kappa/m) = 141.4 rad/s) the point lambda = 40 cm,
k = 15.7 rad/m, omega = 200 rad/s, with the chord (v_p = 12.7 m/s) and the tangent (v_g = 10.0 m/s). The dotted line
is a cord of the same mass per length with no beads: omega = v k, v = 14.1 m/s."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

M, A = 0.010, 0.10
KMAX = math.pi / A


def omega(k, ft):
    return 2 * math.sqrt(ft / A / M) * abs(math.sin(k * A / 2))


K0 = 2 * math.pi / 0.40
W0 = omega(K0, 20)
VP, VG = W0 / K0, A * math.sqrt(20 / A / M) * math.cos(K0 * A / 2)
V = math.sqrt(20 / (M / A))
assert f"{KMAX:.1f}" == "31.4" and f"{W0:.0f}" == "200" and f"{VP:.1f}" == "12.7" and f"{VG:.1f}" == "10.0"
assert f"{V:.1f}" == "14.1" and f"{K0:.1f}" == "15.7"

ALT = ("The angular frequency against the wave number for a cord with nuts of 10 grams every 10 centimetres, at "
       "the tensions 10, 20 and 40 newtons. Each curve rises and becomes flat at 31.4 radians per metre; a higher "
       "tension gives a higher curve. On the 20 newton curve, the point for a wavelength of 40 centimetres is at "
       "200 radians per second, with its chord and its tangent. A dotted straight line shows a cord with no beads.")


@figure("m2-10-beads-example", size=(0.8 * FULL, 2.6), alt=ALT)
def beads_example(c):
    f = ph.Frame(c, (0, 34), (0, 420), box=(0, 0, 6.6, 3.8))
    f.axes("k", "\\omega", "rad/m", "rad/s", xticks=(0, 10, 20, 30), yticks=(0, 100, 200, 300, 400), over=0.3)
    for ft, col, dash, yl in ((10, "ink", "dash dot", 0), (20, "accent", "solid", 0), (40, "ink", "dashed", 0)):
        f.curve(lambda k, ft=ft: omega(k, ft), 0, KMAX, color=col, width=style.CURVE if ft == 20 else style.VECTOR,
                dash=dash)
        c.label(f(KMAX, omega(KMAX, ft)), f"F_\\mathrm{{T}} = {ft}\\ \\mathrm{{N}}", pos="right", color=col, gap=3)
    f.curve(lambda k: V * k, 0, 24, color="mutedtext", width=style.CTRL, dash="dotted")
    c.label(f(24, V * 24), "\\text{no beads}", pos="right", color="mutedtext", gap=3)
    c.path([f(0, 0), f(K0, W0)], color="ink", width=style.CTRL)
    t0 = W0 - VG * K0
    c.path([f(4, t0 + 4 * VG), f(24, t0 + 24 * VG)], color="ink", width=style.CTRL, dash="dashed")
    f.point(K0, W0, color="accent")
    c.path([f(K0, 0), f(K0, W0)], color="mutedtext", width=style.CONSTR, dash="dotted")
    c.label(f(K0, 40), "\\lambda = 40\\ \\mathrm{cm}", pos="right", gap=3)
