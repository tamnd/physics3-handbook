"""M1, Chapter 11, fig:field-inside-earth. The field g against the distance r from the centre of the Earth. Dashed: a
uniform ball with the mass and the radius of the Earth, g = g_s r/R inside and g_s R^2/r^2 outside. Solid: the
Preliminary Reference Earth Model (PREM, Dziewonski and Anderson 1981), g = G m(r)/r^2 with m(r) the mass inside r.
In PREM the field grows to 10.7 m/s^2 at the boundary of the core and the mantle, 3480 km from the centre, because the
dense core holds a third of the mass."""

from _m1_11 import PREM_A, R_CMB, R_ICB, Frame, prem_profile

from phb.figlib import WIDE, figure, style

RS, MS, GS = prem_profile()
M = MS[-1]
GSURF = GS[-1]
GMAX = max(GS)
RMAX = RS[GS.index(GMAX)]
CORE = MS[[i for i, r in enumerate(RS) if r <= R_CMB][-1]] / M
assert abs(M - 5.973e24) < 0.002e24 and abs(GMAX - 10.69) < 0.01 and abs(RMAX - R_CMB) < 2e3
assert abs(GSURF - 9.82) < 0.005 and abs(CORE - 0.325) < 0.005, CORE

ALT = ("A graph of the field of gravity against the distance from the centre of the Earth, from 0 to 12 000 "
       "kilometres. For a uniform Earth the field grows in a straight line from zero at the centre to 9.82 metres per "
       "second squared at the surface, then falls as the inverse square. For the measured Earth model PREM the field "
       "grows faster, to a peak of 10.7 at the boundary of the core, 3480 kilometres from the centre, stays near 10 "
       "through the mantle, and joins the other curve at the surface.")


@figure("m1-11-field-inside-earth", size=(WIDE, 2.5), alt=ALT)
def inside(c):
    F = Frame(c, (0, 12000), (0, 12), (0, 0, 3.6, 2.2))
    F.axes(xlabel=r"r / \mathrm{km}", ylabel=r"g / (\mathrm{m/s^2})", xticks=[0, 3000, 6000, 9000, 12000],
           yticks=[0, 2, 4, 6, 8, 10, 12], over=0.25)
    R = PREM_A / 1e3
    c.path(F.fn(lambda r: GSURF * r / R, 0, R), color="muted", width=style.VECTOR, dash="dashed")
    c.path(F.fn(lambda r: GSURF * (R / r) ** 2, R, 12000), color="ink", width=style.VECTOR)
    c.curve([F(r / 1e3, g) for r, g in zip(RS[::10], GS[::10])] + [F(R, GSURF)], color="accent")
    for r in (R_ICB, R_CMB):
        c.helper(F(r / 1e3, 0), F(r / 1e3, 11.4))
    c.text(F(R_ICB / 1e3, 11.4), "inner core", pos="above", size="small", color="mutedtext")
    c.text(F(R_CMB / 1e3 + 150, 11.4), "mantle", pos="above right", size="small", color="mutedtext")
    c.helper(F(R, 0), F(R, 11.4))
    c.text(F(R, 11.4), "surface", pos="above", size="small", color="mutedtext")
    c.text(F(2300, 9.0), "PREM", pos="left", size="small", color="accent")
    c.text(F(3600, 4.6), "uniform", pos="right", size="small", color="mutedtext")
    c.point(F(RMAX / 1e3, GMAX), color="accent", r=2.2)
    c.label(F(RMAX / 1e3, GMAX), r"10.7", pos="left", color="accent", size="footnotesize", gap=6)
