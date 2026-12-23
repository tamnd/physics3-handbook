---
title: Massive stars
---

In the winter of 2019 Betelgeuse, the red star at the shoulder of Orion, began to fade. Its magnitude is usually between 0.1 and 1.0. Around 7 to 13 February 2020 it reached $1.614 \pm 0.008$, the faintest in a century of measurements [@montarges2021]. Many people asked whether it was about to explode. Images from ESO's VLT telescope in Chile showed the cause: a cloud of dust that the star had blown out hid part of its disk. @fig:die-betelgeuse shows the star before and during the dimming.

::: figure fig:die-betelgeuse {fig=a1-09-betelgeuse width=1}
Betelgeuse before and during its Great Dimming, imaged by the SPHERE instrument on ESO's VLT telescope [@montarges2021]: on 31 December 2018, 26 December 2019, 27 January 2020 and in March 2020. In the two middle images the lower right of the disk, its south-west, is fainter, hidden by a cloud of dust. The disk is 42.6 thousandths of an arcsecond across [@montarges2021], as wide as a coin of 2 centimetres seen from 100 kilometres. Image: ESO/M. Montargès et al. (CC BY 4.0), drawn here as a negative of a small grey copy, so that the brightest light is darkest.
:::

Betelgeuse is not a giant like Arcturus. It is a red supergiant of 16.5 to 19 solar masses [@joyce2020], far above the limit of about $8\,M_\odot$ of @sec:die-white-dwarfs. Its core will never be held up by its electrons. What happens to a star whose core cannot stop shrinking?

## One fuel after another

A massive star begins as the Sun does. It burns hydrogen in its core, then helium. But its core is heavier than the Chandrasekhar limit. When the helium runs out, the core of carbon and oxygen does not settle as a white dwarf. It shrinks and heats until carbon nuclei fuse. Carbon needs a higher temperature than helium, because its nuclei carry more charge and push each other apart more strongly. When the carbon runs out, the core shrinks and heats again, and neon burns, then oxygen, then silicon. Neon burns before oxygen, although its nuclei carry more charge. Neon does not fuse with itself. In the hot core, gamma rays break some neon nuclei apart, and other neon nuclei capture the pieces, which are helium nuclei. Neon gives up a helium nucleus more easily than oxygen, so this starts below the temperature at which oxygen fuses. Silicon burns in the same way, in a still hotter core.

@tbl:die-stages gives the stages of a star born with $15\,M_\odot$, from a model of Woosley, Heger and Weaver [@woosley2002].

| Stage | Main products | $T_\mathrm{c}$ (K) | $\rho_\mathrm{c}$ (kg/m³) | Duration |
| --- | --- | --- | --- | --- |
| hydrogen | helium | $3.53 \times 10^{7}$ | $5.81 \times 10^{3}$ | 11.1 million years |
| helium | carbon, oxygen | $1.78 \times 10^{8}$ | $1.39 \times 10^{6}$ | 1.97 million years |
| carbon | neon, magnesium | $8.34 \times 10^{8}$ | $2.39 \times 10^{8}$ | 2030 years |
| neon | oxygen, magnesium | $1.63 \times 10^{9}$ | $7.24 \times 10^{9}$ | 0.73 years |
| oxygen | silicon, sulphur | $1.94 \times 10^{9}$ | $6.66 \times 10^{9}$ | 2.6 years |
| silicon | iron, nickel | $3.34 \times 10^{9}$ | $4.26 \times 10^{10}$ | 18 days |

