"""M1, Chapter 4, fig:ex-springs-series. The worked example of two springs in series with a mass of 2.0 kg.

(a) The spring k_1 = 200 N/m hangs from a hook, the spring k_2 = 300 N/m from it, and a mass of 2.0 kg from the second.
The lengths are drawn from a relaxed length of 15 cm for each spring and the stretches of the example, 9.81 cm and
6.54 cm, at 0.1 drawing units for each centimetre. (b) The free-body diagram of the mass: the weight 19.6 N down and
the pull F_2 of the lower spring, 19.6 N up. (c) The free-body diagram of the joint, a point with no mass: the upper
spring pulls it up with F_1 and the lower spring pulls it down with -F_2, both 19.6 N. Forces at 0.1 units per newton.
"""

from _m1_04 import BODY, G, TENSION, WEIGHT, block, ceiling, force, spring

from phb.figlib import WIDE, figure, style

M, K1, K2 = 2.0, 200.0, 300.0
F = M * G
X1, X2 = F / K1 * 100, F / K2 * 100           # cm
assert abs(F - 19.62) < 1e-9 and abs(X1 - 9.81) < 1e-9 and abs(X2 - 6.54) < 1e-9
assert abs(1 / (1 / K1 + 1 / K2) - 120) < 1e-9
U = 0.1                                       # drawing units for each cm and for each newton
L1, L2 = U * (15 + X1), U * (15 + X2)

ALT = ("Three panels. (a) Two springs hang one below the other from a ceiling: the upper one, 200 newtons per metre, "
       "is longer than the lower one, 300 newtons per metre, and a block of 2.0 kilograms hangs from the lower spring. "
       "(b) The free-body diagram of the block: an arrow up for the pull of the lower spring and an arrow down of the "
       "same length for the weight, each 19.6 newtons. (c) The free-body diagram of the joint between the springs: an "
       "arrow up for the pull of the upper spring and an arrow down for the pull of the lower spring, of equal length.")


@figure("m1-04-ex-springs-series", size=(WIDE, 2.6), panels=3, ratios=(1.4, 0.8, 0.8), alt=ALT)
def ex_series(a, b, c):
    ceiling(a, -0.8, 0.8, 0)
    j = (0, -L1)
    e = (0, -L1 - L2)
    spring(a, (0, 0), j, coils=8, width=0.35)
    a.point(j, r=1.8)
    spring(a, j, e, coils=8, width=0.35)
    a.label((-0.25, -L1 / 2), "k_1 = 200\\,\\mathrm{N/m}", pos="left", size="footnotesize")
    a.label((-0.25, -L1 - L2 / 2), "k_2 = 300\\,\\mathrm{N/m}", pos="left", size="footnotesize")
    block(a, (0, e[1] - 0.35), 1.1, 0.7, fill=BODY, label="2.0\\,\\mathrm{kg}")

    o = (0, -L1 - L2 / 2)
    block(b, o, 0.5, 0.5, fill=BODY)
    force(b, (0, o[1] + 0.25), (0, U * F), "\\mathbf{F}_2", color=TENSION, pos="right")
    force(b, (0, o[1] - 0.25), (0, -U * F), "\\mathbf{F}_g", color=WEIGHT, pos="right")
    b.label((0.15, o[1] + 0.25 + U * F / 2), "19.6\\,\\mathrm{N}", pos="right", size="footnotesize", color=TENSION)
    b.label((0.15, o[1] - 0.25 - U * F / 2), "19.6\\,\\mathrm{N}", pos="right", size="footnotesize", color=WEIGHT)

    c.point(o, r=2.0)
    force(c, o, (0, U * F), "\\mathbf{F}_1", color=TENSION, pos="right")
    force(c, o, (0, -U * F), "-\\mathbf{F}_2", color=TENSION, pos="right")
    c.text((0, o[1]), "joint", pos="left", size="footnotesize")
