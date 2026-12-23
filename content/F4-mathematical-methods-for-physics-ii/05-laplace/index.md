---
title: The Laplace transform
---

Close a switch that puts \qty{5.0}{V} across a resistor, a coil and a capacitor in series (@fig:lpl-opening). The voltage on the capacitor does not climb straight to \qty{5.0}{V}. It overshoots to \qty{6.75}{V} after about a millisecond, swings back below, and rings at \qty{477}{Hz} until it settles. How can one formula give the whole of this, the start, the ring and the end? This chapter finds it with algebra instead of calculus, and reads it from two points of a plane.

::: figure fig:lpl-opening {fig=f4-05-opening width=1}
(a) A source of \qty{5.0}{V}, a switch that closes at $t = 0$, and $R = \qty{200}{\Omega}$, $L = \qty{100}{mH}$ and $C = \qty{1.0}{\mu F}$ in series. (b) The voltage $v_C$ on the capacitor, at rest before the switch closes. It peaks at \qty{6.75}{V} at \qty{1.05}{ms} and rings round \qty{5}{V} (dashed). (c) The two poles of its transform, at $-1000 \pm 3000i$ per second. The distance to the left of the vertical axis is the rate of decay, and the height is the angular frequency of the ring.
:::

Why care about one circuit? Its equation has a second derivative, a first derivative and the unknown, all with constant coefficients. The same equation describes a mass on a spring with drag, a car on its springs and the needle of a meter. An equation with the first derivative and no second describes a thermometer dipped in hot water and a capacitor charging through a resistor. In each case F3 solved the equation by guessing $e^{st}$, then fitted the constants to the starting values. The Laplace transform (math3:N4) does both steps at once. It turns the equation, starting values and all, into the algebra of one fraction in a new variable $s$.

That fraction says more than its formula. Its denominator vanishes at a few points of the complex $s$ plane, its poles. Each pole is a part of the motion. A point on the real axis is a decay, and a pair above and below the axis is a ring. A pole on the left side of the plane dies out, and a pole on the right side grows. So the two crosses in @fig:lpl-opening hold the rate of decay and the frequency of the ring. Engineers design a circuit or a control loop by moving its poles.

The chapter first defines the transform as an area under the signal, weighted by $e^{-st}$, and builds a table of transforms (@sec:lpl-transform). A derivative becomes a product by $s$, with the starting value as an extra term, so a differential equation becomes algebra (@sec:lpl-derivatives). Partial fractions take the answer back to time, one pole at a time (@sec:lpl-partial-fractions). The ratio of output to input of a system at rest is its transfer function, whose poles decide whether the system is stable (@sec:lpl-transfer). The second half of the chapter treats delays and pulses and the circuit in the $s$ plane. It ends with the ring of a real circuit, measured with an Arduino.

Math 3.0 gives the proofs. The transform and its use for linear equations are in math3:N4, and its link to the Fourier transform is in math3:N8. Here each rule comes with a circuit or a curve that obeys it, and each method ends with a number that you can check.

## Goals

After this chapter you can:

- compute the Laplace transforms of the functions of physics, say where each one exists, and use a table;
- turn a linear differential equation with constant coefficients and its starting values into algebra, and invert the answer by partial fractions;
- read the transfer function of a system: its poles as its modes, its stability, its impulse response and its step response;
- use the shift rules and the convolution rule for delayed and pulsed inputs;
- write a circuit in the $s$ plane and find its step response for the three kinds of damping;
- measure the step response of an RLC circuit with an Arduino and compare it with the transform.

## Are you ready?

This chapter builds on five earlier tools. The equation of an RC circuit comes from F3, Chapter 12, and the roots of a second order equation from F3, Chapter 13. Integration by parts comes from F3, Chapter 3. Residues come from Chapter 2 and the transform of a decay from Chapter 3. Try the questions. If an answer is wrong, read the part that the question names.

::: check chk:lpl-ready
1. A capacitor of \qty{1.0}{\mu F} charges through \qty{10}{k\Omega} from \qty{0}{V} towards \qty{5.0}{V}. What is the time constant, and what is the voltage after one time constant? (F3, Chapter 12, Linear equations)
2. Find the roots of the characteristic equation of $\ddot{x} + 2\dot{x} + 10x = 0$. What motion do they describe? (F3, Chapter 13, Constant coefficients)
3. Compute $\int_0^\infty t\,e^{-2t}\,\mathrm{d}t$ by parts. (F3, Chapter 3, Substitution and parts)
4. What is the residue of $1/\bigl((z + 1)(z + 3)\bigr)$ at $z = -1$? (Chapter 2, Poles and residues)
5. What is the Fourier transform of $f(t) = e^{-\gamma t}$ for $t > 0$ and $f(t) = 0$ for $t < 0$? (Chapter 3, Pulses and lines)
:::

## Predict

::: figure fig:lpl-predict {fig=f4-05-predict width=1}
(a) Three pairs of poles, in units of $\mathrm{ms^{-1}}$, all at the same distance $\sqrt{10}$ from the origin. A sits at $-1 \pm 3i$, B at $-3 \pm i$ and C at $-0.25 \pm 3.15i$. (b) The step responses of the three systems, each of which settles at $1$, drawn in a shuffled order as curves 1, 2 and 3.
:::

Before you read on, write down your answer to this question about @fig:lpl-predict. Which pair of poles gives which curve? What feature of a pair sets how far its curve overshoots, and what sets how long it rings? @exr:lpl-predict-check answers both questions.
