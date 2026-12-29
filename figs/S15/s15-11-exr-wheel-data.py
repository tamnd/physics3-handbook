"""S15, Chapter 11, fig:moi-exr-wheel-data (exr:moi-wheel-data). Simulated readings of the acceleration a of a mass
m that hangs from a light string on the rim of a wheel of radius 0.050 m, for m = 0.10, 0.20 and 0.30 kg (WD_* of
_s15_11c.py), as points with no line. The mass axis runs on to 0.40 kg, the mass of part (d), so that a reader can
see the room for the prediction. A faint dashed line from the origin through the first point shows what three
times the mass would give if a grew in proportion to m.
"""

from _s15_11c import WD_A, WD_M

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert WD_M == (0.10, 0.20, 0.30) and WD_A == (0.88, 1.65, 2.25)

ALT = ("A graph of the acceleration a in metres per second squared, from 0 to 3, against the hanging mass m in "
       "kilograms, from 0 to 0.4. Three points: 0.88 at 0.10 kg, 1.65 at 0.20 kg and 2.25 at 0.30 kg. A faint "
       "dashed straight line runs from the origin through the first point and passes above the other two points. "
       "No other line is drawn.")


@figure("s15-11-exr-wheel-data", size=(3.4, 1.85), alt=ALT)
def wheel_data(c):
    f = ph.Frame(c, (0, 0.42), (0, 3.3), box=(0, 0, 2.7, 1.4))
    f.axes("m", "a", "kg", "m/s^2", xticks=[0, 0.1, 0.2, 0.3, 0.4], yticks=[0, 1, 2, 3], over=(0.15, 0.12))
    k = WD_A[0] / WD_M[0]
    c.path([tuple(f(0, 0)), tuple(f(3.3 / k, 3.3))], color="muted", width=style.CONSTR, dash="dashed")
    for m, a in zip(WD_M, WD_A):
        f.point(m, a, r=2.0)
