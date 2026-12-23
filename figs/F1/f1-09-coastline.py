"""F1, Chapter 9, fig:pwl-coastline. The coast of the island of Great Britain from data/F1/coastline-gb (Natural Earth,
1:10 million), on a transverse Mercator map of a sphere about the meridian 2 degrees west (_f1_09.project), walked with
dividers of three openings G (_f1_09.divider). The grey line is the coast, drawn with points at least 3 km apart; the
line in the accent joins the corners of the walk. Under each map: G and the length L of the walk.
"""

from phb.figlib import FULL, figure

from _f1_09 import GB, WALK

SHOW = [10, 40, 160]
K = 0.0026                                                           # inches for one km


def thin(pts, step=3.0):
    out = [pts[0]]
    for p in pts[1:]:
        if (p[0] - out[-1][0]) ** 2 + (p[1] - out[-1][1]) ** 2 >= step * step:
            out.append(p)
    return out + [pts[-1]]


X0, Y0 = min(x for x, _ in GB), min(y for _, y in GB)
W = (max(x for x, _ in GB) - X0) * K
COAST = thin(GB)

ALT = ("Three maps of the island of Great Britain side by side, each with the coast as a thin grey line. On each map a "
       "line in the accent goes round the island in straight steps of equal length. On the left the steps are short, "
       "and the line follows nearly every bay; it is marked G = 10 km and L = 5410 km. In the middle the steps are "
       "four times longer and cut across the smaller bays; G = 40 km and L = 3925 km. On the right 16 long steps cut "
       "across whole sea lochs and peninsulas; G = 160 km and L = 2564 km.")


@figure("f1-09-coastline", size=(FULL, 3.0), alt=ALT)
def coastline(c):
    for i, g in enumerate(SHOW):
        ox = i * (W + 0.3)

        def m(p, ox=ox):
            return (ox + (p[0] - X0) * K, (p[1] - Y0) * K)

        c.path([m(p) for p in COAST], color="muted", width=0.5)
        corners, length = WALK[g]
        c.path([m(p) for p in corners], color="accent", width=0.9)
        c.text((ox + W / 2, -0.12), f"$G = {g}$ km", pos="below")
        c.text((ox + W / 2, -0.32), f"$L = {round(length)}$ km", pos="below")
