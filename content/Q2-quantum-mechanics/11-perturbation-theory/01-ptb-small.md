---
title: A small change
---

How many problems of quantum mechanics can you solve on paper? You have met the box, the spring, the turning molecule and the hydrogen atom. The list goes on for a few more lines, and then it ends. But a real well never has a perfectly flat floor, and a real spring is never a perfect parabola. So let us take a problem that is almost one of the easy ones, and see how far a guess can take us.

## A step in the floor

An electron is in a box of the length $L$. In the left half the floor is flat, with the potential energy zero. In the right half it lies higher by a small step $V$, @fig:ptb-step. What are the levels now?

Try a guess first. In the box without a step every state has a density that looks the same from both ends. So the electron is in the right half in 50 of 100 measurements. There it has the extra energy $V$. In the mean this makes $\frac12V$. The guess is therefore
$$ E_n \approx n^2E_1 + \tfrac12V , \qquad E_1 = \frac{h^2}{8m_\mathrm{e}L^2} . $$ {#eq:ptb-guess}
All levels go up by the same amount.

::: figure fig:ptb-step {fig=q2-11-step width=1}
A box with a step of $V = \qty{1.0}{eV}$ in its right half. (a) The exact levels (black) and the levels of the box without a step (grey). (b) The density of the lowest state with the step (red) and without it (grey). The electron moves over to the lower side.
:::

This problem can also be solved exactly, so we can test the guess. On the left the state is a wave $\sin kx$ that starts at the left wall. On the right it is a wave $\sin q(L - x)$ that starts at the right wall. The wave numbers follow from the kinetic energy on each side:
$$ \frac{\hbar^2k^2}{2m_\mathrm{e}} = E , \qquad \frac{\hbar^2q^2}{2m_\mathrm{e}} = E - V . $$
At the step the two pieces must meet with the same height and the same slope. Divide the slope by the height on both sides, and the unknown factors drop out:
$$ k\cot\tfrac12kL = -q\cot\tfrac12qL . $$ {#eq:ptb-exact-step}
A computer finds the energies that satisfy this equation in no time.

::: example ex:ptb-step (Guess against exact)
A box has the length $\qty{1.00}{nm}$, so $E_1 = \qty{0.3760}{eV}$. The step has the height $V = \qty{0.20}{eV}$. Compare the guess with the exact levels.

*The guess.* Add $\qty{0.10}{eV}$ to each level of the box. This gives 0.4760, 1.6041 and $\qty{3.4843}{eV}$ for $n = 1$, 2 and 3.

*Exact.* The solutions of @eq:ptb-exact-step are 0.4694, 1.6091 and $\qty{3.4835}{eV}$.

*Compare.* The errors are $+6.6$, $-5.0$ and $+\qty{0.7}{meV}$. The guess finds the shift of the lowest level to 7 percent and the shift of the third to 1 percent. It took one line of work.

*Read it.* The guess is not perfect, and its errors have different signs. The lowest level lies below the guess, the second one above it.
:::

## Where the error comes from

The guess has a weak point. It uses the density of the *old* box. But with the step the electron can save energy, if it is a little more often on the left. The state adjusts itself, and the lowest level comes out lower than the guess. In @fig:ptb-step (b) the step is higher, and you can see the change with your eye. In this case the electron is on the left in 77 of 100 measurements.

::: figure fig:ptb-step-error {fig=q2-11-step-error width=1}
The lowest level of the box with a step, against the height $V$ of the step. Both are measured in units of $E_1$. Black: exact. Dashed: the guess of @eq:ptb-guess. Red: the guess with the correction that you will find in @sec:ptb-second.
:::

@fig:ptb-step-error shows how the error grows. At first the exact curve follows the straight line so closely that you cannot tell them apart. Then it bends away, first a little and then more and more. Doubling a small $V$ doubles the shift, but it makes the error four times as large. This is typical. The shift goes with $V$, and the first error goes with $V^2$. So the guess has an error that disappears *faster* than the shift itself.

For a high step the guess fails completely. Let $V$ grow without limit. The guess grows with it. But the electron can stay in the left half. There it has a box of its own with half the length, and the lowest level is $4E_1$. So the exact level can never rise above $4E_1$.

## Small compared with what?

When is a term small? You may think of the ratio of the term to the energy of the level. This is not the right comparison. Lift the whole floor by $\qty{1000}{eV}$, and nothing happens to the states. All levels go up by exactly $\qty{1000}{eV}$, and the guess is perfect. The term is huge, and the method does not mind.

What counts is how much the *state* changes. To change its shape, the electron has to take in a part of other states. The next state lies higher by $3E_1$, and it costs energy to use it. If the step is much lower than $3E_1$, the change does not pay, and the old state survives almost untouched. So the term must be small compared with the *distance to the other levels*. In @ex:ptb-step this distance was $\qty{1.13}{eV}$, and the step had $\qty{0.20}{eV}$.

This gives the plan for the whole chapter. Split the energy operator into two parts:
$$ \hat{H} = \hat{H}_0 + \hat{H}' . $$ {#eq:ptb-split}
The first part $\hat{H}_0$ belongs to a problem that you have solved. You know all its levels $E_n^{(0)}$ and all its states. The second part $\hat{H}'$ is what was left out, and it is small. We call it the small term. Here it is a step in the floor. Later it will be a spring that is not perfect, an electric field, or the speed of an electron.

::: check chk:ptb-small
1. In a box with a step the guess gives the same shift for all levels. For which kind of small term would the shifts differ?
2. A box is $\qty{10}{nm}$ long. Is a step of $\qty{0.05}{eV}$ in its floor a small term for the lowest level?
3. The step stays the same, and the box becomes shorter. Does the guess get better or worse?
:::
