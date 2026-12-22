"""A1, Chapter 4, fig:tel-quantum-efficiency. The quantum efficiency of the eye, of film and of a CCD against the
wavelength: a labelled schematic, not measured curves.

The heights come from the sources of the text: the dark-adapted eye at its threshold uses about 10 percent of the
light that reaches the cornea (Hecht, Shlaer and Pirenne 1942); photographic film records only about 1 percent; CCDs
typically record 60 to 70 percent and the best exceed 90 percent, out to about 1 micrometre (OpenStax Astronomy 2e,
section 6.3). The shapes are smooth sketches: a bell centred on the blue-green light of Hecht and his colleagues,
510 nm, for the eye; a flat band for film; a broad bump that falls to zero near 1100 nm for the CCD. The axis of the
efficiency is logarithmic, from 0.1 to 100 percent.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

import _a1_04 as k


def eye(lam):
    return 10.0 * math.exp(-0.5 * ((lam - 510) / 40) ** 2)


def film(lam):
    return 1.0 / (1 + math.exp((lam - 640) / 12)) / (1 + math.exp((390 - lam) / 12))


def ccd(lam):
    return 90.0 * math.exp(-((lam - 650) / 230) ** 4)


assert round(eye(510)) == 10 and abs(film(510) - 1.0) < 0.01 and round(ccd(650)) == 90 and ccd(1100) < 0.1

ALT = ("A schematic graph, not measured curves, of the quantum efficiency in percent, on a logarithmic axis from "
       "0.1 to 100, against the wavelength from 350 to 1100 nanometres. The eye is a narrow bell that peaks near "
       "10 percent in blue-green light at 510 nanometres. Film is a flat band near 1 percent across the visible "
       "light. A CCD is a broad bump that reaches 90 percent in red light and falls to almost nothing near 1100 "
       "nanometres.")


def logpts(f, lam0, lam1, n=300):
    out = []
    for lam in np.linspace(lam0, lam1, n):
        v = f(lam)
        if v > 0.1:
            out.append((lam, math.log10(v)))
    return out


@figure("a1-04-quantum-efficiency", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def quantum_efficiency(c):
    fr = ph.Frame(c, (350, 1100), (-1, 2), box=(350, -1, 1100, 2))
    fr.axes(r"\lambda", r"\eta", "nm", r"\%", xticks=range(400, 1101, 100), yticks=(-1, 0, 1, 2),
            yticklabels=("0.1", "1", "10", "100"), over=(30, 0.15))
    items = (("eye", "series1", "solid", style.CURVE), ("film", "series2", "dashed", style.CURVE),
             ("CCD", "series3", "dotted", style.CURVE))
    for f, (name, col, dash, w) in zip((eye, film, ccd), items):
        pts = logpts(f, 350, 1100)
        c.path(fr.pts([p[0] for p in pts], [p[1] for p in pts]), color=col, width=w, dash=dash)
    k.legend(c, (1150, 1.7), items, 0.45, 60)
    c.text((1150, -0.6), "schematic", pos="right", color="muted", gap=0)
