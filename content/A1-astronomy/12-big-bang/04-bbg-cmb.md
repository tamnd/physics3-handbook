---
title: The cosmic microwave background
---

A hot past is a bold claim, and a claim about the past needs a witness from the past. @sec:bbg-hot-past says that the light of the surface of last scattering should fill the sky today, as a black body at about 3 K. In 1965 that light was found by accident, and its spectrum and its small ripples are now the strongest evidence for the Big Bang.

## A hiss from every direction

In 1964 Arno Penzias and Robert Wilson were radio astronomers at Bell Laboratories. They had the use of a large horn antenna at Holmdel, New Jersey, built to receive signals bounced off satellites (@fig:bbg-horn). They planned to study the faint radio glow of the Milky Way. First they measured the noise of the whole system at $\qty{4080}{MHz}$, a wavelength of $\qty{7.35}{cm}$, where that glow should be tiny. Radio astronomers give the power that an antenna receives as a temperature, the temperature of a black body that would send the same power.

::: figure fig:bbg-horn {fig=a1-12-horn width=0.8}
The horn antenna of Bell Labs at Holmdel, New Jersey, with which Penzias and Wilson found the background in 1964 and 1965. It is drawn to scale from its published size [@crawford1961].
:::

They found about $\qty{3.5}{K}$ more than they could explain. They checked the receiver and the antenna, and they removed a pair of pigeons and the mess the birds had left inside the horn. The extra noise stayed, the same in every direction, by day and by night, and from July 1964 to April 1965 [@penzias1965].

Fifty kilometres away, at Princeton, Robert Dicke and his group were building a small antenna to look for exactly this signal. They had worked out that a hot early universe should have left a glow of a few kelvin. When they heard of the result from Holmdel, they explained it in a paper in the same issue of the journal [@dicke1965]. Penzias and Wilson shared the Nobel Prize in Physics in 1978.

The idea was older still: in 1948 Ralph Alpher and Robert Herman followed the radiation of the hot early universe to the present day. They found "about 5 K" [@alpher1948], but their paper was mostly forgotten, and nobody had searched for the glow.

This glow is the **cosmic microwave background**, often shortened to CMB. It is the light of the surface of last scattering, stretched by a factor of 1100 since it set out. Your eye cannot see it, but the snow of an old television catches a little of it.

## A perfect black body

Was the glow a black body, as a hot past demands? One point at one wavelength could not tell. The peak of a 3 K body lies near $\qty{1}{mm}$, where the air absorbs strongly, so the answer had to come from space. In 1989 NASA launched the Cosmic Background Explorer, COBE. Its instrument FIRAS compared the sky, wavelength by wavelength, with a black body inside the instrument whose temperature it could set.

Nine minutes of data were enough, and in January 1990 John Mather showed the first spectrum to a meeting of astronomers [@mather1990]. The points lay on a Planck curve, and the room stood to applaud. @fig:bbg-firas shows the final result from the whole mission: 43 points from $\qty{68}{GHz}$ to $\qty{640}{GHz}$ [@fixsen1996]. Their error bars are so small that, drawn 100 times larger, most still hide behind the dots. Apart from the last, the points stray from the Planck curve by less than one part in 10 000 of its peak on average. No other spectrum in nature is so close to a black body.

::: figure fig:bbg-firas {fig=a1-12-firas width=1}
The spectrum measured by FIRAS on COBE [@fixsen1996] and the spectrum of a black body at $\qty{2.725}{K}$. Apart from the last point, the points stray from the curve by less than one part in 10 000 of the peak on average. Data: NASA LAMBDA.
:::

The best value of the temperature today, from FIRAS and other measurements, is $T_\mathrm{CMB} = \qty{2.72548}{K}$, with an uncertainty of $\qty{0.00057}{K}$ [@fixsen2009]. Only a hot past explains a black body that fills the whole sky. Light from stars or from warm dust mixes many temperatures, and its spectrum does not look like this. The lab of this chapter fits the 43 points and finds the temperature for itself.

::: example ex:bbg-peak (The peak of the background today)
At what wavelength does the spectrum of the CMB peak, if the intensity is counted for each unit of wavelength?

By Wien's law, @eq:spc-wien,
$$ \lambda_\mathrm{max} = \frac{b}{T} = \frac{\qty{2.898e-3}{m.K}}{\qty{2.7255}{K}} = \qty{1.063}{mm} . $$
That is a microwave, about the size of a grain of sand. FIRAS counted the intensity for each unit of frequency instead, and on that scale the peak falls at $\qty{160}{GHz}$, a wavelength of $\qty{1.87}{mm}$. The two peaks differ because a band of fixed width in frequency covers different widths in wavelength at different wavelengths.
:::

