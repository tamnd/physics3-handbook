"""Q1, Chapter 7, fig:dcy-chain-ratios. A parent and its daughter by eq:dcy-bateman, with the half-lives of NUBASE2020
(data/Q1/nubase2020): the two activities divided by the activity of the parent at the start, for no daughter at the
start. (a) Radium-226 to radon-222, secular equilibrium; (b) lead-212 to bismuth-212, transient equilibrium, on a
logarithmic axis; (c) bismuth-210 to polonium-210, no equilibrium, on a logarithmic axis."""

import math
import sys

sys.path.insert(0, "figs/Q1")

from _q1_07 import rows  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("Three panels, each with the activity of a parent and of its daughter against time, relative to the parent "
       "activity at the start. Panel (a), radium-226 to radon-222, time 0 to 30 days on linear axes: the parent is a "
       "flat line at 1. The daughter rises from 0 through 0.5 at 3.8 days and comes close to 1 after 20 days. Panel "
       "(b), lead-212 to bismuth-212, time 0 to 48 hours, logarithmic vertical axis from 0.01 to 1: the parent is a "
       "falling straight line; the daughter rises, crosses the parent at 3.8 hours and then runs parallel to it, a "
       "little above. Panel (c), bismuth-210 to polonium-210, time 0 to 400 days, logarithmic vertical axis from "
       "0.001 to 1: the parent falls steeply, the daughter rises to a peak of 0.032 at 25 days, where it crosses the "
       "parent, and then falls slowly.")

HALF = {(int(r["Z"]), int(r["A"])): float(r["half_life_s"]) for r in rows("nubase2020", "nubase2020")}
H, D = 3600.0, 86400.0


def lam(z, a):
    return math.log(2) / HALF[(z, a)]


def a1(l1, t):
    """The parent activity over its value at the start."""
    return math.exp(-l1 * t)


def a2(l1, l2, t):
    """The daughter activity over the parent activity at the start, eq:dcy-bateman times lambda_2."""
    return l2 / (l2 - l1) * (math.exp(-l1 * t) - math.exp(-l2 * t))


def tmax(l1, l2):
    """eq:dcy-tmax."""
    return math.log(l2 / l1) / (l2 - l1)


RA, RN = lam(88, 226), lam(86, 222)
PB, BI = lam(82, 212), lam(83, 212)
BI0, PO = lam(83, 210), lam(84, 210)
assert f"{HALF[(86, 222)] / D:.4f}" == "3.8215" and f"{HALF[(82, 212)] / H:.3f}" == "10.627"
assert f"{HALF[(83, 212)] / 60:.2f}" == "60.55" and f"{HALF[(83, 210)] / D:.3f}" == "5.012"
assert f"{HALF[(84, 210)] / D:.3f}" == "138.376"
assert f"{a2(RA, RN, HALF[(86, 222)]) / a1(RA, HALF[(86, 222)]):.4f}" == "0.5000"
assert a2(RA, RN, 20 * D) > 0.97
T_B = tmax(PB, BI)
assert f"{T_B / H:.2f}" == "3.79" and f"{BI / (BI - PB):.3f}" == "1.105"
T_C = tmax(BI0, PO)
assert f"{T_C / D:.1f}" == "24.9" and f"{a2(BI0, PO, T_C):.3f}" == "0.032"
assert abs(a2(BI0, PO, T_C) - a1(BI0, T_C)) < 1e-9 and abs(a2(PB, BI, T_B) - a1(PB, T_B)) < 1e-9
L10 = math.log(10)


def lg(x):
    return math.log10(x)


@figure("q1-07-chain-ratios", size=(FULL, 2.5), alt=ALT)
def chain_ratios(c):
    w, gap = 2.45, 0.95
    lab = r"A/A_1(0)"
    # (a) radium-226 and radon-222, linear axes
    g = ph.Frame(c, (0, 30), (0, 1.2), box=(0, 0, w, 2.6))
    g.axes("", lab, "", "", xticks=[0, 10, 20, 30], yticks=[0, 0.5, 1])
    g.curve(lambda t: a1(RA, t * D), 0, 30, color="series1")
    g.curve(lambda t: a2(RA, RN, t * D), 0, 30, color="series2")
    th = HALF[(86, 222)] / D
    c.segment(g(th, 0), g(th, 0.5), color="muted", width=style.CTRL, dash="dotted")
    c.label(g(4, 1), r"{}^{226}\mathrm{Ra}", pos="above right", color="series1")
    c.label(g(12, 0.86), r"{}^{222}\mathrm{Rn}", pos="below right", color="series2")
    c.text(g(30, 1.2) + (-0.05, 0.1), "(a)", pos="below left")
    c.label(g(15, 0) + (0, -0.42), ph.quantity("t", "d"), pos="below")
    # (b) lead-212 and bismuth-212, logarithmic axis
    x0 = w + gap
    h = ph.Frame(c, (0, 48), (-2, 0.2), box=(x0, 0, x0 + w, 2.6))
    h.axes("", lab, "", "", xticks=[0, 12, 24, 36, 48], yticks=[-2, -1, 0], yticklabels=["0.01", "0.1", "1"])
    h.curve(lambda t: lg(a1(PB, t * H)), 0, 48, color="series1")
    t0 = 0.0105 / BI / H                     # where the daughter reaches 0.01
    assert a2(PB, BI, t0 * H) > 0.01
    h.curve(lambda t: lg(a2(PB, BI, t * H)), t0, 48, color="series2")
    h.point(T_B / H, lg(a1(PB, T_B)), color="ink", r=1.6)
    c.label(h(30, lg(a1(PB, 30 * H))), r"{}^{212}\mathrm{Pb}", pos="below left", color="series1")
    c.label(h(30, lg(a2(PB, BI, 30 * H))), r"{}^{212}\mathrm{Bi}", pos="above right", color="series2")
    c.text(h(48, 0.2) + (-0.05, 0.1), "(b)", pos="below left")
    c.label(h(24, -2) + (0, -0.42), ph.quantity("t", "h"), pos="below")
    # (c) bismuth-210 and polonium-210, logarithmic axis
    x0 = 2 * (w + gap)
    k = ph.Frame(c, (0, 400), (-3, 0.2), box=(x0, 0, x0 + w, 2.6))
    k.axes("", lab, "", "", xticks=[0, 100, 200, 300, 400], yticks=[-3, -2, -1, 0],
           yticklabels=["0.001", "0.01", "0.1", "1"])
    t1 = 3 * L10 / BI0 / D                   # where the parent falls to 0.001
    k.curve(lambda t: lg(a1(BI0, t * D)), 0, t1, color="series1")
    t0 = 0.00105 / PO / D
    k.curve(lambda t: lg(a2(BI0, PO, t * D)), t0, 400, color="series2")
    k.point(T_C / D, lg(a2(BI0, PO, T_C)), color="ink", r=1.6)
    c.label(k(22, -2.2), r"{}^{210}\mathrm{Bi}", pos="right", color="series1")
    c.label(k(250, lg(a2(BI0, PO, 250 * D))), r"{}^{210}\mathrm{Po}", pos="above right", color="series2")
    c.text(k(400, 0.2) + (-0.05, 0.1), "(c)", pos="below left")
    c.label(k(200, -3) + (0, -0.42), ph.quantity("t", "d"), pos="below")
