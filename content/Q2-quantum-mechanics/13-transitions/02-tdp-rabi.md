---
title: A push with a rhythm
---

A proton in a field of $\qty{1}{T}$ has two levels, $\qty{42.6}{MHz}$ apart. Add a field of $\qty{10}{\micro T}$ across. This is a weak and steady coupling between unequal levels. By @eq:tdp-exchange only one part in $10^{10}$ goes over, so nothing happens. Now let the same weak field turn, 42.6 million times each second. After one millisecond the proton stands on its head. How can such a weak field win against one that is 100 000 times as strong?

## A field that turns

Think of the spin as an arrow. The strong field $B_0$ along $z$ makes it run around $z$ with the angular frequency $\omega_0 = |\gamma|B_0$. A weak field $B_1$ along $x$ tries to tip it over. But the arrow runs. At one moment $B_1$ tips it down, and half a turn later the same field tips it up again. The pushes cancel.

You know the cure from a swing. A child pushes at random, and little comes of it. If you push once in each period, the swing goes higher and higher. So let the weak field run around $z$ together with the arrow. Then it always pushes in the same sense, @fig:tdp-turning.

::: figure fig:tdp-turning {fig=q2-13-turning width=1}
The spin and the weak field, seen from above, at four moments of one turn. Black: the part of the spin across the strong field. Red: the weak field. (a) The weak field stands still. The angle between the two changes, and the pushes cancel. (b) The weak field turns with the spin. The angle stays the same, and the pushes add up.
:::

