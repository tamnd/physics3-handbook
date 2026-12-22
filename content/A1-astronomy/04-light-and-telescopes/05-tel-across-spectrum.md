---
title: Telescopes across the spectrum
---

Light is one band of a wide spectrum, @sec:emw-spectrum. Stars, gas and galaxies also send out gamma rays, X-rays, ultraviolet, infrared and radio waves, and each band shows things that the others miss. But which bands reach the ground, and which need a telescope above the air? To answer, we find how far X-rays get into the air from the mass of the air above each height. Then we place the large telescopes of today on one axis of wavelength.

## The windows of the air

The air stops most of the light from space, but not all of it. An **atmospheric window** is a band of wavelengths that the air lets through to the ground, and there are two wide ones, @fig:tel-atmos-opacity. The optical window runs from about $\qty{300}{nm}$ to $\qty{1}{\mu m}$, and the radio window from about $\qty{1}{cm}$ to about $\qty{20}{m}$ [@fraknoi2022, Section 5.2]. On the short side of the optical window, ozone, oxygen and nitrogen absorb the ultraviolet, the X-rays and the gamma rays. In the infrared, water vapour and carbon dioxide absorb most of the light, but a few narrow windows stay open. Waves longer than about $\qty{20}{m}$ are turned back by the ionosphere, the layer of charged gas high above the ground. @fig:emw-windows shows the same windows on the whole spectrum.

::: figure fig:tel-atmos-opacity {fig=a1-04-atmos-opacity width=1}
How much of the light from space the air stops before the ground, against the wavelength. The air is clear in the optical window, from $\qty{300}{nm}$ to $\qty{1}{\mu m}$, and in the radio window, from $\qty{1}{cm}$ to $\qty{20}{m}$. Ozone, oxygen and nitrogen stop the short waves, water vapour and carbon dioxide most of the infrared, and the ionosphere the long radio waves. Schematic, after [@fraknoi2022, Figure 5.6].
:::

So a telescope on the ground can work in two bands and in the narrow windows of the infrared. For every other band it must rise above most of the air, on a mountain, a balloon or a rocket, or go into space.

## How far X-rays get into the air

An X-ray photon that enters the air meets atoms on its way down. Each atom has a small chance to absorb it or to scatter it out of the beam. What counts is the number of atoms on the path, and so the mass of the air that the photon crosses. Call $\Sigma$ the mass of the air above one square metre at a given height, the *column of air* above that height.

