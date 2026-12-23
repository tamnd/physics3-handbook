---
title: Photocells, solar cells and the eye
---

A solar panel on a roof, the camera of a phone and your own eye all turn light into an electric signal. None of them holds a vacuum. In a phototube a photon frees an electron from a metal into a vacuum. But in a solid an electron can also take the energy of one photon and stay inside, free to move. This inner photoelectric effect runs solar cells and the sensors of cameras. A similar step in a molecule of the retina starts vision. This section explains each of them with Einstein's rule: one photon, one electron.

## The band gap

In a metal the electrons fill the levels up to the top of a sea. Above the top there are empty levels at every energy (@fig:pho-fermi-sea). In a semiconductor such as silicon, the levels form two bands, @fig:pho-band-gap. The lower band, the valence band, is full. The upper band, the conduction band, is empty at low temperature. Between them is a range of energies with no levels, the band gap $E_\mathrm{g}$. Volume C1 explains why the gap exists. For silicon $E_\mathrm{g} = \qty{1.12}{eV}$ at room temperature.

::: figure fig:pho-band-gap {fig=q1-04-band-gap width=0.8 alt="An energy scheme. A shaded horizontal band at the bottom is labelled valence band, full. An empty band higher up is labelled conduction band. The space between them is marked by a double arrow labelled E g. A wavy arrow labelled h nu comes from the left to a point at the top of the valence band. A vertical arrow rises from that point to a dot in the conduction band, and an open circle labelled hole stays at the start of the arrow. A short wavy arrow labelled h nu less than E g on the far left ends in the gap with a cross."}
The bands of a semiconductor, a scheme not to scale. A photon with $h\nu \geq E_\mathrm{g}$ lifts an electron from the full valence band to the empty conduction band and leaves a hole. A photon with $h\nu < E_\mathrm{g}$ finds no level to lift an electron to, and it passes through.
:::

A photon with $h\nu \geq E_\mathrm{g}$ can lift an electron across the gap. The electron is then free to move in the conduction band. The empty place that it leaves in the valence band, the hole, moves as a positive charge. A photon with $h\nu < E_\mathrm{g}$ cannot do this. So a semiconductor has a threshold, like a metal, at

