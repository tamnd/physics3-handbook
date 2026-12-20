---
title: Problems
---

Take $g = \const{g}$, $c = \const{c}$ and $\qty{1}{u} = \const{m_u}$. The springs obey Hooke's law, and there is no friction unless the problem says so. Give each answer with the number of significant figures of the data.

## Normal modes

::: exercise exr:cpl-modes-small {level=1 kind=computation}
Two blocks of \qty{0.25}{kg} are joined by outer springs of \qty{40}{N/m} and a coupling spring of \qty{8.0}{N/m}, as in @mod:cpl-two-masses. Find the frequencies $f_1$ and $f_2$ of the two normal modes, and the beat period when only one block starts to move.
:::

::: exercise exr:cpl-start-31 {level=2 kind=derivation}
The blocks of @ex:cpl-modes start at rest with $x_1 = \qty{3.0}{cm}$ and $x_2 = \qty{1.0}{cm}$. (a) Find $q_1(0)$ and $q_2(0)$, and write $x_1(t)$ and $x_2(t)$ as sums of the two modes. (b) What is the largest displacement that block 2 can reach? (c) Can block 1 ever be at rest at $x_1 = 0$ for a whole swing? Explain with the amplitudes of the two modes.
:::

::: exercise exr:cpl-trace {level=2 kind=data}
@fig:cpl-exr-trace is the record of the displacement of one of two equal coupled pendulums, when only this pendulum starts to move. (a) Read the period of the fast swings and the beat period from the record. (b) Find $\bar\omega$ and $\omega_2 - \omega_1$, and then $\omega_1$ and $\omega_2$. (c) Find the coupling ratio $\varepsilon$ and the length of the pendulums.
:::

::: figure fig:cpl-exr-trace {fig=m2-04-exr-trace width=1}
The displacement $x_1$ of a pendulum against time, over \qty{90}{s} (@exr:cpl-trace).
:::

::: exercise exr:cpl-hanging {level=2 kind=derivation}
Two blocks of mass $m$ hang in a line from a ceiling: a spring $k$ holds the upper block, and a second spring $k$ hangs the lower block from the upper one (@fig:cpl-exr-hanging). The blocks move only up and down. (a) Explain why gravity changes the positions of equilibrium and not the motion about them. (b) Write $\mathsf{K}$, and find the normal frequencies as multiples of $\sqrt{k/m}$. (c) Find the shape of each mode, and draw it.
:::

::: figure fig:cpl-exr-hanging {fig=m2-04-exr-hanging width=0.5}
Two blocks that hang from two springs in a line (@exr:cpl-hanging).
:::

::: exercise exr:cpl-spring-pendulums {level=1 kind=computation}
Two pendulums of length \qty{0.40}{m} with bobs of \qty{0.25}{kg} are joined by a weak spring with $k_\mathrm{c} = \qty{0.10}{N/m}$ between the bobs. Find the coupling ratio $\varepsilon$, the two normal angular frequencies and the beat period. How many swings does a pendulum make in one beat period?
:::

::: exercise exr:cpl-config-read {level=1 kind=data}
@fig:cpl-exr-config shows three paths of two equal coupled blocks in the plane of $x_1$ and $x_2$, each over a long time. (a) For each path, say which normal modes are present. (b) For path (c), read the amplitudes of $q_1$ and $q_2$. (c) The coupling ratio is $\varepsilon = 0.20$. What fraction of the energy of path (c) is in mode 2?
:::

::: figure fig:cpl-exr-config {fig=m2-04-exr-config width=1}
Three paths in the plane of $x_1$ and $x_2$, in cm (@exr:cpl-config-read). The dashed lines are the diagonals.
:::

## The eigenvalue problem

::: exercise exr:cpl-unequal-springs {level=2 kind=derivation}
Two blocks of mass $m$ have outer springs of different constants $k_1$ and $k_2$, and a coupling spring $k_\mathrm{c}$. (a) Show that the normal frequencies obey
$$ \omega^2 = \frac{k_1 + k_2 + 2k_\mathrm{c} \pm \sqrt{(k_1 - k_2)^2 + 4k_\mathrm{c}^2}}{2m} . $$
(b) Check that the result gives @eq:cpl-mode-1 and @eq:cpl-mode-2 when $k_1 = k_2$. (c) What does it give when $k_\mathrm{c} = 0$?
:::

::: exercise exr:cpl-decompose {level=2 kind=computation}
The blocks of @ex:cpl-unequal start at rest with $x_1 = \qty{1.0}{cm}$ and $x_2 = 0$. (a) Use @eq:cpl-coefficients to find the amplitudes $c_1$ and $c_2$ of the two modes. (b) Write $x_2(t)$, and find the largest displacement that block 2 can reach.
:::

