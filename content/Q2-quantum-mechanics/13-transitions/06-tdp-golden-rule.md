---
title: Many final states
---

Two states pass the probability to and fro. But an excited atom sends out its light, and the light does not come back. The atom decays, and that is the end. Both follow the same equation. Where does the way back get lost? The answer lies in the number of final states.

## A crowd of final states

Let the start state $\lvert i\rangle$ have the energy $E_i$. It is coupled to many final states $\lvert k\rangle$. Their energies $E_k$ lie close together, with the distance $\varepsilon$, @fig:tdp-band-levels. To each of them the coupling has the same strength $w = |\langle k\rvert\hat{H}'\lvert i\rangle|$. The coupling is steady, with no rhythm.

::: figure fig:tdp-band-levels {fig=q2-13-band-levels width=1}
One start state and a band of final states. (a) The levels. The coupling $w$ goes from the start state to each level of the band. (b) The probability of each final state after a short time and after a time three times as long, in first order. The band has 200 levels, and the middle 80 are drawn.
:::

In first order each final state is filled on its own. Put $\Omega = 2w/\hbar$ and $\hbar\delta = E_i - E_k$ into @eq:tdp-sinc. Then add up all the final states.

::: derivation der:tdp-golden (From a sum to a rate)
*Add.* The probability to have left the start state is
$$ P(t) = \sum_k 4w^2\,\frac{\sin^2\bigl((E_k - E_i)t/2\hbar\bigr)}{(E_k - E_i)^2} . $$

*Make it an integral.* The levels are close. Let $\varrho$ be the number of final states per unit of energy, here $\varrho = 1/\varepsilon$. If the peak covers many levels, you may replace the sum by $\int\dots\varrho\,\mathrm{d}E$.

*Do the integral.* Put $u = (E - E_i)t/2\hbar$. The integral of $\sin^2u/u^2$ over all $u$ is $\pi$. So
$$ P(t) = 4w^2\varrho \cdot \frac{t}{2\hbar} \cdot \pi = \frac{2\pi}{\hbar}\,w^2\varrho\;t . $$
:::

The probability to leave grows *in proportion to the time*. In one state the probability would grow as $t^2$. But as the time goes on, the peak gets narrower, and fewer and fewer states take part. The two effects together give $t$. So there is a steady *rate*, a probability per unit of time.

