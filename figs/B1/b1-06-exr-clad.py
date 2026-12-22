"""B1, Chapter 6, fig:cok-exr-clad, problem exr:cok-clad-pan. The bottom of a pan with two layers: aluminium, d_1 =
4.0 mm and k_1 = 237 W/(m K), below; stainless steel, d_2 = 3.0 mm and k_2 = 14.9 W/(m K), above. The flux
q crosses both. On the right the temperature against the height z, drawn to scale for q = 6.37e4 W/m^2: it falls by
1.08 K in the aluminium and by 12.8 K in the steel. The asserts check these two drops."""

from phb.figlib import figure
from phb.figlib import physics as ph

D1, L1, D2, L2, Q = 4.0, 237.0, 3.0, 14.9, 6.37e4
DT1, DT2 = Q * D1 / 1000 / L1, Q * D2 / 1000 / L2
assert (round(DT1, 2), round(DT2, 1)) == (1.08, 12.8)

ALT = ("On the left, the bottom of a pan in section with two layers: a lower layer of thickness d_1 named "
       "aluminium, k_1, and an upper layer of thickness d_2 named steel, k_2. An arrow q points up through "
       "both. On the right, a graph of the height z against the temperature T: a line rises almost straight up "
       "through the aluminium, falling by only about 1 kelvin, and then slants across the steel, falling by about "
       "13 kelvin.")


@figure("b1-06-exr-clad", size=(4.0, 2.2), aspect="auto", alt=ALT)
def exr_clad(c):
    c.region([(0, 0), (3.0, 0), (3.0, D1), (0, D1)], color="accent", k=0.75, edge="ink", width=0.8)
    c.region([(0, D1), (3.0, D1), (3.0, D1 + D2), (0, D1 + D2)], color="accent", k=0.4, edge="ink", width=0.8)
    c.label((1.3, D1 / 2), r"\text{aluminium, } k_1", pos="center")
    c.label((1.3, D1 + D2 / 2), r"\text{steel, } k_2", pos="center")
    c.arrow((2.7, 0.3), (2.7, D1 + D2 - 0.3), color="ink", width=1.0, label="q", pos="right")
    ph.dimension(c, (-0.15, 0), (-0.15, D1), "d_1", offset=0.25)
    ph.dimension(c, (-0.15, D1), (-0.15, D1 + D2), "d_2", offset=0.25)
    f = ph.Frame(c, (0, 15), (0, D1 + D2), box=(4.3, 0, 7.0, D1 + D2))
    f.axes("T", "z", "", "", xticks=[0, DT1 + DT2], yticks=[0, D1, D1 + D2], grid=False,
           xticklabels=["T_2", "T_1"], yticklabels=["0", "d_1", r"d_1 + d_2"], over=(0.3, 0.6))
    c.path([f(DT1 + DT2, 0), f(DT2, D1), f(0, D1 + D2)], color="accent", width=1.2)
    c.segment(f(0, D1), f(15, D1), color="muted", width=0.4, dash="dashed")
    c.view(-1.0, 8.0, -1.2, D1 + D2 + 1.0)