::: exercise exr:cpl-double-unequal {level=2 kind=derivation}
A double pendulum has two threads of length $L$. The upper bob has the mass $2m$ and the lower bob the mass $m$. (a) Find the tensions of the two threads at rest. (b) Write $\mathsf{K}$ and $\mathsf{M}$ for small swings, as in @der:cpl-double-pendulum. (c) Find the normal frequencies as multiples of $\omega_0 = \sqrt{g/L}$, and the ratio $x_2/x_1$ in each mode.
:::

::: exercise exr:cpl-three-blocks {level=3 kind=derivation}
Three blocks of mass $m$ are joined by four springs of constant $k$ between two walls (@fig:cpl-exr-three-blocks). (a) Write the $3 \times 3$ matrix $\mathsf{K}$. (b) Find the three normal frequencies. (c) Find the shapes of the three modes, and check that they are orthogonal. (d) In which mode does the middle block stay at rest? Explain with the symmetry of the system.
:::

::: figure fig:cpl-exr-three-blocks {fig=m2-04-exr-three-blocks width=1}
Three equal blocks and four equal springs between two walls (@exr:cpl-three-blocks).
:::

## Beats and energy

::: exercise exr:cpl-tuning-fork {level=1 kind=computation}
A tuning fork of \qty{440}{Hz} and a second fork of unknown frequency sound together, and you count 4 beats in \qty{5.0}{s}. (a) Find the two possible frequencies of the second fork. (b) You stick a little wax on a prong of the second fork, which lowers its frequency, and the beats become faster. Which frequency was it?
:::

::: exercise exr:cpl-piano {level=1 kind=estimation}
Each note in the middle of a piano has three strings, which a tuner tunes to one frequency by listening for beats. A good tuner can hear a beat as slow as one in \qty{5}{s}. Estimate the smallest fraction of the frequency by which the strings of the note A at \qty{440}{Hz} can differ after tuning.
:::

::: exercise exr:cpl-coupling-energy {level=2 kind=derivation}
(a) For the start of @sec:cpl-beats, block 1 at $A$ and block 2 at rest, show that the energy of the coupling spring is never more than the fraction $k_\mathrm{c}/(k + k_\mathrm{c})$ of the total energy. (b) Show that for any start the fraction is never more than $2k_\mathrm{c}/(k + 2k_\mathrm{c})$. Which motion reaches this bound?
:::

::: exercise exr:cpl-damped-beats {level=2 kind=data}
@fig:cpl-exr-damped is the record of one of two equal coupled pendulums in air, when only this pendulum starts to move. (a) Read the beat period, the period of the fast swings, and the largest swing in each of the first three beat periods. (b) Find the quality factor $Q$ of the pendulums from the fall of these largest swings. (c) Find the coupling ratio $\varepsilon$. (d) After how many beat periods has the swing fallen to $1/e$ of its start?
:::

::: figure fig:cpl-exr-damped {fig=m2-04-exr-damped width=1}
The displacement $x_1$ of a pendulum in air against time, over \qty{120}{s} (@exr:cpl-damped-beats).
:::

## Molecules

::: exercise exr:cpl-co2-k {level=1 kind=computation}
Find the spring constant $k$ of the bonds of $\mathrm{CO_2}$ from the antisymmetric stretch at \qty{2349}{cm^-1} and @eq:cpl-co2, with $m_\mathrm{O} = \qty{16.0}{u}$ and $m_\mathrm{C} = \qty{12.0}{u}$. Compare it with the value from the symmetric stretch in @ex:cpl-co2. What does the difference tell you about the model?
:::

## Avoided crossing

::: exercise exr:cpl-avoided-data {level=2 kind=data}
Pendulum a has the length \qty{1.00}{m}. Pendulum b is joined to it by a weak spring, and its length $L_\mathrm{b}$ is changed in steps from 0.80 to \qty{1.20}{m}. @fig:cpl-exr-avoided gives the two normal frequencies $f_+$ and $f_-$ at each step. (a) Read the smallest gap between $f_+$ and $f_-$, and the length where it occurs. (b) Use @eq:cpl-avoided to find the coupling frequency $\Omega_\mathrm{c}$ from the two frequencies at the smallest gap. (c) Find the coupling ratio $\varepsilon = k_\mathrm{c}/k$ of the two pendulums when they have the same length.
:::

::: figure fig:cpl-exr-avoided {fig=m2-04-exr-avoided width=0.8}
The two normal frequencies $f_+$ and $f_-$ of two pendulums against the length $L_\mathrm{b}$ of pendulum b (@exr:cpl-avoided-data).
:::

## The lab

::: exercise exr:cpl-lab-design {level=3 kind=context}
In the lab of @sec:cpl-coupled-pendulums, with $L = \qty{0.50}{m}$ and $D = \qty{1.20}{m}$, you want a beat period of \qty{60}{s}. Take the sag as $h = \qty{7.0}{cm}$ for all positions of the knots. (a) Which distance $d$ between the threads gives this beat period? (b) Give two reasons why a beat period of five minutes is a poor choice for this lab.
:::
