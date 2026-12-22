---
title: Temperature and the speed of molecules
---

We now have two formulas for the pressure of a gas. @sec:gas-kinetic-pressure found it from the motion of the molecules, and @sec:gas-ideal-law found it from the temperature. Both describe the same gas, so they must agree. What, then, does a thermometer measure, in the language of molecules? Setting the two side by side answers that.

## The mean kinetic energy

The kinetic theory gives $pV = \tfrac13 N m \overline{v^2}$, and the ideal-gas law gives $pV = N k_\mathrm{B} T$. The left sides are the same, so
$$ \tfrac13 N m \overline{v^2} = N k_\mathrm{B} T . $$
Divide by $N$ and multiply by $\tfrac32$:
$$ \tfrac12 m \overline{v^2} = \tfrac32 k_\mathrm{B} T . $$ {#eq:gas-mean-energy}
The left side is the mean kinetic energy of a molecule, the mean of $\tfrac12 m v^2$ over all the molecules. @sec:tem-molecules stated this rule (@eq:tem-mean-energy), and now we have derived it. At \qty{300}{K} the mean kinetic energy is $\tfrac32 \times \qty{1.381e-23}{J/K} \times \qty{300}{K} = \qty{6.21e-21}{J}$, about \qty{0.039}{eV}.

So the temperature of an ideal gas measures the mean kinetic energy of its molecules as they move from place to place. The mass of a molecule does not enter. In the air of a room, a molecule of oxygen has the same mean kinetic energy as a molecule of nitrogen. So does an atom of argon. The heavier molecule moves more slowly, by as much as it takes to keep its mean energy the same.

How much energy is that in a whole gas? The total is $N$ times the mean, $\tfrac32 N k_\mathrm{B} T = \tfrac32 nRT$. For one mole at \qty{300}{K} it is \qty{3.74}{kJ}. That is about the kinetic energy of a car of one tonne at \qty{10}{km/h}, held in some 25 litres of gas. Chapter 3 calls the energy of the molecules the internal energy, and Chapter 4 adds the energy of their rotation.

## The root-mean-square speed

The mean energy gives the mean of $v^2$, not a speed. To get a speed that we can compare with a car or with sound, we take the square root.

::: definition def:gas-rms (Root-mean-square speed)
The **root-mean-square speed** of the molecules of a gas is the square root of the mean of the squares of their speeds, $v_\mathrm{rms} = \sqrt{\overline{v^2}}$.
:::

From @eq:gas-mean-energy, with $m = M/N_\mathrm{A}$ and $R = N_\mathrm{A} k_\mathrm{B}$,
$$ v_\mathrm{rms} = \sqrt{\frac{3 k_\mathrm{B} T}{m}} = \sqrt{\frac{3RT}{M}} . $$ {#eq:gas-rms-speed}
The speed grows as the square root of the kelvin temperature and falls as the square root of the molar mass. So to double the speed of the molecules, we must make the kelvin temperature four times as high. At one temperature, a molecule of hydrogen is 16 times lighter than one of oxygen, so it is 4 times as fast (@fig:gas-speeds).

::: figure fig:gas-speeds {fig=t1-02-speeds width=1}
(a) The root-mean-square speed of the molecules of six gases at \qty{300}{K}, from @eq:gas-rms-speed. (b) The root-mean-square speed of helium and of nitrogen against the kelvin temperature: each grows as $\sqrt{T}$.
:::

The molecules of a gas do not all move at one speed, and $v_\mathrm{rms}$ sums up their spread in one number. It is not the mean speed. For the speeds 1 and 3 the mean is 2, but the root-mean-square is $\sqrt{5} = 2.24$, because squaring counts the fast molecules more. Chapter 14 finds the whole spread of the speeds, and its mean speed is 8 % below $v_\mathrm{rms}$.

::: example ex:gas-rms-nitrogen (The molecules of nitrogen in a room)
Find the root-mean-square speed of the molecules of nitrogen, $M = \qty{28.01}{g/mol}$, at \qty{300}{K}.

*Solve.* By @eq:gas-rms-speed, with $M = \qty{0.02801}{kg/mol}$,
$$ v_\mathrm{rms} = \sqrt{\frac{3 \times \qty{8.314}{J/(mol.K)} \times \qty{300}{K}}{\qty{0.02801}{kg/mol}}} = \qty{517}{m/s} . $$
*Check.* @ex:gas-air-speed found \qty{502}{m/s} for air at \qty{293}{K} from its pressure and its density, with no temperature at all. Air is a little heavier than nitrogen, with $M = \qty{28.96}{g/mol}$, and @eq:gas-rms-speed gives \qty{502}{m/s} for it at \qty{293}{K}. The two routes agree.
:::

## Sound and the speed of molecules

Why is sound so fast, and why is it faster in warm air? A sound wave in a gas passes from molecule to molecule by their hits. So it cannot travel faster than the molecules that carry it. @ex:gas-air-speed found the two speeds to be close: \qty{343}{m/s} for sound in air at \qty{20}{°C}, and \qty{502}{m/s} for the molecules. The speed of sound in an ideal gas is $\sqrt{\gamma RT/M}$. Here $\gamma$ is a number between 1 and 1.67 that Chapter 4 finds, and for air it is 1.40. In air, then, sound moves at $\sqrt{\gamma/3} = 0.68$ times $v_\mathrm{rms}$, at every temperature. It is faster in warm air than in cold. In helium it is faster than in air by the factor 2.9, which is why a voice sounds higher after a breath of helium. Do not try this: helium holds no oxygen, and a person who breathes it can faint without a warning.

## Light molecules escape

Why does the air of the Earth hold so little hydrogen? Think of a molecule high in the air that moves up faster than \qty{11.2}{km/s}, the escape speed of the Earth. If it hits nothing on its way out, it leaves for good. At the top of the atmosphere the gas is thin and hot, about \qty{1000}{K}. There the root-mean-square speed of an atom of hydrogen is \qty{5.0}{km/s}, and a small fraction of the atoms are faster than \qty{11.2}{km/s}. Over the age of the Earth, this slow leak has removed almost all its free hydrogen and helium. Nitrogen at the same temperature has a $v_\mathrm{rms}$ of only \qty{0.94}{km/s}. A molecule of nitrogen fast enough to escape is so rare that the Earth keeps its nitrogen. The Moon has the escape speed \qty{2.4}{km/s} and a hot day side, and it has kept almost no gas at all.

::: example ex:gas-enrichment (Separating the isotopes of uranium)
In a gas that leaks through a wall of tiny holes, the faster molecules get through more often, in proportion to their speed. Uranium is made into a gas, uranium hexafluoride, $\mathrm{UF_6}$. Its molecules have the molar mass \qty{349.03}{g/mol} with uranium 235 and \qty{352.04}{g/mol} with uranium 238. By how much is the gas that gets through richer in uranium 235?

*Solve.* At one temperature, by @eq:gas-rms-speed the speeds are in the ratio
$$ \frac{v_{235}}{v_{238}} = \sqrt{\frac{M_{238}}{M_{235}}} = \sqrt{\frac{352.04}{349.03}} = 1.0043 . $$
So the gas that gets through has 0.43 % more uranium 235, compared with uranium 238, than the gas it came from.

*Check.* The gain is small because the two molar masses differ by less than 1 %. Natural uranium has 0.72 % uranium 235, and a reactor needs about 4 %. So the plants of the 1940s to the 1980s sent the gas through more than a thousand such walls, one after another.
:::

::: check chk:gas-kinetic-temperature
1. Find the mean kinetic energy of a molecule of a gas at \qty{600}{K}. Does it depend on the gas?
2. The kelvin temperature of a gas is raised from \qty{300}{K} to \qty{1200}{K}. By what factor does $v_\mathrm{rms}$ grow?
3. Find $v_\mathrm{rms}$ for helium, $M = \qty{4.00}{g/mol}$, at \qty{300}{K}.
4. A gas of molecules of mass $m$ and a gas of molecules of mass $4m$ are at the same temperature. Find the ratio of their root-mean-square speeds.
:::
