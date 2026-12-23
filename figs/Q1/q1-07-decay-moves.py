"""Q1, Chapter 7, fig:dcy-decay-moves. The first three decays of uranium-238 on a chart of the nuclides, with the
neutron number N across and the charge number Z up: an alpha step to thorium-234 and two beta-minus steps, to
protactinium-234 and to uranium-234."""

from phb.figlib import WIDE, figure, style

ALT = ("A grid with the neutron number N across, from 140 to 146, and the charge number Z up, from 89 to 93. Four "
       "squares are filled and labelled U 238 at N 146 and Z 92, Th 234 at N 144 and Z 90, Pa 234 at N 143 and Z 91, "
       "and U 234 at N 142 and Z 92. An arrow labelled alpha goes from U 238 two squares left and two down to Th 234. "
       "An arrow labelled beta minus goes one square left and one up to Pa 234, and another goes one left and one up "
       "to U 234. A small legend at the right shows the alpha step as minus 2 in N and in Z, and the beta minus step "
       "as minus 1 in N and plus 1 in Z.")

# (A, Z, symbol) of the chain U-238 -> Th-234 -> Pa-234 -> U-234
CHAIN = [(238, 92, "U"), (234, 90, "Th"), (234, 91, "Pa"), (234, 92, "U")]
NZ = [(a - z, z) for a, z, _ in CHAIN]
assert NZ == [(146, 92), (144, 90), (143, 91), (142, 92)]
STEPS = [(n1 - n0, z1 - z0) for (n0, z0), (n1, z1) in zip(NZ, NZ[1:])]
assert STEPS == [(-2, -2), (-1, 1), (-1, 1)]


def shorten(p, q, d=0.28):
    (x0, y0), (x1, y1) = p, q
    L = ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    return (x0 + d * ux, y0 + d * uy), (x1 - d * ux, y1 - d * uy)


@figure("q1-07-decay-moves", size=(WIDE, 2.4), alt=ALT)
def moves(c):
    for n in range(140, 147):
        for z in range(89, 94):
            c.polygon([(n - 0.5, z - 0.5), (n + 0.5, z - 0.5), (n + 0.5, z + 0.5), (n - 0.5, z + 0.5)],
                      color="muted", width=style.GRID)
    for (a, z, s), (n, _) in zip(CHAIN, NZ, strict=True):
        c.region([(n - 0.5, z - 0.5), (n + 0.5, z - 0.5), (n + 0.5, z + 0.5), (n - 0.5, z + 0.5)],
                 color="ink", k=0.82, edge="ink")
        c.label((n, z), rf"{{}}^{{{a}}}\mathrm{{{s}}}", pos="center", gap=0)
    for n in range(140, 147):
        c.label((n, 88.5), str(n), pos="below", tick=True)
    for z in range(89, 94):
        c.label((139.5, z), str(z), pos="left", tick=True)
    c.label((143, 87.9), "N", pos="below")
    c.label((138.9, 93.5), "Z", pos="above")
    p, q = shorten(NZ[0], NZ[1], 0.36)
    c.arrow(p, q, color="series1", width=style.CURVE)
    c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), r"\alpha", pos="below right", color="series1")
    for i in (1, 2):
        p, q = shorten(NZ[i], NZ[i + 1], 0.36)
        c.arrow(p, q, color="series2", width=style.CURVE)
        c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), r"\beta^-", pos="below left", color="series2")
    c.label((147.0, 92.0), r"\alpha:\ \Delta N = -2,\ \Delta Z = -2", pos="right", color="series1")
    c.label((147.0, 91.0), r"\beta^-:\ \Delta N = -1,\ \Delta Z = +1", pos="right", color="series2")
