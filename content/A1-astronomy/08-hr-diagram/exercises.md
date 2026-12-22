---
title: Problems
---

Give each answer with the number of significant figures of the data. Take $T_\mathrm{eff} = \qty{5772}{K}$, $L_\odot = \qty{3.828e26}{W}$, $R_\odot = \const{R_sun}$ and $M_{\mathrm{bol},\odot} = 4.74$ for the Sun, $k_\mathrm{B} = \const{k_B}$ and $\qty{1}{pc} = \qty{3.0857e16}{m}$, unless the problem gives other values.

## Colour and temperature

::: exercise exr:hrd-two-colours (Two thermometer readings) {level=1 kind=computation}
Two stars of the main sequence have $B - V = 0.30$ and $B - V = 0.80$, with no dust in front of them. (a) Which is hotter? (b) Find the temperature of each from @eq:hrd-ballesteros. (c) Into which spectral classes of the table of @sec:hrd-spectral-classes do they fall?
:::

::: exercise exr:hrd-bv-limit (Why B - V fails for the hottest stars) {level=2 kind=data}
@fig:hrd-exr-bv shows $B - V$ of a black body against its temperature. (a) Read $B - V$ at $\qty{5772}{K}$, $\qty{30000}{K}$ and $\qty{100000}{K}$. (b) By how much does $B - V$ change from $\qty{30000}{K}$ to $\qty{100000}{K}$? By how much from $\qty{5000}{K}$ to $\qty{6000}{K}$? Compare the two changes with the factors in temperature. (c) Use Wien's law, @eq:spc-wien, to explain why the line flattens at high temperatures.
:::

::: figure fig:hrd-exr-bv {fig=a1-08-exr-bv width=0.75}
The colour $B - V$ of a black body through the bands of @fig:tel-passbands against its temperature, on a log scale that grows to the right (@exr:hrd-bv-limit). The dashed line is the limit at very high temperature.
:::

::: exercise exr:hrd-bolometric (The whole light of two stars) {level=2 kind=computation}
Star P is a hot star with $M_V = -2.0$ and $BC_V = -2.5$. Star Q is a cool dwarf with $M_V = 9.0$ and $BC_V = -1.2$. (a) Find $M_\mathrm{bol}$ and $L/L_\odot$ for each from @eq:hrd-bc and @eq:hrd-bol-luminosity. (b) By what factor would you get $L$ wrong for each if you used $M_V$ in place of $M_\mathrm{bol}$?
:::

## Spectral classes

::: exercise exr:hrd-four-spectra (Four spectra to sort) {level=1 kind=data}
@fig:hrd-exr-spectra shows the spectra of four stars of the main sequence, drawn in the same way as @fig:hrd-class-spectra. (a) Put the four stars in order from the hottest to the coolest. (b) Give each a spectral class, and say which lines you used.
:::

::: figure fig:hrd-exr-spectra {fig=a1-08-exr-spectra width=1}
The visible spectra of four stars of the main sequence, numbered 1 to 4, with the same model of the lines as @fig:hrd-class-spectra (@exr:hrd-four-spectra). A wider stroke marks a stronger line. The lines carry no names.
:::

::: exercise exr:hrd-hot-hydrogen (Hydrogen in a B star) {level=2 kind=computation}
(a) Find the factor $e^{-\Delta E / k_\mathrm{B} T}$ for the level $n = 2$ of hydrogen, with $\Delta E = \qty{10.2}{eV}$, at $\qty{20000}{K}$ and at $\qty{9700}{K}$. (b) By your answer, a B star of $\qty{20000}{K}$ should show much stronger Balmer lines than an A0 star. Yet its lines are weaker. Explain why.
:::

::: exercise exr:hrd-two-k0 (A giant and a dwarf of class K0) {level=2 kind=computation}
Two stars are both of class K0, so they have nearly the same temperature and the same bolometric correction. The giant has $M_V = 0.7$ and the dwarf $M_V = 5.9$. (a) How many times more luminous is the giant? (b) How many times larger is its radius? (c) Which of the two has the narrower lines, and why?
:::

## The diagram

::: exercise exr:hrd-five-stars (Five stars on the diagram) {level=2 kind=data}
@fig:hrd-exr-stars marks five stars A to E on an HR diagram. Their temperatures and luminosities are: A $\qty{20000}{K}$ and $0.001\,L_\odot$, B $\qty{4000}{K}$ and $300\,L_\odot$, C $\qty{3500}{K}$ and $2 \times 10^5\,L_\odot$, D $\qty{6000}{K}$ and $1.2\,L_\odot$, E $\qty{3200}{K}$ and $0.005\,L_\odot$. (a) Name the group of the diagram to which each belongs. (b) Find the radius of each from @eq:hrd-radius. (c) Which star has nearly the radius of the Sun? Which one would reach past the orbit of the Earth?
:::

::: figure fig:hrd-exr-stars {fig=a1-08-exr-stars width=0.75}
An HR diagram with five stars marked A to E and the main sequence of the mean dwarfs [@pecaut2013] (@exr:hrd-five-stars). The axes are those of @fig:hrd-radius-lines, without the lines of equal radius.
:::

::: exercise exr:hrd-how-far (How far can the eye see a star?) {level=2 kind=estimation}
The eye sees stars down to about $m_V = 6$ in a dark sky. Neglect the dust. (a) Up to what distance can it see a K5 dwarf with $M_V = 7.3$, the Sun with $M_V = 4.81$, and Rigel with $M_V = -6.9$? (b) By what factor does the volume in which the eye sees Rigel exceed the volume for the K5 dwarf? (c) Use (b) to explain the two groups of @fig:hrd-russell.
:::

::: exercise exr:hrd-equal-radius (Along a line of equal radius) {level=2 kind=computation}
(a) Two stars have the same radius. One has $T_\mathrm{eff} = \qty{3000}{K}$ and the other $\qty{12000}{K}$. Find the ratio of their luminosities. (b) Show from @eq:str-luminosity-radius that, on a diagram of $\log_{10} L$ against $\log_{10} T_\mathrm{eff}$, every line of equal radius rises by 4 for each step of 1 in $\log_{10} T_\mathrm{eff}$. (c) How far apart, in $\log_{10} L$, are the lines of $1\,R_\odot$ and $100\,R_\odot$?
:::

::: exercise exr:hrd-betelgeuse-angle (The angle of Betelgeuse) {level=3 kind=computation}
Betelgeuse has a radius of $764\,R_\odot$ and lies at $\qty{168}{pc}$ [@joyce2020]. (a) Find the angle that its diameter spans in the sky, in arcseconds. (b) Stars twinkle and blur to about 1 arcsecond in the air above a good site. How many times smaller is the disc of Betelgeuse? (c) The Sun at the same distance would span how many arcseconds?
:::
