"""The shared numbers of the F3 Chapter 10 figures: the circuits, their matrices and loop currents, the CO2 data, and
the mark of a loop current.

Each circuit is in kOhm, mA and V. The loop currents go clockwise, and each matrix follows the rule of the text: the
sum of the resistances round loop k on the diagonal, minus the shared resistance off it.
"""

import csv
import math
import os

import numpy as np

from phb.figlib import style

HERE = os.path.dirname(os.path.abspath(__file__))
CO2_CSV = os.path.join(HERE, "..", "..", "data", "F3", "mauna-loa-co2", "extract", "co2-annual.csv")

# ---------------------------------------------------------------------------------------------- the opening network
# A square of resistors (the rim R1 to R4) with spokes R5 to R8 from its corners to the centre O, and a battery on a
# wire round the outside from BR to TL. Loops 1 to 4 are the four triangles (top, right, bottom, left), loop 5 is
# the strip between the outside wire and the rim R4, R3.
OPEN_R = {"R1": 1.0, "R2": 2.2, "R3": 1.5, "R4": 3.3, "R5": 4.7, "R6": 1.0, "R7": 2.2, "R8": 6.8}
OPEN_E = 9.0
_r = OPEN_R
OPEN_A = np.array([
    [_r["R1"] + _r["R6"] + _r["R5"], -_r["R6"], 0, -_r["R5"], 0],
    [-_r["R6"], _r["R2"] + _r["R7"] + _r["R6"], -_r["R7"], 0, 0],
    [0, -_r["R7"], _r["R3"] + _r["R8"] + _r["R7"], -_r["R8"], -_r["R3"]],
    [-_r["R5"], 0, -_r["R8"], _r["R4"] + _r["R5"] + _r["R8"], -_r["R4"]],
    [0, 0, -_r["R3"], -_r["R4"], _r["R3"] + _r["R4"]]])
OPEN_B = np.array([0, 0, 0, 0, OPEN_E])
OPEN_I = np.linalg.solve(OPEN_A, OPEN_B)
_i = OPEN_I
OPEN_BRANCH = {"R1": _i[0], "R2": _i[1], "R3": _i[4] - _i[2], "R4": _i[4] - _i[3], "R5": _i[0] - _i[3],
               "R6": _i[0] - _i[1], "R7": _i[1] - _i[2], "R8": _i[2] - _i[3]}
assert np.allclose(OPEN_A, OPEN_A.T)
assert np.allclose(OPEN_I, (3.5891, 2.4595, 4.4055, 4.5931, 6.4095), atol=5e-4)
assert abs(np.linalg.det(OPEN_A) - 2912.39) < 0.01 and abs(OPEN_BRANCH["R8"] + 0.188) < 1e-3

# ---------------------------------------------------------------------------------------------- two and three loops
TWO_A = np.array([[4.0, -3.0], [-3.0, 5.0]])
TWO_B = np.array([9.0, -1.5])
TWO_I = np.linalg.solve(TWO_A, TWO_B)
assert np.allclose(TWO_I, (3.682, 1.909), atol=5e-4)

THREE_A = np.array([[4.0, -2.0, 0.0], [-2.0, 5.0, -2.0], [0.0, -2.0, 6.0]])
THREE_B = np.array([9.0, 0.0, 0.0])
THREE_I = np.linalg.solve(THREE_A, THREE_B)
assert np.allclose(THREE_I, (2.925, 1.35, 0.45)) and abs(np.linalg.det(THREE_A) - 80) < 1e-9


# ---------------------------------------------------------------------------------------------- the CO2 data
def co2(first: int = 1959, last: int = 2025):
    """The yearly means of data/F3/mauna-loa-co2 (umol/mol) from first to last: years, means, uncertainties."""
    ys, cs, us = [], [], []
    with open(CO2_CSV, newline="") as f:
        for row in csv.DictReader(f):
            y = int(row["year"])
            if first <= y <= last:
                ys.append(y)
                cs.append(float(row["co2_umol_mol"]))
                us.append(float(row["unc_umol_mol"]))
    return np.array(ys), np.array(cs), np.array(us)


def line_fit(x, y):
    """The straight line of least squares a + b x, from the 2 by 2 normal equations."""
    N = np.array([[len(x), x.sum()], [x.sum(), (x * x).sum()]])
    return np.linalg.solve(N, np.array([y.sum(), (x * y).sum()]))


# ---------------------------------------------------------------------------------------------- drawing
def loop_mark(c, centre, label: str, r: float = 0.3, color: str = "accent"):
    """The mark of a clockwise loop current: an arc of most of a circle round centre, with its tip, and the name of
    the current in the middle."""
    c.arc(centre, r, -110, 160, color=color, width=style.VECTOR, arrow="<-")
    c.label(centre, label, pos="center", color=color, gap=0)


def col_square(c, M, grid=None):
    """The image of the unit square under the 2 x 2 matrix M, tinted, with the two columns as arrows. Each name
    sits on the side away from the other arrow, as in figlib.linalg.unit_square, but the matrix is a sans serif A
    as in the text."""
    if grid:
        c.grid(*grid)
    M = np.asarray(M, float)
    a, b = M[:, 0], M[:, 1]
    o = np.zeros(2)
    c.region([o, a, a + b, b], color="accent", k=0.8, edge="ink", width=style.CTRL)
    tag = "" if np.allclose(M, np.eye(2)) else r"\mathsf{A}"
    for v, w, name in ((a, b, r"\mathbf{e}_1"), (b, a, r"\mathbf{e}_2")):
        n = np.array([-v[1], v[0]]) / np.hypot(*v)
        d = (-n if n @ w > 0 else n) + 0.6 * v / np.hypot(*v)
        c.arrow(o, v, label=tag + name, color="ink", width=style.VECTOR, pos=math.degrees(math.atan2(d[1], d[0])))


def rot(t_deg: float) -> np.ndarray:
    t = math.radians(t_deg)
    return np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])


def rot_x(t_deg: float) -> np.ndarray:
    t = math.radians(t_deg)
    return np.array([[1, 0, 0], [0, math.cos(t), -math.sin(t)], [0, math.sin(t), math.cos(t)]])


def rot_z(t_deg: float) -> np.ndarray:
    t = math.radians(t_deg)
    return np.array([[math.cos(t), -math.sin(t), 0], [math.sin(t), math.cos(t), 0], [0, 0, 1]])


CUBE = np.array([[i, j, k] for i in (0, 1) for j in (0, 1) for k in (0, 1)], float)
CUBE_FACES = [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5)]
CUBE_EDGES = [(a, b) for a in range(8) for b in range(a + 1, 8) if np.sum(np.abs(CUBE[a] - CUBE[b])) == 1]
assert len(CUBE_EDGES) == 12
