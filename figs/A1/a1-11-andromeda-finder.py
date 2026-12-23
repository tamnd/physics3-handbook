"""A1, Chapter 11, fig:hub-finder. A chart for finding the Andromeda Galaxy: the stars brighter than V = 4.6 within
28 degrees of M31 from the Bright Star Catalogue (hoffleit1991), and the places of M31 and M33 of McConnachie (2012),
data/A1/andromeda-field. The gnomonic projection about RA 14 degrees, Dec 46 degrees, north up and east to the left,
as the sky looks to a person who faces it with the chart held up. The size of a dot grows with the brightness of
the star.

The lines join the W of Cassiopeia (beta, alpha, gamma, delta, epsilon Cas), the chain of Andromeda (Alpheratz,
delta, Mirach and gamma And), and the two steps from Mirach through mu And to nu And, with M31 1.3 degrees beyond
nu And. The oval of M31 is 3 by 1 degrees at the position angle 38 degrees, the size of the part seen with
binoculars from a dark place. The program checks that M31 lies within 1.5 degrees of nu And and 7.7 degrees
from Mirach, as the lab says.
"""

import math

from phb.figlib import figure, style
from phb.figlib import physics as ph

from _a1_11 import field, gnomonic

RA0, DEC0 = 14.0, 46.0
F = field()
STARS = {int(r["hr"]): r for r in F if r["kind"] == "star"}
GAL = {r["name"]: r for r in F if r["kind"] == "galaxy"}


def sep(a: dict, b: dict) -> float:
    """The angle between two places on the sky, degrees."""
    a1, d1, a2, d2 = map(math.radians, (a["ra_deg"], a["dec_deg"], b["ra_deg"], b["dec_deg"]))
    return math.degrees(math.acos(min(1.0, math.sin(d1) * math.sin(d2) +
                                      math.cos(d1) * math.cos(d2) * math.cos(a1 - a2))))


def at(r: dict):
    return gnomonic(r["ra_deg"], r["dec_deg"], RA0, DEC0)


CAS = [21, 168, 264, 403, 542]
AND = [15, 165, 337, 603]
STEP = [337, 269, 226]
NAMES = {15: "Alpheratz", 337: "Mirach", 269: r"\mu", 226: r"\nu", 603: r"\gamma", 165: r"\delta"}
assert sep(STARS[226], GAL["M31"]) < 1.5 and round(sep(STARS[337], GAL["M31"]), 1) == 7.7
assert round(sep(STARS[337], STARS[269]), 1) == 3.9 and round(sep(STARS[269], STARS[226]), 1) == 2.9
assert len(STARS) == 60

ALT = ("A star chart, north up and east to the left. At the top, five bright stars form the W of Cassiopeia, "
       "joined by lines. Across the lower part, four bright stars form the chain of Andromeda, from Alpheratz at "
       "the lower right through Mirach to gamma Andromedae at the left. From Mirach a line goes up and to the "
       "right, through the fainter stars mu and nu Andromedae, to a small oval, the Andromeda Galaxy, about a third "
       "of the way from the chain to the W. A smaller oval below Mirach and to the left marks the Triangulum "
       "Galaxy. Dots of many sizes mark the other stars, the brighter the larger. A bar shows 5 degrees.")


@figure("a1-11-andromeda-finder", size=(4.25, 3.6), aspect="equal", alt=ALT)
def finder(c):
    c.view(-27, 22, -24, 19)
    for r in STARS.values():
        x, y = at(r)
        c.point((x, y), color="ink", r=0.5 + 0.8 * (4.7 - r["vmag"]))
    for chain in (CAS, AND, STEP):
        c.path([at(STARS[h]) for h in chain], color="muted", width=style.CTRL)
    m31 = at(GAL["M31"])
    c.path([at(STARS[226]), m31], color="muted", width=style.CTRL, dash="dashed")
    # the position angle is measured from north through east, and east is to the left
    ph.ellipse(c, m31, 1.5, 0.5, angle=90 + 38, color="accent", width=style.CURVE)
    c.text(m31, "Andromeda Galaxy", pos="right", color="accent", gap=6)
    m33 = at(GAL["M33"])
    ph.ellipse(c, m33, 0.5, 0.3, angle=90 + 23, color="accent", width=style.CTRL)
    c.text(m33, "Triangulum Galaxy", pos="above", color="accent", gap=4, size="footnotesize")
    for h, name in NAMES.items():
        math_ = name.startswith("\\")
        side = "below" if h in (15, 337, 603) else "below left" if h == 165 else "left"
        c.label(at(STARS[h]), name, pos=side, math=math_, size="footnotesize", gap=3)
    c.text(at(STARS[264]) + (0.0, 2.2), "Cassiopeia", pos="above", size="footnotesize")
    c.path([(14, -22), (19, -22)], color="ink", width=style.CURVE)
    c.text((16.5, -22), "5 degrees", pos="above", gap=2, size="footnotesize")
    c.text((-26, 17.5), "N up, E left", pos="right", size="footnotesize", color="muted")
