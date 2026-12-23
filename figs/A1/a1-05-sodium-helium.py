"""A1, Chapter 5, fig:spc-sodium-helium. The place of the helium line of 1868 beside the sodium D lines. Top: the
spectrum of the Sun seen as a star from 587 nm to 590 nm, from the Kitt Peak flux atlas of Kurucz (2005),
data/A1/solar-spectrum (atlas.csv, boxes 0.01 nm wide, air wavelengths, residual flux 1 at the continuum): the dark
lines D2 and D1 of sodium. At 587.56 nm, the place of D3 (dashed), the flux of the disk stays above 0.95. Bottom: the
bright lines of the laboratory from the NIST ASD, data/A1/nist-lines, in air: sodium D2 at 588.995 nm and D1 at
589.592 nm, and helium at 587.562 nm, the line that Janssen and Lockyer saw bright in the prominences.
"""

from _a1_05 import atlas, element_lines, letters
from _a1_05 import wl_colour_b as wl_colour

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LO, HI = 587.0, 590.0
XS, YS = atlas(LO, HI, 0.01)
L = letters()
NEAR = [y for x, y in zip(XS, YS, strict=True) if abs(x - L["D3"]) < 0.02]
assert min(NEAR) > 0.95
assert min(YS) < 0.1 and round(L["D3"], 2) == 587.56
NA = [w for w, _ in element_lines("Na I")]
HE = [w for w, _ in element_lines("He I") if LO <= w <= HI]
assert [round(w, 2) for w in NA] == [589.0, 589.59] and [round(w, 2) for w in HE] == [587.56]

ALT = ("Two panels on one wavelength axis from 587 nm to 590 nm. The upper panel is the spectrum of the Sun, the flux "
       "divided by the continuum. It has two deep dark lines, D2 at 589.0 nm and D1 at 589.6 nm, which fall to "
       "below 0.1, and a few small dips elsewhere. A dashed line marks D3 at 587.56 nm, where the flux stays near 1. "
       "The lower panel shows two strips of bright lines from the laboratory: sodium with two yellow lines at 589.0 "
       "and 589.6 nm, and helium with one yellow line at 587.56 nm.")


@figure("a1-05-sodium-helium", size=(FULL, 2.9), aspect="auto", alt=ALT)
def sodium_helium(c):
    g = ph.Frame(c, (LO, HI), (0, 1.0), box=(1.6, 1.75, 9.6, 3.75))
    g.axes("", r"F/F_\mathrm{c}", "", "", xticks=[587, 588, 589, 590], xticklabels=["", "", "", ""],
           yticks=[0, 0.5, 1], over=(0.0, 0.15))
    g.curve((XS, YS), color="ink", width=0.6)
    c.segment(g(L["D3"], 0), g(L["D3"], 1.05), color="accent", width=style.CTRL, dash="dashed")
    c.text(g(L["D3"], 0.45), "D3", pos="right", color="accent", gap=2)
    c.text(g(L["D2"], 0.08), "D2", pos="left", gap=3)
    c.text(g(L["D1"], 0.08), "D1", pos="right", gap=3)
    h = ph.Frame(c, (LO, HI), (0, 1), box=(1.6, 0, 9.6, 1.0))
    for k, (name, ws) in enumerate((("sodium", NA), ("helium", HE))):
        y0 = 0.55 - 0.55 * k + 0.45
        c.region([h(LO, 0) + (0, y0), h(HI, 0) + (0, y0), h(HI, 0) + (0, y0 + 0.4), h(LO, 0) + (0, y0 + 0.4)],
                 color="ink", k=0.92)
        for w in ws:
            c.segment(h(w, 0) + (0, y0), h(w, 0) + (0, y0 + 0.4), color=wl_colour(w), width=2.0)
            c.segment(h(w, 0) + (0, y0), h(w, 0) + (0, y0 + 0.4), color="ink", width=0.3)
        c.text(h(LO, 0) + (0, y0 + 0.2), name, pos="left", gap=4)
    c.path([h(LO, 0) + (0, 0.35), h(HI, 0) + (0.25, 0.35)], color="ink", width=style.AXIS, arrow="->")
    for w in (587, 587.5, 588, 588.5, 589, 589.5, 590):
        c.tick(h(w, 0) + (0, 0.35), (0, 1))
        c.label(h(w, 0) + (0, 0.35), f"{w:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(h(HI, 0) + (0.25, 0.35), r"\lambda\ (\mathrm{nm})", pos="right", gap=3)
