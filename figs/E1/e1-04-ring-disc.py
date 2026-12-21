"""E1, Chapter 4, fig:pot-ring-disc. The potential and the field on the axis of a ring and of a disc.

The ring of ex:efl-ring and ex:pot-ring: R = 5.0 cm, Q = 10 nC, V = kQ/sqrt(z^2 + R^2). The disc of ex:efl-disc and
ex:pot-disc: R = 10 cm, Q = 10 nC, V = (sigma/2 eps0)(sqrt(z^2 + R^2) - z) with sigma/2 eps0 = 2kQ/R^2. With z in cm
and V in kV, kQ = 0.8988 kV m = 89.88 kV cm. Both start at 1.80 kV at the centre: kQ/R for the ring of 5 cm, 2kQ/R
for the disc of 10 cm. Panel (b) is the field E_z = -dV/dz, taken from the curves of (a) by central differences, in
kV/m; it agrees with eq:efl-ring and eq:efl-disc, which the assertions test.
"""

import math

from _e1_04 import K

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Q = 10e-9
KQ = K * Q * 100 / 1000          # kQ in kV cm, 89.88
RR, RD = 5.0, 10.0               # the radii in cm


def v_ring(z):
    return KQ / math.sqrt(z * z + RR * RR)


def v_disc(z):
    return 2 * KQ / RD**2 * (math.sqrt(z * z + RD * RD) - z)


def v_point(z):
    return KQ / z


def field(v, z, h=1e-4):
    """E_z = -dV/dz in kV/m (V in kV, z in cm)."""
    return -(v(z + h) - v(max(z - h, 0.0))) / ((z + h) - max(z - h, 0.0)) * 100


assert abs(v_ring(0) - 1.7975) < 1e-3 and abs(v_disc(0) - 1.7975) < 1e-3
assert abs(v_ring(10) - 0.8039) < 1e-4 and abs(v_disc(10) - 0.7446) < 1e-4
# the slope of V gives the fields of Chapter 2: 6.4e3 V/m for the ring at 10 cm (eq:efl-ring), sigma/2 eps0 at the disc
assert abs(field(v_ring, 10) - KQ * 10 / (10**2 + RR**2) ** 1.5 * 100) < 1e-3 and round(field(v_ring, 10), 1) == 6.4
assert abs(field(v_disc, 1e-3) - 17.97) < 0.05

ALT = ("Two graphs against the distance z along the axis, from 0 to 30 centimetres. The first is the potential in "
       "kilovolts. The curves of the ring and of the disc both start at 1.80 kilovolts at the centre with a flat or a "
       "falling start, and fall toward the dashed curve kQ over z of a point charge, which they nearly join beyond "
       "20 centimetres. Dots mark 804 volts for the ring and 745 volts for the disc at 10 centimetres. The second is "
       "the field in kilovolts per metre: the field of the ring starts at zero, peaks near 3.5 centimetres and falls; "
       "the field of the disc starts at 18 kilovolts per metre and falls.")


@figure("e1-04-ring-disc", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def ring_disc(a, b):
    f = ph.Frame(a, (0, 30), (0, 2.0), box=(0, 0, 3.0, 2.4))
    f.axes("z", "V", "cm", "kV", xticks=[0, 10, 20, 30], yticks=[0, 0.5, 1.0, 1.5, 2.0])
    f.curve(v_point, 6.0, 30, color="muted", dash="dashed", width=style.VECTOR)
    f.curve(v_ring, 0, 30, color="accent")
    f.curve(v_disc, 0, 30, color="ink")
    f.point(10, v_ring(10), color="accent")
    f.point(10, v_disc(10), color="ink")
    a.label(f(10, v_ring(10)), r"804\ \mathrm{V}", pos="above right", color="accent", size="footnotesize")
    a.label(f(10, v_disc(10)), r"745\ \mathrm{V}", pos="below left", size="footnotesize")
    a.text(f(3.0, v_ring(3.0)), "ring", pos="above right", color="accent")
    a.text(f(5.5, v_disc(5.5)), "disc", pos="below left")
    a.label(f(21, v_point(21)), r"kQ/z", pos="above right", color="mutedtext")
    a.caption = "the potential"
    g = ph.Frame(b, (0, 30), (0, 20), box=(0, 0, 3.0, 2.4))
    g.axes("z", "E_z", "cm", "kV/m", xticks=[0, 10, 20, 30], yticks=[0, 5, 10, 15, 20])
    g.curve(lambda z: field(v_ring, z), 0, 30, color="accent")
    g.curve(lambda z: field(v_disc, z), 0.001, 30, color="ink")
    g.point(10, field(v_ring, 10), color="accent")
    b.label(g(10, field(v_ring, 10)), r"6.4\ \mathrm{kV/m}", pos="above right", color="accent", size="footnotesize")
    b.text(g(6.0, field(v_ring, 6.0)), "ring", pos="above right", color="accent")
    b.text(g(7.0, field(v_disc, 7.0)), "disc", pos="below left")
    b.caption = r"the field, $-\mathrm{d}V/\mathrm{d}z$"
