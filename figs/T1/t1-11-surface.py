"""T1, Chapter 11, fig:mxr-surface. The energy U(S, V) of one mole of nitrogen as a surface in space.

The gas of _t1_11: an ideal gas with C_V = 5R/2, its entropy counted from the state A at 300 K and 24.94 L, so that
U = C_V T_A (V_A/V)^(R/C_V) exp((S - S_A)/C_V). The surface spans V from 10 L to 40 L and S - S_A from -5 J/K to
5 J/K, drawn back to front in tints of series1 that follow a light. Through A run the line at a fixed volume, whose
slope is T = 300 K, and the line at a fixed entropy, whose slope is -p = -100 J/L, each with a short dashed
tangent. Asserted: U at A, 6.24 kJ, and the two slopes.
"""

import numpy as np

from _t1_11 import CV, TA, VA, gas_U

from phb.figlib import WIDE, figure, style, tint
from phb.figlib.space import Camera

UA = gas_U(0.0, VA)
DS, DV = 1e-4, 1e-4
SLOPE_S = (gas_U(DS, VA) - gas_U(-DS, VA)) / (2 * DS)          # J/K, the temperature
SLOPE_V = (gas_U(0.0, VA + DV) - gas_U(0.0, VA - DV)) / (2 * DV)  # J/L, minus the pressure
assert round(UA / 1e3, 2) == 6.24 and round(SLOPE_S) == TA and round(SLOPE_V) == -100
assert abs(CV * TA - UA) < 1e-9


def X(v):
    return 1.5 * (v - 10.0) / 30.0


def Y(s):
    return (s + 5.0) / 10.0


def Z(u):
    return (u / 1e3 - 4.0) / 8.0


def P3(s, v):
    return np.array([X(v), Y(s), Z(gas_U(s, v))])


CAM = Camera(azimuth=-112, elevation=22, target=(0.75, 0.5, 0.45))


def proj(pts):
    return CAM.project(np.asarray(pts, float))


ALT = ("A curved surface in space: the energy of one mole of nitrogen, up, against the volume from 10 to 40 litres "
       "and the entropy from 5 joules per kelvin below that of the point A to 5 above it. The surface is highest, "
       "near 11 kilojoules, at small volume and high entropy, and lowest, near 4, at large volume and low entropy. "
       "Through the point A, at 6.24 kilojoules, run two lines on the surface. Along the entropy the energy rises "
       "with the slope T, 300 kelvin. Along the volume it falls with the slope minus p, minus 100 joules per "
       "litre. A short dashed tangent touches each line at A.")


@figure("t1-11-surface", size=(WIDE, 3.0), alt=ALT)
def surface(c):
    vs, ss = np.linspace(10, 40, 25), np.linspace(-5, 5, 17)
    quads = []
    for i in range(len(vs) - 1):
        for j in range(len(ss) - 1):
            quads.append(np.array([P3(ss[j], vs[i]), P3(ss[j], vs[i + 1]), P3(ss[j + 1], vs[i + 1]),
                                   P3(ss[j + 1], vs[i])]))
    light = np.array([-0.4, -0.6, 0.7])
    light /= np.linalg.norm(light)
    for i in np.argsort([CAM.depth(q.mean(axis=0)) for q in quads]):
        q = quads[i]
        n = np.cross(q[1] - q[0], q[3] - q[0])
        n = n / np.linalg.norm(n)
        if n[2] < 0:
            n = -n
        k = 0.9 - 0.55 * max(0.0, float(n @ light)) ** 1.5
        c.path(proj(q), color="white", width=0.15, closed=True, fill=tint("series1", k))
    # the axes along the near edges of the box: the energy stands at the low corner, out of the way
    o = np.array([0.0, 0.0, 0.0])
    c.path(proj([o, (1.62, 0, 0)]), color="ink", width=style.AXIS, arrow="->")
    c.path(proj([o, (0, 1.1, 0)]), color="ink", width=style.AXIS, arrow="->")
    c.path(proj([(1.5, 0, 0), (1.5, 0, 1.05)]), color="ink", width=style.AXIS, arrow="->")
    c.label(proj([(1.62, 0, 0)])[0], "V", pos="right", gap=2)
    c.label(proj([(0, 1.1, 0)])[0], r"S - S_A", pos="above left", gap=2)
    c.label(proj([(1.5, 0, 1.05)])[0], "U", pos="above", gap=2)
    for v in (10, 40):
        c.label(proj([(X(v), 0, 0)])[0], rf"{v}\,\mathrm{{L}}", pos="below", size="footnotesize", gap=2)
    for s in (-5, 5):
        c.label(proj([(0, Y(s), 0)])[0], rf"{s}\,\mathrm{{J/K}}", pos="left" if s < 0 else "right",
                size="footnotesize", gap=2)
    for u in (8, 12):
        c.label(proj([(1.5, 0, Z(u * 1e3))])[0], rf"{u}\,\mathrm{{kJ}}", pos="right", size="footnotesize", gap=2)
    # the two lines through A and their tangents
    a = P3(0.0, VA)
    c.path(proj([P3(s, VA) for s in np.linspace(-5, 5, 60)]), color="series5", width=style.CURVE)
    c.path(proj([P3(0.0, v) for v in np.linspace(10, 40, 80)]), color="series3", width=style.CURVE)
    ts = np.array([0.0, Y(1.0) - Y(0.0), Z(SLOPE_S) - Z(0.0)])
    tv = np.array([X(1.0) - X(0.0), 0.0, Z(SLOPE_V) - Z(0.0)])
    c.path(proj([a - 2.5 * ts, a + 2.5 * ts]), color="ink", width=style.VECTOR, dash="dashed")
    c.path(proj([a - 6 * tv, a + 6 * tv]), color="ink", width=style.VECTOR, dash="dashed")
    c.label(proj([a + 2.5 * ts])[0], "T", pos="above", gap=2, color="series5")
    c.label(proj([a + 6 * tv])[0], "-p", pos="below", gap=2, color="series3")
    c.point(proj([a])[0], "A", pos="below left", r=1.9)
