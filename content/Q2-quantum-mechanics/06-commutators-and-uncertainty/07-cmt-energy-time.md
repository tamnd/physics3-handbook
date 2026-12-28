---
title: Energy and time
---

Q1 had a second relation beside the one for place and momentum. It has the energy and a time in it, and it looks the same: $\Delta E\,\Delta t \ge \hbar/2$ (@eq:wpk-energy-time). But something is odd about it. $\Delta E$ is the spread of an observable. What is the spread of the time?

## Time is not an observable

Ask a particle for its place, and it gives you an answer that differs from run to run. Ask it for its energy, and the same happens. But you do not ask the particle for the time. You read the time from a clock on the wall, and the clock has nothing to do with the state of the particle. In the Schrödinger equation $t$ is a plain number, not an operator.

Could there be an operator for the time after all? Suppose that $\hat{T}$ had the commutator $i\hbar$ with the energy, up to the sign. Then the story of Section 2 would repeat itself. The momentum has this commutator with the place, and it can move a wave to any other place (@eq:cmt-small-move). In the same way $\hat{T}$ could move a state to any other energy, as far down as you like. But every atom has a lowest energy. So there is no such operator, as Wolfgang Pauli noted in 1933. This means that the relation for energy and time needs another reason and another meaning.

## A time that belongs to the state

A state with one sharp energy does not change at all. Its hand turns, but every probability stays. For something to happen you need at least two energies, so you need a spread $\Delta E$. The larger it is, the faster things can happen. In 1945 Leonid Mandelstam and Igor Tamm made this exact [@mandelstam1945].

::: derivation der:cmt-energy-time (How fast can a state change?)
Take any observable $A$ as a clock, for example the place of a hand. Put $\hat{H}$ and $\hat{A}$ into the theorem of Section 4:
$$ \Delta E\,\Delta A \ge \frac12\,\bigl|\langle[\hat{H}, \hat{A}]\rangle\bigr| . $$
By @eq:cmt-rate the mean value on the right is the pace of $\langle A\rangle$, times $\hbar$ and up to a factor of size 1. So
$$ \Delta E\,\Delta A \ge \frac{\hbar}{2}\,\Bigl|\frac{\mathrm{d}\langle A\rangle}{\mathrm{d}t}\Bigr| . $$
Divide by the pace.
:::

