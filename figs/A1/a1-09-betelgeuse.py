"""A1, Chapter 9, fig:die-betelgeuse. Betelgeuse before and during its Great Dimming, by SPHERE-ZIMPOL on the VLT
(montarges2021), image eso2109a of data/A1/jwst-images: the four panels as grey grids of 3 x 3 blocks. Each panel is
cut to 160 x 160 pixels about the centre of the disk, in means of 2 x 2, and drawn as a negative in six levels, the
same for all four, so that the brightest part of the disk is the darkest. North is up and east is left (the caption
of Fig. 2 of montarges2021). The angular scale of the panels is not stated, so there is no scale bar.

The disk is the pixels above 40, and its centre is their mean place. The program checks what the caption says: in
the panels of December 2019 and January 2020 the mean of the lower right quarter of the disk (south-west) is less
than 0.8 of the mean of the upper left quarter, and in the first and the last panel it is more than 0.85.
"""

import numpy as np

from phb.figlib import figure

from _a1_09 import grey, negative, shrink

PANELS = [("betelgeuse-2019-01.csv", "31 December 2018"), ("betelgeuse-2019-12.csv", "26 December 2019"),
          ("betelgeuse-2020-01.csv", "27 January 2020"), ("betelgeuse-2020-03.csv", "March 2020")]
HALF = 80                       # the half-width of the cut, in pixels of the grid
EDGES = (15, 50, 90, 130, 170, 210)


def cut(name: str):
    """The panel cut about the centre of its disk, and the ratio of the lower right quarter of the disk to the upper
    left quarter."""
    g = grey(name)
    yy, xx = np.mgrid[0:g.shape[0], 0:g.shape[1]]
    disk = g > 40
    x0, y0 = xx[disk].mean(), yy[disk].mean()
    ratio = g[disk & (xx > x0) & (yy > y0)].mean() / g[disk & (xx < x0) & (yy < y0)].mean()
    cx, cy = int(round(x0)), int(round(y0))
    pad = np.pad(g, HALF)
    return shrink(pad[cy: cy + 2 * HALF, cx: cx + 2 * HALF], 2), ratio


CUTS = [cut(name) for name, _ in PANELS]
RATIO = [r for _, r in CUTS]
assert RATIO[0] > 0.85 and RATIO[1] < 0.8 and RATIO[2] < 0.8 and RATIO[3] > 0.85, RATIO

ALT = ("Four pictures of Betelgeuse side by side, drawn as negatives so that the brightest light is darkest, each a "
       "round disk on white. 31 December 2018: a nearly even disk. 26 December 2019 and 27 January 2020: the lower "
       "right of the disk is paler than the upper left. March 2020: the disk is more even again.")


@figure("a1-09-betelgeuse", size=(5.3, 1.75), panels=4, alt=ALT)
def betelgeuse(*cs):
    for c, (img, _), (_, date) in zip(cs, CUTS, PANELS, strict=True):
        c.view(0, HALF, -HALF, 0)
        negative(c, img, EDGES)
        c.caption = date
