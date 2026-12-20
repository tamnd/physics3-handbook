"""E1, Chapter 13, fig:emw-opening. The electromagnetic spectrum on one scale of wavelength.

The scale runs from 1 km on the left to 1 fm on the right, with a tick at each factor of 1000. Each band is drawn
from its usual limits: radio above 0.3 m (1 GHz), microwaves 0.3 m to 1 mm, infrared 1 mm to 700 nm, visible 700 nm
to 400 nm, ultraviolet 400 nm to 10 nm, X-rays 10 nm to 10 pm, gamma rays below 10 pm. The limits between bands are
conventions; the bands overlap in practice. Above the scale: a source at its wavelength. Below: an object of about
that size.
"""

import math

from phb.figlib import FULL, figure, style, tint

LO, HI = 3.0, -15.0                      # log10 of the wavelength in m at the two ends
W = 10.0                                 # the width of the scale in drawing units


def X(lam):
    """The place on the scale of the wavelength lam (m)."""
    return W * (LO - math.log10(lam)) / (LO - HI)


BANDS = [  # (name, long end, short end)
    ("radio", 1e3, 0.3),
    ("microwave", 0.3, 1e-3),
    ("infrared", 1e-3, 700e-9),
    ("", 700e-9, 400e-9),
    ("UV", 400e-9, 10e-9),
    ("X-ray", 10e-9, 10e-12),
    ("gamma", 10e-12, 1e-15),
]
SOURCES = [(30.0, "radio mast", 0), (0.12, "microwave oven", 1), (10e-6, "warm body", 0), (550e-9, "Sun, lamp", 1),
           (0.1e-9, "X-ray tube", 0), (1e-12, "nucleus", 1)]          # the last number is the row of the label
OBJECTS = [(100.0, "building", 0), (1.0, "person", 1), (1e-3, "pinhead", 0), (1e-6, "bacterium", 1),
           (1e-9, "molecule", 0), (0.1e-9, "atom", 1), (1e-14, "nucleus", 0)]
TICKS = [(1e3, "1~\\mathrm{km}"), (1.0, "1~\\mathrm{m}"), (1e-3, "1~\\mathrm{mm}"), (1e-6, "1~\\mu\\mathrm{m}"),
         (1e-9, "1~\\mathrm{nm}"), (1e-12, "1~\\mathrm{pm}"), (1e-15, "1~\\mathrm{fm}")]

assert abs(X(1e3)) < 1e-12 and abs(X(1e-15) - W) < 1e-12

ALT = ("A horizontal scale of wavelength, from 1 kilometre on the left to 1 femtometre on the right, with a tick at "
       "each factor of 1000. Bands along the scale, from left to right: radio, microwave, infrared, the narrow "
       "visible band, ultraviolet (UV), X-ray and gamma. Above the scale, sources: a radio mast, a microwave oven, a "
       "warm body, the Sun or a lamp, an X-ray tube and a nucleus. Below the scale, objects of about the size of "
       "the wavelength: a building, a person, a pinhead, a bacterium, a molecule, an atom and a nucleus.")


@figure("e1-13-opening", size=(FULL, 2.3), aspect="auto", alt=ALT)
def opening(c):
    h = 0.5
    for k, (name, a, b) in enumerate(BANDS):
        x0, x1 = X(a), X(b)
        pts = [(x0, 0), (x1, 0), (x1, h), (x0, h)]
        if name == "":
            c.region(pts, color="accent", k=style.REGION_STRONG, edge="ink")
        else:
            c.path(pts, color="ink", width=style.AXIS, closed=True, fill=tint("muted", 0.8 if k % 2 else 0.9))
            if x1 - x0 > 0.4:
                c.text(((x0 + x1) / 2, h / 2), name, size="small")
    c.label((X(550e-9), h), "\\text{visible}", pos="above", size="small", color="accent")
    for lam, t in TICKS:
        c.tick((X(lam), 0), (0, 1), length=4.0)
        c.label((X(lam), 0), t, pos="below", size="footnotesize", gap=2.5, tick=True)
    for lam, words, row in SOURCES:
        x = X(lam)
        top = h + 0.55 + 0.4 * row
        c.segment((x, h + 0.35), (x, top), color="muted", width=style.CONSTR)
        c.text((x, top), words, pos="above", size="small")
    for lam, words, row in OBJECTS:
        x = X(lam)
        y = -0.62 - 0.4 * row
        c.segment((x, -0.45), (x, y), color="muted", width=style.CONSTR)
        c.point((x, y), r=1.4, color="muted")
        c.text((x, y), words, pos="below", size="small")
    c.text((-0.05, h + 1.45), "sources", pos="right", size="small", color="mutedtext")
    c.text((-0.05, -1.75), "objects of the size of the wavelength", pos="right", size="small", color="mutedtext")
