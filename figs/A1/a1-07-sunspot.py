"""A1, Chapter 7, fig:str-sunspot. The group of spots NOAA 13664 on 8 May 2024 at 00:00 TAI, by the HMI of SDO
(data/A1/hmi-jsoc). a, in visible light (ic-spot.csv: means of 2 x 2 pixels of the 4096 image, about 1 arcsec), drawn
in levels of the local photosphere: the umbra darker than 0.35 of it, the penumbra from 0.35 to 0.78 in two steps
(the grey values are not calibrated, so the levels are only a guide). b,
the line-of-sight magnetic field over the same box (m-spot.csv, pixels of 2.016 arcsec), in gauss: accent where it
points towards us, ink where it points away, white below 100 G. Both boxes are 325 x 195 arcsec, north up and west to
the right; at the distance of the Sun 1 arcsec is 731.6 km. The disk of the Earth (12 742 km, 17.4 arcsec) and a bar of
50 000 km give the scale. Courtesy of NASA/SDO and the AIA, EVE, and HMI science teams.

The program checks what the caption and the text say: the box spans more than 200 000 km; the strongest field is
between 1500 and 2000 G and lies in an umbra; the umbrae carry both signs of the field; and the field is weak (below
100 G) over most of the photosphere around the group.
"""

import os

import numpy as np

from phb.figlib import FULL, figure, style, tint

from _a1_07 import JSOC, KM_PER_ARCSEC, fill_levels, hex_image, jsoc_info, magnetogram

INFO = jsoc_info()
AS = INFO["arcsec_per_px"] * 2                   # arcsec per cell of ic-spot.csv
IC = hex_image(os.path.join(JSOC, "ic-spot.csv"), (192, 320)).astype(float)
W, H = 320 * AS, 192 * AS                         # the box in arcsec
QUIET = float(np.median(IC))                      # most of the box is photosphere
FRAC = IC / QUIET
LEV = np.select([FRAC < 0.35, FRAC < 0.6, FRAC < 0.78], [0, 1, 2], -1)
IC_SHADES = ("ink", tint("ink", 0.45), tint("ink", 0.7))
assert W * KM_PER_ARCSEC > 2.0e5 and 320 <= W <= 330

B = magnetogram()
MS = INFO["m_cdelt_arcsec"]
BW, BH = 160 * MS, 96 * MS
B_EDGES = (-800, -300, -100, 100, 300, 800)
BLEV = np.searchsorted(B_EDGES, B, side="right")          # 0..6, 3 is |B| < 100 G
BLEV = np.where(BLEV == 3, -1, np.where(BLEV > 3, BLEV - 1, BLEV))
B_SHADES = ("ink", tint("ink", 0.4), tint("ink", 0.72), tint("accent", 0.72), tint("accent", 0.4), "accent")
assert 1500 < np.abs(B).max() < 2000
assert (np.abs(B) < 100).mean() > 0.5

# the strongest field sits in an umbra of panel a (the 2 x 2 cells of ic-spot over that magnetogram pixel)
i, j = np.unravel_index(np.argmax(np.abs(B)), B.shape)
xa, ya = -BW / 2 + (j + 0.5) * MS, BH / 2 - (i + 0.5) * MS
ci, cj = int((H / 2 - ya) / AS), int((xa + W / 2) / AS)
assert FRAC[ci - 2: ci + 3, cj - 2: cj + 3].min() < 0.35
# both signs in the umbrae
umb = []
for (ii, jj) in zip(*np.nonzero(FRAC < 0.35)):
    x, y = -W / 2 + (jj + 0.5) * AS, H / 2 - (ii + 0.5) * AS
    bi, bj = int((BH / 2 - y) / MS), int((x + BW / 2) / MS)
    if 0 <= bi < 96 and 0 <= bj < 160:
        umb.append(B[bi, bj])
umb = np.array(umb)
assert (umb > 800).sum() > 20 and (umb < -800).sum() > 20

