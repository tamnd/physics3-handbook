"""M1, Chapter 3, fig:force-of-t, fig:force-of-v, fig:sprinter-model, fig:sprinter-force, fig:euler-steps,
fig:euler-error. The figures of section 3.6, solving the equation of motion."""

from __future__ import annotations

import numpy as np
from _m1_03 import (BOLT_D, BOLT_RT, BOLT_T, BOLT_U, KICK_F0, KICK_M, KICK_TAU, KICK_V, SPRINT_RES, SPRINT_TAU,
                    SPRINT_VMAX, Frame, euler, fbd, mark, midpoint, runner, sprint_x)

from phb.figlib import FULL, WIDE, figure, style


ALT_FT = ("The free-body diagram of a kicked ball, the force of the foot against time, and the velocity of the "
          "ball against time.")
ALT_FV = ("Speed against time under a constant push and a linear drag for three drag times, each tending to its "
          "terminal speed.")
ALT_SPRINT = ("Bolt's position at each 10 metre mark against time with error bars and the fitted sprinter model; "
              "below, the residuals with error bars.")
ALT_SFORCE = ("The free-body diagram of a sprinter, and the net forward force per kilogram of the model against "
              "time.")
ALT_EULER = ("Euler steps of 0.5 and 0.1 seconds and midpoint steps of 0.5 seconds against the exact speed of the "
             "rounded sprinter model.")
ALT_EERR = "Log-log plot of the error of Euler and of the midpoint method against the step."


def _key(c, x, y, entries, dy: float = 0.42):
    """A key in the units of the drawing: one row for each (shape, color, dash, words) from (x, y) down. A row
    with a dash draws a short line; a row with a shape draws a mark."""
    for i, (shape, color, dash, words) in enumerate(entries):
        yy = y - i * dy
        if dash:
            c.path([(x, yy), (x + 0.5, yy)], color=color, width=style.CURVE if shape is None else 0.6, dash=dash)
        if shape:
            mark(c, (x + 0.25, yy), shape, color)
        c.text((x + 0.65, yy), words, pos="right")


@figure("m1-03-force-of-t", size=(FULL, 1.9), panels=3, ratios=(0.55, 1, 1), share=False, alt=ALT_FT)
def force_of_t(a, b, c):
    """M1, Chapter 3, fig:force-of-t. m = 0.45 kg, F = F0 exp(-t/tau), F0 = 2000 N, tau = 5.0 ms:
    v = (F0 tau/m)(1 - exp(-t/tau)), 22.2 m/s at the end, 14.0 m/s at t = tau."""
    v_tau = KICK_V * (1 - np.exp(-1))
    assert abs(v_tau - 14.05) < 0.01 and abs(KICK_M * 9.81 - 4.41) < 0.01
    fbd(a, (0, 0), [((1.3, 0), r"\mathbf{F}", "above")])
    a.text((0.65, -0.3), "foot on ball", pos="below")
    a.view(-0.4, 1.9, -1.0, 1.0)
    a.caption = "free-body diagram"
    t = np.linspace(0, 30, 300)  # ms
    f = Frame(b, (0, 31), (0, 2200), (0, 0, 5.4, 3.4))
    f.axes(xlabel=r"t\,(\mathrm{ms})", ylabel=r"F\,(\mathrm{N})", xticks=[5, 10, 20, 30],
           xticklabels=[r"\tau", "10", "20", "30"], yticks=[500, 1000, 1500, 2000])
    f.curve(t, KICK_F0 * np.exp(-t / (1000 * KICK_TAU)))
    b.caption = "force"
    g = Frame(c, (0, 31), (0, 25), (0, 0, 5.4, 3.4))
    g.axes(xlabel=r"t\,(\mathrm{ms})", ylabel=r"v\,(\mathrm{m/s})", xticks=[5, 10, 20, 30],
           xticklabels=[r"\tau", "10", "20", "30"], yticks=[5, 10, 15, 20])
    g.hline(KICK_V, color="muted", width=style.CTRL, dash="dashed")
    g.curve(t, KICK_V * (1 - np.exp(-t / (1000 * KICK_TAU))))
    g.mark(5, v_tau, color="accent")
    c.label(g(24, KICK_V), r"22.2\ \mathrm{m/s}", pos="above")
    c.label(g(5, v_tau), r"14.0\ \mathrm{m/s}", pos="right")
    c.caption = "velocity"


