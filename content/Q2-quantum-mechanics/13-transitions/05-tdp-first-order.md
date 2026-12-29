---
title: Small chances
---

A tap on a glass, a passing electron, a weak flash of light: most pushes in nature do almost nothing. For such a push you do not need the exact solution. One integral is enough, and it works for every system and for every shape of the push. The price is that the answer must come out small.

## One integral

A system has the states $\lvert1\rangle, \lvert2\rangle, \lvert3\rangle, \dots$ of sharp energy. It starts in state 1. Now a push comes and goes again. It adds a term $\hat{H}'(t)$ to $\hat{H}$. What is the probability to find the system in state 2 afterwards?

::: derivation der:tdp-first-order (The first order in time)
*Take out the hands.* Without the push each amplitude only turns. Write $c_n(t) = a_n(t)\,e^{-iE_nt/\hbar}$. Then every change of $a_n$ is the work of the push.

*Put it in.* The Schrödinger equation gives for state 2
$$ i\hbar\,\frac{\mathrm{d}a_2}{\mathrm{d}t} = \sum_n H'_{2n}(t)\,e^{i(E_2 - E_n)t/\hbar}\,a_n , \qquad H'_{2n} = \langle2\rvert\hat{H}'\lvert n\rangle . $$
This is still exact, and still hard, because all the $a_n$ hang together.

*Use that the push is weak.* At the start $a_1 = 1$ and all others are 0. If the push does little, this stays nearly true. So put $a_1 = 1$ and $a_n = 0$ into the right side. One term is left. Integrate it over the time.
:::

$$ a_2 = -\frac{i}{\hbar}\int H'_{21}(t)\,e^{i\omega_0t}\,\mathrm{d}t , \qquad \hbar\omega_0 = E_2 - E_1 , \qquad P_2 = |a_2|^2 . $$ {#eq:tdp-first}

This is *first-order perturbation theory* in time. It is the brother of @sec:ptb-first. There a small term shifted the levels. Here it makes the system change from one level to another.

Read the integral. It takes the push apart into rhythms, as you take a sound apart into tones (@sec:stw-fourier-series). It asks: *how much of the rhythm $\omega_0$ is in the push?* A push without this rhythm does nothing, however long it lasts. Even a push that comes only once contains many rhythms. What counts is how fast it comes and goes.

## A tap on an ion

