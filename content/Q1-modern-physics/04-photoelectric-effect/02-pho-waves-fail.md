---
title: Why waves fail
---

The last section ended with four results that a wave does not predict. But a wave of light carries energy, and electrons do take energy from the light. So we give the wave theory its best chance. In it, the energy of a beam is spread evenly over its wave front and flows into the metal at a steady rate. The electric field of the wave pushes the electrons of the metal to and fro. An electron leaves when it has collected enough energy. Chapter 1 made a first estimate of the time that this takes (@est:cri-delay). Here we make the estimate for potassium and compare it with the measurement of Lawrence and Beams. Then we ask how the energy of a shaken electron depends on the power and the frequency of the wave.

## The energy on one atom

A wave of the intensity $I$ carries the power $I$ through each unit area of its wave front. Let all of it be absorbed in the top layer of atoms of the metal, and let each atom take an equal part. This is the best case for the wave. A real metal reflects a part of the light, and the rest goes some tens of nanometres into the metal. There many more atoms share it. An atom of the top layer takes the area $a$ of the surface, and it collects the energy $Ia$ each second. An electron needs a certain energy to get out of the metal, the work function, which Section 3 defines (@sec:pho-einstein-equation). It can leave when its atom has collected this energy. So the delay is

$$
t = \frac{\phi}{Ia},
$$ {#eq:pho-delay}

where $\phi$ is the work function.

::: example ex:pho-delay (The delay for potassium)
Potassium has the density $\qty{862}{kg/m^3}$ and the molar mass $\qty{39.10}{g/mol}$, and its work function is $\qty{2.30}{eV}$ [@michaelson1977]. Find the delay of @eq:pho-delay in light of $\qty{1}{W/m^2}$, about the intensity in a room lit by lamps.

The number of atoms per unit volume is $n = \rho N_\mathrm{A}/M = \qty{1.328e28}{m^-3}$. Each atom takes a cube of the side $n^{-1/3} = \qty{0.422}{nm}$, so an atom of the surface takes the area $a = n^{-2/3} = \qty{1.78e-19}{m^2}$. The power on one atom is $Ia = \qty{1.78e-19}{W}$, and the energy $\phi = \qty{2.30}{eV} = \qty{3.685e-19}{J}$ takes $t = \qty{2.07}{s}$. In light a million times dimmer, $\qty{1e-6}{W/m^2}$, the delay is $\qty{2.07e6}{s}$, about 24 days.
:::

@fig:pho-wave-energy shows the energy that one atom collects against the time, for four intensities. The time grows as $1/I$. In dim light a wave would make the electrons wait for minutes, days or years before the first one leaves.

::: figure fig:pho-wave-energy {fig=q1-04-wave-energy width=1 alt="A plot on logarithmic scales of the energy collected by one atom, from 10 to the minus 10 to 10 to the 2 electronvolts, against the time from 10 to the minus 10 to 10 to the 8 seconds. Four parallel straight lines rise to the right, labelled with the intensities 1000, 1, 0.001 and 0.000001 watts per square metre, from left to right. A horizontal dashed line at 2.30 electronvolts is labelled phi. The lines cross it at 0.002 seconds, 2 seconds, 2000 seconds and 2 million seconds, about 24 days, marked by dots. A narrow shaded strip at the left edge covers the times below 3 nanoseconds, and all four lines are far below the dashed line inside it."}
The energy that one atom of the surface of potassium would collect from a wave, against the time, if the wave gave each atom an equal share, for four intensities. The electron could leave when the energy reaches the work function, $\qty{2.30}{eV}$. The shaded strip marks the times below $\qty{3}{ns}$, within which Lawrence and Beams saw the electrons.
:::

## No delay

So in the light of a room a wave makes the electrons wait some seconds. In 1928 Lawrence and Beams looked for this delay with a shutter that opened and closed in a few nanoseconds.

::: experiment xp:pho-lawrence-beams (The time between the light and the electrons, 1928)
Ernest Lawrence and Jesse Beams at Yale University lit a photocell with a surface of potassium hydride by flashes of light about $\qty{1e-8}{s}$ long [@lawrence1928]. The flashes came from a spark through a fast shutter, a Kerr cell between two crossed polarizers, @fig:pho-kerr-shutter. A liquid in the cell turns the polarization of the light only while a voltage is on it. So the shutter lets light through only while the voltage is on. The voltage came along wires from a spark gap, and the length of the wires set the times at which the shutter opened and closed. If the electrons left the metal only some time after the light arrived, the current in the shortest flashes would fall behind the light. Lawrence and Beams found that the emission begins less than $\qty{3e-9}{s}$ after the light arrives. This is an upper limit: the delay, if there is one, was too short for their method.
:::

::: figure fig:pho-kerr-shutter {fig=q1-04-kerr-shutter width=1 alt="A scheme in a row from left to right. A spark on the left, labelled spark, sends light, labelled light, along a horizontal line. The light passes a first polarizer, drawn as a thin plate with a vertical double arrow and labelled polarizer, then a box labelled Kerr cell with two metal plates inside, then a second plate with a horizontal double arrow, labelled crossed polarizer, and falls on a photocell on the right, labelled photocell. Below the Kerr cell a wire from its lower plate leads to a box labelled voltage pulse, with a sketch of a short rectangular pulse."}
The idea of the shutter of Lawrence and Beams, a scheme not to scale and not their drawing. A Kerr cell between two crossed polarizers lets light through only while a voltage pulse is on the cell. The light then falls on the photocell.
:::

The measured delay is less than $\qty{3e-9}{s}$, but the wave of @ex:pho-delay needs $\qty{2}{s}$ in the light of a room. The difference is a factor near $10^{9}$. So the electron does not collect the energy of the light bit by bit. It gets it all at once.

## Energy and frequency

The delay is one failure, and the energy of the electrons is a second. A wave that shakes a free electron gives it a mean kinetic energy, and we can compute it. Then we compare it with the energies that the electrons have.

::: derivation der:pho-shaken (The energy of an electron shaken by a wave)
Let the electric field of a wave at the electron be $E_0\cos\omega t$, along $x$. The magnetic force is smaller by the factor $v/c$, and we leave it out. Newton's law for a free electron is $m_\mathrm{e}\,\mathrm{d}v/\mathrm{d}t = -eE_0\cos\omega t$, and with $v$ zero on average,

$$
v = -\frac{eE_0}{m_\mathrm{e}\omega}\sin\omega t.
$$

The mean of $\sin^2$ over a period is $\frac{1}{2}$, so the mean kinetic energy is $e^2E_0^2/(4m_\mathrm{e}\omega^2)$. The intensity of a wave in vacuum is $I = \frac{1}{2}c\varepsilon_0E_0^2$ (@sec:emw-energy). With $E_0^2 = 2I/(c\varepsilon_0)$,

$$
\bar{K} = \frac{e^2 I}{2c\varepsilon_0 m_\mathrm{e}\omega^2}.
$$ {#eq:pho-shaken}
:::

@eq:pho-shaken holds for a free electron in a uniform wave whose field is much smaller than the field that would make the electron fast. For violet light of $\qty{404.7}{nm}$ and $I = \qty{1}{W/m^2}$, it gives $\bar{K} = \qty{1.5e-18}{eV}$. This is about $10^{18}$ times less than the energies that the electrons have. To give a mean energy of $\qty{1}{eV}$, the wave would need an intensity near $\qty{6.5e17}{W/m^2}$. The formula also has the wrong form. It grows in proportion to the intensity, but the measured $K_\mathrm{max}$ does not depend on the intensity. It falls as $1/\nu^2$, but the measured $K_\mathrm{max}$ grows with $\nu$. @fig:pho-wave-vs-data puts the two side by side.

::: figure fig:pho-wave-vs-data {fig=q1-04-wave-vs-data width=1 alt="Two panels without numbers on the axes. Left panel: K max against the intensity I. A dashed line labelled wave rises from the origin; a solid horizontal line labelled measured stays at one height. Right panel: K max against the frequency nu. A dashed curve labelled wave starts high at low frequency and falls toward zero; a solid line labelled measured is zero up to the frequency nu0 and then rises as a straight line."}
What a wave predicts and what is measured, a sketch with no scale. (a) The largest energy of the electrons against the intensity of the light, at a fixed frequency. (b) The largest energy against the frequency of the light, at a fixed intensity.
:::

But the electrons in a metal are not free. A bound electron takes the most energy from a wave at the frequency of its own vibration, by resonance. Such a resonance would give a peak in the energy at one frequency, different for each metal. The measurements show no peak: the energy grows on a straight line above $\nu_0$, with the same slope for every metal.

In 1902 Lenard proposed that the light only triggers the release of an electron, and that the energy comes from inside the atom [@lenard1902]. This explains why the energy does not depend on the intensity. But it does not explain why the energy grows with the frequency of the light, with the same slope for every metal. So by 1905 the wave theory explained interference and diffraction, but none of results 2 to 5 of @sec:pho-observations.

::: check chk:pho-waves-fail
1. By @eq:pho-delay, how does the delay change when the intensity is doubled? When the work function is doubled?
2. In @der:pho-shaken, how does the mean energy of the electron change when the wavelength of the light is halved at the same intensity?
3. Which of the five results of @sec:pho-observations does the trigger proposal of Lenard explain, and which does it not?
:::
