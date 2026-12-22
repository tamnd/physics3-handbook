"""A1, Chapter 7, fig:str-opening. The Sun on 8 May 2024 at 00:00 UT, by the Solar Dynamics Observatory: a, in
visible light (HMI continuum, flattened, so the darkening towards the limb is taken out); b, at 17.1 nm (AIA 171) six
minutes later. Both come from data/A1/sdo-hmi, 256 x 256 grey images made from the browse JPEGs, north up. Courtesy
of NASA/SDO and the AIA, EVE, and HMI science teams.

Panel a draws the disk in one light grey and the pixels darker than the disk in three steps (penumbra and umbra).
Panel b is a negative: the brighter the gas, the darker the accent, in seven steps, from the 2 x 2 means of the
image, inside 1.24 radii of the centre (the label of the browse image, in a corner, is left out). Both disks are
drawn at the same size, one radius of the Sun to the unit.

The program checks what the caption and the ALT say: the large group 13664 sits south of the centre and west of the
central meridian, with its umbra darker than a third of the disk; in b the gas over the group is among the brightest
of the disk.
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint

from _a1_07 import rows, runs, sdo_image, sdo_info, SDO

import os

HMI, AIA = "hmi-20240508.csv", "aia171-20240508.csv"
W = 1.3                       # the half-width of each panel, in radii of the Sun


def frame(name):
    info = sdo_info(name)
    yy, xx = np.mgrid[0:256, 0:256]
    x = (xx - info["x_c_256"]) / info["r_256"]
    y = (info["y_c_256"] - yy) / info["r_256"]
    return info, x, y


# panel a: the levels of the dark pixels of the disk
H = sdo_image(HMI)
HI, HX, HY = frame(HMI)
HR = np.hypot(HX, HY)
DISK = float(np.median(H[HR < 0.97]))
H_EDGES = (80, 150, 185)
H_LEV = np.where(HR < 0.985, np.searchsorted(H_EDGES, H, side="right"), -1)
H_LEV[H_LEV >= 3] = -1                     # the disk itself is one circle
H_SHADE = ("ink", tint("ink", 0.45), tint("ink", 0.68))
assert 195 <= DISK <= 210

SPOT = [r for r in rows(os.path.join(SDO, "spots.csv")) if r["date"] == "2024-05-08" and r["spot"] == "main"][0]
SX, SY = SPOT["x_R_256"], SPOT["y_R_256"]
assert SX > 0.1 and SY < -0.25            # west of the central meridian, south of the centre
near = np.hypot(HX - SX, HY - SY) < 0.06
assert H[near].min() < DISK / 3

# panel b: the 2 x 2 means of the AIA image, in seven levels
A = sdo_image(AIA)
AI, AX, AY = frame(AIA)
A2 = A.reshape(128, 2, 128, 2).mean(axis=(1, 3))
AX2 = AX.reshape(128, 2, 128, 2).mean(axis=(1, 3))
AY2 = AY.reshape(128, 2, 128, 2).mean(axis=(1, 3))
AR2 = np.hypot(AX2, AY2)
A_EDGES = (20, 36, 58, 85, 115, 150, 195)
A_LEV = np.searchsorted(A_EDGES, A2, side="right") - 1      # -1 below the first edge: white
A_LEV[AR2 > 1.24] = -1
A_SHADE = tuple(tint("accent", k) for k in (0.9, 0.78, 0.62, 0.45, 0.28, 0.1)) + ("accent!70!black",)
over = np.hypot(AX2 - SX, AY2 - SY) < 0.12
assert np.percentile(A2[over], 90) > np.percentile(A2[AR2 < 0.95], 95)

ALT = ("Two images of the Sun on 8 May 2024, side by side, at the same size. a, in visible light: a smooth pale grey "
       "disk with a few dark spots. The largest group, region 13664, sits below and right of the centre: a cluster "
       "of black cores with grey rims. A few small spots lie elsewhere on the disk. b, in far-ultraviolet light at "
       "17.1 nanometres, drawn as a negative, so that bright gas is dark: the disk is mottled, with dark tangles of "
       "loops over the spot groups, the largest a band across the middle over region 13664, and a fainter haze of "
       "loops reaching past the edge of the disk.")


def draw_runs(c, lev, info_x0, info_y0, step, shades):
    """Fill the runs of each level: a cell (j, i) covers step pixels from the corner (info_x0, info_y0) in radii."""
    for j, i, e, s in runs(lev):
        y1 = info_y0 - j * step
        y0 = y1 - step * 1.3
        x0 = info_x0 + i * step
        x1 = info_x0 + (e + 1) * step + 0.3 * step
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=shades[s], color=None)


@figure("a1-07-opening", size=(FULL, 2.75), panels=2, alt=ALT)
def opening(a, b):
    for c in (a, b):
        c.view(-W, W, -W, W)
    t = np.linspace(0, 2 * np.pi, 241)
    disk = np.stack([np.cos(t), np.sin(t)], axis=1)
    a.polygon(disk, fill=tint("ink", 0.85), color="muted", width=style.CONSTR)
    r = HI["r_256"]
    draw_runs(a, H_LEV, -HI["x_c_256"] / r, HI["y_c_256"] / r, 1 / r, H_SHADE)
    a.segment((SX + 0.07, SY - 0.07), (0.62, -1.08), color="ink", width=style.CTRL)
    a.text((0.62, -1.08), "13664", pos="below", gap=1)
    a.caption = "visible light"
    r = AI["r_256"] / 2
    draw_runs(b, A_LEV, -AI["x_c_256"] / AI["r_256"], AI["y_c_256"] / AI["r_256"], 1 / r, A_SHADE)
    b.caption = r"17.1 nm"
