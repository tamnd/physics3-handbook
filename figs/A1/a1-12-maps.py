"""A1, Chapter 12, fig:bbg-maps. The ripples of the cosmic microwave background as COBE, WMAP and Planck saw them:
in each column the whole sky (Mollweide, Galactic coordinates, l = 0 in the middle and l growing to the left) and,
below it, a patch of 20 x 20 degrees at (l, b) = (209, -57), far from the plane of the Galaxy, marked by a square on
the sky above. One colour scale for all six: the temperature less the mean, in bands of 25 uK, from blue (cold) to
red (hot), with the colours of the Planck image of ESA.

Data: data/A1/cmb-maps (see its fetch.py and images.csv), with the dipole of our motion and the monopole removed.
- COBE DMR, four years (1989 to 1993; first results smoot1992; maps of Bennett and others 1996), the four channels
  weighted and smoothed with 7 degrees: the beam of DMR is 7 degrees, and the map has an effective resolution of 10
  degrees, as the DMR images of LAMBDA. The cells in the Galaxy cut of the COBE team are left white.
- WMAP, the nine-year Internal Linear Combination map (2001 to 2010; bennett2013), smoothed to 1 degree (the LAMBDA
  page: "Resolution: 1 deg"); the beams of WMAP are 0.2 to 0.9 degrees.
- Planck, the image "Planck CMB" of ESA (21 March 2013; planck2014), drawn from the SMICA map of 5 arcminutes; the
  JPEG has pixels of 0.19 degrees, and the patch extract has cells of 0.25 degrees. Credit: ESA and the Planck
  Collaboration, CC BY-SA 3.0 IGO. This figure and its SVG files are an adaptation of the image and are under the
  same licence (data/A1/cmb-maps/LICENSE.md). The image has no scale; its colour index g becomes uK by the fit
  T = -185.6 + 1.629 g to the WMAP map (images.csv), good to about 25 uK.
The whole-sky maps are drawn in cells of 4.5 degrees (3 x 3 cells of the extract, so that TeX can hold the
drawing), the patches in cells of 0.4 degrees (50 x 50, area-weighted from the 0.25 degrees of the extract);
the middle band of the WMAP and Planck skies and of every patch is drawn as one shape under the other cells, and
the cells that stick out of each oval are painted over in white.

Numbers checked below: the rms of each patch extract (COBE 24, WMAP 70 uK; Planck 94 uK by the fit, more than WMAP since
the finer beam keeps the small spots); COBE smoother than WMAP; the resolutions written on the figure.
"""

import math

import numpy as np
from phb.figlib import FULL, figure, style

import _a1_12 as s

NB, BW = 13, 25.0                          # 13 bands of 25 uK, the middle one from -12.5 to +12.5 uK
FILLS = s.esa_fills(NB)
L0, B0, PATCH, PN = 209.0, -57.0, 20.0, 50   # the patch is drawn in 50 x 50 cells of 0.4 degrees

SKY = {m: s.coarser(s.microkelvin(m + "-mollweide"), 3) for m in ("cobe", "wmap", "planck")}
P80 = {m: s.microkelvin(m + "-patch", (80, 80)) for m in ("cobe", "wmap", "planck")}   # the extract, 0.25 degrees
PAT = {m: s.rebin(v, (PN, PN)) for m, v in P80.items()}
RMS = {m: float(np.sqrt(np.nanmean((v - np.nanmean(v)) ** 2))) for m, v in P80.items()}
assert abs(RMS["cobe"] - 24) < 1.5 and abs(RMS["wmap"] - 70) < 2 and 80 < RMS["planck"] < 105, RMS
assert all(SKY[m].shape == (40, 80) for m in SKY)
# WMAP and Planck cover the whole oval (the middle band can fill it first); COBE has the Galaxy cut
assert np.isnan(SKY["wmap"]).sum() == np.isnan(SKY["planck"]).sum() < np.isnan(SKY["cobe"]).sum()
assert not any(np.isnan(v).any() for v in PAT.values())
INFO = s.images()
assert INFO["cobe-mollweide.csv"]["resolution"].endswith("10 deg")
assert INFO["wmap-mollweide.csv"]["resolution"].startswith("1 deg")
assert INFO["planck-mollweide.csv"]["resolution"].startswith("5 arcmin")


def patch_edge(n: int = 21) -> np.ndarray:
    """The edge of the patch in the Mollweide plane: the gnomonic square of side 20 degrees about (L0, B0)."""
    c = np.array([math.cos(math.radians(B0)) * math.cos(math.radians(L0)),
                  math.cos(math.radians(B0)) * math.sin(math.radians(L0)), math.sin(math.radians(B0))])
    el = np.array([-math.sin(math.radians(L0)), math.cos(math.radians(L0)), 0.0])
    eb = np.cross(c, el)
    h = math.tan(math.radians(PATCH / 2))
    t = np.linspace(-h, h, n)
    side = [np.stack([t, np.full(n, h)], 1), np.stack([np.full(n, h), t[::-1]], 1),
            np.stack([t[::-1], np.full(n, -h)], 1), np.stack([np.full(n, -h), t], 1)]
    uv = np.concatenate(side)
    v = c + uv[:, :1] * el + uv[:, 1:] * eb
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    lon, lat = np.degrees(np.arctan2(v[:, 1], v[:, 0])), np.degrees(np.arcsin(v[:, 2]))
    x, y = s.mollweide(lon, lat)
    return np.stack([x, y], 1)


