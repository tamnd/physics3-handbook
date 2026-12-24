---
title: Exercises
---

## Counting

::: exercise exr:stt-six-coins {level=1 kind=computation}
Six coins are thrown. (a) How many microstates are there? (b) Find the multiplicity and the chance of three heads. (c) Find the chance of five heads or more.
:::

::: exercise exr:stt-dice {level=1 kind=context}
In many board games the sum of two dice decides how far you go. (a) How many microstates do two dice have? (b) Find the multiplicity of the sums 2, 7 and 9. Which sum is the most likely? (c) An old puzzle of gamblers has three dice. The sum 9 can be made of six sets of numbers, such as 1, 2, 6, and so can the sum 10. Yet 10 comes up a little more often. Count the microstates of both and explain why.
:::

::: exercise exr:stt-deck {level=2 kind=estimation}
You shuffle a pack of 52 cards well. (a) Estimate the number of orders in which the cards can lie. Use *Stirling's formula*, $\ln N! \approx N\ln N - N + \tfrac12\ln(2\pi N)$. (b) Suppose that eight billion people had each shuffled a pack once in every second since the Universe began, $4.4 \times 10^{17}$ seconds ago. What part of the orders would have come up? (c) By how much does the shuffling raise the entropy of the pack? Compare it with the entropy that the pack gains if \qty{1}{J} of heat flows into it from your hands at \qty{300}{K}.
:::

::: exercise exr:stt-fluctuation {level=2 kind=estimation}
At \qty{20}{°C} and \qty{1}{atm} a cubic metre of air holds $2.5 \times 10^{25}$ molecules. Think of a small cube somewhere in the air, and cut it into two halves with an imagined wall. (a) How many molecules are in the cube if its side is \qty{1}{µm}, and by what percentage does the number in one half typically differ from its mean? (b) Answer the same for a side of \qty{10}{nm}. (c) At which side does the difference reach \qty{0.1}{\%}? (d) Blue light has a wavelength of about \qty{0.45}{µm}. It is scattered where the air is a little too thick or too thin. What would the sky look like if air were perfectly even?
:::

## Entropy

::: exercise exr:stt-mixing {level=2 kind=derivation}
In hot brass, atoms of copper and zinc sit on the places of one crystal in no order at all. Take $N$ atoms of each on $2N$ places. (a) In how many ways can they be arranged, if atoms of one kind are all alike? (b) Show with Stirling's formula that for a large $N$ this *entropy of mixing* is $2Nk_\mathrm{B}\ln 2$. (c) Find its value for one mole of atoms in all. (d) What is it if all the atoms are copper? Use this to say why nothing happens to the entropy when you open a door between two rooms with the same air.
:::

::: exercise exr:stt-two-small-solids {level=1 kind=computation}
Two Einstein solids with two oscillators each share four quanta. (a) Make a table of $q_\mathrm{A}$, $\Omega_\mathrm{A}$, $\Omega_\mathrm{B}$ and their product. (b) Check the sum of the products against @eq:stt-einstein for a single solid with four oscillators. (c) Find the chance that the split is even, and the chance that solid A holds nothing. (d) The pair starts with nothing in A. Would you say that heat must flow to A?
:::

::: exercise exr:stt-solid-heat {level=2 kind=data}
(a) Show from @eq:stt-solid that one mole of an Einstein solid with $3N_\mathrm{A}$ oscillators has the heat capacity
$$ C = 3R\,\frac{x^2 e^x}{(e^x - 1)^2} , \qquad x = \frac{\varepsilon}{k_\mathrm{B}T} . $$
(b) For copper take $\varepsilon/k_\mathrm{B} = \qty{240}{K}$. Find $C$ at 100 and \qty{200}{K}. The tables have 16.0 and \qty{22.6}{J/(mol.K)} [@chase1998]. (c) How many quanta does an oscillator hold on average at \qty{300}{K}, and at \qty{30}{K}? (d) The bonds in diamond are stiff and its atoms are light. Is its $\varepsilon$ larger or smaller than that of copper? What does this say about its heat capacity in your room?
:::

::: exercise exr:stt-magnets {level=3 kind=derivation}
A crystal holds $N$ tiny magnets in a magnetic field. Each one points along the field with the energy 0 or against it with the energy $\varepsilon$. Let $n$ of them point against the field. (a) Write down $\Omega$ and the energy $U$. (b) Turn one more magnet over and show that
$$ \frac1T = \frac{k_\mathrm{B}}{\varepsilon}\ln\frac{N - n}{n} $$
for large numbers. (c) Solve it for $n/N$. What share points against the field near absolute zero, and what share when $k_\mathrm{B}T$ is far above $\varepsilon$? (d) By pulses of radio waves more than half of the magnets can be turned against the field. What does the formula say about the temperature then? Such a crystal touches a normal body. Which way does heat flow?
:::

## The speeds of molecules

::: exercise exr:stt-helium {level=1 kind=computation}
A balloon holds helium, $M = \qty{4.003}{g/mol}$, at \qty{300}{K}. (a) Find the most likely, the mean and the root-mean-square speed of its atoms. (b) At which temperature would helium have the same speeds as nitrogen at \qty{300}{K}? (c) What fraction of the atoms is faster than \qty{2.23}{km/s}?
:::

