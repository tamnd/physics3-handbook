"""S14, Chapter 9, fig:wgt-mis-mass (mis:wgt-scale-mass). The reading of a bathroom scale marked in kilograms under
one person of 60 kg (MASS_READ of _s14_09b): on the Earth 60.0, on the Moon (g = 1.62 m/s^2) 9.9, in a lift that
speeds up upward at 1.2 m/s^2 67.3, in a falling lift 0. The dashed line marks the mass, 60 kg, the same in all four.
"""

from _s14_09b import MASS_READ, M

from phb.figlib import figure, style
from phb.figlib import physics as ph

BARS = [(name, k) for name, k in MASS_READ] + [("fall", 0.0)]
NAMES = {"Earth": ("on the", "Earth"), "Moon": ("on the", "Moon"), "lift": ("lift that", "speeds up"),
         "fall": ("falling", "lift")}
assert [f"{k:.1f}" for _, k in BARS] == ["60.0", "9.9", "67.3", "0.0"]

ALT = ("A bar chart of the reading of a bathroom scale in kilograms, from 0 to 80, under one person. Four places: on "
       "the Earth, 60.0; on the Moon, 9.9; in a lift that speeds up, 67.3; in a falling lift, 0, with no bar. A dashed "
       "line across the chart at 60 is marked mass 60 kg.")


@figure("s14-09-mis-mass", size=(4.4, 2.3), aspect="auto", alt=ALT)
def mis_mass(c):
    f = ph.Frame(c, (0.0, 4.0), (0.0, 80.0), box=(0.0, 0.0, 3.4, 1.6))
    f.axes("", "", "", "", xticks=[], yticks=[0, 20, 40, 60, 80], grid=True, over=0.12)
    c.text(tuple(f(0.0, 80.0) + (0.0, 0.12)), "reading (kg)", pos="above right", gap=2)
    c.path([tuple(f(0.0, M)), tuple(f(4.0, M))], color="ink", width=style.CTRL, dash="dashed")
    c.text(tuple(f(4.0, M)), f"mass {M:.0f} kg", pos="right", gap=3)
    for i, (name, k) in enumerate(BARS):
        x0, x1 = i + 0.25, i + 0.75
        if k > 0:
            c.path([tuple(f(x0, 0.0)), tuple(f(x1, 0.0)), tuple(f(x1, k)), tuple(f(x0, k))], color="series3",
                   width=style.CTRL, closed=True, fill="series3!35")
        c.label(tuple(f(i + 0.5, k)), f"{k:.1f}" if k else "0", pos="above", gap=3)
        c.text(tuple(f(i + 0.5, 0.0)), NAMES[name][0], pos="below", gap=4)
        c.text(tuple(f(i + 0.5, 0.0) - (0.0, 0.17)), NAMES[name][1], pos="below", gap=4)
