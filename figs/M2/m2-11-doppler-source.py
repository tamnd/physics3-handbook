"""M2, Chapter 11, fig:wsp-doppler-source. The crests of a source that sends one crest each period T, seen at one
time. (a) The source at rest: circles one wavelength vT apart. (b) The source moves to the right at v_src = v/2: the
crest sent n periods ago is a circle of radius n v T round the point where the source was then, n v_src T behind its
present place. In front the crests are (v - v_src)T = vT/2 apart, behind (v + v_src)T = 3vT/2. Units: vT = 1."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels of crests seen at one time. Left: a source at rest S in the middle of concentric circles one "
       "wavelength apart. Right: a source moving to the right at half the speed of sound, with an arrow v src. The "
       "circles are not concentric: their centres are the earlier places of the source, so the circles crowd "
       "together in front of the source, where the spacing is marked (v minus v src) T, and spread out behind it, "
       "where the spacing is marked (v plus v src) T.")

N = 4
U = 0.5          # v_src / v


@figure("m2-11-doppler-source", size=(FULL, 2.6), panels=2, ratios=(1, 1.35), alt=ALT)
def source(a, b):
    for n in range(1, N + 1):
        a.circle((0, 0), n * 1.0 * 0.55, color="ink", width=style.VECTOR)
    a.point((0, 0), "S", pos="below", color="accent", r=2.4)
    ph.dimension(a, (0.55 * 3, 0), (0.55 * 4, 0), None, offset=0.0)
    a.label((0.55 * 4, 0), "vT", pos="right", gap=4)
    a.caption = "source at rest"
    s = 0.55
    for n in range(1, N + 1):
        b.circle((-n * U * s, 0), n * s, color="ink", width=style.VECTOR)
        b.point((-n * U * s, 0), color="muted", r=1.0)
    b.point((0, 0), "S", pos="above left", color="accent", r=2.4)
    b.arrow((0, 0), (1.2 * s, 0), color="accent", width=1.2)
    b.label((1.25 * s, 0), "v_\\mathrm{src}", pos="above", gap=3, color="accent")
    # spacing in front: crests n = 3 and 4 on the +x axis at -n U s + n s = n s (1 - U)
    xf3, xf4 = 3 * s * (1 - U), 4 * s * (1 - U)
    xb3, xb4 = -3 * s * (1 + U), -4 * s * (1 + U)
    assert abs((xf4 - xf3) - s * (1 - U)) < 1e-12 and abs((xb3 - xb4) - s * (1 + U)) < 1e-12
    ph.dimension(b, (xf3, -0.0), (xf4, 0.0), None, offset=0.0)
    b.label((xf4, 0), "(v - v_\\mathrm{src})T", pos="right", gap=4)
    ph.dimension(b, (xb4, 0), (xb3, 0), None, offset=0.0)
    b.label((xb4, 0), "(v + v_\\mathrm{src})T", pos="left", gap=4)
    b.caption = "source moving at v/2"
