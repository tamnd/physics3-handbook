"""E3, Chapter 12, fig:grt-lamp-lines. The lines of four lamps from 380 to 700 nm in air, and three close pairs.

The lines come from the NIST tables in data/ [kramida2026], read by lamp() of _e3_12: hydrogen, the seven Balmer
lines of Q1/nist-h-lines in the range (H alpha 656.279, H beta 486.135, ..., 383.540 nm); helium, the six He I lines
of A1/nist-lines (587.562 and 667.815 among them); sodium, the two D lines 588.995 and 589.592 nm of A1/nist-lines;
mercury, the ten Hg I lines of Q1/nist-hg-lines (intensity 300 or more). Four rows share one wavelength axis, 380 to
700 nm across 10 units. In each row a line is a vertical stick coloured by wl_hex of _e3_12, of height
0.75 max(I/I_max, 0.06), where I is the NIST intensity and I_max the largest in that lamp within the range: the
intensities are relative within each lamp only. The floor 0.06 keeps the faint lines visible (it lifts the mercury
lines of 300 to 600, and H 383.540 and 397.008 sit on it at 30000/500000 = 0.06).
Below the rows, three insets, each a window 4 nm wide with two curves normalised to a peak of 1 and drawn to 0.62 of
the height of the box (the top of the box keeps the key of the two widths, in the mercury inset; the name of each pair
stands above its box): the sum of Gaussian lines (gauss_line of _e3_12) of full width 1 nm at half height (dashed) and
of 0.25 nm (solid). The pairs and their weights: the yellow pair of mercury, 576.961 and 579.067 nm, weights 1000 and
900 as NIST lists them (580.378, weaker, is left out); the D lines, 588.995 and 589.592 nm, weights 2 and 1; the
helium line 587.562 nm beside D2, equal weights, as two lamps seen at once. Asserted, on a grid of step 0.0005 nm:
with lines 1 nm wide the mercury pair has two peaks and falls to 0.09 between them, the D lines give one peak (at
589.13 nm), and He + D2 has two peaks and falls to 0.48 between them; with lines 0.25 nm wide all three pairs have two
peaks (the D lines fall to 0.03 between them, the other two to 0).
"""

import math

import numpy as np

from _e3_12 import W, gauss_line, lamp, maxima, wl_hex
from phb.figlib import figure, style

LO, HI, X1 = 380.0, 700.0, 10.0
ROWS = (("hydrogen", "H"), ("helium", "He"), ("sodium", "Na"), ("mercury", "Hg"))
ROW_H, ROW_STEP, FLOOR = 0.75, 0.95, 0.06
LINES = {k: lamp(k) for _, k in ROWS}
assert [len(LINES[k]) for _, k in ROWS] == [7, 6, 2, 10]
assert round(dict(LINES["H"]).get(656.279, 0)) == 500000 and dict(LINES["He"])[587.5621] == 500

PAIRS = (("Hg", ((576.961, 1000.0), (579.067, 900.0)), 578.0),
         ("Na D", ((588.995095, 2.0), (589.592424, 1.0)), 589.3),
         ("He + D2", ((587.5621, 1.0), (588.995095, 1.0)), 588.3))
WIDE, NARROW, HALF = 1.0, 0.25, 2.0


def pair_sum(lines, fwhm, lam):
    y = sum(a * gauss_line(lam, l0, fwhm) for l0, a in lines)
    return y / y.max()


def peaks(lines, fwhm):
    lam = np.arange(lines[0][0] - 2.0, lines[1][0] + 2.0, 0.0005)
    y = pair_sum(lines, fwhm, lam)
    inner = (lam > lines[0][0]) & (lam < lines[1][0])
    return [round(float(lam[i]), 2) for i in maxima(y)], float(y[inner].min())


_p = {name: (peaks(ls, WIDE), peaks(ls, NARROW)) for name, ls, _ in PAIRS}
assert len(_p["Hg"][0][0]) == 2 and round(_p["Hg"][0][1], 2) == 0.09
assert _p["Na D"][0][0] == [589.13]
assert len(_p["He + D2"][0][0]) == 2 and round(_p["He + D2"][0][1], 2) == 0.48
assert all(len(_p[n][1][0]) == 2 for n in _p) and round(_p["Na D"][1][1], 2) == 0.03
assert _p["Hg"][1][1] < 0.005 and _p["He + D2"][1][1] < 0.005
assert round(579.067 - 576.961, 3) == 2.106 and round(588.995095 - 587.5621, 3) == 1.433


