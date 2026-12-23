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
