"""E3, Chapter 1, fig:lit-visible. The visible band: vacuum wavelengths from 380 nm to 750 nm.

The usual names of the colours and their rough limits (violet 380-450, blue 450-495, green 495-570, yellow 570-590,
orange 590-620, red 620-750 nm). The frequencies nu = c/lam are marked above: 789 THz at 380 nm and 400 THz at 750 nm
(asserted). The pointer of fig:lit-opening, 650 nm, is marked. Eyes differ, and the edges of the band are soft.
"""

from _e3_01 import C
from phb.figlib import FULL, figure, style

BANDS = [(380, 450, "violet"), (450, 495, "blue"), (495, 570, "green"), (570, 590, "yellow"), (590, 620, "orange"),
         (620, 750, "red")]
assert round(C / 380e-9 / 1e12) == 789 and round(C / 750e-9 / 1e12) == 400
FREQS = [750, 700, 600, 500, 400]                   # THz
K = 0.02                                            # drawing units per nanometre

ALT = ("A horizontal band from 380 to 750 nanometres, cut into six parts named violet, blue, green, yellow, orange and "
       "red, with ultraviolet beyond the left end and infrared beyond the right end. A scale of wavelength runs below "
       "it and a scale of frequency above it, from 789 terahertz on the left to 400 terahertz on the right. An arrow "
       "marks 650 nanometres, the red of a laser pointer.")


@figure("e3-01-visible", size=(FULL - 0.1, 1.3), alt=ALT)
def visible(c):
    c.view(5.6, 16.4, -1.2, 1.25)
    for i, (l0, l1, name) in enumerate(BANDS):
        c.polygon([(l0 * K, 0.0), (l1 * K, 0.0), (l1 * K, 0.5), (l0 * K, 0.5)],
                  fill="light" if i % 2 == 0 else "white", color="ink", width=style.CTRL)
        ym = -0.55 if name in ("yellow", "orange") else 0.25
        if name == "yellow":
            c.segment(((l0 + l1) / 2 * K, 0.0), ((l0 + l1) / 2 * K - 0.2, -0.45), color="muted", width=style.CONSTR)
            c.text(((l0 + l1) / 2 * K - 0.2, -0.45), name, pos="below")
        elif name == "orange":
            c.segment(((l0 + l1) / 2 * K, 0.0), ((l0 + l1) / 2 * K + 0.3, -0.45), color="muted", width=style.CONSTR)
            c.text(((l0 + l1) / 2 * K + 0.3, -0.45), name, pos="below")
        else:
            c.text(((l0 + l1) / 2 * K, ym), name, pos="center")
    for lam in (400, 500, 600, 700):
        c.tick((lam * K, 0.0), (0, 1))
        c.label((lam * K, 0.0), f"{lam}", pos="below", size="footnotesize", tick=True)
    c.label((750 * K, -0.05), r"\lambda\;(\mathrm{nm})", pos="below right")
    for nu in FREQS:
        x = C / (nu * 1e12) * 1e9 * K
        c.tick((x, 0.5), (0, 1))
        c.label((x, 0.5), f"{nu}", pos="above", size="footnotesize", tick=True)
    c.label((750 * K + 0.3, 0.55), r"\nu\;(\mathrm{THz})", pos="above right")
    c.text((370 * K, 0.25), "ultraviolet", pos="left")
    c.text((760 * K, 0.25), "infrared", pos="right")
    c.arrow((650 * K, -0.75), (650 * K, -0.05), color="accent", width=style.VECTOR)
    c.text((650 * K, -0.75), "pointer, 650 nm", pos="below", color="accent")
