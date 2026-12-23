"""B1, Chapter 9, fig:mus-fifths, Section 5 (scales). The circle of fifths built from the pure ratio 3/2. Step k
lands on (3/2)^k folded into one octave, and is drawn at the angle 360° x frac(k log2(3/2)) clockwise from the top,
so the angle shows where the note falls within its octave. Thin chords join each step to the next. Step 12 lands at
360° x (12 log2 1.5 - 7) = 7.04° past A: (3/2)^12 / 2^7 = 1.013643, 1.36 percent too high."""

import math

from phb.figlib import figure

ALT = ("A circle with twelve dots around it, labelled A at the top and then, going round clockwise, A sharp, B, C, C "
       "sharp, D, D sharp, E, F, F sharp, G and G sharp. Thin straight lines join the dots in the order of the "
       "fifths, A, E, B, F sharp and so on, and form a star. A thirteenth dot, in the accent colour, sits a little "
       "clockwise of A and is labelled after 12 fifths. A short accent arc between A and this dot is labelled 7.0°.")

NAMES = ["A", "E", "B", r"F\sharp", r"C\sharp", r"G\sharp", r"D\sharp", r"A\sharp", "F", "C", "G", "D"]
LOG = math.log2(1.5)
FRAC = [(k * LOG) % 1 for k in range(13)]
GAP = 360 * FRAC[12]
assert round(GAP, 1) == 7.0 and round(1.5 ** 12 / 2 ** 7, 6) == 1.013643
assert sorted(round(12 * f) % 12 for f in FRAC[:12]) == list(range(12))
R = 1.0


def at(frac, r=R):
    a = math.radians(90 - 360 * frac)
    return (r * math.cos(a), r * math.sin(a))


@figure("b1-09-fifths", size=(3.6, 3.3), alt=ALT)
def fifths(c):
    c.circle((0, 0), R, color="muted", width=0.6)
    for k in range(12):
        c.segment(at(FRAC[k]), at(FRAC[k + 1]), color="light", width=0.6)
    c.curve([at(GAP / 360 * j / 30, 1.12) for j in range(31)], color="accent", width=1.4)
    c.label(at(GAP / 720, 1.16), r"7.0°", pos="above right", color="accent")
    for k in range(12):
        name = NAMES[k]
        c.point(at(FRAC[k]), color="ink", r=2.0)
        lab = r"\mathrm{%s}" % name.replace(r"\sharp", r"}\sharp\mathrm{") if "sharp" in name else r"\mathrm{%s}" % name
        c.label(at(FRAC[k], 1.13 if k else 1.0), lab, pos=90 - 360 * FRAC[k] if k else "above left")
    c.point(at(FRAC[12]), color="accent", r=2.2)
    c.text(at(FRAC[12], 0.9), "after 12 fifths", pos="below right", color="accent")
    c.view(-1.35, 1.35, -1.3, 1.35)
