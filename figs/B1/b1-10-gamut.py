"""B1, Chapter 10, fig:col-gamut, Section 5 (the colours a screen can show), exr:col-yellow-gap. The chart of
chromaticity of the CIE (2 degrees) from the cone curves of data/B1/cone-fundamentals with the matrix of CIE 170-2
(_b1_10.xyz, chroma). The curved edge holds the pure lines from 390 to 700 nm in steps of 5 nm, with some marked;
the dashed line joins 390 and 700 nm. The triangle joins 630, 530 and 465 nm and covers 0.638 of the area inside the
edge. W is equal power at each wavelength, (1/3, 1/3)."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_10 import WHITE, chroma

ALT = ("A chart with x from 0 to 0.8 across and y from 0 to 0.9 up. A curved edge shaped like a horseshoe runs from "
       "the lower left up to a peak near x equal to 0.1, y equal to 0.84, and down to the right to x equal to "
       "0.72, y equal to 0.28. Points on it are marked with wavelengths in nanometres: 480, 490 and 500 on the "
       "left side, 510, 520 and 540 near the top, 560, 580 and 600 down the right side. A dashed straight line "
       "closes the bottom. A shaded triangle has its corners on the edge at 630, 530 and 465 nanometres; it covers "
       "most but not all of the area, leaving out a wide region near 500 and thin slivers elsewhere. A point "
       "labelled W lies near the middle.")

LOCUS = [chroma(lam) for lam in range(390, 705, 5)]
TRI = [chroma(630), chroma(530), chroma(465)]


def area(p):
    return 0.5 * abs(sum(p[i][0] * p[i - 1][1] - p[i - 1][0] * p[i][1] for i in range(len(p))))


assert round(area(TRI) / area(LOCUS), 3) == 0.638


def out(p):
    return math.degrees(math.atan2(p[1] - WHITE[1], p[0] - WHITE[0]))


@figure("b1-10-gamut", size=(3.6, 3.6), aspect="auto", alt=ALT)
def gamut(c):
    ph.plot_frame(c, 0, 0.8, 0, 0.9, x="x", y="y", xticks=[0, 0.2, 0.4, 0.6, 0.8], yticks=[0, 0.2, 0.4, 0.6, 0.8],
                  grid=True)
    c.region(TRI, color="accent", k=0.8, edge="accent")
    c.curve(LOCUS, color="ink", width=1.2)
    c.segment(LOCUS[0], LOCUS[-1], color="ink", width=0.6, dash="dashed")
    for lam in (480, 490, 500, 510, 520, 540, 560, 580, 600):
        p = chroma(lam)
        c.point(p, r=1.4)
        c.text(p, str(lam), pos="right" if lam in (490, 500, 510) else out(p))  # inside, clear of the y axis
    for lam, p in zip((630, 530, 465), TRI):
        c.point(p, r=2.0, color="accent")
        c.text(p, str(lam), pos=out(p), color="accent")
    c.point(WHITE, r=2.0)
    c.label(WHITE, r"\mathrm{W}", pos="below right")
