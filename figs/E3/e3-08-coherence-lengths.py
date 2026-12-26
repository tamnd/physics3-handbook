"""E3, Chapter 8, fig:coh-lengths. The coherence lengths of tbl:coh-sources on a log scale from 1 um to 1 km, each
step a factor 10, with a second scale above of the width Delta nu = c / l_c in hertz at the same places.

The sources and their coherence lengths, as the table rounds them (and as they follow from its widths, asserted):
- sunlight, filament lamp: 400 to 700 nm, 300 nm wide: lambda^2 / Delta lambda = 550^2 / 300 nm = 1.01 um, so 1 um;
- white LED: 450 to 700 nm, 200 nm wide: 575^2 / 200 nm = 1.65 um, so 2 um;
- red LED: 630 nm, 20 nm wide: 630^2 / 20 nm = 19.8 um, so 20 um;
- green filter on white light: 530 nm, 10 nm wide: 530^2 / 10 nm = 28.1 um, so 28 um;
- laser pointer: 650 nm, 0.5 nm wide: 650^2 / 0.5 nm = 0.845 mm, so 0.8 mm;
- sodium lamp, one line: 1.6 GHz wide, a Lorentzian: 0.318 c / Delta nu = 5.96 cm, so 6 cm;
- helium-neon laser, one mode: 1 MHz wide: c / Delta nu = 300 m.
Each source is a dot on the lower scale at its rounded length, with a label staggered in height (leader lines) so
that no two labels meet.

The upper scale marks Delta nu = c / l with c = 2.998e8 m/s: 10^14 Hz sits at l = 3.0 um, ..., 10^6 Hz at
l = 300 m. For a flat spectrum the two scales agree exactly; for the sodium line (a Lorentzian) the dot at 6 cm
reads 5 GHz on the upper scale against its width of 1.6 GHz, the factor 0.318 of tbl:coh-tau-c.
"""

import math

from _e3_07 import W
from phb.figlib import figure, style

C = 2.998e8
D = 0.5                     # the drawn length of a factor 10
YT = 1.6                   # the height of the upper scale


def X(length):
    """The drawn place of a length in metres: 0 at 1 um."""
    return D * (math.log10(length) + 6)


SOURCES = [  # name, length (m), height of the label, side of the label. A leader rises from each dot to its label;
    # the heights fall from left to right so that no leader crosses a label to its left
    ("sunlight", 1e-6, 1.30, "right"),
    ("white LED", 2e-6, 1.08, "right"),
    ("red LED", 20e-6, 0.86, "right"),
    ("green filter", 28e-6, 0.64, "right"),
    ("laser pointer", 0.8e-3, 0.42, "right"),
    ("sodium line", 0.06, 0.20, "right"),
    ("helium-neon, one mode", 300.0, 0.42, "left"),
]

assert round(550 ** 2 / 300 / 1000, 2) == 1.01 and round(575 ** 2 / 200 / 1000, 2) == 1.65
assert round(630 ** 2 / 20 / 1000, 1) == 19.8 and round(530 ** 2 / 10 / 1000, 1) == 28.1
assert round(650 ** 2 / 0.5 / 1e6, 3) == 0.845
assert round(0.318 * C / 1.6e9 * 100, 2) == 5.96 and round(C / 1e6) == 300
assert round(C / 1e14 * 1e6, 1) == 3.0 and round(C / 0.06 / 1e9) == 5
LENGTHS = [1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1.0, 10.0, 100.0, 1000.0]
TICKLAB = [r"1\,\mu\mathrm{m}", r"10\,\mu\mathrm{m}", r"100\,\mu\mathrm{m}", r"1\,\mathrm{mm}", r"1\,\mathrm{cm}",
           r"10\,\mathrm{cm}", r"1\,\mathrm{m}", r"10\,\mathrm{m}", r"100\,\mathrm{m}", r"1\,\mathrm{km}"]
assert all(abs(math.log10(b / a) - 1) < 1e-12 for a, b in zip(LENGTHS[:-1], LENGTHS[1:]))
assert len(LENGTHS) == len(TICKLAB)

ALT = ("A horizontal scale of powers of ten for the coherence length, from 1 micrometre to 1 kilometre, with a tick at "
       "each factor of 10. Dots mark seven sources: sunlight at 1 micrometre, a white LED at 2 micrometres, a red LED "
       "at 20 micrometres, white light through a green filter at 28 micrometres, a laser pointer at 0.8 millimetre, "
       "one line of a sodium lamp at 6 centimetres, and a helium-neon laser on one mode at 300 metres. A second scale "
       "above gives the width of the spectrum in hertz at the same places, from 10 to the 14 hertz above 3 "
       "micrometres down to 10 to the 6 hertz above 300 metres.")


@figure("e3-08-coherence-lengths", size=(W(1.0), 2.6), alt=ALT)
def coherence_lengths(c):
    x0, x1 = X(1e-6), X(1e3)
    # ------------------------------------------------------------------------------------- the length scale
    c.path([(x0 - 0.1, 0), (x1 + 0.25, 0)], color="ink", width=style.AXIS, arrow="->")
    for length, lab in zip(LENGTHS, TICKLAB, strict=True):
        c.tick((X(length), 0), (0, 1), length=4.0)
        c.label((X(length), 0), lab, pos="below", size="footnotesize", gap=2.6, tick=True)
    c.text(((x0 + x1) / 2, -0.42), "coherence length", pos="below", gap=2)
    # ------------------------------------------------------------------------------------- the frequency scale
    c.path([(x0 - 0.1, YT), (x1 + 0.25, YT)], color="ink", width=style.AXIS, arrow="->")
    for e in range(14, 5, -1):
        x = X(C / 10 ** e)
        c.tick((x, YT), (0, 1), length=4.0)
        c.label((x, YT), f"10^{{{e}}}", pos="above", size="footnotesize", gap=2.6, tick=True)
    c.text(((x0 + x1) / 2, YT + 0.42), r"width $\Delta\nu = c/\ell_\mathrm{c}$ (Hz)", pos="above", gap=2)
    # ------------------------------------------------------------------------------------- the sources
    for name, length, h, side in SOURCES:
        x = X(length)
        c.segment((x, 0), (x, h), color="muted", width=style.CONSTR)
        c.point((x, 0), color="accent", r=2.2)
        c.text((x, h), name, pos=side, gap=2)
