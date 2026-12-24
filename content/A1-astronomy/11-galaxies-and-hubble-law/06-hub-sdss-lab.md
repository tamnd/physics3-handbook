---
title: "Lab: the Hubble law from SDSS spectra"
---

@sec:hub-hubble-law fitted the law to 988 galaxies of one catalogue. In this lab you build it yourself from two sources. The distances come from type Ia supernovae in Cosmicflows-4 [@tully2023]. The velocities come from spectra of the Sloan Digital Sky Survey, which anyone can open and measure [@york2000; @almeida2023]. You find the redshift of one galaxy from its H-alpha line. Then you fit the law to 11 galaxies and test whether the scatter matches the errors.

## Two catalogues and a sample

The data set `sdss-galaxies` joins two catalogues. From Cosmicflows-4 it takes the galaxies whose distance modulus comes from a type Ia supernova, with its error [@tully2023]. From Data Release 18 of SDSS it takes the spectrum and the redshift of the same galaxy, found within 1 arcsec of its position [@almeida2023].

A rule chose the galaxies before any fit. The spectrum must be that of a galaxy that forms stars, so that H-alpha is bright. The error of the distance modulus must be at most 0.15 mag. The rule then cuts the range from 40 to $\qty{260}{Mpc}$ into bins of $\qty{20}{Mpc}$ and keeps in each bin the galaxy with the smallest error. Of 66 candidates, 11 remain, from 44.9 to $\qty{240.2}{Mpc}$. The rule never looks at the velocities, so it cannot pick the galaxies that fit a line well.

Why start at $\qty{40}{Mpc}$? Each galaxy has a peculiar velocity of a few hundred kilometres per second on top of the expansion. At $\qty{40}{Mpc}$ the expansion gives about $\qty{2800}{km/s}$, and a peculiar velocity of $\qty{300}{km/s}$ is 11 percent of that. At $\qty{240}{Mpc}$ it is 2 percent. Nearer galaxies would add scatter and little else.

The redshifts of SDSS are heliocentric: they are measured from the Sun. The velocities of @fig:hub-modern-law are measured against the cosmic microwave background instead. The two differ by the motion of the Sun, a few hundred kilometres per second, which Hubble fitted in @eq:hub-solar-fit. In this lab that motion is one more part of the scatter.

## A redshift from a spectrum

@fig:hub-sdss-spectrum shows the spectrum of the galaxy MCG 10-16-037, the third of the sample. Its bright lines come from gas that young hot stars heat. The tallest are H-alpha near $\qty{671}{nm}$ and a line of doubly ionised oxygen, [O III], near $\qty{512}{nm}$. The smaller line near $\qty{497}{nm}$ is H-beta, and the two small lines beside H-alpha are nitrogen, [N II]. Every line sits far to the red of its place at rest.

SDSS gives its wavelengths in vacuum, while @sec:spc-lines gives them in air. In vacuum each wavelength is larger by the factor 1.000277 of that section. So H-alpha at rest lies at $656.28 \times 1.000277 = \qty{656.46}{nm}$.

::: figure fig:hub-sdss-spectrum {fig=a1-11-sdss-spectrum width=1}
The spectrum of the galaxy MCG 10-16-037 from SDSS DR18, plate 950, fibre 338, in the data set `sdss-galaxies` [@almeida2023]. The wavelengths are in vacuum. (a) The whole range, 380 to 720 nm. The dashed lines mark H-beta and H-alpha at rest, and the arrows lead to the lines as observed. (b) The part near H-alpha: the line moves from 656.46 to 670.93 nm, a shift of 14.47 nm.
:::

::: example ex:hub-lab-redshift (The redshift of MCG 10-16-037)
The centre of the H-alpha line of MCG 10-16-037 lies at $\qty{670.93}{nm}$ in vacuum, @fig:hub-sdss-spectrum. Find its redshift, its velocity and its distance by the Hubble law with $H_0 = \qty{69.68}{km/(s Mpc)}$, the fit of this lab.

