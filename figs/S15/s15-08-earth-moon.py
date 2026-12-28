"""S15, Chapter 8, fig:cmo-earth-moon (ex:cmo-earth-moon). The Earth and the Moon, not to scale: the radii keep
their ratio (1737.4 km to 6371.0 km [@williams2024]), but the distance is far too short. The origin O is at the
centre of the Earth, the positive direction toward the Moon. The centre of mass is drawn at its true place inside
the Earth, 0.73 of the radius from O (_s15_08a.EM_X / R_E_MEAN).
"""

from _s15_06a import positive
from _s15_08a import EM_X, R_E_MEAN

from phb.figlib import figure
from phb.figlib import physics as ph
from phb.figlib import style

RE = 1.0                       # the radius of the Earth in the drawing
RM = RE * 1737.4 / 6371.0      # the radius of the Moon, to the same scale
XM = 5.4                       # the centre of the Moon (not to scale)
XC = RE * EM_X / R_E_MEAN      # the centre of mass, at its true place in the Earth

ALT = ("A large circle marked Earth on the left and a small circle marked Moon on the right, with a thin dashed "
       "line through their centres. The centre of the Earth is marked O. The sign of a centre of mass, a circle in "
       "four quarters, sits on the line inside the Earth, about three quarters of the way from O to the edge. "
       "Above, the distance from O to the centre of the Moon is marked d. Below, the distance from O to the sign "
       "is marked x cm. A thin arrow, marked positive, points to the right.")


@figure("s15-08-earth-moon", size=(4.7, 1.9), alt=ALT)
def earth_moon(c):
    c.circle((0.0, 0.0), RE, color="ink", width=style.CURVE, fill="light")
    c.circle((XM, 0.0), RM, color="ink", width=style.CURVE, fill="light")
    c.segment((0.0, 0.0), (XM, 0.0), dash="dashed", color="muted", width=style.CONSTR)
    c.point((0.0, 0.0), r=1.6)
    c.label((0.0, 0.0), "O", pos="above left", math=False, gap=3)
    ph.cm_mark(c, (XC, 0.0), r=0.07)
    c.text((-0.45, -0.45), "Earth", pos="center")
    c.text((XM, -RM), "Moon", pos="below", gap=4)
    ph.dimension(c, (0.0, 0.0), (XM, 0.0), "d", offset=1.2)
    ph.dimension(c, (0.0, 0.0), (XC, 0.0), r"x_\text{cm}", offset=-1.25)
    positive(c, (2.7, -0.55), 0.6)
