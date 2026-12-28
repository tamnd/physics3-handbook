"""E3, Chapter 10, fig:dif-babinet. Babinet's principle: a slit and a hair of the same width in a laser beam.

(a) A sketch, not to scale: a card with an upright slit, 70 um wide, then an upright strip of the same width with
nothing round it (the hair), each under the dashed circle of the beam, 1.5 mm across; "+" between them, and "=" a
whole screen (a dark square) that blocks the whole beam.

(b) A model across the hair, in x only (the beam and the screens do not change along the hair). The beam has the
field exp(-x^2 / w0^2) at the screen, w0 = 0.75 mm (1.5 mm across), lambda = 650 nm, and the wall is L = 2.0 m away.
The field on the wall at the height X is the Fresnel integral with the kernel sqrt(i / (lambda L)) exp(-i pi (x - X)^2
/ (lambda L)). With no screen it has the closed form E_free(X) = sqrt(i / (lambda L)) sqrt(pi / q) exp(-pi^2 X^2 /
((lambda L)^2 q) - i pi X^2 / (lambda L)), q = 1 / w0^2 + i pi / (lambda L). For the slit the integral runs over
|x| < 35 um (Simpson, 801 points); the hair passes the rest, E_hair = E_free - E_slit (eq:dif-babinet). Plotted:
|E|^2 / |E_free(0)|^2, relative to the centre of the open beam on the wall, on a logarithmic scale from 1e-6 to 2,
against the height y = X from -60 to 60 mm (2401 points); the slit solid (accent), the hair dashed (ink), and a
leader "hair" to the peak of the direct beam, where the two curves part.

Asserted: |E_free(0)|^2 = 0.806 = w0 / w(L), with w(L) = w0 sqrt(1 + (L / z_R)^2) and z_R = pi w0^2 / lambda (the
beam on the wall, 1.9 mm across, is the spot of the direct beam); the minima of the slit lie at m lambda L / a =
18.57 m mm (m = 1, 2, 3, within 0.05 mm); for |y| > 4 mm and more than 1 mm from those minima the hair and the slit
agree to 1 percent; in the middle the hair gives 0.88 (the direct beam, a little dimmed), the slit 0.0047.
"""

import math

import numpy as np

from _e3_10b import W, simpson
from phb.figlib import figure, style
from phb.figlib import physics as ph

LAM, L, W0, A = 650e-6, 2000.0, 0.75, 0.070      # mm
LL = LAM * L
Q = 1 / W0 ** 2 + 1j * math.pi / LL
K = np.sqrt(1j / LL)
YM, LO, HI = 60.0, -6.0, math.log10(2.0)


def e_free(X):
    X = np.asarray(X, float)
    return K * np.sqrt(math.pi / Q) * np.exp(-math.pi ** 2 * X ** 2 / (LL ** 2 * Q) - 1j * math.pi * X ** 2 / LL)


_U, _WS = simpson(801)
_XS = -A / 2 + A * _U


def e_slit(X):
    X = np.asarray(X, float)
    g = np.exp(-_XS ** 2 / W0 ** 2 - 1j * math.pi * (_XS[None, :] - X[:, None]) ** 2 / LL)
    return K * A * (g @ _WS)


I0 = abs(complex(e_free(0.0))) ** 2
ZR = math.pi * W0 ** 2 / LAM
assert round(I0, 3) == 0.806 and abs(I0 - 1 / math.sqrt(1 + (L / ZR) ** 2)) < 1e-12

YS = np.linspace(-YM, YM, 2401)
SLIT = np.abs(e_slit(YS)) ** 2 / I0
HAIR = np.abs(e_free(YS) - e_slit(YS)) ** 2 / I0
DZ = LL / A
assert round(DZ, 2) == 18.57
FINE = np.linspace(0.0, 60.0, 60001)
_sf = np.abs(e_slit(FINE)) ** 2
for _m in (1, 2, 3):
    _near = np.abs(FINE - _m * DZ) < 3.0
    assert abs(FINE[_near][np.argmin(_sf[_near])] - _m * DZ) < 0.05
_far = (np.abs(YS) > 4.0) & (np.min(np.abs(np.abs(YS)[:, None] - DZ * np.arange(1, 4)[None, :]), axis=1) > 1.0)
assert np.all(np.abs(HAIR[_far] / SLIT[_far] - 1) < 0.01)
assert round(float(HAIR[1200]), 2) == 0.88 and round(float(SLIT[1200]), 4) == 0.0047 and abs(YS[1200]) < 1e-9