By @eq:spc-redshift,
$$ z = \frac{\qty{670.93}{nm}}{\qty{656.46}{nm}} - 1 = 0.02204 . $$
Then $v = c z = 299\,792 \times 0.02204 = \qty{6607}{km/s}$, and by @eq:hub-hubble-law
$$ d = \frac{v}{H_0} = \frac{\qty{6607}{km/s}}{\qty{69.68}{km/(s Mpc)}} = \qty{94.8}{Mpc} . $$
SDSS gives $z = 0.02203$, or $\qty{6604}{km/s}$, from many lines at once. One pixel of the spectrum near H-alpha is $\qty{0.16}{nm}$ wide, about $\qty{70}{km/s}$. The two answers agree to a small part of a pixel, because many pixels share the light of the line. Cosmicflows-4 puts the galaxy at $\qty{93.0}{Mpc} \pm \qty{5.1}{Mpc}$, so the two distances agree within the error.
:::

## Weights for the fit

Each point has an error on both axes. The distance modulus has an error of 0.10 to 0.13 mag, so by @eq:hub-error-sum each distance is uncertain by 4.6 to 6.0 percent. The velocity from SDSS is good to a few kilometres per second, but the peculiar velocity adds about $\qty{300}{km/s}$. A weighted fit gives the galaxy $i$ the variance
$$ \sigma_i^2 = \sigma_{v,i}^2 + \sigma_\mathrm{p}^2 + H^2 \sigma_{d,i}^2 , $$ {#eq:hub-lab-variance}
where $\sigma_{v,i}$ is the error of the velocity, $\sigma_\mathrm{p} = \qty{300}{km/s}$ the spread of the peculiar velocities and $\sigma_{d,i}$ the error of the distance. The last term carries the error of the distance into velocity along the line. The slope and its error are
$$ H = \frac{\sum_i d_i v_i/\sigma_i^2}{\sum_i d_i^2/\sigma_i^2} , \qquad \sigma_H = \frac{1}{\sqrt{\sum_i d_i^2/\sigma_i^2}} . $$ {#eq:hub-weighted-slope}
Since $\sigma_i$ holds $H$, the fit repeats until $H$ stops changing. With all $\sigma_i$ equal, it becomes the plain fit of @eq:hub-slope.

For NGC 4332, at $\qty{44.9}{Mpc}$, the term $H \sigma_d$ is $\qty{146}{km/s}$, less than the peculiar velocity of $\qty{300}{km/s}$. For the farthest galaxy, at $\qty{240.2}{Mpc}$, it is $\qty{773}{km/s}$. Near galaxies are limited by their peculiar velocities, far ones by the error of the distance.

How do you know whether the errors are right? Add up the squares of the residuals, each over its variance:
$$ \chi^2 = \sum_i \frac{(v_i - H d_i)^2}{\sigma_i^2} . $$ {#eq:hub-chi2}
If the errors are right, each term is about 1 on average. With $n$ points and one fitted slope, $\chi^2$ should lie near $n - 1$, the degrees of freedom, give or take $\sqrt{2(n-1)}$. For the 11 galaxies of the lab that is $10 \pm 4.5$.

## The lab

::: lab lab:hub-sdss (The Hubble law from SDSS spectra) {kind=data data=sdss-galaxies}
*Goal.* Measure the Hubble constant from 11 galaxies, with the velocities from SDSS spectra and the distances from type Ia supernovae. Find its error, and test whether the scatter matches the errors.

*Data.* The file `galaxies.csv` of the data set `sdss-galaxies` has one row per galaxy [@tully2023; @almeida2023]. Each row gives the name, the position, the plate, date and fibre of the spectrum, and the redshift `z_sdss` with its error. It also gives the distance modulus `dm_snia` of Cosmicflows-4 and the distance `d_mpc`, each with its error. The folder `spectra` holds each spectrum as a table of wavelength in vacuum, flux and error. The redshifts are heliocentric.

*Method.* (1) For one galaxy, find H-alpha in the spectrum near $656.46\,(1 + z)$ nm. Take the centre of the line as the mean wavelength, weighted by the flux above the continuum. (2) Find $z$ by @eq:spc-redshift and compare it with `z_sdss`. (3) Set $v = c z$ for each galaxy, from `z_sdss`. (4) Plot $v$ against $d$, with the errors of $d$. (5) Fit the line through the origin by @eq:hub-slope, then by @eq:hub-weighted-slope with $\sigma_\mathrm{p} = \qty{300}{km/s}$. (6) Find the residuals $v - H d$, $\chi^2$ by @eq:hub-chi2 and $t_H = 1/H$ by @eq:hub-hubble-time. A spreadsheet can do steps 3 to 6, and the program `hubblefit` of @sim:hub-hubblefit does them in Go.

*Results.* The H-alpha lines of the 11 galaxies give $z$ within $\qty{18}{km/s}$ of those of SDSS. The rms difference is $\qty{7}{km/s}$, a tenth of a pixel. The plain fit gives $H = \qty{70.21}{km/(s Mpc)} \pm \qty{0.93}{km/(s Mpc)}$. The weighted fit gives $H = \qty{69.68}{km/(s Mpc)} \pm \qty{1.24}{km/(s Mpc)}$, with $\chi^2 = 6.9$ for 10 degrees of freedom. That lies within $10 \pm 4.5$, so the errors of @eq:hub-lab-variance account for the scatter. The Hubble time is $1/H = \qty{1.40e10}{yr}$.

@fig:hub-lab-fit shows the points and the residuals. The rms residual is $\qty{487}{km/s}$, and the residuals run from $\qty{-729}{km/s}$ to $\qty{+1004}{km/s}$. The largest, $\qty{+1004}{km/s}$, belongs to PGC 4401478 at $\qty{225.2}{Mpc}$. Its distance has the largest error of the sample, $\qty{13.5}{Mpc}$, worth $\qty{941}{km/s}$, so it lies about one standard deviation from the line. NGC 4332, at $\qty{44.9}{Mpc}$, moves $\qty{364}{km/s}$ slower than the line. That is the largest residual for its velocity, 12 percent, as the cut at $\qty{40}{Mpc}$ expects.

::: figure fig:hub-lab-fit {fig=a1-11-lab-fit width=1}
The Hubble law from the 11 galaxies of the lab, in the data set `sdss-galaxies` [@tully2023; @almeida2023]. (a) The velocity $v = c z$ from the heliocentric redshift of SDSS, against the supernova distance of Cosmicflows-4 with its error. The line is the weighted fit $v = \qty{69.68}{km/(s Mpc)}\, d$. (b) The residuals $v - H d$. Each bar is $H \sigma_d$, the error of the distance carried into velocity. The band marks $\pm\qty{300}{km/s}$, the spread of the peculiar velocities. NGC 4332 is the nearest galaxy.
:::

*Comparison.* The fit of all 988 supernova galaxies in @sec:hub-hubble-law gives $\qty{73.39}{km/(s Mpc)} \pm \qty{0.17}{km/(s Mpc)}$. The lab is lower by 3.7, three times its own error. Both use the same distances, so the zero point of Cosmicflows-4 cannot cause the gap. Two things differ: the velocities of the lab are measured from the Sun, and those of the 988 against the cosmic background. The lab also has only 11 galaxies, chosen for small errors of the distance and not at random. A gap of three errors seldom arises by chance, and this lab cannot tell which cause is larger.

Cosmicflows-4 itself gives $H_0 = \qty{74.6}{km/(s Mpc)} \pm \qty{0.8}{km/(s Mpc)}$ from its scatter, with a possible systematic error of about 3 [@tully2023]. The lab carries that systematic error too, since its distances rest on the same zero point. A shift of the zero point by 0.1 mag would move the lab's value by nearly 5 percent, by @eq:hub-zero-point. So the lab cannot decide between the 67.4 of Planck and the 73.04 of SH0ES in @sec:hub-distance-ladder.

*What the method cannot do.* The lab measures no distance: every distance comes from Cosmicflows-4 and its zero point, through the rungs of @fig:hub-ladder. Eleven galaxies give an error of 1.8 percent, but the zero point is worth about 4 percent. The velocity $c z$ is the plain velocity only at small $z$. At $z = 0.057$, the largest of the sample, the first correction of @sec:hub-hubble-law is about 4 percent (Chapter 12). The peculiar velocities and the motion of the Sun limit each galaxy to a few hundred kilometres per second.
:::
