---
title: The first three minutes
---

Stars turn hydrogen into helium, so one might expect helium to be rare where few stars have lived. It is not. The oldest stars and the gas of small galaxies that have made few heavy elements still hold about one quarter of their mass as helium. This section shows that the hot past of @sec:bbg-hot-past made that helium in its first few minutes, together with a trace of deuterium and lithium.

## Helium everywhere

How much of the gas of the universe is helium, and how long has it been there? Every generation of stars adds helium and heavier elements to the gas around it, so both grow together over time. Astronomers measure them in gas clouds of small galaxies, from the lines of their spectra (@sec:spc-lines). They plot the share of helium against the share of oxygen, and follow the trend back to a gas with no oxygen at all. That gas, which no star has touched, still holds a mass fraction of helium of $Y_\mathrm{p} = 0.245$, with an uncertainty of 0.003 [@aver2021]. The stars of the whole history of the galaxy fall far short of making so much, as @exr:bbg-helium-energy shows. The helium must be older than the stars.

The idea that the elements were cooked in a hot early universe goes back to Gamow and his student Ralph Alpher in the 1940s [@alpher1948b]. They hoped to make every element that way. That part failed, but the light elements came out right. The making of the light nuclei in the first minutes is called **Big Bang nucleosynthesis**.

## Neutrons and protons

