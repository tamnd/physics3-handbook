---
title: "Photons: counting light"
---

A green laser pointer gives a thin, steady beam. If light comes in quanta, this beam is a stream of photons. Its power is the number of photons each second times the energy of one. How many photons is that? This section counts the photons in beams of light and gives each photon its momentum. Then it describes the photomultiplier, which counts photons one by one. It ends with the name of the photon.

## The photon flux

A beam of the power $P$ and the wavelength $\lambda$ carries

$$
\dot{N} = \frac{P}{h\nu} = \frac{P\lambda}{hc}
$$ {#eq:pho-flux}

photons each second, the **photon flux**. The formula holds for light of one wavelength. For light with a spectrum, add the photons of each band of wavelengths, as @ex:pho-sun-photons does.

::: example ex:pho-laser-flux (The photons of a green laser)
A green laser pointer sends out $\qty{1.00}{mW}$ at $\qty{532}{nm}$. How many photons leave it each second?

One photon has $hc/\lambda = (\qty{1239.84}{eV.nm})/(\qty{532}{nm}) = \qty{2.331}{eV}$, which is $\qty{3.734e-19}{J}$. By @eq:pho-flux, $\dot{N} = (\qty{1.00e-3}{W})/(\qty{3.734e-19}{J}) = 2.68 \times 10^{15}$ photons each second. If the pointer is on for one microsecond, $2.68 \times 10^{9}$ photons leave it. A beam of light that the eye can see has so many photons that the steps of $h\nu$ do not show in its power.
:::

::: example ex:pho-sun-photons (The photons of sunlight)
Above the air, at the distance of the Earth, the Sun gives $\qty{1366}{W/m^2}$ (the table of the data set `solar-am0`, which Chapter 3 used). How many photons fall on $\qty{1}{cm^2}$ each second?

The photons of each narrow band from $\lambda$ to $\lambda + \mathrm{d}\lambda$ add $E_\lambda\lambda\,\mathrm{d}\lambda/(hc)$, where $E_\lambda$ is the irradiance per unit wavelength. The sum over the table, from $\qty{0.12}{\micro m}$ to $\qty{1000}{\micro m}$, is $6.53 \times 10^{21}$ photons per square metre and second, which is $6.53 \times 10^{17}$ per square centimetre. The mean energy of a photon of sunlight is $\qty{1366}{W/m^2}/(6.53 \times 10^{21}\ \mathrm{m^{-2}\,s^{-1}}) = \qty{2.09e-19}{J}$, which is $\qty{1.30}{eV}$. This is the energy of a photon of $\qty{950}{nm}$, in the near infrared.
:::

@fig:pho-photon-counts compares photon fluxes over 13 powers of ten. Why did nobody see the photons in 1900? The detectors of that time took in the energy of many photons at once: the eye, the photographic plate and the thermopile. So a beam looked like a smooth wave. The photons show only when a detector can register one of them at a time.

::: figure fig:pho-photon-counts {fig=q1-04-photon-counts width=1 alt="A horizontal bar chart of the number of photons each second on a logarithmic axis from 1 to 10 to the 18. Five bars from top to bottom: sunlight above the air on 1 square centimetre, 6.5 times 10 to the 17; a green laser of 1 milliwatt, 2.7 times 10 to the 15; the same laser behind a filter of 10 to the minus 6, 2.7 times 10 to the 9; the dimmest flash that the eye sees, at the rate during its 1 millisecond, about 10 to the 5; a photomultiplier in the dark, about 100."}
Photon fluxes, on a logarithmic scale. The values come from @eq:pho-flux: the Sun from the table of the data set `solar-am0`, the laser at $\qty{532}{nm}$, the flash of the eye from Hecht, Shlaer and Pirenne (@sec:pho-applications), and the dark count of a photomultiplier, a typical value for a small tube.
:::

## The momentum of a photon

A pulse of light with the energy $E$ carries the momentum $p = E/c$ (@eq:fst-light-momentum). One photon has $E = h\nu$, so it carries

$$
p = \frac{h\nu}{c} = \frac{h}{\lambda}.
$$ {#eq:pho-momentum}

The relation follows from the energy-momentum relation of Chapter 2 with $m = 0$, and it holds for a photon in vacuum. A photon of $\qty{532}{nm}$ has $p = (\qty{6.626e-34}{J.s})/(\qty{532e-9}{m}) = \qty{1.246e-27}{kg.m/s}$. The beam of @ex:pho-laser-flux carries $2.68 \times 10^{15}$ of them each second. So an absorber that takes the beam feels the force $\dot{N}p = P/c = \qty{3.34e-12}{N}$, the force of @eq:fst-light-force. The momentum of one photon is far too small to see on a body that we can hold. It shows when a photon hits an electron (Chapter 5).

## The photomultiplier

A **photomultiplier** tube makes one photon into a pulse of current that a circuit can count, @fig:pho-pmt. The photon frees one electron from the photocathode. This is a thin layer of an alkali metal, or of an alloy of alkali metals, on the inside of the window. A voltage of about $\qty{100}{V}$ pulls the electron to the first dynode. This plate is coated with a material that sends out several electrons when one fast electron hits it. Each of these goes to the next dynode, $\qty{100}{V}$ higher, and so on. With $\delta$ electrons out for one in at each of $n$ dynodes, the anode collects

$$
G = \delta^n
$$ {#eq:pho-pmt-gain}

electrons for each electron of the cathode. The formula holds when each dynode sends all its electrons to the next one and no dynode is saturated. With $\delta = 4$ and $n = 10$, $G = 4^{10} = 1.05 \times 10^{6}$, and the pulse carries the charge $1.05 \times 10^{6} \times \const{e} = \qty{1.68e-13}{C}$. If it arrives in $\qty{5}{ns}$, the current is $\qty{34}{\micro A}$, and across $\qty{50}{\ohm}$ it gives a pulse of $\qty{1.7}{mV}$, easy to count.

::: figure fig:pho-pmt {fig=q1-04-pmt width=1 alt="A scheme of a long glass tube. On the left a window with a thin layer labelled photocathode; a wavy arrow labelled photon enters through it. Inside, ten small curved plates labelled dynodes sit in two staggered rows, upper and lower, from left to right. A zigzag path of arrows, labelled electrons, runs from the cathode to the first dynode and on from dynode to dynode, the number of arrows growing along the tube. On the right a plate labelled anode collects them. Below the tube a row of labels gives the voltages 0, 100, 200 and so on up to 1100 volts."}
A photomultiplier tube, a scheme not to scale. One photon frees one electron from the photocathode. Each dynode, about $\qty{100}{V}$ above the one before, sends out several electrons for each one that hits it, and the anode collects a pulse of about a million electrons.
:::

Not every photon frees an electron. The **quantum efficiency** is the fraction of the photons that give an electron. It is 20 to 30 percent for the best photocathodes in blue light, and less in red light. And not every pulse comes from a photon. At room temperature a few electrons leave the cathode with their thermal energy only. These dark counts set the faintest light that the tube can measure. The first photomultipliers were built in the 1930s, and they soon counted single photons of visible light.

## One photon at a time

In 1909 Geoffrey Taylor, a young researcher at Cambridge, photographed the shadow of a needle in dim light [@taylor1909]. The light was so dim that the longest exposure took about 2000 hours, three months. The shadow of a needle has fringes of interference, and fringes come from waves. Suppose that light were a stream of photons that interfere only with each other. Then the fringes might fade in the dimmest light, where the photons are far apart. But Taylor found that the fringes were as sharp in the dimmest light as in bright light. By later estimates, his light had on average much less than one photon at a time in the apparatus.

A modern camera that counts single photons shows how an image builds up, @fig:pho-photon-buildup. Each photon gives one dot, at a random place. The probability of a dot at a place is proportional to the intensity of the wave at that place. With 20 dots there is no pattern; with 2000 the fringes show. The photon and the wave are not two theories of which one is wrong: the wave gives the probability, and the photon gives the event. Volume Q2 develops this rule.

::: figure fig:pho-photon-buildup {fig=q1-04-photon-buildup width=1 interactive=photon-buildup alt="Five panels side by side. The first four are squares with black dots at random places: 20 dots with no pattern, 200 dots, 2000 dots in which vertical bands with more dots and bands with fewer dots alternate, and 20000 dots shown as grey shading with seven dark vertical bands, darkest in the middle. The fifth panel is a plot of the number of dots against the horizontal position, a histogram of the 20000 dots, with a smooth curve of the wave intensity, the square of a cosine under a wider envelope, drawn through it."}
A simulation, not a measurement: the image of two slits, built from single photons. Each photon lands at a place drawn at random with a probability proportional to the intensity of the wave. From left to right, 20, 200, 2000 and 20000 photons, and the histogram of the 20000 with the intensity of the wave (curve).
:::

## The name

Einstein called the quantum of light a light quantum, Lichtquant. The word photon comes from the chemist Gilbert Lewis, who proposed it in a letter to Nature in 1926 [@lewis1926]. His photon was not Einstein's quantum: he thought of an atom of light that is never created or destroyed. That idea failed, because atoms create and destroy photons in every emission and absorption, but the name stayed. In 1927 the fifth Solvay conference in Brussels had the title "Electrons and photons", and the word was in general use soon after.

::: check chk:pho-photons
1. How many photons each second does a red laser pointer of $\qty{1.00}{mW}$ at $\qty{650}{nm}$ send out? Is the number larger or smaller than for the green pointer of @ex:pho-laser-flux, and why?
2. A photomultiplier has 12 dynodes with $\delta = 3.5$. Find its gain.
3. In @fig:pho-photon-buildup, what would a detector that counts the total of all photons, with no position, show as the photons arrive?
:::
