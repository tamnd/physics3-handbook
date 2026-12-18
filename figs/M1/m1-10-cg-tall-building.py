"""M1, Chapter 10, fig:cg-tall-building. A uniform tower of height H, tilted by a small angle, in the field of the
Earth. The weights of equal slices fall with the height as g(z) = g0 R^2 / (R + z)^2. Not to scale: the drawing takes
R = 1.5 H, so that the top slice weighs 36 percent of the bottom one, and G is far below CM. The program also checks the
numbers of the text for a real tower: H = 830 m, R = 6371 km, H^2/(6R) = 1.8 cm, and the field 0.026 percent weaker."""

from _m1_10 import WEIGHT, add, cg_mark, ground, polar

from phb.figlib import HALF, figure, style, tint

H, R_DRAW, N, TILT = 2.4, 1.5, 8, 14.0   # height in units of the drawing, R in units of H, slices, tilt in degrees


def zcg(h, r, n=20000):
    """The height of the centre of gravity of a uniform tower of height h in the field g0 r^2 / (r + z)^2."""
    dz = h / n
    zs = [(i + 0.5) * dz for i in range(n)]
    gs = [r * r / (r + z) ** 2 for z in zs]
    return sum(z * g for z, g in zip(zs, gs)) / sum(gs)


# the real tower of the text
H_REAL, R_EARTH = 830.0, 6.371e6
gap = H_REAL / 2 - zcg(H_REAL, R_EARTH, 2000)
assert abs(gap - H_REAL ** 2 / (6 * R_EARTH)) < 1e-4 and abs(gap - 0.018) < 0.0005
assert abs(100 * (1 - (R_EARTH / (R_EARTH + H_REAL)) ** 2) - 0.026) < 0.0005
# the drawing
ZG = zcg(H, R_DRAW * H)
assert ZG < H / 2

ALT = ("A tall uniform tower, tilted a little to the right, on the ground. Eight arrows point straight down from the "
       "middles of eight equal slices of the tower; they get shorter toward the top. A mark CM is at half the "
       "height of the tower and a mark G is a little lower on its axis. A note says the drawing is not to scale.")


@figure("m1-10-cg-tall-building", size=(HALF, 3.0), alt=ALT)
def tower(c):
    w = 0.45
    u = polar(1, 90 - TILT)                 # along the axis of the tower
    n = polar(1, -TILT)                     # across it, to the right
    foot = (0.0, 0.0)
    ground(c, -0.9, 1.6, 0.0, step=0.2, depth=0.12)
    a, b = add(foot, polar(-w / 2, -TILT)), add(foot, polar(w / 2, -TILT))
    pts = [a, b, add(b, polar(H, 90 - TILT)), add(a, polar(H, 90 - TILT))]
    c.polygon(pts, fill=tint("ink", 0.9), color="ink", width=style.VECTOR)
    for i in range(1, N):
        p = add(a, polar(H * i / N, 90 - TILT))
        c.segment(p, add(p, polar(w, -TILT)), color="muted", width=style.CONSTR)
    for i in range(N):
        z = H * (i + 0.5) / N
        g = (R_DRAW * H) ** 2 / (R_DRAW * H + z) ** 2
        p = add(foot, (u[0] * z, u[1] * z))
        c.arrow(add(p, (0, 0.13 * g)), add(p, (0, -0.13 * g)), color=WEIGHT, width=style.VECTOR)
    cm = (u[0] * H / 2, u[1] * H / 2)
    gp = (u[0] * ZG, u[1] * ZG)
    c.point(cm, r=2.0)
    c.label(add(cm, (n[0] * w / 2, n[1] * w / 2)), "\\mathrm{CM}", pos="right")
    c.segment(cm, add(cm, (n[0] * w / 2, n[1] * w / 2)), color="muted", width=style.CONSTR)
    cg_mark(c, gp, r=0.05)
    c.segment(gp, add(gp, (n[0] * w / 2, n[1] * w / 2)), color="muted", width=style.CONSTR)
    c.label(add(gp, (n[0] * w / 2, n[1] * w / 2)), "G", pos="right")
    c.text((0.35, -0.35), "not to scale", pos="center", color="mutedtext")
