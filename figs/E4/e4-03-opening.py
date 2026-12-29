"""E4, Chapter 3, fig:fim-opening. Two sheets of foil in air, in oil and in water, at 9 V, and the charge they hold.

The sheets are 15 cm square (A = 0.0225 m^2) and d = 2 mm apart, so C0 = eps0 A/d = 99.6 pF, and at 9 V they hold
Q = eps_r C0 V: 0.896 nC in air (eps_r = 1), 2.69 nC in cooking oil (eps_r = 3) and 69.9 nC in pure water
(eps_r = 78), which the text rounds to 0.90, 2.7 and 70 nC. Asserted.
(a) The three capacitors from the side, not to scale (the gap is drawn wide), one row each: air at the top, oil, water
at the bottom. The charge of the upper sheet is drawn as plus signs, one for each 0.3 nC: 3 for air and 9 for oil,
each spread evenly along the sheet. Water needs 233 signs (70/0.3), 26 rows of the 9 of oil: three rows are drawn and
the pile is cut by a break mark (a zigzag), with the count beside it.
(b) The three charges as dots on a log scale of Q from 0.1 to 100 nC, each dot at the height of its row of (a), with
the value above it and the factor eps_r = 1, 3 and 78 at the right.
"""

import math

from _e4_03a import EPS0, plus
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

A, D, V = 0.15 ** 2, 2e-3, 9.0
C0 = EPS0 * A / D
MEDIA = [("air", 1.0, None), ("oil", 3.0, tint("muted", 0.72)), ("water", 78.0, tint("muted", 0.86))]
Q = [er * C0 * V for _, er, _ in MEDIA]
SIGN = 0.3e-9
NSIGN = [round(q / SIGN) for q in Q]
assert abs(C0 - 99.6e-12) < 0.05e-12
assert abs(Q[0] - 0.90e-9) < 0.005e-9 and abs(Q[1] - 2.7e-9) < 0.02e-9 and abs(Q[2] - 70e-9) < 0.5e-9
assert NSIGN == [3, 9, 233] and abs(Q[0] / SIGN - 3) < 0.02 and abs(Q[1] / SIGN - 9) < 0.05
SHOWN = ["0.90", "2.7", "70"]
assert all(abs(float(t) - q * 1e9) / q / 1e9 < 0.01 for t, q in zip(SHOWN, Q))
LAYERS = math.ceil(NSIGN[2] / 9)
assert LAYERS == 26

L, G = 3.0, 0.36                 # the length of a sheet and the gap, in units of the drawing
ROWS = [2.25, 1.13, 0.0]         # the lower sheet of each row
S = 0.065                        # the half size of a plus sign
VIEW_Y = (-0.8, 2.95)

ALT = ("(a) Three capacitors seen from the side, one above the other, each two horizontal sheets of the same length "
       "with a gap between them: in air at the top, in oil in the middle and in water at the bottom, the oil and the "
       "water shaded. Plus signs on the upper sheet count the charge, one for each 0.3 nanocoulomb: three spread "
       "along the sheet in air and nine in oil. In water three rows of nine are piled on the sheet and cut off by a "
       "zigzag break mark, with the note that 233 signs would be needed. Each capacitor is marked 9 volts. (b) A "
       "log scale of the charge from 0.1 to 100 nanocoulombs, with one dot for each capacitor at the height of its "
       "row: 0.90 nanocoulomb for air, 2.7 for oil and 70 for water, with the factors 1, 3 and 78 at the right.")


@figure("e4-03-opening", size=(FULL, 2.45), panels=2, ratios=(4.75, 3.65), alt=ALT)
def opening(a, b):
    a.view(-0.95, 3.8, *VIEW_Y)
    for (name, er, fill), y0, n in zip(MEDIA, ROWS, NSIGN):
        y1 = y0 + G
        if fill:
            a.polygon([(0, y0), (L, y0), (L, y1), (0, y1)], fill=fill, color=None, layer=0)
        a.segment((0, y0), (L, y0), color="ink", width=style.CURVE)
        a.segment((0, y1), (L, y1), color="ink", width=style.CURVE)
        a.text((-0.12, y0 + G / 2), name, pos="left")
        a.label((L / 2, y0 + G / 2), f"\\varepsilon_\\mathrm{{r}} = {er:g}", pos="center", size="footnotesize")
        a.text((L + 0.1, y0 + G / 2), "9 V", pos="right", size="footnotesize")
        per = min(n, 9)
        for k in range(min(LAYERS, 3) if n > 9 else 1):
            for i in range(per):
                plus(a, ((i + 0.5) * L / per, y1 + 0.13 + 0.16 * k), S)
    # the break mark over the pile of the water row
    yb = ROWS[2] + G + 0.13 + 0.16 * 2 + 0.16
    zig = [(-0.08 + 0.105 * i, yb + (0.045 if i % 2 else -0.045)) for i in range(31)]
    a.path(zig, color="ink", width=style.CTRL)
    a.text((L + 0.1, yb - 0.05), "233 signs", pos="right", size="footnotesize")
    a.caption = "one plus sign for each 0.3 nC"

    b.view(-0.35, 3.3, *VIEW_Y)
    f = ph.Frame(b, (-1.0, 2.0), (0.0, 1.0), box=(0.0, -0.35, 2.55, 0.65))
    xt = [-1, 0, 1, 2]
    b.segment(f(-1.0, 0.0), f(2.0, 0.0) + (0.2, 0), color="ink", width=style.AXIS, arrow="->")
    for t, lab in zip(xt, ["0.1", "1", "10", "100"]):
        b.tick(f(t, 0.0), (0, 1))
        b.label(f(t, 0.0), lab, pos="below", size="footnotesize", gap=2.6, tick=True)
    b.label(f(2.0, 0.0) + (0.2, 0), "Q\\;(\\mathrm{nC})", pos="right", gap=3)
    for (name, er, _), y0, q, shown in zip(MEDIA, ROWS, Q, SHOWN):
        y = y0 + G / 2
        b.segment((f(-1.0, 0)[0], y), (f(2.0, 0)[0], y), color="light", width=style.GRID)
        x = f(math.log10(q * 1e9), 0)[0]
        b.point((x, y), color="accent", r=2.3)
        b.label((x, y), f"{shown}\\ \\mathrm{{nC}}", pos="above", size="footnotesize", gap=3.5)
        b.label((f(2.0, 0)[0] + 0.25, y), f"\\times {er:g}", pos="right", size="footnotesize")
    b.caption = "the charge on a log scale"