# the darkest point of the largest umbra, and a point of penumbra beside it, for the two labels
# (the round spot at the west end of the group, more than 100 arcsec west of the middle of the box)
sm = sum(np.roll(np.roll(FRAC, di, 0), dj, 1) for di in range(-3, 4) for dj in range(-3, 4)) / 49
j0 = int((W / 2 + 100) / AS)
ui, uj = np.unravel_index(np.argmin(sm[10:-10, j0:-10]), sm[10:-10, j0:-10].shape)
ui, uj = ui + 10, uj + j0
UMBRA = (-W / 2 + (uj + 0.5) * AS, H / 2 - (ui + 0.5) * AS)
pi = ui
while pi < 191 and LEV[pi, uj] == 0:
    pi += 1
pi += 2
assert LEV[pi, uj] in (1, 2)
PENUMBRA = (UMBRA[0], H / 2 - (pi + 0.5) * AS)

EARTH = 12742 / KM_PER_ARCSEC                    # arcsec, 17.4
BAR = 5e4 / KM_PER_ARCSEC                        # 68.3 arcsec
assert abs(EARTH - 17.4) < 0.05

ALT = ("Two panels of the same patch of the Sun, a large group of sunspots. a, in visible light: a pale background "
       "with a tangle of dark patches across the middle. Each patch has black cores, the umbrae, inside grey rims, the "
       "penumbrae. A small disk marks the size of the Earth, about as wide as one of the larger umbrae, and a bar "
       "marks 50 000 kilometres, about a fifth of the width of the patch. b, the magnetic field of the same patch: "
       "white where the field is weak, red patches where it points towards us and dark grey patches where it points "
       "away. The strong patches sit over the dark spots of panel a, and both colours appear side by side within the "
       "group.")


def box(c, w, h):
    c.view(-w / 2 - 4, w / 2 + 4, -h / 2 - 26, h / 2 + 4)
    c.polygon([(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)], color="muted",
              width=style.CONSTR)


@figure("a1-07-sunspot", size=(FULL, 1.95), panels=2, alt=ALT)
def sunspot(a, b):
    box(a, W, H)
    a.polygon([(-W / 2, -H / 2), (W / 2, -H / 2), (W / 2, H / 2), (-W / 2, H / 2)], fill=tint("ink", 0.9), color=None)
    fill_levels(a, LEV, -W / 2, H / 2, AS, AS, IC_SHADES)
    a.segment(UMBRA, (UMBRA[0] - 22, UMBRA[1] + 40), color="accent", width=style.CTRL)
    a.text((UMBRA[0] - 22, UMBRA[1] + 40), "umbra", pos="above", gap=1, halo=True)
    a.segment(PENUMBRA, (PENUMBRA[0] + 4, PENUMBRA[1] - 40), color="accent", width=style.CTRL)
    a.text((PENUMBRA[0] + 4, PENUMBRA[1] - 40), "penumbra", pos="below", gap=1, halo=True)
    x0, y0 = W / 2 - BAR, -H / 2 - 14
    a.segment((x0, y0), (x0 + BAR, y0), color="ink", width=style.CURVE)
    a.text((x0, y0), "50 000 km", pos="left", gap=3)
    a.circle((-W / 2 + EARTH / 2, y0), EARTH / 2, color="ink", width=style.CTRL, fill=tint("accent", 0.35))
    a.text((-W / 2 + EARTH, y0), "Earth", pos="right", gap=3)
    a.caption = "visible light"

    box(b, BW, BH)
    fill_levels(b, BLEV, -BW / 2, BH / 2, MS, MS, B_SHADES)
    for x, col, words in ((-BW / 2, "accent", "towards us"), (10, "ink", "away from us")):
        b.polygon([(x, -BH / 2 - 20), (x + 12, -BH / 2 - 20), (x + 12, -BH / 2 - 8), (x, -BH / 2 - 8)], fill=col,
                  color=None)
        b.text((x + 12, -BH / 2 - 14), words, pos="right", gap=3)
    b.caption = "magnetic field"
