"""A1, Chapter 4, fig:tel-resolution-scale. The finest detail of the eye, of the air and of four telescopes, as
angles on a logarithmic axis in arcseconds.

The eye: 1 arcminute, the detail of the normal line of a Snellen chart. The air: the seeing of about 1 arcsecond of
a good site, a typical value, not a limit. The others are diffraction limits, theta = 1.22 lambda/D
(@eq:tel-rayleigh): Hubble, D = 2.4 m at 500 nm, 0.052"; JWST, D = 6.5 m at 2 micrometres, 0.077"; the ELT,
D = 39 m at 2.2 micrometres, 0.014". The Event Horizon Telescope is an interferometer, with theta = lambda/B for
lambda = 1.3 mm and a baseline B equal to the diameter of the Earth, 2 x 6371 km: 21 microarcseconds. The open dot is
the diameter of the ring around the black hole of M87, 42 microarcseconds (EHT Collaboration 2019). The program
checks the printed values.
"""

import math

from phb.figlib import FULL, figure, style

import _a1_04 as k

R_E_MEAN = 6.3710087714e6
VALUES = {
    "eye": 60.0,
    "seeing": 1.0,
    "Hubble": 1.22 * 500e-9 / 2.4 * k.ARCSEC,
    "JWST": 1.22 * 2.0e-6 / 6.5 * k.ARCSEC,
    "ELT": 1.22 * 2.2e-6 / 39 * k.ARCSEC,
    "EHT": 1.3e-3 / (2 * R_E_MEAN) * k.ARCSEC,
}
assert [round(VALUES[n], 3) for n in ("Hubble", "JWST", "ELT")] == [0.052, 0.077, 0.014]
assert round(VALUES["EHT"] * 1e6) == 21
RING = 42e-6
SIDE = {"eye": 1, "seeing": 1, "Hubble": 1, "JWST": -1, "ELT": -1, "EHT": 1}

ALT = ("A horizontal axis of angle in arcseconds on a logarithmic scale from 10 to the minus 5 to 10 squared. From "
       "right to left: the eye at 1 arcminute, 60 arcseconds; the seeing of the air at about 1 arcsecond; JWST at "
       "2 micrometres, 0.077 arcseconds; Hubble at 500 nanometres, 0.052; the ELT at 2.2 micrometres, 0.014; and "
       "the Event Horizon Telescope at 1.3 millimetres, 21 microarcseconds. An open dot marks the ring of the "
       "black hole of M87, 42 microarcseconds.")


@figure("a1-04-resolution-scale", size=(FULL, 1.5), aspect="auto", alt=ALT)
def resolution_scale(c):
    x0, x1 = -5.4, 2.4
    c.path([(x0, 0), (x1, 0)], color="ink", width=style.AXIS, arrow="->")
    for e in range(-5, 3):
        c.tick((e, 0), (0, 1), length=4)
        c.label((e, 0), f"10^{{{e}}}", pos="below", gap=3, tick=True)
    c.label((x1, 0), r"\theta\ ({}^{\prime\prime})", pos="right", gap=3)
    for name, v in VALUES.items():
        x = math.log10(v)
        s = SIDE[name]
        c.point((x, 0), r=2.2, color="accent")
        c.segment((x, 0), (x, 0.55 * s), color="muted", width=style.CONSTR)
        c.text((x, 0.55 * s), name, pos="above" if s > 0 else "below", gap=1.5)
    xr = math.log10(RING)
    c.point((xr, 0), r=2.2, color="accent", hollow=True)
    c.segment((xr, 0), (xr, -0.55), color="muted", width=style.CONSTR)
    c.text((xr, -0.55), "M87 ring", pos="below", gap=1.5)
    c.path([(x0, 1.0), (x0, -1.0)], color=None)
