"""A1, Chapter 4, fig:tel-ladder. A ladder of apparent magnitudes in V, from the Sun to the faintest galaxies of the
JWST Advanced Deep Extragalactic Survey (JADES).

The Sun, the full Moon, Venus, Jupiter and Pluto are from JPL Horizons over 2027 (data/A1/horizons-magnitudes): the
mean of the Sun, and the brightest of the others. Sirius, Vega and Polaris are from the Bright Star Catalogue
(data/A1/star-magnitudes). The faint limit of the eye in a dark sky is about 6, and JADES reaches about 31 (on the AB
scale, in one filter; Robertson et al. 2024). The axis runs down to fainter magnitudes; the names are spread out to
be read, with a thin line from each to its place on the axis.
"""

from phb.figlib import HALF, figure, style

import _a1_04 as t

H = t.horizons_magnitudes()
ITEMS = [("Sun", H["Sun"]["mag_mean"]), ("full Moon", H["Moon"]["mag_min"]), ("Venus", H["Venus"]["mag_min"]),
         ("Jupiter", H["Jupiter"]["mag_min"]), ("Sirius", t.star_named("Sirius")["vmag"]),
         ("Vega", t.star_named("Vega")["vmag"]), ("Polaris", t.star_named("Polaris")["vmag"]),
         ("faintest stars to the eye", 6.0), ("Pluto", H["Pluto"]["mag_min"]), ("faintest JWST galaxies", 31.0)]
assert [round(m, 1) for _, m in ITEMS] == [-26.7, -12.9, -4.6, -2.6, -1.5, 0.0, 2.0, 6.0, 14.5, 31.0]
assert round(31.0 - H["Sun"]["mag_mean"], 2) == 57.74
GAP = 2.6                     # magnitudes, the least distance between two names on the page
Y = -0.06                     # the page height of one magnitude (down is fainter)


def spread(ms, gap):
    """Places for the names: at the magnitudes, pushed apart to at least gap, as near to them as can be."""
    out = list(ms)
    for _ in range(200):
        for i in range(1, len(out)):
            if out[i] - out[i - 1] < gap:
                d = (gap - (out[i] - out[i - 1])) / 2
                out[i - 1] -= d
                out[i] += d
    return out


ALT = ("A vertical scale of apparent magnitude, from minus 27 at the top to 32 at the bottom; fainter is down. "
       "Marked on it, from the top: the Sun, minus 26.7; the full Moon, minus 12.9; Venus, minus 4.6; Jupiter, minus "
       "2.6; Sirius, minus 1.5; Vega, 0.0; Polaris, 2.0; the faintest stars to the eye, about 6; Pluto, 14.5; and the "
       "faintest galaxies seen by JWST, about 31.")


@figure("a1-04-ladder", size=(HALF, 3.6), alt=ALT)
def ladder(c):
    x = 0.0
    c.path([(x, -28 * Y), (x, 32 * Y)], color="ink", width=style.VECTOR)
    for m in range(-25, 31, 5):
        c.tick((x, m * Y), (1, 0), length=2.5)
    ys = spread([m for _, m in ITEMS], GAP)
    for (name, m), yl in zip(ITEMS, ys):
        c.point((x, m * Y), color="accent", r=1.7)
        for s in (1, -1):
            c.path([(x, m * Y), (x + s * 0.12, m * Y), (x + s * 0.3, yl * Y), (x + s * 0.36, yl * Y)], color="muted",
                   width=style.CONSTR)
        c.text((x + 0.36, yl * Y), name, pos="right", gap=2, size="footnotesize")
        c.label((x - 0.36, yl * Y), r"\approx 6" if m == 6.0 else (r"\approx 31" if m == 31.0 else f"{m:.1f}"),
                pos="left", gap=2, size="footnotesize")
    c.label((x, -28 * Y), r"m_\mathrm{V}", pos="above", gap=3)
    c.text((x + 0.12, 31.5 * Y), "fainter", pos="below right", color="mutedtext", size="footnotesize")
