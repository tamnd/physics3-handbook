"""A1, Chapter 13, fig:exo-teq. The equilibrium temperature against the distance from the Sun (eq:exo-teq), for the
albedos 0 and 0.30, with the eight planets at their own Bond albedos, on a logarithmic axis of distance.

T_eq = T_sun (1 - A)^(1/4) sqrt(R_sun / (2 a)) (t_eq of _a1_13.py), with T_sun = 5772 K and R_sun = 6.957e8 m.
The radii of the orbits from data/A1/planet-orbits and the albedos from the NASA Planetary Fact Sheet, except the
Venus (0.76) and the Earth (0.30) of the text (SOLAR of _a1_13.py). The band runs from 273 to 373 K, where water
is liquid at the pressure of the Earth's air.

Numbers checked below: the Earth 255 K, Venus 229 K and Mars 210 K (the text); Mercury the hottest, near 440 K,
and Neptune the coldest, near 47 K.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

import _a1_13 as s

PL = s.solar()
T = {p["name"]: float(s.t_eq(p["a"], p["albedo"])) for p in PL}
assert [round(T[n]) for n in ("Earth", "Venus", "Mars")] == [255, 229, 210], T
assert 430 < T["Mercury"] < 450 and 44 < T["Neptune"] < 50, T
X0, X1 = math.log10(0.3), math.log10(40.0)

ALT = ("A graph of the equilibrium temperature, from 0 to 550 kelvin, against the distance from the Sun from 0.3 to "
       "40 astronomical units on a logarithmic axis. Two falling curves, a solid one for the albedo 0 and a dashed "
       "one, a little lower, for the albedo 0.30. A shaded band from 273 to 373 kelvin marks liquid water; it "
       "crosses the curves between about 0.6 and 1.0 astronomical units. Dots mark the eight planets: Mercury near "
       "440 kelvin, Venus at 229, below the curves because it reflects much of the light, the Earth at 255, Mars "
       "at 210, and the giant planets from 110 kelvin for Jupiter down to 47 for Neptune.")


@figure("a1-13-teq", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def teq(c):
    f = ph.Frame(c, (X0, X1), (0.0, 550.0), box=(0, 0, 7.6, 3.6))
    ticks = [0.3, 1, 3, 10, 30]
    f.axes("a", r"T_\mathrm{eq}", "au", "K", xticks=[math.log10(x) for x in ticks], xticklabels=[str(x) for x in ticks],
           yticks=[0, 100, 200, 300, 400, 500], grid=True)
    c.region([f(X0, 273), f(X1, 273), f(X1, 373), f(X0, 373)], color="accent", k=0.85)
    c.text(f(1.05, 323), "liquid water", pos="center", size="footnotesize")
    f.curve(lambda x: float(s.t_eq(10 ** x, 0.0)), color="ink", width=style.CURVE)
    f.curve(lambda x: float(s.t_eq(10 ** x, 0.30)), color="ink", width=style.VECTOR, dash="dashed")
    s.legend(c, f(0.55, 520), [("A = 0", "ink", "solid", style.CURVE), ("A = 0.30", "ink", "dashed", style.VECTOR)],
             step=0.38, length=0.6)
    for p in PL:
        x, y = math.log10(p["a"]), T[p["name"]]
        f.point(x, y, color="accent", r=2.0)
        pos = {"Mercury": "above right", "Venus": "left", "Earth": "below"}.get(p["name"], "below left")
        c.text(f(x, y), p["letter"], pos=pos, size="footnotesize")
