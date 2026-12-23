"""A1, Chapter 10, fig:mwy-sky. The whole band of the Milky Way in galactic coordinates, in visible light and in the
near infrared, cut to the latitudes from about -45 to +45 degrees.

(a) The all-sky panorama of S. Brunier for ESO (eso0932a, eso2009panorama), image sky-visible-eso0932a.csv of
data/A1/milky-way-images: the grey grid of 20 x 20 blocks (300 x 150), whose galactic longitude and latitude were fitted
to the 168 stars of the Bright Star Catalogue brighter than V = 3 (rms 0.66 degrees). (b) The map of COBE DIRBE at
2.2 micrometres (cobe1997dirbe), sky-nir-dirbe-2p2um.csv, averaged onto the same grid, so that a pixel of (b) is the
same patch of sky as the pixel of (a) above it; the grey level is the logarithm of the intensity. Both are drawn as
negatives, so that the brightest sky is the darkest. The dots at high latitude in (b) are single bright stars.

The longitude of each column and the latitude of each row are sky-axes.csv. The longitude grows to the left, with
l = 0, the direction of the centre of the Galaxy, near the middle. The four constellations of the text are named above
(a) at the longitude of a bright star of each: Capella (Auriga), Deneb (Cygnus), Antares (Scorpius) and Nunki
(Sagittarius), from sky-stars.csv. The program checks that the infrared light peaks within 2 degrees of the plane and
within 10 degrees of l = 0, the bulge, and that in visible light the band is brighter than the sky at |b| > 30.
"""

import os

import numpy as np

from phb.figlib import FULL, figure, style

from _a1_09 import negative
from _a1_10 import DATA, rows

IMAGES = os.path.join(DATA, "milky-way-images", "extract")
TOP, BOTTOM = 35, 111                    # the rows kept, b from +45 to -45
EDGES_V = (14, 20, 30, 45, 70, 110)
EDGES_IR = (100, 125, 150, 175, 200, 225)


def grid(name: str) -> np.ndarray:
    """The grey grid `name` of data/A1/milky-way-images as an array of 0 to 255, row 0 at the top."""
    info = next(r for r in rows(os.path.join(IMAGES, "images.csv")) if r["file"] == name)
    img = np.zeros((int(info["grid_h"]), int(info["grid_w"])), dtype=float)
    with open(os.path.join(IMAGES, name), encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#") or line.startswith("row"):
                continue
            r, c0, h = line.strip().split(",")
            v = list(bytes.fromhex(h))
            img[int(r), int(c0): int(c0) + len(v)] = v
    return img


VIS = grid("sky-visible-eso0932a.csv")
NIR = grid("sky-nir-dirbe-2p2um.csv")
assert VIS.shape == NIR.shape == (150, 300)
AXES = rows(os.path.join(IMAGES, "sky-axes.csv"))
LON = np.degrees(np.unwrap(np.radians([float(r["value_deg"]) for r in AXES if r["axis"] == "col"])))
LAT = np.array([float(r["value_deg"]) for r in AXES if r["axis"] == "row"])
assert len(LON) == 300 and len(LAT) == 150 and np.all(np.diff(LON) < 0) and np.all(np.diff(LAT) < 0)
H = BOTTOM - TOP


def x_of(lon: float) -> float:
    """The x of the drawing at the longitude lon (degrees, -180 to 180 or 0 to 360)."""
    lon = lon - 360 if lon > LON[0] else lon
    return float(np.interp(lon, LON[::-1], np.arange(300)[::-1])) + 0.5


def y_of(lat: float) -> float:
    """The y of the drawing at the latitude lat (degrees)."""
    return -(float(np.interp(lat, LAT[::-1], np.arange(150)[::-1])) - TOP + 0.5)


# the infrared bulge: the brightest row and column of the means of 5 x 5 pixels around the plane
near = NIR[60:86, 100:200]
sm = np.array([[near[j:j + 5, i:i + 5].mean() for i in range(near.shape[1] - 4)] for j in range(near.shape[0] - 4)])
jb, ib = np.unravel_index(np.argmax(sm), sm.shape)
assert abs(LAT[60 + jb + 2]) < 2 and abs(LON[100 + ib + 2]) < 10, (LAT[60 + jb + 2], LON[100 + ib + 2])
band = VIS[np.abs(LAT) < 10].mean()
high = VIS[np.abs(LAT) > 30].mean()
assert band > 2 * high, (band, high)
assert LAT[TOP] > 44 and LAT[BOTTOM - 1] < -44

STARS = {int(r["hr"]): (float(r["l_deg"]), float(r["b_deg"])) for r in rows(os.path.join(IMAGES, "sky-stars.csv"))}
NAMES = [("Auriga", 1708, "center"), ("Cygnus", 7924, "left"), ("Sagittarius", 7121, "left"),
         ("Scorpius", 6134, "right")]
LTICKS = [(180, r"180^\circ"), (90, r"90^\circ"), (0, r"0^\circ"), (-90, r"270^\circ")]
BTICKS = [(30, r"30^\circ"), (0, r"0^\circ"), (-30, r"-30^\circ")]

ALT = ("Two long maps of the sky, one above the other, both drawn as negatives so that bright sky is dark. Each shows "
       "the Milky Way as a band along its middle. In the upper map, in visible light, the band is ragged, split by "
       "dark lanes, and widest and darkest near the middle, under the names Sagittarius and Scorpius; it is faint at "
       "the left end, under Auriga. Cygnus is named left of the middle. In the lower map, in the infrared, the band "
       "is smooth and thin, and a dark oval, the bulge, sits at its centre. Longitudes of 180, 90, 0 and 270 degrees "
       "are marked below, and latitudes of 30, 0 and -30 degrees at the left.")


def frame(c, ticks_below: bool):
    """The edge of a panel, its latitude ticks and, for the lower panel, the longitude ticks."""
    c.polygon([(0, 0), (300, 0), (300, -H), (0, -H)], color="ink", width=style.AXIS)
    for b, lab in BTICKS:
        y = y_of(b)
        c.segment((-2.5, y), (0, y), color="ink", width=style.AXIS)
        c.label((-2.5, y), lab, pos="left", gap=1, tick=True)
    for lon, lab in LTICKS:
        x = x_of(lon)
        c.segment((x, -H), (x, -H - 2.5), color="ink", width=style.AXIS)
        if ticks_below:
            c.label((x, -H - 2.5), lab, pos="below", gap=1, tick=True)


@figure("a1-10-sky", size=(FULL, 3.4), panels=2, cols=1, alt=ALT)
def sky(a, b):
    a.view(-18, 301, -H - 3, 10)
    negative(a, VIS[TOP:BOTTOM], EDGES_V)
    frame(a, False)
    for name, hr, pos in NAMES:
        x = x_of(STARS[hr][0])
        a.segment((x, 0), (x, 2.5), color="ink", width=style.AXIS)
        a.text((x, 2.5), name, pos="above" if pos == "center" else "above " + pos, gap=1)
    a.caption = "visible light"
    b.view(-18, 301, -H - 12, 1)
    negative(b, NIR[TOP:BOTTOM], EDGES_IR)
    frame(b, True)
    x0, y0 = x_of(0), y_of(9)
    b.segment((x0, y0), (x0, y_of(24)), color="ink", width=style.CTRL)
    b.text((x0, y_of(24)), "bulge", pos="above", gap=1)
    b.caption = "infrared, 2.2 micrometres"
