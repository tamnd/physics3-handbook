"""M1, Chapter 13, fig:newton-domain-map. The domain of Newtonian mechanics on a map of speed v against size L, both
on log scales. No body reaches c; relativity is needed for v above about 0.1 c (gamma - 1 = 0.005 at 0.1 c, from
ex:momentum-correction). The quantum boundary for a body of the density of water: the wavelength h/(mv) with
m = rho L^3 equals L, so v = h/(rho L^4). The dashed line is the same boundary for an electron, v = h/(m_e L): an
electron left of it needs quantum mechanics. The points: a car (4 m, 30 m/s), a GPS satellite (5 m, 3874 m/s), Mercury
(4.88e6 m across, 4.79e4 m/s), the electrons of a television tube (a beam of about 0.3 m, 0.302 c) and an electron in
hydrogen (1.06e-10 m across, 2.19e6 m/s)."""

import math

from phb.figlib import figure, style, tint

from _m1_13 import C_LIGHT, GPS_V, Frame

ALT = ("A map with the size of a body on the horizontal axis, from a millionth of a millionth of a metre to a hundred "
       "million metres, and its speed on the vertical axis, from a micrometre a second to the speed of light, both on "
       "logarithmic scales. A band at the top, just below the speed of light, is marked relativity. A steep line "
       "on the left, the quantum boundary, cuts off a region marked quantum for small and slow bodies. A dashed "
       "line, less steep, is the same boundary for an electron. The large region at the lower right is marked "
       "Newtonian mechanics. In it lie a car, a GPS satellite and Mercury. The electrons of a television tube lie in "
       "the band of relativity, and an electron in hydrogen lies to the left of the dashed line for an electron, "
       "where quantum mechanics is needed.")

H, RHO, M_E = 6.62607015e-34, 1000.0, 9.1093837e-31
X0, X1, Y0, Y1 = -12, 8, -6, math.log10(C_LIGHT)
REL = math.log10(0.1 * C_LIGHT)


def quantum_v(logl):
    """log10 of the speed at which a body of water of size 10^logl has the wavelength h/(mv) equal to its size."""
    return math.log10(H / RHO) - 4 * logl


assert abs(quantum_v(-9) - math.log10(0.663)) < 0.01
POINTS = [("car", 4.0, 30.0, "below"), ("GPS satellite", 5.0, GPS_V, "above"), ("Mercury", 4.88e6, 4.79e4, "below"),
          ("TV tube", 0.3, 0.302 * C_LIGHT, "below"), ("electron in hydrogen", 1.06e-10, 2.19e6, "right")]
# The electron in hydrogen: its wavelength is about the size of the atom (sec:atoms), and it lies left of the line
# for an electron; the electrons of the tube lie right of it.
assert abs(H / (M_E * 2.19e6) - 3.3e-10) < 0.05e-10
assert H / (M_E * 2.19e6) > 1.06e-10 and H / (M_E * 0.302 * C_LIGHT) < 0.3


@figure("m1-13-newton-domain-map", size=(4.25, 2.9), alt=ALT)
def domain(c):
    f = Frame(c, (X0, X1), (Y0, Y1), (0.0, 0.0, 8.0, 4.8))
    xt = [-12, -8, -4, 0, 4, 8]
    yt = [-6, -3, 0, 3, 6]
    f.axes(xlabel="L\\,(\\mathrm{m})", ylabel="v\\,(\\mathrm{m/s})", xticks=xt, yticks=yt, xat=Y0,
           xticklabels=[f"10^{{{k}}}" if k else "1" for k in xt],
           yticklabels=[f"10^{{{k}}}" if k else "1" for k in yt], grid=False)
    # The quantum region: left of the line v = h/(rho L^4).
    xa = (math.log10(H / RHO) - Y1) / 4
    xb = (math.log10(H / RHO) - Y0) / 4
    c.path([f(X0, Y0), f(xb, Y0), f(xa, Y1), f(X0, Y1)], color=None, closed=True, fill=tint("muted", 0.75),
           layer=0)
    c.path([f(xb, Y0), f(xa, Y1)], color="ink", width=style.VECTOR)
    # The band of relativity.
    c.path([f(xa, REL), f(X1, REL), f(X1, Y1), f(xa, Y1)], color=None, closed=True, fill=tint("accent", 0.8),
           layer=0)
    # The boundary for an electron: log v = log(h/m_e) - log L.
    ke = math.log10(H / M_E)
    c.path([f(ke - Y1, Y1), f(ke - Y0, Y0)], color="ink", width=style.VECTOR, dash="dashed")
    c.text(f(ke - Y0 + 0.2, Y0 + 0.9), "electron", pos="right")
    c.text(f(xb + 0.2, Y0 + 0.9), "water", pos="right")
    c.path([f(X0, Y1), f(X1, Y1)], color="ink", width=style.CTRL)
    c.label(f(X1, Y1), "c", pos="right", gap=3)
    c.text(f(3.0, (REL + Y1) / 2), "relativity", pos="center")
    c.text(f(-10.6, -1.5), "quantum", pos="center")
    c.text(f(4.2, -1.5), "Newtonian mechanics", pos="center")
    for name, l, v, pos in POINTS:
        p = f(math.log10(l), math.log10(v))
        c.point(p, color="accent", r=2.2)
        c.text(p, name, pos=pos, gap=3, halo=True)
