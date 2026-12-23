---
title: Problems
---

Give each answer with the number of significant figures of the data. Take $L_\odot = \qty{3.828e26}{W}$, $R_\odot = \qty{6.957e8}{m}$, $M_\odot = \qty{1.988e30}{kg}$ and $T_\mathrm{eff} = \qty{5772}{K}$ for the Sun, $\qty{1}{au} = \const{au}$, $\qty{1}{yr} = \qty{3.156e7}{s}$ and $\qty{1}{MeV} = \qty{1.602e-13}{J}$, unless the problem gives other values. At a distance of $d$ parsecs, an angle of 1 arcsecond spans $d$ astronomical units.

## Leaving the main sequence

::: exercise exr:die-agb-surface (The surface of the giant Sun) {level=1 kind=computation}
On the asymptotic giant branch, the model star of one solar mass in @sec:die-giants reaches $R = 350\,R_\odot$ and $L = 5700\,L_\odot$. (a) Find its surface temperature from @eq:str-luminosity-radius, using ratios to the Sun. (b) Test the method at the top of the red giant branch, with $R = 173\,R_\odot$ and $L = 2400\,L_\odot$. The model gives $\qty{3070}{K}$ there. (c) Each square metre of the giant of (a) sends out what fraction of the power of a square metre of the Sun?
:::

::: exercise exr:die-flash-energy (The energy of the helium flash) {level=1 kind=estimation}
In the helium flash the core may make about $10^{11}\,L_\odot$ for a few seconds [@carroll2007]. Take this power for $\qty{3}{s}$. (a) How much energy does the flash release? (b) How long would the Sun today take to send out the same energy? (c) How much helium must fuse into carbon to give it, by @ex:die-fuel-energy? Compare it with the mass of the Earth, $\qty{5.97e24}{kg}$, and with the core of $0.47\,M_\odot$. (d) Why does the surface of the star not brighten during the flash?
:::

::: exercise exr:die-core-growth (How fast the core grows) {level=2 kind=estimation}
At the top of the red giant branch the model star makes $2400\,L_\odot$, nearly all of it in the shell that burns hydrogen. Each kilogram of hydrogen gives $\qty{6.4e14}{J}$ (@ex:die-fuel-energy). (a) How many kilograms of hydrogen burn each second? (b) How much helium does the shell add to the core each year, in solar masses? (c) At this rate, how long does the core take to grow by $0.01\,M_\odot$? (d) Each kilogram of hydrogen adds a little less than one kilogram of helium to the core. Why?
:::

## White dwarfs

::: exercise exr:die-ring-age (Two ages of the Ring) {level=2 kind=data}
The bright ring of the Ring Nebula is 88 arcseconds across along its long axis, and its gas moves outward at about $\qty{19}{km/s}$ [@odell2013a]. The nebula is 790 parsecs away. (a) Find the radius of the ring along its long axis, in astronomical units and in metres. (b) How long did the gas take to get there at $\qty{19}{km/s}$? (c) Images taken years apart give an age of about 4000 years [@odell2013b]. What speed across the sky does that age need at the edge of the ring? (d) Give two reasons why the ages of (b) and (c) can differ.
:::

::: exercise exr:die-sirius-b-gravity (Standing on Sirius B) {level=1 kind=computation}
Sirius B has $M = 1.018\,M_\odot$ and $R = \qty{5634}{km}$ [@bond2017]. (a) Find the acceleration of gravity at its surface, and compare it with $\qty{9.81}{m/s^2}$. (b) Find the escape speed from its surface, $\sqrt{2GM/R}$, and give it as a fraction of the speed of light. (c) What would a person of $\qty{70}{kg}$ weigh there, in newtons?
:::

