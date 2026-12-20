"""M1, Chapter 12, fig:jupiter-moons. Weighing Jupiter with Io and with Callisto: what the third law gives, and the
parts that are not the mass of Jupiter.

For each moon, a and T are the means over one year of Horizons positions in _m1_12_data.py, and the law gives
K = 4 pi^2 a^3 / T^2. The figure plots K / GM_J - 1 in units of 1e-4, where GM_J = 126 686 533 km^3/s^2 is GM of
Jupiter without its moons from the Juno gravity data. Then it takes away, in turn:
- the bulge of Jupiter, which makes the pull larger by (3/2) J2 (R/a)^2, with J2 = 0.014697 and R = 71 492 km
  (Iess et al. 2018);
- for Io, the mass of Io; for Callisto, the mass of Callisto and the mean pull of Io, Europa and Ganymede, each spread
  on a ring of its own radius (inside the ring of radius b, the mean pull of a ring of mass m at the distance a > b is
  G m / a^2 times the sum over n of (2n + 1) [(2n)! / (4^n n!^2)]^2 (b/a)^(2n)).
The masses of the moons are the GM of the JPL satellite ephemerides (km^3/s^2): Io 5959.916, Europa 3202.739,
Ganymede 9887.834, Callisto 7179.289. The program checks the numbers of Section 12.5: GM from Callisto is
1.267 21e17 m^3/s^2, Io gives a value larger by 4 parts in 1e4, Ganymede the value of Callisto to 4 parts in 1e6, the
bulge is 6.3 parts in 1e4 for Io and 0.3 for Callisto, the moons give 2.4 for Callisto, and what is left over is
within 4 parts in 1e6 of zero for both moons.
"""

import math

from _m1_12 import DAY
from _m1_12_data import DATA

from phb.figlib import FULL, figure, style

GM_J = 1.26686533e17                    # m^3/s^2, Jupiter without its moons (Juno)
J2, R = 0.014697, 71492.0               # Iess et al. 2018; R in km
GM_MOON = {"Io": 5959.916e9, "Europa": 3202.739e9, "Ganymede": 9887.834e9, "Callisto": 7179.289e9}
M = DATA["moons"]


def law(name):
    d = M[name]
    return 4 * math.pi ** 2 * (d["a"] * 1e3) ** 3 / (d["T"] * DAY) ** 2


def ring(x, n=40):
    """The mean pull of a ring of radius b at the distance a > b in its plane, over G m / a^2, with x = b/a."""
    s, c = 0.0, 1.0
    for k in range(n):
        if k > 0:
            c *= ((2 * k - 1) / (2 * k)) ** 2
        s += (2 * k + 1) * c * x ** (2 * k)
    return s


def parts(name):
    a = M[name]["a"]
    raw = (law(name) / GM_J - 1) * 1e4
    bulge = 1.5 * J2 * (R / a) ** 2 * 1e4
    moons = GM_MOON[name] / GM_J * 1e4
    for inner in ("Io", "Europa", "Ganymede"):
        if M[inner]["a"] < a:
            moons += GM_MOON[inner] / GM_J * ring(M[inner]["a"] / a) * 1e4
    return raw, bulge, moons, raw - bulge - moons


IO, CAL = parts("Io"), parts("Callisto")
assert abs(law("Callisto") / 1e17 - 1.26721) < 5e-6
assert abs(IO[0] - CAL[0] - 4) < 0.1 and abs(parts("Ganymede")[0] - CAL[0]) < 0.04
assert round(IO[1], 1) == 6.3 and round(CAL[1], 1) == 0.3 and round(CAL[2], 1) == 2.4
assert abs(IO[3]) < 0.04 and abs(CAL[3]) < 0.04

ALT = ("A chart with two groups of three rows, for Io and for Callisto, on a scale in parts in ten thousand. For Io, "
       "a bar from zero to 6.77 gives the value from the third law; an arrow takes away 6.33 for the bulge of "
       "Jupiter, and a short arrow takes away 0.47 for the mass of Io, which ends near zero. For Callisto, a bar to "
       "2.73; an arrow takes away 0.32 for the bulge and an arrow takes away 2.39 for the moons, which ends near zero.")

ROWS = [("Io", IO, "mass of Io"), ("Callisto", CAL, "moons")]
H = 0.32


@figure("m1-12-jupiter-moons", size=(FULL, 2.3), aspect="auto", alt=ALT)
def jupiter_moons(c):
    c.view(-3.2, 8.1, -1.75, 7.4)
    c.segment((-0.5, 0), (7.4, 0), width=style.AXIS, arrow="->")
    for x in range(8):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), str(x), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((3.5, -0.85), r"4\pi^2a^3/(T^2GM_\mathrm{J})-1\ (10^{-4})", pos="below", size="footnotesize")
    c.segment((0, 0), (0, 7.1), color="muted", width=style.CTRL, dash="dashed")
    y = 7.1
    for name, (raw, bulge, moons, left), mlabel in ROWS:
        y -= 0.95
        c.text((-0.7, y), name, pos="left", size="footnotesize")
        c.region([(0, y - H), (raw, y - H), (raw, y + H), (0, y + H)], color="accent", k=0.55, edge="accent")
        c.label((raw, y), f"{raw:.2f}", pos="right", size="footnotesize")
        y -= 0.95
        c.text((-0.7, y), "bulge", pos="left", size="footnotesize")
        c.segment((raw, y + 0.95 - H), (raw, y), color="muted", width=style.CTRL, dash="dashed")
        c.arrow((raw, y), (raw - bulge, y), width=style.VECTOR)
        c.label((raw, y), f"-{bulge:.2f}", pos="right", size="footnotesize")
        y -= 0.95
        c.text((-0.7, y), mlabel, pos="left", size="footnotesize")
        c.segment((raw - bulge, y + 0.95), (raw - bulge, y), color="muted", width=style.CTRL, dash="dashed")
        c.arrow((raw - bulge, y), (left, y), width=style.VECTOR)
        c.label((raw - bulge, y), f"-{moons:.2f}", pos="right", size="footnotesize")
        c.point((left, y), r=2.0, color="accent")
        y -= 0.25
