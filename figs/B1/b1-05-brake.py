"""B1, Chapter 5, fig:bik-brake, Section 5 (power and braking). A rider and a bicycle that slow down with the front
brake, from the side, the front to the right. The model of the text: m = 80 kg, wheelbase w = 1.0 m, the centre of
mass h = 1.1 m high and b = 0.6 m behind the front contact. The forces are drawn to one scale for a deceleration
a = 3.0 m/s^2: F_N,R = m (g b - a h) / w from eq:bik-rear-load, F_N,F = m g - F_N,R and F_f,F = m a. The asserts
check the balance of the forces and of the torques about the centre of mass, and a_max = g b / h = 5.35 m/s^2."""

import sys
from pathlib import Path

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

sys.path.insert(0, str(Path(__file__).parent))
from _b1_05b import side  # noqa: E402

G, M, W, H, B, A = 9.81, 80.0, 1.0, 1.1, 0.6, 3.0
NR = M * (G * B - A * H) / W
NF = M * G - NR
FF = M * A
CM = np.array([W - B, H])
assert NR > 0 and abs(NF * B - NR * (W - B) - FF * H) < 1e-9      # the torques about the centre of mass
assert round(G * B / H, 2) == 5.35
S = 0.6 / (M * G)                                                   # metres of arrow for each newton

ALT = ("A bicycle and a rider from the side, with the front to the right, on a hatched ground. The centre of mass is "
       "marked by a quartered circle near the hip of the rider. From it the weight m g points down. At the front "
       "contact a long arrow F N F points up, and a shorter arrow F f F points back along the ground. At the back "
       "contact a short arrow F N R points up. On the left, a vertical distance h runs from the ground up to the "
       "height of the centre of mass, and below the ground the distance b runs from below the centre of mass to the front contact.")


@figure("b1-05-brake", size=(3.6, 2.9), alt=ALT)
def brake(c):
    ph.ground(c, -0.55, 1.4, 0.0)
    side(c, w=W, rr=0.34, rf=0.34, head=72.0, trail=0.06)
    ph.cm_mark(c, CM, r=0.04)
    tip = ph.force(c, CM, (0, -M * G * S), None, kind="weight")
    c.label(tip, r"m\mathbf{g}", pos="right", halo=True)
    ph.force(c, (W, 0), (0, NF * S), r"F_\mathrm{N,F}", kind="normal", pos="right", at=0.75)
    ph.force(c, (0, 0), (0, NR * S), r"F_\mathrm{N,R}", kind="normal", pos="left")
    ph.force(c, (W, 0), (-FF * S, 0), r"F_\mathrm{f,F}", kind="friction", pos="below")
    ph.dimension(c, (-0.45, 0), (-0.45, H), "h", offset=0)
    c.segment((-0.5, H), CM - (0.05, 0), color="muted", width=0.5, dash="dashed")
    ph.dimension(c, (W - B, 0), (W, 0), "b", offset=-0.2)
    c.view(-0.6, 1.4, -0.3, 1.75)
