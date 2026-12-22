"""Q1, Chapter 4, fig:pho-one-photon. One photon, one electron: the energies of Einstein's equation, a scheme. An
electron at the top of the occupied levels of the metal takes the whole energy h nu of a photon; it spends the work
function phi to reach the space outside and keeps K_max = h nu - phi. The heights are those of potassium in violet
light of 404.7 nm (h nu = 3.06 eV, phi = 2.30 eV, K_max = 0.76 eV), on a scale of 1 unit per eV."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_04 import WF, photon  # noqa: E402

from phb.figlib import WIDE, figure, style  # noqa: E402

HNU, PHI = photon(404.66), WF["K"]
assert f"{HNU:.2f}" == "3.06" and f"{HNU - PHI:.2f}" == "0.76"

ALT = ("An energy scheme. On the left a shaded block is the metal; its top edge is the top of the occupied "
       "levels. A dashed horizontal line higher up, labelled outside, marks the energy of an electron at rest in "
       "the vacuum near the metal. A wavy arrow labelled h nu comes down from the upper left to a dot on the top "
       "edge. A vertical arrow rises from the dot to a level above the dashed line. Braces on the right of the "
       "arrow mark two parts: phi from the top of the metal to the dashed line, the larger part, and K max from "
       "the dashed line to the tip of the arrow.")


@figure("q1-04-one-photon", size=(WIDE, 2.6), alt=ALT)
def one_photon(c):
    c.region([(-2.5, -1.2), (0.6, -1.2), (0.6, 0), (-2.5, 0)], color="muted", k=0.8)
    c.segment((-2.5, 0), (0.6, 0), color="ink", width=style.VECTOR)
    c.text((-1.0, -0.6), "metal", pos="center")
    c.segment((-2.5, PHI), (2.4, PHI), color="ink", width=style.CTRL, dash="dashed")
    c.text((2.4, PHI), "outside", pos="right")
    p0, p1 = (-2.2, 1.5), (-0.1, 0.1)
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    ln = math.hypot(dx, dy)
    pts = [(p0[0] + dx * s / 60 - 0.08 * dy / ln * math.sin(2 * math.pi * 6 * s / 60),
            p0[1] + dy * s / 60 + 0.08 * dx / ln * math.sin(2 * math.pi * 6 * s / 60)) for s in range(61)]
    c.path(pts[:-5], color="accent", width=style.VECTOR)
    c.arrow(pts[-6], p1, color="accent", width=style.VECTOR)
    c.label(p0, r"h\nu", pos="above", color="accent")
    c.point((0.0, 0.0), color="ink", r=2.2)
    c.arrow((0.0, 0.0), (0.0, HNU), color="accent", width=style.CURVE)
    c.point((0.0, HNU), color="ink", r=2.2)
    c.brace((0.25, PHI), (0.25, 0.0), r"\phi")
    c.brace((0.25, HNU), (0.25, PHI), r"K_\mathrm{max}")