A nucleus of helium holds two protons and two neutrons, so the story starts with the number of neutrons. A neutron is a little heavier than a proton, by the energy
$$ Q = (m_\mathrm{n} - m_\mathrm{p})\, c^2 = \qty{1.293}{MeV} . $$
In the first second the temperature was above $\qty{1e10}{K}$, and $k_\mathrm{B} T$ was above $\qty{1}{MeV}$ (@fig:bbg-temp-time). Reactions with electrons, positrons and neutrinos turned neutrons into protons and back, many times each second. In such a balance the heavier particle is the rarer one, by a factor that falls steeply with its extra energy:
$$ \frac{n}{p} = e^{-Q/k_\mathrm{B} T} . $$ {#eq:bbg-np-equilibrium}
Here $n/p$ is the number of neutrons for each proton.

The balance did not last. The reactions slow down steeply as the temperature falls. Near $k_\mathrm{B} T = \qty{0.7}{MeV}$, about one second after the start, they became too slow to keep up. Within a few seconds the ratio levelled off near 0.18, about one neutron for every five and a half protons. This is called the freeze-out of the ratio. A free neutron is not stable, however, and decays into a proton, an electron and an antineutrino with a mean life of $\qty{878.4}{s}$ [@navas2024]. So the ratio kept falling slowly, as @fig:bbg-np-ratio shows.

::: figure fig:bbg-np-ratio {fig=a1-12-np-ratio width=0.8}
The number of neutrons for each proton against time. At first it follows the balance of @eq:bbg-np-equilibrium (dashed). Near one second the reactions freeze out, and the ratio levels off near 0.18. Then the free neutrons decay. When deuterium forms, a little over three minutes after the start, the ratio is about 1/7.
:::

## The deuterium bottleneck

Why did the neutrons not join the protons at once? The first step toward helium is a proton and a neutron that stick together as a nucleus of deuterium, with the binding energy $\qty{2.22}{MeV}$. A photon with more energy than that breaks the nucleus apart again. At $\qty{0.7}{MeV}$ most photons were too weak, but there were vast numbers of them. There are about 1.6 billion photons for each proton or neutron (@sec:bbg-hot-past). The few in the far tail of the Planck curve were enough to break up every nucleus of deuterium as soon as it formed.

@fig:bbg-bottleneck counts the photons above $\qty{2.22}{MeV}$ for each nucleon. Their number falls below one only near $k_\mathrm{B} T = \qty{0.08}{MeV}$, or about $\qty{1e9}{K}$, a little over three minutes after the start. Until then deuterium could not last, and without deuterium nothing heavier could form. Astronomers call this wait the deuterium bottleneck. Recombination in @sec:bbg-hot-past waited in the same way, for the photons above $\qty{13.6}{eV}$ to become rare.

::: figure fig:bbg-bottleneck {fig=a1-12-bottleneck width=0.8}
The number of photons able to break a nucleus of deuterium, for each proton or neutron, against the temperature. With 1.6 billion photons for each nucleon, it falls below one only near $\qty{1e9}{K}$, well below the temperature at which $k_\mathrm{B} T$ equals the binding energy.
:::

Once the bottleneck opened, the rest went fast. @fig:bbg-bbn-chain shows the main steps. Deuterium catches protons, neutrons and other deuterium nuclei, and makes helium 3 and tritium, which go on to helium 4. Helium 4 binds its nucleons more tightly than any lighter nucleus, so nearly every neutron that was still free ended up inside it. No stable nucleus has 5 or 8 nucleons, so the chain almost stops at helium. A little lithium 7 forms, and nothing heavier in any amount worth counting. The carbon, oxygen and iron of the Earth came much later from stars (@sec:die-supernovae) [@burbidge1957].

::: figure fig:bbg-bbn-chain {fig=a1-12-bbn-chain width=0.8}
The main reactions of the first minutes. Deuterium (D) is the first step and the bottleneck. From it come helium 3 and tritium (T), and from them helium 4. The gaps at 5 and 8 nucleons leave only a trace of lithium 7.
:::

## A quarter helium

The share of helium follows from a count. When deuterium forms, there are about 7 protons for each neutron. Take 16 nucleons, 2 neutrons and 14 protons, as in @fig:bbg-helium-count. The 2 neutrons join 2 of the protons in one nucleus of helium, with 4 nucleons, and 12 protons stay free as nuclei of hydrogen. The helium carries 4 of the 16 masses, so $Y = 0.25$.

::: figure fig:bbg-helium-count {fig=a1-12-helium-count width=0.5}
Counting nucleons. Of 16 nucleons, 2 are neutrons. They go into one helium nucleus with 2 protons, and the other 12 protons stay as hydrogen. The helium holds 4 of the 16, a quarter of the mass.
:::

In general, write $x = n/p$. Every neutron goes into helium, and takes one proton with it, so the mass in helium is twice the mass of the neutrons. The mass fraction of helium is then
$$ Y = \frac{2 x}{1 + x} . $$ {#eq:bbg-helium-fraction}
This treats the proton and the neutron as having the same mass, which is true to one part in 700, and leaves out the binding energy.

::: example ex:bbg-helium (The helium share from the ratio)
When deuterium forms, the ratio of neutrons to protons is $1/7$. What share of the mass becomes helium?

By @eq:bbg-helium-fraction, with $x = 1/7$,
$$ Y = \frac{2 \times 1/7}{1 + 1/7} = \frac{2/7}{8/7} = \frac{1}{4} = 0.25 . $$
That is close to the measured $Y_\mathrm{p} = 0.245$ [@aver2021]. Had the neutrons not decayed during the bottleneck, $x$ would have stayed near 0.18, and $Y$ would be 0.31. A few minutes of decay make a difference that astronomers can measure.
:::

## Deuterium and lithium

How much ordinary matter does the universe hold? Not every nucleus of deuterium was burned, and the trace that survived tells how dense the ordinary matter was. In a denser gas the nuclei meet more often, so more of the deuterium goes on to helium, and less of it is left. @fig:bbg-abundances shows the shares of helium 4, deuterium and lithium 7 against the density of ordinary matter, counted as the ratio of nucleons to photons. The helium share hardly changes, while the deuterium share falls steeply as the density grows. That makes deuterium the best scale for weighing the ordinary matter.

::: figure fig:bbg-abundances {fig=a1-12-abundances width=1 interactive=bbg-abundances}
The shares of helium 4 (by mass), deuterium and lithium 7 (by number, against hydrogen) left by the first minutes, against the number of nucleons for each $10^{10}$ photons [@steigman2012; @kneller2004]. The bands give the measured values [@aver2021; @cooke2018; @sbordone2010], and the vertical band the density found from the CMB [@planck2020]. In the moving version you set the density and read off the three shares against their bands.
:::

Deuterium is fragile, and stars destroy it, so it must be measured in gas that stars have hardly touched. Such gas lies in clouds far away, seen against the light of a quasar behind them. The cloud absorbs the light at the lines of hydrogen and, beside them, at the slightly shifted lines of deuterium. Seven such clouds give $\mathrm{D/H} = 2.527 \times 10^{-5}$, with an uncertainty of $0.030 \times 10^{-5}$ [@cooke2018]. That fixes the density of ordinary matter to about one percent.

The microwave background gives the same density in a different way, from the heights of the peaks in @fig:bbg-power [@planck2020]. One measurement comes from the first minutes, the other from 370 000 years later, by physics that has nothing in common. They agree within about 3 percent, one of the strongest tests of the whole picture. Both say that ordinary matter is about 5 percent of the density of the universe. Since matter as a whole is about 31 percent, most of it cannot be ordinary matter. This is the dark matter of @sec:mwy-dark-matter.

Lithium does not fit so well. The model predicts about 5 atoms of lithium 7 for each $10^{10}$ atoms of hydrogen [@fields2020]. The oldest stars of the galaxy show about 1.6, three times less [@sbordone2010]. Stars may destroy some of their lithium over billions of years, or a piece of the nuclear physics may be missing. This lithium problem is still open in 2026.

::: check chk:bbg-light-elements
1. Why does the freeze-out of the ratio $n/p$ matter more than the exact time at which helium forms?
2. Find $n/p$ from @eq:bbg-np-equilibrium at $k_\mathrm{B} T = \qty{0.7}{MeV}$.
3. Why did deuterium not form until $k_\mathrm{B} T \approx \qty{0.08}{MeV}$, even though its binding energy is $\qty{2.22}{MeV}$?
4. A universe with more ordinary matter forms deuterium a little earlier. Would it end with more or less helium? With more or less deuterium?
:::
