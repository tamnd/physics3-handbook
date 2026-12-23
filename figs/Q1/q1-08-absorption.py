"""Q1, Chapter 8, fig:bhr-absorption. A scheme: one pair of levels gives a bright line in emission and a dark line in
absorption at the same wavelength. The levels stand for 3s and 3p of sodium, and the line on each strip sits at the
mean of the two D lines, 589.29 nm in air, from data/Q1/nist-flame-lines, on a strip from 400 nm to 700 nm. The program
checks that the step between the two levels, the mean of the D lines, is 2.104 eV, the value of Section 7.
"""

import math

from _q1_01 import rows, wl_rgb

from phb.figlib import FULL, figure, style

ALT = ("Two panels. Panel a, emission: two horizontal levels labelled E u above and E l below, a downward arrow from "
       "the upper to the lower level and a wavy arrow leaving to the right, labelled h nu. Below the levels a dark "
       "strip carries one bright yellow line. Panel b, absorption: the same two levels, a wavy arrow labelled h nu "
       "coming in from the left and an upward arrow from the lower to the upper level. Below them a strip of colours "
       "from violet to red carries one dark line at the same place as the bright line of panel a.")

HC_EV_NM = 1239.841984                      # hc in eV nm, CODATA 2022
D = [float(r["obs_wl_air_nm"]) for r in rows("nist-flame-lines", "flame-lines")
     if r["spectrum"] == "Na I" and 588 < float(r["obs_wl_air_nm"]) < 590]
assert len(D) == 2
LINE = sum(D) / 2
UP = {r["obs_wl_air_nm"]: float(r["E_upper_cm-1"]) for r in rows("nist-flame-lines", "flame-lines")
      if r["spectrum"] == "Na I"}
STEP = (4 * UP["588.995095"] + 2 * UP["589.592424"]) / 6 * HC_EV_NM * 1e-7
assert f"{LINE:.2f}" == "589.29" and f"{STEP:.3f}" == "2.104"
X0, X1 = 400.0, 700.0
W = 4.6                                     # the width of a strip
EL, EU = 1.5, 2.9                           # the heights of the two levels
AMBER = "#D9A400"                           # the photon: a darker yellow than wl_rgb, to stand out on white


def sx(lam: float) -> float:
    return W * (lam - X0) / (X1 - X0)


def wavy(c, p, q, color: str = "accent", amp: float = 0.07, waves: float = 4.0):
    """A wavy arrow of light from p to q: a sine wave along the line, with a straight tip."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    ln = math.hypot(dx, dy)
    nx, ny = -dy / ln, dx / ln
    m = 48
    pts = [(p[0] + dx * s / m + amp * nx * math.sin(2 * math.pi * waves * s / m),
            p[1] + dy * s / m + amp * ny * math.sin(2 * math.pi * waves * s / m)) for s in range(m + 1)]
    c.path(pts[:-5], color=color, width=style.VECTOR)
    c.arrow(pts[-6], q, color=color, width=style.VECTOR)


def levels(c, x0: float, x1: float):
    for y, name in ((EL, r"E_\mathrm{l}"), (EU, r"E_\mathrm{u}")):
        c.segment((x0, y), (x1, y), color="ink", width=style.CURVE)
        c.label((x0, y), name, pos="left", gap=3)


@figure("q1-08-absorption", size=(FULL, 2.0), panels=2, alt=ALT)
def absorption(a, b):
    levels(a, 0.6, 2.6)
    a.arrow((1.6, EU), (1.6, EL), color="accent", width=style.CURVE)
    wavy(a, (2.0, 2.2), (4.3, 2.2), color=AMBER)
    a.label((3.15, 2.3), r"h\nu", pos="above", gap=4)
    a.region([(0, 0), (W, 0), (W, 0.7), (0, 0.7)], color="ink", k=0.0)
    a.segment((sx(LINE), 0.05), (sx(LINE), 0.65), color=wl_rgb(LINE), width=2.0)
    a.caption = "emission"

    levels(b, 2.0, 4.0)
    wavy(b, (0.3, 2.2), (2.6, 2.2), color=AMBER)
    b.label((1.45, 2.3), r"h\nu", pos="above", gap=4)
    b.arrow((3.0, EL), (3.0, EU), color="accent", width=style.CURVE)
    n = 150
    for i in range(n):
        x = W * i / n
        b.polygon([(x, 0), (x + W / n + 0.005, 0), (x + W / n + 0.005, 0.7), (x, 0.7)],
                  fill=wl_rgb(X0 + (X1 - X0) * (i + 0.5) / n), color=None)
    b.segment((sx(LINE), 0.0), (sx(LINE), 0.7), color="ink", width=2.0)
    b.caption = "absorption"
