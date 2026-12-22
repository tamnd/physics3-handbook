"""F3, Chapter 9, fig:crv-mantle-gravity. The field of gravity and the density of PREM (ex:crv-mantle-gravity).

From data/F3/prem: (a) g = G M(r)/r^2 against r from the centre to the surface, 6371 km, with the edge of the core
at 3480 km dotted and the lower mantle from 4500 to 6000 km shaded, where g stays between 9.94 and 10.02 m/s^2
(asserted), and the dashed level g0 = 9.94 m/s^2. g is largest, 10.69 m/s^2, at the edge of the core (asserted), and
from there to the surface it changes by less than a tenth (asserted). (b) The density of PREM from the mantle side
of 3480 km, 5566.5 kg/m^3 (asserted), to the surface (ink), and the density g0/(2 pi G r) of a field that does not
change with depth (accent), with the point of the example at 5000 km: 4741 kg/m^3 against PREM 4790 (asserted).
"""

import math

import numpy as np
from _f3_09 import G, prem

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

R, RHO, GR = prem()
G0, RC, RS = 9.94, 3480.0, 6371.0
band = (R >= 4500) & (R <= 6000)
assert round(GR[band].min(), 2) == 9.94 and round(GR[band].max(), 2) == 10.02
assert R[np.argmax(GR)] == RC and round(GR.max(), 2) == 10.69
assert (GR.max() - GR[R >= RC].min()) / GR.max() < 0.1
model = lambda r: G0 / (2 * math.pi * G * r * 1e3)
k0 = int(np.argmax(R >= RC)) + 1
assert R[k0] == RC and round(RHO[k0], 1) == 5566.5
assert round(model(5000.0)) == 4741 and round(RHO[R == 5000.0][0]) == 4790

ALT = ("(a) A graph of the field of gravity inside the Earth against the distance from the centre, up to the surface"
       " at 6371 km. The field grows from zero at the centre, almost in a straight line through the inner core and "
       "then more slowly, to its largest value, near 10.7 metres per second squared, at the edge of the core at 3480"
       " km. From there it falls a little and stays near 10 out to the surface. A shaded band from 4500 to 6000 km "
       "and a dashed level at 9.94 show how flat it is there. (b) The density of the rock from the edge of the core "
       "to the surface: it falls from about 5600 to about 4400 kilograms per cubic metre through the lower mantle, "
       "then steps down to near 3400 in the upper mantle and lower still in the crust and the ocean. A smooth "
       "falling curve, the density for a field that does not change with depth, runs close to it through the lower "
       "mantle; a dot marks 5000 km.")


@figure("f3-09-mantle-gravity", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def mantle_gravity(a, b):
    f = ph.Frame(a, (0, 6500), (0, 12), box=(0, 0, 2.5, 1.7))
    a.polygon([f(4500, 0), f(6000, 0), f(6000, 12), f(4500, 12)], color=None, fill=tint("accent", 0.85))
    f.axes("r", "g", "km", "m/s^2", xticks=[0, 2000, 4000, 6000], yticks=[0, 4, 8, 12], grid=False)
    a.segment(f(RC, 0), f(RC, 12), color="muted", width=style.CONSTR, dash="dotted")
    a.segment(f(4500, G0), f(6000, G0), color="accent", width=style.CTRL, dash="dashed")
    f.curve((R, GR), color="ink", width=style.CURVE)
    a.text(f(1700, 1.5), "core", pos="center")
    a.text(f(5250, 1.5), "mantle", pos="center")
    a.caption = "the field of gravity"

    k = int(np.argmax(R >= RC)) + 1                 # the row of the mantle at the edge of the core
    f = ph.Frame(b, (3400, 6500), (0, 7000), box=(0, 0, 2.5, 1.7))
    f.axes("r", "\\rho", "km", "kg/m^3", xticks=[3500, 4500, 5500, 6500], yticks=[0, 2000, 4000, 6000], grid=False)
    f.curve((R[k:], RHO[k:]), color="ink", width=style.CURVE)
    xs = np.linspace(RC, RS, 120)
    f.curve((xs, [model(x) for x in xs]), color="accent", width=style.CURVE)
    f.point(5000.0, model(5000.0), r=1.8, color="accent")
    b.label(f(4250, 6500), "g_0/(2\\pi G r)", pos="right", color="accent", gap=0)
    b.text(f(4100, 4000), "PREM", pos="center")
    b.caption = "the density outside the core"
