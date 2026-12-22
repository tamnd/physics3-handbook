"""F1, Chapter 2, fig:oom-prefixes. The 24 SI prefixes on a log axis from 10^-30 to 10^30: (a) and (b) the whole axis
in two parts, 10^-30 to 10^0 and 10^0 to 10^30, with the prefixes at each third power of ten, (c) the part from 10^-3 to 10^3 with the prefixes of each power. The four
prefixes of 2022 (quecto, ronto, ronna, quetta) are in the accent [@cgpm2022].
"""

from phb.figlib import FULL, figure, style

from _f1_01 import pow10

THIRDS = {-30: ("quecto", "q"), -27: ("ronto", "r"), -24: ("yocto", "y"), -21: ("zepto", "z"), -18: ("atto", "a"),
          -15: ("femto", "f"), -12: ("pico", "p"), -9: ("nano", "n"), -6: ("micro", "µ"), -3: ("milli", "m"),
          3: ("kilo", "k"), 6: ("mega", "M"), 9: ("giga", "G"), 12: ("tera", "T"), 15: ("peta", "P"),
          18: ("exa", "E"), 21: ("zetta", "Z"), 24: ("yotta", "Y"), 27: ("ronna", "R"), 30: ("quetta", "Q")}
NEAR = {-3: ("milli", "m"), -2: ("centi", "c"), -1: ("deci", "d"), 1: ("deca", "da"), 2: ("hecto", "h"),
        3: ("kilo", "k")}
NEW = {-30, -27, 27, 30}
assert len(set(THIRDS) | set(NEAR)) == 24
DEC_A, DEC_B = 0.15, 0.62
NAME_GAP, SYM_GAP = 4, 15                   # pt from the axis to the name, and to the symbol above it

ALT = ("Three panels of horizontal log axes, one above the other. Panel a runs from 10 to the minus 30 to 10 to the "
       "0 and panel b from 10 to the 0 to 10 to the 30, each with a number below every sixth power of ten. Above each "
       "third power of ten are the name of a prefix and its symbol above the name: in panel a from quecto "
       "q through ronto, yocto, zepto, atto, femto, pico, nano and micro to milli m, and in panel b from kilo k "
       "through mega, giga, tera, peta, exa, zetta, yotta and ronna to quetta Q. Quecto, ronto, ronna and quetta are "
       "in the accent colour. Panel c runs from 10 to the minus 3 to 10 to the 3, with a number below each power "
       "of ten and the prefixes milli m, centi c, deci d, deca da, hecto h and kilo k above them, each name with "
       "its symbol above it.")


def axis(c, lo, hi, dec, step, y, x0=0.0):
    def x(k):
        return x0 + dec * (k - lo)

    c.path([(x(lo) - 0.05, y), (x(hi) + 0.12, y)], color="ink", width=style.AXIS, arrow="->")
    for k in range(lo, hi + 1):
        c.tick((x(k), y), (0, 1), length=3, color="muted")
    for k in range(lo, hi + 1, step):
        c.tick((x(k), y), (0, 1), length=6)
        c.label((x(k), y), pow10(k), pos="below", gap=4)
    return x


@figure("f1-02-prefixes", size=(FULL, 2.8), panels=3, cols=1, share=False, alt=ALT)
def prefixes(a, b, c):
    xa, xb = axis(a, -30, 0, DEC_A, 6, 0.0), axis(b, 0, 30, DEC_A, 6, 0.0)
    for k, (name, sym) in sorted(THIRDS.items()):
        p, x = (b, xb) if k > 0 else (a, xa)
        col = "accent" if k in NEW else "ink"
        p.point((x(k), 0), color=col, r=1.6)
        p.text((x(k), 0), name, pos="above", gap=NAME_GAP, color=col)
        p.text((x(k), 0), sym, pos="above", gap=SYM_GAP, color=col)
    a.caption = "from quecto to milli"
    b.caption = "from kilo to quetta"
    x = axis(c, -3, 3, DEC_B, 1, 0.0)
    for k, (name, sym) in sorted(NEAR.items()):
        c.point((x(k), 0), r=1.6)
        c.text((x(k), 0), name, pos="above", gap=NAME_GAP)
        c.text((x(k), 0), sym, pos="above", gap=SYM_GAP)
    c.caption = "from milli to kilo"
