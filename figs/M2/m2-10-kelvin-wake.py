"""M2, Chapter 10, fig:dsp-kelvin-wake. The crests of the Kelvin wake behind a boat on deep water at two speeds,
drawn at one scale in metres: (a) U = 5 m/s, crests across the track lambda = 2 pi U^2/g = 16.0 m apart;
(b) U = 10 m/s, lambda = 64.0 m. The pattern grows as U^2, but its half-angle stays arcsin(1/3) = 19.47 deg
(full angle 38.9 deg). The crests are those of _m2_10c.kelvin_crest (stationary phase)."""

import math

from phb.figlib import FULL, figure, style, tint

from _m2_10c import HALF_ANGLE, kelvin_crest, wavelength_along

ALT = ("The crests behind a boat on deep water at two speeds, at one scale. Left: at 5 metres per second the "
       "crests across the track are 16 metres apart and the pattern is small. Right: at 10 metres per second they "
       "are 64 metres apart and the pattern is four times larger. In both, the crests fill a wedge whose half-angle "
       "is 19.47 degrees, a full angle of about 39 degrees: the angle does not change with the speed.")


def wake(c, U, n, X):
    lam = wavelength_along(U)
    for k in range(1, n + 1):
        c.path([tuple(q) for q in kelvin_crest(k, lam)], color="accent", width=style.VECTOR)
    t = math.tan(math.radians(HALF_ANGLE))
    for s in (1, -1):
        c.path([(0, 0), (X, -s * t * X)], color="mutedtext", width=style.CTRL, dash="dashed")
    c.path([(0, 0), (X, 0)], color="mutedtext", width=style.CONSTR, dash="dotted")
    c.angle((0, 0), (X, -t * X), (X, 0), r=36)
    c.label((0.32 * X, -0.32 * t * X), "19.47^\\circ", pos="above", gap=3)
    hull = [(-0.6, -0.25), (0.4, -0.25), (0.8, 0.0), (0.4, 0.25), (-0.6, 0.25)]
    sc = lam / 16
    c.path([(x * 4 * sc ** 0.5, y * 4 * sc ** 0.5) for x, y in hull], closed=True, color="ink", width=style.CTRL,
           fill=tint("muted", 0.5))
    y = -t * 2 * lam - 0.25 * lam
    for x in (-lam, -2 * lam):
        c.path([(x, 0), (x, y)], color="mutedtext", width=style.CONSTR, dash="dotted")
    c.path([(-lam, y), (-2 * lam, y)], color="ink", width=style.CTRL, arrow="<->")
    c.label((-1.5 * lam, y), f"\\lambda = {lam:.0f}\\ \\mathrm{{m}}", pos="below")


@figure("m2-10-kelvin-wake", size=(FULL, 2.3), panels=2, ratios=(1, 2), share=True, alt=ALT)
def kwake(a, b):
    wake(a, 5.0, 6, -105)
    a.caption = "slow boat, 5 m/s"
    wake(b, 10.0, 3, -205)
    b.caption = "fast boat, 10 m/s"
