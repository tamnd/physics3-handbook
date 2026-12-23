"""T1, Chapter 10, fig:fre-opening. An alkaline AA cell cut open, and where the energy of its reaction goes.

Zn + 2 MnO2 -> ZnO + Mn2O3 at 298.15 K has a reaction enthalpy of -269.5 kJ/mol (Robie and Hemingway 1995). A flat AA
cell has passed 2.6 Ah, 0.0485 mol of zinc at two electrons each: 3.17 g of zinc and 13.1 kJ. At a mean of 1.2 V its
electrical work is 11.2 kJ, and 1.8 kJ warm the cell. The bands are drawn to one scale. The cell is a drawing with the
outline 14.5 mm by 50.5 mm; the layers are not to scale. Asserted: all the numbers.
"""

from _t1_10 import GREY, PALE, SOFT, band, rect

from phb.figlib import FULL, figure, style, tint

FARADAY = 96485.0
MOL = 2.6 * 3600 / (2 * FARADAY)
HEAT, WORK = 269.5 * MOL, 2.6 * 3.6 * 1.2
assert round(MOL, 4) == 0.0485 and round(65.38 * MOL, 1) == 3.2
assert round(HEAT) == 13 and round(WORK) == 11 and round(HEAT - WORK) == 2

ALT = ("On the left an AA cell cut open from top to bottom. A steel can holds a black ring of manganese dioxide, and "
       "inside the ring, behind a thin separator, a gel with zinc powder. A pin of brass stands in the gel. The plus "
       "sign is at the top and the minus sign at the bottom. On the right a wide band of 13 kilojoules leaves the "
       "reaction and splits in two: 11 kilojoules go to a lamp as work, and a thin band of 2 kilojoules goes down as "
       "heat that warms the cell.")

W, H = 0.62, 1.80                  # inches; the cell has 14.5 mm by 50.5 mm
K = 0.045                          # inches for a kilojoule


@figure("t1-10-opening", size=(FULL, 2.3), alt=ALT)
def opening(c):
    m = W / 2
    rect(c, 0, 0, W, H, tint("muted", 0.55), width=style.VECTOR)
    rect(c, m - 0.1, H, m + 0.1, H + 0.09, tint("muted", 0.55), width=style.VECTOR)
    rect(c, 0.04, 0.1, W - 0.04, H - 0.07, tint("ink", 0.3), color=None)
    rect(c, 0.17, 0.1, W - 0.17, H - 0.2, "white", width=style.CTRL)
    rect(c, 0.19, 0.12, W - 0.19, H - 0.22, SOFT, color=None)
    rect(c, m - 0.02, 0.0, m + 0.02, H - 0.55, "white", width=style.CTRL)
    c.label((m, H + 0.1), "+", pos="above", gap=2)
    c.label((m, -0.02), "-", pos="below", gap=3)
    for y, x, words in ((H - 0.02, W - 0.01, "steel can"), (1.32, W - 0.09, "manganese dioxide"),
                        (0.85, W - 0.24, "zinc in a gel"), (0.38, m, "brass pin")):
        c.path([(x, y), (W + 0.18, y)], color="ink", width=style.CONSTR)
        c.point((x, y), r=0.9, color="ink")
        c.text((W + 0.18, y), words, pos="right", gap=2, size="footnotesize")
    # the energy
    x0, x1, x2 = 2.75, 3.35, 4.2
    top = 1.45
    a, b = K * WORK, K * (HEAT - WORK)
    rect(c, x0, top - a - b, x1, top, SOFT, color=None)
    band(c, (x1, top - a / 2), (x2, top - a / 2), a, SOFT, head=0.16)
    y = top - a - b
    c.polygon([(x1, y), (x1, y + b), (x1 + 0.32, y + b), (x1 + 0.32, y - 0.35), (x1 + 0.32 + 0.05, y - 0.35),
               (x1 + 0.32 - b / 2, y - 0.47), (x1 + 0.32 - b - 0.05, y - 0.35), (x1 + 0.32 - b, y - 0.35),
               (x1 + 0.32 - b, y)], fill=GREY, color=None)
    c.label((x0 + 0.32, top - (a + b) / 2), r"13\,\mathrm{kJ}", pos="center")
    c.text((x0 + 0.32, top), "reaction", pos="above", gap=3)
    c.label((x1 + 0.38, top - a / 2), r"11\,\mathrm{kJ}", pos="center")
    c.text((x1 + 0.38, top), "work", pos="above", gap=3)
    c.label((x1 + 0.36, y - 0.18), r"2\,\mathrm{kJ}", pos="right", gap=3)
    c.text((x1 + 0.28, y - 0.48), "heat in the cell", pos="below", gap=3)
    c.circle((x2 + 0.23, top - a / 2), 0.19, color="ink", width=style.CURVE, fill=PALE)
    d = 0.19 * 0.7071
    for s in (1, -1):
        c.path([(x2 + 0.23 - d, top - a / 2 - s * d), (x2 + 0.23 + d, top - a / 2 + s * d)], color="ink",
               width=style.VECTOR)
