"""Q1, Chapter 4, fig:pho-band-gap. The bands of a semiconductor, a scheme not to scale: a photon with h nu >= E_g
lifts an electron from the full valence band to the empty conduction band and leaves a hole; a photon with
h nu < E_g is not absorbed."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_04b import wavy  # noqa: E402

from phb.figlib import WIDE, figure, style  # noqa: E402

ALT = ("An energy scheme. A shaded horizontal band at the bottom is labelled valence band, full. An empty band "
       "higher up is labelled conduction band. The space between them is marked by a double arrow labelled E g. A "
       "wavy arrow labelled h nu comes from the left to a point at the top of the valence band. A vertical arrow "
       "rises from that point to a dot in the conduction band, and an open circle labelled hole stays at the "
       "start of the arrow. A short wavy arrow labelled h nu less than E g on the far left ends in the gap with a "
       "cross.")

V0, V1, C0, C1 = -1.4, -0.5, 0.7, 1.6   # the valence band and the conduction band
X0, X1 = 0.0, 4.2


@figure("q1-04-band-gap", size=(WIDE, 2.4), alt=ALT)
def band_gap(c):
    c.region([(X0, V0), (X1, V0), (X1, V1), (X0, V1)], color="accent", k=style.REGION_STRONG)
    c.segment((X0, V1), (X1, V1), color="accent", width=style.CURVE)
    c.polygon([(X0, C0), (X1, C0), (X1, C1), (X0, C1)], color="ink", width=style.VECTOR)
    c.text((3.0, (V0 + V1) / 2), "valence band, full", pos="center")
    c.text((3.0, (C0 + C1) / 2), "conduction band", pos="center")
    c.arrow((X1 + 0.25, V1), (X1 + 0.25, C0), both=True, width=style.CTRL)
    c.label((X1 + 0.25, (V1 + C0) / 2), r"E_\mathrm{g}", pos="right")
    wavy(c, (0.2, 0.25), (1.45, V1 + 0.05), color="accent", width=style.VECTOR, waves=3.5)
    c.label((0.95, 0.1), r"h\nu", pos="above right", color="accent")
    c.arrow((1.5, V1 + 0.08), (1.5, C0 + 0.45), color="ink", width=style.VECTOR)
    c.point((1.5, C0 + 0.45), color="ink", r=2.2)
    c.point((1.5, V1 - 0.12), color="ink", hollow=True, r=2.4)
    c.text((1.5, V1 - 0.12), "hole", pos="below", gap=4)
    wavy(c, (-1.4, 0.1), (-0.5, 0.1), color="accent", width=style.VECTOR, waves=2.5)
    c.segment((-0.45, 0.0), (-0.25, 0.2), color="ink", width=style.VECTOR)
    c.segment((-0.45, 0.2), (-0.25, 0.0), color="ink", width=style.VECTOR)
    c.label((-1.0, 0.15), r"h\nu < E_\mathrm{g}", pos="above", color="accent")
