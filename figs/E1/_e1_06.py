"""E1, Chapter 6: the shared numbers and tools of the figures of Current and resistance.

The circuit parts (wire, resistor, battery, lamp, meter, current) and the plots (Frame, errorbars, linear_fit) come
from the physics kit, phb.figlib.physics. This module adds the numbers of the chapter, the tables of the data sets
resistivity-nist and onnes1911, a linear interpolation in a table, a log axis drawn on a Frame, a row of lattice
ions with electrons, and the models of a lamp and an LED for the I-V curves.
"""

from __future__ import annotations

import csv
import math
import os

import numpy as np

from phb.figlib import style

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "E1")

# Constants from constants.yaml (CODATA 2022)
E_CHARGE = 1.602176634e-19      # C, exact
M_E = 9.1093837139e-31          # kg
HBAR = 1.054571817e-34          # J s
K_B = 1.380649e-23              # J/K, exact
N_A = 6.02214076e23             # 1/mol, exact
C_LIGHT = 299792458.0           # m/s

# Copper: the density at 293 K [matula1979] and the molar mass 63.546 g/mol, one free electron for each atom
RHO_M_CU = 8933.0               # kg/m^3
M_CU = 0.063546                 # kg/mol
N_CU = RHO_M_CU / M_CU * N_A    # 8.47e28 per m^3


def table(name: str, metal: str) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """The columns T (K), rho (ohm m) and u (percent) of data/E1/resistivity-nist/extract/<metal>.csv."""
    with open(os.path.join(DATA, name, "extract", metal + ".csv")) as f:
        rows = list(csv.DictReader(f))
    t = np.array([float(r["T_K"]) for r in rows])
    rho = np.array([float(r["rho_1e-8_ohm_m"]) for r in rows]) * 1e-8
    u = np.array([float(r["u_percent"]) for r in rows])
    return t, rho, u


def rows(name: str, file: str) -> list[dict]:
    """The rows of data/E1/<name>/extract/<file>.csv as dictionaries of strings."""
    with open(os.path.join(DATA, name, "extract", file + ".csv")) as f:
        return list(csv.DictReader(f))


def interp(x: float, xs, ys) -> float:
    """Linear interpolation in a table whose xs grow."""
    return float(np.interp(x, xs, ys))


RHO_CU_293 = interp(293.0, *table("resistivity-nist", "copper")[:2])     # 1.678e-8 ohm m
TAU_CU = M_E / (N_CU * E_CHARGE ** 2 * RHO_CU_293)                       # 2.5e-14 s, the Drude time
V_FERMI = HBAR * (3 * math.pi ** 2 * N_CU) ** (1 / 3) / M_E              # 1.57e6 m/s
V_THERMAL = math.sqrt(3 * K_B * 293.15 / M_E)                            # 1.15e5 m/s, the classical speed


def drift_speed(current: float, area: float, n: float = N_CU) -> float:
    """v_d = I / (n e A)."""
    return current / (n * E_CHARGE * area)


def log_axis(c, f, which: str, lo: int, hi: int, at: float, label: str = "", every: int = 1, minor: bool = True):
    """Decade ticks 10^lo .. 10^hi on the x axis (which="x", at = the y of the axis) or the y axis of a Frame f whose
    data are log10 of the values. Minor ticks at 2..9 of each decade."""
    for k in range(lo, hi + 1):
        p = f(k, at) if which == "x" else f(at, k)
        d = (0, 1) if which == "x" else (1, 0)
        c.tick(p, d, length=3.0)
        if (k - lo) % every == 0:
            c.label(p, f"10^{{{k}}}", pos="below" if which == "x" else "left", size="footnotesize", gap=2.6,
                    tick=True)
        if minor and k < hi:
            for m in range(2, 10):
                q = f(k + math.log10(m), at) if which == "x" else f(at, k + math.log10(m))
                c.tick(q, d, length=1.6)


def lattice(c, x0: float, y0: float, nx: int, ny: int, a: float, r: float = 0.09, color: str = "muted"):
    """A square array of positive ions (circles with +) of spacing a, from the corner (x0, y0). Gives the centres."""
    out = []
    for i in range(nx):
        for j in range(ny):
            p = (x0 + i * a, y0 + j * a)
            c.circle(p, r, color=color, width=style.CTRL)
            c.path([(p[0] - 0.5 * r, p[1]), (p[0] + 0.5 * r, p[1])], color=color, width=style.CTRL)
            c.path([(p[0], p[1] - 0.5 * r), (p[0], p[1] + 0.5 * r)], color=color, width=style.CTRL)
            out.append(p)
    return out


def electron(c, p, r: float = 0.045, color: str = "accent"):
    """An electron: a small filled dot."""
    c.circle(p, r, color=color, fill=color, width=style.CTRL)


def random_walk(rng, start, steps: int, step: float, drift=(0.0, 0.0)):
    """A path of free flights: each flight has a random direction and a length from an exponential law with the
    mean `step`; the drift vector is added to each flight (the field bends the paths). Gives the corner points."""
    pts = [np.asarray(start, float)]
    for _ in range(steps):
        ang = rng.uniform(0, 2 * math.pi)
        ln = rng.exponential(step)
        pts.append(pts[-1] + ln * np.array([math.cos(ang), math.sin(ang)]) + np.asarray(drift, float))
    return np.array(pts)


# ------------------------------------------------------------------ the I-V models of fig:cur-iv-curves
V_T = K_B * 293.15 / E_CHARGE      # 25.3 mV, the thermal voltage at 20 degrees C


def led_current(v: float, n: float = 2.0, i_ref: float = 0.020, v_ref: float = 2.0) -> float:
    """A red LED as an ideal diode of Shockley with the ideality factor n, set to pass 20 mA at 2.0 V:
    I = I_s (exp(V / (n V_T)) - 1). The model leaves out the series resistance of a real LED."""
    i_s = i_ref / (math.exp(v_ref / (n * V_T)) - 1)
    return i_s * (math.exp(v / (n * V_T)) - 1)


def lamp_curve(v_rated: float = 6.0, i_rated: float = 0.3, t_hot: float = 2600.0, t_room: float = 293.0, n: int = 400):
    """The I-V curve of a lamp with a tungsten filament. Model: all the electric power leaves as radiation,
    P = K (T^4 - T_room^4), and R(T) = R_room rho(T) / rho(T_room) with rho of tungsten from resistivity-nist. K and
    R_room are set so that the rated point (6 V, 0.3 A) has the filament at t_hot. Gives the arrays V, I, T."""
    tw, rw, _ = table("resistivity-nist", "tungsten")
    rho = lambda t: interp(t, tw, rw)
    r_hot = v_rated / i_rated
    r_room = r_hot * rho(t_room) / rho(t_hot)
    k = v_rated * i_rated / (t_hot ** 4 - t_room ** 4)
    ts = np.linspace(t_room, 1.15 * t_hot, n)
    vs, is_ = [], []
    for t in ts:
        p = k * (t ** 4 - t_room ** 4)
        r = r_room * rho(t) / rho(t_room)
        vs.append(math.sqrt(p * r))
        is_.append(math.sqrt(p / r))
    return np.array(vs), np.array(is_), ts, r_room
