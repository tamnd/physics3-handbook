---
title: The milestone check
---

The book climbed from a stick in the sun to the age of the universe, one rung at a time. Each rung took its scale from the rung below it. This page walks up the five rungs again with the numbers of the labs and examples. Do each step on paper before you read the result. If a step is difficult, read the section in brackets again.

The numbers of the home labs are simulated readings, not a measurement. Put the numbers of your own runs in their place. The data labs use real data, and you get their numbers when you run them.

## The size of the Earth

*The angle.* In Hanoi on 15 October 2027 the shortest shadow of a stick $\qty{1.000}{m}$ tall was $\qty{0.5647}{m}$ long. So the Sun stood $z = \qty{29.455}{°} \pm \qty{0.057}{°}$ from the zenith at noon (@lab:ems-shadows).

*The circumference.* That day the Sun stood overhead at $\qty{8.421}{°}$ S, $\qty{3257}{km}$ from the parallel of Hanoi. The angle $z$ is the same share of a full turn as the $\qty{3257}{km}$ are of the circumference, so
$$ C = \frac{\qty{360}{°}}{\qty{29.455}{°}} \times \qty{3257}{km} = \qty{39810}{km} \pm \qty{77}{km} , \qquad R = \frac{C}{2\pi} = \qty{6336}{km} \pm \qty{12}{km} . $$

*The comparison.* The circumference through the poles is $\qty{40008}{km}$, 0.5 percent more. Most of the gap is the flattening of the Earth. Even with no error, the method gives $\qty{39820}{km}$ between these two parallels (@sec:ems-size-of-earth).

## The astronomical unit

*The scale.* Kepler's laws give every distance in the Solar System in astronomical units, but not in metres. Radar gives one distance in metres, $d = c\tau/2$. At the inferior conjunction of 23 March 2025 Venus was $\qty{0.2806}{au}$ away, and an echo would have taken $\qty{280}{s}$ (@ex:kep-radar-echo).

*The result.* The echo of 1961 gave $\qty{149598845}{km}$, with an error of $\qty{250}{km}$ [@muhleman1962]. By 2009 the error was $\qty{3}{m}$ [@pitjeva2009]. Since 2012 the astronomical unit is exact, $\const[full]{au}$, and the size of the orbit of the Earth is measured in it (@sec:kep-au).

## The parallax

*With a phone.* Two photos from the ends of a baseline show a tower shifted against a far hill. The shift, corrected for the parallax of the hill, gives $d = \qty{356}{m} \pm \qty{8}{m}$. The map gives $\qty{352}{m}$, so the two agree (@lab:dst-phone-parallax).

*With Gaia.* The baseline is now the orbit of the Earth, $\qty{1}{au}$. The 514 members of the Hyades have the mean parallax $\bar\varpi$ = 21.210 mas ± 0.108 mas. The correction for the zero point of Gaia adds 0.046 mas, which makes 21.256 mas. With the parallax in mas, the distance in parsecs is 1000 divided by it:
$$ d = \frac{1000}{21.256}\ \mathrm{pc} = \qty{47.05}{pc} \pm \qty{0.24}{pc} . $$
The uncertainty is 0.5 percent, or 0.011 magnitudes in the distance modulus (@lab:dst-hyades). A fit of the motions of the same cluster in Gaia DR2 gave $\qty{47.50}{pc} \pm \qty{0.15}{pc}$ [@babusiaux2018]. The two differ by 1.6 times the error of their difference, so they agree.

## The Cepheids

*The law.* Gaia gives the parallaxes of 230 Cepheids of our Galaxy, and so their absolute magnitudes. A weighted fit gives Leavitt's law, @eq:hub-period-luminosity:
$$ M_V = -3.96 - 2.42 \left[ \log_{10}(P/\qty{1}{d}) - 1 \right] , $$
with errors of 0.01 in the zero point and 0.04 in the slope. The stars spread by 0.32 magnitudes about the line, so one Cepheid gives its distance to 15 percent (@sec:hub-cepheids).