ALT = ("Two panels. (a) A sketch: a card with a narrow upright slit, 70 micrometres wide, plus a lone upright strip "
       "of the same width, the hair, each under a dashed circle for the beam 1.5 millimetres across, together make a "
       "whole dark screen that blocks the beam. (b) The irradiance on a wall 2.0 metres away, relative to the centre "
       "of the open beam, against the height y from minus 60 to 60 millimetres, on a logarithmic scale from 10 to "
       "the minus 6 to 1. The slit, solid, has a central band and side bands with zeros every 18.6 millimetres. The "
       "hair, dashed, lies on the same curve with the same zeros, except in the middle, where it rises to a narrow "
       "peak near 1, the direct beam.")


def card(c, x0, kind):
    """A square of side 1 at x0: a card with a slit, a lone strip (the hair), or a whole screen."""
    h, s = 0.5, 0.045
    if kind == "slit":
        for a, b in ((x0, x0 + h - s), (x0 + h + s, x0 + 1.0)):
            c.region([(a, 0.0), (b, 0.0), (b, 1.0), (a, 1.0)], color="muted", k=0.45, edge=None)
        c.path([(x0, 0.0), (x0 + 1.0, 0.0), (x0 + 1.0, 1.0), (x0, 1.0)], color="ink", width=style.CTRL, closed=True)
        for x in (x0 + h - s, x0 + h + s):
            c.segment((x, 0.0), (x, 1.0), color="ink", width=style.CONSTR)
    elif kind == "hair":
        c.path([(x0, 0.0), (x0 + 1.0, 0.0), (x0 + 1.0, 1.0), (x0, 1.0)], color="muted", width=style.CONSTR,
               dash="dotted", closed=True)
        c.region([(x0 + h - s, 0.0), (x0 + h + s, 0.0), (x0 + h + s, 1.0), (x0 + h - s, 1.0)], color="muted",
                 k=0.45, edge="ink", width=style.CONSTR)
    else:
        c.region([(x0, 0.0), (x0 + 1.0, 0.0), (x0 + 1.0, 1.0), (x0, 1.0)], color="muted", k=0.45, edge="ink",
                 width=style.CTRL)
    c.circle((x0 + h, 0.5), 0.36, color="accent", width=style.CTRL, dash="dashed")


@figure("e3-10-babinet", size=(W(1.0), 2.3), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def babinet(a, b):
    xs = (0.0, 1.55, 3.1)
    for x0, kind, name in zip(xs, ("slit", "hair", "whole"),
                              (r"slit, $70\ \text{µm}$", r"hair, $70\ \text{µm}$", "whole screen"), strict=True):
        card(a, x0, kind)
        a.text((x0 + 0.5, 0.0), name, pos="below", gap=4)
    a.label((1.275, 0.5), "+", pos="center", gap=0)
    a.label((2.825, 0.5), "=", pos="center", gap=0)
    a.segment((0.5 + 0.36 * 0.6, 0.5 + 0.36 * 0.8), (0.95, 1.25), color="accent", width=style.CONSTR)
    a.text((0.95, 1.25), r"beam, $1.5\ \mathrm{mm}$", pos="above right", gap=1)
    a.caption = "complementary screens"
    f = ph.Frame(b, (-YM, YM), (LO, HI), box=(0, 0, 3.2, 2.3))
    f.axes("y", r"I/I_\mathrm{f}", xunit="mm", xticks=[-60, -40, -20, 0, 20, 40, 60], yticks=[0, -2, -4, -6],
           yticklabels=["1", r"10^{-2}", r"10^{-4}", r"10^{-6}"], grid=False, over=0.12)
    f.curve((YS, np.log10(np.clip(SLIT, 10 ** LO, None))), color="accent", width=style.CURVE)
    f.curve((YS, np.log10(np.clip(HAIR, 10 ** LO, None))), color="ink", width=style.VECTOR, dash="dashed")
    b.segment(f(1.6, -0.6), f(12.0, -0.6), color="ink", width=style.CONSTR)    # the direct beam past the hair
    b.text(f(12.0, -0.6), "hair", pos="right", gap=1)
    b.caption = "slit and hair"
