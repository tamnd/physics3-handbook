"""E3, Chapter 12, fig:grt-tracks. The tracks of a CD, a DVD and a Blu-ray disc, seen from above, to one scale.

Each panel is a field 6 um wide (x from -3 to 3 um) and 4 um high (y from -2 to 2 um) of the data layer, drawn at
one scale in all three panels (share=True), the tracks horizontal at the standard spacings d = 1.6 um (CD,
ECMA-130), 0.74 um (DVD, ECMA-267) and 0.32 um (Blu-ray). The top track lies at y = 1.5 um and the others d, 2d, ...
below it, as many as fit in the field.

The pits are dark rectangles with round ends along each track. Their lengths, and the lengths of the lands between
them, are whole multiples n T of a channel bit T, drawn at random with a fixed seed (numpy default_rng(12)), the
shorter ones more often (weight 0.8^(n - n_min)): CD T = 0.2777 um, n from 3 to 11, so 0.83 to 3.05 um, pits 0.5 um
wide; DVD T = 0.1333 um, n from 3 to 14, so 0.40 to 1.87 um, pits 0.32 um wide; Blu-ray T = 0.0745 um, n from 2 to
8, so 0.15 to 0.60 um, pits 0.13 um wide. A pit cut by the edge of the field is cut square there. The data are
simulated; only the spacings and the ranges of the lengths are those of the discs.

The circle in each panel is the reading spot, centred on a track, drawn with the diameter lambda / NA of the simple
model of a focused spot: CD 780 nm / 0.45 = 1.73 um, DVD 650 nm / 0.60 = 1.08 um, Blu-ray 405 nm / 0.85 = 0.48 um
(asserted). On the right of each field a dimension mark spans two neighbouring tracks, with the spacing written above
the field; a scale bar of 1 um stands under the field of (a).
"""

import numpy as np

from _e3_12b import W, narrow_dim, pit
from phb.figlib import figure, style
from phb.figlib import physics as ph

XL, XR, YB, YT = -3.0, 3.0, -2.0, 2.0
Y0 = 1.5                                      # the top track
LAND = "#DADDE2"                              # the metal face between the pits
PIT = "#30353C"
DISCS = (  # name, d (um), T (um), n_min, n_max, pit width (um), lambda (nm), NA, x of the spot, label
    ("CD", 1.6, 0.833 / 3, 3, 11, 0.50, 780, 0.45, 0.9, "1.6 µm"),
    ("DVD", 0.74, 0.400 / 3, 3, 14, 0.32, 650, 0.60, 1.2, "0.74 µm"),
    ("Blu-ray", 0.32, 0.149 / 2, 2, 8, 0.13, 405, 0.85, 1.4, "0.32 µm"),
)
SPOTS = [lam / na / 1000 for _, _, _, _, _, _, lam, na, _, _ in DISCS]
assert [round(s, 2) for s in SPOTS] == [1.73, 1.08, 0.48]
assert [(round(nmin * t, 2), round(nmax * t, 2)) for _, _, t, nmin, nmax, *_ in DISCS] == \
    [(0.83, 3.05), (0.40, 1.87), (0.15, 0.60)]


def tracks(d, w):
    """The heights of the tracks: Y0, Y0 - d, ... while a pit of width w stays inside the field."""
    ys = []
    y = Y0
    while y - w / 2 >= YB + 0.02:
        ys.append(y)
        y -= d
    return ys


assert [len(tracks(d, w)) for _, d, _, _, _, w, *_ in DISCS] == [3, 5, 11]

ALT = ("Three small square-cornered fields side by side, the same size and the same scale, each 6 micrometres wide "
       "and 4 micrometres high, showing the data layer of a disc from above, with a scale bar of 1 micrometre under "
       "the first. Horizontal tracks of dark pits with round ends, of random lengths, run across each field. (a) CD: "
       "three tracks 1.6 micrometres apart, the pits long and wide. (b) DVD: five tracks 0.74 micrometres apart, "
       "shorter and narrower pits. (c) Blu-ray: eleven tracks 0.32 micrometres apart, with tiny pits. A dimension "
       "mark at the right edge of each field spans two neighbouring tracks, with the spacing written above it. In "
       "each field a red circle centred on one track shows the reading spot: 1.73 micrometres across on the CD, "
       "1.08 on the DVD and 0.48 on the Blu-ray disc, so that each spot covers about one track.")


@figure("e3-12-tracks", size=(W(1.0), 1.75), panels=3, share=True, alt=ALT)
def disc_tracks(*panels):
    rng = np.random.default_rng(12)
    for k, (c, disc) in enumerate(zip(panels, DISCS, strict=True)):
        name, d, t, nmin, nmax, w, lam, na, xs, lab = disc
        ns = np.arange(nmin, nmax + 1)
        pr = 0.8 ** (ns - nmin)
        pr = pr / pr.sum()
        c.polygon([(XL, YB), (XR, YB), (XR, YT), (XL, YT)], fill=LAND, color="ink", width=style.CONSTR)
        ys = tracks(d, w)
        count = 0
        for y in ys:
            x = XL - rng.uniform(0.0, 3.0)
            while x < XR:
                length = t * rng.choice(ns, p=pr)
                count += pit(c, x, x + length, y, w, XL, XR, fill=PIT)
                x += length + t * rng.choice(ns, p=pr)
        assert count >= len(ys)
        # the reading spot, on the middle track
        yc = ys[len(ys) // 2]
        r = SPOTS[k] / 2
        assert yc - r > YB and yc + r < YT and xs + r < XR
        c.circle((xs, yc), r, color=None, fill="accent", opacity=0.3)
        c.circle((xs, yc), r, color="accent", width=style.CURVE)
        # the spacing of the tracks, at the right edge
        xd = XR + 0.3
        if d > 0.5:
            ph.dimension(c, (xd, ys[1]), (xd, ys[0]), None, color="ink", ext=False)
            for y in ys[:2]:
                c.segment((XR, y), (xd + 0.12, y), color="muted", width=style.CONSTR)
        else:
            narrow_dim(c, xd, ys[1], ys[0], 0.36, ext=(XR, xd + 0.12))
        c.text((xd + 0.05, YT + 0.08), lab, pos="above left", gap=1)
        c.caption = name
    # the scale bar
    a = panels[0]
    yb = YB - 0.4
    a.segment((XL, yb), (XL + 1.0, yb), color="ink", width=style.CURVE)
    for x in (XL, XL + 1.0):
        a.segment((x, yb - 0.1), (x, yb + 0.1), color="ink", width=style.CTRL)
    a.text((XL + 1.0, yb), "1 µm", pos="right", gap=3)
    # the same depth below the fields of (b) and (c), unseen, so that the three fields line up
    for p in panels[1:]:
        p.segment((XL, yb - 0.3), (XL, yb + 0.1), color="white", width=style.CONSTR)
