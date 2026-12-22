"""S14, Chapter 9, fig:wgt-exr-two-scales (exr:wgt-two-scales, made up). A woman stands at rest with one foot on each
of two bathroom scales on a level floor. Each display is drawn large beside its scale, joined to it by a thin grey
line: the left scale shows 34.2 kg and the right scale 29.8 kg (TWO_KG of _s14_09c). One canvas in inches.
"""

from _s14_09c import TWO_KG, bath_scale, display, leader

from phb.figlib import figure
from phb.figlib import physics as ph

HP = 1.5                      # the height of the person
FOOT = 0.13 * HP              # the distance of each foot from her middle (physics.person)
SW = 0.3                      # the width of a scale

assert TWO_KG == (34.2, 29.8)

ALT = ("A stick person stands with her left foot on one bathroom scale and her right foot on a second bathroom scale, "
       "side by side on a hatched floor. To the left a large display, joined to the left scale by a thin line, shows "
       "34.2 kg. To the right a large display, joined to the right scale, shows 29.8 kg.")


@figure("s14-09-exr-two-scales", size=(3.6, 1.75), alt=ALT)
def two_scales(c):
    ph.ground(c, -0.75, 0.75, 0.0)
    tops = [bath_scale(c, (s * FOOT, 0.0), w=SW) for s in (-1, 1)]
    ph.person(c, (0.0, float(tops[0][1])), h=HP, arm=-75.0)
    for s, kg, top in zip((-1, 1), TWO_KG, tops):
        p = (s * 1.05, 0.62)
        display(c, p, f"{kg:.1f} kg", w=0.62, h=0.2)
        leader(c, (p[0], p[1] - 0.1), (float(top[0]) + s * SW / 2, float(top[1]) - 0.035))
