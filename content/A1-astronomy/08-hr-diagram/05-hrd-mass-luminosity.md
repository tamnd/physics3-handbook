---
title: Mass and luminosity
---

@fig:hrd-mass-luminosity plots the luminosity of the stars of @fig:hrd-mass-radius against their mass, both on log scales. The stars of the main sequence fall close to one straight line. A star twice as heavy as another sends out about 15 times as much light. This section finds that line, reads the main sequence as a line of masses, and sets the limits of the masses at both ends.

## The mass-luminosity relation

The luminosities of @fig:hrd-mass-luminosity need no distance. Each comes from the radius of the star, measured in its eclipses, and the temperature of its surface, read from its spectrum, by @eq:str-luminosity-radius. A straight line on log scales is a power law (math3:S18). The **mass-luminosity relation** says that the luminosity of a star of the main sequence grows as a power of its mass:
$$ \frac{L}{L_\odot} = \left( \frac{M}{M_\odot} \right)^a . $$ {#eq:hrd-mass-luminosity}
The exponent $a$ is the slope of the line on the log scales. It has nothing to do with the size $a$ of an orbit in @sec:hrd-binary-masses.

::: figure fig:hrd-mass-luminosity {fig=a1-08-mass-luminosity width=0.8}
Luminosity against mass, both on log scales, for the stars of detached eclipsing binaries of Torres and others [@torres2010], with their error bars. Filled dots: the 180 stars of the main sequence. Hollow circles, left out of the fit: 4 stars of low surface gravity leaving the main sequence, and 6 stars still contracting towards it. The line is the fit of @lab:hrd-mass-luminosity, with the slope $a = 3.86$. The cross is the Sun.
:::

The fit of the lab below gives $a = 3.86 \pm 0.03$ for the 180 stars of the main sequence. It agrees with the value 3.9 of the OpenStax text [@fraknoi2022, Section 18.2]. The line passes the mass of the Sun at $1.2\,L_\odot$, close to the Sun itself. A tenth of the Sun's mass more gives about 45 percent more light, since $1.1^{3.86} = 1.45$.

The stars scatter about the line by a factor of 1.45 in luminosity, one standard deviation. Their luminosities are measured to about 10 percent, so the scatter is real. Why would two stars of the same mass differ in light? They differ in age and in make-up. A star grows slowly brighter as it burns the hydrogen at its centre. A star with more heavy elements in its gas is fainter at the same mass. The relation holds for the stars of the main sequence only. The stars of @fig:hrd-mass-luminosity that are leaving the main sequence lie above it, and Sirius B, at $1.018\,M_\odot$ and $0.024\,L_\odot$ [@bond2017], lies far below.

No single power fits all masses. Below $1.5\,M_\odot$ the stars of the list give a slope of 4.2, and above $5\,M_\odot$ a slope of 3.2: the line bends. The exponent $a$ is a mean over a range of masses, so a value of $a$ should come with the range it was fitted on.

::: example ex:hrd-ten-solar (A star of ten solar masses)
Find the luminosity of a star of the main sequence with $M = 10\,M_\odot$ from the fit of @lab:hrd-mass-luminosity, $\log_{10}(L/L_\odot) = 0.074 + 3.86 \log_{10}(M/M_\odot)$. Compare it with stars of the list and with the exponent $a = 3.5$.

With $\log_{10} 10 = 1$, $\log_{10}(L/L_\odot) = 0.074 + 3.86 = 3.93$, so $L = 10^{3.93}\,L_\odot = 8600\,L_\odot$. Two stars of the list have nearly this mass. V578 Monocerotis B has $10.3\,M_\odot$ and $\log_{10}(L/L_\odot) = 3.89$, and DW Carinae B has $10.6\,M_\odot$ and 3.91 [@torres2010]. Both send out about $8000\,L_\odot$, close to the fit.

The power law with $a = 3.5$ gives $L = 10^{3.5}\,L_\odot = 3200\,L_\odot$, too low by a factor of 2.7. At ten solar masses a change of 0.4 in $a$ changes $L$ by $10^{0.4} = 2.5$, so the exponent must be known well.
:::

## The main sequence is a sequence of mass

@fig:hrd-ms-mass puts the stars of the list on the HR diagram, with the mass of some of them written beside them. They lie along the main sequence of the mean dwarfs of @fig:hrd-radius-lines, in the order of their masses. The light stars lie at the lower right, and the heavy ones at the upper left. The table gives the spectral types of the stars of the list in each range of mass.

::: figure fig:hrd-ms-mass {fig=a1-08-ms-mass width=0.8}
The 180 stars of the main sequence of @fig:hrd-mass-luminosity on the HR diagram [@torres2010]. Luminosity against effective temperature, both on log scales, with the temperature growing to the left. The numbers give the masses of some stars in solar masses. The line is the main sequence of the mean dwarfs [@pecaut2013].
:::

| Mass ($M_\odot$) | Stars in the list | Spectral types |
| --- | --- | --- |
| 0.2 to 0.9 | 15 | M4 to G7 |
| 0.9 to 1.2 | 24 | K3 to F3 |
| 1.2 to 2 | 67 | K0 to A0, mostly F and A |
| 2 to 4 | 37 | F2 to B6 |
| 4 to 10 | 20 | B7 to B1 |
| 10 to 27 | 17 | B2 to O7 |

The mass sets the place of a star on the main sequence, and the age and the make-up shift it only a little. How steeply does the band climb on the diagram, compared with the lines of equal radius? The same stars give the answer. Their radii grow as $R \propto M^{0.67}$ (@sec:hrd-binary-masses) and their luminosities as $L \propto M^{3.86}$. By @eq:str-luminosity-radius, $T_\mathrm{eff}^4 \propto L/R^2 \propto M^{3.86 - 1.34} = M^{2.52}$, so $T_\mathrm{eff} \propto M^{0.63}$. Along the main sequence, then, $L \propto T_\mathrm{eff}^{3.86/0.63} = T_\mathrm{eff}^{6.1}$. The band of the HR diagram climbs about 6 in $\log_{10} L$ for each step of 1 in $\log_{10} T_\mathrm{eff}$. The lines of equal radius climb only 4.

## From 0.08 to about 150 solar masses

A star has a smallest mass. A ball of gas lighter than about $1/12$ of the Sun, $0.08\,M_\odot$, contracts and warms. Its centre never gets hot enough to fuse protons [@fraknoi2022, Section 18.2]. Such a ball is not a star. The lightest stars of the list, CM Draconis A and B, have 0.23 and $0.21\,M_\odot$ and shine with only $0.005\,L_\odot$.

The heaviest stars are rare and hard to weigh. Figer counted the stars of the Arches cluster near the centre of the Galaxy, a young cluster rich in heavy stars [@figer2005]. From the numbers of the lighter stars he expected several stars above $130\,M_\odot$, and he found none. He set an upper limit near $150\,M_\odot$. The OpenStax text allows that a handful of stars may reach $250\,M_\odot$ [@fraknoi2022, Section 18.2]. Either way, the masses of stars span a factor of about 2000.

The luminosities span far more. Within the list, from CM Draconis B to V3903 Sagittarii A, the mass grows 130 times. The luminosity grows 25 million times, from $0.0049\,L_\odot$ to $1.2 \times 10^5\,L_\odot$. The common stars lie at the light end. Most of the stars within $\qty{10}{pc}$ of the Sun are M dwarfs (@sec:hrd-the-diagram). An M dwarf has less than about half the mass of the Sun [@fraknoi2022, Table 22.1].

## Lab: the slope from the data

::: lab lab:hrd-mass-luminosity (The slope of the mass-luminosity relation) {kind=data data=eclipsing-binaries}
*Goal.* Find the exponent $a$ of @eq:hrd-mass-luminosity, with its uncertainty, from the stars of the main sequence in detached eclipsing binaries.

*Data.* The file `stars.csv` of the data set `eclipsing-binaries` holds the 190 stars of Torres, Andersen and Giménez [@torres2010]. For each star it gives the mass, the radius, the effective temperature, the surface gravity $\log_{10} g$ and $\log_{10}(L/L_\odot)$, each with its error. A flag `pms` marks the stars still contracting towards the main sequence. Keep the 180 stars with $\log_{10} g \geq 3.5$ (in cm/s², the unit of the list) and `pms` equal to 0. This removes the giants, whose surface gravity is low, and the contracting stars. The script `fetch.py` downloads the table again from VizieR and checks it against the stored file.

*Method.* (1) For each star compute $x_i = \log_{10}(M_i/M_\odot)$ and take $y_i = \log_{10}(L_i/L_\odot)$. (2) Fit the straight line $y = b + a x$ by least squares, the straight-line fit of Math 3.0 (math3:P2, Chapter 10):
$$ a = \frac{\sum_i (x_i - \bar x)(y_i - \bar y)}{\sum_i (x_i - \bar x)^2} , \qquad b = \bar y - a \bar x . $$
(3) Compute the scatter of the points about the line, $s = \sqrt{\sum_i (y_i - b - a x_i)^2 / (N - 2)}$. (4) The uncertainty of the slope is $s/\sqrt{\sum_i (x_i - \bar x)^2}$. (5) Plot the residuals $y_i - b - a x_i$ against $x_i$, and fit the stars below and above $1.5\,M_\odot$ apart.

*Analysis.* The 180 stars give $a = 3.857$, $b = 0.074$ and $s = 0.161$. With $\sum_i (x_i - \bar x)^2 = 25.99$, the uncertainty of the slope is $0.161/\sqrt{25.99} = 0.032$:
$$ a = 3.86 \pm 0.03 . $$
The scatter $s$ is four times the median error 0.04 of $\log_{10} L$, so most of it comes from real differences between the stars. The uncertainty therefore uses $s$, not the errors of the list. The errors in the masses, about 1 percent, move $x$ by 0.0043 and $y$ along the line by $3.86 \times 0.0043 = 0.017$, far below $s$.

The residuals are not flat. The 78 stars below $1.5\,M_\odot$ give $a = 4.17 \pm 0.11$, and the 102 stars above give $a = 3.65 \pm 0.04$. The two slopes differ by 0.52, more than four times their combined uncertainty of 0.12, so the line truly bends. The value $3.86 \pm 0.03$ is the best single power over the range 0.2 to $27\,M_\odot$, and the uncertainty is that of this mean slope.

*Comparison.* The OpenStax text gives $L \propto M^{3.9}$ [@fraknoi2022, Section 18.2], within the uncertainty of the fit. For the lifetimes of @sec:hrd-lifetimes, a round value of $a = 3.5$ works better, for a reason given there.
:::

::: check chk:hrd-mass-luminosity
1. Star P has twice the mass of star Q, and both lie on the main sequence. With $a = 3.9$, how many times more luminous is P?
2. A star of the main sequence sends out $100\,L_\odot$. Find its mass with $a = 3.9$.
3. Why does the mass-luminosity relation not hold for Sirius B?
:::
