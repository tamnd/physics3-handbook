"""T1, Chapter 10: the cell of the lab and the reactions of the cells, shared by several figures.

The model of the AA cell. With s = q/2.65 Ah, its voltage at rest is E(s) = 1.52 - 0.36 s + 0.08 exp(-s/0.04)
+ 0.047 ln(1 - s) volts and its inner resistance 0.24 + 2.2 s^2 ohms. A fit to the capacities on the data sheet of the
Energizer E91 (2900, 2600, 2100 and 1600 mAh at 25, 100, 250 and 500 mA to 0.8 V) gave the shape. The moving figure
fre-cell uses the same model. Asserted: the run through 10.1 ohms that the lab prints.
"""

import math

Q0, R_LOAD, V_END = 2.65, 10.1, 0.80               # Ah, ohm, V


def rest(s):
    return 1.52 - 0.36 * s + 0.08 * math.exp(-s / 0.04) + 0.047 * math.log(1 - s)


def inner(s):
    return 0.24 + 2.2 * s * s


def run(load=R_LOAD, dt=1 / 60):
    """The run to 0.8 V, as rows of the time (h), the voltage (V), the charge (Ah), the work and the lost work (kJ)."""
    t = s = work = lost = 0.0
    rows = []
    while True:
        i = rest(s) / (load + inner(s))
        rows.append((t, i * load, s * Q0, work, lost))
        if i * load < V_END:
            return rows
        work += i * i * load * dt * 3.6
        lost += i * i * inner(s) * dt * 3.6
        s += i * dt / Q0
        t += dt


ROWS = run()
assert round(ROWS[-1][0], 1) == 22.4 and round(ROWS[-1][2], 2) == 2.60
assert abs(ROWS[-1][3] - 11.24) < 0.02 and round(ROWS[-1][4], 1) == 0.9

FARADAY = 96485.33                                 # C/mol


def gibbs(h, s):
    """The change of the Gibbs energy (kJ/mol) from that of the enthalpy (kJ/mol) and of the entropy (J/(mol K))."""
    return h - 298.15 * s / 1000


# zinc and manganese dioxide (Robie and Hemingway 1995), zinc and copper, hydrogen and oxygen (CODATA, Cox 1989)
ZINC_MN, ZINC_CU, HYDROGEN = (-269.5, 9.67), (-218.3, -20.3), (-285.83, -163.31)
assert [round(gibbs(*x), 1) for x in (ZINC_MN, ZINC_CU, HYDROGEN)] == [-272.4, -212.2, -237.1]