::: theorem thm:tdp-golden (Fermi's golden rule) {lean="none: the limit of a sum over many levels is not planned for Lean in this volume"}
A state is coupled to a dense band of final states. The coupling to a final state with the same energy is $w$. There are $\varrho$ such states per unit of energy. Then the state is left at the rate
$$ \Gamma = \frac{2\pi}{\hbar}\,w^2\,\varrho . $$ {#eq:tdp-golden}
:::

This is **Fermi's golden rule**, and $\varrho$ is the **density of states**. Paul Dirac found the rule in 1927 [@dirac1927b]. Enrico Fermi called it golden in his lectures at Chicago [@fermi1950], and the name stayed.

If the coupling has a rhythm, only one thing changes. A push $W\cos\omega t$ leads to final states with $E_k = E_i + \hbar\omega$, and $w$ is $|W|/2$. The push delivers the energy.

## A test with 200 levels

The derivation used the first order, and a sum was replaced by an integral. Is the result true? A computer can solve the equations exactly for a band of 200 levels.

::: example ex:tdp-band (A band of 200 levels)
A state lies in the middle of a band of 200 levels with the distance $\varepsilon = \qty{0.10}{\micro eV}$. The coupling to each is $w = \qty{0.050}{\micro eV}$. (a) Find the rate and the lifetime. (b) After $\qty{4.0}{ns}$, how many levels lie under the peak?

*(a)* $\varrho = 1/\varepsilon = \qty{1.0e7}{eV^{-1}}$. So $\Gamma = 2\pi \times (\qty{5.0e-8}{eV})^2 \times \qty{1.0e7}{eV^{-1}}/(\qty{6.58e-16}{eV.s}) = \qty{2.39e8}{s^{-1}}$. The lifetime is $1/\Gamma = \qty{4.19}{ns}$.

*(b)* The full width of the peak at half height is about $h/t$. For $\qty{4.0}{ns}$ this is $\qty{1.0}{\micro eV}$, or 10 levels. A sum over 10 levels is close to an integral.
:::

| Time | Exact | $e^{-\Gamma t}$ | First order, $1 - \Gamma t$ |
| --- | --- | --- | --- |
| 1 ns | 0.795 | 0.788 | 0.761 |
| 2 ns | 0.625 | 0.620 | 0.523 |
| 4 ns | 0.387 | 0.385 | 0.045 |
| 8 ns | 0.148 | 0.148 | below zero |

: The probability that the start state is still there. {#tbl:tdp-band}

::: figure fig:tdp-band-decay {fig=q2-13-band-decay width=1 interactive=tdp-band}
The probability that the start state is still there, for the band of the example. Black: computer. Red: $e^{-\Gamma t}$. Dashed: the straight line of the first order. (a) The first 16 nanoseconds. (b) A longer time. After $\qty{41}{ns}$ the state comes back.
:::

@tbl:tdp-band and @fig:tdp-band-decay show three things.

*The rate is right.* At the start the exact curve follows the straight line.

*Later the straight line is wrong, but the rate is still right.* In each nanosecond the same share of what is still there leaves. So the curve is an exponential. @sec:tdp-decay comes back to this.

*In the end the state returns.* After $\qty{41}{ns}$ a part of the probability is back in the start state. A finite number of levels with equal distances must do this. All the hands $e^{-iE_kt/\hbar}$ are together again when neighbours differ by a full turn, after the time
$$ t_\mathrm{r} = \frac{h}{\varepsilon} . $$ {#eq:tdp-return}

Now you see where the way back gets lost. For one final state, $t_\mathrm{r}$ is short. The more final states there are, the closer they lie, and the later is the return. For light in open space the levels lie infinitely close, and the return never comes. Nothing in the equations forbids it. It takes for ever.

## When may you use a rate?

A rate needs three things:

1. *Enough time.* The peak must be narrower than the band. In the example this takes about $h/(\qty{20}{\micro eV}) = \qty{0.2}{ns}$.
2. *Not too much time.* The return must still be far away, $t \ll t_\mathrm{r}$.
3. *Enough levels.* During the lifetime $1/\Gamma$ both conditions must hold. The first one asks for a wide band. The second one asks for $1/\Gamma \ll h/\varepsilon$. So the levels must lie much closer than $h\Gamma$. In the example this is $\qty{0.99}{\micro eV}$, ten times the distance of the levels.

If the third one fails, there is no decay at all. Two levels are the extreme case, and you are back in @sec:tdp-two-states.

::: example ex:tdp-wire (An electron leaks into a wire)
An electron sits in a small box beside a thin wire. It has the energy $\qty{0.10}{eV}$, counted from the bottom of the wire. The wire has the length $L = \qty{1.0}{mm}$. The coupling to each state of the wire is $w = \qty{0.32}{\micro eV}$. (a) How many states per electronvolt has the wire? (b) How long does the electron stay in the box? (c) The wire gets twice as long. What changes?

*(a)* The states of the wire are standing waves with $k = n\pi/L$. One step of $n$ changes the energy by $\varepsilon = \hbar v\pi/L$, where $v$ is the speed of the electron. For $\qty{0.10}{eV}$ this is $v = \qty{1.88e5}{m/s}$. So $\varepsilon = \qty{0.39}{\micro eV}$ and $\varrho = \qty{2.6e6}{eV^{-1}}$. (We leave the spin out, because the coupling does not turn it.)

*(b)* $\Gamma = 2\pi w^2\varrho/\hbar = \qty{2.5e9}{s^{-1}}$. The electron stays for about $\qty{0.40}{ns}$.

*(c)* Each state of the wire is now spread over twice the length. Its square at the box is half as large, so $w^2$ is half as large. But there are twice as many states per unit of energy. The rate stays the same. This must be so: the electron in the box cannot know how long the wire is.

*Read it.* Look at the return time, $h/\varepsilon = \qty{11}{ns}$. This is $2L/v$. It is the time that the electron needs to run to the far end of the wire and back. If the wire is too short, the electron comes back before it has left completely. Then there is no rate.
:::

::: check chk:tdp-golden-rule
1. You make the coupling three times as strong. What happens to the rate and to the lifetime?
2. A band has levels that lie half as far apart, and the coupling to each is the same. What happens to the rate?
3. A state is coupled to 5 levels. Do you expect an exponential decay?
:::
