"""A1, Chapter 9, fig:die-eht. The two black holes seen by the Event Horizon Telescope at 1.3 mm, from data/A1/
eht-images: M87* (eht2019, ESO image eso1907a, observed April 2017) and Sagittarius A* (eht2022, ESO image
eso2208-eht-mwa, observed April 2017). Each grey grid covers 100 microarcseconds, and is drawn as a negative in seven
levels, the same for both, so that the brightest part of the ring is the darkest. North is up and east is left. The faint glow around
each ring, which reaches the edges of the cut for Sgr A*, is below the first level and stays white.

The two panels are drawn in microarcseconds, centred on the ring fitted by fetch.py. The scale of each grid comes
from the published ring diameter, 42 +- 3 microarcseconds for M87* (eht2019) and 51.8 +- 2.3 for Sgr A* (eht2022),
so the bar of 50 microarcseconds under each panel is uncertain by 7 and 4 percent. The program checks that the
fitted ring has the published diameter in this scale, and that the middle of each ring is darker than the ring.
"""

import os

import numpy as np

from phb.figlib import figure, style

from _a1_09 import DATA, negative, rows

EXTRACT = os.path.join(DATA, "eht-images", "extract")
INFO = {r["file"]: r for r in rows(os.path.join(EXTRACT, "images.csv"))}
PANELS = [("m87-eso1907a.csv", "M87*"), ("sgra-eso2208-eht-mwa.csv", "Sagittarius A*")]
EDGES = (45, 70, 95, 120, 150, 185, 220)   # the first above the glow at the edges of the field
BAR = 50.0                      # microarcseconds


def grid(name: str) -> np.ndarray:
    """The grey grid `name` of data/A1/eht-images as an array of 0 to 255, row 0 at the top."""
    info = INFO[name]
    img = np.zeros((int(info["grid_h"]), int(info["grid_w"])), dtype=float)
    with open(os.path.join(EXTRACT, name), encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#") or line.startswith("row"):
                continue
            r, c0, h = line.strip().split(",")
            v = list(bytes.fromhex(h))
            img[int(r), int(c0): int(c0) + len(v)] = v
    return img


IMGS = [grid(name) for name, _ in PANELS]
for (name, _), img in zip(PANELS, IMGS, strict=True):
    info = INFO[name]
    assert abs(info["ring_diameter_px"] * info["uas_per_px"] - info["ring_diameter_uas"]) < 0.1
    assert abs(img.shape[1] * info["uas_per_px"] - 100) < 2 and info["north_deg"] == 0
    yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
    rr = np.hypot(xx - info["ring_x"], yy - info["ring_y"]) / (info["ring_diameter_px"] / 2)
    assert max(img[0].max(), img[-1].max(), img[:, 0].max(), img[:, -1].max()) < EDGES[0]
    assert img[rr < 0.3].mean() < 0.5 * img[(rr > 0.85) & (rr < 1.15)].mean()

ALT = ("Two pictures side by side, drawn as negatives so that the brightest light is darkest. Left, M87*: a thick "
       "dark ring around a pale middle, darkest at the bottom. Right, Sagittarius A*: a ring of about the same size "
       "with three dark knots around a pale middle. Under each picture a bar shows 50 microarcseconds, a little "
       "more than the diameter of the ring of M87*.")


@figure("a1-09-eht", size=(4.25, 2.6), panels=2, alt=ALT)
def eht(*cs):
    for c, (name, title), img in zip(cs, PANELS, IMGS, strict=True):
        info = INFO[name]
        step = info["uas_per_px"]
        c.view(-52, 52, -68, 52)
        negative(c, img, EDGES, x0=-info["ring_x"] * step, y0=info["ring_y"] * step, step=step)
        y = -56
        c.path([(-BAR / 2, y), (BAR / 2, y)], color="ink", width=style.CURVE)
        c.label((0, y), r"50\ \mu\mathrm{as}", pos="below", gap=2)
        c.caption = title
