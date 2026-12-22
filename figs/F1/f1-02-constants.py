"""F1, Chapter 2, fig:oom-constants. The ladder of lengths from 10^-36 m to 10^27 m with two lengths that the constants
fix: the Bohr radius a_0 from hbar, m_e, e and epsilon_0, and the Planck length l_P from hbar, G and c. A shaded bar
covers the measured part of the ladder, from the proton to the observable universe.
"""

import math

from phb.figlib import WIDE, figure, style

from _f1_02 import A0, LENGTHS, LP

LO, HI, DEC = -36, 27, 0.06
assert round(math.log10(A0)) == -10 and round(math.log10(LP)) == -35


def x(v):
    return DEC * (math.log10(v) - LO)


ALT = ("A horizontal log axis of lengths in metres, with a tick at each power of ten and numbers every ninth power "
       "from 10 to the minus 36 to 10 to the 27. A shaded bar lies along the axis from 10 to the minus 15 to 10 to "
       "the 27 and is marked measured, from the proton to the universe. A dot near 10 to the minus 10 carries a stem "
       "marked a sub 0, with hbar, m sub e, e and epsilon sub 0 above it. A dot near 10 to the minus 35, far to the "
       "left of the bar, carries a stem marked l sub P, with hbar, G and c above it.")


@figure("f1-02-constants", size=(WIDE, 1.45), alt=ALT)
def constants(c):
    c.region([(x(LENGTHS[0][1]), -0.04), (x(LENGTHS[-1][1]), -0.04), (x(LENGTHS[-1][1]), 0.04),
              (x(LENGTHS[0][1]), 0.04)], color="ink", k=0.8)
    c.path([(-0.05, 0), (x(10.0**HI) + 0.12, 0)], color="ink", width=style.AXIS, arrow="->")
    for k in range(LO, HI + 1):
        c.tick((x(10.0**k), 0), (0, 1), length=3, color="muted")
    for k in range(LO, HI + 1, 9):
        c.tick((x(10.0**k), 0), (0, 1), length=6)
        c.label((x(10.0**k), 0), f"10^{{{k}}}", pos="below", gap=4)
    c.text((x(10.0**HI) + 0.14, 0), "m", pos="right")
    c.text(((x(LENGTHS[0][1]) + x(LENGTHS[-1][1])) / 2 + 0.4, 0.08), "measured, from the proton to the universe",
           pos="above")
    for v, name, consts in ((A0, "a_0", r"\hbar,\ m_\mathrm{e},\ e,\ \varepsilon_0"),
                            (LP, r"l_\mathrm{P}", r"\hbar,\ G,\ c")):
        h = 0.62
        c.path([(x(v), 0), (x(v), h)], color="accent", width=style.CONSTR)
        c.point((x(v), 0), color="accent", r=2.0)
        c.label((x(v), h), name, pos="above", gap=1.5, color="accent")
        c.label((x(v), h + 0.2), consts, pos="above", gap=1.5)
