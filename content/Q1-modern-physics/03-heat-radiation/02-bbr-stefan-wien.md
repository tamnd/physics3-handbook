---
title: The laws of Stefan and Wien
---

A coal in a fire glows brighter and whiter as it gets hotter. Before anyone knew the function $B_\nu(T)$, two laws described this, from measurements and from thermodynamics. The total power of a black body grows as the fourth power of its temperature. The peak of its spectrum moves to shorter wavelengths as $1/T$. We state the two laws with their conditions and use them to find the temperature of the Sun. Then we show that "the peak" of a spectrum depends on how you plot it.

## Stefan's law

In 1879 Josef Stefan in Vienna studied the measurements of others on the cooling and the glow of hot bodies [@stefan1879]. One of them came from John Tyndall. A platinum wire heated by a current sent out 11.7 times more radiation at $\qty{1200}{°C}$ than at $\qty{525}{°C}$. The ratio of the absolute temperatures, $\qty{1473}{K}$ and $\qty{798}{K}$, is 1.846, and $1.846^4 = 11.6$. So Stefan proposed that the total radiation of a body grows as $T^4$.

Stefan's law was a guess from a few numbers. Five years later Ludwig Boltzmann derived it for the radiation in a cavity, from thermodynamics and the pressure of light [@boltzmann1884].

::: derivation der:bbr-boltzmann (The fourth power from thermodynamics)
Take the radiation in a cavity of the volume $V$ at the temperature $T$ as a gas. Its energy is $U = uV$, where $u(T)$ is the energy per unit volume of all frequencies. Radiation that moves equally in all directions pushes on the walls with the pressure $p = u/3$. This follows from the momentum of light of Chapter 2 (@sec:fst-momentum-of-light), averaged over the directions. Thermodynamics gives, for any system in equilibrium, $(\partial U/\partial V)_T = T(\partial p/\partial T)_V - p$. The energy density depends only on $T$, so $(\partial U/\partial V)_T = u$, and

$$
u = \frac{T}{3}\frac{\mathrm{d}u}{\mathrm{d}T} - \frac{u}{3}, \qquad \text{so} \qquad \frac{\mathrm{d}u}{u} = 4\,\frac{\mathrm{d}T}{T},
$$

and $u = aT^4$, with a constant $a$ that thermodynamics does not give.
:::

The power per unit area that leaves a small hole in the cavity is the exitance, $\pi$ times the radiance. With @eq:bbr-b-u for each frequency, the total exitance is $M = (c/4)u = (ac/4)T^4$. With $\sigma = ac/4$, the exitance of a black body at the temperature $T$ is

