"""A1, Chapter 6, fig:dst-absolute-apparent. The absolute magnitude M_V against the apparent magnitude m_V of the 20
nearest stars and white dwarfs that have a V magnitude (filled dots; the 10 parsec sample of Reyle et al. 2021) and
of the 22 stars of V 1.5 or brighter (hollow circles; Hipparcos, van Leeuwen 2007 and ESA 1997), both from
data/A1/nearby-stars. M_V = m_V - 5 log10(d / 10 pc) with d = 1/parallax (eq:dst-distance-modulus); the M axis
points up to the brighter stars.

The bars span the absolute magnitudes for the parallax plus and minus its standard error; most are smaller than the
dots, and they show for three far bright stars (Deneb, Betelgeuse and Antares). Each line of slope 1 holds the
stars at one distance, 1, 10, 100 or 1000 pc, and the dashed line marks the Sun, M_V = 4.81 (ex:dst-sun-absolute).
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_06 as t

NEAR = sorted((r for r in t.nearby() if t.kind(r) != "BD" and r["vmag"] != ""), key=lambda r: -r["plx_mas"])[:20]
BRIGHT = t.hipparcos("bright")
assert len(BRIGHT) == 22 and max(r["vmag"] for r in BRIGHT) <= 1.5
assert NEAR[0]["name"] == "Proxima Cen" and NEAR[-1]["name"] == "tau Cet"
assert round(t.absolute(NEAR[0]["vmag"], NEAR[0]["plx_mas"]), 2) == 15.56
SIRIUS = t.hip_named("Sirius")
assert round(t.absolute(SIRIUS["vmag"], SIRIUS["plx_mas"]), 2) == 1.45
assert round(t.absolute(-1.46, 379.21), 2) == 1.43         # V of the 10 parsec sample, ex:dst-sirius
M_SUN = t.M_V_SUN

XR, YR = (-3.0, 14.5), (17.5, -8.5)
BOX = (0.0, 0.0, 4.6, 3.6)
DIST = (1, 10, 100, 1000)
NAMES = {"Proxima Cen": ("Proxima", "right"), "Wolf 359": ("Wolf 359", "left"),
         "Rigel": ("Rigel", "above left"), "Deneb": ("Deneb", "above right"), "Sirius": ("Sirius", "left")}

ALT = ("A graph of absolute magnitude, from minus 8 at the top to 17 at the bottom, against apparent magnitude from "
       "minus 2 to 14. Four parallel lines rising to the left mark the distances 1, 10, 100 and 1000 parsecs, and a "
       "dashed level line marks the Sun at 4.81. The 20 nearest stars, filled blue dots, spread from Sirius at "
       "absolute magnitude 1.4 down to Proxima at 15.6 and Wolf 359 at 16.6, between the 1 and 10 parsec lines. The "
       "22 brightest stars of the sky, hollow amber circles, all have apparent magnitudes between minus 1.5 and 1.5 "
       "but absolute magnitudes from 4.4 up to minus 7, Rigel and Deneb, between the 1 and 1000 parsec lines; "
       "short error bars show on Deneb, Betelgeuse and Antares.")


def clip(d: float) -> list[tuple[float, float]]:
    """The two ends in the frame of the line M = m - 5 log10(d / 10 pc)."""
    mu = t.modulus(d)
    pts = []
    for m in XR:
        if YR[1] <= m - mu <= YR[0]:
            pts.append((m, m - mu))
    for M in YR:
        if XR[0] <= M + mu <= XR[1]:
            pts.append((M + mu, M))
    return sorted(set(pts))[:2]


@figure("a1-06-absolute-apparent", size=(4.25, 3.6), aspect="auto", alt=ALT)
def absolute_apparent(c):
    f = ph.Frame(c, XR, YR, box=BOX)
    f.axes(r"m_V", r"M_V", "", "", xticks=[-2, 0, 2, 4, 6, 8, 10, 12, 14], yticks=[-5, 0, 5, 10, 15],
           over=(0.2, 0.15))
    for d in DIST:
        (m0, M0), (m1, M1) = clip(d)
        c.path([f(m0, M0), f(m1, M1)], color="muted", width=style.CONSTR)
        lab = rf"{d}\,\mathrm{{pc}}"
        if d == 1:
            c.label(f(5.0, 5.0 + 5.0), lab, pos="below left", size="footnotesize", color="muted", gap=4, halo=True)
        else:
            c.label(f(XR[1], XR[1] - t.modulus(d)), lab, pos="right", size="footnotesize", color="muted", gap=2)
    c.path([f(XR[0], M_SUN), f(XR[1], M_SUN)], color="muted", width=style.CTRL, dash="dashed")
    c.text(f(8.0, M_SUN), "Sun", pos="above", gap=2, color="muted", size="footnotesize")
    for rows, col, hollow in ((BRIGHT, "series2", True), (NEAR, "series1", False)):
        for r in rows:
            m = r["vmag"]
            mid = t.absolute(m, r["plx_mas"])
            hi = t.absolute(m, r["plx_mas"] - r["e_plx_mas"])
            lo = t.absolute(m, r["plx_mas"] + r["e_plx_mas"])
            if abs(f(m, lo)[1] - f(m, hi)[1]) > 0.06:
                t.bar(c, f(m, lo), f(m, hi), color=col)
            c.point(f(m, mid), color=col, r=2.0 if hollow else 1.6, hollow=hollow)
            key = r["name"]
            if key in NAMES and (key != "Sirius" or hollow):
                words, pos = NAMES[key]
                c.text(f(m, mid), words, pos=pos, gap=3.5, size="footnotesize", halo=True)
    for j, (words, col, hollow) in enumerate((("the 20 nearest", "series1", False),
                                              ("the 22 brightest", "series2", True))):
        p = f(8.6, -6.5 + 1.6 * j)
        c.point(p, color=col, r=2.0 if hollow else 1.6, hollow=hollow)
        c.text(p, words, pos="right", gap=4, size="footnotesize")
