"""F7, Chapter 1, fig:rdp-units, Section 4 (old units). The old French units of length and weight beside the metre
and the kilogram, on two logarithmic scales. The values follow the text and its table tbl:rdp-units, from the numbers
of the commission of the metre (Delambre 1810, pp. 433, 445, 579 and 638):
- one line is 1000 mm / 443.296, a foot 144 lines, a toise 864 lines;
- one grain is 1000 g / 18827.15, a gros 72 grains, a marc 4608 grains, a livre 9216 grains."""

import math

from phb.figlib import figure

LINE = 1000 / 443.296          # mm
GRAIN = 1000 / 18827.15        # g
assert round(LINE, 6) == 2.255829 and round(GRAIN * 1000, 4) == 53.1148
assert round(144 * LINE, 3) == 324.839 and round(864 * LINE / 1000, 6) == 1.949036
assert round(72 * GRAIN, 5) == 3.82426 and round(4608 * GRAIN, 3) == 244.753 and round(9216 * GRAIN, 3) == 489.506

W = 4.0                        # inches for each scale
LEN = (0.0, math.log10(3000))  # 1 mm to 3000 mm
MASS = (-2.0, math.log10(2000))  # 0.01 g to 2000 g
Y_LEN, Y_MASS = 1.0, 0.0

# value, words, height of the label above the scale (inches)
OLD_LEN = [(LINE, "line", 0.12), (144 * LINE, "foot", 0.12), (864 * LINE, "toise", 0.12)]
OLD_MASS = [(GRAIN, "grain", 0.12), (72 * GRAIN, "gros", 0.12), (4608 * GRAIN, "marc", 0.12),
            (9216 * GRAIN, "livre", 0.34)]

ALT = ("Two horizontal scales with logarithmic ticks. The upper scale is length in millimetres from 1 to 3000, with "
       "accent marks at 2.26 labelled line, 324.8 labelled foot and 1949 labelled toise, and a filled mark at 1000 "
       "labelled metre. The lower scale is mass in grams from 0.01 to 2000, with accent marks at 0.0531 labelled "
       "grain, 3.82 labelled gros, 244.8 labelled marc and 489.5 labelled livre, and a filled mark at 1000 labelled "
       "kilogram.")


def X(v, rng):
    return (math.log10(v) - rng[0]) / (rng[1] - rng[0]) * W


def scale(c, y, rng, decades, ticklabels, old, si, si_words, title):
    c.segment((0, y), (W, y), color="ink", width=0.6)
    for n, words in zip(decades, ticklabels):
        x = X(10.0 ** n, rng)
        c.tick((x, y), (0, 1), length=3.0)
        if words:
            c.label((x, y), words, pos="below", gap=2.5)
        for k in range(2, 10):           # minor ticks inside the scale
            v = k * 10.0 ** n
            if 10.0 ** rng[0] <= v <= 10.0 ** rng[1]:
                c.tick((X(v, rng), y), (0, 1), length=1.5)
    for v, words, h in old:
        x = X(v, rng)
        c.point((x, y), color="accent", r=2.4)
        if h > 0.2:
            c.segment((x, y + 0.05), (x, y + h), color="muted", width=0.4)
        c.text((x, y + h), words, pos="above", gap=1, color="accent")
    x = X(si, rng)
    c.point((x, y), color="ink", r=2.4)
    c.text((x, y - 0.06), si_words, pos="below", gap=1.5)
    c.text((0, y + 0.42), title, pos="right", gap=0)


@figure("f7-01-units", size=(4.6, 1.9), alt=ALT)
def units(c):
    scale(c, Y_LEN, LEN, [0, 1, 2, 3], ["1", "10", "100", ""], OLD_LEN, 1000.0, "metre", "length (mm)")
    scale(c, Y_MASS, MASS, [-2, -1, 0, 1, 2, 3], ["0.01", "0.1", "1", "10", "100", ""], OLD_MASS, 1000.0,
          "kilogram", "mass (g)")
    c.view(-0.25, W + 0.35, -0.42, 1.55)
