---
title: The ideal gas
---

::: figure fig:gas-opening {fig=t1-02-opening width=1 interactive=gas-tyre}
One car tyre at two temperatures, drawn not to scale. In a garage at \qty{30}{°C} its gauge reads \qty{220}{kPa}. After a night outside it is at \qty{-5}{°C}, and the same gauge reads \qty{183}{kPa}. No air has leaked out. A gauge reads the pressure above that of the air around the tyre, here \qty{101.3}{kPa}.
:::

You pump a tyre to \qty{220}{kPa} on the gauge in a warm garage, at \qty{30}{°C}. The car stays outside on a frosty night. In the morning, at \qty{-5}{°C}, the gauge reads \qty{183}{kPa} (@fig:gas-opening). Has the tyre leaked? No, because in the afternoon sun the gauge climbs back. The air in the tyre is the same air, in almost the same volume. Only its temperature has changed, and yet its gauge reading has dropped by a sixth.

Why does the pressure of a gas depend on its temperature? And why by that much? On the Celsius scale the temperature fell past zero, yet the gauge fell by only a sixth. Chapter 1 gave half of the answer. At fixed volume the pressure of a gas is proportional to its temperature in kelvins, and \qty{268}{K} is 12 % below \qty{303}{K}. So the pressure in the tyre fell by 12 %, from 321 to \qty{284}{kPa}. The gauge reads the pressure above the air around it. Its reading fell by the same \qty{37}{kPa}, which is a sixth of 220.

This chapter gives the other half: what the molecules of a gas do. It starts from the laws that Boyle, Charles and Gay-Lussac found with tubes of mercury and flasks of air. It joins them into one equation for any gas at low pressure, the ideal-gas law $pV = nRT$. Why should one law fit every gas? To find out, we compute the pressure from the hits of the molecules on a wall, with the momentum of M1. Then we see what temperature means for a molecule. The chapter ends with mixtures of gases and with the place where a real gas stops being ideal. Last comes a lab, in which a syringe tests Boyle's law and counts molecules.

The chapter uses the momentum and the kinetic energy of M1, the absolute temperature of Chapter 1, and the mean of a list of numbers.

## Goals

After this chapter you can:

- use the laws of Boyle, Charles and Gay-Lussac, and join them in the ideal-gas law $pV = nRT = N k_\mathrm{B} T$;
- use the amount of substance, the Avogadro constant and the molar mass;
- derive the pressure of a gas from the momentum that its molecules give to a wall;
- read the temperature as a measure of the mean kinetic energy of the molecules, and compute their root-mean-square speed;
- use Dalton's law of partial pressures, and say when a real gas is close to ideal;
- test Boyle's law with a syringe and a pressure sensor, and count the molecules of the trapped air.

## Are you ready?

Try these questions first. If an answer is wrong, read the part of M1 on momentum again, or @sec:tem-absolute-zero.

::: check chk:gas-ready
1. A ball of \qty{0.06}{kg} hits a wall at \qty{20}{m/s} along the normal and bounces back at the same speed. Find the change of its momentum.
2. Convert \qty{-5}{°C} and \qty{30}{°C} to kelvins.
3. Find the mean of the numbers 1, 2 and 3, and the mean of their squares. Is the mean of the squares the square of the mean?
4. A force of \qty{200}{N} acts on an area of \qty{0.01}{m^2}. Find the pressure.
5. Find the kinetic energy of a mass of \qty{2}{kg} at \qty{3}{m/s}.
:::

## Predict

::: figure fig:gas-predict {fig=t1-02-predict width=0.8}
The gauge pressure of a tyre against the Celsius temperature of its air. One reading: \qty{220}{kPa} at \qty{30}{°C}. Where is the reading at \qty{-5}{°C}?
:::

Before you read on, look at @fig:gas-predict. The tyre of the opening reads \qty{220}{kPa} on its gauge at \qty{30}{°C}. No air leaks, and the volume stays the same. Where do you expect its reading at \qty{-5}{°C}? Mark it, and then mark the reading at \qty{0}{°C}. Does the gauge read zero there? Write down your answers, and @ex:gas-tyre computes them.
