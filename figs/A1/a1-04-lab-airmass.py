"""A1, Chapter 4, fig:tel-lab-airmass. How much fainter a star looks at the altitude a than at the zenith, the model
k (X - 1) magnitudes with the airmass X = 1/sin a of a plane-parallel atmosphere, for the extinction coefficients
k = 0.20, 0.28 and 0.40 magnitudes per airmass in V (a dry mountain, sea level on a good night, a hazy city). The band
is the altitude of Polaris from Vietnam, the latitude from Cà Mau (9.2 degrees) to Hà Giang (22.8 degrees).

The sea-level coefficient is that of Green (1992): Rayleigh 0.1451, aerosols 0.120, ozone 0.016, in sum 0.2811. The
program checks the numbers of the text: X = 2.924 and a dimming of 0.54 magnitude at 20 degrees for k = 0.28, and
1.52 and 0.44 magnitude at 9 and 23 degrees.
"""

import _a1_01 as k1
import _a1_04 as k
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

KS = ((0.20, "series1", "dashed"), (k.K_SEA, "series2", "solid"), (0.40, "series3", "dotted"))
LO, HI = k1.PLACES["Ca Mau"][0], k1.PLACES["Ha Giang"][0]

assert round(k.K_SEA, 2) == 0.28 and round(k.airmass(20), 3) == 2.924 and round(k.dimming(20), 2) == 0.54
assert round(k.dimming(9), 2) == 1.52 and round(k.dimming(23), 2) == 0.44

ALT = ("A graph of how much fainter a star looks than at the zenith, in magnitudes, against its altitude from 5 to 90 "
       "degrees, for three values of the dimming per airmass: 0.20 magnitude per airmass (dashed), 0.28 (solid) and 0.40 "
       "(dotted). The three curves are near zero above 45 degrees and rise steeply toward the horizon; at 10 "
       "degrees they reach about 1.0, 1.3 and 1.9 magnitudes. A dot marks 0.54 magnitude at 20 degrees on the solid "
       "curve. A shaded band from 9 to 23 degrees marks the altitude of Polaris seen from Vietnam.")


@figure("a1-04-lab-airmass", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def lab_airmass(c):
    x0, x1, y0, y1 = 0.0, 90.0, 0.0, 2.6
    c.region([(LO, y0), (HI, y0), (HI, y1), (LO, y1)], color="muted", k=0.85)
    ph.plot_frame(c, x0, x1, y0, y1, x="", y=r"\Delta m_V", yunit="mag", xticks=[0, 15, 30, 45, 60, 75, 90],
                  xticklabels=["0°", "15°", "30°", "45°", "60°", "75°", "90°"], yticks=[0, 0.5, 1.0, 1.5, 2.0, 2.5],
                  yticklabels=["0", "0.5", "1.0", "1.5", "2.0", "2.5"])
    c.text(((x0 + x1) / 2, y0), "altitude of the star", pos="below", gap=13)
    for kk, col, dash in KS:
        a0 = next(a / 10 for a in range(40, 900) if k.dimming(a / 10, kk) <= y1)
        pts = [(a0 + (90 - a0) * i / 300, k.dimming(a0 + (90 - a0) * i / 300, kk)) for i in range(301)]
        c.path(pts, color=col, width=1.2, dash=dash)
    c.point((20, k.dimming(20)), color="series2", r=2.0)
    c.path([(20, y0), (20, k.dimming(20))], color="muted", width=0.5, dash="dotted")
    c.text((20, 0.18), "0.54 mag at 20°", pos="left", gap=4, halo=True)
    c.text((HI, 2.42), "Polaris from Vietnam", pos="right", gap=3, color="mutedtext")
    lx, ly = 46.0, 1.75
    for i, (kk, col, dash) in enumerate(KS):
        y = ly - 0.32 * i
        c.path([(lx, y), (lx + 6, y)], color=col, width=1.2, dash=dash)
        c.text((lx + 6, y), f"k = {kk:.2f} mag per airmass", pos="right", gap=3)