A field that turns with the angular frequency $\omega$ has the components $B_1\cos\omega t$ and $\mp B_1\sin\omega t$. In the table it stands beside the diagonal. The size of this number is fixed, and its hand turns:
$$ i\hbar\,\frac{\mathrm{d}c_1}{\mathrm{d}t} = E_1c_1 + \tfrac12\hbar\Omega\,e^{i\omega t}c_2 , \qquad i\hbar\,\frac{\mathrm{d}c_2}{\mathrm{d}t} = \tfrac12\hbar\Omega\,e^{-i\omega t}c_1 + E_2c_2 . $$ {#eq:tdp-push}
For a spin one half the strength is $\Omega = |\gamma|B_1$.

## Turn with the field

These equations have a clock inside. We get rid of it with a trick: we sit down on the field and turn with it.

::: derivation der:tdp-rabi (Into the turning frame)
*New amplitudes.* Take out half of the turn from each amplitude, and the common phase of the two levels as well. With $\bar{E} = \frac12(E_1 + E_2)$ write
$$ c_1 = b_1\,e^{+i\omega t/2}\,e^{-i\bar{E}t/\hbar} , \qquad c_2 = b_2\,e^{-i\omega t/2}\,e^{-i\bar{E}t/\hbar} . $$
The probabilities do not change, because $|b_1| = |c_1|$ and $|b_2| = |c_2|$.

*Put them in.* The hand $e^{i\omega t}$ in @eq:tdp-push cancels in both lines. The derivative of the new hands adds $\frac12\hbar\omega$ to the first diagonal entry and takes it away from the second. With $E_1 - \bar{E} = -\frac12\hbar\omega_0$ you get
$$ i\hbar\,\frac{\mathrm{d}}{\mathrm{d}t}\begin{pmatrix} b_1 \\ b_2 \end{pmatrix} = \frac{\hbar}{2}\begin{pmatrix} \delta & \Omega \\ \Omega & -\delta \end{pmatrix}\begin{pmatrix} b_1 \\ b_2 \end{pmatrix} , \qquad \delta = \omega - \omega_0 . $$

*Read it.* No clock is left. This is the steady coupling of @sec:tdp-two-states, with $\delta$ in the place of the distance of the levels. So the solution is already there.
:::

The number $\delta = \omega - \omega_0$ is the [detuning]{.idx}. It tells how far the rhythm of the push is from the right one. The result is the *Rabi formula*.

::: theorem thm:tdp-rabi (The Rabi formula) {lean="none: a target of the Lean list of Q2, not written yet"}
A system starts in state 1. A push turns with the angular frequency $\omega$ and has the strength $\Omega$. After the time $t$ the probability of state 2 is
$$ P_2(t) = \frac{\Omega^2}{\Omega^2 + \delta^2}\,\sin^2\!\Bigl(\tfrac12\sqrt{\Omega^2 + \delta^2}\;t\Bigr) , \qquad \delta = \omega - \omega_0 . $$ {#eq:tdp-rabi}
:::

In the turning frame the rhythm has *shifted the levels*. For $\delta = 0$ they are equal, and equal levels pass everything. This is why a weak field wins. The strong field has not become weaker. But for someone who turns with the arrow, it is not there.

The state goes to and fro between the levels with the angular frequency $\Omega$, as long as the push lasts. This is a **Rabi oscillation**, and $\Omega$ is the *Rabi frequency*.

::: figure fig:tdp-spiral {fig=q2-13-spiral width=1 interactive=tdp-rabi}
The way of a spin from the upper to the lower pole, for $\delta = 0$. (a) In the laboratory the arrow runs around many times on its way down. Here $\Omega = \omega_0/16$. For the proton of @ex:tdp-proton it runs around 50 000 times. (b) In the turning frame the weak field stands still, and the arrow turns around it on a straight way.
:::

::: example ex:tdp-proton (A proton is turned over)
A proton is in a field of $\qty{1.00}{T}$. A field of $\qty{10}{\micro T}$ turns with the right frequency. (a) How long does it take to turn the proton over? (b) What happens if the frequency is wrong by $\qty{426}{Hz}$? (c) What if it is wrong by $\qty{4}{kHz}$?

*(a)* The proton has $\gamma/2\pi = \qty{42.58}{MHz/T}$ (@tbl:spn-gamma). So $\Omega/2\pi = \qty{42.58}{MHz/T} \times \qty{1.0e-5}{T} = \qty{426}{Hz}$. Half a period of this takes $1/(2 \times \qty{426}{Hz}) = \qty{1.17}{ms}$. In this time the arrow runs 50 000 times around the strong field.

*(b)* Now $\delta = \Omega$. The fraction in front is $\frac12$. The proton never gets further than halfway.

*(c)* $\delta/\Omega = 9.4$, and the fraction is $1/(1 + 9.4^2) = 0.011$. The push does next to nothing. But $\qty{4}{kHz}$ is only a ten-thousandth of $\qty{42.58}{MHz}$. The proton is a sharp judge of the frequency.
:::

## A push along a line

It is not easy to make a field that turns. A wire loop with an alternating current makes a field that goes to and fro along one line, $2B_1\cos\omega t$. This is no problem. Two hands that turn in opposite senses add up to a motion along a line. So the loop makes two turning fields at once, each with the strength $B_1$.

One of them runs with the arrow and does all the work. The other one runs against it. Seen from the arrow, it turns with about $2\omega_0$. Its detuning is $2\omega_0$, so its share is at most
$$ \frac{\Omega^2}{\Omega^2 + (2\omega_0)^2} \approx \Bigl(\frac{\Omega}{2\omega_0}\Bigr)^2 . $$ {#eq:tdp-wrong}
For the proton of the example this is $2.5 \times 10^{-11}$. We leave the wrong field out. This step is called the *rotating-wave approximation*. In light and radio waves $\Omega$ is nearly always much smaller than $\omega_0$, and the step is safe.

::: figure fig:tdp-wrong-way {fig=q2-13-wrong-way width=1}
A push along a line for $\delta = 0$. Black: computer, with both turning parts. Red: the Rabi formula, with the right part only. (a) $\Omega = 0.04\,\omega_0$. (b) $\Omega = 0.3\,\omega_0$, a push that is far too strong for the approximation. The wrong part shakes the state twice in each period.
:::

The same thing works for every pair of levels, not only for a spin. If the coupling is $W\cos\omega t$, half of $W$ turns the right way. Compare with @eq:tdp-push:
$$ \Omega = \frac{|W|}{\hbar} . $$ {#eq:tdp-strength}
Here $W$ is the entry of the push between the two states, at the moment when the push is strongest. You will use this for light.

::: check chk:tdp-rabi
1. The push has the right frequency. You double its strength. How do the largest probability and the time to reach it change?
2. Now the push is far from resonance, $\delta = 20\,\Omega$. You double its strength. What happens to the largest probability, and what to the time?
3. After the time $2\pi/\Omega$ at resonance the system is back in state 1. Is the state exactly the old one? (Think of a full turn in Chapter 9.)
:::
