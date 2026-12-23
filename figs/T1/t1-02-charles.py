"""T1, Chapter 2, fig:gas-charles. The volume at a fixed pressure and the pressure at a fixed volume.

(a) V = V0 (theta + 273.15) / 273.15 for V0 = 1, 2 and 3 L at 0 °C: solid from 0 to 100 °C, where Gay-Lussac
measured, and dashed down to zero volume at -273.15 °C. (b) p = p0 T / 273.15 for p0 = 50, 100 and 150 kPa at
273.15 K: solid from 273.15 to 373.15 K and dashed down to the origin.
"""

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

T0 = 273.15
V0S = [1.0, 2.0, 3.0]
P0S = [50.0, 100.0, 150.0]

ALT = ("Two graphs with three straight lines each. (a) The volume of a gas in litres against the temperature in "
       "degrees Celsius, from minus 400 to 100, for three amounts at a fixed pressure. The lines are solid from 0 to "
       "100 degrees and dashed below; all three meet zero volume at minus 273.15 degrees. (b) The pressure in "
       "kilopascals against the temperature in kelvins, from 0 to 400, for three fillings at a fixed volume: "
       "straight lines through the origin, solid from 273 to 373 kelvins and dashed below.")


def shade(i):
    return tint("accent", 0.5 - 0.25 * i)


@figure("t1-02-charles", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def charles(a, b):
    f = ph.Frame(a, (-400, 100), (0, 4.5), box=(0, 0, 2.2, 1.9))
    f.axes(r"\theta", "V", r"^\circ C", "L", xticks=[-400, -300, -200, -100, 0, 100], yticks=[0, 1, 2, 3, 4],
           over=0.15, yat=-400)
    for i, v0 in enumerate(V0S):
        line = lambda t, v0=v0: v0 * (t + T0) / T0
        f.curve(line, -T0, 0, color=shade(i), width=style.VECTOR, dash="dashed")
        f.curve(line, 0, 100, color=shade(i), width=style.CURVE)
    f.point(-T0, 0, color="ink", r=2.2)
    # below the numbers of the axis, between -300 and -200, with a short leader to the dot
    a.path([f(-T0 + 4, -0.12), f(-252, -0.52)], color="ink", width=style.CTRL)
    a.label(f(-252, -0.52), r"-273.15", pos="below", gap=1.5)
    a.caption = "fixed pressure"

    g = ph.Frame(b, (0, 400), (0, 225), box=(0, 0, 2.2, 1.9))
    g.axes("T", "p", "K", "kPa", xticks=[0, 100, 200, 300, 400], yticks=[0, 50, 100, 150, 200], over=0.15)
    for i, p0 in enumerate(P0S):
        line = lambda t, p0=p0: p0 * t / T0
        g.curve(line, 0, T0, color=shade(i), width=style.VECTOR, dash="dashed")
        g.curve(line, T0, T0 + 100, color=shade(i), width=style.CURVE)
    b.caption = "fixed volume"
