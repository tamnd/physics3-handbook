"""Q1, Chapter 9, fig:frh-sticker-lab. (a) The set-up of lab:frh-sticker-threshold, not to scale: a sticker on the
floor of a dark box, an LED 3 cm above it, and a phone camera that looks in through a hole in the lid. (b) Simulated
readings: the pixel value of the sticker (green channel, 0 to 255) in a photograph taken 5 s after a 10 s charge,
against the photon energy of the LED. The simulation takes the dark reading as 4, adds 1.5 times the excitation of
data/Q1/matsuzawa1996 at the LED wavelength (0 above 450 nm, where the curve ends) for equal numbers of photons, and
scatter of 2.5 (Gaussian, seed 9); three readings per LED. The dashed line is the mean dark reading. The program
checks the means of the table in the text.
"""

import random

from _q1_01 import rows, wl_rgb

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Panel a: a sketch of a box drawn in outline. A green sticker lies on its floor. An LED on a short "
       "stand shines down on it from 3 cm above, and a phone at a hole in the lid looks down at the sticker. Panel b, "
       "marked simulated: the pixel value from 0 to 140 against the photon energy from 1.8 to 3.2 eV. Three small "
       "dots for each LED: near the dashed dark level of about 5 at 1.97 eV and 2.36 eV, near 63 at 2.76 eV and near "
       "124 at 3.06 eV.")

HC = 1239.841984
EXC = {float(r["wavelength_nm"]): float(r["relative_intensity"]) for r in rows("matsuzawa1996", "excitation")}
RNG = random.Random(9)
RUNS = ((0, 1), (630, 1), (630, 2), (525, 1), (450, 1), (405, 1))    # LED wavelength (0: no LED), current factor
READ = {}
for lam, cur in RUNS:
    x = EXC.get(lam, 0.0) * cur if 0 < lam <= 450 else 0.0
    READ[(lam, cur)] = [round(4 + 1.5 * x + RNG.gauss(0, 2.5)) for _ in range(3)]
MEAN = {k: sum(v) / 3 for k, v in READ.items()}
assert [READ[k] for k in RUNS] == [[2, 5, 7], [8, 7, 4], [5, 3, 1], [3, 6, 5], [64, 62, 64], [123, 124, 126]]
assert [f"{MEAN[k]:.1f}" for k in RUNS] == ["4.7", "6.3", "3.0", "4.7", "63.3", "124.3"]


@figure("q1-09-sticker-lab", size=(FULL, 2.8), panels=2, ratios=(0.8, 1.2), share=False, alt=ALT)
def sticker_lab(a, b):
    a.polygon([(0.2, 0.2), (3.4, 0.2), (3.4, 3.2), (0.2, 3.2)], color="ink", width=style.VECTOR)
    a.polygon([(1.2, 0.2), (2.2, 0.2), (2.2, 0.32), (1.2, 0.32)], fill=wl_rgb(520), color="ink", width=style.CTRL)
    a.text((1.7, 0.2), "sticker", pos="below", size="footnotesize", gap=3)
    a.segment((0.6, 0.2), (0.6, 1.6), color="ink", width=style.CTRL)
    a.segment((0.6, 1.6), (1.15, 1.6), color="ink", width=style.CTRL)
    a.circle((1.25, 1.55), 0.12, color="ink", fill=wl_rgb(405), width=style.CTRL)
    a.text((0.6, 1.6), "LED", pos="above", size="footnotesize", gap=3)
    for x in (1.3, 2.1):
        a.segment((1.25, 1.43), (x, 0.38), color=wl_rgb(405), width=style.CTRL, dash="dashed")
    a.path([(2.75, 0.32), (2.75, 1.55)], color="ink", width=style.CONSTR, arrow="<->")
    a.label((2.75, 0.93), r"3\ \mathrm{cm}", pos="right", size="footnotesize", gap=2)
    a.polygon([(1.3, 3.2), (2.6, 3.2), (2.6, 3.45), (1.3, 3.45)], fill="light", color="ink", width=style.CTRL)
    a.segment((1.85, 3.2), (1.85, 3.05), color="ink", width=2.0)
    a.text((2.6, 3.32), "phone", pos="right", size="footnotesize", gap=3)
    a.caption = "dark box"
    g = ph.Frame(b, (1.8, 3.2), (0, 140), box=(0, 0, 4.6, 3.2))
    g.axes("E_\\mathrm{ph}", "", "eV", "", xticks=[1.8, 2.2, 2.6, 3.0], xticklabels=["1.8", "2.2", "2.6", "3.0"],
           yticks=range(0, 141, 40), grid=False)
    b.text(g(1.8, 140) + (0.1, 0.15), "pixel value", pos="right", size="footnotesize")
    dark = MEAN[(0, 1)]
    b.segment(g(1.8, dark), g(3.2, dark), color="muted", width=style.CTRL, dash="dashed")
    for lam, cur in RUNS[1:]:
        if cur != 1:
            continue
        e = HC / lam
        for k, v in enumerate(READ[(lam, cur)]):
            b.point(g(e + 0.025 * (k - 1), v), color="ink", r=1.8)
    b.text(g(2.0, 110), "simulated", pos="center", size="footnotesize", color="muted", gap=0)
    b.caption = "glow 5 s later"