::: exercise exr:die-wd-scaling (Heavier and denser) {level=2 kind=derivation}
@eq:die-wd-radius says that $R \propto M^{-1/3}$ for a white dwarf. (a) Show that the volume goes as $M^{-1}$ and the mean density as $M^2$. (b) With $n_\mathrm{e} = \rho/(2 m_\mathrm{p})$, show that the spacing of the electrons goes as $M^{-2/3}$ and their speed $v = \hbar n_\mathrm{e}^{1/3}/m_\mathrm{e}$ as $M^{2/3}$. (c) Sirius B has $1.018\,M_\odot$, $R = \qty{5634}{km}$ and $\rho = \qty{2.70e9}{kg/m^3}$ (@ex:die-sirius-b-density). Scale these to a white dwarf of $0.6\,M_\odot$. Compare its radius with the measured 8600 and 9100 kilometres of Procyon B and 40 Eridani B. Why does the scaling from Sirius B come out too small?
:::

::: exercise exr:die-electron-speed (Electrons in Sirius B) {level=2 kind=computation}
Sirius B holds $n_\mathrm{e} = \qty{8.1e35}{m^{-3}}$ electrons in each cubic metre (@sec:die-white-dwarfs). (a) Find the spacing $d = n_\mathrm{e}^{-1/3}$, the momentum $p \approx \hbar/d$ and the speed $v = p/m_\mathrm{e}$. What fraction of the speed of light is it? (b) Compare $v$ with the speed of an electron from heat, $\sqrt{3 k_\mathrm{B} T/m_\mathrm{e}}$, at $\qty{1e7}{K}$. Which motion sets the pressure? (c) At what $n_\mathrm{e}$ would this rule give $v = c$? Find the mean density there, with $n_\mathrm{e} = \rho/(2 m_\mathrm{p})$, and compare it with Sirius B.
:::

## Massive stars

::: exercise exr:die-betelgeuse-size (The size of Betelgeuse) {level=1 kind=data}
The disk of Betelgeuse is 42.6 thousandths of an arcsecond across [@montarges2021]. Joyce and her colleagues put the star at 168 parsecs, with a range from 153 to 195 parsecs [@joyce2020]. (a) Find its radius in astronomical units, in metres and in solar radii. (b) Put at the place of the Sun, would it reach the orbit of Mars, at 1.52 au, or of Jupiter, at 5.2 au? (c) How does the range of the distance change the radius? (d) Suppose Betelgeuse has the luminosity of the model in @sec:die-massive-stars, $85000\,L_\odot$. What surface temperature does that give?
:::

::: exercise exr:die-stage-energy (The energy of each step) {level=2 kind=computation}
The binding energy per nucleon is 7.07 MeV for helium 4 and 7.68 MeV for carbon 12. It is 7.98 MeV for oxygen 16 and 8.79 MeV for iron 56 [@wang2021]. Take $\qty{1.661e-27}{kg}$ for the mass of one nucleon. (a) Take three steps: helium 4 to carbon 12, carbon 12 to oxygen 16, and oxygen 16 to iron 56. Find the energy of each, for each nucleon and for each kilogram. (b) Compare each with the $\qty{6.4e14}{J/kg}$ of hydrogen. (c) What fraction of the energy from helium to iron does the first step give? (d) The value 7.07 MeV suggests that hydrogen gives 7.07 MeV for each nucleon when it fuses to helium. The masses of the atoms give $\qty{26.73}{MeV}$ for four hydrogen atoms, 6.68 MeV for each nucleon. A neutron outweighs a hydrogen atom by 0.78 MeV. Explain the difference.
:::

::: exercise exr:die-chandrasekhar-iron (The limit for a core of iron) {level=3 kind=derivation}
@eq:die-chandrasekhar assumes two nucleons for each electron. Write $\mu_\mathrm{e}$ for the number of nucleons for each electron, so that $n_\mathrm{e} = \rho/(\mu_\mathrm{e} m_\mathrm{p})$. (a) Repeat the estimate and show that the largest mass goes as $\mu_\mathrm{e}^{-2}$. (b) Find $\mu_\mathrm{e}$ for iron 56, with 26 protons. Find its limit from the estimate, and by scaling the full value of $1.44\,M_\odot$ for carbon and oxygen. (c) @sec:die-massive-stars gives an iron core of about $1.4\,M_\odot$ before the collapse, above the value of (b). Name one thing the cold theory leaves out that lets the core carry more.
:::
