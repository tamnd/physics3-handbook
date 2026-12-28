---
title: When wires are not just wires
---

Every circuit in this volume so far has been drawn as parts joined by lines, and each line was a node: one voltage along its whole length, and the current that goes in at one end comes out at the other at the same moment. This is a model, and the opening of the chapter asked when it fails. The answer needs the speed at which a change moves along a wire, and the frequencies of the signal, which the earlier sections taught you to read.

## The lumped model

::: definition def:sig-lumped (The lumped model of a circuit)
A circuit obeys the **lumped circuit model** when each part can be described by one current and one voltage between its ends, and each wire by one voltage along its length. Then Kirchhoff's two rules hold at each moment, and the circuit is a network of resistors, capacitors, coils and sources joined at nodes.
:::

The model hides the fields. A capacitor keeps its electric field between its plates, and a coil keeps its magnetic field inside its turns, so the rest of the circuit does not feel them. A wire is taken to have no field around it that matters. All of this is true only when a change in one place is felt everywhere in the circuit at once, or nearly so.

A change does not arrive at once. A voltage step at one end of a pair of wires moves along them as a wave, at a speed $v$ set by the insulation around the wires. In a coaxial cable with solid polyethylene inside, $v = c/\sqrt{\varepsilon_\mathrm{r}}$ with $\varepsilon_\mathrm{r} = 2.25$, so $v = 0.667c = \qty{2.0e8}{m/s}$. A sine of frequency $f$ on the wire then has the wavelength $\lambda = v/f$ along it. When the wire is a small part of a wavelength, the voltage at one end and at the other differ by a small part of a period, and the wire is a node. When the wire is comparable with a wavelength, the voltage changes sign along it, and there is no single voltage of the wire to speak of.