The spread divided by the pace is a time. It tells how long the mean value takes to move by one spread. Before this time is over, you can hardly tell that anything has happened. Call it $t_A$. Then
$$ \Delta E\;t_A \ge \frac{\hbar}{2} , \qquad t_A = \frac{\Delta A}{\lvert\mathrm{d}\langle A\rangle/\mathrm{d}t\rvert} . $$ {#eq:cmt-energy-time}
This is the relation of energy and time, with a clear meaning of both sides. $\Delta E$ is the spread of the energy, and it never changes, because the energy is conserved. The time $t_A$ belongs to the quantity that you watch. Each quantity has its own, and all of them obey the same limit.

::: example ex:cmt-ammonia (The nitrogen atom as a clock)
In ammonia the nitrogen atom starts above the three hydrogen atoms. After $\qty{20.9}{ps}$ it is below (@eq:brk-above). How large is $\Delta E$, and how long does the mean place take to move by one spread?

*Energy.* The start is an equal sum of two levels with the distance $\Delta$. Each value lies $\Delta/2$ from the mean. So $\Delta E = \Delta/2$.

*Clock.* Let $A$ be $+1$ above and $-1$ below. Its mean is $P_\mathrm{a} - (1 - P_\mathrm{a}) = \cos(\Delta t/\hbar)$. The square of $A$ is always 1, so $\Delta A = \sqrt{1 - \cos^2(\Delta t/\hbar)} = \lvert\sin(\Delta t/\hbar)\rvert$.

*Pace.* The derivative of the mean has the size $(\Delta/\hbar)\,\lvert\sin(\Delta t/\hbar)\rvert$. Divide, and the sine cancels: $t_A = \hbar/\Delta$. Since $\qty{20.9}{ps}$ is $\pi\hbar/\Delta$, this is $\qty{6.65}{ps}$.

*Product.* $\Delta E \cdot t_A = \frac12\Delta \cdot \hbar/\Delta = \hbar/2$. The molecule changes as fast as its spread of energy allows, at every moment, @fig:cmt-needs-time (a).
:::

::: figure fig:cmt-needs-time {fig=q2-06-needs-time width=1}
Change needs a spread of energy. (a) The mean place of the nitrogen atom, with a band of one spread up and down. The slope is steepest where the band is widest. (b) The probability that a state is still the same as at the start, for three states with equal $\Delta E$: two equal levels (thin), two unequal levels (thick) and many levels (dotted). None of them falls below the dashed curve.
:::

## Lifetime and width

An excited atom decays. The probability that it is still excited falls as $e^{-t/\tau}$, where $\tau$ is the lifetime. What does its light look like? The amplitude falls as $e^{-t/2\tau}$ and turns at the same time. Split this into waves with sharp energies, as in Q1. The probability of the energies has the shape
$$ P(E) \propto \frac{1}{(E - E_0)^2 + (\Gamma/2)^2} , \qquad \Gamma = \frac{\hbar}{\tau} . $$ {#eq:cmt-line}
$\Gamma$ is the full width at half height, @fig:cmt-line. Q1 found it in @eq:wpk-linewidth.

::: example ex:cmt-lifetime (The first line of hydrogen)
The second level of hydrogen with one unit of angular momentum lives for $\tau = \qty{1.6}{ns}$ [@kramida2026]. Then the atom emits ultraviolet light of $\qty{10.2}{eV}$. How sharp is the line?

*Width.* $\Gamma = \hbar/\tau = \qty{6.58e-16}{eV.s}/\qty{1.6e-9}{s} = \qty{4.1e-7}{eV}$.

*Frequency.* As a frequency it is $\Gamma/h = 1/(2\pi\tau) = \qty{99}{MHz}$.

*Compare.* The line is $4.1 \times 10^{-7}/10.2 = 4 \times 10^{-8}$ of its energy wide. In a gas at room temperature the atoms fly about, and this makes the line 300 times wider. You can cool the gas. But no cooling and no instrument can bring the line below its own width, for this width belongs to the atom.
:::

::: figure fig:cmt-line {fig=q2-06-line width=1}
A lifetime and its width. (a) The part of the atoms that are still excited, for a long and for a short lifetime. (b) The lines that belong to them, drawn with equal height. Half the lifetime means twice the width.
:::

Look at $\Gamma\tau = \hbar$. It has an equals sign, and it has $\hbar$ in place of $\hbar/2$. So it is not @eq:cmt-energy-time. The two use different widths. The sides of the line in @fig:cmt-line (b) fall as $1/(E - E_0)^2$ only. Multiply by the square, add up, and the sum has no end: the standard deviation is infinite. You met this trap at the slit. There too the width at half height was finite and useful, and $\Delta p$ was not.

## What the relation does not say

Three sentences are often read into it, and none of them follows.

- *"The energy is not conserved for a short time."* It is conserved at all times. A state can have a spread of energies, but this spread stays the same from the first moment on.
- *"To measure an energy you need a long time."* Often you do, because many methods let the system act as its own clock. But $t_A$ is not the duration of a measurement.
- *"Energy and time do not commute."* There is nothing to commute, for the time has no operator.

So before you use the relation, ask two questions. Of what is $\Delta E$ the spread? And which quantity is the clock?

::: check chk:cmt-energy-time
1. A state has only one energy. How large is $t_A$ for any quantity that you watch?
2. The energies of a state have the spread $\qty{1.0}{eV}$. What is the shortest time in which a mean value can move by one spread?
3. A nucleus lives twice as long as another one. Compare the widths of their lines.
:::
