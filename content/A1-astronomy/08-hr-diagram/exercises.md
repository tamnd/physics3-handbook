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

::: figure fig:hrd-exr-bv {fig=a1-08-exr-bv width=0.8}
The colour $B - V$ of a black body through the bands of @fig:tel-passbands against its temperature, on a log scale that grows to the right (@exr:hrd-bv-limit). The dashed line is the limit as the temperature grows without bound.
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

::: figure fig:hrd-exr-stars {fig=a1-08-exr-stars width=0.8}
An HR diagram with five stars marked A to E and the main sequence of the mean dwarfs [@pecaut2013] (@exr:hrd-five-stars). The axes are those of @fig:hrd-radius-lines, without the lines of equal radius.
:::

::: exercise exr:hrd-how-far (How far can the eye see a star?) {level=2 kind=estimation}
The eye sees stars down to about $m_V = 6$ in a dark sky. Neglect the dust. (a) Up to what distance can it see a K5 dwarf with $M_V = 7.3$, the Sun with $M_V = 4.81$, and Rigel with $M_V = -6.9$? (b) By what factor does the volume in which the eye sees Rigel exceed the volume for the K5 dwarf? (c) Use (b) to explain the two groups of @fig:hrd-russell.
:::

::: exercise exr:hrd-equal-radius (Along a line of equal radius) {level=2 kind=computation}
(a) Two stars have the same radius. One has $T_\mathrm{eff} = \qty{3000}{K}$ and the other $\qty{12000}{K}$. Find the ratio of their luminosities. (b) On a diagram of $\log_{10} L$ against $\log_{10} T_\mathrm{eff}$, show from @eq:str-luminosity-radius that every line of equal radius has a slope of 4. (c) How far apart, in $\log_{10} L$, are the lines of $1\,R_\odot$ and $100\,R_\odot$?
:::

::: exercise exr:hrd-betelgeuse-angle (The angle of Betelgeuse) {level=3 kind=computation}
Betelgeuse has a radius of $764\,R_\odot$ and lies at $\qty{168}{pc}$ [@joyce2020]. (a) Find the angle that its diameter spans in the sky, in arcseconds. (b) Stars twinkle and blur to about 1 arcsecond in the air above a good site. How many times smaller is the disk of Betelgeuse? (c) The Sun at the same distance would span how many arcseconds?
:::

## Weighing stars

::: exercise exr:hrd-visual-binary (A binary seen face on) {level=2 kind=data}
@fig:hrd-exr-visual shows the orbit of star B around star A in a visual binary whose orbit we see face on. The dots mark star B every 5 years. The parallax of the pair is $\qty{0.100}{″}$. (a) Read the major axis of the ellipse on the grid, and find the semi-major axis $a$ in arcseconds and in astronomical units. (b) Read the period. (c) Find the total mass from @eq:hrd-third-law. (d) Star A moves on its own small ellipse around the centre of mass, with a semi-major axis of $\qty{0.60}{″}$. Find the mass of each star. (e) Why are the dots far apart near star A and close together on the far side?
:::

::: figure fig:hrd-exr-visual {fig=a1-08-exr-visual width=0.8}
The relative orbit of star B around star A in a visual binary seen face on, with the offsets in arcseconds (@exr:hrd-visual-binary). The numbers give the time in years after the first dot.
:::

::: exercise exr:hrd-tilted-orbit (The tilt of the orbit) {level=2 kind=computation}
The binary of @ex:hrd-sb-masses shows no eclipses, so we do not know the inclination $i$. (a) With $i = \qty{60}{°}$, find the two masses from @eq:hrd-sb-mass and @eq:hrd-mass-ratio. (b) Does the ratio of the masses depend on $i$? (c) Explain why, without $i$, the velocity curves give only lower limits on the masses.
:::

::: exercise exr:hrd-eclipse-times (Two radii from four contacts) {level=2 kind=data}
@fig:hrd-exr-eclipse shows the deeper dip of an eclipsing binary seen edge on, with the darkening of the limbs neglected. The velocity curves of the pair give a relative speed of $\qty{150}{km/s}$. (a) Read the times of the four contacts. (b) Find the radii of the two stars from @eq:hrd-eclipse-radii. (c) In this dip the small star passes in front of the large one, and the light falls by 0.30 at the bottom. What share of the light of the pair comes from the large star?
:::

::: figure fig:hrd-exr-eclipse {fig=a1-08-exr-eclipse width=0.8}
The deeper dip of an eclipsing binary seen edge on, as a fraction of the light outside the dip, against the time in hours (@exr:hrd-eclipse-times). The grid has lines every half hour and every 0.05 in light.
:::

::: exercise exr:hrd-eclipse-chance (How often a binary eclipses) {level=3 kind=estimation}
The orbits of binaries point in random directions. For circular orbits of radius $a$, the stars eclipse each other when $\cos i < (R_1 + R_2)/a$, and $\cos i$ is spread evenly from 0 to 1. (a) Show that the chance of eclipses is $(R_1 + R_2)/a$. (b) Find it for the binary of @ex:hrd-sb-masses, with $a = 18.7\,R_\odot$. (c) Find it for Sirius, with $a = \qty{19.8}{au}$, $R_\mathrm{A} = 1.71\,R_\odot$ and $R_\mathrm{B} = 0.008\,R_\odot$, and $\qty{1}{au} = 215\,R_\odot$. (d) Explain why most of the known eclipsing binaries have periods of days, not years.
:::

