"""T1, Chapter 11, fig:mxr-held. What a slope holds fixed: one mole of nitrogen through the state A.

One mole of nitrogen, an ideal gas with C_V = 5R/2, starts at the state A of _t1_11, 300 K and 24.94 L, where the
pressure is 100.0 kPa. (a) The isotherm p = RT_A/V and the adiabat p = p_A (V_A/V)^1.4 through A, from 10 L to 50 L.
(b) The energy U = C_V T along each: on the isotherm it stays at 6.24 kJ, and on the adiabat it falls, with the
slope -p_A = -100 J/L at A, drawn as a short tangent. Asserted: p_A, U_A and the slope.
"""

from _t1_11 import CV, R, TA, VA, gas_U

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

GAMMA = (CV + R) / CV
PA = R * TA / VA                     # kPa, with V in litres
UA = CV * TA                         # J
assert round(PA, 1) == 100.0 and round(UA / 1e3, 2) == 6.24 and round(GAMMA, 1) == 1.4
SLOPE = (gas_U(0, VA + 1e-4) - gas_U(0, VA - 1e-4)) / 2e-4    # J/L along the adiabat
assert round(SLOPE) == -100


def iso(v):
    return R * TA / v


def adi(v):
    return PA * (VA / v) ** GAMMA


ALT = ("Two graphs for one mole of nitrogen against the volume in litres, from 10 to 50, through the point A at "
       "about 25 litres. (a) The pressure in kilopascals. Two falling curves cross at A, at 100 kilopascals. The "
       "curve at a fixed temperature falls gently, from about 250 at 10 litres to 50 at 50 litres. The curve at "
       "a fixed entropy falls more steeply, from about 360 to 38. (b) The energy in kilojoules. At a fixed "
       "temperature it is a flat line at 6.24. At a fixed entropy it falls from about 9.0 at 10 litres to 4.7 at "
       "50 litres, and a short line at A shows its slope, minus 100 joules per litre.")


@figure("t1-11-held", size=(FULL, 2.3), panels=2, alt=ALT)
def held(a, b):
    f = ph.Frame(a, (10, 50), (0, 400), box=(0, 0, 2.0, 1.6))
    f.axes("V", "p", r"\mathrm{L}", r"\mathrm{kPa}", xticks=[10, 20, 30, 40, 50], yticks=[0, 100, 200, 300, 400],
           grid=True, over=0.12)
    f.curve(iso, 10, 50, color="series1")
    f.curve(adi, 10, 50, color="series5")
    f.point(VA, PA, "A", pos="above right", r=1.7)
    a.text(f(36, iso(36)), "fixed temperature", pos="above right", gap=3, color="series1")
    a.text(f(12.5, adi(12.5)), "fixed entropy", pos="right", gap=5, color="series5")
    a.caption = "pressure"
    g = ph.Frame(b, (10, 50), (4, 10), box=(0, 0, 2.0, 1.6))
    g.axes("V", "U", r"\mathrm{L}", r"\mathrm{kJ}", xticks=[10, 20, 30, 40, 50], yticks=[4, 6, 8, 10], grid=True,
           over=0.12)
    g.curve(lambda v: UA / 1e3, 10, 50, color="series1")
    g.curve(lambda v: gas_U(0, v) / 1e3, 10, 50, color="series5")
    b.text(g(50, UA / 1e3), "fixed temperature", pos="above left", gap=3, color="series1")
    b.text(g(12, gas_U(0, 12) / 1e3), "fixed entropy", pos="above right", gap=2, color="series5")
    g.curve(lambda v: (UA + SLOPE * (v - VA)) / 1e3, VA - 8, VA + 8, color="ink", width=style.VECTOR, dash="dashed")
    g.point(VA, UA / 1e3, "A", pos="below left", r=1.7)
    b.label(g(VA + 8, (UA + 8 * SLOPE) / 1e3), r"-p = -100\,\mathrm{J/L}", pos="below", gap=3)
    b.caption = "energy"
