"""S14, Chapter 13, fig:nla-slope-band (05-nla-slope-pulley). The acceleration up the slope of the block of ex:nla-slope
(2.0 kg on a slope of rise 3, base 4 and length 5, mu_s = 0.30, mu_k = 0.20; SP_* of _s14_13b.py) against the hanging
mass m2, from 0 to 3.0 kg. Below 0.72 kg the block slides down (a from -4.316 m/s^2 at m2 = 0 to -0.577 m/s^2); from
0.72 kg to 1.68 kg both rest (a shaded band); above 1.68 kg the block goes up (a from 0.4265 m/s^2). Dashed: the same
with no friction, (m2 - 1.2 kg) g / (m1 + m2), which is zero at 1.2 kg.
"""

from _s14_13b import G, SP_H, SP_HIGH, SP_L, SP_LOW, SP_M1, SP_MUK, SP_MUS, slope_a

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (SP_M1, SP_MUS, SP_MUK) == (2.0, 0.30, 0.20)

ALT = ("A graph of the acceleration a up the slope, in metres per second squared from minus 5 to 4, against the "
       "hanging mass m 2 in kilograms from 0 to 3. A solid curve starts near minus 4.3 at zero mass and rises to a "
       "dot just below zero at 0.72 kilograms, marked slides down. A shaded band from 0.72 to 1.68 kilograms has the "
       "solid line on zero, marked at rest. At 1.68 kilograms the curve jumps to a dot just above zero, and rises to "
       "near 2.9 at 3 kilograms, marked pulled up. A dashed curve, marked no friction, starts below the solid curve "
       "on the left, rises through zero at 1.2 kilograms, and lies above the solid curve on the right.")

X1 = 3.0                 # kg
M5 = (SP_M1 * SP_H / SP_L * G - 5 * SP_M1) / (G + 5)     # kg: where the dashed curve enters the frame at -5


@figure("s14-13-slope-band", size=(4.8, 2.4), aspect="auto", alt=ALT)
def slope_band(c):
    f = ph.Frame(c, (0, X1), (-5, 4), box=(0.0, 0.0, 3.9, 1.9))
    c.region([f(SP_LOW, -5), f(SP_HIGH, -5), f(SP_HIGH, 4), f(SP_LOW, 4)], color="muted", k=0.88)
    f.axes("m_2", "a", "kg", "m/s^2", xticks=(0, 0.5, 1, 1.5, 2, 2.5, 3), yticks=(-4, -2, 0, 2, 4), over=(0.05, 0.08))
    f.curve(lambda m: (m - SP_M1 * SP_H / SP_L) * G / (SP_M1 + m), M5, X1, color="muted", dash="dashed")
    a = lambda m: slope_a(SP_M1, m, SP_MUS, SP_MUK)
    f.curve(a, 0.0, SP_LOW - 1e-9, color="ink", width=style.CURVE)
    c.path([f(SP_LOW, 0), f(SP_HIGH, 0)], color="ink", width=style.CURVE)
    f.curve(a, SP_HIGH + 1e-9, X1, color="ink", width=style.CURVE)
    for m in (SP_LOW, SP_HIGH):
        y = a(m - 1e-9) if m == SP_LOW else a(m + 1e-9)
        c.path([f(m, y), f(m, 0)], color="ink", width=style.CTRL, dash="dashed")
        f.point(m, y, r=2.0, color="ink")
    c.text(f(0.36, -0.6), "slides down", pos="center")
    c.text(f(1.2, 1.6), "at rest", pos="center")
    c.text(f(2.5, 0.9), "pulled up", pos="center")
    c.text(f(1.95, 2.6), "no friction", pos="center", color="muted")
