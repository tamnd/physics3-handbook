"""M1, front matter, fig:m1-accelerations. The accelerations that M1 meets, on one logarithmic scale.

Each value is computed here from its inputs, with the chapter that uses it:
- the Moon falls toward the Earth with v^2/r, r = 384 400 km, period 27.32 days (Chapter 11);
- the Earth goes around the Sun with 4 pi^2 au / year^2 (Chapter 12);
- a point on the equator turns with the Earth with Omega^2 R_E (Chapter 13);
- a lift starts with about 1 m/s^2 (the lab of Chapter 1; a typical phone record);
- the ISS falls with g at 420 km of height, GM_E / (R_E + h)^2 (Chapter 12);
- a stone falls with g_n (Chapter 1);
- a salad spinner of radius 10 cm at 5 turns per second, omega^2 r (the lab of Chapter 2);
- a car at 56 km/h that stops in 0.10 s, the mean over the crash (the data lab of Chapter 6).
"""

import math

from phb.figlib import FULL, figure

GM_E, R_E, AU, YEAR = 3.986004e14, 6.3781e6, 149597870700.0, 365.25 * 86400
OMEGA = 7.292115e-5            # rad/s, the rotation of the Earth relative to the stars

moon = (2 * math.pi / (27.321661 * 86400)) ** 2 * 3.844e8
sun = 4 * math.pi ** 2 * AU / YEAR ** 2
equator = OMEGA ** 2 * R_E
iss = GM_E / (R_E + 4.2e5) ** 2
spinner = (2 * math.pi * 5) ** 2 * 0.10
crash = (56 / 3.6) / 0.10
assert abs(moon - 2.72e-3) < 0.01e-3 and abs(sun - 5.93e-3) < 0.01e-3 and abs(equator - 0.0339) < 0.0001
assert abs(iss - 8.63) < 0.01 and abs(spinner - 98.7) < 0.1 and abs(crash - 155.6) < 0.1

ITEMS = [  # value, words, above or below
    (moon, "the Moon around the Earth", True),
    (sun, "the Earth around the Sun", False),
    (equator, "the equator, turning with the Earth", True),
    (1.0, "a lift that starts", False),
    (iss, "the ISS", True),
    (9.80665, "a falling stone", False),
    (spinner, "a salad spinner", True),
    (crash, "a car crash at 56 km/h", False),
]

ALT = ("A horizontal logarithmic scale of acceleration from 0.001 to 1000 metres per second squared, with eight "
       "marks: the Moon around the Earth, 0.0027; the Earth around the Sun, 0.0059; the equator turning with the "
       "Earth, 0.034; a lift that starts, about 1; the ISS, 8.6; a falling stone, 9.8; a salad spinner, 99; a car "
       "crash, 160.")

U = 1.6        # canvas units for one power of ten


@figure("m1-00-accelerations", size=(FULL, 1.55), alt=ALT)
def accelerations(c):
    c.segment((-3 * U - 0.2, 0), (3 * U + 0.2, 0), color="ink", width=0.6)
    for n in range(-3, 4):
        c.tick((n * U, 0), length=3.0)
        c.label((n * U, 0), f"10^{{{n}}}", pos="below", size="small")
    c.text((3 * U + 0.35, 0), "m/s²", pos="right", size="small")
    for i, (a, words, up) in enumerate(ITEMS):
        x = math.log10(a) * U
        c.point((x, 0), color="accent")
        h = (0.55 if i % 4 < 2 else 1.05) * (1 if up else -1)
        h = h - 0.25 if not up else h
        c.segment((x, 0.06 if up else -0.06), (x, h), color="muted", width=0.4)
        c.text((x, h), words, pos="above" if up else "below", size="small")
    c.view(-3 * U - 0.6, 3 * U + 0.9, -1.75, 1.45)
