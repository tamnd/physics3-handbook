"""Z0, the gallery of the physics kit (docs/figures.md): orbits r = p / (1 + e cos nu) for four eccentricities, from
ph.conic, and the paths of a ball thrown at 10 m/s at three angles, from ph.projectile. The paths at 30 and 60
degrees land at the same place, as the text of M1 Chapter 2 says."""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph


@figure("z0-conics", size=(FULL, 2.0), panels=2, ratios=(1, 1.3),
        alt="Left: a circle, an ellipse, a parabola and a hyperbola about one focus, labelled with their "
            "eccentricities 0, 0.5, 1 and 1.6. Right: three paths of a ball thrown at 30, 45 and 60 degrees; the "
            "path at 45 degrees goes furthest.")
def conics(a, b):
    a.circle((0, 0), 0.07, color="accent", fill="accent!40")
    for e, dash in ((0.0, "solid"), (0.5, "solid"), (1.0, "dashed"), (1.6, "dotted")):
        pts = ph.conic(1.0, e, rmax=2.6)
        col = "accent" if e == 0.5 else "ink"
        a.path(pts, color=col, width=1.0, dash=dash)
        a.label(pts[len(pts) // 3], f"e = {e:g}", color=col)
    a.caption = "conics"
    ph.ground(b, -0.4, 10.8)
    ends = {}
    for deg in (30, 45, 60):
        path = ph.projectile(10.0, deg)
        ends[deg] = path[-1][0]
        b.path(path, color="accent" if deg == 45 else "ink", width=1.0)
        b.label(path[len(path) // 2], f"{deg}^\\circ", pos="above")
    assert abs(ends[30] - ends[60]) < 1e-9 and ends[45] > ends[30]
    b.caption = "projectiles"
