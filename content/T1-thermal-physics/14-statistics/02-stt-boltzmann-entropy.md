---
title: Entropy as a count
---

Lay a hot stone against a cold one, and heat flows from the hot one to the cold one until they are equally warm. Chapter 7 made this a law, and Chapter 8 gave it a quantity, the entropy that must grow. Neither could say why. The coins have now given us a reason of a new kind: things go where the ways are. If that is what the second law means, then the entropy must be a measure of the number of ways. Which measure?

## From ways to entropy

Put two systems side by side. Their entropies add up, $S = S_1 + S_2$, as volumes and energies do. Their multiplicities do not. Each microstate of the first can go with every microstate of the second, so the counts multiply, $\Omega = \Omega_1\Omega_2$. Two coins and three coins make $4 \times 8 = 32$ ways, not 12. So the entropy must be a function that turns a product into a sum. That is what a logarithm does.

::: definition def:stt-boltzmann-entropy (Boltzmann entropy)
The **Boltzmann entropy** of a macrostate with the multiplicity $\Omega$ is
$$ S = k_\mathrm{B} \ln \Omega , $$ {#eq:stt-boltzmann}
where $k_\mathrm{B} = \qty{1.381e-23}{J/K}$ is the Boltzmann constant.
:::

Is this the same entropy that Clausius found from heat? Try it on a case where you know the answer. Let a gas of $N$ molecules double its volume at a fixed temperature. Each molecule now has twice as many places to be. For one molecule the ways double, for two molecules they grow four times, and for all $N$ they grow by the factor $2^N$. So
$$ \Delta S = k_\mathrm{B} \ln 2^N = N k_\mathrm{B} \ln 2 = nR \ln 2 , $$ {#eq:stt-doubling}
since $Nk_\mathrm{B} = nR$. For one mole that is \qty{5.76}{J/K}, the same number that @ex:ent-doubling found from a heat and a temperature. No heat was in this count, and no temperature either. This agreement also fixes the constant. With any other number in front of the logarithm, the two entropies would not match.

The new definition does one thing that the old one could not. Clausius could only find changes of the entropy. Boltzmann's formula has a zero: when a system has a single microstate, $\Omega = 1$ and $S = 0$. This gives absolute zero its meaning. As a body gets colder, it has less energy to share out, and so fewer ways to share it. At absolute zero it is in its state of lowest energy, and if there is only one such state, nothing is left to count. That is the *third law of thermodynamics*.

How big are these counts? For 100 coins $\ln 2^{100} = 69.3$, so the entropy is \qty{9.6e-22}{J/K}. That is nothing. Now let one joule of heat flow into a cup of water at \qty{300}{K}. The entropy grows by \qty{3.3e-3}{J/K}, so $\ln\Omega$ grows by $2.4 \times 10^{20}$. The number of ways is multiplied by $e^{2.4 \times 10^{20}}$. The Boltzmann constant is small because we live among such numbers.

## Sharing energy in a solid

Places are not the only thing to count. Molecules also share energy. The simplest system that shows this is a solid.

In a crystal each atom is held in its place, and it can swing about that place as if it hung on springs. A swinging thing is an oscillator. Quantum physics says that an oscillator cannot have any energy that it likes. It takes energy in equal steps $\varepsilon$, called quanta. Volume Q1 tells how this was found. Here we only need the rule, and it makes the energy as easy to count as coins. The model of a solid as $N$ equal oscillators that share $q$ quanta is called the *Einstein solid*. Its energy is $U = q\varepsilon$.

::: derivation der:stt-einstein (The multiplicity of an Einstein solid)
Write each microstate as a row of signs. Put a dot for each quantum, and a bar wherever one oscillator ends and the next begins. With three oscillators, two dots, then a bar, then no dot, a bar and one dot mean that they hold 2, 0 and 1 quanta (@fig:stt-einstein-ten). For $N$ oscillators there are $q$ dots and $N - 1$ bars. Every order of these signs is one microstate, and every microstate is one such order. So we choose which $q$ of the $q + N - 1$ places have dots:
$$ \Omega(N, q) = \frac{(q + N - 1)!}{q!\,(N - 1)!} . $$ {#eq:stt-einstein}
:::

::: lean der:stt-einstein
Lean checks this derivation by a count, for any $N \ge 1$ and $q$. A microstate is a list of $N$ whole numbers with the sum $q$. Lean also checks @der:stt-temperature at a peak of the entropy, and @der:stt-solid with the short form $1 + N/q$ as an assumption.
:::

::: figure fig:stt-einstein-ten {fig=t1-14-einstein-ten width=0.85}
Three oscillators share three quanta in ten ways. Each box is one microstate, each column in it an oscillator, and each dot a quantum. Below: the same microstates written with dots and bars.
:::

::: example ex:stt-three-three (Three oscillators and three quanta)
Find the multiplicity and the entropy of an Einstein solid with 3 oscillators and 3 quanta.

*Solve.* By @eq:stt-einstein, $\Omega = 5!/(3!\,2!) = 120/12 = 10$. The entropy is $S = k_\mathrm{B}\ln 10 = 1.381 \times 10^{-23} \times 2.303 = \qty{3.18e-23}{J/K}$.

*Check.* Sort the ten microstates of @fig:stt-einstein-ten. All three quanta in one oscillator: 3 ways. Two in one and one in another: 6 ways. One in each: 1 way. The sum is 10.
:::

## Two solids in contact

Now let two solids touch. Solid A has $N_\mathrm{A}$ oscillators, solid B has $N_\mathrm{B}$, and together they hold $q$ quanta, which can pass from one to the other. When A has $q_\mathrm{A}$ of them, B has the rest. The number of ways for this split is the product $\Omega_\mathrm{A}\Omega_\mathrm{B}$.

Start small, with three oscillators each and six quanta. If A holds none, there are $1 \times 28 = 28$ ways. If each holds three, there are $10 \times 10 = 100$. All splits together have 462 ways. So the even split has a chance of 22 %, and the split with nothing in A has 6 %. In a solid this small, energy sloshes back and forth. You could see it all sit in B now and then.

@fig:stt-two-solids shows what happens to a larger pair, with 60 and 40 oscillators and 100 quanta. A sharp peak stands at $q_\mathrm{A} = 60$. There each solid has one quantum for each oscillator. Give all the energy to B at the start, and the chance of that state is about $10^{-24}$. The quanta wander from oscillator to oscillator, and soon the pair is near the peak and stays there. You would say that heat has flowed from B to A until both were equally warm.

::: figure fig:stt-two-solids {fig=t1-14-two-solids width=1 interactive=stt-einstein}
Two Einstein solids share their energy. The bars show the chance that solid A holds $q_\mathrm{A}$ quanta. (a) Three oscillators in each, with 6 quanta. (b) 60 oscillators in A and 40 in B, with 100 quanta.
:::

A grain of sand has more than $10^{18}$ atoms, and its peak is narrower than any pen can draw. This is the second law at work on energy. The total entropy $S = k_\mathrm{B}\ln(\Omega_\mathrm{A}\Omega_\mathrm{B})$ grows until it is at its largest value, because that is where nearly all the ways are.

## Temperature from a slope

At the peak the two solids have the same temperature. So the count must know what temperature is.

::: derivation der:stt-temperature (Temperature from the count)
Let the systems A and B share the energy $U = U_\mathrm{A} + U_\mathrm{B}$. Move a little energy $\mathrm{d}U$ from B to A. The total entropy changes by
$$ \mathrm{d}S = \frac{\partial S_\mathrm{A}}{\partial U_\mathrm{A}}\,\mathrm{d}U - \frac{\partial S_\mathrm{B}}{\partial U_\mathrm{B}}\,\mathrm{d}U . $$
At the peak $\mathrm{d}S = 0$, so the two slopes are equal. Two bodies in equilibrium share the same temperature, and they share the same slope. The slope must be a function of the temperature. Which one follows from @eq:ent-fundamental, $\mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V$. At a fixed volume $\mathrm{d}S = \mathrm{d}U/T$, so
$$ \frac{1}{T} = \left(\frac{\partial S}{\partial U}\right)_V . $$ {#eq:stt-temperature}
:::

This is a new way to read a thermometer. $1/T$ says how many new ways a body gains when you give it a little energy. A cold body is poor. It gains many ways from a small gift, and its slope is steep. A hot body has plenty of energy, and a little more or less hardly matters to it. When energy moves from hot to cold, the cold body gains more ways than the hot one loses. That is why heat flows this way (@fig:stt-slopes).

::: figure fig:stt-slopes {fig=t1-14-slopes width=0.9}
The entropies of the two solids of @fig:stt-two-solids (b) and their sum, in units of $k_\mathrm{B}$, against the quanta in A. At $q_\mathrm{A} = 20$ the curve of A is steep and that of B is flat, so A is the colder solid, and energy flows into it. At the peak of the sum the two slopes cancel.
:::

## What the count says about heat capacity

One more step, and the count makes a prediction that a calorimeter can test.

::: derivation der:stt-solid (The temperature of an Einstein solid)
Give an Einstein solid one more quantum. By @eq:stt-einstein its multiplicity grows by the factor
$$ \frac{\Omega(N, q + 1)}{\Omega(N, q)} = \frac{q + N}{q + 1} \approx 1 + \frac{N}{q} , $$
when $q$ is large. So $S$ grows by $k_\mathrm{B}\ln(1 + N/q)$ while $U$ grows by $\varepsilon$, and @eq:stt-temperature gives
$$ \frac{1}{T} = \frac{k_\mathrm{B}}{\varepsilon}\ln\left(1 + \frac{N}{q}\right) , \qquad \frac{q}{N} = \frac{1}{e^{\varepsilon/(k_\mathrm{B}T)} - 1} . $$ {#eq:stt-solid}
The second form is the first one solved for $q/N$, the mean number of quanta in an oscillator.
:::

In a warm solid there are many quanta for each oscillator. Then $N/q$ is small, $\ln(1 + N/q) \approx N/q$, and $U = q\varepsilon = Nk_\mathrm{B}T$. The step $\varepsilon$ has dropped out. An atom can swing along three directions, so it counts as three oscillators, and one mole has $U = 3RT$. Its heat capacity is $3R = \qty{24.9}{J/(mol.K)}$. This is the law of Dulong and Petit (@law:cal-dulong-petit), which Chapter 4 could only read off from thirteen elements. We have got it by counting.

In the cold, $k_\mathrm{B}T$ is smaller than one step, and most oscillators have no quantum at all. The solid can then hardly take in heat, and its heat capacity falls toward zero. This is the fall of copper in @fig:cal-cold-solids, and Chapter 4 could only say that classical physics has no reason for it. Here is the reason: energy comes in steps, and in the cold the first step is too high. Einstein found it in 1907 [@einstein1907].

::: check chk:stt-boltzmann-entropy
1. System 1 has 5 microstates and system 2 has 8. How many have the two together? Show that their entropies add.
2. Find the multiplicity of an Einstein solid with 2 oscillators and 4 quanta, and list the microstates.
3. A gas expands to three times its volume at a fixed temperature. By what factor does its multiplicity grow?
4. Body A gains $5 \times 10^{20}$ in $\ln\Omega$ from one joule, and body B gains $2 \times 10^{20}$. Which one is colder? Which way does heat flow?
5. In @fig:stt-two-solids (b), where would the peak be if the pair had 200 quanta?
:::
