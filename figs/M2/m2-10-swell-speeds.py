"""M2, Chapter 10, fig:dsp-swell-speeds. Deep water, omega^2 = g k. (a) The phase velocity v_p = g T/(2 pi) and the
group velocity v_g = g T/(4 pi) = v_p/2 against the period T. At T = 10 s: v_p = 15.6 m/s, v_g = 7.8 m/s.
(b) The wavelength lambda = g T^2/(2 pi): 156 m at 10 s, 625 m at 20 s."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_10c import G, vg_deep, vp_deep

ALT = ("Left: two straight lines through the origin against the period of the waves, from 0 to 25 seconds. The upper "
       "line is the phase velocity and the lower line, half as steep, is the group velocity. At a period of 10 "
       "seconds the crests move at 15.6 metres per second and the energy at 7.8 metres per second. Right: the "
       "wavelength grows as the square of the period, from 156 metres at 10 seconds to 625 metres at 20 seconds.")

assert f"{vp_deep(10):.1f}" == "15.6" and f"{vg_deep(10):.1f}" == "7.8"
assert f"{G * 100 / (2 * math.pi):.0f}" == "156" and f"{G * 400 / (2 * math.pi):.0f}" == "625"


@figure("m2-10-swell-speeds", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def speeds(a, b):
    f = ph.Frame(a, (0, 25), (0, 40), box=(0, 0, 5.0, 3.4))
    f.axes("T", "v", "s", "m/s", xticks=(0, 5, 10, 15, 20, 25), yticks=(0, 10, 20, 30, 40), over=0.3)
    f.curve(lambda T: float(vp_deep(T)), 0, 25, color="ink", width=style.VECTOR, label="v_\\mathrm{p}", at=0.92,
            pos="above left")
    f.curve(lambda T: float(vg_deep(T)), 0, 25, color="accent", label="v_\\mathrm{g} = v_\\mathrm{p}/2", at=0.9,
            pos="below right")
    for v in (float(vp_deep(10)), float(vg_deep(10))):
        a.path([f(10, 0), f(10, v), f(0, v)], color="mutedtext", width=style.CONSTR, dash="dashed")
        f.point(10, v)
    a.label(f(10, float(vp_deep(10))), "15.6", pos="below right", size="footnotesize", gap=2)
    a.label(f(10, float(vg_deep(10))), "7.8", pos="below right", size="footnotesize", gap=2)
    a.caption = "crests and energy"
    g = ph.Frame(b, (0, 25), (0, 1000), box=(0, 0, 5.0, 3.4))
    g.axes("T", "\\lambda", "s", "m", xticks=(0, 5, 10, 15, 20, 25), yticks=(0, 250, 500, 750, 1000), over=0.3)
    g.curve(lambda T: G * T * T / (2 * math.pi), 0, 25, color="accent")
    for T in (10, 20):
        lam = G * T * T / (2 * math.pi)
        g.point(T, lam, label=f"{lam:.0f}\\ \\mathrm{{m}}", pos="left")
    b.caption = "the wavelength"
