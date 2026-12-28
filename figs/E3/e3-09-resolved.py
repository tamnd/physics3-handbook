"""E3, Chapter 9, fig:fpi-resolved. Two close lines through the etalon of ex:fpi-finesse-95.

The etalon: d = 5.00 mm of air and lossless mirrors with R = 0.95, so the free spectral range is c / (2 d) =
29.98 GHz (30.0 in the text), F = 4 R / (1 - R)^2 = 1520, the finesse pi sqrt(R) / (1 - R) = 61.2 and the width of
a peak 30.0 GHz / 61.2 = 0.49 GHz (asserted). The transmission against the frequency nu measured from a peak is the
Airy function T(nu) = 1 / (1 + F sin^2(pi nu / FSR)) (eq:fpi-airy); the full width at half height of this curve is
0.490 GHz (found numerically, asserted). The lines themselves are taken as much narrower than a peak, so each line
makes the curve T(nu - nu_i) as the etalon is scanned, and two lines add their irradiances (they do not interfere).

(a) Two equal lines, half a width (0.245 GHz) apart and one width (0.49 GHz) apart, nu from -1.2 to 1.2 GHz. Each
line dashed, the sum solid. At half a width the sum has one hump, its largest value 1.60 at the middle; at one width
the middle falls to 1.00 between two peaks of 1.21, a dip of 17 percent (asserted).

(b) The red line of cadmium at 643.8 nm in 0.50 T, seen across the field: the normal Zeeman effect, three lines at
-7.0, 0 and +7.0 GHz (14.0 GHz per tesla times 0.50 T), the middle one twice as strong as each outer one. They carry
1/4, 1/2 and 1/4 of the power of the line with no field, which is drawn dashed at 0 with the height 1. The range,
-16 to 16 GHz, is less than one free spectral range, so the neighbouring orders, 30 GHz away, are off the plot. The
three peaks are 7.0 / 0.49 = 14 widths apart, so they are well apart (asserted: T between them is below 0.01).
"""

import math

import numpy as np

from _e3_09b import C, W, airy
from phb.figlib import figure, style
from phb.figlib import physics as ph

D, R = 5.00e-3, 0.95
FSR = C / (2 * D) / 1e9                      # GHz
FIN = math.pi * math.sqrt(R) / (1 - R)
WID = FSR / FIN
assert round(FSR, 1) == 30.0 and round(4 * R / (1 - R) ** 2) == 1520 and round(FIN, 1) == 61.2
assert round(WID, 2) == 0.49


def T(nu):
    return airy(2 * math.pi * np.asarray(nu, float) / FSR, R)


_x = np.linspace(-1.0, 1.0, 200001)
_half = _x[T(_x) >= 0.5]
FWHM = float(_half[-1] - _half[0])
assert abs(FWHM - WID) < 0.002 and round(FWHM, 2) == 0.49


def pair(nu, sep):
    return T(nu - sep / 2), T(nu + sep / 2)


_nu = np.linspace(-1.2, 1.2, 24001)
_s1 = sum(pair(_nu, WID / 2))
_s2 = sum(pair(_nu, WID))
assert abs(float(_s1.max()) - float(sum(pair(0.0, WID / 2)))) < 1e-9 and round(float(_s1.max()), 2) == 1.60
assert round(float(sum(pair(0.0, WID))), 2) == 1.00 and round(float(_s2.max()), 2) == 1.21
assert round(1 - float(sum(pair(0.0, WID))) / float(_s2.max()), 2) == 0.17
NU_A = np.linspace(-1.2, 1.2, 1201)          # the drawn grids, 0.002 and 0.01 GHz
NU_B = np.linspace(-16, 16, 3201)

SPLIT = 14.0 * 0.50                          # GHz
LINES = ((-SPLIT, 0.25), (0.0, 0.5), (SPLIT, 0.25))
assert SPLIT == 7.0 and round(SPLIT / WID) == 14 and 2 * SPLIT < FSR and FSR - SPLIT > 16


def zeeman(nu):
    return sum(w * T(np.asarray(nu, float) - c) for c, w in LINES)


assert float(zeeman(SPLIT / 2)) < 0.01 and abs(float(zeeman(0.0)) - 0.5) < 0.002

ALT = ("Two panels. (a) Two small graphs of the irradiance against the frequency, from minus 1.2 to 1.2 gigahertz, "
       "for two equal lines through the etalon. Each line is a dashed peak of height 1 and width 0.49 gigahertz. On "
       "the left the lines are half a width apart and their solid sum is one hump of height 1.6. On the right they "
       "are one width apart and the sum has two peaks of height 1.2 with a dip to 1.0 between them. (b) A graph of "
       "the irradiance against the frequency, from minus 16 to 16 gigahertz, for the red line of cadmium in a field "
       "of 0.50 tesla: three thin solid peaks at minus 7, 0 and 7 gigahertz, the middle one of height 0.5 and the "
       "outer ones of height 0.25. A dashed peak of height 1 at 0 is the line with no field.")


@figure("e3-09-resolved", size=(W(1.0), 2.2), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def resolved(a, b):
    # ------------------------------------------------------------------------------------- (a) two equal lines
    for k, (sep, words) in enumerate(((WID / 2, "half a width"), (WID, "one width"))):
        x0 = 2.45 * k
        f = ph.Frame(a, (-1.2, 1.2), (0, 1.7), box=(x0, 0, x0 + 1.75, 1.6))
        f.axes("" if k == 0 else r"\nu", "I" if k == 0 else "", r"\mathrm{GHz}", "", xticks=[-1, 0, 1], yticks=[0, 1],
               grid=False, over=0.15)
        t1, t2 = pair(NU_A, sep)
        f.curve((NU_A, t1), color="ink", width=style.CTRL, dash="dashed")
        f.curve((NU_A, t2), color="ink", width=style.CTRL, dash="dashed")
        f.curve((NU_A, t1 + t2), color="accent", width=style.CURVE)
        a.text(f(0.4, 1.7), words, pos="above", gap=4)
    a.caption = "two equal lines"
    # ------------------------------------------------------------------------------------- (b) the Zeeman triplet
    g = ph.Frame(b, (-16, 16), (0, 1.0), box=(0, 0, 2.6, 1.75))
    g.axes(r"\nu", "I", r"\mathrm{GHz}", "", xticks=[-14, -7, 0, 7, 14], yticks=[0, 0.5, 1], grid=False,
           over=0.15)
    nu = NU_B
    g.curve((nu, T(nu)), color="ink", width=style.CTRL, dash="dashed")
    g.curve((nu, zeeman(nu)), color="accent", width=style.CURVE)
    b.segment(g(-SPLIT, 0.62), g(0.0, 0.62), color="muted", width=style.CONSTR, arrow="<->")
    b.label(g(-2.0, 0.62), r"7.0\ \mathrm{GHz}", pos="above left", gap=2)
    b.label(g(0.0, 1.0), "B = 0", pos="right", gap=4)
    b.label(g(SPLIT, 0.25), r"0.50\ \mathrm{T}", pos="above right", color="accent", gap=3)
    b.caption = r"cadmium, $643.8\ \mathrm{nm}$"
