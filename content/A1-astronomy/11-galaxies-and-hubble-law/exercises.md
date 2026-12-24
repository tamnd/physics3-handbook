---
title: Problems
---

Give each answer with the number of significant figures of the data. Take $\qty{1}{pc} = 3.2616$ light-years and leave out the dimming by dust, unless the problem says otherwise. Use @eq:hub-period-luminosity for the law of the Cepheids.

## Island universes

::: exercise exr:hub-light-time (Old light) {level=1 kind=computation}
(a) How many years ago did the light that you see from M31, at $\qty{783}{kpc}$, leave it? (b) Answer the same for the Large Magellanic Cloud, at $\qty{51}{kpc}$ [@mcconnachie2012].
:::

::: exercise exr:hub-old-distances (Three distances of Andromeda) {level=1 kind=computation}
Öpik put M31 at $\qty{450}{kpc}$ in 1922 and Hubble at $\qty{275}{kpc}$ in 1929; today's value is $\qty{783}{kpc}$. (a) What fraction of today's distance did each find? (b) Shapley's Galaxy was $\qty{60}{kpc}$ across. How many of its diameters away does M31 lie, at Hubble's distance and at today's?
:::

::: exercise exr:hub-nebula-size (The size of a spiral) {level=2 kind=computation}
A spiral nebula spans $\qty{3}{°}$ on a photograph of long exposure. (a) Find its diameter if it lies at $\qty{10}{kpc}$, inside Shapley's Galaxy, at Hubble's $\qty{275}{kpc}$ and at $\qty{783}{kpc}$. (b) Compare each with the two Galaxies of @fig:hub-debate. Which distances make the spiral a galaxy like ours?
:::

::: exercise exr:hub-novae (Novae at three distances) {level=2 kind=computation}
The novae of M31 peak near $m = 16.5$ [@hubble1929m31, p. 103]. Find their absolute magnitude at the peak in three cases. (a) M31 lies at $\qty{20}{kpc}$, within Shapley's Galaxy. (b) It has Hubble's distance modulus of 22.2. (c) It lies at today's $\qty{783}{kpc}$. (d) By what factor is a nova of (c) more luminous at its peak than one of (a)? Why could the novae not settle the debate?
:::

::: exercise exr:hub-triangulum (Can you see M33?) {level=2 kind=computation}
The spiral M33, in Triangulum, has $M_V = -18.8$ and lies at $\qty{809}{kpc}$ [@mcconnachie2012]. (a) Find its apparent magnitude $m_V$. (b) At a dark place the eye sees stars to about magnitude 6. Could you see M33 there? Why is it much harder to see than a star of the same magnitude?
:::

## Leavitt's law

