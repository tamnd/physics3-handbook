"""A1, Chapter 4, fig:tel-lab-setup. The set-up of lab:tel-dark-sky, seen from the side with north to the left: the
phone face up on a chair for the dusk part, the observer with a red torch and a notebook, a helper, and the sky of a
January evening in Hanoi, Orion high in the south-east and the Little Dipper low in the north, with the altitude of
Polaris.

The stars are placed from the sky of Hanoi at 20:00 on 7 January 2027 (_a1_01, the stars of lab-fields.csv): each
figure of stars is drawn as you see it when you face it (the shape from the small offsets in azimuth and altitude
about its middle, on a larger scale), at its true altitude seen from the eye: Polaris at 21.7 degrees, the middle of
Orion at 48 degrees. The people, the chair and the sky are not to scale.
"""

import math

import numpy as np

import _a1_01 as k1
import _a1_04 as k
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

LAT, LON = k1.PLACES["Hanoi"]
T = k1.jd(2027, 1, 7, 20)
BY = {r["hr"]: dict(r, ra_deg=r["ra"], dec_deg=r["dec"], pmra_cosdec=0.0, pmdec=0.0) for r in k.lab_rows()}
ORION = {"2061": "Betelgeuse", "1790": "Bellatrix", "1713": "Rigel", "2004": "Saiph", "1903": None, "1948": None,
         "1852": None}
ORION_LINES = (("2061", "1948"), ("1948", "1903"), ("1903", "1852"), ("1852", "1790"), ("1948", "2004"),
               ("1852", "1713"))
DIPPER = [hr for _, hr in k.DIPPER]
DIPPER_LINES = (("424", "6789"), ("6789", "6322"), ("6322", "5903"), ("5903", "5563"), ("5563", "5735"),
                ("5735", "6116"), ("6116", "5903"))
EYE = np.array([0.6, 1.55])


def altaz(hr: str) -> tuple[float, float]:
    return k1.star_altaz(BY[hr], T, LAT, LON)


def shape(hrs, ref: str, dist: float, side: int) -> dict:
    """The places in the drawing of the stars hrs: the star ref at its altitude seen from EYE at the distance dist,
    on the side side (-1 north, to the left; +1 south, to the right), the others about it as seen facing it."""
    a0, z0 = altaz(ref)
    p0 = EYE + dist * np.array([side * math.cos(math.radians(a0)), math.sin(math.radians(a0))])
    out = {}
    for hr in hrs:
        a, z = altaz(hr)
        dz = (z - z0 + 180) % 360 - 180
        out[hr] = p0 + dist * math.pi / 180 * np.array([dz * math.cos(math.radians(a0)), a - a0])
    return out


POL = altaz("424")[0]
MID = altaz("1903")[0]
assert round(POL, 1) == 21.7 and round(MID) == 48

ALT = ("A side view of the lab at night, not to scale, with north on the left. An observer stands on the ground "
       "holding a red torch over a notebook, with a helper beside. A phone lies face up on a chair. To the left, low "
       "over the northern horizon, are the seven stars of the Little Dipper, with Polaris about 22 degrees above the "
       "horizon, marked by an angle at the eye of the observer. To the right, high in the south-east, is Orion, with "
       "Betelgeuse, Bellatrix, the three stars of the belt, Rigel and Saiph; the box of the count joins the four "
       "corner stars.")


@figure("a1-04-lab-setup", size=(WIDE, 2.6), alt=ALT)
def lab_setup(c):
    k1.horizon(c, -4.3, 4.3, 0.0)
    c.text((-4.3, 0.0), "N", pos="above right", gap=2, color="mutedtext")
    c.text((4.3, 0.0), "S", pos="above left", gap=2, color="mutedtext")
    # the helper, the observer with the torch, the chair with the phone
    hand = ph.person(c, (0.6, 0.0), h=1.75, arm=-40)
    tip = hand + (0.2, -0.12)
    c.path([hand, tip], color="ink", width=2.0)
    c.path([(tip[0] - 0.05, tip[1] - 0.45), (tip[0] + 0.35, tip[1] - 0.45)], color="ink", width=1.4)
    c.path([tip, tip + (0.25, -0.42)], color="accent", width=0.5, dash="dashed")
    c.path([tip, tip + (0.02, -0.42)], color="accent", width=0.5, dash="dashed")
    c.text(tip, "red torch", pos="above right", gap=2, halo=True)
    c.text((tip[0] + 0.35, tip[1] - 0.45), "notebook", pos="below right", gap=2, halo=True)
    ph.person(c, (2.9, 0.0), h=1.6, arm=-70)
    sx = -1.9
    for x in (sx, sx + 0.5):
        c.path([(x, 0.0), (x, 0.45)], color="ink", width=1.0)
    c.path([(sx - 0.05, 0.45), (sx + 0.55, 0.45)], color="ink", width=1.6)
    c.path([(sx + 0.5, 0.45), (sx + 0.55, 0.95)], color="ink", width=1.0)
    c.path([(sx + 0.1, 0.5), (sx + 0.35, 0.5)], color="ink", width=2.4)
    c.text((sx + 0.22, 0.5), "phone, face up", pos="above", gap=5, halo=True)
    c.text((2.9, 0.0), "helper", pos="below", gap=5)
    c.text((0.6, 0.0), "observer", pos="below", gap=5)
    # the Little Dipper, low in the north, and the altitude of Polaris
    d = shape(DIPPER, "424", 3.7, -1)
    for a, b in DIPPER_LINES:
        c.path([d[a], d[b]], color="light", width=0.5)
    for (_, hr), (_, m) in zip(k.DIPPER, k.ladder(k.DIPPER)):
        k1.star(c, d[hr], m)
    c.text(d["424"], "Polaris", pos="above", gap=3, halo=True)
    c.text(d["6322"], "Little Dipper", pos="left", gap=5, halo=True)
    c.path([EYE, d["424"]], color="muted", width=0.4, dash="dotted")
    c.path([EYE, EYE + (-3.0, 0)], color="muted", width=0.4, dash="dotted")
    c.arc(EYE, 1.0, 180 - POL, 180, color="muted", width=0.5)
    c.text(EYE + (-1.0, 0.0), "about 22° in Hanoi", pos="below left", gap=2, halo=True)
    # Orion, high in the south-east, with the box of the count
    o = shape(list(ORION), "1903", 2.6, 1)
    for a, b in ORION_LINES:
        c.path([o[a], o[b]], color="light", width=0.5)
    c.path([o[h] for h in k.ORION_CORNERS], color="muted", width=0.5, dash="dashed", closed=True)
    mags = {h: BY[h]["vmag"] for h in ORION}
    for hr, name in ORION.items():
        k1.star(c, o[hr], mags[hr])
    c.text(o["2061"], "Orion", pos="left", gap=6, halo=True)
    k1.not_to_scale(c, (3.4, 2.0))