*Andromeda.* Hubble's Cepheid V1 in M31 has $P = \qty{31.4}{d}$ and $m_V = 19.4$. The law gives $M_V = -5.16$, so the distance modulus is 24.56 and
$$ d = \qty{10}{pc} \times 10^{24.56/5} = \qty{817}{kpc} \pm \qty{120}{kpc} . $$
Today's value is $\qty{783}{kpc} \pm \qty{25}{kpc}$ [@mcconnachie2012], well inside the error of one star (@ex:hub-andromeda-distance).

*The hidden error.* Two changes moved the zero point of the fit by 0.37 magnitudes, or 19 percent in distance. They were another law of dust and an offset of 0.022 mas in the parallaxes. The spread of the stars averages away, but an error of the zero point does not (@sec:hub-distance-ladder).

## The Hubble law

*The fit.* The redshifts of 11 galaxies of SDSS, against their supernova distances from Cosmicflows-4, give the weighted slope
$$ H = \qty{69.68}{km/(s Mpc)} \pm \qty{1.24}{km/(s Mpc)} , $$
with $\chi^2 = 6.9$ for 10 degrees of freedom (@lab:hub-sdss). The supernovae take their zero point from the Cepheid galaxies, so this rung stands on all the rungs below it.

*The time.* One $\mathrm{km\,s^{-1}\,Mpc^{-1}}$ is $1/(\qty{9.778e11}{yr})$, so the Hubble time is
$$ \frac{1}{H} = \frac{\qty{9.778e11}{yr}}{69.68} = \qty{1.403e10}{yr} \pm \qty{0.025e10}{yr} . $$
The uncertainty of the zero point of the distances adds about 4 percent, or $0.6$ billion years. The model of the Planck team gives $1/H_0 = 14.5$ billion years and the age 13.79 billion years [@planck2020]. The age is shorter than $1/H_0$ because gravity slowed the expansion for most of the past (@sec:bbg-age-and-fate).

| Rung | Where | Result | Today's value |
| --- | --- | --- | --- |
| the Earth | @lab:ems-shadows | $C = \qty{39810}{km} \pm \qty{77}{km}$ | $\qty{39820}{km}$ by the method, $\qty{40008}{km}$ through the poles |
| the astronomical unit | @sec:kep-au | $\qty{149598845}{km} \pm \qty{250}{km}$ (1961) | exact since 2012 |
| the parallax, by phone | @lab:dst-phone-parallax | tower $\qty{356}{m} \pm \qty{8}{m}$ | $\qty{352}{m}$ by the map |
| the parallax, by Gaia | @lab:dst-hyades | Hyades $\qty{47.05}{pc} \pm \qty{0.24}{pc}$ | $\qty{47.50}{pc} \pm \qty{0.15}{pc}$ from DR2 |
| the Cepheids | @ex:hub-andromeda-distance | M31 $\qty{817}{kpc} \pm \qty{120}{kpc}$ | $\qty{783}{kpc} \pm \qty{25}{kpc}$ |
| the Hubble law | @lab:hub-sdss | $1/H = 14.03 \pm 0.25$ billion years | age 13.79 billion years |

## Check yourself

1. Before 2012 the astronomical unit had an error of $\qty{3}{m}$. How large an error does that give for the distance of the Hyades?
2. Why can Gaia not measure the distance of the Andromeda Galaxy by its parallax?
3. Suppose the zero point of Leavitt's law were 0.1 magnitudes brighter. What would the lab give for $H$ and for $1/H$?

Answers. 1. A parallax gives a distance in astronomical units, so the share of the error is the same: $3/(1.496 \times 10^{11}) = 2.0 \times 10^{-11}$. For $\qty{47.05}{pc}$ that is $\qty{29000}{km}$, against the error of $\qty{0.24}{pc}$, or $\qty{7.4e12}{km}$. 2. At $\qty{783}{kpc}$ the parallax is $1/783\,000$ of an arcsecond, 0.0013 mas. The best parallaxes of Gaia have errors near 0.02 mas, fifteen times larger. 3. Every Cepheid would be 0.1 magnitudes brighter, so every distance grows by $10^{0.02} = 1.047$. The velocities stay, so $H = 69.68/1.047 = \qty{66.5}{km/(s Mpc)}$ and $1/H = 14.7$ billion years.