::: exercise exr:hub-leavitt-read (Read Leavitt's line) {level=1 kind=data}
@fig:hub-exr-leavitt shows Leavitt's 25 stars at mean light with the line of the fit. (a) Read the mean magnitude of a Cepheid of 10 days. (b) A Cepheid of the same cloud has mean magnitude 13.0. Read its period. (c) By how many magnitudes do Cepheids of 3 days and of 30 days differ, and what is their ratio of flux?
:::

::: figure fig:hub-exr-leavitt {fig=a1-11-exr-leavitt width=0.8}
Leavitt's 25 Cepheids of the Small Magellanic Cloud at mean light [@leavitt1912], against $\log_{10}(P/\qty{1}{d})$, brighter upwards. Mean light is the mean of the magnitudes at maximum and at minimum. The grid lines are 0.1 apart in $\log_{10} P$ and 0.2 apart in magnitude. The line is the fit of @lab:hub-leavitt (@exr:hub-leavitt-read).
:::

::: exercise exr:hub-trial-period (The right period) {level=2 kind=data}
@fig:hub-exr-period folds the 52 Gaia magnitudes of Z Lac, measured over 992 days, with three trial periods. (a) Which panel gives one smooth curve? (b) How many cycles fit into 992 days with each of the three periods? (c) By what fraction of a cycle do the last points shift against the first with each wrong period, compared with the right one? Explain the panels with your answer.
:::

::: figure fig:hub-exr-period {fig=a1-11-exr-period width=1}
The 52 Gaia DR3 magnitudes of Z Lacertae in $G$ [@vallenari2023], brighter upwards. They are folded with the trial periods (a) 10.80 days, (b) 10.97 days and (c) 10.886 days (@exr:hub-trial-period).
:::

::: exercise exr:hub-far-cepheid (A Cepheid in a far galaxy) {level=2 kind=computation}
A Cepheid in a galaxy has a period of 30 days and a mean magnitude $m_V = 20.0$. (a) Find its absolute magnitude and its distance. (b) Real Cepheids scatter about the law by 0.32 magnitudes. Between which distances does the true distance probably lie?
:::

::: exercise exr:hub-many-cepheids (Many Cepheids are better than one) {level=3 kind=estimation}
(a) An error of 0.1 magnitude in a distance modulus changes the distance by what factor? (b) One Cepheid gives a distance modulus with a scatter of 0.32 magnitudes. The mean of $N$ Cepheids in the same galaxy has a scatter $0.32/\sqrt{N}$. How many Cepheids give a modulus to 0.1 magnitude? To 0.05? (c) Which errors does a larger $N$ not reduce?
:::

::: exercise exr:hub-pulsation-radius (A larger star) {level=3 kind=computation}
Two Cepheids have the same mass, and the second has twice the radius of the first. (a) By @eq:hub-pulsation, by what factor is its period longer? (b) At the same temperature, how many magnitudes brighter would it be? (c) How many magnitudes brighter does @eq:hub-period-luminosity make it, for the period of (a)? Why might (b) and (c) differ?
:::

## A zoo of galaxies

::: exercise exr:hub-scale-model (The Local Group in a room) {level=1 kind=computation}
Build a model of the Local Group with the Sun at one wall and M31 at $\qty{1}{m}$ from it. Use the distances of @fig:hub-exr-local. (a) Where do the two Magellanic Clouds, M33 and NGC 300 go? (b) In this model, how wide is a galaxy $\qty{30}{kpc}$ across?
:::

::: figure fig:hub-exr-local {fig=a1-11-exr-local width=1}
The distances of seven galaxies from the Sun, in kiloparsecs on a logarithmic scale [@mcconnachie2012] (@exr:hub-scale-model).
:::

::: exercise exr:hub-ellipticity (Classify by shape) {level=1 kind=computation}
Three elliptical galaxies show images with axes of (a) 6 and 3, (b) 4 and 4 and (c) 5 and 2, in the same units. Give the class of each from @eq:hub-ellipticity. (d) Could the galaxy of (b) be flat?
:::

## The Hubble law

::: exercise exr:hub-share (Expansion and peculiar velocity) {level=1 kind=computation}
Take $H_0 = \qty{70}{km/(s Mpc)}$. (a) Find the velocity of recession and the redshift of a galaxy at $\qty{20}{Mpc}$ and of one at $\qty{150}{Mpc}$. (b) A peculiar velocity of $\qty{300}{km/s}$ is what fraction of each velocity? (c) Which of the two galaxies gives the better value of $H_0$?
:::

::: exercise exr:hub-old-times (Hubble times of the past) {level=1 kind=computation}
Find the Hubble time for Lemaître's $\qty{625}{km/(s Mpc)}$ of 1927 and for Sandage's $\qty{75}{km/(s Mpc)}$ of 1958. Compare each with the age of the Earth, 4.54 billion years.
:::

::: exercise exr:hub-sun-motion (The motion of the Sun) {level=2 kind=computation}
The Sun moves through the nearby galaxies at about $\qty{300}{km/s}$. Take $H_0 = \qty{70}{km/(s Mpc)}$ and two galaxies at $\qty{2}{Mpc}$, one straight ahead of the Sun and one straight behind it. (a) Which velocities do you measure for them? (b) Which value of $v/d$ does each give? (c) Repeat (a) and (b) for two galaxies at $\qty{100}{Mpc}$. (d) Why did Hubble have to fit the motion of the Sun, while the fit of @fig:hub-modern-law can leave it out?
:::

::: exercise exr:hub-hand-fit (A fit by hand) {level=2 kind=computation}
Three galaxies of the lab have the distances and velocities ($\qty{44.9}{Mpc}$, $\qty{2764}{km/s}$), ($\qty{198.9}{Mpc}$, $\qty{13955}{km/s}$) and ($\qty{240.2}{Mpc}$, $\qty{17029}{km/s}$). (a) Find the slope of the line through the origin and its error by @eq:hub-slope. (b) Find $v/d$ for each galaxy. (c) The nearest galaxy has the most deviant $v/d$. Why does it change the slope so little?
:::

## The distance ladder

::: exercise exr:hub-phillips-use (Correct a supernova) {level=2 kind=data}
@fig:hub-exr-phillips shows the peak absolute magnitude $M_B$ of the 11 supernovae of @fig:hub-snia-curves against their fall $\Delta m_{15}$. (a) Read from the line the peak of a supernova with $\Delta m_{15} = 0.9$ and of one with 1.3. (b) A type Ia supernova in a far galaxy peaks at $m_B = 17.0$ and has $\Delta m_{15} = 1.35$. Find its distance with @eq:hub-phillips. (c) Find the distance again with the mean peak $M_B = -18.950$ for every supernova. By what factor does it change? Leave out the dimming by dust.
:::

::: figure fig:hub-exr-phillips {fig=a1-11-exr-phillips width=0.8}
The peak absolute magnitude $M_B$ of the 11 supernovae of @fig:hub-snia-curves against the fall $\Delta m_{15}$ in the 15 days after the peak [@krisciunas2017], brighter upwards. The distances come from the redshifts with $H_0 = \qty{70}{km/(s Mpc)}$. The grid lines are 0.2 apart in $\Delta m_{15}$ and in $M_B$, and the line is @eq:hub-phillips (@exr:hub-phillips-use).
:::

::: exercise exr:hub-error-budget (An error budget) {level=2 kind=computation}
A ladder has three rungs with independent errors of 0.02, 0.03 and 0.04 magnitudes in their zero points. (a) How good is a distance at the top, in percent? (b) After the correction of @eq:hub-phillips, one supernova scatters by 0.087 magnitudes. How many supernovae must you average to bring this part of the error down to 0.01 magnitudes? (c) What does the mean of the 42 supernovae of SH0ES give? (d) Which errors do more supernovae not reduce?
:::

::: exercise exr:hub-tension-galaxy (The tension for one galaxy) {level=1 kind=computation}
A galaxy moves away at $\qty{7000}{km/s}$. (a) Find its distance with the Planck value $\qty{67.4}{km/(s Mpc)}$ and with the SH0ES value $\qty{73.04}{km/(s Mpc)}$. (b) What is the ratio of the two distances? Compare it with the shift of the zero point in @ex:hub-zero-point.
:::

## Lab: the Hubble law from SDSS spectra

::: exercise exr:hub-read-halpha (Read the redshift) {level=1 kind=data}
@fig:hub-exr-halpha shows the part near H-alpha of the SDSS spectra of three galaxies of the lab. (a) Read the centre of the line in each panel. (b) Find the redshift, the velocity and the distance of each galaxy, with H-alpha at rest at $\qty{656.46}{nm}$ and $H_0 = \qty{69.68}{km/(s Mpc)}$. (c) Cosmicflows-4 gives $\qty{44.9}{Mpc} \pm \qty{2.1}{Mpc}$ for A, $\qty{136.3}{Mpc} \pm \qty{6.3}{Mpc}$ for B and $\qty{240.2}{Mpc} \pm \qty{11.1}{Mpc}$ for C. Which galaxy disagrees by more than its error, and why? (d) By how much does an error of 0.5 nm in your reading change the velocity?
:::

::: figure fig:hub-exr-halpha {fig=a1-11-exr-halpha width=1}
The SDSS spectra of three galaxies of the lab near H-alpha, in the data set `sdss-galaxies` [@almeida2023]. (A) NGC 4332, (B) PGC 3496225 and (C) PGC 214560. The wavelengths are in vacuum, and each flux is scaled to the peak of its panel. The dashed line marks H-alpha at rest, $\qty{656.46}{nm}$, and the thin grid lines are 1 nm apart (@exr:hub-read-halpha).
:::

::: exercise exr:hub-weights (Weights in the lab) {level=2 kind=computation}
In @eq:hub-lab-variance take $\sigma_\mathrm{p} = \qty{300}{km/s}$ and $H = \qty{69.68}{km/(s Mpc)}$. NGC 4332 lies at $\qty{44.9}{Mpc} \pm \qty{2.1}{Mpc}$, with $\sigma_v = \qty{2}{km/s}$. PGC 4401478 lies at $\qty{225.2}{Mpc} \pm \qty{13.5}{Mpc}$, with $\sigma_v = \qty{3}{km/s}$. (a) Find $\sigma_i$ for each galaxy. (b) Find the weight $d_i^2/\sigma_i^2$ of each in @eq:hub-weighted-slope. (c) Which galaxy pulls harder on the slope, and why?
:::

::: exercise exr:hub-pulls (Are the errors right?) {level=3 kind=data}
The pull of a galaxy is its residual in units of its error, $p = (v_i - H d_i)/\sigma_i$, with $\sigma_i$ from @eq:hub-lab-variance. @fig:hub-exr-pulls shows the pulls of the 988 galaxies in the fit of @fig:hub-modern-law. If the errors are right, the pulls follow a normal curve with mean 0 and spread 1. (a) Of the 988 pulls, 708 lie between $-1$ and 1, 930 between $-2$ and 2, and 11 lie farther than 3 from 0. How many does the normal curve expect in each case? (b) The pulls have a spread of 1.058. By how much are the errors $\sigma_i$ too small, on average? (c) Where do the pulls depart most from the normal curve? What might cause the largest pull, 6.88?
:::

::: figure fig:hub-exr-pulls {fig=a1-11-exr-pulls width=0.8}
The pulls $p = (v_i - H d_i)/\sigma_i$ of the 988 supernova galaxies of @fig:hub-modern-law [@tully2023], from the output of `hubblefit`, in bins of 0.5. The curve is the normal curve with mean 0 and spread 1, scaled to 988 galaxies (@exr:hub-pulls).
:::
