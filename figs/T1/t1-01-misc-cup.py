"""T1, Chapter 1, fig:tem-misc-cup. A hot cup in a warm bath: heat goes by temperature, not by energy.

A cup of 0.25 L of water at 90 °C stands in a bath of 150 L at 40 °C. The energies above 20 °C, with the specific heat
4186 J/(kg K) and 1 kg per litre: the cup 0.25 x 4186 x 70 = 73 kJ, the bath 150 x 4186 x 20 = 12.6 MJ, 170 times as
much. Arrows from the cup into the bath show the flow of heat. Asserted: the two energies and their ratio.
"""

from phb.figlib import WIDE, figure, style, tint

C = 4186.0
E_CUP = 0.25 * C * 70
E_BATH = 150 * C * 20
assert round(E_CUP / 1e3) == 73 and round(E_BATH / 1e6, 1) == 12.6 and round(E_BATH / E_CUP, -1) == 170

ALT = ("A sketch. A small cup of water at 90 degrees Celsius, holding 73 kilojoules above 20 degrees, stands in a "
       "large bath of water at 40 degrees, holding 12.6 megajoules above 20 degrees. Arrows point from the cup "
       "outward into the bath: heat flows from the cup to the bath.")


@figure("t1-01-misc-cup", size=(WIDE * 0.85, 2.0), alt=ALT)
def misc_cup(c):
    # the bath
    c.polygon([(0, 0), (3.6, 0), (3.6, 1.6), (0, 1.6)], fill=tint("series2", 0.85), color=tint("series2", 0.85),
              width=style.CTRL)
    c.path([(0, 1.9), (0, 0), (3.6, 0), (3.6, 1.9)], color="ink", width=style.CURVE)
    # the cup
    c.polygon([(1.45, 0.25), (2.15, 0.25), (2.15, 1.85), (1.45, 1.85)], fill="white", color="ink",
              width=style.VECTOR)
    c.polygon([(1.5, 0.3), (2.1, 0.3), (2.1, 1.65), (1.5, 1.65)], fill=tint("series2", 0.45),
              color=tint("series2", 0.45), width=style.CTRL)
    c.label((1.8, 1.25), r"90\,^\circ\mathrm{C}", pos="center")
    c.label((1.8, 0.7), r"73\ \mathrm{kJ}", pos="center")
    c.label((0.7, 0.95), r"40\,^\circ\mathrm{C}", pos="center")
    c.label((0.7, 0.55), r"12.6\ \mathrm{MJ}", pos="center")
    c.text((0.7, 1.35), "bath", pos="center", size="footnotesize")
    c.text((1.8, 1.85), "cup", pos="above", gap=3, size="footnotesize")
    # the flow of heat
    for y in (0.55, 1.2):
        c.arrow((1.4, y), (1.1, y), color="ink", width=style.VECTOR)
        c.arrow((2.2, y), (2.5, y), color="ink", width=style.VECTOR)
