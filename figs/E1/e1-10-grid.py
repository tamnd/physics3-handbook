"""E1, Chapter 10, fig:far-grid. From the power station to the socket, not to scale.

A chain from left to right: the generator in the power station (about 20 kV), a transformer that steps it up to
400 kV for the long lines on tall pylons, a substation down to 110 kV (smaller pylons, a region), a substation down
to 20 kV (a town, lines on poles), and a transformer on a pole that gives 230 V to the houses. Under each part of the
line its voltage; above it the current I = P/V for P = 500 MW from the station: 25 000 A at 20 kV, 1250 A at 400 kV,
4500 A at 110 kV (4545, to 2 figures). The current in each part is in the inverse ratio of the voltage. A house
takes about 10 A at 230 V.
"""

import numpy as np

from phb.figlib import FULL, figure, style

P = 500e6                      # W, from the station
VOLTS = [20e3, 400e3, 110e3, 20e3]                  # the parts that carry the whole power
AMPS = [P / v for v in VOLTS]
HOUSE = 10                     # A, one house at 230 V
assert [f"{a:.2g}" for a in AMPS] == ["2.5e+04", "1.2e+03", "4.5e+03", "2.5e+04"] and AMPS[1] == 1250
assert all(abs(AMPS[i] * VOLTS[i] - P) < 1e-6 for i in range(4))     # I is in the inverse ratio of V
assert VOLTS[0] < VOLTS[1] and VOLTS[2] < VOLTS[1] and VOLTS[3] < VOLTS[2]   # up once, then down in steps
VLAB = [r"20\ \mathrm{kV}", r"400\ \mathrm{kV}", r"110\ \mathrm{kV}", r"20\ \mathrm{kV}", r"230\ \mathrm{V}"]
ILAB = [r"25\,000\ \mathrm{A}", r"1250\ \mathrm{A}", r"4500\ \mathrm{A}", r"25\,000\ \mathrm{A}",
        rf"{HOUSE}\ \mathrm{{A}}"]

YT = 0.25                      # the height of the transformers on the ground
RT, DT = 0.09, 0.06            # the radius of a coil of the transformer symbol, and half the distance of its centres
HEIGHTS = [YT, 1.3, 1.0, 0.7]  # the heights of the lines: cable, 400 kV, 110 kV, 20 kV
SPANS = [0.75, 0.95, 0.85, 0.85]                    # the lengths of the first four parts
SUPPORT = [0.0, 0.36, 0.3, 0.0]                     # the room of a pylon at the left of a part (a pole: on the riser)
LEAD = 0.05                    # the short lead from a transformer to the foot of a riser
YP = HEIGHTS[3]                # the transformer on the pole
YH = 0.45                      # where the service line meets the roof of the house

ALT = ("A chain from left to right. A power station of 500 megawatts with a generator G feeds a transformer. A high "
       "line on a tall pylon runs to a substation transformer, and a line on a smaller pylon runs to another "
       "transformer in a town. A line on a pole runs to a transformer on a pole, and a short line to a house. The "
       "parts are marked 20 kilovolts and 25 000 amperes, 400 kilovolts and 1250 amperes, 110 kilovolts and 4500 "
       "amperes, 20 kilovolts and 25 000 amperes, and 230 volts and 10 amperes.")


def transformer(c, x, y):
    """The symbol of a transformer: two coils as two circles that overlap. Gives back its left and right ends."""
    for dx in (-DT, DT):
        c.circle((x + dx, y), RT, color="ink", width=style.VECTOR, fill="white")
    return (x - DT - RT, y), (x + DT + RT, y)


def pylon(c, x, h, foot=0.13, top=0.035, arm=0.17):
    """A lattice pylon at x whose cross arm, at the height h, carries the line: two legs, braces and the arm."""
    levels = np.linspace(0.0, h, 6)
    half = foot + (top - foot) * levels / h
    c.path([(x - foot, 0), (x - top, h + 0.1), (x + top, h + 0.1), (x + foot, 0)], color="ink",
           width=style.VECTOR)
    for k in range(len(levels) - 1):
        c.segment((x - half[k], levels[k]), (x + half[k + 1], levels[k + 1]), color="ink", width=style.CONSTR)
        c.segment((x + half[k], levels[k]), (x - half[k + 1], levels[k + 1]), color="ink", width=style.CONSTR)
    c.segment((x - arm, h), (x + arm, h), color="ink", width=style.VECTOR)


