---
title: "Lab: the coherence length of an LED"
---

How far can the arms of a Michelson differ before the fringes of an LED fade? This lab measures that distance for a red LED and for a laser pointer, and finds the width of each spectrum from it. It uses the Michelson of the kitchen-table lab of Chapter 7 (@sec:ifr-michelson-lab). The tables of this section show simulated readings, not a measurement, and @fig:coh-lab-setup shows the set-up.

::: figure fig:coh-lab-setup {fig=e3-08-lab-setup width=1}
The set-up seen from above, not to scale. The LED shines through a pinhole in foil and a short lens onto the beam splitter BS. The laser pointer can take the place of the LED. The mirror M2 moves on the screw of the kit. A phone with its light sensor at the centre of the fringes on the card reads the irradiance.
:::

## The model

The visibility of the fringes against the path difference $x$ is the degree of coherence $\lvert\gamma\rvert$ of the light (@eq:coh-visibility). It is multiplied by a factor $\mathcal{V}_0$ below 1 for unequal beams and imperfect mirrors. When the mirror moves by $m$ from equal paths, $x = 2m$. The spectrum of an LED is close to a Gaussian of width $\Delta\lambda$ at half height, so
$$ \mathcal{V} = \mathcal{V}_0 \exp\!\left[-\frac{(\pi\,\Delta\sigma\,x)^2}{4\ln 2}\right] , \qquad \Delta\sigma = \frac{\Delta\lambda}{\lambda^2} . $$ {#eq:coh-lab-gauss}
The visibility falls to half its peak where the exponent is $-\ln 2$. That is at the path difference $x_{1/2} = 2\ln 2/(\pi\Delta\sigma) = 0.441/\Delta\sigma$. The coherence length of a Gaussian is $\ell_\mathrm{c} = 0.664/\Delta\sigma$ (@tbl:coh-tau-c), so
$$ \ell_\mathrm{c} = 1.51\,x_{1/2} , \qquad \Delta\lambda = \frac{0.441\,\lambda^2}{x_{1/2}} . $$ {#eq:coh-lab-width}
A red LED with $\Delta\lambda = \qty{20}{nm}$ at \qty{630}{nm} gives $x_{1/2} = \qty{8.8}{\micro m}$. The fringes are strong only while the mirror is within about \qty{4}{\micro m} of equal paths, a few divisions of the screw.

The LED is a wide source, a chip about \qty{0.3}{mm} across seen close up. So the pinhole matters too: it narrows the angle of the source, and the fringes on the card become wide enough for the sensor (@sec:coh-spatial).

::: lab lab:coh-led-coherence (The coherence length of an LED) {kind=home kit=optics}
*Goal.* Measure the visibility of the fringes against the position of the mirror, with a red LED and with a laser pointer. Find the coherence length of each, and the width of each spectrum from @eq:coh-lab-width.

*Kit.* The Michelson kit of Chapter 7, with a screw that moves M2 by \qty{1}{\micro m} for each division. A clear, bright red LED of 5 mm with its data sheet (peak \qty{630}{nm}, width \qty{20}{nm}), and a clear, bright white LED. They must be bright, since the phone sensor reads the fringes behind a pinhole of \qty{0.5}{mm}. A battery holder for three AA cells, \qty{4.5}{V}, and a resistor of \qty{150}{\ohm}. They drive about \qty{10}{mA} through the white LED and about \qty{17}{mA} through the red one. A red laser pointer of class 2, with a power below 1 mW. Kitchen foil and a pin, and a short lens of 25 to \qty{50}{mm}, best the \qty{25}{mm} end of that range. A white card, tape, and a phone with the free app phyphox. A dark room.

*Steps.*

1. Align the Michelson with the laser, as in Chapter 7, until rings appear on the card. Make the arms equal to within about a millimetre with a ruler.
2. Turn the screw of M2 in the direction in which the rings shrink inwards and grow wider. Stop when only one or two rings fill the card. The arms are then equal to within about \qty{0.1}{mm}.
3. Prick a hole about \qty{0.5}{mm} across in the foil. Tape it in front of the red LED, and put the lens after it with the pinhole at its focus, in place of the laser. Turn the screw slowly, one division at a time, and watch the card. Red fringes appear within about \qty{10}{\micro m} of equal paths.
4. Put the white LED, with the same pinhole, in place of the red one. Turn the screw slowly until a few coloured fringes with a white centre appear, the white-light fringe of @sec:coh-temporal. Stop at the white centre. This is equal paths, $m = 0$.
5. Put the red LED back. Tape the phone with its light sensor at the centre of the fringes, and open the *Light* measurement of phyphox.
6. Switch off the LED and read the sensor. This is the dark reading of the room; subtract it from every reading.
7. Turn the screw back to below $m = \qty{-10}{\micro m}$. From there on turn it in one direction only. Then the slack of the screw, the small free turn before the mirror moves, stays taken up. Take settings from $-10$ to $\qty{10}{\micro m}$ in steps of 2 divisions. At each, read the largest and the smallest irradiance while the screw goes on by one more division. That move is \qty{2}{\micro m} of path, about 3 fringes, and $m$ is its middle. Find $\mathcal{V} = (I_\mathrm{max} - I_\mathrm{min})/(I_\mathrm{max} + I_\mathrm{min})$.
8. Put the laser in place of the LED. Its beam is about \qty{0.8}{mm} wide and keeps step across its whole width (@sec:coh-speckle), so it needs no pinhole. Turn the screw back to below $m = 0$, and repeat step 7 in steps of \qty{0.1}{mm}, out to \qty{0.6}{mm}.

::: safety
The laser is a red pointer of class 2, below 1 mW. Never look into the beam or its reflections in the mirrors and the beam splitter; look only at the card. Keep the beam below the height of the eyes, and never point it at a person or an animal. Do not look into a bright LED from close up for long. Use the resistor with the LED, or the LED and the cells get hot. Pins and foil edges are sharp.
:::
:::

## The analysis

*Simulated readings.* The readings of @tbl:coh-lab-led and @tbl:coh-lab-laser are simulated, not a measurement. They come from @eq:coh-lab-gauss with $\mathcal{V}_0 = 0.90$ and errors of about 0.02. The LED is that of the data sheet, and the laser has \qty{650}{nm} and $\ell_\mathrm{c} = \qty{0.8}{mm}$. Make your own runs and use your own numbers.

| $m$ (µm) | $-10$ | $-8$ | $-6$ | $-4$ | $-2$ | 0 | 2 | 4 | 6 | 8 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\mathcal{V}$ | 0.03 | 0.13 | 0.26 | 0.52 | 0.79 | 0.91 | 0.79 | 0.50 | 0.23 | 0.08 | 0.01 |

: Simulated visibility of the fringes of the red LED against the move $m$ of the mirror from equal paths. {#tbl:coh-lab-led}

The peak of @tbl:coh-lab-led is 0.91, so half of it is 0.455. On the right the visibility passes 0.455 between 4 and \qty{6}{\micro m}. A straight line between the two readings puts it at $m = \qty{4.33}{\micro m}$. On the left the same gives $m = \qty{-4.50}{\micro m}$. So the half width in $m$ is \qty{4.42}{\micro m}, and in path $x_{1/2} = \qty{8.83}{\micro m}$ (@fig:coh-lab-visibility (a)). Then @eq:coh-lab-width gives
$$ \ell_\mathrm{c} = 1.51 \times \qty{8.83}{\micro m} = \qty{13.3}{\micro m} , \qquad \Delta\lambda = \frac{0.441 \times (\qty{630e-9}{m})^2}{\qty{8.83e-6}{m}} = \qty{19.8}{nm} , $$
against \qty{20}{nm} on the data sheet. The \qty{20}{\micro m} of a red LED in @tbl:coh-sources comes from the flat formula $\lambda^2/\Delta\lambda$, which gives \qty{19.8}{\micro m} here. The Gaussian factor 0.664 makes it \qty{13.2}{\micro m}, as this lab finds.

| $m$ (mm) | 0 | 0.1 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\mathcal{V}$ | 0.91 | 0.83 | 0.63 | 0.38 | 0.19 | 0.09 | 0.03 |

: Simulated visibility of the fringes of the laser pointer against the move $m$ of the mirror from equal paths. {#tbl:coh-lab-laser}

The laser fringes of @tbl:coh-lab-laser pass half their peak at $m = \qty{0.27}{mm}$, so $x_{1/2} = \qty{0.54}{mm}$ and $\ell_\mathrm{c} = \qty{0.81}{mm}$. The width of its spectrum is $\Delta\lambda = 0.441 \times (\qty{650e-9}{m})^2/\qty{0.54e-3}{m} = \qty{0.35}{nm}$. That is sixty times narrower than the LED, and too narrow for the spectrometer of Chapter 12. The fringes measure it where the spectrometer cannot.

::: figure fig:coh-lab-visibility {fig=e3-08-lab-visibility width=1}
The simulated readings of @tbl:coh-lab-led and @tbl:coh-lab-laser, not a measurement, against the curve of @eq:coh-lab-gauss. (a) The red LED: the visibility against the move $m$ of the mirror, with the half width of \qty{4.42}{\micro m}. (b) The laser pointer: the same on a scale a hundred times longer.
:::

*Uncertainty.* Each visibility has an error of about 0.02 from the noise of the sensor and the drift of the fringes. A straight line between two readings 2 divisions apart sets the half point to about \qty{0.2}{\micro m}. The screw turns in one direction only, so its slack stays out of the readings. Each reading spans one division, and taking $m$ as the middle of that move keeps the error in $m$ below half a division. Together they give $\ell_\mathrm{c}$ to about 10 percent. A fit of @eq:coh-lab-gauss to all the readings does better than the two half points. The spectrum of a real LED is not a perfect Gaussian, and its far wings add a long weak tail to the visibility.

*Going further.* Run the white LED in the same way. Its fringes last only about a micrometre of mirror move, a single division, so the screw shows only that its coherence length is short. A green filter in front of the white LED makes the fringes last about fourteen times longer. This tests the prediction at the start of the chapter.
