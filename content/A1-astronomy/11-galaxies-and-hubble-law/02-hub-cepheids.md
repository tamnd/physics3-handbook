---
title: Leavitt's law
---

The star Z Lacertae, in the small constellation of the Lizard, never holds still. Gaia measured it 52 times in 992 days, and @fig:hub-light-curve folds those points onto one period of 10.886 days. The star brightens fast and fades slowly, and then the cycle repeats as regularly as a clock. A star with such a steady beat can measure the distance of a galaxy. This section shows how.

::: figure fig:hub-light-curve {fig=a1-11-light-curve width=0.8}
The light curve of the Cepheid Z Lacertae from Gaia DR3 [@vallenari2023]: the 52 magnitudes in the band $G$, measured over 992 days and folded with the period of 10.886 days. Phase 0 is the brightest point. Each point is drawn twice, at its phase and one cycle later, so that two cycles show. The points span 0.73 magnitudes, from $G = 7.65$ to 8.38.
:::

## Stars with a steady beat

A **Cepheid variable** is a giant or supergiant star that swells and shrinks with a fixed period, so that its light rises and falls in a regular cycle. The class takes its name from $\delta$ Cephei, whose changes John Goodricke found in 1784. It goes through one cycle in 5.4 days [@fraknoi2022, Section 19.3]. Most Cepheids have periods between 3 and 50 days, and their light changes by anything from a few percent to a factor of 10 [@fraknoi2022, Section 19.3].

Z Lac is a typical member of the class. Over its cycle its flux in $G$ changes by a factor of 2, by @eq:tel-flux-ratio with 0.73 magnitudes. The 52 measurements span 91 cycles, so even a small error in the period adds up over the cycles and smears the curve, as @exr:hub-trial-period shows.

## Leavitt's 25 stars

At Harvard College Observatory, Henrietta Swan Leavitt searched photographs of the two Magellanic Clouds for variable stars. In 1908 she listed 1777 of them, and she noticed that "the brighter variables have the longer periods" [@leavitt1908, p. 107]. In 1912 she gave the periods of 25 variables in the Small Magellanic Cloud, from 1.25 to 127 days [@leavitt1912].

Her reasoning is short. The stars of one cloud lie at nearly the same distance from us, so their fluxes compare as their luminosities. In her words, "their periods are apparently associated with their actual emission of light" [@leavitt1912, p. 3]. @fig:hub-leavitt plots her table in two ways. Against the period itself, the points bend in a curve. Against the logarithm of the period, they fall close to a straight line.

::: figure fig:hub-leavitt {fig=a1-11-leavitt width=1}
Leavitt's 25 Cepheids of the Small Magellanic Cloud, from Table I of Harvard Circular 173 [@leavitt1912], in the data set `leavitt1912`: the photographic magnitude at maximum light (filled dots) and at minimum light (hollow dots), brighter upwards. (a) Against the period $P$, as in her first figure. (b) Against $\log_{10}(P/\qty{1}{d})$, as in her second figure. The lines are the least-squares fits of @lab:hub-leavitt, which are curves in (a).
:::

Such a link between period and brightness is the **period-luminosity relation**: the longer the period of a Cepheid, the more luminous it is. Leavitt put it in numbers, and so can you, with the lab below.

