---
title: A hot past
---

If the universe grows, it was smaller in the past, and a gas that is squeezed heats up. So does light. This section follows the light of the universe back in time, as the scale factor shrinks. It finds a past so hot that atoms could not exist, and a moment when the universe turned clear.

## Radiation in a growing box

Picture a box with mirror walls, filled with black body radiation, as in @fig:bbg-box. Let the box grow with the universe, so that each side is in proportion to $a$. Every wave in the box is stretched as in @eq:bbg-redshift, so every wavelength grows as $a$, and so does the peak of the spectrum. By Wien's law, @eq:spc-wien, the peak wavelength is $b/T$. So the temperature falls as the box grows:
$$ T = \frac{T_0}{a} = T_0\, (1 + z) , $$ {#eq:bbg-temperature}
where $T_0$ is the temperature today, at $a = 1$.

::: figure fig:bbg-box {fig=a1-12-box width=0.8}
Thermal radiation in a growing box. When every wavelength doubles, a spectrum at $\qty{3000}{K}$ becomes a spectrum at $\qty{1500}{K}$. It has the same shape, moved to the right and 16 times lower.
:::

But is the light in the grown box still a black body? Count the photons: the box keeps all its photons while its volume grows as $a^3$, so the number in each cubic metre falls as $1/a^3$. Each photon has the energy $hc/\lambda$ (@eq:spc-photon-energy), which falls as $1/a$. The energy in each cubic metre then falls as $1/a^4$. A black body holds the energy $4\sigma T^4/c$ in each cubic metre, and with $T \propto 1/a$ that falls as $1/a^4$ too. The two agree in every band of wavelength, not only in total. So the stretched spectrum is again a Planck curve, at the lower temperature $T_0/a$, which keeps its shape and slides toward long waves.

## Matter and radiation

The universe holds matter as well as light. Matter is made of particles whose energy is mostly their mass, $mc^2$, and that energy does not change as the box grows. So the density of matter falls as $1/a^3$. The density of radiation falls faster, as $1/a^4$, since each photon also loses energy. Going back in time, then, radiation gains on matter. Take the ratio of the two densities, with the subscript 0 for today:
$$ \frac{\rho_\mathrm{r}}{\rho_\mathrm{m}} = \frac{\rho_\mathrm{r,0}}{\rho_\mathrm{m,0}} \cdot \frac{1}{a} . $$ {#eq:bbg-density-ratio}
Here $\rho_\mathrm{r}$ is the energy density of radiation divided by $c^2$, so that it has the unit of a mass density.

Today radiation is a small share. The photons of the microwave background, with the neutrinos, add up to about 1/3500 of the density of matter [@planck2020]. By @eq:bbg-density-ratio the two were equal when $a$ was about 1/3500, at $z \approx 3400$, and before that radiation ruled the universe. @fig:bbg-density-a shows both densities against $a$, on log axes, where each power of $a$ becomes a straight line.

::: figure fig:bbg-density-a {fig=a1-12-density-a width=0.8}
The density of radiation, matter and dark energy against the scale factor $a$. Radiation falls as $a^{-4}$ and matter as $a^{-3}$, so they are equal at $a \approx 3 \times 10^{-4}$, or $z \approx 3400$. Dark energy takes over shortly before today.
:::

## Temperature and time

@eq:bbg-temperature turns the scale factor into a temperature, and the model of @fig:bbg-scale-factor turns it into a time. @fig:bbg-temp-time shows the result. One second after the start, the temperature was about $\qty{1e10}{K}$. No nucleus could hold together, and the universe was a soup of protons, neutrons, electrons, photons and neutrinos. After a few minutes it had cooled to about $\qty{1e9}{K}$, and the first nuclei formed. Later in the chapter we follow those first minutes, but here we jump ahead to the next big event, when atoms formed.

::: figure fig:bbg-temp-time {fig=a1-12-temp-time width=1}
The temperature of the radiation against the time since the Big Bang, in the model of this chapter [@planck2020]. The time of the first stars is a round estimate.
:::

::: example ex:bbg-z1100 (The temperature at a redshift of 1100)
The microwave background has $T_0 = \qty{2.7255}{K}$ today [@fixsen2009]. What was its temperature at $z = 1100$, and where did its peak lie then?

By @eq:bbg-temperature,
$$ T = T_0\, (1 + z) = \qty{2.7255}{K} \times 1101 = \qty{3001}{K} . $$
By Wien's law the peak was at
$$ \lambda_\mathrm{max} = \frac{b}{T} = \frac{\qty{2.898e-3}{m.K}}{\qty{3001}{K}} = \qty{966}{nm} , $$
in the near infrared. The universe then glowed like the filament of a dim lamp, with a little red light at the short end of its spectrum.
:::

## The universe turns clear

A hydrogen atom holds its electron with an energy of $\qty{13.6}{eV}$, and a photon with more energy than that can tear the electron off. At high temperatures the photons do this all the time, and the gas is a plasma of free protons and electrons. Free electrons scatter light strongly. A photon in the plasma went only a short way before it bounced off an electron, so the universe was opaque, like a thick fog.

When could the atoms hold on to their electrons? A first guess sets $k_\mathrm{B} T$ equal to $\qty{13.6}{eV}$, which gives $T = \qty{158000}{K}$. That guess is far too high, because the universe holds about 1.6 billion photons for each atom. The typical photon may have far too little energy. Yet the few in the hot tail of the Planck curve can break up each new atom. They keep most of the gas ionized until it has cooled to about $\qty{3000}{K}$. @fig:bbg-recombination shows the share of free electrons falling as the gas cools.

::: figure fig:bbg-recombination {fig=a1-12-recombination width=0.8}
The share of the hydrogen that is ionized, from the Saha equation. Half the hydrogen is ionized at $\qty{3760}{K}$. By $\qty{3000}{K}$, at $z \approx 1100$, almost none is, and light travels freely.
:::

The joining of electrons and protons into atoms is called **recombination**. The name is odd, since they had never been combined before. Recombination happened at $z \approx 1090$, about 370 000 years after the start [@planck2020]. Once the electrons were bound in atoms, the photons stopped scattering, since neutral hydrogen lets through the light of a 3000 K body. The fog cleared, and since then most of those photons have flown on in straight lines through a clear universe.

## The surface of last scattering

Stand in a fog that is lifting, and look around. Nearby the air is clear, but far away you still see the wall of fog, at the place where the light reaching you scattered last. The early universe gives the same view, because to look out in any direction is to look back in time. Far enough out, you see the gas at the moment it turned clear, at $z \approx 1090$. Beyond that point the universe is opaque, and no light from farther back reaches us.

That place forms a sphere around us, the surface of last scattering (@fig:bbg-last-scattering). Its light left about 13.8 billion years ago, from gas that was then about 41 million light-years from us. That gas is about $\qty{45e9}{ly}$ away today, near the edge of the observable universe. An observer in another galaxy sees a sphere of their own, made of other gas. The surface is a place in time as much as in space.

::: figure fig:bbg-last-scattering {fig=a1-12-last-scattering width=0.8}
The surface of last scattering, seen from the Earth (not to scale). Light from the hot, ionized gas beyond it reaches us only from this surface, 370 000 years after the Big Bang. The surface is now about 45 billion light-years away.
:::

So the light of the surface should still reach us from every direction. It was the light of a black body at 3000 K, and since then the universe has grown by a factor of 1100. By @eq:bbg-temperature the light should now be a black body at about 3 K, with its peak near $\qty{1}{mm}$, in the microwaves. @sec:bbg-cmb tells how it was found.

::: check chk:bbg-hot-past
1. The universe grows by a factor of 2. By what factor does the number of photons in each cubic metre fall? And the energy of each photon? And the temperature?
2. Why does the density of radiation fall faster than the density of matter as the universe grows?
3. Find the temperature of the radiation at $z = 9$, when the first galaxies shone.
4. Why did hydrogen stay ionized down to $\qty{3000}{K}$, and not only down to $\qty{158000}{K}$?
:::