EDGE = patch_edge()
MW, PW, GAP = 3.0, 2.2, 0.35               # widths of a sky map and of a patch, the gap between columns
COLS = [("cobe", "COBE, 1992", r"10^{\circ}"), ("wmap", "WMAP, 2001 to 2010", r"1^{\circ}"),
        ("planck", "Planck, 2009 to 2013", r"5'")]

ALT = ("Three columns, one for each satellite that mapped the cosmic microwave background: COBE, announced in 1992; "
       "WMAP, 2001 to 2010; and Planck, 2009 to 2013. At the top of each column is an oval map of the whole sky in "
       "blue, cream and red blotches, the cold and warm spots, with a small square marked on it; below it, that "
       "square is drawn large, 20 degrees across. The COBE maps show only large, pale blobs, and a band across the "
       "middle of its sky is left blank where the Milky Way is in the way. The WMAP maps show many sharper spots a "
       "degree or so across, and the Planck maps show the same spots with still finer detail. The resolution under "
       "the columns goes from 10 degrees to 1 degree to 5 arcminutes. A key at the bottom runs from minus 150 to plus "
       "150 microkelvin. A note credits the Planck maps to ESA and the Planck Collaboration.")


@figure("a1-12-maps", size=(FULL, 3.5), alt=ALT)
def maps(c):
    sc = MW / (4 * math.sqrt(2))
    for k, (m, title, res) in enumerate(COLS):
        cx = k * (MW + GAP) + MW / 2
        oval = [(cx + sc * x, sc * y) for x, y in s.ellipse()]
        whole = m != "cobe"   # no cut: the middle band fills the oval first, and its cells are left out
        if whole:
            c.path(oval, color=None, closed=True, fill=FILLS[NB // 2])
        s.draw_cells(c, s.bands(SKY[m], BW, NB), FILLS, cx - MW / 2, MW / 4, MW / 80, skip=NB // 2 if whole else None)
        s.mask_outside(c, cx, sc, 2.5 * MW / 80)
        c.path(oval, color="ink", width=style.AXIS, closed=True)
        c.path([(cx + sc * x, sc * y) for x, y in EDGE], color="ink", width=style.VECTOR, closed=True)
        c.text((cx, MW / 4 + 0.12), title, pos="above", size="footnotesize")
        top, left = -MW / 4 - 0.35, cx - PW / 2
        ex, ey = EDGE[:, 0].min(), EDGE[:, 1].min()
        c.path([(cx + sc * ex, sc * ey), (left, top)], color="muted", width=style.CONSTR)
        c.path([(cx + sc * EDGE[:, 0].max(), sc * ey), (left + PW, top)], color="muted", width=style.CONSTR)
        # where the patch has no gap, the middle band fills it first and its cells are left out (fewer shapes)
        full = not np.isnan(PAT[m]).any()
        if full:
            c.polygon([(left, top), (left + PW, top), (left + PW, top - PW), (left, top - PW)], color=None,
                      fill=FILLS[NB // 2])
        s.draw_cells(c, s.bands(PAT[m], BW, NB), FILLS, left, top, PW / PN, skip=NB // 2 if full else None)
        c.polygon([(left, top), (left + PW, top), (left + PW, top - PW), (left, top - PW)], color="ink",
                  width=style.AXIS)
        c.label((cx, top - PW - 0.08), r"\text{resolution}\ " + res, pos="below", size="footnotesize")
    kx, ky, kw, kh = 3 * MW / 2 + GAP - 1.9, -MW / 4 - 0.35 - PW - 0.85, 3.8, 0.16
    s.colour_key(c, kx, ky, kw, kh, FILLS)
    for v in (-150, -75, 0, 75, 150):
        x = kx + kw * (v + NB / 2 * BW) / (NB * BW)
        c.tick((x, ky), (0, -1), length=2.5)
        c.label((x, ky), ("+" if v > 0 else "") + str(v), pos="below", size="footnotesize", gap=3.5)
    c.label((kx + kw + 0.1, ky + kh / 2), r"\Delta T\;(\mu\mathrm{K})", pos="right", size="footnotesize")
    c.text((kx + kw / 2, ky - 0.55), "Planck maps: ESA and the Planck Collaboration, CC BY-SA 3.0 IGO", pos="below",
           size="footnotesize", color="muted")