One can also count the photons. A black body at temperature $T$ holds
$$ n_\gamma = \frac{2\zeta(3)}{\pi^2} \left( \frac{k_\mathrm{B} T}{\hbar c} \right)^3 $$ {#eq:bbg-photon-density}
photons in each unit of volume, where $\zeta(3) = 1.202$ is a pure number and $\hbar = h/(2\pi)$.

::: example ex:bbg-photons (Photons in a thimble)
How many photons of the CMB are in each cubic centimetre around you?

First, $k_\mathrm{B} T/(\hbar c) = (\qty{1.3806e-23}{J/K} \times \qty{2.7255}{K})/(\qty{1.0546e-34}{J.s} \times \qty{2.9979e8}{m/s}) = \qty{1190}{m^{-1}}$. By @eq:bbg-photon-density,
$$ n_\gamma = \frac{2 \times 1.202}{\pi^2} \times (\qty{1190}{m^{-1}})^3 = \qty{4.10e8}{m^{-3}} = \qty{410}{cm^{-3}} . $$
About 410 photons from the early universe fill each cubic centimetre, in this room as in space. Ordinary matter averages about one proton in each four cubic metres, so there are about 1.6 billion photons for each proton.
:::

## The dipole: our own motion

The CMB is not exactly the same in every direction. One half of the sky is warmer by a few thousandths of a kelvin, and the other half is cooler by the same amount (@fig:bbg-dipole). This pattern is a dipole, the mark of the Doppler shift. We move through the radiation, so it is blueshifted ahead of us and redshifted behind. For a speed $v$ much less than $c$, the temperature at an angle $\theta$ from the direction of motion is
$$ T(\theta) = T_0 \left( 1 + \frac{v}{c} \cos\theta \right) . $$ {#eq:bbg-dipole}

::: figure fig:bbg-dipole {fig=a1-12-dipole width=0.8}
The dipole of the background. The sky is $\qty{3.36}{mK}$ hotter in the direction the Sun moves, at $\qty{370}{km/s}$ toward Leo and Crater, and as much cooler behind [@planck2020i].
:::

::: example ex:bbg-dipole (Our speed through the background)
The CMB is warmer by $\Delta T = \qty{3.362}{mK}$ in the direction of the constellation Crater, next to Leo, than the mean of $\qty{2.7255}{K}$ [@planck2020i]. How fast do we move through it?

By @eq:bbg-dipole, at $\theta = 0$ the excess is $\Delta T = T_0\, v/c$, so
$$ v = c\, \frac{\Delta T}{T_0} = \qty{2.998e5}{km/s} \times \frac{\qty{3.362e-3}{K}}{\qty{2.7255}{K}} = \qty{370}{km/s} . $$
That is the speed of the Sun through the background. It combines the orbit of the Sun around the galaxy, at about $\qty{230}{km/s}$, with the motion of the Milky Way among the galaxies near it.
:::

The dipole is a small correction, and it tells us about our own motion. Once it is taken away, the CMB is the same in every direction to about one part in 100 000.

## The ripples

One part in 100 000 is small, but it is not zero. In 1992 a second instrument on COBE found ripples in the temperature of that size, a few tens of microkelvins [@smoot1992]. The satellite WMAP mapped them more sharply from 2001 to 2010 [@bennett2013], and Planck more sharply still from 2009 to 2013 [@planck2020i]. @fig:bbg-maps shows the three maps side by side, each with finer detail than the one before.

::: figure fig:bbg-maps {fig=a1-12-maps width=1}
The whole sky and a patch $\qty{20}{\degree}$ across, as COBE, WMAP and Planck saw them. Their resolutions are $\qty{10}{\degree}$, $\qty{1}{\degree}$ and 5 minutes of arc. All share one colour scale, in microkelvins, and the blank band hides the Milky Way in the COBE sky. COBE and WMAP: NASA LAMBDA [@smoot1992; @bennett2013]. Planck maps: ESA and the Planck Collaboration, CC BY-SA 3.0 IGO [@planck2014], and the whole figure is under that licence.
:::

The ripples are not noise. They show where the gas was a little denser and where a little thinner, 370 000 years after the start. The denser places later pulled in more matter by their gravity, and grew into the galaxies and clusters of galaxies of today. Mather and George Smoot, who led the two instruments of COBE, shared the Nobel Prize in Physics in 2006.

The ripples have a favourite size. @fig:bbg-power splits the map into patterns of different angular size, and plots how strong each one is. The strongest patterns are about $\qty{1}{\degree}$ across, twice the size of the full Moon. They are sound waves in the hot gas, frozen at the moment it turned clear. The height and place of each peak depend on how much ordinary matter, dark matter and dark energy the universe holds. From this curve the Planck team found the age of the universe, 13.8 billion years, and its make-up [@planck2020]. The later sections of this chapter use those numbers.

::: figure fig:bbg-power {fig=a1-12-power width=1}
The power spectrum of the temperature of the background, measured by Planck in 83 bins, and the model that fits it best [@planck2020v]. The first peak, at $\ell \approx 220$, comes from spots about $\qty{1}{\degree}$ across. Credit: ESA and the Planck Collaboration, CC BY-NC 3.0 IGO.
:::

::: check chk:bbg-cmb
1. Penzias and Wilson measured at $\qty{7.35}{cm}$. Why could their one measurement not show that the radiation is a black body?
2. Find the peak wavelength of the CMB at $z = 1090$, when it set out. In which part of the spectrum was it?
3. How many CMB photons are in each cubic centimetre at $z = 9$?
4. A satellite on the far side of the galaxy moves through the CMB at $\qty{600}{km/s}$. Find the size of its dipole.
:::
