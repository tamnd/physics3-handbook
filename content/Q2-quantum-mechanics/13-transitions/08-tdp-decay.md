---
title: A state that dies away
---

An atom has been excited for a long time. Is it old? Will it fall soon? The sixth question at the start asked this. Now the golden rule can answer.

## No memory

The golden rule gives a rate $\Gamma$. In a short time $\mathrm{d}t$ an excited atom falls with the probability $\Gamma\,\mathrm{d}t$. The rate contains the coupling and the density of states, and nothing else. It does not contain the age of the atom. So the probability $P$ that the atom is still excited obeys
$$ \frac{\mathrm{d}P}{\mathrm{d}t} = -\Gamma P , \qquad P(t) = e^{-\Gamma t} . $$ {#eq:tdp-decay}

After ten lifetimes only 5 atoms of 100 000 are left. But each of these 5 is as fresh as on the first day. It falls in the next nanosecond with the same probability as an atom that was excited a moment ago. Atoms do not get old. People and cars do, because they wear out. An excited atom has nothing in it that could wear out.

The lifetime $\tau = 1/\Gamma$ is a mean, and no atom has to reach it. By this time 63 of 100 atoms have fallen. Half of them have fallen after $\tau\ln2$, the half-life of @sec:dcy-half-life.

## The width comes with it

Where does the energy go? In the test with 200 levels you can look at the band after the decay. The final levels are not filled equally. Those near $E_i$ have the most, and the probability falls to both sides with the shape of @eq:cmt-line. The full width at half height is $\hbar\Gamma$. So a state with a rate has no sharp energy, and the photon does not have a sharp one either.

For the state 2p of hydrogen
$$ \Delta f = \frac{\Gamma}{2\pi} = \frac{\qty{6.27e8}{s^{-1}}}{2\pi} = \qty{99.7}{MHz} . $$ {#eq:tdp-natural}
This is $4 \times 10^{-8}$ of the frequency of the light. The clocks of @sec:tdp-pulses use levels that live for thousands of years, so that this width does not count.

## The first moment

The exponential cannot hold from the first moment on. At $t = 0$ no final state has an amplitude yet. In a short time each amplitude grows as $t$, so the probability to have left grows as $t^2$, and not as $t$. @fig:tdp-early shows this for our band. The curve starts level. After about $\qty{0.1}{ns}$ it runs beside the exponential.

::: figure fig:tdp-early {fig=q2-13-early width=1}
The first moments of the decay into the band of 200 levels. Black: computer. Red: $e^{-\Gamma t}$. The exact curve starts level, as a parabola. Later it runs beside the exponential.
:::

The level start lasts for about $\hbar$ divided by the width of the band. For the light of an atom this time is far too short to be seen. But in 1997 a group in Texas caught sodium atoms in a wave of light and made the wave speed up. The atoms leaked out of its valleys by tunnelling. In the first microseconds the number of atoms did not fall as an exponential [@wilkinson1997].

The level start has a strange result. If somebody looks again and again within this time, the state begins anew after each look, and it hardly decays. You worked this out for a molecule in @exr:brk-zeno.

::: check chk:tdp-decay
1. The probability that an atom is still excited after $\qty{10}{ns}$ is 0.20. How large is it after $\qty{20}{ns}$?
2. A state has the lifetime $\qty{16}{ns}$. How wide is its line in hertz?
3. A state can fall in two ways, with the rates $\Gamma_1$ and $\Gamma_2$. What is its lifetime?
:::