def pole(c, x, h, arm=0.09):
    """A wooden pole with a short cross arm at the height h."""
    c.segment((x, 0), (x, h + 0.08), color="ink", width=style.CURVE)
    c.segment((x - arm, h), (x + arm, h), color="ink", width=style.VECTOR)


def labels(c, x, y, k, above="above", below="below"):
    """The current above and the voltage below the part k of the line, about x on the wire at the height y."""
    c.label((x, y), ILAB[k], pos=above, gap=3)
    c.label((x, y), VLAB[k], pos=below, gap=3)


@figure("e1-10-grid", size=(FULL, 2.2), alt=ALT)
def grid(c):
    # the power station with its generator
    c.path([(0, 0), (0, 0.6), (0.42, 0.6), (0.42, 0)], color="ink", width=style.VECTOR)
    c.path([(0.27, 0.6), (0.27, 0.82), (0.36, 0.82), (0.36, 0.6)], color="ink", width=style.VECTOR)
    xg = 0.18
    c.circle((xg, YT), 0.12, color="ink", width=style.VECTOR, fill="white")
    c.text((xg, YT), "G", size="small")
    c.label((0.21, 0.82), r"500\ \mathrm{MW}", pos="above", gap=3)
    c.text((0.21, 0), "power station", pos="below", size="small", gap=4)

    # the cable to the first transformer, then three lines, each up from a transformer on a pylon or pole
    x = 0.42 + SPANS[0]
    c.segment((xg + 0.12, YT), (x, YT), color="ink", width=style.CURVE)
    labels(c, 0.42 + 0.5 * SPANS[0], YT, 0)
    for k in (1, 2, 3):
        left, right = transformer(c, x + DT + RT, YT)
        if k == 3:
            c.text((left[0] + RT + DT, 0), "town", pos="below", size="small", gap=4)
        xa = right[0] + LEAD
        xb = xa + SPANS[k]
        h = HEIGHTS[k]
        if k < 3:
            c.path([right, (xa, YT), (xa, h), (xb, h), (xb, YT), (xb + LEAD, YT)], color="ink", width=style.CURVE)
            x = xb + LEAD
        else:
            c.path([right, (xa, YT), (xa, h), (xb, h)], color="ink", width=style.CURVE)
            x = xb
        sx = xa + 0.5 * SUPPORT[k]
        if k == 1:
            pylon(c, sx, h)
        elif k == 2:
            pylon(c, sx, h, foot=0.1, arm=0.14)
        else:
            pole(c, sx, h)
        labels(c, xa + SUPPORT[k] + 0.5 * (SPANS[k] - SUPPORT[k]), h, k)

    # the transformer on its pole, the service line and the house
    xp = x + DT + RT
    c.segment((xp, 0), (xp, YP - RT), color="ink", width=style.CURVE)
    _, right = transformer(c, xp, YP)
    xh = right[0] + 0.65
    c.path([right, (xh + 0.05, YH)], color="ink", width=style.CURVE)
    end = np.array([xh + 0.05, YH])
    c.label(right + 0.35 * (end - right), ILAB[4], pos="above right", gap=3)
    c.label(right + 0.65 * (end - right), VLAB[4], pos="below left", gap=3)
    c.path([(xh, 0), (xh, 0.4), (xh + 0.4, 0.4), (xh + 0.4, 0)], color="ink", width=style.VECTOR)
    c.path([(xh - 0.05, 0.35), (xh + 0.2, 0.6), (xh + 0.45, 0.35)], color="ink", width=style.VECTOR)
    c.text((xh + 0.2, 0), "houses", pos="below", size="small", gap=4)

    c.segment((-0.1, 0), (xh + 0.55, 0), color="muted", width=style.CONSTR)
