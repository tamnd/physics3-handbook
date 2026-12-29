"""S15, Chapter 13, fig:flu-snow. A person of _s15_13a.SN_M = 60 kg (589 N) stands in snow. (a) In boots, with soles
of _s15_13a.SN_BOOTS = 0.040 m^2 in all, the feet sink into the snow: p = 14.7 kPa. (b) On snow shoes of
_s15_13a.SN_SHOES = 0.40 m^2 for the pair, the person stays on top: p = 1.5 kPa. The person is a stick figure,
drawn the same in both panels; the depths of the dips are in the drawing only.
"""

from _s15_13a import SN_M, SN_P_BOOTS, SN_P_SHOES

from phb.figlib import figure, style
from phb.figlib import physics as ph

H = 1.0                       # the height of the person
X0, X1 = -0.75, 0.75          # the snow
DEPTH = 0.42                  # the snow, below its surface at y = 0
SINK = 0.14                   # the dip of the boots
P_BOOTS = rf"p = {SN_P_BOOTS / 1e3:.1f}\ \mathrm{{kPa}}"
P_SHOES = rf"p = {SN_P_SHOES / 1e3:.1f}\ \mathrm{{kPa}}"
MASS = rf"{SN_M:.0f}\ \mathrm{{kg}}"
assert P_BOOTS == r"p = 14.7\ \mathrm{kPa}" and P_SHOES == r"p = 1.5\ \mathrm{kPa}" and MASS == r"60\ \mathrm{kg}"

ALT = ("Two panels, each with a stick person standing on a layer of snow, labelled 60 kg. (a) In boots: the feet "
       "have sunk into a dip in the snow, labelled p = 14.7 kPa. (b) On snow shoes: each foot stands on a long flat "
       "shoe that lies on top of the snow, labelled p = 1.5 kPa.")


def snow(c, dip=0.0, half=0.0):
    """The snow from X0 to X1 with its surface at y = 0 and a dip of depth `dip` and half-width `half` in the
    middle."""
    top = [(X0, 0.0)]
    if dip > 0:
        top += [(-half - 0.04, 0.0), (-half, -dip), (half, -dip), (half + 0.04, 0.0)]
    top += [(X1, 0.0)]
    c.region(top + [(X1, -DEPTH), (X0, -DEPTH)], color="muted", k=0.88)
    c.path(top, color="ink", width=style.VECTOR)


def boots(a):
    snow(a, SINK, 0.2)
    ph.person(a, (0.0, -SINK), h=H, arm=-75)
    a.label((0.0, H - SINK + 0.03), MASS, pos="above", gap=2.0)
    a.label((0.0, -SINK - 0.03), P_BOOTS, pos="below", gap=2.0)


def shoes(b):
    snow(b)
    b.rounded_rect(-0.42, 0.0, 0.42, 0.045, 0.02, color="ink", width=style.VECTOR, fill="white")
    ph.person(b, (0.0, 0.045), h=H, arm=-75)
    b.label((0.0, H + 0.075), MASS, pos="above", gap=2.0)
    b.label((0.0, -0.03), P_SHOES, pos="below", gap=2.0)


@figure("s15-13-snow", size=(3.7, 1.75), panels=2, alt=ALT)
def picture(a, b):
    for c in (a, b):
        c.view(X0 - 0.02, X1 + 0.02, -DEPTH - 0.02, H + 0.3)
        c.path([(X0, -DEPTH), (X1, H + 0.25)], color=None)
    a.caption = "in boots"
    b.caption = "on snow shoes"
    boots(a)
    shoes(b)
