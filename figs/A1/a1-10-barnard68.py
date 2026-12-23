"""A1, Chapter 10, fig:mwy-barnard68. The dark cloud Barnard 68 in visible light and in the near infrared, the same
field of 4.9 arcminutes, from data/A1/milky-way-images.

(a) Visible light: the VLT, FORS1, B, V and I bands, March 1999 (ESO eso0102a, eso2001b68), the grid
barnard68-visible-cut-eso0102a.csv, a cut of 3000 x 3000 pixels of the image in means of 15 x 15 blocks (200 x 200,
1.4670 arcseconds a pixel). (b) Near infrared: the NTT, SOFI, J, H and Ks bands, 8 to 9 March 1999 (ESO eso9934a,
eso1999b68), the grid barnard68-infrared-eso9934a.csv (200 x 200, 1.4621 arcseconds a pixel). The cut of (a) was made
to match the field of (b), and the two grids line up to the pixel. North is up and east is left in both. Both are drawn
as negatives in three levels, so that the stars are dark dots on white, and the cloud, which hides the stars behind it,
is a white patch.

Row 0 of the infrared grid is the bright top edge of the ESO picture (its mean is about twice that of row 1), so both
panels show rows 1 to 199. The bars show one arcminute at the scale of each grid. The program checks that the middle of the field holds no star
in (a), and that in (b) stars show through it: more than 1 percent of its pixels are above the lowest level.
"""

import os

import numpy as np

from phb.figlib import FULL, figure, style

from _a1_09 import negative
from _a1_10 import DATA, rows

IMAGES = os.path.join(DATA, "milky-way-images", "extract")
PANELS = [("barnard68-visible-cut-eso0102a.csv", (60, 110, 180), "visible light"),
          ("barnard68-infrared-eso9934a.csv", (85, 120, 180), "infrared")]


def grid(name: str):
    """The grey grid `name` of data/A1/milky-way-images as an array of 0 to 255, row 0 at the top, and its row of
    images.csv."""
    info = next(r for r in rows(os.path.join(IMAGES, "images.csv")) if r["file"] == name)
    img = np.zeros((int(info["grid_h"]), int(info["grid_w"])), dtype=float)
    with open(os.path.join(IMAGES, name), encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#") or line.startswith("row"):
                continue
            r, c0, h = line.strip().split(",")
            v = list(bytes.fromhex(h))
            img[int(r), int(c0): int(c0) + len(v)] = v
    return img, info


GRIDS = [grid(name) for name, _, _ in PANELS]
for (img, info), (_, edges, _) in zip(GRIDS, PANELS, strict=True):
    assert img.shape == (200, 200) and abs(float(info["north_deg"])) < 0.5
    assert abs(200 * float(info["scale_x"]) / 60 - 4.88) < 0.02          # the field, arcminutes
MIDDLE = [(img[70:130, 70:130] > edges[0]).mean() for (img, _), (_, edges, _) in zip(GRIDS, PANELS, strict=True)]
assert MIDDLE[0] < 0.005 and MIDDLE[1] > 0.01, MIDDLE
# Row 0 of the infrared grid is the bright top edge of the ESO picture, not sky: its mean is far above that of row 1.
# It is left out of both panels, so that they still line up; each panel shows rows 1 to 199.
assert GRIDS[1][0][0].mean() > 1.5 * GRIDS[1][0][1].mean()
GRIDS = [(img[1:], info) for img, info in GRIDS]

ALT = ("Two square pictures of the same patch of sky side by side, drawn as negatives, so that stars are dark dots on "
       "white. Left, in visible light: dots crowd the edges, and a large white blob with no stars at all fills most of "
       "the middle. Right, in the infrared: dots cover the whole square, a little thinner in the middle, so the blob is "
       "gone. A bar under each picture shows one arcminute, about a fifth of its width.")


@figure("a1-10-barnard68", size=(FULL, 3.0), panels=2, alt=ALT)
def barnard68(*cs):
    for c, (img, info), (_, edges, caption) in zip(cs, GRIDS, PANELS, strict=True):
        c.view(0, 200.3, -215, 0)
        negative(c, img, edges)
        c.polygon([(0, 0), (200, 0), (200, -199), (0, -199)], color="ink", width=style.AXIS)
        bar = 60 / float(info["scale_x"])
        y = -206
        c.path([(5, y), (5 + bar, y)], color="ink", width=style.CURVE)
        c.text((5 + bar, y), "1 arcminute", pos="right", gap=3)
        c.caption = caption