::: exercise exr:stt-name-the-gas {level=1 kind=data}
@fig:stt-exr-gases shows the distribution of the speeds in four noble gases at \qty{300}{K}. (a) Read the most likely speed of each curve and find the molar mass. (b) Name the gases. (c) Which curve has the highest peak? Explain it without a formula.
:::

::: figure fig:stt-exr-gases {fig=t1-14-exr-gases width=0.9}
The speeds in four noble gases at \qty{300}{K}, for @exr:stt-name-the-gas.
:::

::: exercise exr:stt-tail-derive {level=3 kind=derivation}
(a) With $u = v/v_\mathrm{p}$, show that the Maxwell-Boltzmann distribution becomes $\frac{4}{\sqrt\pi}u^2e^{-u^2}$, with no gas and no temperature in it. (b) Integrate it from $u$ to infinity by parts and derive @eq:stt-tail. (c) For a large $u$ the error function has $\operatorname{erfc}(u) \approx e^{-u^2}/(u\sqrt\pi)$. Find a short formula for $F$, and test it at $u = 4$.
:::

::: exercise exr:stt-reaction {level=2 kind=estimation}
Cooks and chemists have a rule: near room temperature, many reactions run about twice as fast when it is \qty{10}{K} warmer. Suppose that a reaction happens only when a hit brings the energy $E$, and that its rate goes as the Boltzmann factor $e^{-E/(k_\mathrm{B}T)}$. (a) Which $E$ makes the rate double from 300 to \qty{310}{K}? Give it in electronvolts, and compare it with $k_\mathrm{B}T$. (b) What fraction is the Boltzmann factor at \qty{300}{K}? (c) Milk turns sour in one day at \qty{25}{°C}. How long does it keep in a fridge at \qty{4}{°C}, if the same $E$ holds for it?
:::

## Beams and beads

::: exercise exr:stt-drum {level=1 kind=computation}
A drum has $L = \qty{0.25}{m}$ and grooves that wind by $\varphi = 6.0°$. Helium, $M = \qty{4.003}{g/mol}$, comes from a vessel at \qty{300}{K}. (a) At which speed is the peak behind the drum? (b) How many turns per minute does the drum need there? (c) The grooves let an atom pass if the angle is right to within $0.30°$. Which speeds pass at this setting? (d) The vessel is cooled to \qty{75}{K}. At how many turns per minute is the peak now?
:::

::: exercise exr:stt-stern {level=2 kind=derivation}
In 1920 Otto Stern measured the speed of silver atoms, $M = \qty{107.9}{g/mol}$, that left a hot wire. He found about \qty{650}{m/s}. He took the silver to be at its melting point, \qty{961}{°C} [@toennies2011]. (a) Find the root-mean-square speed in a gas of silver at this temperature. By how much did his result miss it? (b) In a beam the speeds go as $v^3e^{-v^2/v_\mathrm{p}^2}$. Show that the mean kinetic energy of its atoms is $2k_\mathrm{B}T$. (c) Find the root-mean-square speed in the beam, and compare it with his result. (d) A gas leaks through a small hole into a vacuum, and no heat flows in. Does the gas that stays behind get warmer or colder?
:::

::: exercise exr:stt-exponent {level=2 kind=data}
Is the power of $v$ in @eq:stt-beam four, as the count says? Suppose the intensity goes as $v^n e^{-v^2/v_\mathrm{p}^2}$. (a) Show that with $y = v/v_\mathrm{m}$ the curve is
$$ \frac{I}{I_\mathrm{m}} = \left(y^2e^{1 - y^2}\right)^{n/2} . $$
(b) Run 57 of Miller and Kusch has $I = 4.77$ at $y = 0.477$ and $I = 7.84$ at $y = 1.514$, with $I_\mathrm{m} = 20$. Find $n$ from each point. (c) What would the first point be for $n = 3$ and for $n = 5$? (d) Why does a point near $y = 1$ tell nothing about $n$?
:::

::: exercise exr:stt-tray {level=2 kind=estimation}
The beads of @lab:stt-beads follow @eq:stt-lab-plane with $v_\mathrm{rms} = \qty{11.7}{cm/s}$. (a) What fraction of them is faster than twice this speed? What is the fraction in a gas in space? (b) Estimate the highest speed among 240 beads. (c) Each bead has a mass of \qty{0.10}{g}. Which temperature would a gas in a plane need for this mean energy in each of its particles? (d) Why does the tray not glow?
:::

::: exercise exr:stt-neon-leak {level=2 kind=estimation}
Neon has two common kinds of atoms, with 20.0 and \qty{22.0}{g/mol}. In the air there are 9.8 light ones for each heavy one. Neon leaks through a wall with fine holes into an empty vessel. (a) Which kind leaks faster, and by what factor? (b) A little of the gas is let through, and then a little of that through the next wall, and so on. How many walls does it take until 99 % of the atoms are of the light kind? (c) Would the factor be larger if the gas were hotter?
:::
