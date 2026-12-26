"""R1, Chapter 3, fig:tdl-ring. The muon storage ring of CERN [bailey1977], seen from above, as a sketch.

The muons circle counterclockwise on an orbit of radius 7.0 m, 14 m across, at gamma = 29.33, held by a field of
1.47 T across the plane of the ring (_r1_03). Twenty counters sit round the inner edge. One muon decays at the dot,
and its electron, of lower momentum, curls inward on a smaller circle of radius 2 m (drawn, not computed) until it
meets a counter.
"""

import math

from _r1_03 import G_RING, R_RING

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

S = 0.14                          # inches of drawing per metre
R_IN = R_RING - 2.0               # m, the counters
R_E = 2.0                         # m, the radius of the electron track in the sketch
A_DEC = 50.0                      # degrees, where the muon decays
N_COUNT = 20


def electron():
    """Points of the electron track (m) from the decay to the circle of the counters, and the angle of the hit."""
    u = (math.cos(math.radians(A_DEC)), math.sin(math.radians(A_DEC)))
    q = ((R_RING - R_E) * u[0], (R_RING - R_E) * u[1])
    pts = []
    for k in range(400):
        phi = math.radians(A_DEC) + k * 0.005
        p = (q[0] + R_E * math.cos(phi), q[1] + R_E * math.sin(phi))
        pts.append(p)
        if math.hypot(*p) <= R_IN:
            return pts, math.degrees(math.atan2(p[1], p[0]))
    raise ValueError("the electron misses the counters")


TRACK, A_HIT = electron()
assert A_DEC < A_HIT < A_DEC + 90

ALT = ("A sketch of the storage ring seen from above: a circle 14 metres across, with an arrow along it showing the "
       "muons circling counterclockwise at gamma equal to 29.33. A magnetic field of 1.47 tesla points out of the "
       "page. Twenty short counters sit round the inside of the ring. At one point a muon decays, and from there an "
       "electron track curls inward on a tighter curve and ends at one of the counters.")


def sp(p):
    return (S * p[0], S * p[1])


@figure("r1-03-ring", size=(WIDE, 2.6), alt=ALT)
def ring(c):
    c.circle((0.0, 0.0), S * R_RING, color="accent", width=style.CURVE)
    c.arc((0.0, 0.0), S * (R_RING + 0.9), 115.0, 165.0, color="accent", width=style.VECTOR, arrow="->")
    c.label(sp(((R_RING + 0.9) * math.cos(math.radians(140)), (R_RING + 0.9) * math.sin(math.radians(140)))),
            r"\mu,\ \gamma = 29.33", pos="above left", color="accent", gap=4)
    for k in range(N_COUNT):
        a = math.radians(A_HIT + k * 360.0 / N_COUNT)
        u = (math.cos(a), math.sin(a))
        v = (-u[1], u[0])
        h = 0.6                   # m, half the length of a counter
        c.segment(sp((R_IN * u[0] - h * v[0], R_IN * u[1] - h * v[1])),
                  sp((R_IN * u[0] + h * v[0], R_IN * u[1] + h * v[1])), color="ink", width=2.4)
    a0 = math.radians(A_HIT + 90.0)              # the counter at about 163 degrees, on the left
    c.text(sp((R_IN * math.cos(a0), R_IN * math.sin(a0))), "counters", pos="right", gap=8)
    c.path([sp(p) for p in TRACK], color="ink", width=style.VECTOR, dash="dashed", arrow="->")
    c.point(sp(TRACK[0]), color="accent", r=3.0)
    c.text(sp(TRACK[0]), "decay", pos="right", gap=5)
    mid = min(TRACK, key=lambda p: abs(math.hypot(*p) - (R_RING + R_IN) / 2))   # half way from the ring to the counters
    c.label(sp(mid), r"e", pos="above left", gap=3)
    # the field out of the page, at the centre
    c.circle((0.0, 0.0), 0.09, color="ink", width=style.VECTOR)
    c.point((0.0, 0.0), color="ink", r=1.4)
    c.label((0.0, 0.0), r"B = 1.47\ \mathrm{T}", pos="below", gap=8)
    ph.dimension(c, sp((-R_RING, 0.0)), sp((R_RING, 0.0)), r"14\ \mathrm{m}", offset=-S * (R_RING + 2.2))
    assert G_RING == 29.33
