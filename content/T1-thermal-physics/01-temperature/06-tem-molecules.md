---
title: What temperature measures
---

Since 2019 the kelvin rests on the Boltzmann constant, and @sec:tem-absolute-zero said that a kelvin changes the thermal energy $k_\mathrm{B}T$ by the value of $k_\mathrm{B}$ in joules. This section says what that energy is. It states the link between the temperature of a gas and the motion of its molecules, which Chapter 2 derives, and it sets the temperatures of nature on one scale. It ends with two things that temperature is not.

## The motion of the molecules

The air in a room is a crowd of molecules, about $2.5 \times 10^{25}$ in each cubic metre at \qty{20}{°C}. They fly in every direction at about \qty{500}{m/s}, faster than sound, and each one hits another several billion times a second. The pressure on a gauge is the push of their hits on its surface. Chapter 2 computes that push from the motion of the molecules, compares it with the gas thermometer of @sec:tem-gas-thermometer, and finds the link between the two:
$$ \text{mean kinetic energy of a molecule} = \tfrac32\,k_\mathrm{B} T . $$ {#eq:tem-mean-energy}
The energy here is that of the motion of each molecule from place to place, averaged over all the molecules of the gas. The rule holds for every gas at low pressure, whatever its molecules. A molecule of carbon dioxide is 11 times as heavy as one of helium and moves more slowly, but in one room the two have the same mean kinetic energy.

So the temperature of a gas measures the mean energy of the random motion of its molecules, and $k_\mathrm{B}$ converts kelvins to joules. That is why the kelvin of 2019 can rest on $k_\mathrm{B}$: to fix its value is to say how many joules of thermal energy one kelvin is. The product $k_\mathrm{B}T$ is called the thermal energy at the temperature $T$. It is the natural unit of energy at that temperature, and the rest of this book compares energies with it.

::: example ex:tem-thermal-energy (The thermal energy at room temperature)
Find $k_\mathrm{B}T$ at \qty{20}{°C} in joules and in electronvolts, and the mean kinetic energy of a molecule of the air.

*The temperature.* By @eq:tem-celsius, $T = 20 + 273.15 = \qty{293.15}{K}$.

*Solve.* With $k_\mathrm{B} = \const{k_B}$,
$$ k_\mathrm{B}T = \qty{1.380649e-23}{J/K} \times \qty{293.15}{K} = \qty{4.047e-21}{J} . $$
One electronvolt is \qty{1.602177e-19}{J}, so $k_\mathrm{B}T = \qty{0.02526}{eV}$, about $\tfrac{1}{40}$ eV. By @eq:tem-mean-energy a molecule of the air has the mean kinetic energy $1.5 \times \qty{4.047e-21}{J} = \qty{6.07e-21}{J}$, or \qty{0.0379}{eV}.

*Check.* A mole holds $N_\mathrm{A} = \const{N_A}$ molecules, and $N_\mathrm{A} k_\mathrm{B}$ is the molar gas constant $R = \const{R}$. So a mole has $N_\mathrm{A} k_\mathrm{B} T = RT = \qty{2437}{J}$, and $\qty{2437}{J} / (6.022 \times 10^{23}) = \qty{4.047e-21}{J}$.
:::

A fortieth of an electronvolt is small beside the energies of chemistry. The two atoms of an oxygen molecule are held together by about \qty{5.1}{eV}, two hundred times $k_\mathrm{B}T$ at room temperature, so the hits in the air of a room almost never break it. A reaction whose step needs some tens of $k_\mathrm{B}T$ is slow at room temperature and fast in a flame. Chapter 14 makes this comparison exact.

## The temperatures of nature

The temperatures that physics meets span 17 powers of ten. On a scale of equal steps the coldest gas of a lab and the core of the Sun cannot share a page, so @fig:tem-ladder puts them on a log scale, with $k_\mathrm{B}T$ in electronvolts on the top axis.

::: figure fig:tem-ladder {fig=t1-01-ladder width=1}
Temperatures of nature on a log scale, from a gas of sodium atoms cooled to \qty{0.45}{nK} in 2003 [@leanhardt2003] to the core of the Sun at \qty{1.57e7}{K} [@williams2024sun]. The first Bose-Einstein condensate, of rubidium atoms, was at \qty{170}{nK} [@anderson1995]; the cosmic microwave background is at \qty{2.725}{K} [@fixsen2009] and the surface of the Sun at \qty{5772}{K} [@prsa2016]. The top axis gives the thermal energy $k_\mathrm{B}T$ in electronvolts.
:::

Life, the weather and most of this book live in a narrow band of the ladder, from about 200 to \qty{400}{K}, where water can be a liquid and $k_\mathrm{B}T$ is a few hundredths of an electronvolt. Below it, the gases condense one after the other: nitrogen at \qty{77}{K}, helium at \qty{4.2}{K}. Labs reach the millikelvins with a dilution refrigerator and the nanokelvins with lasers and magnetic traps, and there quantum physics rules the motion. Above the band, iron melts at \qty{1811}{K}, and at the surface of the Sun $k_\mathrm{B}T$ is half an electronvolt. In the core of the Sun it is \qty{1.35}{keV}, enough for nuclei of hydrogen to come close and fuse.

## What temperature is not

Temperature is not the energy of one molecule. At any moment the molecules of a gas have a spread of energies: some have several times the mean, a few almost none, and each one changes its energy at each hit. The rule of @eq:tem-mean-energy is about the mean over the whole crowd, and the temperature is a property of the crowd in equilibrium, in the sense of @sec:tem-zeroth-law. Chapter 14 finds the shape of the spread, and $k_\mathrm{B}T$ sets its width. A single molecule has an energy, but no temperature.

Temperature is not the speed of a body either. The energy in @eq:tem-mean-energy is that of the random motion of the molecules, measured from their common motion. The air in the cabin of a plane at \qty{250}{m/s} moves with the plane, and a thermometer in the cabin reads the same as on the ground. If the common motion counted, each molecule of nitrogen, of mass \qty{4.65e-26}{kg}, would have $\tfrac12 \times \qty{4.65e-26}{kg} \times (\qty{250}{m/s})^2 = \qty{1.45e-21}{J}$ more kinetic energy. By @eq:tem-mean-energy that is the energy of \qty{70}{K}, and the air of the cabin would be at about \qty{90}{°C}. A ball that flies is not warmer than a ball at rest (@fig:tem-not-speed).

::: figure fig:tem-not-speed {fig=t1-01-not-speed width=1}
The velocities of a few molecules of a gas in a box. (a) The box at rest: the velocities point every way, and their mean is zero. (b) The same box moving to the right: each molecule has the same random velocity as in (a) plus the common velocity of the box (grey arrow). The random parts, and so the temperature, are the same in both.
:::

::: check chk:tem-molecules
1. Find $k_\mathrm{B}T$ in electronvolts at the boiling point of nitrogen, \qty{77}{K}, and at the surface of the Sun, \qty{5772}{K}.
2. By @eq:tem-mean-energy, by what factor does the mean kinetic energy of a molecule of the air grow from \qty{0}{°C} to \qty{100}{°C}?
3. A molecule of helium and one of carbon dioxide are in one room. Which has the larger mean kinetic energy? Which moves faster?
4. A train runs at \qty{80}{m/s}. Is the air in its carriages warmer than the air at the station, other things being equal? Why?
:::
