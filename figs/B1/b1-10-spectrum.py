"""B1, Chapter 10, fig:col-spectrum, Section 1 (wavelength and colour). The visible band 380 to 750 nm on an axis
from 350 to 800 nm, split into the ranges named in the text: violet 380-450, blue 450-495, green 495-570, yellow
570-590, orange 590-620 and red 620-750 nm. The second scale gives f = c / lambda (eq:col-frequency) in units of
1e14 Hz, with ticks at 4, 5, 6 and 7 and at 7.9 for the violet end. The book has no spectral colours, so the ranges
are named, and shaded in turn light and dark."""

from phb.figlib import figure

ALT = ("A horizontal band on an axis of wavelength from 350 to 800 nanometres. The band runs from 380 to 750 and is "
       "split into six parts, shaded in turn light and dark, named violet, blue, green, yellow, orange and red. Their "
       "edges are numbered below the band: 380, 450, 495, 570, 590, 620 and 750. The names yellow and orange stand "
       "above the band with short lines to their narrow parts. A scale above gives the frequency in units of ten to "
       "the fourteen hertz, with marks at 7.9 over 380 nanometres and at 7, 6, 5 and 4, the last over 750. The words "
       "ultraviolet and infrared stand below the ends of the axis.")

C = 299792458.0
RANGES = [(380, 450, "violet"), (450, 495, "blue"), (495, 570, "green"), (570, 590, "yellow"), (590, 620, "orange"),
          (620, 750, "red")]
assert round(C / 380e-9 / 1e14, 1) == 7.9 and round(C / 750e-9 / 1e14, 1) == 4.0


@figure("b1-10-spectrum", size=(5.2, 2.1), aspect="auto", alt=ALT)
def spectrum(c):
    for i, (a, b, name) in enumerate(RANGES):
        c.region([(a, 0), (b, 0), (b, 1), (a, 1)], color="accent", k=0.85 if i % 2 == 0 else 0.65, edge="ink",
                 width=0.5)
        if b - a > 40:
            c.text(((a + b) / 2, 0.5), name, pos="center")
    c.segment((580, 1.0), (560, 1.35), color="ink", width=0.5)
    c.text((560, 1.35), "yellow", pos="above left")
    c.segment((605, 1.0), (625, 1.35), color="ink", width=0.5)
    c.text((625, 1.35), "orange", pos="above right")
    c.segment((350, 0), (800, 0), color="ink", width=0.8)
    for x in (380, 450, 495, 570, 590, 620, 750):
        c.tick((x, 0), (0, -1))
        c.label((x, -0.05 if x != 590 else -0.42), str(x), pos="below", math=False, tick=True)
    c.text((575, -0.95), "wavelength (nm)", pos="center")
    c.text((350, -0.95), "ultraviolet", pos="right")
    c.text((800, -0.95), "infrared", pos="left")
    c.segment((350, 2.0), (800, 2.0), color="ink", width=0.8)
    for f in (7.9, 7, 6, 5, 4):
        x = C / (f * 1e14) * 1e9
        c.tick((x, 2.0), (0, 1))
        c.label((x, 2.05), ("%.1f" % f) if f == 7.9 else str(f), pos="above", math=False, tick=True)
    c.label((800, 2.0), r"f\;(10^{14}\,\mathrm{Hz})", pos="below left")
    c.view(345, 805, -1.2, 2.6)
