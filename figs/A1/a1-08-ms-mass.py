"""A1, Chapter 8, fig:hrd-ms-mass. The 180 stars of the main sequence of fig:hrd-mass-luminosity (Torres et al. 2010)
on the HR diagram: log L against log T_eff, with the temperature growing to the left. The grey line is the main
sequence of the mean dwarfs of Pecaut and Mamajek (2013) (DWARFS of _a1_08). The numbers are the masses, in solar
masses, of the stars nearest to the masses in PICK, so that the reader sees the mass grow up the main sequence. The
labels of 1, 2, 5 and 10 M_sun sit below the band of dots, with short leaders.
"""

import math

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

import _a1_08 as t

MS = [r for r in t.binaries() if r["ms"]]
assert len(MS) == 180
PICK = [0.22, 0.5, 1.0, 2.0, 5.0, 10.0, 27.0]
NEAR = [min(MS, key=lambda r, m=m: abs(math.log(r["mass"] / m))) for m in PICK]
assert all(abs(math.log(r["mass"] / m)) < 0.15 for r, m in zip(NEAR, PICK, strict=True))
XR, YR = (math.log10(45000), math.log10(2800)), (-3.0, 6.0)
TT = (40000, 20000, 10000, 5000, 3000)
# the labels moved off the band of dots: the offset (units of the drawing) from the dot to the corner of the label
AWAY = {1.0: (-0.3, -0.28), 2.0: (-0.3, -0.28), 5.0: (-0.3, -0.28), 10.0: (-0.3, -0.28)}

ALT = ("An HR diagram of luminosity in solar units on a log scale, from 0.001 to a million, against temperature on "
       "a log scale from 45 000 kelvin at the left to 2800 kelvin at the right. The 180 stars of the main sequence "
       "from the eclipsing binaries lie as dots along the grey line of the mean dwarfs, from cool faint stars at the "
       "lower right to hot bright stars at the upper left. Numbers next to seven of the stars give their masses: "
       "0.21 near 3100 kelvin at the bottom, then 0.5, 1.0, 2.0, 5.0, 10 and 27 solar masses at the top, at 38 000 "
       "kelvin. The mass grows steadily up the main sequence.")


def mass_text(m: float) -> str:
    return f"{m:.0f}" if m >= 9.5 else (f"{m:.1f}" if m >= 0.95 else f"{m:.2f}")


@figure("a1-08-ms-mass", size=(4.25, 3.4), aspect="auto", alt=ALT)
def ms_mass(c):
    f = ph.Frame(c, XR, YR, box=(0.0, 0.0, 3.6, 3.0))
    f.axes(r"T", r"L/L_\odot", r"\mathrm{K}", "", xticks=[math.log10(x) for x in TT],
           xticklabels=[r"40\,000", r"20\,000", r"10\,000", "5000", "3000"], yticks=[-2, 0, 2, 4, 6],
           yticklabels=[r"10^{-2}", "1", r"10^{2}", r"10^{4}", r"10^{6}"], grid=False, over=(0.2, 0.15))
    ms = [(math.log10(d["teff"]), d["logl"]) for d in t.dwarfs() if d["teff"] <= 45000 and d["teff"] >= 2800]
    c.path([f(*p) for p in ms], color="muted", width=style.VECTOR)
    for r in MS:
        c.point(f(math.log10(r["teff"]), r["log_l"]), color="series1", r=1.3)
    for r, m in zip(NEAR, PICK, strict=True):
        p = f(math.log10(r["teff"]), r["log_l"])
        c.point(p, color="ink", r=1.9)
        if m in AWAY:
            # below and to the left of the band, where there are no dots, with a short leader
            q = p + np.array(AWAY[m])
            u = (q - p) / np.hypot(*(q - p))
            c.path([p + 0.04 * u, q], color="ink", width=style.CTRL)
            c.label(q, mass_text(r["mass"]), pos="below left", gap=1, size="footnotesize", halo=True)
        else:
            c.label(p, mass_text(r["mass"]), pos="above right", gap=3, size="footnotesize", halo=True)
