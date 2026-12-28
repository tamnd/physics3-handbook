"""F4, Chapter 11, fig:grn-toner. A speck of toner on the drum: its image force against its weight.

The speck 8 um across (z0 = 4 um), density 1100 kg/m^3, 20 uC/g. m = 2.95e-13 kg, q = 5.90e-15 C, the image force
q^2/(16 pi eps0 z0^2) = 4.9e-9 N, the weight 2.89e-12 N, ratio 1700 (asserted). (a) A sketch: the speck as a circle
on the metal, the image -q as a dashed circle inside it, accent dots for the charge on the metal, thicker near the
foot, and two arrows: the image force and the weight, the weight drawn far too long. (b) Both forces against the
diameter from 2 um to 20 um on log scales: the image force as d^4, 1.9e-11 N to 1.9e-7 N, and the weight as d^3,
4.5e-14 N to 4.5e-11 N (asserted), with dots at 8 um.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

EPS0, RHO, QM, G = 8.854e-12, 1100.0, 20e-6 / 1e-3, 9.81


def forces(d_um):
    z0 = np.asarray(d_um, float) * 1e-6 / 2
    m = 4 / 3 * math.pi * z0 ** 3 * RHO
    q = QM * m
    return q ** 2 / (16 * math.pi * EPS0 * z0 ** 2), m * G


F8, W8 = forces(8.0)
assert round(float(F8), 10) == 4.9e-9 and round(float(W8), 14) == 2.89e-12 and round(float(F8 / W8), -2) == 1700
F2, W2 = forces(2.0)
F20, W20 = forces(20.0)
assert [round(math.log10(float(v)), 1) for v in (F2, F20, W2, W20)] == [-10.7, -6.7, -13.3, -10.3]
DS = np.linspace(2, 20, 181)

ALT = ("(a) A sketch of a round speck sitting on a flat metal surface, with a dashed circle for its image inside the "
       "metal and a row of dots on the metal, crowded under the speck, for the charge drawn there. A long arrow "
       "down for the image force, 4.9 times 10 to the minus 9 newtons, and a short one for the weight, 2.9 times 10 "
       "to the minus 12 newtons, drawn far too long. (b) The two forces against the diameter of the speck, both on "
       "scales of powers of ten: two straight lines, the image force steeper and far above the weight, with dots at "
       "8 micrometres, where it is 1700 times larger.")


@figure("f4-11-toner", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def toner(a, b):
    a.path([(-2.4, 0), (2.4, 0), (2.4, -2.3), (-2.4, -2.3)], color=None, closed=True, fill=tint("ink", 0.85),
           layer=0)
    ph.ground(a, -2.4, 2.4, 0.0)
    ph.ball(a, (0, 1), r=1.0, fill="accent", k=0.85)
    a.label((0, 1), "q", pos="center", size="small", gap=0)
    a.circle((0, -1), 1.0, color="ink", width=style.CTRL, dash="dashed")
    a.label((0, -1), "-q", pos="center", size="small", gap=0)
    for s in (0.0, 0.25, 0.5, 0.8, 1.15, 1.6, 2.15):
        for sign in ((1,) if s == 0 else (1, -1)):
            a.point((sign * s, 0.02), color="accent", r=1.3)
    a.arrow((-1.6, 2.1), (-1.6, 0.35), color="ink", width=style.CURVE)
    a.label((-1.6, 1.3), "F = 4.9\\times 10^{-9}\\,\\mathrm{N}", pos="left", size="small", gap=4)
    a.arrow((1.6, 2.1), (1.6, 1.75), color="ink", width=style.VECTOR)
    a.label((1.6, 1.9), "mg = 2.9\\times 10^{-12}\\,\\mathrm{N}", pos="right", size="small", gap=4)
    a.caption = "the speck on the drum"

    lx = lambda d: math.log10(d)
    f = ph.Frame(b, (lx(2), lx(20)), (-14, -6), box=(0, 0, 2.4, 1.6))
    f.axes("d\\;(\\mu\\mathrm{m})", "F", "", "N", xticks=[lx(2), lx(5), lx(10), lx(20)],
           xticklabels=["2", "5", "10", "20"],
           yticks=[-14, -12, -10, -8, -6], yticklabels=["10^{-14}", "10^{-12}", "10^{-10}", "10^{-8}", "10^{-6}"],
           grid=True)
    fi, wi = forces(DS)
    f.curve((np.log10(DS), np.log10(fi)), color="accent")
    f.curve((np.log10(DS), np.log10(wi)), color="ink", width=style.VECTOR)
    f.point(lx(8), math.log10(float(F8)), color="accent", r=1.8)
    f.point(lx(8), math.log10(float(W8)), color="ink", r=1.8)
    b.text(f(lx(4.2), -8.1), "image force", pos="above", size="small", halo=True)
    b.text(f(lx(10), -12.2), "weight", pos="below right", size="small", halo=True)
    b.label(f(lx(8), -8.9), "\\times 1700", pos="right", size="small", gap=3)
    b.path([f(lx(8), math.log10(float(F8))), f(lx(8), math.log10(float(W8)))], color="muted", width=style.CONSTR,
           arrow="<->")
    b.caption = "against the size"
