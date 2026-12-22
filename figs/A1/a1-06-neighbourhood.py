"""A1, Chapter 6, fig:dst-neighbourhood. The stars, white dwarfs and brown dwarfs within 5 pc of the Sun, to scale,
seen from the north galactic pole: each object at its distance d = 1/parallax (eq:dst-parsec) along its galactic
longitude, with its height above or below the plane of the Galaxy left out. The galactic centre is to the right.

The data: the 10 parsec sample (Reyle et al. 2021; data/A1/nearby-stars), 72 objects in 52 systems within 5 pc:
10 stars of spectral types A to K, 48 M dwarfs, 4 white dwarfs and 10 brown dwarfs. Rings mark 1 to 5 pc. The
names are those of a few systems the text uses.
"""

import math

from phb.figlib import figure, style

import _a1_06 as t

NEAR = [r for r in t.nearby() if t.distance(r["plx_mas"]) <= 5]
assert len(NEAR) == 72 and len({r["sys"] for r in NEAR}) == 52
COUNT = {k: sum(t.kind(r) == k for r in NEAR) for k in ("AK", "M", "WD", "BD")}
assert COUNT == {"AK": 10, "M": 48, "WD": 4, "BD": 10}

# kind: (legend, colour, radius in points, hollow)
LOOK = {"AK": ("star of type A to K", "series2", 2.6, False),
        "M": ("M dwarf", "series5", 1.5, False),
        "WD": ("white dwarf", "series1", 2.1, True),
        "BD": ("brown dwarf", "series4", 1.3, True)}

# The names on the drawing: the name in the sample, the words or math to show, math or not, and the side.
NAMES = [("alf Cen A", r"\alpha\ \mathrm{Cen}", True, "below right"),
         ("Barnard's Star", "Barnard's Star", False, "right"),
         ("alf CMa A", "Sirius", False, "below left"),
         ("alf CMi A", "Procyon", False, "left"),
         ("61 Cyg A", r"61\ \mathrm{Cyg}", True, "above"),
         ("eps Eri", r"\varepsilon\ \mathrm{Eri}", True, "below left"),
         ("tau Cet", r"\tau\ \mathrm{Cet}", True, "left"),
         ("Wolf 359", "Wolf 359", False, "below"),
         ("Luhman 16 A", "Luhman 16", False, "below")]

ALT = ("A map, to scale, of the 72 stars, white dwarfs and brown dwarfs within 5 parsecs of the Sun, seen from above "
       "the plane of the Galaxy, with the Sun at the centre, rings at 1, 2, 3, 4 and 5 parsecs and an arrow to the "
       "right towards the centre of the Galaxy. Most dots are small red M dwarfs. Ten larger amber dots are stars of "
       "types A to K, among them Alpha Centauri at 1.3 parsecs, Sirius, Procyon, 61 Cygni, Epsilon Eridani and Tau "
       "Ceti. Four hollow blue circles are white dwarfs and ten small hollow purple circles brown dwarfs. Barnard's "
       "Star, Wolf 359 and Luhman 16 are named too.")


@figure("a1-06-neighbourhood", size=(4.25, 3.6), alt=ALT)
def neighbourhood(c):
    for k in range(1, 6):
        c.circle((0, 0), k, color="light", width=style.GRID)
        a = math.radians(135)
        c.label((k * math.cos(a), k * math.sin(a)), rf"{k}\,\mathrm{{pc}}", pos="center", size="footnotesize",
                color="muted", halo=True)
    c.path([(-5.3, 0), (5.3, 0)], color="light", width=style.GRID)
    c.path([(0, -5.3), (0, 5.3)], color="light", width=style.GRID)
    c.arrow((5.35, 0), (6.25, 0), color="muted", width=style.CTRL)
    c.text((5.8, 0), "galactic", pos="above", gap=2.5, color="muted", size="footnotesize")
    c.text((5.8, 0), "centre", pos="below", gap=2.5, color="muted", size="footnotesize")
    for r in sorted(NEAR, key=lambda r: -LOOK[t.kind(r)][2]):
        _, col, rad, hollow = LOOK[t.kind(r)]
        x, y, _ = t.plane(r)
        c.point((x, y), color=col, r=rad, hollow=hollow)
    c.circle((0, 0), 0.11, color="ink", width=style.CTRL)
    c.point((0, 0), color="ink", r=0.9)
    c.text((0, 0), "Sun", pos="above right", gap=3, halo=True)
    by = {r["name"]: r for r in NEAR}
    for key, words, is_math, pos in NAMES:
        x, y, _ = t.plane(by[key])
        if is_math:
            c.label((x, y), words, pos=pos, gap=3, size="footnotesize", halo=True)
        else:
            c.text((x, y), words, pos=pos, gap=3, size="footnotesize", halo=True)
    for j, k in enumerate(("AK", "M", "WD", "BD")):
        name, col, rad, hollow = LOOK[k]
        p = (6.0, -3.0 - 0.75 * j)
        c.point(p, color=col, r=rad, hollow=hollow)
        c.text(p, name, pos="right", gap=4, size="footnotesize")