::: lab lab:hub-leavitt (Leavitt's law from her own table) {kind=data data=leavitt1912}
*Goal.* Fit a straight line to Leavitt's magnitudes against the logarithm of the period, and find how much brighter a Cepheid is for each step in period.

*Data.* The data set `leavitt1912` is a transcription of Table I of Harvard Circular 173 [@leavitt1912]. For each of the 25 stars it gives the period in days and the photographic magnitude at maximum and at minimum. The periods run from 1.25 to 127 days, and the change from maximum to minimum from 0.7 to 1.9 magnitudes.

*Method.* (1) Compute $x = \log_{10}(P/\qty{1}{d})$ for each star. (2) Fit $m = a + b x$ by least squares, once to the magnitudes at maximum and once to those at minimum. (3) Find the spread of the points about each line as the root mean square of the differences. (4) Repeat with the mean light, the mean of the magnitudes at maximum and at minimum.

*Analysis.* The fits give
$$ m_\mathrm{max} = 15.56 - 2.02\,x , \qquad m_\mathrm{min} = 16.77 - 2.05\,x , $$
with spreads of 0.26 and 0.28 magnitudes. At mean light the line is $m = 16.16 - 2.03\,x$, with a spread of 0.22 magnitudes. The slopes agree within their errors, so the stars keep about the same range of light at all periods. A star with ten times the period is about 2.0 magnitudes brighter, a factor of 6.4 in flux at maximum. One magnitude of brightness goes with a step of $1/2.02 = 0.50$ in $\log_{10} P$.

*Comparison.* Leavitt found that the logarithm of the period increases by about 0.48 for each magnitude of brightness [@leavitt1912, p. 2]. Your fit gives 0.50. Her brightest star, of period 127 days, peaks at magnitude 11.2, and her shortest, of 1.25 days, at 14.8. That is a factor of 27.5 in luminosity. She hoped that "the parallaxes of some variables of this type may be measured" [@leavitt1912, p. 3]. The last part of this section shows what came of that hope.
:::

## Why the stars pulse

A Cepheid changes its size as well as its light. Its spectral lines shift back and forth by the Doppler effect of @eq:spc-radial-velocity, as its surface moves out and in. Its colour changes too, so its temperature rises and falls through the cycle [@fraknoi2022, Section 19.3]. The star rings like a bell, with sound waves that run through it from the surface to the centre and back.

A ringing star loses energy to friction, so something must push it at each cycle. In a Cepheid the push comes from a layer near the surface where helium is partly ionized [@carroll2007, Chapter 14]. When the star is squeezed, this layer grows more opaque and traps the outflowing heat. The trapped heat raises the pressure and drives the layer out. As it expands it grows clear, lets the heat escape and falls back, and the cycle starts again. The layer works like a valve on a steam engine.

The period follows from the time that sound takes to cross the star. A sound wave moves at a speed set by the pressure and the density of the gas. In a star held up by its own gravity, that crossing time comes out near the time of a free fall, and both depend on the mean density $\bar\rho$ alone [@carroll2007, Chapter 14]:
$$ P \sim \frac{1}{\sqrt{G \bar\rho}} , \qquad \bar\rho = \frac{3 M}{4 \pi R^3} . $$ {#eq:hub-pulsation}
For the Sun, with $\bar\rho = \qty{1410}{kg/m^3}$, the time is $\qty{3260}{s}$, or 54 minutes. Take a star with 5 times the mass of the Sun and 50 times its radius. Its mean density is 25 000 times lower. Its period is 158 times longer, about 6 days, as for real Cepheids.

Now the law makes sense. A Cepheid of larger radius has a larger surface, so it is more luminous at the same temperature (@eq:str-luminosity-radius). It also has a lower mean density, so it pulses more slowly. Luminous Cepheids therefore have long periods.

## The zero point

Leavitt's law compares Cepheids with each other. It says that a star of 30 days is so many times brighter than a star of 3 days. To get a distance, we need the absolute magnitude of at least one Cepheid, the zero point of the law. Parallaxes would give it, as Leavitt hoped. But the Cepheids of @fig:hub-pl-gaia all have parallaxes below 1.5 mas, far too small for the telescopes of that time [@trimble1995, p. 1141].

In 1913 Ejnar Hertzsprung used the proper motions of nearby Cepheids in place of parallaxes [@hertzsprung1913]. Stars that are nearer move faster across the sky on average, so the motions of a group give its mean distance. With this zero point he gave the first distance of the Small Magellanic Cloud. Shapley later fixed the zero point in the same statistical way, from a handful of Cepheids in the disc of our Galaxy [@trimble1995, p. 1140]. This is the zero point that Hubble used for M31.

The zero point was wrong. Walter Baade found the error after he turned the new telescope of 200 inches towards M31. The Cepheids of the disc of our Galaxy turned out brighter than the old zero point by more than a magnitude [@trimble1995, p. 1141]. Every distance from Cepheids had been too small, M31 included, as the examples below show.

Gaia now measures the parallaxes of hundreds of Cepheids in our Galaxy directly. @fig:hub-pl-gaia uses 230 of them, each with a parallax at least ten times larger than its error [@cruzreyes2023; @vallenari2023]. With the parallax $\varpi$ in milliarcseconds, @eq:dst-parallax and @eq:dst-distance-modulus give the absolute magnitude
$$ M_V = m_V - A_V + 5 \log_{10}(\varpi/\qty{1}{mas}) - 10 , $$ {#eq:hub-mv-parallax}
where $A_V$ is the dimming by dust. Here $A_V = 3.1\,E(B-V)$, from the reddening $E(B-V)$ of each star, the amount by which dust has raised its colour index $B - V$ (@sec:hrd-colour-temperature) [@groenewegen2018].

::: figure fig:hub-pl-gaia {fig=a1-11-pl-gaia width=0.8}
Leavitt's law for 230 Cepheids of our Galaxy: the absolute magnitude $M_V$ from @eq:hub-mv-parallax against $\log_{10}(P/\qty{1}{d})$, brighter upwards. The parallaxes are those of Gaia DR3 [@vallenari2023] with the correction that Cruz Reyes and Anderson use [@cruzreyes2023], each at least ten times its error. The magnitudes and reddenings are from Groenewegen [@groenewegen2018], in the data set `cepheids-gaia`. The bars are the errors from the parallax alone. The solid line is the fit @eq:hub-period-luminosity, and the dashed line the law of Cruz Reyes and Anderson [@cruzreyes2023, Table 11]. Z Lac is marked.
:::

The points fall along a line with a spread of 0.32 magnitudes. A weighted least-squares fit gives a law that is now measured, not assumed.

::: law law:hub-leavitt (Leavitt's law) {evidence=lab:hub-leavitt lean="none: a measured law"}
The mean absolute magnitude of a classical Cepheid falls on a straight line against the logarithm of its period, with the longer periods on the brighter side. For the Cepheids of our Galaxy in the band $V$ the fit to @fig:hub-pl-gaia is @eq:hub-period-luminosity.
:::

The fit, with the period $P$ in days, is
$$ M_V = -3.96 - 2.42 \left[ \log_{10}(P/\qty{1}{d}) - 1 \right] , $$ {#eq:hub-period-luminosity}
with errors of 0.01 in the zero point and 0.04 in the slope. A Cepheid of 10 days has $M_V = -3.96$, and each factor of ten in period makes it 2.42 magnitudes brighter, a factor of 9.3 in luminosity. The spread of 0.32 magnitudes about the line is real, since the errors of the parallaxes are smaller, with a median of 0.09 magnitudes. Real Cepheids of one period differ a little in temperature and in mass.

Z Lac lies close to the line. Its parallax of 0.510 mas gives $\qty{1961}{pc}$, and with $A_V = 1.09$ its absolute magnitude is $-4.13$. The law gives $-4.05$ for its period, and so a distance of $\qty{1886}{pc}$, 4 percent less.

The dashed line of @fig:hub-pl-gaia is the published law from the same stars, and it lies 0.41 magnitudes higher. Our fit is simple. Cruz Reyes and Anderson use another law of dust, which makes $A_V$ larger for these stars. They also find a small offset in the parallaxes of bright stars, 0.022 mas, which they subtract [@cruzreyes2023]. In our fit, their law of dust makes the zero point brighter by 0.25 magnitudes and their offset by 0.12 more. A choice that looks small changes a distance by 21 percent, which is why careful work checks every step.

## Standard candles

A **standard candle** is an object whose luminosity we know, so that its flux gives its distance. A Cepheid is one, once its period is known. Read the period from the light curve, get $M_V$ from the law and $m_V$ from the mean light, and solve @eq:dst-distance-modulus for the distance:
$$ d = \qty{10}{pc} \times 10^{(m_V - M_V)/5} . $$ {#eq:hub-cepheid-distance}
Most Cepheids send out 1000 to 10 000 times the light of the Sun [@fraknoi2022, Section 19.3], so they show up in other galaxies. The Hubble Space Telescope has measured Cepheids out to 108 million light-years, about $\qty{33}{Mpc}$ [@fraknoi2022, Section 26.4].

::: example ex:hub-cepheid-distance (A Cepheid of 10 days)
A Cepheid in a distant cloud of stars has a period of 10 days and a mean magnitude $m_V = 15.0$. Find its distance, with no dust.

The period gives $\log_{10}(P/\qty{1}{d}) = 1$, so by @eq:hub-period-luminosity $M_V = -3.96$. The distance modulus is $m_V - M_V = 15.0 + 3.96 = 18.96$. By @eq:hub-cepheid-distance,
$$ d = \qty{10}{pc} \times 10^{18.96/5} = \qty{10}{pc} \times 10^{3.792} = \qty{61900}{pc} \approx \qty{62}{kpc} . $$
That is about the distance of the Small Magellanic Cloud, $\qty{64}{kpc}$ [@mcconnachie2012], where Leavitt found her stars.
:::

::: example ex:hub-andromeda-distance (Hubble's Cepheid and the distance of Andromeda)
Hubble's Cepheid V1 in M31 has a period of 31.4 days and a mean magnitude near $m_V = 19.4$ [@templeton2011]. Find the distance of M31 from @eq:hub-period-luminosity, with no dust. Compare it with Hubble's value of 1929 and with today's.

Here $\log_{10} 31.4 = 1.497$, so @eq:hub-period-luminosity gives
$$ M_V = -3.96 - 2.42 \times 0.497 = -5.16 . $$
The distance modulus is $19.4 + 5.16 = 24.56$, so
$$ d = \qty{10}{pc} \times 10^{24.56/5} = \qty{817000}{pc} = \qty{817}{kpc} . $$
One star gives a value 4 percent above today's $\qty{783}{kpc} \pm \qty{25}{kpc}$ [@mcconnachie2012]. Hubble found a distance modulus of 22.2 for M31, so $\qty{275}{kpc}$ [@hubble1929m31, p. 123]. Today's distance has the modulus 24.47, larger by 2.27 magnitudes, a factor of 2.85 in distance. Hubble measured M31 against the Small Magellanic Cloud, with a step of 4.65 magnitudes, and took 17.55 for the modulus of the Cloud from Shapley's zero point [@hubble1929m31, p. 123]. Today's modulus of the Cloud, at $\qty{64}{kpc}$, is 19.03 [@mcconnachie2012]. So 1.48 of the 2.27 magnitudes come from the zero point, and the rest from the step.
:::

@fig:hub-distances sets the four values side by side.

::: figure fig:hub-distances {fig=a1-11-andromeda-distance width=0.8}
Four distances of the Andromeda Galaxy: Öpik in 1922 from its rotation and brightness [@opik1922], Hubble in 1929 from 40 Cepheids with Shapley's zero point [@hubble1929m31, p. 123], this chapter from the Cepheid V1 and @eq:hub-period-luminosity (@ex:hub-andromeda-distance), and today's mean of many methods with its error [@mcconnachie2012].
:::

::: check chk:hub-cepheids
1. Why could Leavitt compare the luminosities of her stars without knowing their distance?
2. Two Cepheids have periods of 5 days and 50 days. By @eq:hub-period-luminosity, how many magnitudes brighter is the second?
3. Why does a Cepheid of large radius pulse more slowly than one of small radius?
4. What is the zero point of Leavitt's law, and how does Gaia measure it?
:::
