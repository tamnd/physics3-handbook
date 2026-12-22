"""B1, Chapter 4, fig:bdy-stairs. The stair test of ex:bdy-stairs: a person of 70 kg climbs three floors, a height of
9.0 m, in 30 s. The drawing shows the flights of stairs, the height and the time. Not to scale."""

from phb.figlib import figure
from phb.figlib import physics as ph

M, H, T, G = 70.0, 9.0, 30.0, 9.81
assert round(M * G * H) == 6180 and round(M * G * H / T) == 206

ALT = ("Three flights of stairs drawn as a zigzag of steps rising to the right, one flight per floor, with a floor "
       "line at each level. A stick person stands at the foot. A dimension arrow on the right gives the height, 9.0 "
       "m, and a label reads m = 70 kg and t = 30 s.")


@figure("b1-04-stairs", size=(3.6, 2.4), alt=ALT)
def stairs(c):
    ph.ground(c, -0.6, 3.2, 0.0)
    fh, n = 0.6, 6
    for k in range(3):
        y0 = k * fh
        x0 = 0.4 if k % 2 == 0 else 2.4
        d = 1 if k % 2 == 0 else -1
        pts = [(x0, y0)]
        for i in range(n):
            x, y = pts[-1]
            pts += [(x, y + fh / n), (x + d * 2.0 / n, y + fh / n)]
        c.path(pts, color="ink", width=0.8)
        c.segment((-0.2, y0 + fh), (3.0, y0 + fh), color="muted", width=0.4)
    ph.person(c, (0.0, 0.0), h=0.5)
    ph.dimension(c, (3.1, 0), (3.1, 3 * fh), r"9.0\ \mathrm{m}")
    # between the floor lines at 1.2 and 1.8, left of the top flight
    c.label((-0.45, 1.62), r"m = 70\ \mathrm{kg}", pos="right")
    c.label((-0.45, 1.38), r"t = 30\ \mathrm{s}", pos="right")