Take a particle in the lowest state of a spring, with the angular frequency $\omega$. A force $F(t)$ pushes it for a short time and is gone again. The energy of the push is $-F(t)\,x$. For the step from $\psi_0$ to $\psi_1$ you need the entry of $x$, and @eq:qho-neighbours gives $x_0/\sqrt2$. So
$$ P_1 = \frac{x_0^2}{2\hbar^2}\,\Bigl|\int F(t)\,e^{i\omega t}\,\mathrm{d}t\Bigr|^2 . $$ {#eq:tdp-kick}

*A sudden tap.* The force is over before the hand $e^{i\omega t}$ has moved. Then the integral is the total push $p = \int F\,\mathrm{d}t$. This is the momentum that a marble would get. With $x_0^2 = \hbar/(m\omega)$ you find
$$ P_1 = \frac{p^2}{2m} \cdot \frac{1}{\hbar\omega} . $$
The probability is the energy that the tap would give to a marble at rest, counted in steps of $\hbar\omega$.

*A slow push.* The force grows and fades with the shape $e^{-t^2/\tau^2}$. The total push is the same as before. But during this time the hand turns many times, and the integral cancels. The result is the old one times $e^{-\omega^2\tau^2/2}$.

::: figure fig:tdp-kick {fig=q2-13-kick width=1}
A sudden push and a slow one with the same total push. (a) The two forces against the time, in periods of the spring. (b) The probability of the step from $\psi_0$ to $\psi_1$ against the length of the push. The probability of a sudden push is set to 1.
:::

@fig:tdp-kick shows how sharply this falls. If a push grows and fades smoothly and takes longer than about one period, the particle follows it and comes back. It ends where it began, in its lowest state. This was the fifth question at the start. It is also the reason why you can carry a full cup across a room, if you start and stop slowly enough.

::: example ex:tdp-ion (One ion in a trap)
A calcium ion, $m = \qty{40}{u}$, sits in the lowest state of a trap with $\qty{1.0}{MHz}$. An electric field gives it a push that would make a free ion fly with $\qty{1.0}{cm/s}$. (a) The push is sudden. Find $P_1$. (b) The push has $\tau = \qty{1.0}{\micro s}$. (c) The push has $\tau = \qty{0.10}{\micro s}$.

*(a)* The energy is $\frac12mv^2 = \qty{3.3e-30}{J}$, and a step is $\hbar\omega = \qty{6.6e-28}{J}$. So $P_1 = 0.0050$. This is small, and we may trust it.

*(b)* $\omega\tau = 6.3$, and $e^{-\omega^2\tau^2/2} = 2.7 \times 10^{-9}$. Nothing happens.

*(c)* $\omega\tau = 0.63$, and the factor is 0.82. So $P_1 = 0.0041$.
:::

## A push with a rhythm, once more

Now let the push be the one of @sec:tdp-rabi. It turns with $\omega$, has the strength $\Omega$ and lasts for the time $t$. The entry is $H'_{21} = \frac12\hbar\Omega\,e^{-i\omega t}$. So the integral is $\int_0^t e^{-i\delta t'}\,\mathrm{d}t'$, and its square gives
$$ P_2 = \Omega^2\,\frac{\sin^2(\delta t/2)}{\delta^2} . $$ {#eq:tdp-sinc}

::: figure fig:tdp-sinc {fig=q2-13-sinc width=1}
The function $\sin^2(\delta t/2)/\delta^2$ for a push of a certain length and for one that is twice as long. The peak gets four times as high and half as wide. So the area under the curve gets twice as large.
:::

Look at the peak as the time goes on, @fig:tdp-sinc. For $\delta = 0$ the function is $t^2/4$. The first zeros are at $\delta = \pm2\pi/t$. So the height grows as $t^2$, and the width falls as $1/t$. The area is $\frac{\pi}{2}t$: it grows *in proportion to the time*. Remember this. The whole next section comes from it.

## When may you trust it?

Here you can compare, because the exact answer is known. At resonance @eq:tdp-sinc gives $(\Omega t/2)^2$, and the Rabi formula gives $\sin^2(\Omega t/2)$.

| $\Omega t$ | First order | Exact | First order is too large by |
| --- | --- | --- | --- |
| 0.2 | 0.0100 | 0.0100 | 0.3 % |
| 0.5 | 0.0625 | 0.0612 | 2 % |
| 1.0 | 0.250 | 0.230 | 9 % |
| 2.0 | 1.00 | 0.708 | 41 % |
| $\pi$ | 2.47 | 1.00 | 147 % |

: The probability at resonance, from the first order and from the Rabi formula. {#tbl:tdp-trust}

::: figure fig:tdp-small {fig=q2-13-small width=1}
The probability at resonance against the strength of the push times its length. Red: first order. Black: exact. In the grey part the first order is right to 3 percent.
:::

The rule is easy: *if the answer is much smaller than 1, trust it*. The relative error is about one third of the answer. If the answer is larger than 1, it is nonsense, @fig:tdp-small. The theory forgets that state 1 gets empty.

Far from resonance the first order can be good at all times. If $\delta = 20\,\Omega$, the answer never gets larger than $\frac{1}{400}$, and its size is right as long as you like. What counts is not that the push is weak, but that it has done little.

::: check chk:tdp-first-order
1. The first order gives $P_2 = 0.06$ at resonance. By how much is it wrong?
2. A tap excites an ion with the probability 0.004. You make the tap twice as strong. What do you expect now?
3. The trap gets softer, so that $\omega$ is half as large. The slow push of the ion stays the same. Is the ion now more likely or less likely to be excited?
:::
