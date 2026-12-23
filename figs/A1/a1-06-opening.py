"""A1, Chapter 6, fig:dst-opening. The whole sky in Gaia DR3: the number of sources in each square degree, in
galactic coordinates, on the Mollweide projection (equal in area).

The counts are data/A1/gaia-dr3-sky-counts: the number of sources of Gaia DR3 in each of the 12288 HEALPix pixels of
level 5 (nested, ICRS), counted by the archive [Gaia Collaboration, Vallenari et al. 2023]. Each pixel covers 3.357
square degrees. The map is a grid of 240 by 120 cells over the ellipse of the projection; each cell takes the count of
the pixel under its centre, found through the inverse projection (galactic longitude and latitude), the rotation to
right ascension and declination, and the nested index of HEALPix (_a1_06.ang2pix_nest). The densities fall in seven
steps of a factor of the square root of 10 (edges 3162 to 1 000 000 per square degree), drawn as tints of the accent
colour (the two densest mixed with black), darker for more sources. Each row of cells is merged into runs of one step, and a run at the rim of the map
follows the ellipse. The galactic longitude grows to the left, with l = 0 (the centre of the Galaxy) in the middle.

The densities run from 2339 to 1 285 149 sources per square degree; the densest pixel lies near l = 0, b = -3, and
the plane at b = 0 is less dense than at b = 3, where the dust in the plane thins out. The Large and Small Magellanic
Clouds (l = 280.5, b = -32.9 and l = 302.8, b = -44.3) reach 1.02 million and 0.38 million.
The densest pixel holds 466 times the density at the north galactic pole (2758 per square degree). The strip
|b| < 10 degrees covers 17.4 % of the sky and holds 68.5 % of the sources (on a grid of 0.25 degree, weighted by area).
"""

import math

import numpy as np

import _a1_06 as k
from phb.figlib import FULL, figure, style, tint

DENS = k.sky_counts() / k.PIX5_DEG2
assert DENS.sum() * k.PIX5_DEG2 == 1811709771 and 2300 < DENS.min() < 2400 and 1.28e6 < DENS.max() < 1.29e6
EDGES = 10 ** np.arange(3.5, 6.01, 0.5)               # 3162, 10 000, ..., 1 000 000
SHADE = (0.92, 0.75, 0.55, 0.32, 0.10, -0.25, -0.5)    # the share of white of each step; below 0, of black
NX, NY = 240, 120
XM, YM = 2 * math.sqrt(2), math.sqrt(2)


def shade(s: int) -> str:
    """The TikZ colour of step s: a tint of the accent, or for the two densest steps the accent mixed with black."""
    k_ = SHADE[s]
    return tint("accent", k_) if k_ >= 0 else f"accent!{round(100 * (1 + k_))}!black"


def rim(y: float) -> float:
    """The half-width of the ellipse of the map at height y."""
    return XM * math.sqrt(max(0.0, 1 - (y / YM) ** 2))


def steps() -> np.ndarray:
    """The step (0 to 6) of each cell of the grid, -1 outside the map."""
    xs = (np.arange(NX) + 0.5) / NX * 2 * XM - XM
    ys = (np.arange(NY) + 0.5) / NY * 2 * YM - YM
    x, y = np.meshgrid(xs, ys)
    lon, lat = k.mollweide_inv(x, y)
    out = np.full(x.shape, -1)
    ok = ~np.isnan(lon)
    ra, dec = k.gal_to_icrs(lon[ok] % 360, lat[ok])
    out[ok] = np.searchsorted(EDGES, DENS[k.ang2pix_nest(k.NSIDE5, ra, dec)])
    return out


S = steps()
L_LMC, B_LMC, L_SMC, B_SMC = 280.5, -32.9, 302.8, -44.3