def x_of(lam):
    return (lam - LO) / (HI - LO) * X1


INSETS = ((0.4, 3.2), (3.6, 6.4), (6.8, 9.6))
IN_Y0, IN_Y1, IN_K = -2.45, -0.95, 0.62

ALT = ("Four rows of coloured vertical sticks along one wavelength axis from 380 to 700 nanometres, one row for each "
       "lamp. Hydrogen: a tall red stick at 656, a blue green one at 486, and shorter violet ones further left. "
       "Helium: a tall yellow stick at 588 and a tall violet one at 389, with shorter ones in the blue, the green and "
       "the red. Sodium: the two D lines at 589, a tall one and one half as tall, side by side and nearly one at "
       "this scale. Mercury: tall violet "
       "sticks at 405 and 436, a green one at 546, and short yellow, orange and red ones. Below, three small graphs, "
       "each 4 nanometres wide, show a close pair recorded with lines 1 nanometre wide (dashed) and 0.25 nanometres "
       "wide (solid). The yellow pair of mercury shows two peaks with both. The D lines of sodium show one peak with "
       "the wide lines and two with the narrow ones. The helium line beside D2 shows two peaks with both, the wide "
       "lines dipping to about half between them.")


@figure("e3-12-lamp-lines", size=(W(1.0), 2.9), alt=ALT)
def lamp_lines(c):
    # the four rows of sticks
    for i, (word, key) in enumerate(ROWS):
        y0 = (len(ROWS) - 1 - i) * ROW_STEP
        c.path([(0.0, y0), (X1, y0)], color="ink", width=style.AXIS)
        top = max(v for _, v in LINES[key])
        for lam, v in LINES[key]:
            h = ROW_H * max(v / top, FLOOR)
            c.segment((x_of(lam), y0), (x_of(lam), y0 + h), color=wl_hex(lam), width=1.0)
        c.text((-0.15, y0 + 0.25), word, pos="left", gap=2)
    # the wavelength axis under the mercury row
    for lam in range(400, 701, 50):
        c.tick((x_of(lam), 0.0), (0, 1))
        c.label((x_of(lam), 0.0), str(lam), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((X1 + 0.05, 0.0), r"\lambda\;(\mathrm{nm})", pos="right", gap=2)

    # the three insets
    for (name, lines, mid), (bx0, bx1) in zip(PAIRS, INSETS, strict=True):
        lam = np.linspace(mid - HALF, mid + HALF, 801)

        def p(lv, yv, bx0=bx0, bx1=bx1, mid=mid):
            return (bx0 + (lv - (mid - HALF)) / (2 * HALF) * (bx1 - bx0), IN_Y0 + 0.08 + IN_K * yv * (IN_Y1 - IN_Y0))

        c.polygon([(bx0, IN_Y0), (bx1, IN_Y0), (bx1, IN_Y1), (bx0, IN_Y1)], color="ink", width=style.AXIS)
        wide = [p(lv, yv) for lv, yv in zip(lam, pair_sum(lines, WIDE, lam), strict=True)]
        narrow = [p(lv, yv) for lv, yv in zip(lam, pair_sum(lines, NARROW, lam), strict=True)]
        c.path(wide, color="ink", width=style.VECTOR, dash="dashed")
        c.path(narrow, color="accent", width=style.CURVE)
        for t in range(math.ceil(mid - HALF), math.floor(mid + HALF) + 1):
            c.tick(p(t, 0.0) - np.array([0.0, 0.08]), (0, 1))
            c.label(p(t, 0.0) - np.array([0.0, 0.08]), str(t), pos="below", size="footnotesize", gap=2.6,
                    tick=True)
        c.text((bx0, IN_Y1), name, pos="above right", gap=2)
    # the two widths, once, in the mercury inset
    bx0, bx1 = INSETS[0]
    yl = IN_Y1 - 0.22
    c.segment((bx0 + 0.1, yl), (bx0 + 0.4, yl), color="ink", width=style.VECTOR, dash="dashed")
    c.text((bx0 + 0.45, yl), "1 nm", pos="right", gap=1)
    c.segment((bx0 + 1.3, yl), (bx0 + 1.6, yl), color="accent", width=style.CURVE)
    c.text((bx0 + 1.65, yl), "0.25 nm", pos="right", gap=1)