## Mass and luminosity

::: exercise exr:hrd-sirius-relation (Sirius A against the relation) {level=1 kind=computation}
Sirius A has a mass of $2.063\,M_\odot$ (@ex:hrd-sirius-mass) and a luminosity of $24.74\,L_\odot$ [@bond2017]. (a) Predict its luminosity from the fitted line of @lab:hrd-mass-luminosity, $\log_{10}(L/L_\odot) = 0.074 + 3.857 \log_{10}(M/M_\odot)$. (b) By how much, in $\log_{10} L$, does the measured value differ from the line? Compare with the scatter $s = 0.161$ of the lab.
:::

::: exercise exr:hrd-slopes (The bend of the relation) {level=3 kind=data}
Use the file `stars.csv` of the data set `eclipsing-binaries`, and keep the 180 stars of the main sequence of @lab:hrd-mass-luminosity. (a) Fit the slope $a$ separately for the stars below $1.5\,M_\odot$, from 1.5 to $5\,M_\odot$, and above $5\,M_\odot$, with the uncertainty of each slope. (b) Describe how the relation bends. (c) By the slope of the heaviest group, how many times more luminous is a star of $20\,M_\odot$ than one of $10\,M_\odot$? Compare with the factor that $a = 3.86$ gives.
:::

## Lifetimes and clusters

::: exercise exr:hrd-b-star-life (The life of a B star) {level=1 kind=computation}
A B star of the main sequence has a mass of $6\,M_\odot$. (a) By what factors do its fuel and its luminosity exceed those of the Sun, with $a = 3.5$? (b) Find its main-sequence lifetime from @eq:hrd-lifetime. (c) The Pleiades are about 110 million years old [@babusiaux2018]. Compare, and say where the stars of $6\,M_\odot$ of the Pleiades should sit on the diagram.
:::

::: exercise exr:hrd-mystery-cluster (The age of a cluster) {level=2 kind=data}
@fig:hrd-exr-cluster shows the HR diagram of a made-up open cluster, with no dust in front of it. (a) Read the absolute magnitude $M_G$ at the turn-off. (b) Follow the steps of @ex:hrd-cluster-age to find the luminosity, the mass and the main-sequence lifetime of the stars at the turn-off. Then find the age of the cluster. (c) Suppose you read the turn-off 0.3 magnitudes too faint. How does the age change?
:::

::: figure fig:hrd-exr-cluster {fig=a1-08-exr-cluster width=0.8}
The HR diagram of a made-up open cluster, absolute magnitude $M_G$ against colour $G_\mathrm{BP} - G_\mathrm{RP}$ (@exr:hrd-mystery-cluster). The grid has lines every magnitude and every half magnitude of colour.
:::

::: exercise exr:hrd-globular (An old turn-off) {level=2 kind=computation}
The stars at the turn-off of a globular cluster have a mass of $0.9\,M_\odot$. (a) Find the age of the cluster from @eq:hrd-lifetime. (b) Compare it with the age of the Universe, 13.8 billion years [@planck2020]. (c) Near $1\,M_\odot$, @eq:hrd-lifetime is good to about 15 percent. What range of ages does that allow, and what does the range say about the rule?
:::

## The lab

::: exercise exr:hrd-faint-source (A source between the groups) {level=1 kind=computation sim=hrdiagram}
A source of Gaia DR3 has $G = 19.50$, $\varpi = 12.5$ mas, $\sigma_\varpi = 1.0$ mas and $G_\mathrm{BP} - G_\mathrm{RP} = 2.23$. (a) Find $M_G$ and $\sigma_{M_G}$ from @eq:hrd-gaia-mg and @eq:hrd-gaia-error. (b) Does it pass the cut of @lab:hrd-gaia, and in which group do the borders of the lab put it? (c) The mean M2 V dwarf has the same colour and $M_G = 9.29$ [@pecaut2013]. Find how many times $\sigma_{M_G}$ the source lies below it, and say what it suggests.
:::

::: exercise exr:hrd-cut-shares (The share of white dwarfs) {level=2 kind=data sim=hrdiagram}
Use the table of the cuts in @lab:hrd-gaia. (a) Find the share of white dwarfs among the stars kept at each of the five cuts. (b) From the cut of 5 percent to that of 10 percent, find how many stars join. Find what fraction of them fall below the line of the white dwarfs. (c) Run the program `hrdiagram` with `-cut 0.075` and with `-cut 0.08`. Find the share at each, and compare it with the 5 to 6 percent of @fig:hrd-gaia-100pc.
:::

::: exercise exr:hrd-hyades-depth (Each star needs its own parallax) {level=2 kind=estimation}
The Hyades lie at $\qty{47.15}{pc}$ and spread in depth by $\qty{5.4}{pc}$ on each side, @lab:dst-hyades. (a) Suppose you gave every member the distance of the cluster. Find the spread in $M_G$ that the depth would cause, from @eq:hrd-gaia-error with $\sigma_d/d$ in place of $\sigma_\varpi/\varpi$. (b) Compare it with the spread of about 0.16 mag on each side in @lab:hrd-gaia. (c) A pair of equal stars that Gaia sees as one source lies 0.75 mag from the single stars of its colour. Say on which side of the band, and look for such pairs in @fig:hrd-lab-hyades.
:::
