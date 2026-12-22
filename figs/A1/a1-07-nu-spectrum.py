"""A1, Chapter 7, fig:str-nu-spectrum. The spectrum of the neutrinos of the Sun at the Earth, on log axes: the flux
per MeV of each kind against the energy, from data/A1/solar-neutrinos (the shapes of bahcall1997 and winter2006, the
fluxes of the model B16-GS98, vinyoles2017). The lines of beryllium-7 and pep have one energy each and are drawn as
bars of their flux in cm^-2 s^-1. Above the plot, the energies that each kind of detector can see: gallium from
0.233 MeV, chlorine from 0.814 MeV, and water (Kamiokande, Super-Kamiokande and SNO) from about 5 MeV.

The program checks the numbers of the text: the whole flux is 6.5e10 cm^-2 s^-1, of which the pp neutrinos are 91
percent and boron-8 less than 1 in 10 000; no pp neutrino reaches the threshold of chlorine.
"""

import math
import os

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _a1_07 import ROOT, rows

DIR = os.path.join(ROOT, "data", "A1", "solar-neutrinos", "extract")
SPEC = rows(os.path.join(DIR, "solar-neutrino-spectrum.csv"))
LINES = rows(os.path.join(DIR, "solar-neutrino-lines.csv"))
FLUX = {d["source"]: d["flux_cm2_s"]
        for d in rows(os.path.join(ROOT, "data", "A1", "ssm-profile", "extract", "ssm-b16-gs98-neutrino-fluxes.csv"))}
TOTAL = sum(FLUX.values())
assert round(TOTAL / 1e10, 1) == 6.5 and round(FLUX["pp"] / TOTAL, 2) == 0.91 and FLUX["8B"] / TOTAL < 1e-4


def shape(src: str):
    e = np.array([d["E_MeV"] for d in SPEC if d["source"] == src])
    phi = np.array([d["flux_per_MeV_cm2_s"] for d in SPEC if d["source"] == src])
    keep = phi > 0
    return e[keep], phi[keep]


assert shape("pp")[0].max() < 0.814 - 0.3
GA, CL, WATER = 0.233, 0.814, 5.0      # MeV: the thresholds of the detectors
XR, YR = (-1.0, math.log10(20.0)), (0.0, 14.2)

KINDS = [("pp", "\\mathrm{pp}", "series1", "solid", 0.30, 11.5, "above"),
         ("8B", "{}^{8}\\mathrm{B}", "series2", "solid", 9.0, 5.9, "above right"),
         ("13N", "{}^{13}\\mathrm{N}", "series3", "dashed", 0.55, 8.4, "above"),
         ("15O", "{}^{15}\\mathrm{O}", "series3", "dashed", 1.75, 7.4, "right"),
         ("hep", "\\mathrm{hep}", "series4", "solid", 3.0, 2.6, "above")]

ALT = ("A plot on log axes of the number of neutrinos from the Sun per square centimetre, per second and per MeV, "
       "from 1 to 10 to the 14, against their energy from 0.1 to 20 MeV. The pp neutrinos are the tallest curve, "
       "near 10 to the 11, and stop at 0.42 MeV. Two bars for beryllium-7 at 0.38 and 0.86 MeV and one for pep at "
       "1.44 MeV stand in the middle. The curves of nitrogen-13 and oxygen-15 reach 10 to the 8 and stop near 1.2 "
       "and 1.7 MeV. The boron-8 curve is low, near 10 to the 6, but runs to 15 MeV, and the hep curve is lower "
       "still. Above the plot, three arrows show what each detector sees: gallium from 0.233 MeV, chlorine from "
       "0.814 MeV, and water from about 5 MeV.")


@figure("a1-07-nu-spectrum", size=(FULL, 2.9), aspect="auto", alt=ALT)
def nu_spectrum(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 5.0, 3.2))
    xt = [math.log10(v) for v in (0.1, 0.2, 0.5, 1, 2, 5, 10, 20)]
    f.axes("", "", xticks=xt, xticklabels=["0.1", "0.2", "0.5", "1", "2", "5", "10", "20"],
           yticks=[0, 2, 4, 6, 8, 10, 12], yticklabels=[f"10^{{{k}}}" for k in (0, 2, 4, 6, 8, 10, 12)],
           grid=False)
    c.label(f(XR[1], 0) + (0.25, 0), r"E\;(\mathrm{MeV})", pos="right", gap=3)
    c.label(f(XR[0], YR[1]) + (0, 0.25), r"\mathrm{d}\Phi/\mathrm{d}E\;(\mathrm{cm^{-2}\,s^{-1}\,MeV^{-1}})",
            pos="right", gap=4)
    for src, name, col, dash, ex, ey, pos in KINDS:
        e, phi = shape(src)
        sel = (e >= 0.1) & (phi >= 1.0)
        f.curve((np.log10(e[sel]), np.log10(phi[sel])), color=col, dash=dash, width=style.CURVE)
        c.label(f(math.log10(ex), ey), name, pos=pos, color=col, gap=1.5)
    for d in LINES:
        x = math.log10(d["E_sun_MeV"])
        c.path([f(x, 0), f(x, math.log10(d["flux_cm2_s"]))], color="ink", width=style.CURVE)
    c.label(f(math.log10(0.8631), 9.65), r"{}^{7}\mathrm{Be}", pos="right", gap=2)
    c.label(f(math.log10(0.3855), 8.7), r"{}^{7}\mathrm{Be}", pos="left", gap=2)
    c.label(f(math.log10(1.445), 6.6), r"\mathrm{pep}", pos="right", gap=2)
    for j, (name, e0) in enumerate((("gallium", GA), ("chlorine", CL), ("water", WATER))):
        y = 13.6 - 0.75 * j
        c.arrow(f(math.log10(e0), y), f(XR[1], y), color="mutedtext", width=style.VECTOR)
        c.path([f(math.log10(e0), y - 0.25), f(math.log10(e0), y + 0.25)], color="mutedtext", width=style.VECTOR)
        c.text(f(math.log10(e0), y), name, pos="left", gap=2, color="mutedtext")
