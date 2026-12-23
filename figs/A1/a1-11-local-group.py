"""A1, Chapter 11, fig:hub-local-group. The Local Group to scale: the galaxies of McConnachie (2012,
mcconnachie2012, data/A1/local-group) within 1500 kpc of the Sun, seen from the north pole of the Galaxy, as plane()
of _a1_11 places them: x towards the centre of the Galaxy, y towards the longitude 90 degrees, each distance
projected onto the plane of the Galaxy (shortened by the cosine of the latitude). The 8 kpc from the Sun to the
centre of the Galaxy is smaller than a dot, so the Galaxy sits at the origin.

Blue dots: the galaxies that McConnachie counts as companions of the Galaxy; orange: those of Andromeda; grey: the
rest. The dashed circles of 300 kpc about the Galaxy and Andromeda mark the reach of their companions. The program
checks the numbers of sec:hub-galaxies: the 102 rows of the list, the 783 kpc of Andromeda, and that 27 galaxies lie
within 300 kpc of the Sun.
"""

import math

from phb.figlib import figure, style

from _a1_11 import galaxy, local_group, plane

G = local_group()
NEAR = [r for r in G if r["d_kpc"] == "" or r["d_kpc"] <= 1500]
COL = {"MW": "series1", "M31": "series2", "Rest": "muted"}
M31 = plane(galaxy("Andromeda"))
assert len(G) == 102 and galaxy("Andromeda")["d_kpc"] == 783
assert sum(1 for r in G if r["d_kpc"] != "" and r["d_kpc"] < 300) == 27
assert abs(math.hypot(*M31) - 783 * math.cos(math.radians(galaxy("Andromeda")["glat_deg"]))) < 1
NAMES = {"NGC 6822": "right",
         "IC 1613": "left", "WLM (Wolf-Lundmark-Melotte)": "above right", "NGC 3109": "right", "Sextans A": "left",
         "Leo A": "left"}
HOSTS = ("The Galaxy", "Andromeda")
SHORT = {"WLM (Wolf-Lundmark-Melotte)": "WLM"}
# the names in the crowded groups sit in empty parts of the map (x, y in kpc), with a short leader to their dot
LEAD = {"The Galaxy": ("the Galaxy", "right", (330.0, -230.0)), "Andromeda": ("Andromeda", "left", (-720.0, 880.0)),
        "Triangulum": ("Triangulum", "left", (-730.0, 390.0))}

ALT = ("A map of the Local Group to scale, about 2000 by 2600 kiloparsecs, with a bar of 500 kiloparsecs. The "
       "Galaxy sits in the middle, with a crowd of blue dots, its companions, inside a dashed circle of 300 "
       "kiloparsecs. Up and to the left, about 700 kiloparsecs away on the map, Andromeda has its own crowd of "
       "orange dots in a second dashed circle, with Triangulum just below it. Grey dots, the other members, are "
       "scattered around the two groups, among them NGC 6822, IC 1613 and WLM, and a few lie far below, such as "
       "NGC 3109 and Sextans A. An arrow at the top right points to the centre of the Galaxy.")


@figure("a1-11-local-group", size=(4.25, 3.6), aspect="equal", alt=ALT)
def lg(c):
    c.view(-1150, 1050, -1350, 1350)
    for centre in ((0.0, 0.0), M31):
        c.circle(centre, 300.0, color="muted", width=style.CTRL, dash="dashed")
    for r in NEAR:
        p = plane(r)
        c.point(p, color=COL[r["subgroup"]], r=1.3 if r["name"] not in HOSTS else 2.4)
        if r["name"] in NAMES:
            c.text(p, SHORT.get(r["name"], r["name"]), pos=NAMES[r["name"]], gap=3, size="footnotesize")
        if r["name"] in LEAD:
            lab, pos, q = LEAD[r["name"]]
            ux, uy = q[0] - p[0], q[1] - p[1]
            s = (20.0 if r["name"] in HOSTS else 12.0) / math.hypot(ux, uy)    # from the rim of the dot
            c.path([(p[0] + s * ux, p[1] + s * uy), q], color="ink", width=style.CTRL)
            c.text(q, lab, pos=pos, gap=1.5, size="footnotesize", halo=True)
    for r in NEAR:    # the two hosts again, on top of their crowds of companions
        if r["name"] in HOSTS:
            c.point(plane(r), color=COL[r["subgroup"]], r=2.6)
    c.path([(450, -1250), (950, -1250)], color="ink", width=style.CURVE)
    c.text((700, -1250), "500 kpc", pos="above", gap=2, size="footnotesize")
    c.arrow((800, 1250), (1000, 1250), color="ink", width=style.CTRL)
    c.text((800, 1250), "to the centre of the Galaxy", pos="left", gap=2, size="footnotesize", color="muted")
