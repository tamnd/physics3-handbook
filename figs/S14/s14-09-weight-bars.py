"""S14, Chapter 9, fig:wgt-weight-bars (ex:wgt-student). Bars of the weight of one student of 50 kg: on the Earth
490.5 N (g = 9.81 N/kg), on Mars 185 N (3.7 N/kg, williams2026), on the Moon 81.0 N (1.62 N/kg, williams2024). The
numbers are W_EARTH, W_MARS and W_MOON of _s14_09a.py.
"""

from _s14_09a import G, G_MARS, G_MOON, STUDENT_M, W_EARTH, W_MARS, W_MOON

from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("A bar chart of the weight in newtons, from 0 to 500, for one student of mass 50 kg. Three bars: the Earth, "
       "490.5 N; Mars, 185 N; the Moon, 81.0 N. Under the names the field strengths 9.81, 3.7 and 1.62 N/kg.")

BARS = (("Earth", W_EARTH, "490.5 N", G), ("Mars", W_MARS, "185 N", G_MARS), ("Moon", W_MOON, "81.0 N", G_MOON))


@figure("s14-09-weight-bars", size=(4.2, 2.1), aspect="auto", alt=ALT)
def bars(c):
    f = ph.Frame(c, (0.0, 3.0), (0.0, 500.0), box=(0.0, 0.0, 3.0, 1.6))
    f.axes("", "F_g", "", "N", xticks=[], yticks=[0, 100, 200, 300, 400, 500], grid=True, over=0.12)
    for i, (name, w, lab, g) in enumerate(BARS):
        x0, x1 = i + 0.25, i + 0.75
        c.path([tuple(f(x0, 0.0)), tuple(f(x1, 0.0)), tuple(f(x1, w)), tuple(f(x0, w))], color="series1",
               width=style.CTRL, closed=True, fill="series1!35")
        c.text(tuple(f(i + 0.5, w)), lab, pos="above", gap=3)
        c.text(tuple(f(i + 0.5, 0.0)), name, pos="below", gap=4)
        c.label(tuple(f(i + 0.5, 0.0) - (0.0, 0.2)), f"{g:g}\\,\\mathrm{{N/kg}}", pos="below", gap=4)
    c.text(tuple(f(3.0, 500.0)), f"mass {STUDENT_M:.0f} kg", pos="left", gap=2)
