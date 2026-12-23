---
title: Circuits in the s plane
---

Why write a differential equation for every circuit? @sec:lpl-derivatives did so for the RLC loop, and only then transformed it. The transform can come first. Each part then obeys a rule as plain as Ohm's law, and the circuit becomes algebra that can be read off the diagram.

## Impedance

Transform the law of each part at rest, and write $V$ and $I$ for the transforms of its voltage and its current. A resistor has $V = R\,I$. In a coil the voltage is $L$ times the rate of change of the current, so $V = sL\,I$ by @eq:lpl-derivative. In a capacitor the current is $C$ times the rate of change of the voltage, so $I = sC\,V$. In each case $V = Z(s)\,I$, with the **impedance**
$$ Z_R = R , \qquad Z_L = sL , \qquad Z_C = \frac{1}{sC} . $$ {#eq:lpl-impedance}
Impedances add in series, and they combine as $1/Z = 1/Z_1 + 1/Z_2$ in parallel, as resistances do. On the axis $s = i\omega$ they are the complex impedances $i\omega L$ and $1/(i\omega C)$ of a steady drive in E1.

A part that does not start at rest carries its start as a source. For a capacitor charged to $v_0$, @eq:lpl-derivative gives $I = sC\,V - C\,v_0$, so $V = I/(sC) + v_0/s$. The charged capacitor is the impedance $1/(sC)$ in series with a step source $v_0/s$, as in panel (c) of @fig:lpl-impedance. In the same way, a coil with the starting current $i_0$ is $sL$ in series with a source $L\,i_0$. This kick keeps the current going.

::: figure fig:lpl-impedance {fig=f4-05-impedance width=1}
The circuit of the opening in time and in $s$. (a) In time, a source $x(t)$ drives the resistor, the coil and the capacitor in series. (b) In $s$, each part is an impedance: $R$, $sL$ and $1/(sC)$. The capacitor takes the share $V_C(s)$ of $X(s)$. (c) A capacitor charged to $v_0$ is $1/(sC)$ in series with the source $v_0/s$.
:::

## The divider

In the loop of the opening the source drives the current $I = X/\bigl(R + sL + 1/(sC)\bigr)$ through three impedances in series. The capacitor takes its share, as in a divider of resistors:
$$ H_C(s) = \frac{V_C}{X} = \frac{1/(sC)}{R + sL + 1/(sC)} = \frac{1}{LC\,s^2 + RC\,s + 1} . $$
This is @eq:lpl-transfer-rlc, found with no differential equation. Its poles are the roots of $s^2 + 2\alpha s + \omega_0^2 = 0$, with $\alpha = R/2L$ and $\omega_0 = 1/\sqrt{LC}$ as in @eq:lpl-rlc:
$$ p_\pm = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2} . $$ {#eq:lpl-rlc-poles}

::: example ex:lpl-rlc-current (The current after the switch)
Close the switch of the opening on \qty{5.0}{V}, with \qty{200}{\Omega}, \qty{100}{mH} and \qty{1.0}{\mu F} at rest. Find the current $I(t)$ and its peak.

*Estimate.* At the start the coil holds the current at zero. At the end the full capacitor blocks it. In between, the coil and the capacitor trade energy, and $\sqrt{L/C} = \qty{316}{\Omega}$ sets the scale of the current. So expect a peak below $\qty{5}{V}/\qty{316}{\Omega} = \qty{16}{mA}$.

*Solution.* The step source is $V_0/s$, and the loop has the impedance $R + sL + 1/(sC)$. So
$$ I(s) = \frac{V_0/s}{R + sL + 1/(sC)} = \frac{V_0 C}{LC\,s^2 + RC\,s + 1} = \frac{V_0/L}{(s + \alpha)^2 + \omega_\mathrm{d}^2} . $$
The table row for $\sin\omega_\mathrm{d}t$ with the shift @eq:lpl-s-shift gives
$$ I(t) = \frac{V_0}{L\,\omega_\mathrm{d}}\,e^{-\alpha t}\sin\omega_\mathrm{d}t , $$
with $V_0/(L\omega_\mathrm{d}) = 5/(0.100 \times 3000) = \qty{16.667}{mA}$. The slope vanishes where $\tan\omega_\mathrm{d}t = \omega_\mathrm{d}/\alpha = 3$, at $t = \arctan(3)/\omega_\mathrm{d} = \qty{0.41635}{ms}$. There $I = 16.667 \times e^{-0.41635} \times 0.94868 = \qty{10.427}{mA}$.

*Check.* The peak lies below the estimate of \qty{16}{mA}. By the initial value rule @eq:lpl-final-value, $I(0^+) = \lim s\,I(s) = 0$, so the current starts at zero, as the coil demands. The resistor then carries $\qty{200}{\Omega} \times \qty{10.427}{mA} = \qty{2.0854}{V}$, the peak of @fig:lpl-step.
:::

## Three kinds of damping

What happens to the ring as $R$ grows? The poles @eq:lpl-rlc-poles answer. Their product is $\omega_0^2$, which does not depend on $R$, and their sum is $-2\alpha = -R/L$. The **critical resistance**
$$ R_\mathrm{c} = 2\sqrt{\frac{L}{C}} $$ {#eq:lpl-critical}
makes $\alpha = \omega_0$ and splits the behaviour in three.

- For $R < R_\mathrm{c}$ the poles are a complex pair $-\alpha \pm i\omega_\mathrm{d}$, with $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \alpha^2}$. Their distance from $0$ is $\sqrt{\alpha^2 + \omega_\mathrm{d}^2} = \omega_0$, so they lie on the circle of the radius $\omega_0$. The step overshoots and rings, as in @ex:lpl-rlc-step. The circuit is **underdamped**.
- At $R = R_\mathrm{c}$ the poles meet at $-\omega_0$ as a double pole. The step is $V_0\bigl[1 - (1 + \omega_0 t)\,e^{-\omega_0 t}\bigr]$, which rises to $V_0$ without passing it. The circuit is **critically damped**.
- For $R > R_\mathrm{c}$ the poles are real and their product stays $\omega_0^2$. One moves towards $0$ and the other towards $-\infty$. The slow pole near $0$ makes the step creep up. The circuit is **overdamped**.

For the circuit of the opening, $R_\mathrm{c} = 2\sqrt{0.100/(1.0 \times 10^{-6})} = \qty{632.46}{\Omega}$ and $\omega_0 = \qty{3162.3}{s^{-1}}$. At $R = 0$ the poles sit at $\pm i\omega_0$ on the axis, and the loop rings for ever. @fig:lpl-damping follows the poles as $R$ grows to \qty{1500}{\Omega}, where they reach \qty{-699}{s^{-1}} and \qty{-14301}{s^{-1}}. This path of the poles is the **root locus**. The steps at \qty{200}{\Omega}, \qty{632}{\Omega} and \qty{2000}{\Omega} in @exr:lpl-critical show the three kinds side by side.

E1 measures the damping by the quality factor $Q = \omega_0/2\alpha$. The circuit of the opening has $Q = 1.58$, and the critical circuit has $Q = \tfrac{1}{2}$. A high $Q$ puts the poles close to the imaginary axis, where they ring for many periods.

::: figure fig:lpl-damping {fig=f4-05-damping width=1 interactive=damping}
The poles of the circuit of the opening as $R$ changes, with $L = \qty{100}{mH}$ and $C = \qty{1.0}{\mu F}$. (a) The $s$ plane in units of \qty{1000}{s^{-1}}. As $R$ grows from $0$, the poles move from $\pm i\omega_0$ along the circle of the radius $\omega_0 = \qty{3162.3}{s^{-1}}$ (dashed). They meet at $-\omega_0$ (dot) when $R = R_\mathrm{c} = \qty{632.46}{\Omega}$, and then split along the real axis (solid). The crosses mark $R = \qty{200}{\Omega}$. (b) The step of \qty{5.0}{V} at \qty{200}{\Omega} (accent), at $R_\mathrm{c}$ (solid) and at \qty{1500}{\Omega} (dotted), with the level of \qty{5}{V} (dashed). In the moving figure, the slider sets $R$: the poles move round the circle, meet on the real axis at $R = R_\mathrm{c}$, and the step response follows.
:::

::: check chk:lpl-circuits
1. Find the impedance of a coil of \qty{10}{mH} in series with a capacitor of \qty{1.0}{\mu F}. For which $s$ is it zero?
2. Keep $L = \qty{100}{mH}$ and $C = \qty{1.0}{\mu F}$, and set $R = \qty{1000}{\Omega}$. Find the poles. Which kind of damping is this?
3. Why do complex poles of the series RLC circuit always lie at the distance $\omega_0$ from $0$?
:::
