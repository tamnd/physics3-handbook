"""A1, Chapter 4, fig:tel-spectrum. The electromagnetic spectrum on a log scale of wavelength, from 0.01 pm to 10 km,
with the frequency nu = c/lambda on a scale along the top and the visible band drawn out below.

The borders of the bands are round values of common use, not sharp edges in nature: gamma rays below 0.01 nm, X-rays
from 0.01 to 10 nm, ultraviolet from 10 to 400 nm, visible light from 400 to 700 nm, infrared from 700 nm to 1 mm and
radio above 1 mm. The names of the colours inside the visible band are round values too.
"""

import math

from phb.figlib import FULL, figure, style, tint

import _a1_04 as t

X0, X1 = -14.0, 4.0                       # log10 of the wavelength in m
BANDS = [("gamma rays", X0, -11.0), ("X-rays", -11.0, -8.0), ("ultraviolet", -8.0, math.log10(400e-9)),
         ("visible", math.log10(400e-9), math.log10(700e-9)), ("infrared", math.log10(700e-9), -3.0),
         ("radio", -3.0, X1)]
COLOURS = [("violet", 400, 450), ("blue", 450, 495), ("green", 495, 570), ("yellow", 570, 590),
           ("orange", 590, 620), ("red", 620, 700)]
LOGC = math.log10(t.C_LIGHT)
assert round(LOGC, 4) == 8.4768
assert all(BANDS[i][2] == BANDS[i + 1][1] for i in range(len(BANDS) - 1))
assert COLOURS[0][1] == 400 and COLOURS[-1][2] == 700
assert all(COLOURS[i][2] == COLOURS[i + 1][1] for i in range(len(COLOURS) - 1))
assert abs(t.C_LIGHT / 550e-9 - 5.45e14) < 0.01e14

Y0, Y1 = 1.0, 1.5                         # the strip of the bands
ZY0, ZY1 = 0.0, 0.32                      # the strip of the visible band
ZX0, ZX1 = -9.0, 1.0                      # where 400 nm and 700 nm go in the strip below


def zx(nm):
    return ZX0 + (ZX1 - ZX0) * (nm - 400) / 300


ALT = ("A strip divided into the bands of the electromagnetic spectrum, on a log scale of wavelength from 0.01 "
       "picometre on the left to 10 kilometres on the right: gamma rays, X-rays, ultraviolet, visible, infrared and "
       "radio. A scale along the top gives the frequency, from about 10 to the 22 hertz on the left to 10 to the 5 "
       "hertz on the right. The visible band, from 400 to 700 nanometres, is a thin slice; below the strip it is "
       "drawn out, with the colours violet, blue, green, yellow, orange and red from short to long wavelength.")


@figure("a1-04-spectrum", size=(FULL, 2.4), aspect="auto", alt=ALT)
def spectrum(c):
    for i, (name, a, b) in enumerate(BANDS):
        vis = name == "visible"
        fill = tint("accent", 0.6) if vis else tint("muted", 0.92 if i % 2 else 0.8)
        c.polygon([(a, Y0), (b, Y0), (b, Y1), (a, Y1)], fill=fill, color="ink", width=style.AXIS)
        if not vis:
            c.text(((a + b) / 2, (Y0 + Y1) / 2), name, pos="center", size="footnotesize")
    va, vb = BANDS[3][1], BANDS[3][2]
    # the wavelength scale below the strip
    for n in range(-14, 5):
        c.tick((n, Y0), (0, -1), length=2.5 if n % 3 else 4)
    for n, lab in ((-12, r"1\ \mathrm{pm}"), (-9, r"1\ \mathrm{nm}"), (-6, r"1\ \mu\mathrm{m}"),
                   (-3, r"1\ \mathrm{mm}"), (0, r"1\ \mathrm{m}"), (3, r"1\ \mathrm{km}")):
        c.label((n, Y0), lab, pos="below", gap=4.5, size="footnotesize")
    c.label((X1, Y0), r"\lambda", pos="right", gap=3)
    # the frequency scale along the top, nu = c / lambda
    for m in range(5, 23):
        x = LOGC - m
        c.tick((x, Y1), (0, 1), length=2.5 if m % 3 else 4)
        if m % 3 == 0:
            c.label((x, Y1), rf"10^{{{m}}}\ \mathrm{{Hz}}", pos="above", gap=4.5, size="footnotesize")
    c.label((X1, Y1), r"\nu", pos="right", gap=3)
    # the visible band drawn out
    c.path([(va, Y0), (ZX0, ZY1)], color="muted", width=style.CONSTR)
    c.path([(vb, Y0), (ZX1, ZY1)], color="muted", width=style.CONSTR)
    for i, (name, a, b) in enumerate(COLOURS):
        c.polygon([(zx(a), ZY0), (zx(b), ZY0), (zx(b), ZY1), (zx(a), ZY1)],
                  fill=tint("accent", 0.85 if i % 2 else 0.7), color="ink", width=style.AXIS)
        c.text(((zx(a) + zx(b)) / 2, ZY0), name, pos="below", gap=11 if name == "orange" else 3, size="footnotesize")
    for nm in (400, 500, 600, 700):
        c.tick((zx(nm), ZY1), (0, 1), length=3)
        c.label((zx(nm), ZY1), rf"{nm}\ \mathrm{{nm}}", pos="above", gap=2, size="footnotesize")
    c.text((zx(400) - 0.4, (ZY0 + ZY1) / 2), "visible light", pos="left")
