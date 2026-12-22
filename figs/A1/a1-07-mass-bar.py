"""A1, Chapter 7, fig:str-mass-bar. The mass of four protons against the mass of one helium-4 nucleus, in atomic mass
units, from CODATA 2022 (mohr2025): m_p = 1.007276467 u and m_alpha = 4.001506179 u. Left: the two bars to scale,
where the difference cannot be seen. Right: the ends of the bars from 3.98 to 4.04 u, drawn larger.

The program checks the numbers of the text and the caption: 4 m_p = 4.0291 u, the difference 0.0276 u, the fraction
0.685 percent, and 25.71 MeV.
"""

from phb.figlib import WIDE, figure, style

M_P = 1.007276466621          # u, CODATA 2022
M_ALPHA = 4.001506179127      # u, CODATA 2022
MEV_U = 931.49410242          # MeV per u
D = 4 * M_P - M_ALPHA
assert round(4 * M_P, 4) == 4.0291 and round(M_ALPHA, 4) == 4.0015
assert round(D, 6) == 0.027600 and round(D / (4 * M_P), 5) == 0.00685
assert round(D * MEV_U, 2) == 25.71

ALT = ("Two horizontal bars of almost the same length: the mass of four protons, 4.0291 atomic mass units, above the "
       "mass of one helium-4 nucleus, 4.0015 units. On the left at full scale the two ends line up. On the right the "
       "ends from 3.98 to 4.04 units are drawn larger, and the helium bar stops short by 0.0276 units, 0.7 percent.")

H = 0.32                          # the height of a bar
Y = (1.2, 0.5)                    # the centres of the bars
LONG = 2.0                        # the drawn length of 4.0 u at full scale
X0, X1 = 3.98, 4.04               # the window of the zoom, in u
ZX, ZW = 3.0, 2.6                 # where the zoom starts in the drawing, and its width


def zoom(m: float) -> float:
    return ZX + (m - X0) / (X1 - X0) * ZW


@figure("a1-07-mass-bar", size=(WIDE, 1.55), alt=ALT)
def mass_bar(c):
    for y, m in zip(Y, (4 * M_P, M_ALPHA)):
        c.region([(0, y - H / 2), (LONG * m / 4, y - H / 2), (LONG * m / 4, y + H / 2), (0, y + H / 2)],
                 color="accent" if y == Y[0] else "muted", k=0.5, edge="ink")
        c.region([(ZX, y - H / 2), (zoom(m), y - H / 2), (zoom(m), y + H / 2), (ZX, y + H / 2)],
                 color="accent" if y == Y[0] else "muted", k=0.5, edge="ink")
    c.text((0.05, Y[0]), "four protons", pos="right", gap=0)
    c.text((0.05, Y[1]), "helium-4 nucleus", pos="right", gap=0)
    # the cut at the left end of the zoom
    for y in Y:
        c.path([(ZX - 0.06, y - H / 2 - 0.06), (ZX + 0.06, y + H / 2 + 0.06)], color="ink", width=style.CTRL)
    c.label((zoom(4 * M_P), Y[0] + H / 2), r"4.0291\ \mathrm{u}", pos="above", gap=2.0)
    c.label((zoom(M_ALPHA), Y[1] - H / 2), r"4.0015\ \mathrm{u}", pos="below", gap=2.0)
    xa, xb = zoom(M_ALPHA), zoom(4 * M_P)
    c.path([(xa, Y[1] + H / 2), (xa, Y[0] - H / 2)], color="muted", width=style.CTRL, dash="dashed")
    c.arrow((xa, (Y[0] + Y[1]) / 2), (xb, (Y[0] + Y[1]) / 2), color="accent", width=style.VECTOR)
    c.label((xb, (Y[0] + Y[1]) / 2), r"0.0276\ \mathrm{u}", pos="right", color="accent", gap=2.0)
    c.text((LONG / 2, 0.0), "to scale", pos="below", color="mutedtext")
    c.text((ZX + ZW / 2, 0.0), "the ends, drawn larger", pos="below", color="mutedtext")
