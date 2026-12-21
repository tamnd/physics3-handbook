"""A1, Chapter 1, fig:sky-one-night. Six hours of the sky of Hanoi, 18:00 to 24:00 (UTC+7) on 1 January 2027: the
path of each bright star, with a dot at its place at 24:00, (a) facing south and (b) facing north. Altitude up and
azimuth across, both in degrees at one scale, as the maps fig:sky-map-south and fig:sky-map-north.

The stars are the stars of magnitude 1.0 or brighter (facing south), and 1.8 or brighter and Polaris (facing north), of
the Bright Star Catalogue (data/A1/bright-stars), placed every two minutes with the helper _a1_01 (the model of
sims/A1/skychart). The cross is the north celestial pole, at the altitude 21.03 degrees, the latitude of Hanoi.
"""

from phb.figlib import FULL, figure

import _a1_01 as k

LAT, LON = k.PLACES["Hanoi"]
T0 = k.jd(2027, 1, 1, 18)
T1 = k.jd(2027, 1, 2, 0)
N = 181                     # the places from 18:00 to 24:00, every two minutes
U = 10.0                    # degrees of the sky in one unit of the drawing
MAG = 2.1                   # the faintest star computed (Polaris 2.02, Kochab 2.08 for the checks)
MAG_N = 1.8                 # the faintest star drawn facing north (and Polaris)
MAG_S = 1.0                 # and facing south, where the paths crowd
W, H = 9.0, 9.0             # the half width and the height of a panel, in units

TRACKS = {}                 # name -> (mag, [(alt, az) at the N times])
for s in k.stars():
    if s["vmag"] > MAG:
        continue
    name = s["name"] or s["bayer"]
    TRACKS[name] = (s["vmag"], [k.star_altaz(s, T0 + (T1 - T0) * i / (N - 1), LAT, LON) for i in range(N)])


def south(alt, az):
    """The place on the panel facing south: east (az 90) left, west (az 270) right."""
    x, y = k.south_map(alt, az)
    return x / U, y / U


def north(alt, az):
    """The place on the panel facing north: west (az 270) left, east (az 90) right."""
    x, y = k.north_map(alt, az)
    return x / U, y / U


# the claims of the caption
SIR = TRACKS["Sirius"][1]
assert SIR[0][0] < 0 < SIR[-1][0] and SIR[0][1] < 110                # Sirius rises in the east (18:26)
assert abs(SIR[-1][1] - 180) < 1 and abs(SIR[-1][0] - 52.2) < 0.1      # and is at the south by midnight
assert 16 < max(a for a, _ in TRACKS["Canopus"][1]) < 17                # Canopus at most 16.3 degrees up
RIG = TRACKS["Rigel"][1]
best = [a for a, _ in RIG].index(max(a for a, _ in RIG))
assert abs(RIG[best][1] - 180) < 2                                     # Rigel is highest at the south
assert RIG[-1][1] > 180                                                # and then moves west
POL = TRACKS["Polaris"][1]
assert max(a for a, _ in POL) - min(a for a, _ in POL) < 1.3 and abs(LAT - 21.03) < 0.01
KOC = TRACKS["Kochab"][1]                                              # below the pole Kochab moves east (right):
assert KOC[0][0] < 21 and (KOC[-1][1] - KOC[0][1]) % 360 < 90         # against the clock about the pole
DUB = TRACKS["Dubhe"][1]
assert DUB[-1][0] > DUB[0][0]                                          # Dubhe climbs in the north-east

S_NAMES = {"Sirius": "below right", "Canopus": ("right", 1.5, 0.45), "Rigel": "right"}
N_NAMES = {"Polaris": "above left", "Capella": "left"}

ALT = ("Two maps of the sky of Hanoi on 1 January 2027, from 18:00 to 24:00, with the altitude up and the azimuth "
       "across. Each bright star leaves a line, its path in the six hours, with a dot at its place at midnight. Facing "
       "south, the paths rise from the east on the left, arch highest over the south and fall to the west on the "
       "right; Sirius has climbed to 52 degrees by midnight and Canopus stays below 17 degrees. Facing north, the "
       "paths turn against the clock about a cross, the north celestial pole, 21 degrees above the north point; "
       "Polaris, next to the cross, hardly moves.")


def pieces(track, proj, keep):
    """The parts of a track above the horizon and in the panel (keep(az)), as lists of points."""
    out, cur = [], []
    for alt, az in track:
        if alt >= 0 and keep(az):
            cur.append(proj(alt, az))
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def panel(c, proj, keep, names, words, faint):
    for a in (30, 60):
        c.path([(-W, a / U), (W, a / U)], color="light", width=0.4)
    c.path([(0, 0), (0, H)], color="light", width=0.4)
    k.horizon(c, -W, W, depth=0.3, gap=0.3)
    for name, (mag, track) in TRACKS.items():
        if mag > faint and name != "Polaris":
            continue
        for pts in pieces(track, proj, keep):
            if len(pts) > 1:
                c.path(pts, color="ink", width=0.5)
        alt, az = track[-1]
        if alt > 0 and keep(az):
            k.star(c, proj(alt, az), mag)
        if name in names:
            alt, az = track[-1] if track[-1][0] > 0 else track[0]       # a star set by midnight: named at 18:00
            pos, gap, dy = names[name] if isinstance(names[name], tuple) else (names[name], 1.5, 0.0)
            x, y = proj(alt, az)
            c.text((x, y + dy), name, pos=pos, gap=k.star_r(mag) + gap, halo=True)
    for x, word in zip((-W, -W / 2, 0, W / 2, W), words):
        c.text((x, -0.2), word, pos="below", gap=2)
    for a in (0, 30, 60, 90):
        c.label((-W, a / U), f"{a}^\\circ", pos="left", gap=3, tick=True)


@figure("a1-01-one-night", size=(FULL, 2.6), panels=2, alt=ALT)
def one_night(a, b):
    panel(a, south, lambda az: 90 <= az <= 270, S_NAMES, ("E", "SE", "S", "SW", "W"), MAG_S)
    a.caption = "facing south"
    panel(b, north, lambda az: az <= 90 or az >= 270, N_NAMES, ("W", "NW", "N", "NE", "E"), MAG_N)
    x, y = 0.0, LAT / U
    for p, q in (((x - 0.4, y), (x + 0.4, y)), ((x, y - 0.4), (x, y + 0.4))):
        b.segment(p, q, color="accent", width=1.0)
    b.caption = "facing north"