$$
M = \sigma T^4, \qquad \sigma = \const{sigma}.
$$ {#eq:bbr-stefan}

This is the **Stefan-Boltzmann law**.

::: law law:bbr-stefan (The Stefan-Boltzmann law) {evidence=xp:bbr-lummer-pringsheim lean="none: the law follows from Planck's law in the later part of this chapter; the Lean list of Q1 asks for the integral there"}
A black body at the temperature $T$ sends out the power $\sigma T^4$ per unit area of its surface, with $\sigma = \const{sigma}$. This power is summed over all frequencies and all directions of the half space. A body with the emissivity $\varepsilon$, the same at all the frequencies at which it radiates, sends out $\varepsilon\sigma T^4$. The law gives what the body sends out, not what it loses. A body in surroundings at $T_0$ also takes in radiation.
:::

Since 2019 the value of $\sigma$ is exact in the SI. It is a combination of $h$, $k_\mathrm{B}$ and $c$, and these are exact. The later part of this chapter derives it from Planck's law. With it, $a = 4\sigma/c = \qty{7.566e-16}{J/(m^3 K^4)}$, the value that Chapter 1 used for the energy in an oven.

::: experiment xp:bbr-lummer-pringsheim (The cavity of Lummer and Pringsheim, 1897 to 1900)
At the Physikalisch-Technische Reichsanstalt in Berlin, Otto Lummer and Ernst Pringsheim heated closed cavities with a small hole, as Lummer and Wien had proposed [@lummer1895]. A bolometer, a thin blackened strip whose electrical resistance changes when it warms, measured the radiation from the hole. A prism spread the radiation by wavelength, so that they could measure the total power and the spectrum. The total power grew as $T^4$ over their range of temperatures, and the peak of each spectrum moved to shorter wavelengths as $1/T$. At long wavelengths and high temperatures they found values above the law of Wien of 1896, which the next section describes [@lummer1900].
:::

::: example ex:bbr-person (The heat radiation of a person)
The skin of a person is at $T_s = \qty{307}{K}$ and has the emissivity $\varepsilon = 0.98$ in the infrared. Take the area of the body that radiates as $A = \qty{1.8}{m^2}$. Find the power that the person sends out, and the net loss in a room whose walls are at $T_0 = \qty{293}{K}$.

The power sent out is $P_\mathrm{out} = \varepsilon\sigma A T_s^4 = 0.98 \times \const{sigma} \times \qty{1.8}{m^2} \times (\qty{307}{K})^4 = \qty{889}{W}$. The walls fill the room with radiation of a black body at $T_0$. By Kirchhoff's law the skin absorbs the part $\varepsilon$ of it, $P_\mathrm{in} = \varepsilon\sigma A T_0^4 = 0.98 \times \const{sigma} \times \qty{1.8}{m^2} \times (\qty{293}{K})^4 = \qty{737}{W}$. The net loss is $P_\mathrm{out} - P_\mathrm{in} = \qty{151}{W}$, more than the power of a person at rest, about $\qty{100}{W}$. Clothes keep the outer surface cooler, and that is one reason why we wear them. The skin and the walls both radiate in the infrared, where $\varepsilon$ of the skin is near 0.98. So one $\varepsilon$ for both is a good choice here.
:::

## The temperature of the Sun

Above the air, at the mean distance of the Earth, sunlight brings $S = \qty{1361}{W/m^2}$ to a surface that faces the Sun [@kopp2011]. The Sun sends the same power through every sphere around it, so its total power is $4\pi d^2 S$, with $d = \const{au}$. Divided by the area $4\pi R_\odot^2$ of the Sun, this gives the exitance of its surface, $M = S(d/R_\odot)^2$.

::: example ex:bbr-sun-temperature (The temperature of the Sun from its power)
Take the Sun as a black sphere of the radius $R_\odot = \const{R_sun}$ with the same temperature everywhere on its surface. Find its temperature from $S = \qty{1361}{W/m^2}$ and $d = \const{au}$.

The exitance is $M = S(d/R_\odot)^2 = \qty{1361}{W/m^2} \times (\const{au}/\const{R_sun})^2 = \qty{6.293e7}{W/m^2}$. By @eq:bbr-stefan, $T = (M/\sigma)^{1/4} = (\qty{6.293e7}{W/m^2}/\const{sigma})^{1/4} = \qty{5772}{K}$. The International Astronomical Union uses $\qty{5772}{K}$ as the nominal temperature of the surface of the Sun [@prsa2016]. It is the temperature of a black body of the same size that sends out the same power, the effective temperature.
:::

## Wien's displacement law

A hot body turns from red to yellow to white as it gets hotter, because the peak of its spectrum moves to shorter wavelengths. In 1893 Wilhelm Wien found the rule for this shift from thermodynamics [@wien1893]. He used the pressure of light and the Doppler shift of light reflected from a moving wall. He showed that the spectrum of a black body must have the form $B_\lambda = T^5 f(\lambda T)$ for some function $f$. Then the peak is at one value of $\lambda T$ for every temperature. This is **Wien's displacement law**.

::: law law:bbr-wien (Wien's displacement law) {evidence=xp:bbr-lummer-pringsheim lean="none: the constant follows from Planck's law in the later part of this chapter, with the root of x = 5(1 - e^(-x))"}
The spectral radiance per unit wavelength $B_\lambda$ of a black body at the temperature $T$ is largest at the wavelength $\lambda_\mathrm{max}$. This wavelength obeys $\lambda_\mathrm{max}T = b$, where $b = \const{b}$. The law is about $B_\lambda$. The radiance per unit frequency has its peak at another place.
:::

So $\lambda_\mathrm{max} = b/T$. For the Sun at $\qty{5772}{K}$ it is $\qty{502}{nm}$, green light. For a lamp filament at $\qty{2800}{K}$ it is $\qty{1.035}{\micro m}$, in the infrared. So most of the power of a filament lamp goes out as infrared radiation. Only about 6 percent of the radiation of a black body at $\qty{2800}{K}$ is between $\qty{400}{nm}$ and $\qty{700}{nm}$. For the skin at $\qty{307}{K}$ it is $\qty{9.44}{\micro m}$, the band in which cameras for heat work. The spectra of four temperatures are in @fig:bbr-planck-family, where a dashed line joins the peaks.

::: figure fig:bbr-planck-family {fig=q1-03-planck-family width=1 interactive=planck-temperature alt="A plot of spectral radiance per unit wavelength, in MW per square metre per steradian per micrometre, from 0 to 32, against wavelength from 0 to 2000 nm. A shaded band marks the visible light from 400 to 700 nm. Four humped curves for 3000, 4000, 5000 and 5772 K, named in a key at the upper right: each higher curve lies above the lower ones at every wavelength. Their peaks, at 966, 724, 580 and 502 nm with heights of about 1, 4.2, 12.8 and 26.2, lie on a dashed line that falls steeply toward longer wavelengths."}
The spectral radiance per unit wavelength of a black body at four temperatures. A hotter body sends out more at every wavelength, and its peak is at a shorter wavelength; the dashed line joins the peaks. The band of visible light is shaded. In the moving version you choose the temperature from $\qty{2000}{K}$ to $\qty{6000}{K}$. You read the peak and the share of the radiance between 400 and 700 nm.
:::

## The peak depends on the variable

Wien's law puts the peak of sunlight in the green. But plot the radiance of the Sun per unit frequency instead, $B_\nu$ against $\nu$. Its peak is at a frequency proportional to the temperature. For the Sun it is at $\nu_\mathrm{max} = \qty{5.879e10}{Hz/K} \times \qty{5772}{K} = \qty{339.3}{THz}$, @fig:bbr-two-peaks. Light of this frequency has the wavelength $c/\nu_\mathrm{max} = \qty{883}{nm}$, in the infrared, not $\qty{502}{nm}$.

::: figure fig:bbr-two-peaks {fig=q1-03-two-peaks width=1 alt="Two plots side by side for a black body at 5772 K, each scaled to 1 at its peak. Left: radiance per unit frequency against frequency from 0 to 1500 THz, a hump with its peak at 339 THz, marked by a dashed line and labelled 339 THz (883 nm). Right: radiance per unit wavelength against wavelength from 0 to 2000 nm, a hump with its peak at 502 nm, marked by a dashed line and labelled 502 nm."}
The same radiation of a black body at $\qty{5772}{K}$ plotted per unit frequency (left) and per unit wavelength (right), each divided by its largest value. The peak per unit frequency is at $\qty{339}{THz}$, which is light of $\qty{883}{nm}$; the peak per unit wavelength is at $\qty{502}{nm}$.
:::

Both peaks are right. They answer different questions: "which band of $\qty{1}{THz}$ carries the most power?" and "which band of $\qty{1}{nm}$ carries the most power?". By @eq:bbr-jacobian, a band of $\qty{1}{nm}$ at short wavelength covers more hertz than a band of $\qty{1}{nm}$ at long wavelength. So $B_\lambda$ gives more weight to short wavelengths, and its peak is further to the blue. The peak is a property of the body and of the plot together. The total power under the curve does not depend on the plot, and neither does the power in any given band.

::: example ex:bbr-cmb-peaks (The two peaks of the microwave sky)
The background radiation of the sky is the radiation of a black body at $T = \qty{2.72548}{K}$ [@fixsen2009]. Find the peak wavelength of $B_\lambda$ and the peak frequency of $B_\nu$, and compare the wavelength of the second with the first.

By Wien's law, $\lambda_\mathrm{max} = b/T = \const{b}/\qty{2.72548}{K} = \qty{1.063}{mm}$. The peak of $B_\nu$ is at $\nu_\mathrm{max} = \qty{5.879e10}{Hz/K} \times \qty{2.72548}{K} = \qty{160.2}{GHz}$, the peak of @fig:bbr-opening. Its wavelength is $c/\nu_\mathrm{max} = \qty{1.871}{mm}$, 1.76 times longer than $\lambda_\mathrm{max}$. The ratio is the same, 1.76, for every temperature, because both peaks move as $T$.
:::

## The Sun is not an exact black body

How close is the Sun to a black body? @fig:bbr-solar compares two spectra. The first is the measured spectrum of sunlight above the air, the standard ASTM E-490 [@astm2000]. The second is the spectrum of a black sphere at $\qty{5772}{K}$ of the size of the Sun, at the distance of the Earth, $\pi B_\lambda (R_\odot/d)^2$.

::: figure fig:bbr-solar {fig=q1-03-solar width=1 alt="A plot of spectral irradiance in W per square metre per micrometre, from 0 to 2500, against wavelength from 0.2 to 2.5 micrometres. A shaded band marks the visible light from 0.4 to 0.7 micrometres. A jagged line, the measured spectrum of the Sun above the air, rises steeply from the ultraviolet to about 2140 near 0.45 micrometres and falls slowly into the infrared. A smooth dashed curve for a black body at 5772 K peaks at about 1780 near 0.50 micrometres. The measured line is below the curve in the ultraviolet, above it in the blue, and close to it in the red and the infrared."}
The irradiance of sunlight above the air at $\qty{1}{au}$ per unit wavelength, from the standard spectrum ASTM E-490 [@astm2000], and the spectrum of a black sphere at $\qty{5772}{K}$ of the radius of the Sun at the same distance (dashed). The band of visible light is shaded.
:::

The two curves agree to a few percent in the red and the infrared. At $\qty{1.0}{\micro m}$ the measurement gives 748 and the black body 729, in $\unit{W m^-2 \micro m^-1}$. In the ultraviolet the Sun sends out less, because many lines of the atoms in its outer layers absorb there. In the blue it sends out more, 2027 against 1730 at $\qty{450}{nm}$. The light of the Sun comes from layers at different depths and temperatures, so it is not the light of one black body. The integral of E-490 is $\qty{1366.1}{W/m^2}$. This standard was made before the measurements that gave $\qty{1361}{W/m^2}$ [@kopp2011].

::: example ex:bbr-sun-peak (The temperature of the Sun from its peak)
The highest point of E-490 is $\qty{2144}{W m^-2 \micro m^-1}$ at $\qty{0.4505}{\micro m}$, on a jagged part of the curve. The mean over bands of $\qty{10}{nm}$ has its peak at $\qty{0.461}{\micro m}$, and over bands of $\qty{50}{nm}$ at $\qty{0.472}{\micro m}$. What temperatures does Wien's law give?

$T = b/\lambda_\mathrm{max}$ gives $\const{b}/\qty{0.461e-6}{m} = \qty{6286}{K}$ and $\const{b}/\qty{0.472e-6}{m} = \qty{6139}{K}$. Both are $\qty{370}{K}$ to $\qty{510}{K}$ above the $\qty{5772}{K}$ of @ex:bbr-sun-temperature. The peak is at the part of the spectrum where the Sun is least like a black body, and its place depends on the smoothing. The total power is a better measure of the temperature of the Sun than the peak.
:::

::: check chk:bbr-stefan-wien
1. The absolute temperature of a black body doubles. By what factor does the power that it sends out grow? By what factor does $\lambda_\mathrm{max}$ change?
2. A body sends out $\qty{1000}{W/m^2}$ as a black body. What is its temperature?
3. Why does the peak of $B_\nu$ of the Sun not lie at $c/(\qty{502}{nm})$?
:::
