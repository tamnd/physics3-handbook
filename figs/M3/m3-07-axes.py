"""M3, Chapter 7, fig:rgd-axes (ex:rgd-phone-corner). The face of the phone, drawn to 20 units per metre, with the
corner O at the origin and the long edge along x. The principal axes about O (_m3_07): the axis of least moment,
1.125e-4 kg m^2, at 21.8 degrees from the long edge; the second, 1.423e-3 kg m^2, in the face at right angles to it;
the third, 1.534e-3 kg m^2, across the screen (out of the page at O). The diagonal of the face, at 25.9 degrees, is
dashed. The ellipse is the cut of the ellipsoid of inertia about O by the plane of the face, x_i I_ij x_j = const,
drawn with the half axis 1.3 along the axis of least moment; across it the half axis is sqrt(1.125e-4/1.423e-3) of
that, 1/3.56."""

import math

import numpy as np

import _m3_07 as k
from phb.figlib import WIDE, figure, style

S, R1 = 20.0, 1.3
R2 = R1 * math.sqrt(k.CI1 / k.CI2)
assert round(R1 / R2, 2) == 3.56
W, H = S * k.PA, S * k.PB
T = math.radians(k.CANG)
E1 = np.array([math.cos(T), math.sin(T)])
E2 = np.array([-math.sin(T), math.cos(T)])
_n = np.array([math.cos(math.radians(k.DIAG)), math.sin(math.radians(k.DIAG))])
# the moment about the diagonal (the same line as through the centre, 1.19e-4 in F4) lies between the two
_in = _n @ k.CORNER[:2, :2] @ _n
assert k.CI1 < _in < k.CI2 and round(_in, 6) == 1.19e-4
ALT = ("The face of a phone with its lower left corner O at the origin and its long edge to the right. From O an "
       "arrow 1 runs up to the right at 21.8 degrees from the long edge, just below the dashed diagonal of the face "
       "at 25.9 degrees. Arrow 2 runs from O at right angles to arrow 1, up and to the left. A dot in a circle at O "
       "marks axis 3, out of the page. A long thin ellipse centred on O lies along arrow 1, reaching across part of "
       "the phone on one side and out past the corner on the other.")


@figure("m3-07-axes", size=(WIDE, 2.4), alt=ALT)
def axes(c):
    k.phone_face(c, W, H, centre=(W / 2, H / 2), r=0.12)
    t = np.radians(np.linspace(0, 360, 181))
    ell = np.outer(R1 * np.cos(t), E1) + np.outer(R2 * np.sin(t), E2)
    c.path(ell, color="accent", width=style.CURVE, closed=True)
    c.path([(0, 0), (W, H)], color="muted", width=style.CTRL, dash="dashed")
    c.arrow((0, 0), tuple(2.25 * E1), color="ink", width=style.VECTOR)
    c.label(tuple(2.25 * E1), "1", pos="right", gap=2)
    c.arrow((0, 0), tuple(0.85 * E2), color="ink", width=style.VECTOR)
    c.label(tuple(0.85 * E2), "2", pos="above left", gap=2)
    k.out_of_page(c, (0, 0))
    c.label((0, 0), "3", pos="below left", gap=5)
    c.label((0, 0), "O", pos="below right", gap=5)
    c.arc((0, 0), 2.0, 0, k.CANG, color="ink", width=style.CTRL)
    m = T / 2
    c.label(2.0 * np.array([math.cos(m), math.sin(m)]), rf"{k.CANG:.1f}^\circ", pos="left", gap=2, size="small")
    c.arc((0, 0), 2.6, 0, k.DIAG, color="muted", width=style.CTRL)
    d = math.radians(k.DIAG)
    c.label(2.6 * np.array([math.cos(d), math.sin(d)]), rf"{k.DIAG:.1f}^\circ", pos="above left", gap=2,
            size="small", color="mutedtext")
