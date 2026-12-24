"""A1, Chapter 12, exr:bbg-lyman. A wavelength axis from 0.1 to 10 micrometres (log scale), with two strips: the
rest wavelengths of Lyman alpha, 121.6 nm, and H alpha, 656.3 nm (the n = 2 to 1 and n = 3 to 2 lines of hydrogen,
chapter A1.3; Lyman alpha in vacuum, H alpha in air, from the NIST Atomic Spectra Database, kramida2026), and the
observed Lyman alpha of a distant galaxy at 1580 nm. The bands: ultraviolet below 0.38 um, visible to 0.75 um,
infrared beyond. The exercise asks for z and for the observed H alpha, so the figure leaves them out; the program
checks that the observed H alpha, (1 + z) 656.3 nm, falls on the axis so that the reader can find it there.
"""

import math

from phb.figlib import WIDE, figure, style, tint

LYA, HA, LYA_OBS = 0.1216, 0.6563, 1.580       # um
UV, IR = 0.38, 0.75                            # um, the edges of the visible band
Z = LYA_OBS / LYA - 1
HA_OBS = (1 + Z) * HA
X0, X1 = -1.0, 1.0                             # log10 of the ends of the axis (um)
SCALE = 4.4                                    # drawing units per decade

assert abs(Z - 11.99) < 0.01 and 0.75 < LYA_OBS < 10 and 0.1 < LYA < UV < HA < IR and IR < HA_OBS < 10

ALT = ("A wavelength axis on a log scale from 0.1 to 10 micrometres, shaded into three bands: ultraviolet, visible "
       "and infrared. On a lower strip marked rest, two lines: Lyman alpha at 121.6 nanometres in the ultraviolet "
       "and H alpha at 656.3 nanometres in the visible. On an upper strip marked observed, one line: Lyman alpha "
       "at 1580 nanometres in the infrared.")


def X(w: float) -> float:
    return SCALE * (math.log10(w) - X0)


@figure("a1-12-exr-lyman", size=(WIDE, 1.6), alt=ALT)
def exr_lyman(c):
    rest, obs, h = 0.0, 0.8, 0.6
    for w0, w1, k, name in ((0.1, UV, 0.93, "ultraviolet"), (UV, IR, 0.84, "visible"), (IR, 10.0, 0.93, "infrared")):
        for y in (rest, obs):
            c.path([(X(w0), y), (X(w1), y), (X(w1), y + h), (X(w0), y + h)], color=None, closed=True,
                   fill=tint("ink", k))
        c.text(((X(w0) + X(w1)) / 2, obs + h), name, pos="above", gap=2)
    c.path([(X(0.1), rest), (X(10), rest)], color="ink", width=style.AXIS, arrow="->")
    for w, s in ((0.1, "0.1"), (1.0, "1"), (10.0, "10")):
        c.tick((X(w), rest), (0, 1), length=4)
        c.label((X(w), rest), s, pos="below", size="footnotesize", gap=2.6, tick=True)
    for w in (0.2, 0.3, 0.4, 0.5, 2, 3, 4, 5):
        c.tick((X(w), rest), (0, 1), length=2.5)
    c.label((X(10), rest), r"\lambda\;(\mu\mathrm{m})", pos="right", gap=6)
    for w, s, y in ((LYA, r"Ly$\alpha$, 121.6 nm", rest), (HA, r"H$\alpha$, 656.3 nm", rest),
                    (LYA_OBS, r"Ly$\alpha$, 1580 nm", obs)):
        c.path([(X(w), y + 0.04), (X(w), y + h - 0.06)], color="accent", width=style.CURVE)
        c.text((X(w), y + h / 2), s, pos="right", gap=3, color="accent")
    c.text((X(0.1), rest + h / 2), "rest", pos="left", gap=4)
    c.text((X(0.1), obs + h / 2), "observed", pos="left", gap=4)