@figure("m1-03-force-of-v", size=(WIDE, 2.4), alt=ALT_FV)
def force_of_v(c):
    """M1, Chapter 3, fig:force-of-v. F0/m = 10 N/kg; tau = 0.5, 1.0, 2.0 s; v_t = 5, 10, 20 m/s."""
    a0 = 10.0
    f = Frame(c, (0, 8.4), (0, 23), (0, 0, 8.4, 4.4))
    f.axes(xlabel=r"t\,(\mathrm{s})", ylabel=r"v\,(\mathrm{m/s})", xticks=range(1, 9), yticks=[5, 10, 15, 20])
    t = np.linspace(0, 8, 300)
    f.curve([0, 2.0], [0, 20.0], color="muted", width=style.CTRL, dash="dotted")
    c.text(f(0.25, 20.8), r"slope $F_0/m$", pos="above right", color="muted")
    for k, (tau, name) in enumerate(((0.5, r"\tau = 0.5\ \mathrm{s}"), (1.0, r"\tau = 1.0\ \mathrm{s}"),
                                     (2.0, r"\tau = 2.0\ \mathrm{s}"))):
        vt = a0 * tau
        color = f"series{k + 1}"
        f.hline(vt, color="muted", width=style.CTRL, dash="dashed")
        f.curve(t, vt * (1 - np.exp(-t / tau)), color=color, dash=style.SERIES_DASH[k])
        f.mark(tau, vt, color=color)
        c.label(f(8.0, vt), name, pos="above left", color=color)


@figure("m1-03-sprinter-model", size=(WIDE, 3.2), alt=ALT_SPRINT)
def sprinter_model(c):
    """M1, Chapter 3, fig:sprinter-model. The fit of _m1_03.fit_sprinter: vmax = 12.21 m/s, tau = 1.24 s, with
    the times after the reaction time and their uncertainty of 0.02 s."""
    t = BOLT_T - BOLT_RT
    assert abs(SPRINT_VMAX - 12.21) < 0.005 and abs(SPRINT_TAU - 1.24) < 0.005
    assert np.max(np.abs(SPRINT_RES)) < 0.045
    f = Frame(c, (0, 10.2), (0, 105), (0, 2.6, 8.4, 6.4))
    f.axes(xlabel="", ylabel=r"x\,(\mathrm{m})", xticks=range(1, 11), xticklabels=[""] * 10,
           yticks=[20, 40, 60, 80, 100])
    tt = np.linspace(0, 9.8, 300)
    f.curve(tt, sprint_x(tt, SPRINT_VMAX, SPRINT_TAU))
    for ti, d in zip(t, BOLT_D):
        f.errbar(ti, d, sx=BOLT_U)
        f.mark(ti, d)
    _key(c, 0.3, 5.9, [(None, "accent", "solid", "sprinter model"), ("o", "ink", "", "Bolt, Berlin 2009")])
    c.label(f(10.2, 3), "(a)", pos="above left", math=False)
    g = Frame(c, (0, 10.2), (-0.05, 0.05), (0, 0, 8.4, 1.7))
    g.axes(xlabel=r"t\,(\mathrm{s})", ylabel=r"\text{residual}\,(\mathrm{s})", xticks=range(1, 11),
           yticks=[-0.04, 0.0, 0.04], over=0.3)
    g.hline(0.0, color="muted", width=style.CTRL)
    for ti, r in zip(t, SPRINT_RES):
        g.errbar(ti, r, sy=BOLT_U)
        g.mark(ti, r)
    c.label(g(10.2, -0.05), "(b)", pos="above left", math=False)


@figure("m1-03-sprinter-force", size=(FULL, 2.2), panels=2, ratios=(0.6, 1), share=False, alt=ALT_SFORCE)
def sprinter_force(a, b):
    """M1, Chapter 3, fig:sprinter-force. F_net/m = (vmax/tau) exp(-t/tau): 9.88 N/kg at the start, half after
    tau ln 2 = 0.86 s."""
    a0 = SPRINT_VMAX / SPRINT_TAU
    th = SPRINT_TAU * np.log(2)
    assert abs(a0 - 9.88) < 0.01 and abs(th - 0.857) < 0.001
    fbd(a, (0, 0), [((0, -1.0), r"\mathbf{F}_g", "right"), ((0.35, 1.0), r"\mathbf{F}_\mathrm{ground}", "right"),
                    ((-0.35, 0), r"\mathbf{F}_D", "left")])
    a.view(-1.2, 1.6, -1.25, 1.25)
    a.caption = "free-body diagram"
    f = Frame(b, (0, 6.3), (0, 11), (0, 0, 7.0, 3.6))
    f.axes(xlabel=r"t\,(\mathrm{s})", ylabel=r"F_\text{net}/m\,(\mathrm{N/kg})", xticks=range(1, 7),
           yticks=[2, 4, 6, 8, 10])
    t = np.linspace(0, 6, 300)
    f.vline(th, color="muted", width=style.CTRL, dash="dashed")
    f.curve(t, a0 * np.exp(-t / SPRINT_TAU))
    f.mark(th, a0 / 2, color="accent")
    b.label(f(th + 0.2, a0 / 2 + 1.0), r"t = \tau \ln 2", pos="right")
    b.caption = "net force of the model"


