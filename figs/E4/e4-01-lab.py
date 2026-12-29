"""E4, Chapter 1, fig:bnd-lab. A tin in a tray of tap water.

(a) The set-up from above, in metres: the tray 0.36 m by 0.30 m (ink), the foils at its two short ends (accent),
joined by two leads to the headphone output below the tray; the tin of radius 36.5 mm at the centre; the probe of
two pins 5 mm apart on the axis, joined to the meter above the tray. The dots are the places of the probe in steps
6 and 7, at d = 5, 7.5, 10, 15, 20, 30, 40, 60, 80 mm from the surface: on the axis in front of the bare tin (ink)
and on the line across at the side of the taped tin (accent).
(b) The simulated readings of the table of sec:bnd-can-lab, E/E0 = R/R0 with R0 = 12.48 mV, against a^2/s^2: the
bare tin (ink dots) and the taped tin (accent dots), their least-squares lines, the line 1 + a^2/s^2 of open water
(dashed) and the computed tray (thin lines, bare 1.0419 + 1.0200 x, taped 0.9867 + 0.9488 x). Asserted: a^2/s^2 of
the table to 0.0005, and the fits c0 = 1.0401, c1 = 1.0289 (bare) and c0 = 0.9923, c1 = 0.9346 (taped) to 0.0005.
"""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

A, R0 = 36.5, 12.48
D = [5, 7.5, 10, 15, 20, 30, 40, 60, 80]
X = [0.774, 0.688, 0.616, 0.502, 0.417, 0.301, 0.228, 0.143, 0.098]
BARE = [23.0, 22.0, 20.7, 19.4, 18.2, 16.8, 15.9, 14.8, 14.4]
TAPED = [21.4, 20.4, 19.7, 18.2, 17.2, 15.8, 15.0, 14.1, 13.6]
TRAY = {"bare": (1.0419, 1.0200), "taped": (0.9867, 0.9488)}

for d, x in zip(D, X):
    assert abs(A * A / (A + d) ** 2 - x) < 0.0005


def fit(xs, ys):
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    c1 = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return my - c1 * mx, c1


XS = [A * A / (A + d) ** 2 for d in D]
YB = [r / R0 for r in BARE]
YT = [r / R0 for r in TAPED]
FB, FT = fit(XS, YB), fit(XS, YT)
assert abs(FB[0] - 1.0401) < 0.0005 and abs(FB[1] - 1.0289) < 0.0005
assert abs(FT[0] - 0.9923) < 0.0005 and abs(FT[1] - 0.9346) < 0.0005

LT, WT, AM = 0.36, 0.30, A / 1000

ALT = ("(a) The set-up from above. A rectangular tray with accent foils at its two short ends; two leads run from "
       "the foils to a box marked headphone output below the tray. A dark disc, the tin, stands at the centre. A "
       "row of ink dots runs along the axis to the left of the tin, and a row of accent dots runs up from its top "
       "edge; a small probe of two pins sits on the axis, with leads to a box marked meter above the tray. (b) The "
       "field in units of E0 against a squared over s squared from 0 to 1. Ink dots for the bare tin and accent "
       "dots for the taped tin each lie close to a straight line; the ink line reaches 2.07 at 1 and the accent "
       "line 1.93. The dashed line of open water runs from 1 to 2 between them, and two thin lines of the computed "
       "tray lie close to the fitted lines.")


def box(c, x0, y0, x1, y1, words):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint("ink", 0.92), color="ink", width=style.VECTOR)
    c.text(((x0 + x1) / 2, (y0 + y1) / 2), words, pos="center", size="footnotesize")


@figure("e4-01-lab", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def lab(a, b):
    a.view(-0.21, 0.21, -0.25, 0.23)
    a.polygon([(-LT / 2, -WT / 2), (LT / 2, -WT / 2), (LT / 2, WT / 2), (-LT / 2, WT / 2)],
              fill=tint("ink", 0.96), color="ink", width=style.CURVE)
    for x in (-LT / 2, LT / 2):
        a.segment((x, -WT / 2 + 0.01), (x, WT / 2 - 0.01), color="accent", width=style.CURVE * 2.5)
    box(a, -0.13, -0.235, 0.13, -0.19, "headphone output")
    a.path([(-LT / 2, -0.10), (-0.20, -0.10), (-0.20, -0.2125), (-0.13, -0.2125)], color="ink", width=style.VECTOR)
    a.path([(LT / 2, -0.10), (0.20, -0.10), (0.20, -0.2125), (0.13, -0.2125)], color="ink", width=style.VECTOR)
    a.circle((0, 0), AM, color="ink", width=style.CURVE, fill=tint("ink", 0.6))
    for d in D:
        s = AM + d / 1000
        a.point((-s, 0.0), color="ink", r=1.0)
        a.point((0.0, s), color="accent", r=1.0)
    px = -AM - 0.10
    for x in (px - 0.0025, px + 0.0025):
        a.point((x, -0.025), color="ink", r=1.2)
    box(a, -0.17, 0.185, -0.05, 0.225, "meter")
    a.path([(px - 0.0025, -0.025), (px - 0.0025, 0.12), (-0.13, 0.185)], color="ink", width=style.GRID)
    a.path([(px + 0.0025, -0.025), (px + 0.0025, 0.12), (-0.09, 0.185)], color="ink", width=style.GRID)
    a.text((0.11, -0.06), "probe", pos="center", size="footnotesize")
    a.arrow((0.085, -0.055), (px + 0.008, -0.027), color="muted", width=style.GRID)
    a.caption = "the set-up"

    f = ph.Frame(b, (0.0, 1.0), (1.0, 2.1), box=(0, 0, 2.5, 2.0))
    f.axes("a^2/s^2", "E/E_0", "", "", xticks=[0, 0.25, 0.5, 0.75, 1.0], yticks=[1.0, 1.25, 1.5, 1.75, 2.0],
           xticklabels=["0", "0.25", "0.5", "0.75", "1"], yticklabels=["1", "1.25", "1.5", "1.75", "2"], grid=False)
    f.curve(lambda x: 1 + x, color="ink", dash="dashed")
    for (c0, c1), col in ((TRAY["bare"], "ink"), (TRAY["taped"], "accent")):
        f.curve(lambda x, c0=c0, c1=c1: c0 + c1 * x, color=col, width=style.GRID)
    for (c0, c1), ys, col in ((FB, YB, "ink"), (FT, YT, "accent")):
        f.curve(lambda x, c0=c0, c1=c1: c0 + c1 * x, color=col)
        for x, y in zip(XS, ys):
            f.point(x, y, color=col)
    b.label(f(0.62, FB[0] + FB[1] * 0.62), "\\text{bare}", pos="above left", size="footnotesize")
    b.label(f(0.62, FT[0] + FT[1] * 0.62), "\\text{taped}", pos="below right", color="accent", size="footnotesize")
    b.caption = "the readings"
