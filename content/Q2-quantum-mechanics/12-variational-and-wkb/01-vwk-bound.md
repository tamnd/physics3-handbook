---
title: No guess is too low
---

Somebody shows you a wave function for helium. It is complicated, and the calculation with it took weeks. The mean energy comes out as $-\qty{80}{eV}$. You need no time at all to answer: there is a mistake in it. How can you know this without looking at a single line?

## A mean value of levels

Take any wave function $\phi$ that the particle could have. It does not have to be a solution of anything. Chapter 2 showed what happens when you measure its energy. Each measurement gives one of the levels $E_1, E_2, E_3, \dots$, and the state decides how often each level comes. The mean energy is a mean value of levels, with these shares as weights, @fig:vwk-balance.

::: figure fig:vwk-balance {fig=q2-12-balance width=1}
The levels of a box, with the share of each level in two guesses. The area of a disc shows the share. The arrow marks the mean energy, which is the balance point of the discs. (a) A guess that is mostly $\psi_1$. (b) A guess with large parts of higher states. No choice of discs puts the arrow below $E_1$.
:::

Think of the levels as heights on a wall, and of the shares as weights that hang there. The mean energy is the height of the balance point. You may move the weights as you like, but there is no hook below $E_1$. So the balance point can never lie below $E_1$. It lies exactly at $E_1$ only if all the weight hangs on the lowest hook.

This is the whole idea. The search for a ground state by guesses is called the **variational method**, because you vary the guess and watch the energy.

::: theorem thm:vwk-bound (No guess is too low) {lean="none: a target of the Lean list of Q2 for a finite matrix, not written yet"}
Let $E_1$ be the lowest level of the energy operator $\hat{H}$. For every state $\phi$ that the particle can have,
$$ \langle E\rangle = \frac{\langle\phi\rvert\hat{H}\lvert\phi\rangle}{\langle\phi|\phi\rangle} \ge E_1 . $$ {#eq:vwk-bound}
The two sides are equal only if $\phi$ is a ground state.
:::

::: derivation der:vwk-bound (The sum over states)
*Write the guess as a sum.* The states $\psi_n$ of the problem are a complete set, so $\phi = \sum_n c_n\psi_n$. You do not know the $\psi_n$ and the $c_n$. It is enough that they exist.

*The norm.* The states are orthonormal, so $\langle\phi|\phi\rangle = \sum_n|c_n|^2$. This may differ from 1, because we do not ask that $\phi$ is normalized.

*The energy.* From @eq:sst-energy-mean the numerator is $\sum_n|c_n|^2E_n$.

*Compare.* Every $E_n$ is at least as large as $E_1$. Put $E_1$ in place of each $E_n$, and the sum gets smaller or stays the same:
$$ \sum_n|c_n|^2E_n \ge E_1\sum_n|c_n|^2 . $$
Divide by the norm, and you have @eq:vwk-bound. The two sides are equal only if all $c_n$ with $E_n > E_1$ are zero.
:::

The denominator in @eq:vwk-bound is a gift for the lazy. You can leave out the factor in front of a guess, and the fraction does not change.

Now the visitor with $-\qty{80}{eV}$ has an answer. The true level is $-\qty{79.0}{eV}$, and no wave function has a lower mean energy. It does not matter how clever the function is.

## A small error becomes tiny

The theorem says on which side you are. It does not say how close. For this, look at a guess that is nearly right. It consists of the true ground state and a small wrong part:
$$ \phi = \psi_1 + \delta\,\chi . $$ {#eq:vwk-small-error}
Here $\chi$ is a normalized mixture of higher states, and $\delta$ is a small number, the amplitude of the error. Let $E_\chi$ be the mean energy of $\chi$ on its own. The two parts are orthogonal, so the shares are $1$ and $\delta^2$, before you divide by the norm:
$$ \langle E\rangle = \frac{E_1 + \delta^2E_\chi}{1 + \delta^2} = E_1 + \frac{\delta^2}{1 + \delta^2}\,(E_\chi - E_1) . $$ {#eq:vwk-squared}
The error in the state is $\delta$, and the error in the energy goes with $\delta^2$. This is why a poor guess gives a good energy.

::: example ex:vwk-squared (Ten percent of the wrong state)
In a box somebody takes $\phi = \psi_1 + 0.1\,\psi_2$ for the ground state. How large is the error of the energy? What if the wrong part is $0.1\,\psi_3$?

*State 2.* $E_2 = 4E_1$, so $\langle E\rangle = E_1\,(1 + 0.01 \times 4)/1.01 = 1.030\,E_1$. The error is 3.0 percent.

*State 3.* $E_3 = 9E_1$, so $\langle E\rangle = E_1\,(1 + 0.09)/1.01 = 1.079\,E_1$. The error is 7.9 percent.

*Half the error.* With $0.05\,\psi_2$ the energy is $1.0075\,E_1$. Half the amplitude leaves a quarter of the error.

*Read it.* The square helps, but the factor $E_\chi - E_1$ works against it. A wrong part with a high energy costs more. Fine wrinkles in a guess are expensive, because they contain states with short wavelengths.
:::

::: figure fig:vwk-bowl {fig=q2-12-bowl width=1}
The mean energy of $\psi_1 + \delta\,\psi_2$ and of $\psi_1 + \delta\,\psi_3$ in a box. Around the true state the energy has the shape of a bowl. Its floor is flat, so a small error of the state hardly lifts the energy.
:::

@fig:vwk-bowl shows the same thing as a picture. Walk away from the true state in any direction, and the energy goes up. At the bottom the bowl is flat. You met this in Chapter 11 from the other side. There a change of the state did no harm to the energy in first order (@thm:ptb-first).

## Turn it round

The energy also tells how good the *state* is, if you know the next level. The share of the ground state in the guess is $P_1 = |c_1|^2$, for a normalized guess. All the rest, $1 - P_1$, sits at $E_2$ or higher. So the mean energy is at least $P_1E_1 + (1 - P_1)E_2$, and
$$ 1 - P_1 \le \frac{\langle E\rangle - E_1}{E_2 - E_1} . $$ {#eq:vwk-share}
Suppose that a guess in the box has an energy that is 3 percent too high. Then the wrong part has a share of at most $0.03/3 = 0.01$. The guess of @ex:vwk-squared with $\psi_2$ sits exactly on this limit.

## What the method does not give

The method is honest, but it does not answer every question.

- *How far away is the truth?* The energy of a guess is an upper limit, and that is all. If you do not know $E_1$, you do not know the error. You can only try a better guess and see how much lower it comes.
- *Other mean values.* The square protects only the energy. A mean distance or a density has an error that goes with $\delta$ itself. So a good energy does not prove a good wave function.
- *Excited states.* A guess for the second level can sink down to the first one. There is one way out. If a symmetry forbids any part of $\psi_1$ in the guess, the lowest hook is gone, and the next one takes its place. In a box an antisymmetric guess is safe for the level 2.

::: check chk:vwk-bound
1. A guess for a ground state has the mean energy $\qty{-12.9}{eV}$. A second one has $\qty{-12.4}{eV}$. Which one is closer to the true energy? Must it also have the better wave function?
2. A guess for the box is $\phi = \psi_1 + 0.2\,\psi_2$. Find its mean energy in units of $E_1$, and test @eq:vwk-share.
3. Somebody measures the energy of a single particle in the state $\phi$ and finds a value below the mean energy $\langle E\rangle$. Does this contradict the theorem?
:::