@figure("m1-03-euler-steps", size=(WIDE, 2.4), alt=ALT_EULER)
def euler_steps(c):
    """M1, Chapter 3, fig:euler-steps. F/m = 10 - v from rest; v = 10(1 - exp(-t))."""
    def exact(t):
        return 10 * (1 - np.exp(-np.asarray(t)))

    te5, _, ve5 = euler(runner, 0.5, 6)
    te1, _, ve1 = euler(runner, 0.1, 30)
    tm5, _, vm5 = midpoint(runner, 0.5, 6)
    assert abs(ve1[1] - 1.0) < 1e-12 and abs(ve1[3] - 2.71) < 1e-12
    err_e1 = np.max(np.abs(ve1 - exact(te1)))
    err_m5 = np.max(np.abs(vm5 - exact(tm5)))
    assert abs(err_e1 - 0.192) < 1e-3 and abs(err_m5 - 0.227) < 1e-3 and np.all(ve5[1:] > exact(te5[1:]))
    f = Frame(c, (0, 3.2), (0, 11), (0, 0, 8.4, 4.4))
    f.axes(xlabel=r"t\,(\mathrm{s})", ylabel=r"v\,(\mathrm{m/s})", xticks=[0.5, 1, 1.5, 2, 2.5, 3],
           yticks=[2, 4, 6, 8, 10], nd=1)
    t = np.linspace(0, 3, 300)
    f.curve(t, exact(t), color="ink")
    f.curve(te5, ve5, color="series1", width=0.6)
    for ti, vi in zip(te5, ve5):
        f.mark(ti, vi, "o", color="series1")
    for ti, vi in zip(te1, ve1):
        f.mark(ti, vi, "s", color="series2", s=0.06)
    for ti, vi in zip(tm5, vm5):
        f.mark(ti, vi, "^", color="series3")
    _key(c, 4.6, 2.2, [(None, "ink", "solid", "exact"), ("o", "series1", "solid", r"Euler, $\Delta t = 0.5$ s"),
                       ("s", "series2", "", r"Euler, $\Delta t = 0.1$ s"), ("^", "series3", "", r"midpoint, $\Delta t = 0.5$ s")])


@figure("m1-03-euler-error", size=(WIDE, 2.4), alt=ALT_EERR)
def euler_error(c):
    """M1, Chapter 3, fig:euler-error. The error of v at t = 2 s; Euler halves with h, midpoint quarters."""
    hs = np.array([0.4, 0.2, 0.1, 0.05, 0.025, 0.0125])
    ve = 10 * (1 - np.exp(-2.0))
    ee, em = [], []
    for h in hs:
        n = int(round(2.0 / h))
        ee.append(abs(euler(runner, h, n)[2][-1] - ve))
        em.append(abs(midpoint(runner, h, n)[2][-1] - ve))
    ee, em = np.array(ee), np.array(em)
    assert abs(ee[2] - 0.1376) < 1e-3 and abs(em[2] - 0.00487) < 1e-4
    assert np.all(np.abs(ee[:-1] / ee[1:] - 2) < 0.1) and np.all(np.abs(em[2:-1] / em[3:] - 4) < 0.2)
    assert ee.max() < 1 and em.min() > 1e-5
    ms = 1000 * hs
    f = Frame(c, (8, 600), (1e-5, 1), (0, 0, 7.6, 4.4), logx=True, logy=True)
    f.axes(xlabel=r"\Delta t\,(\mathrm{ms})", ylabel=r"\text{error of}\ v\ \text{at}\ 2\ \mathrm{s}\,(\mathrm{m/s})",
           xticks=[10, 30, 100, 300], xticklabels=["10", "30", "100", "300"],
           yticks=[10.0**k for k in range(-5, 1)], yticklabels=[f"10^{{{k}}}" if k else "1" for k in range(-5, 1)])
    gh = hs[2:]  # the guides of slope 1 and 2, from 12.5 ms to 100 ms
    f.curve(1000 * gh, 0.3 * gh, color="muted", width=style.CONSTR)
    f.curve(1000 * gh, 0.1 * gh**2, color="muted", width=style.CONSTR)
    c.text(f(32, 0.3 * 0.032), "slope 1", pos="below right", color="muted")
    c.text(f(32, 0.1 * 0.032**2), "slope 2", pos="below right", color="muted")
    f.curve(ms, ee, color="series1", width=style.VECTOR)
    f.curve(ms, em, color="series3", width=style.VECTOR, dash="dashed")
    for x, y1, y2 in zip(ms, ee, em):
        f.mark(x, y1, "o", color="series1")
        f.mark(x, y2, "^", color="series3")
    c.text(f(450, ee[0]), "Euler", pos="right", color="series1")
    c.text(f(450, em[0]), "midpoint", pos="right", color="series3")