A rule of thumb draws the line at a tenth of a wavelength:
$$ \ell < \frac{\lambda}{10} = \frac{v}{10f} . $$ {#eq:sig-lumped}
Here $f$ is the highest frequency in the signal that matters. For a signal with edges, the edges set it: by @eq:sig-rise-time an edge that rises in $t_\mathrm{r}$ has its sines up to about $0.35/t_\mathrm{r}$, so the rule becomes a delay $\ell/v$ along the wire shorter than about $t_\mathrm{r}/3.5$. A slow signal can travel through a long wire, and a fast one only through a short one.

::: example ex:sig-two-cables (The two cables of the opening)
*Problem.* A speaker cable and an antenna cable are both $\qty{5}{m}$ long, and a change moves along each at $\qty{2.0e8}{m/s}$. Find the wavelength in each cable at the highest frequency it carries, $\qty{20}{kHz}$ and $\qty{100}{MHz}$, and test @eq:sig-lumped. By what phase does the far end of each cable lag the near end?

*Solution.* At $\qty{20}{kHz}$, $\lambda = \qty{2.0e8}{m/s}/\qty{2.0e4}{Hz} = \qty{10}{km}$. The cable is $5/10000 = 5 \times 10^{-4}$ of a wavelength, two hundred times less than the limit, and the far end lags by $360^\circ \times 5 \times 10^{-4} = 0.18^\circ$. At $\qty{100}{MHz}$, $\lambda = \qty{2.0}{m}$, and the cable holds $2.5$ wavelengths: the lag is $900^\circ$, and @eq:sig-lumped fails by a factor of 25.

*Check.* The wavelengths in free space of the opening, $\qty{15}{km}$ and $\qty{3.0}{m}$, are larger by $c/v = 1.5$. The test of the speaker cable passes with either number, and the test of the antenna cable fails with either.
:::

## The speaker cable is a small resistor

Inside the lumped model the speaker cable is not nothing: it is a resistance and an inductance in series with the speaker. A pair of copper wires of $\qty{0.75}{mm^2}$ each, $\qty{5}{m}$ long, has $\qty{10}{m}$ of copper in the loop, and by $R = \rho\ell/A$ with $\rho = \qty{1.68e-8}{Ω.m}$ its resistance is $\qty{0.22}{Ω}$. With a speaker of $\qty{8}{Ω}$ the cable and the speaker make a divider, and the speaker gets $8/8.22 = 0.973$ of the voltage, a loss of $0.24$ dB. The loop also has an inductance of about $\qty{0.6}{\mu H}$ for each metre, $\qty{3}{\mu H}$ in all, whose reactance at $\qty{20}{kHz}$ is $\qty{0.38}{Ω}$, and the loss at the top of the band grows to $0.25$ dB. These are the effects that a better speaker cable can reduce, and they are well below what an ear can hear. A thin cable over a long run is another matter: $\qty{20}{m}$ of bell wire of $\qty{0.2}{mm^2}$ has $\qty{3.4}{Ω}$ in the loop and takes $3.0$ dB from an $\qty{8}{Ω}$ speaker, a fault that the lumped model finds at once.

## The antenna cable is a path for a wave

The lumped model can still describe the long cable, if the cable is cut into short pieces. Each piece of length $\Delta x$, much shorter than a wavelength, is lumped: it has a small inductance $L'\Delta x$ along the wires and a small capacitance $C'\Delta x$ between them, where $L'$ and $C'$ are the inductance and the capacitance for each metre (@fig:sig-cable-ladder). A coaxial cable for television, of $\qty{75}{Ω}$ with polyethylene inside, has $C' = \qty{67}{pF/m}$ and $L' = \qty{375}{nH/m}$.

::: figure fig:sig-cable-ladder {fig=e2-02-cable-ladder width=1}
A long pair of wires as a chain of short pieces, each short enough to be lumped. Each piece of length $\Delta x$ has the inductance $L'\Delta x$ along the wires and the capacitance $C'\Delta x$ between them. A change at the source charges the first capacitance through the first coil, then the next, and so moves along the chain at the speed $1/\sqrt{L'C'}$.
:::

A step at the source cannot reach the far end at once. It must first charge the capacitance of the first piece through the inductance of the first piece, then the second, and so on, and it moves along the chain at the speed $v = 1/\sqrt{L'C'}$. With the numbers of the television cable, $L'C' = 2.5 \times 10^{-17}\ \mathrm{s^2/m^2}$, and $v = \qty{2.0e8}{m/s}$: the speed of the opening. While the step moves, the source sees only the pieces that it has reached, and they take a current in proportion to the voltage, $I = V/Z_0$ with $Z_0 = \sqrt{L'/C'} = \qty{75}{Ω}$. This is the impedance that the shop prints on the cable. When the wave reaches the far end, a load of $\qty{75}{Ω}$ takes it all, as though the cable went on for ever. Any other load sends part of it back, and the part that returns mixes with the signal. This is why an antenna cable must be of the right kind, with the right load at its end. Chapter 12 works this out.

## Where the line falls

@fig:sig-lumped-map places some circuits on both sides of the line. The mains at $\qty{50}{Hz}$ have a wavelength of $\qty{6000}{km}$ along an overhead line, where the speed is close to $c$. The wiring of a house is lumped many times over, but a power line of $\qty{1000}{km}$ is a sixth of a wavelength long, and the engineers of a grid treat it as a line with waves. A track on a circuit board, $\qty{10}{cm}$ long, carries the edges of a fast logic chip, which rise in about $\qty{1}{ns}$. These edges have sines up to $\qty{350}{MHz}$, the speed on the board is about $\qty{1.5e8}{m/s}$, and the wavelength is $\qty{43}{cm}$: the track is a quarter of a wavelength, well above the limit, and the designers of boards treat each fast track as a line with its own $Z_0$. The breadboard of the lab of this chapter is $\qty{10}{cm}$ across and carries at most $\qty{20}{kHz}$; it is lumped by a factor of $10^4$.

::: figure fig:sig-lumped-map {fig=e2-02-lumped-map width=1}
The size of a circuit against the highest frequency of its signal, both on log axes. The line is $\ell = \lambda/10$ in a cable, with $v = \qty{2.0e8}{m/s}$. Below it the lumped model holds; above it the wires are paths for waves. The speaker cable, the wiring of a house and the breadboard of the lab lie far below the line; the antenna cable, a track on a board with edges of $\qty{1}{ns}$ and an overhead power line of $\qty{1000}{km}$ lie above it.
:::

A long wire fails in a second way, which this volume names but does not treat. A loop or a rod that is a good part of a wavelength long radiates part of its energy into space, and then it is an antenna. At $\qty{20}{kHz}$ no circuit on a bench is large enough to radiate much.

::: check chk:sig-lumped
1. A change moves along a cable at $\qty{2.0e8}{m/s}$. Up to what frequency can a cable of $\qty{1.0}{m}$ be treated as lumped by @eq:sig-lumped?
2. The edges of a signal rise in $\qty{5}{ns}$. Is a cable of $\qty{30}{cm}$, with the speed of question 1, lumped for this signal?
3. Find $Z_0$ and $v$ for a cable with $C' = \qty{100}{pF/m}$ and $L' = \qty{250}{nH/m}$.
4. A speaker of $\qty{4}{Ω}$ is joined by $\qty{10}{m}$ of a pair of copper wires of $\qty{1.5}{mm^2}$. Find the resistance of the loop and the loss in decibels.
:::
