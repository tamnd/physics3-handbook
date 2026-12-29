"""S15, Chapter 13, fig:flu-diver (ex:flu-depth). (a) A lake of fresh water seen in cut, with a scale of depth on the
left: 0, 10 m and 20 m (_s15_13a.DV_DEPTHS), drawn to scale. The pressure at each depth from eq:flu-depth, with
p0 = 101 kPa: 101 kPa at the surface, 199 kPa at 10 m and 297 kPa at 20 m. Two divers, drawn as small stick figures,
swim with the middle of the body at 10 m and at 20 m. (b) A dam seen in cut: the water on the left, a wall that is
thicker at the bottom, and arrows of the push of the water on the wall, longer with the depth (as rho g h; the air
pushes on both sides of the dam and is left out).
"""

from _s15_13a import DV_DEPTHS, DV_LABELS, water

from phb.figlib import figure, style
from phb.figlib import physics as ph

K = 0.1                       # units for each metre of depth in (a)
HD = 0.5                      # the height of a diver
XS = -0.05                    # the scale of depth
PS = [rf"{p}\ \mathrm{{kPa}}" for p in DV_LABELS]
DS = ["0", r"10\ \mathrm{m}", r"20\ \mathrm{m}"]
assert PS == [r"101\ \mathrm{kPa}", r"199\ \mathrm{kPa}", r"297\ \mathrm{kPa}"] and DV_DEPTHS == (0.0, 10.0, 20.0)

ALT = ("Two panels. (a) A lake seen in cut, with a scale of depth on the left marked 0, 10 m and 20 m. At the "
       "surface the pressure is marked 101 kPa. A diver drawn as a small stick figure swims at 10 m, marked 199 kPa, "
       "and another at 20 m, marked 297 kPa. (b) A dam seen in cut, with water on its left. The wall of the dam is "
       "narrow at the top and wide at the bottom. Arrows in the water push on the wall, short near the surface and "
       "longer toward the bottom.")


def lake(a):
    bottom = -K * 23
    water(a, XS, 1.45, bottom, 0.0)
    a.segment((XS, bottom), (1.45, bottom), color="ink", width=style.VECTOR)
    a.segment((XS, 0.0), (XS, bottom), color="ink", width=style.CTRL)
    for d, lab, p in zip(DV_DEPTHS, DS, PS):
        y = -K * d
        a.tick((XS, y), direction=(1, 0), length=3.0)
        a.label((XS, y), lab, pos="left", gap=3.0)
        if d == 0:
            a.label((0.62, 0.0), p, pos="above", gap=2.0)
        else:
            x = 0.25 if d == 10 else 0.5
            ph.person(a, (x, y - 0.48 * HD), h=HD, arm=-40)
            a.helper((XS, y), (x - 0.1, y))
            a.label((x + 0.18, y), p, pos="right", gap=3.0)


def dam(b):
    surf, wall = 1.85, 2.05
    water(b, 0.0, 1.0, 0.0, surf)
    b.polygon([(1.0, 0.0), (1.0, wall), (1.3, wall), (2.1, 0.0)], color="ink", width=style.VECTOR,
              fill="muted!35")
    ph.ground(b, -0.05, 2.35, 0.0)
    for y in (1.55, 1.2, 0.85, 0.5, 0.15):
        L = 0.42 * (surf - y) / surf + 0.02
        b.arrow((1.0 - L - 0.02, y), (1.0, y), color="ink", width=style.VECTOR)
    b.text((0.35, surf + 0.06), "water", pos="above")
    b.text((1.45, 0.75), "dam", pos="center")


@figure("s15-13-diver", size=(4.75, 2.3), panels=2, ratios=(1.15, 1.0), alt=ALT)
def picture(a, b):
    a.caption = "a diver at three depths"
    b.caption = "a dam"
    lake(a)
    dam(b)
