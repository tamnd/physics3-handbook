"""A1, Chapter 7, fig:str-lab-images. The five HMI images of the lab, 4, 6, 8, 10 and 12 May 2024, from data/A1/sdo-hmi
(256 x 256 grey images made from the browse JPEGs, flattened, north up, west to the right), with the spot 13664 ringed.
Each disk is drawn as in fig:str-opening: one light grey for the disk, three darker levels for the spots. Courtesy of
NASA/SDO and the AIA, EVE, and HMI science teams.

The program checks what the caption says: the ringed spot moves from the east half of the disk (left) to the west
half (right), and stays at the same height on the disk, within 0.02 radius.
"""

import numpy as np

from phb.figlib import FULL, figure, style, tint

from _a1_07 import fill_levels, lab_spots, sdo_image, sdo_info

DATES = ("2024-05-04", "2024-05-06", "2024-05-08", "2024-05-10", "2024-05-12")
SPOTS = {s["date"]: s for s in lab_spots()}
assert sorted(SPOTS) == list(DATES)
assert SPOTS[DATES[0]]["x"] < -0.5 and SPOTS[DATES[-1]]["x"] > 0.75
assert max(s["y"] for s in SPOTS.values()) - min(s["y"] for s in SPOTS.values()) < 0.02
EDGES = (80, 150, 185)
SHADES = ("ink", tint("ink", 0.45), tint("ink", 0.68))
W = 1.1

ALT = ("Five small images of the Sun in a row, two days apart, from 4 to 12 May 2024. Each is a pale disk with a few "
       "dark spots. A red ring marks one group of spots below the centre. On 4 May it is well left of the centre, "
       "near the edge; day by day it moves right at the same height, and on 12 May it is near the right edge, "
       "squeezed thin.")


def disk(c, d):
    name = "hmi-" + d.replace("-", "") + ".csv"
    img, info = sdo_image(name), sdo_info(name)
    r = info["r_256"]
    yy, xx = np.mgrid[0:256, 0:256]
    rr = np.hypot(xx - info["x_c_256"], yy - info["y_c_256"]) / r
    lev = np.where(rr < 0.985, np.searchsorted(EDGES, img, side="right"), -1)
    lev[lev >= 3] = -1
    c.view(-W, W, -W, W)
    t = np.linspace(0, 2 * np.pi, 181)
    c.polygon(np.stack([np.cos(t), np.sin(t)], axis=1), fill=tint("ink", 0.85), color="muted", width=style.CONSTR)
    fill_levels(c, lev, -(info["x_c_256"] + 0.5) / r, (info["y_c_256"] + 0.5) / r, 1 / r, 1 / r, SHADES)
    s = SPOTS[d]
    c.circle((s["x"], s["y"]), 0.13, color="accent", width=style.VECTOR)


@figure("a1-07-lab-images", size=(FULL, 1.3), panels=5, alt=ALT)
def lab_images(*cs):
    for c, d in zip(cs, DATES):
        disk(c, d)
        c.caption = f"{int(d[-2:])} May"
