"""E1, Chapter 4, fig:pot-hydrogen. The energies of the electron of hydrogen in the circle model.

U = -ke^2/a0 = -27.2 eV, K = ke^2/(2 a0) = 13.6 eV, E = K + U = -13.6 eV (ex:pot-hydrogen). The bars are to scale,
with an axis in eV at the left.
"""

from _e1_04 import A0, E_CHARGE, K

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

U = -K * E_CHARGE / A0           # in eV: the potential ke/a0 in volts times the charge -e
KIN = -U / 2
E = KIN + U
assert abs(U + 27.211) < 1e-3 and abs(E + 13.606) < 1e-3

SC = 0.075                        # drawing units per eV

ALT = ("A bar chart of three energies in electronvolts. The potential energy U is a bar down to minus 27.2. The "
       "kinetic energy K is a bar up to plus 13.6. The total energy E is a bar down to minus 13.6, and a dashed line "
       "at that level runs across the chart.")


@figure("e1-04-hydrogen", size=(WIDE, 2.6), alt=ALT)
def hydrogen(c):
    x0 = 0.6
    c.path([(0, -30 * SC), (0, 20 * SC)], color="ink", width=style.AXIS, arrow="->")
    c.label((0, 20 * SC), r"U,\ K,\ E\;(\mathrm{eV})", pos="right", gap=3)
    for v in (-30, -20, -10, 0, 10, 20):
        if v < 20:
            c.tick((0, v * SC), (1, 0))
            c.label((0, v * SC), str(v), pos="left", gap=2.6, tick=True)
    ph.energy_bars(c, (x0, 0), [U, KIN, E], labels=["U", "K", "E"], scale=SC, w=0.6, gap=0.5,
                   total=E, total_label=r"E = -13.6\ \mathrm{eV}")
    for i, v in enumerate([U, KIN]):          # E has its value on the dashed line
        x = x0 + i * 1.1 + 0.6
        c.label((x, v * SC), f"{v:+.1f}", pos="right", gap=2, size="footnotesize")
