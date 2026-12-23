"""S14, Chapter 10, fig:frc-exr-parked-car (exr:frc-parked-car, made up). A straight street that rises to the right,
1.0 m for each 5.0 m along the level (PK_H, PK_D of _s14_10c), drawn to scale in metres, with a car of 1200 kg parked
on it, facing up the street. Under the street a triangle of grey lines shows the rise: a level side of 5.0 m and an
upright side of 1.0 m, with the street as the third side. No forces: the problem asks for them.
"""

from _s14_10a import slope
from _s14_10c import PK_D, PK_H, PK_M, car_on

from phb.figlib import figure, style

assert (PK_M, PK_H, PK_D) == (1200.0, 1.0, 5.0)

K = PK_H / PK_D                # the rise for each metre along the level
X0, X1, Y0 = -0.6, 12.6, -0.7  # the ends of the street and the bottom of the ground
A = 6.4                        # the level distance of the lower corner of the triangle


def y(x):
    return K * x


ALT = ("A side view of a straight street that rises to the right, with the ground under it shaded. A car stands on "
       "the street, facing up it, marked car, 1200 kg. To the right of the car, a triangle of grey lines lies in the "
       "ground under the street: a level side marked 5.0 m, and an upright side marked 1.0 m that ends on the street. "
       "The street itself is the long side of the triangle.")


@figure("s14-10-exr-parked-car", size=(5.0, 1.55), alt=ALT)
def parked_car(c):
    c.path([(X0, y(X0)), (X1, y(X1)), (X1, Y0), (X0, Y0)], color=None, closed=True, fill="muted!15")
    c.path([(X0, y(X0)), (X1, y(X1))], color="ink", width=style.VECTOR)
    s = slope((0.0, 0.0), 13.0, 13.0 * K / (1 + K * K) ** 0.5)
    roof = car_on(c, s, 2.9)
    c.text(roof, "car, 1200 kg", pos="above", gap=5)
    # the triangle: level from (A, y(A)) to (A + 5, y(A)), then up to the street
    b = A + PK_D
    c.helper((A, y(A)), (b, y(A)))
    c.helper((b, y(A)), (b, y(b)))
    c.right_angle((b, y(A)), (A, y(A)), (b, y(b)), s=5)
    c.text(((A + b) / 2, y(A)), "5.0 m", pos="below", gap=3)
    c.text((b, (y(A) + y(b)) / 2), "1.0 m", pos="right", gap=4)