ALT = ("A map of the whole sky in galactic coordinates, an ellipse with the plane of the Milky Way across the "
       "middle. The shade shows the number of Gaia sources in each square degree, on a log scale "
       "marked 10 000, 100 000 and 1 000 000. A dark band runs along the plane and is darkest near the centre of the Galaxy, in the middle of the "
       "map; a thin paler lane of dust runs along the middle of the band. The sky far from the plane is pale. Two "
       "dark patches below the plane on the right are the Large and the Small Magellanic Clouds.")


@figure("a1-06-opening", size=(FULL, 3.25), alt=ALT)
def opening(c):
    dy = 2 * YM / NY
    dx = 2 * XM / NX
    for j in range(NY):
        y0 = -YM + j * dy
        y1 = -YM + (j + 1.3) * dy if j + 1 < NY else YM
        row = S[j]
        i = 0
        while i < NX:
            if row[i] < 0:
                i += 1
                continue
            s = row[i]
            e = i
            while e + 1 < NX and row[e + 1] == s:
                e += 1
            xl = [-XM + i * dx] * 2
            xr = [-XM + (e + 1) * dx] * 2
            if i == 0 or row[i - 1] < 0:
                xl = [-rim(y0), -rim(y1)]
            if e == NX - 1 or row[e + 1] < 0:
                xr = [rim(y0), rim(y1)]
            # each run reaches a little into the next run and the next row (y1), which cover it: no seams
            if not (e == NX - 1 or row[e + 1] < 0):
                xr = [v + 0.3 * dx for v in xr]
            c.polygon([(xl[0], y0), (xr[0], y0), (xr[1], y1), (xl[1], y1)], fill=shade(s), color=None)
            i = e + 1
    # the grid of galactic coordinates: latitudes every 30 degrees, longitudes every 60
    for b in (-60, -30, 0, 30, 60):
        lon = np.linspace(-180, 180, 181)
        x, y = k.mollweide(lon, np.full_like(lon, b))
        c.path(np.stack([x, y], axis=1), color="muted", width=style.GRID, opacity=0.35)
    for l in (-120, -60, 0, 60, 120):
        lat = np.linspace(-90, 90, 91)
        x, y = k.mollweide(np.full_like(lat, l), lat)
        c.path(np.stack([x, y], axis=1), color="muted", width=style.GRID, opacity=0.35)
    t = np.linspace(0, 2 * math.pi, 241)
    c.path(np.stack([XM * np.cos(t), YM * np.sin(t)], axis=1), color="ink", width=style.AXIS, closed=True)
    c.text((0, YM), "north galactic pole", pos="above", gap=3)
    c.text((0, -YM), "south galactic pole", pos="below", gap=3)
    c.label((-XM, 0), r"l = 180^\circ", pos="left", gap=3)
    c.label((XM, 0), r"l = 180^\circ", pos="right", gap=3)
    c.label((0, 0), r"l = 0^\circ", pos="below", gap=3, size="small", color="white")
    for (lg, bg), name, tx in (((L_LMC, B_LMC), "Large Magellanic Cloud", (2.35, -1.05)),
                               ((L_SMC, B_SMC), "Small Magellanic Cloud", (2.05, -1.42))):
        x, y = k.mollweide(lg, bg)
        p = (float(x), float(y))
        c.segment(p, tx, color="ink", width=style.CTRL)
        c.text(tx, name, pos="right", gap=2)
    # the scale: seven steps, with the edges at the powers of 10
    w, y0, y1 = 0.62, -2.05, -1.93
    x0 = -3.5 * w
    for s, sh in enumerate(SHADE):
        col = shade(s)
        c.polygon([(x0 + s * w, y0), (x0 + (s + 1) * w, y0), (x0 + (s + 1) * w, y1), (x0 + s * w, y1)],
                  fill=col, color="ink", width=style.CTRL)
    for s, word in ((2, "10 000"), (4, "100 000"), (6, "1 000 000")):
        c.text((x0 + s * w, y0), word, pos="below", gap=2, size="small")
    c.text((x0 + 7 * w, (y0 + y1) / 2), "sources per square degree", pos="right", gap=4)
