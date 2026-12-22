"""A1, Chapter 5, fig:spc-shift-scale. How large the Doppler shifts of astronomy are: speeds along the line of sight
on a log scale from 0.1 to 100 000 km/s (bottom), and the shift of the line H-alpha (656.28 nm in air) that each speed
gives by eq:spc-radial-velocity (top).

The marks: the edge of the Sun, 2.0 km/s (ex:spc-sun-edge); the Earth on its orbit, 29.8 km/s (ex:sky-orbit-speed);
the mean radial velocity of the Hyades, 39.42 km/s, and the speed of Barnard's star along the line of sight, 110.47
km/s, both from Gaia DR3 as in sec:dst-motions; and a galaxy with the redshift z = 0.02 (fig:spc-redshift-comb),
z c = 5996 km/s. The size of the speed counts here, not its sign. Beyond 0.1 c (shaded) the first-order formula is off
by about 5 percent or more. The program checks the shifts that the caption gives.
"""

import math

import _a1_05 as k
from phb.figlib import FULL, figure

L0 = k.H_ALPHA
MARKS = [(2.0, "edge of the Sun", 0.35, "left"), (29.8, "the Earth on its orbit", 0.75, "left"),
         (39.42, "the Hyades", 1.05, "right"), (110.47, "Barnard's star", 0.35, "right"),
         (0.02 * k.C_KMS, "a galaxy, $z = 0.02$", 0.75, "left")]
DL = [L0 * v / k.C_KMS for v, *_ in MARKS]
assert [round(x, 4) for x in DL] == [0.0044, 0.0652, 0.0863, 0.2418, 13.1256]
A, B = -1.0, 5.0             # log10 of the ends of the axis, km/s
W, TOP = 4.6, 1.3            # the width of the axis and the height of the top axis, inches


def X(v: float) -> float:
    return W * (math.log10(v) - A) / (B - A)


ALT = ("A horizontal scale of speed along the line of sight, from 0.1 to 100 000 km/s on a log scale, with a second "
       "scale above it of the shift of the line H-alpha, from 0.0001 to 100 nm. Marks stand at the edge of the Sun, "
       "2 km/s; the Earth on its orbit, 30 km/s; the Hyades, 39 km/s; Barnard's star, 110 km/s; and a galaxy with "
       "redshift 0.02, 6000 km/s. The part of the scale beyond 30 000 km/s, a tenth of the speed of light, is shaded.")


@figure("a1-05-shift-scale", size=(FULL, 1.9), alt=ALT)
def shift_scale(c):
    x01 = X(0.1 * k.C_KMS)
    c.polygon([(x01, 0), (W, 0), (W, TOP), (x01, TOP)], fill="ink!8", color=None)
    c.label(((x01 + W) / 2, TOP / 2), r"v > 0.1\,c", pos="center")
    c.path([(0, 0), (W, 0)], color="ink", width=0.5)
    c.path([(0, TOP), (W, TOP)], color="ink", width=0.5)
    for e in range(-1, 6):
        c.tick((X(10.0 ** e), 0), (0, 1))
        lab = f"{10.0 ** e:g}" if e < 4 else rf"10^{e}"
        c.label((X(10.0 ** e), 0), lab, pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((W, 0), r"|v_\mathrm{r}|\ (\mathrm{km/s})", pos="right", gap=4)
    for e in range(-4, 3):
        dl = 10.0 ** e
        x = X(dl * k.C_KMS / L0)
        if 0 <= x <= W:
            c.tick((x, TOP), (0, -1))
            c.label((x, TOP), f"{dl:g}", pos="above", size="footnotesize", gap=2.6, tick=True)
    c.label((W, TOP), r"\Delta\lambda\ (\mathrm{nm})", pos="right", gap=4)
    for v, words, h, pos in MARKS:
        c.path([(X(v), 0), (X(v), h)], color="accent", width=0.6)
        c.point((X(v), h), color="accent", r=1.6)
        c.text((X(v), h), words, pos=pos, gap=3)