$$
\lambda_\mathrm{g} = \frac{hc}{E_\mathrm{g}}.
$$ {#eq:pho-gap-threshold}

For silicon $\lambda_\mathrm{g} = (\qty{1239.84}{eV.nm})/(\qty{1.12}{eV}) = \qty{1107}{nm}$, in the near infrared. Silicon absorbs all visible light and is transparent to light of longer wavelengths. The rule holds for a gap in which the electron needs no help from the vibrations of the crystal. Silicon needs this help near the threshold, so it absorbs weakly there. But the threshold stays at $E_\mathrm{g}$.

## The solar cell

A solar cell is a thin plate of a semiconductor with a built-in electric field near its front surface. Each photon with $h\nu \geq E_\mathrm{g}$ gives one electron and one hole, and the field drives them to opposite contacts. The current is $e$ times the number of these photons that are absorbed each second. But the energy that each pair can deliver is at most about $E_\mathrm{g}$. An electron lifted high into the conduction band falls to the bottom of the band within a fraction of a nanosecond. On the way it gives the rest of $h\nu - E_\mathrm{g}$ to the crystal as heat.

So a cell loses energy in two ways, @fig:pho-solar. Photons below the gap pass through and give nothing. Photons above the gap give only $E_\mathrm{g}$ each. Suppose that every photon above the gap gives one pair with the energy $E_\mathrm{g}$. Then the fraction of the power of the light that the cell delivers is

$$
\eta_\mathrm{u} = \frac{E_\mathrm{g}\,\dot{N}(h\nu \geq E_\mathrm{g})}{P},
$$ {#eq:pho-ultimate}

where $\dot{N}(h\nu \geq E_\mathrm{g})$ is the photon flux above the gap and $P$ the power of the light, both per unit area. William Shockley and Hans Queisser called this the ultimate efficiency [@shockley1961].

::: figure fig:pho-solar {fig=q1-04-solar width=1 alt="A plot of the spectral irradiance of sunlight above the air, in watts per square metre per micrometre, from 0 to 2200, against wavelength from 0.2 to 2.5 micrometres. The curve rises steeply to a peak near 0.45 micrometres and falls slowly to the right. A vertical dashed line at 1.107 micrometres is labelled silicon gap. Left of the line, the area under the curve is split by a second curve, lower than the first, into a lower part labelled delivered and an upper part labelled heat. Right of the line, the area under the curve is labelled passes through."}
The spectrum of the Sun above the air, from the table of the data set `solar-am0` (ASTM E490) [@astm2000], and the parts that a cell of silicon can use. Left of the gap at $\qty{1107}{nm}$, the lower curve is the spectrum times $\lambda/\lambda_\mathrm{g}$: each photon delivers only $E_\mathrm{g}$, and the rest becomes heat. The light right of the gap passes through.
:::

::: example ex:pho-silicon-limit (The ultimate efficiency of silicon)
Find the ultimate efficiency of a cell of silicon, $E_\mathrm{g} = \qty{1.12}{eV}$, in sunlight above the air, and the largest current per square centimetre.

The table of `solar-am0` gives $P = \qty{1366}{W/m^2}$ and, summed below $\qty{1107}{nm}$ as in @ex:pho-sun-photons, $\dot{N} = 3.319 \times 10^{21}$ photons per square metre and second. By @eq:pho-ultimate,

$$
\eta_\mathrm{u} = \frac{\qty{1.12}{eV} \times \qty{1.602e-19}{J/eV} \times 3.319 \times 10^{21}\ \mathrm{m^{-2}\,s^{-1}}}{\qty{1366}{W/m^2}} = 0.436.
$$

The largest current is $e\dot{N} = \qty{532}{A/m^2}$, which is $\qty{53.2}{mA/cm^2}$. The sum also shows where the rest goes: 25.4 percent of the power is in photons below the gap, and 31.0 percent becomes heat.
:::

The ultimate efficiency is not the true limit. A warm cell also sends out light, as every body does. And some electrons and holes meet and give a photon back, so the cell loses them. Shockley and Queisser took these losses into account [@shockley1961]. For a gap of $\qty{1.1}{eV}$ in the light of a black body at $\qty{6000}{K}$, they found a limit of about 30 percent. The best cells of silicon reach about 27 percent today. A larger gap gives more energy per photon but fewer photons, and a smaller gap gives the opposite. So there is a best gap, near $\qty{1.1}{eV}$ to $\qty{1.4}{eV}$ for sunlight. Cells of several layers with different gaps, the largest gap on top, use more of the spectrum.

## Camera sensors

The sensor of a phone camera is a grid of millions of small cells of silicon, the pixels. During an exposure each pixel collects the electrons that the photons free in it. At the end the sensor counts the charge of each pixel. The quantum efficiency, the fraction of the photons that give a collected electron, is 50 to 80 percent in green light for a good sensor. A pixel holds some thousands to tens of thousands of electrons before it is full.

The photons arrive at random times, so the number that a pixel collects in an exposure scatters. If the mean number is $\bar{N}$, the scatter has the standard deviation $\sqrt{\bar{N}}$, by the Poisson distribution (math3:P1, Chapter 5). A pixel with $\bar{N} = 10000$ has the scatter 100, which is 1 percent. In dim light, with $\bar{N} = 100$, the scatter is 10 percent, and the image looks grainy. This shot noise comes from the photons themselves, not from the sensor, and no sensor can remove it. A camera in dim light needs a longer exposure or a larger lens, to collect more photons.

## The threshold of vision

The rods of the retina see in dim light. In 1942 Selig Hecht, Simon Shlaer and Maurice Pirenne at Columbia University measured the least light that a human eye can see [@hecht1942]. Each of the three authors sat in the dark for half an hour and looked at a small red point. Flashes of green light, of $\qty{510}{nm}$ and $\qty{1}{ms}$, fell on a field of the retina $20^\circ$ to the side, where the rods are dense. For each flash the observer said whether he saw it. For a flash that he saw six times in ten, $54$ to $148$ photons reached the cornea.

Most of these photons never reach a rod. About 4 percent are reflected at the cornea. About half of the rest are absorbed in the eye before the retina. Of the photons that reach the retina, at most 20 percent are absorbed by the molecules of the rods. So 5 to 14 photons are absorbed. The field held about 500 rods, so two photons rarely fall on the same rod: one photon is enough to excite one rod.

The authors tested this number with the statistics of the photons, @fig:pho-vision. Let a flash give on average $a$ absorbed photons. Then the number $k$ in one flash follows the Poisson distribution. If the eye needs at least $n$ photons, the probability of seeing is

$$
P_n(a) = \sum_{k \geq n} \frac{a^k}{k!}e^{-a}.
$$ {#eq:pho-seeing}

The fraction of the photons that are absorbed only shifts the curve along a logarithmic axis of the light. But $n$ sets its shape: a larger $n$ gives a steeper curve. The measured fractions of seen flashes against the logarithm of the light had the shapes of $n = 5$, 6 and 7 for the three observers. This agrees with the 5 to 14 from the losses. So it is a measurement of the size of a quantum of light, made with the eye itself.

::: figure fig:pho-vision {fig=q1-04-vision width=1 alt="A plot of the probability of seeing, from 0 to 1, against the mean number of absorbed photons a, from 0.5 to 50 on a logarithmic axis. Four S-shaped curves, labelled n = 1, 3, 6 and 9 from left to right, rise from near 0 to near 1. The curve for n = 1 is the least steep, and the curves become steeper as n grows. A horizontal dotted line at 0.6 crosses them."}
The probability of seeing a flash, @eq:pho-seeing, if the eye needs at least $n$ absorbed photons, against the mean number $a$ absorbed per flash. A larger $n$ gives a steeper curve. The measured curves of Hecht, Shlaer and Pirenne had the shapes of $n = 5$ to 7 [@hecht1942]. The dotted line marks seeing six flashes in ten.
:::

::: example ex:pho-eye (The photons of the dimmest flash)
A flash of $\qty{510}{nm}$ brings 100 photons to the cornea. Find its energy. Then find the probability that the eye sees it. The eye needs 6 absorbed photons and absorbs 9.6 percent of the photons at the cornea.

One photon has $hc/\lambda = (\qty{1239.84}{eV.nm})/(\qty{510}{nm}) = \qty{2.431}{eV}$, so the flash has $100 \times \qty{2.431}{eV} = \qty{243.1}{eV}$, which is $\qty{3.89e-17}{J}$. The mean number absorbed is $a = 0.96 \times 0.5 \times 0.2 \times 100 = 9.6$. By @eq:pho-seeing with $n = 6$, $P_6(9.6) = 1 - e^{-9.6}(1 + 9.6 + 9.6^2/2 + 9.6^3/6 + 9.6^4/24 + 9.6^5/120) = 0.916$. A flash of half the energy, $a = 4.8$, is seen with $P_6(4.8) = 0.349$.
:::

::: check chk:pho-applications
1. Germanium has $E_\mathrm{g} = \qty{0.67}{eV}$. Find its threshold wavelength. Does a cell of germanium give a current in the light of a red LED of $\qty{630}{nm}$?
2. A cell with a larger gap gives more energy for each photon. Why is its ultimate efficiency not larger?
3. A pixel collects 400 electrons on average. What is the scatter of the number in percent?
:::