::: derivation der:tel-air-column (The column of air and the loss of X-rays)
The air at rest holds up its own weight. Take a column of air of cross-section $A$ above a given height. The pressure $p$ at that height pushes up on its base with the force $pA$. Nothing pushes down on its top, where the air ends. So $pA$ equals the weight of the column, $\Sigma A g$, and
$$ \Sigma = \frac{p}{g} . $$ {#eq:tel-air-column}
Here $g$ is taken as the same at every height; at $\qty{30}{km}$ it is less by 1 percent. Now send $N$ photons of one energy straight down. Take a thin layer that holds the mass $\mathrm{d}\Sigma$ on each square metre. In it each photon has the same small chance $\kappa\,\mathrm{d}\Sigma$ to be taken out of the beam. The *mass attenuation coefficient* $\kappa$ depends on the energy of the photon and on the kind of atoms. So $\mathrm{d}N = -\kappa N\,\mathrm{d}\Sigma$, and after the column $\Sigma$ the number left is
$$ N = N_0\,e^{-\kappa\Sigma} . $$ {#eq:tel-attenuation}
Half of the photons are left after the column $\Sigma_{1/2} = \ln 2/\kappa$.
:::

At sea level the pressure is $p = \const{atm}$ and $g = \const{g}$, so @eq:tel-air-column gives a column of $\qty{10329}{kg/m^2}$. That is ten tonnes of air on each square metre of the ground. The pressure at each height comes from the US Standard Atmosphere [@ussa1976]. The air above $\qty{11}{km}$, the height of an airliner, is $\qty{2314}{kg/m^2}$. The air above $\qty{40}{km}$ is only $\qty{29.3}{kg/m^2}$, 0.28 percent of the column at the ground.

::: example ex:tel-xray-half (Where half of the X-rays are left)
For photons of $\qty{10}{keV}$ the mass attenuation coefficient of air is $\kappa = \qty{5.120}{cm^2/g}$, that is $\qty{0.5120}{m^2/kg}$ [@hubbell2004]. At what height are half of these photons from space left? What fraction reaches the ground?

By @eq:tel-attenuation half are left after the column
$$ \Sigma_{1/2} = \frac{\ln 2}{\kappa} = \frac{0.6931}{\qty{0.5120}{m^2/kg}} = \qty{1.354}{kg/m^2} . $$
By @eq:tel-air-column the pressure there is $p = g\Sigma_{1/2} = \qty{13.28}{Pa}$, one 7630th of the pressure at sea level. The Standard Atmosphere puts this pressure at $\qty{63.6}{km}$. At the ground $\kappa\Sigma = 0.5120 \times 10329 = 5288$, and the fraction left is $e^{-5288} = 10^{-2297}$. Not one photon of $\qty{10}{keV}$ from space reaches the ground.
:::

The same steps for each energy of the table give @fig:tel-xray-depth. Half of the photons are gone at $\qty{85}{km}$ for $\qty{3}{keV}$, at $\qty{43}{km}$ for $\qty{30}{keV}$ and at $\qty{37}{km}$ for $\qty{100}{keV}$. Above $\qty{1}{MeV}$ the photons get further, but at $\qty{20}{MeV}$ half are still gone at $\qty{22}{km}$. No band of X-rays or gamma rays reaches an airliner. So X-ray telescopes fly on rockets and satellites, and photons above a few tens of keV can also be caught from balloons at $\qty{40}{km}$.

::: figure fig:tel-xray-depth {fig=a1-04-xray-depth width=0.8}
How far X-rays and gamma rays get into the air. (a) The column of air $\Sigma$ above each height, from @eq:tel-air-column and the US Standard Atmosphere [@ussa1976]. (b) The height at which half of the photons that come straight down are left, from @eq:tel-attenuation and the attenuation coefficients of air [@hubbell2004]. The dotted lines mark an airliner at $\qty{11}{km}$ and a balloon at $\qty{40}{km}$.
:::

## Radio waves and the infrared

The radio window is the widest of all, and radio telescopes on the ground work through all of it. Radio waves are long, and by @eq:tel-rayleigh a dish splits angles in proportion to the wavelength over its width. So radio dishes are built large. FAST, the largest single dish, is $\qty{500}{m}$ wide and fills a karst hollow in Guizhou, China. It works from $\qty{70}{MHz}$ to $\qty{3}{GHz}$ and was completed in September 2016 [@nan2011; @jiang2019].

::: example ex:tel-fast-hubble (FAST and Hubble)
FAST observes the radio line of hydrogen at $\lambda = \qty{21}{cm}$. Hubble observes visible light of $\qty{500}{nm}$ with a mirror $\qty{2.4}{m}$ wide. Compare the smallest angles that the two can split.

By @eq:tel-rayleigh, FAST at its full width splits
$$ \theta = 1.22\,\frac{\qty{0.21}{m}}{\qty{500}{m}} = \qty{5.12e-4}{rad} = \qty{1.76}{′} , $$
and Hubble splits $1.22 \times \qty{500e-9}{m}/\qty{2.4}{m} = \qty{2.54e-7}{rad} = \qty{0.052}{″}$. The dish is 208 times as wide as the mirror, but the wavelength is 420 000 times as long. So FAST sees 2000 times less detail. To match Hubble at $\qty{21}{cm}$ a dish would need to be $\qty{1008}{km}$ wide. FAST in fact uses a part $\qty{300}{m}$ wide of its dish at one time, and its beam is $\qty{2.9}{′}$ [@nan2011, Table 1].
:::

@fig:tel-resolution-bands compares the telescopes of this section in the same way. But radio astronomers get past the limit of one dish by joining many. ALMA, on the plateau of Chajnantor in Chile at $\qty{5000}{m}$, links 66 dishes of $\qty{12}{m}$ and $\qty{7}{m}$ for wavelengths from $\qty{0.3}{mm}$ to $\qty{10}{mm}$ [@wootten2009]. Its dishes can be spread up to $\qty{16}{km}$ apart [@eso2013], and the array then splits angles like a dish $\qty{16}{km}$ wide: $\qty{0.016}{″}$ at $\qty{1}{mm}$. At that height most of the water vapour, which absorbs the short radio waves, lies below the dishes.

::: figure fig:tel-resolution-bands {fig=a1-04-resolution-bands width=0.8}
The smallest angle that a telescope can split, from @eq:tel-rayleigh, against the wavelength, for apertures of $\qty{2.4}{m}$, $\qty{500}{m}$ and $\qty{16}{km}$. The points are Hubble at $\qty{500}{nm}$, JWST at $\qty{2}{\mu m}$, Herschel at $\qty{250}{\mu m}$, ALMA at $\qty{1}{mm}$ with its dishes $\qty{16}{km}$ apart and FAST at $\qty{21}{cm}$. FAST is 208 times as wide as Hubble but sees 2000 times less detail, @ex:tel-fast-hubble.
:::

The infrared has a second problem. By the law of Wien, a body at $\qty{300}{K}$ glows most at $\const{b}/\qty{300}{K} = \qty{9.66}{\mu m}$. The air, the dome and the telescope itself are at about that temperature. So in the infrared they shine like a lamp beside the faint sources. Infrared telescopes are cooled, and the best go into space. Herschel, with a mirror $\qty{3.5}{m}$ wide, was launched in 2009 to work from $\qty{55}{\mu m}$ to $\qty{671}{\mu m}$ [@pilbratt2010]. JWST, with a mirror $\qty{6.5}{m}$ wide, was launched on 25 December 2021 and works from $\qty{0.6}{\mu m}$ to $\qty{28}{\mu m}$ [@gardner2023]. Both orbit the point L2, $\qty{1.5e6}{km}$ from the Earth on the side away from the Sun. There the Sun, the Earth and the Moon all lie on one side, and one shield keeps the telescope in the shade and cold.

## Visible light and the ultraviolet

In the optical window the ground still serves well. The Vera C. Rubin Observatory, on Cerro Pachón in Chile, has a mirror $\qty{8.4}{m}$ wide and showed its first images on 23 June 2025 [@noirlab2025]. Its camera covers $\qty{320}{nm}$ to $\qty{1050}{nm}$, the whole optical window [@ivezic2019]. But two things still limit a telescope on the ground. The moving air blurs the images of the stars, as @sec:tel-resolution shows. And ozone stops all the ultraviolet below $\qty{300}{nm}$.

The Hubble Space Telescope, launched in April 1990 with a mirror $\qty{2.4}{m}$ wide, avoids both [@fraknoi2022, Section 6.5]. It orbits $\qty{483}{km}$ above the ground and works from $\qty{115}{nm}$ in the ultraviolet to $\qty{2.5}{\mu m}$ in the near infrared [@nasahubble2026]. Above the air the stars do not twinkle, and Hubble reaches the limit of @eq:tel-rayleigh, $\qty{0.05}{″}$ at $\qty{500}{nm}$. Rubin, with a mirror 3.5 times as wide, could split $\qty{0.015}{″}$, but the air blurs its images to more than ten times that.

## X-rays and gamma rays

Short waves carry much energy in each photon. A photon of wavelength $\lambda$ has the energy $E = hc/\lambda$, where $h$ is the Planck constant, \const{h}. With $hc = \qty{1.2398}{keV} \times \qty{1}{nm}$, a photon of $\qty{1}{nm}$ carries $\qty{1.24}{keV}$, and X-ray astronomers give the energy, not the wavelength. Such photons pass into a normal mirror or are absorbed by it, and they reflect only when they graze the surface at a small angle. So the Chandra X-ray Observatory, launched on 23 July 1999, focuses them with four nested pairs of mirrors, almost parallel to the beam [@weisskopf2002]. It works from $\qty{0.08}{keV}$ to $\qty{10}{keV}$, that is from about $\qty{15}{nm}$ to $\qty{0.12}{nm}$, on an orbit that reaches $\qty{140000}{km}$ from the Earth.

Gamma rays cannot be focused at all. The Large Area Telescope of the Fermi satellite, launched in 2008 into an orbit $\qty{565}{km}$ high, works from $\qty{20}{MeV}$ to more than $\qty{300}{GeV}$ [@atwood2009]. Instead of a mirror it has thin sheets of tungsten, in which each gamma ray turns into an electron and a positron. The tracks of the two particles show where the gamma ray came from, and their energy shows its energy. A gamma ray of high energy that hits the air also sets off a shower of particles. The light of the shower can be caught from the ground [@fraknoi2022, Section 6.5].

## All the telescopes on one axis

@fig:tel-telescopes-spectrum puts the telescopes of this section on one axis of wavelength. The telescopes on the ground all sit inside the windows of @fig:tel-atmos-opacity. Rubin is in the optical window, ALMA in the windows of the millimetre waves and FAST in the radio window. The telescopes in space cover the rest, from the gamma rays of Fermi to the far infrared of Herschel. Hubble and JWST overlap with the ground in part, but above the air they gain sharp images and a dark sky.

::: figure fig:tel-telescopes-spectrum {fig=a1-04-telescopes-spectrum width=1}
Large telescopes of today on one axis of wavelength, each drawn as a bar over the band it observes. Each is labelled with its aperture, the year it began work and its orbit or site. The shaded columns are the windows of the air, clear (dark) and partly clear (light). The telescopes on the ground all stand inside a window. Data from [@atwood2009; @weisskopf2002; @nasahubble2026; @gardner2023; @pilbratt2010; @ivezic2019; @noirlab2025; @wootten2009; @eso2013; @nan2011; @jiang2019].
:::

::: check chk:tel-across-spectrum
1. Which bands can a telescope at sea level observe, and which need a telescope above the air?
2. ALMA stands at $\qty{5000}{m}$, where the pressure is $\qty{54.0}{kPa}$. What fraction of the column of air lies above it?
3. Why must an infrared telescope be cooled, when an optical telescope need not be?
:::