: The burning stages of a star of 15 solar masses, from the model in Table I of @woosley2002. For each stage: the main products, the temperature and density at the centre, and how long it lasts. {#tbl:die-stages}

Read down the last column. Hydrogen lasts eleven million years. Silicon, the last fuel, lasts eighteen days. Only oxygen lasts longer than the stage before it, 2.6 years against 0.73 years for neon. @fig:die-stages draws these times on a log scale, for this star and for one of $25\,M_\odot$, which runs through its silicon in less than a day.

::: figure fig:die-stages {fig=a1-09-stages width=1 interactive=die-onion}
The time that each burning stage lasts in stars of 15 and 25 solar masses, on a log scale from six hours to more than ten million years, from Table I of @woosley2002. The stages shrink from millions of years down to days. Only in the star of 15 solar masses does one stage, oxygen, outlast the one before it. In the moving version you choose the star and run the clock through its stages.
:::

## Why the later stages are short

Three things make the later stages short. The first is the fuel. Helium and all the later fuels give about ten times less energy for each kilogram than hydrogen, or less still. @ex:die-fuel-energy puts numbers on it.

::: example ex:die-fuel-energy (The energy of hydrogen and of helium)
When hydrogen fuses to helium, 0.7 percent of the mass turns into energy (@eq:str-mass-defect). When three helium nuclei fuse into one of carbon, the mass falls from $3 \times \qty{4.0026}{u} = \qty{12.0078}{u}$ to $\qty{12.0000}{u}$. Find the fraction of the mass that turns into energy, and the energy from $\qty{1}{kg}$ of each fuel.

For helium the fraction is $\qty{0.0078}{u} / \qty{12.0078}{u} = 6.5 \times 10^{-4}$. One kilogram of helium gives $6.5 \times 10^{-4} \times \qty{1}{kg} \times c^2 = \qty{5.8e13}{J}$. One kilogram of hydrogen gives $0.0071 \times \qty{1}{kg} \times c^2 = \qty{6.4e14}{J}$, eleven times as much. Each later step, from carbon to silicon, gives about as little as helium or less.
:::

The second is the power. The star grows brighter as it ages. In the model it shines with $28\,000\,L_\odot$ while it burns hydrogen, $41\,000\,L_\odot$ while it burns helium and about $85\,000\,L_\odot$ after that [@woosley2002]. The third, from carbon burning on, is the neutrino. The core is so hot that it makes pairs of neutrinos, which leave the star at once and carry energy away. This loss grows about as the ninth power of the temperature, and it hurries each later stage [@woosley2002].

All this happens in the core, and the outer layers hardly notice. In the model the luminosity stays near $85\,000\,L_\odot$ and the radius near $800\,R_\odot$ from the start of carbon burning to the collapse, about two thousand years [@woosley2002]. So from its light we could not tell whether Betelgeuse has two thousand years left or a week. Its pulsations tell more. Models of them say that it still burns helium in its core, with more than 100\,000 years left [@joyce2020]. Its dimming of 2020 told us about its dust, not about its core.

## The onion

As each fuel runs out in the core, it keeps burning in a shell around it. After silicon burning the star is built in layers, like an onion, @fig:die-onion. An iron core of about $1.5\,M_\odot$, about as large as the Earth, sits at the centre [@woosley2005]. Around it are shells of silicon, oxygen, neon, carbon, helium and hydrogen, each burning at its inner edge.

::: figure fig:die-onion {fig=a1-09-onion width=0.8}
The layers of a massive star at the end of silicon burning, not to scale. The iron core at the centre, a few thousand kilometres across, is wrapped in shells of lighter elements; each shell burns at its inner edge. The whole star is hundreds of times larger than the Sun, and the onion fills only its centre.
:::

## Why iron is the end

Why does the chain stop at iron? @fig:die-binding answers it. It shows the binding energy of each nucleus for each of its protons and neutrons, from the masses of the atoms. When two light nuclei fuse into one that is more tightly bound, the difference in binding energy comes out as energy. The curve rises from hydrogen to a peak near iron and nickel, then falls slowly towards uranium.

::: figure fig:die-binding {fig=a1-09-binding width=1}
The binding energy per nucleon, $B/A$, against the mass number $A$, for the most tightly bound nucleus of each $A$, from the Atomic Mass Evaluation 2020 [@wang2021]. Helium 4, carbon 12 and oxygen 16 stand above their neighbours. The peak is near $A = 56$ to 62: iron and nickel. Fusion of lighter nuclei moves up the curve and gives energy; past the peak, it costs energy.
:::

From hydrogen to helium, $B/A$ climbs by $\qty{7.1}{MeV}$, from zero for a lone proton to 7.07 MeV for helium 4. All the later steps, from helium to iron, together climb only $\qty{1.7}{MeV}$, up to 8.79 MeV for iron 56. So hydrogen gives most of the energy that fusion can give, and that is why the main sequence is the longest stage. At the peak the climb stops. A core of iron cannot gain energy by fusing it, and it cannot gain any by breaking it apart either. Iron is ash.

The iron core has no fuel, so nothing replaces the heat that it loses. Its electrons hold it up for a while, as in a white dwarf. But the silicon shell around it keeps adding iron. When the core reaches about the Chandrasekhar limit, its electrons can no longer hold it, and it collapses. The next section follows that collapse.

## Winds and the size of a supergiant

A massive star loses much of its mass before it dies. Its light is so strong that it pushes gas off the surface as a wind. In the model a star born with $25\,M_\odot$ has only $12.5\,M_\odot$ left when it starts to burn carbon, half its birth mass [@woosley2002]. The MIST model of @fig:die-tracks-massive keeps 14.1; the strength of the wind is not well known. The heaviest stars lose their whole envelope of hydrogen and die as hot, bare cores. So the mass at the end, not the mass at birth, decides what is left.

@fig:die-tracks-massive follows stars of 15 and 25 solar masses on the HR diagram. They leave the main sequence and cross to the right at nearly the same luminosity, where they swell into red supergiants.

::: figure fig:die-tracks-massive {fig=a1-09-tracks-massive width=1}
The tracks of stars of 15 and 25 solar masses on the HR diagram, in the MIST models [@choi2016]. Each leaves the main sequence, crosses to the right at about the same luminosity and swells into a red supergiant. The track of 25 solar masses was interpolated by the MIST website between its tracks of 24 and 26 solar masses. Both tracks end where carbon starts to burn.
:::

::: example ex:die-supergiant (The size of a red supergiant)
In the model of @woosley2002, the star of $25\,M_\odot$ has a radius of $1400\,R_\odot$ during its late stages. How far would it reach in the Solar System?

$1400\,R_\odot = 1400 \times \qty{6.957e8}{m} = \qty{9.74e11}{m}$. In astronomical units this is $\qty{9.74e11}{m} / \qty{1.496e11}{m} = \qty{6.5}{au}$. Put at the place of the Sun, the star would swallow all the planets out to Jupiter, at 5.2 au.
:::

::: check chk:die-massive-stars
1. Why does carbon burn only at a higher temperature than helium?
2. A star burns neon for 0.73 years and oxygen for 2.6 years (@tbl:die-stages). In which stage does the core get through its fuel faster, and why might oxygen last longer although it comes later?
3. From @fig:die-binding, read $B/A$ for helium 4 and for carbon 12. How much energy, in MeV, do three helium nuclei give when they fuse into carbon?
4. Why can the light of Betelgeuse not tell us whether it has two thousand years left or a week? What tells us more?
5. A star of $25\,M_\odot$ ends with half its mass. Where did the other half go?
:::
