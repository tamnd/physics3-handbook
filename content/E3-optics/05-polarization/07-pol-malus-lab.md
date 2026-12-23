---
title: "Lab: Malus's law with a phone"
---

The lab of E1 (@lab:emw-malus-phone) tested Malus's law with two phones and a pair of sunglasses. This lab uses the screen of a laptop as the first polarizer and a sheet of the kit as the second. It goes one step further and measures the small leak of the crossed pair. The leak is about as large as the light of a dark room, so the fit must find the dark level $E_\mathrm{d}$ with the other unknowns. In a second part, stressed plastic between the screen and the sheet shows the colours of @sec:pol-wave-plates. A third part takes the phone outdoors to the blue sky of @sec:pol-nature. The tables and the graphs of this section show simulated readings, not a measurement. @fig:pol-lab-setup shows the set-up.

::: figure fig:pol-lab-setup {fig=e3-05-lab-setup width=1}
The set-up seen from the side, not to scale. The laptop shows a white window, and its light leaves linear. About \qty{5}{cm} in front of the screen, the phone faces it with the sheet taped over its light sensor. The back of the phone lies flat on a card with a protractor, which stands on a stack of books. The phone turns about its sensor, and its long edge points to the angle $\theta$.
:::

## The model

Most laptops have a liquid-crystal display, so their light leaves linear (@sec:pol-polarizers). An OLED screen also has a polarizer on top, and its light is linear too. Let the sheet over the light sensor of a phone have its axis at the angle $\theta - \theta_0$ to the field of the screen. By @eq:pol-malus-real the sensor reads the illuminance
$$ E_\mathrm{v}(\theta) = E_\mathrm{s}\cos^2(\theta - \theta_0) + E_\mathrm{d} . $$ {#eq:pol-lab-model}
Here $E_\mathrm{s}$ is the illuminance that the sheet passes along its axis. The dark level $E_\mathrm{d}$ holds the light that leaks across the axis and the light of the room, $E_\mathrm{r}$. The angle $\theta$ is read on a protractor, and $\theta_0$ is the unknown angle at which the sheet passes most.

With $\cos^2 x = \tfrac12(1 + \cos 2x)$, the model becomes $a + b\cos 2\theta + c\sin 2\theta$. Here $a = E_\mathrm{d} + E_\mathrm{s}/2$, and $b$, $c$ are the two parts of $E_\mathrm{s}/2$ along $\cos 2\theta_0$ and $\sin 2\theta_0$. The model is linear in $a$, $b$ and $c$, so a straight least-squares fit finds them, as in a spreadsheet. Then $E_\mathrm{s} = 2\sqrt{b^2 + c^2}$, $\tan 2\theta_0 = c/b$ and $E_\mathrm{d} = a - E_\mathrm{s}/2$.

::: lab lab:pol-malus-phone (Malus's law with a laptop and a phone) {kind=home kit=optics}
*Goal.* Measure the illuminance through a polarizer sheet against its angle to the light of a laptop screen. Fit @eq:pol-lab-model, and find the extinction ratio of the pair. Look at stressed plastic between the screen and the sheet, and measure the polarization of the sky.

*Kit.* A laptop. A phone with the free app phyphox, which reads the light sensor near the front camera. A polarizer sheet of the kit, about \qty{3}{cm} square, and clear tape. A paper protractor glued to a stiff card of A4 size, and a stack of books. For the second part: a clear plastic ruler, a plastic fork, a clear box of a CD, sticky tape and a glass slide or a clear sheet of glass. For the third part: a clear day.

*Steps.*

1. Show a white window over the whole screen at full brightness. Switch off the automatic brightness and the night light of the laptop. Stand the screen upright.
2. Find the light sensor of the phone as in @lab:emw-malus-phone, and tape the sheet over it. Tape only the edges of the sheet, so that no tape lies over the sensor.
3. Stand the card upright on the stack of books, about \qty{5}{cm} in front of the screen, with the protractor away from the screen. Hold the phone with its back flat on the card and its sensor over the centre of the protractor. The long edge of the phone is the pointer.
4. Make the room dark. In phyphox, start the *Light* measurement, and turn on its remote access so that the laptop shows the readings in a small window at the edge of the screen.
5. Turn the phone in steps of $15^\circ$ from $0^\circ$ to $180^\circ$, with the sensor kept over the centre. At each angle, wait two seconds and write down the reading.
6. Close the lid of the laptop, and read the light of the room three times. This is $E_\mathrm{r}$.
7. Open the lid again. Take the sheet off the phone and hold it in front of your eye. Look at the white screen through it, and turn it until the screen is darkest. Put each plastic object between the screen and the sheet in turn. Turn the object, then turn the sheet by $90^\circ$, and note the colours. Squeeze the fork gently, and watch the coloured bands move. Stick strips of tape on the slide in a stair of 1, 2, 3 and 4 layers, all along the same direction, and look at the stair at $45^\circ$.
8. On a clear day, tape the sheet over the sensor again and go outdoors. Point the sensor at the sky $90^\circ$ from the Sun, with the Sun out of view of the phone and of your eyes. Turn the phone about the line of sight, and note the largest and the smallest reading. Do the same at $30^\circ$ and at $60^\circ$ from the Sun.

::: safety
The lab uses no laser and no mains power apart from the charger of the laptop. Do not press on the screen, and keep liquids away from the laptop. Never look at the Sun, with or without the sheet: a polarizer passes less light, but the Sun stays dangerous for the eye. Snap the fork only if it is meant to be thrown away, and keep your eyes away from it.
:::
:::

## The analysis

*Simulated readings.* The readings of @tbl:pol-lab-readings are simulated readings, not a measurement. They come from @eq:pol-lab-model with $E_\mathrm{s} = \qty{386}{lx}$, $\theta_0 = 4^\circ$, a leak of \qty{0.5}{lx} and a room of \qty{2.6}{lx}. A random error of \qty{1}{\%} plus \qty{0.1}{lx} was added to each reading. Make your own runs and use your own numbers.

| $\theta$ | $0^\circ$ | $15^\circ$ | $30^\circ$ | $45^\circ$ | $60^\circ$ | $75^\circ$ | $90^\circ$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $E_\mathrm{v}$ (lx) | 386.5 | 371.9 | 311.7 | 223.7 | 123.1 | 44.2 | 5.0 |

| $\theta$ | $105^\circ$ | $120^\circ$ | $135^\circ$ | $150^\circ$ | $165^\circ$ | $180^\circ$ |
| --- | --- | --- | --- | --- | --- | --- |
| $E_\mathrm{v}$ (lx) | 17.3 | 78.0 | 168.3 | 267.4 | 349.6 | 382.1 |

: Simulated readings of the phone behind the sheet, against the angle of the phone on the protractor. The room light, with the lid closed, read \qty{2.7}{lx}, \qty{2.7}{lx} and \qty{2.5}{lx}. {#tbl:pol-lab-readings}

The smallest reading, \qty{5.0}{lx} at $90^\circ$, is not the dark level. The minimum lies a few degrees away, between two of the angles. The fit of @eq:pol-lab-model to the 13 readings gives $E_\mathrm{s} = 385 \pm \qty{1}{lx}$, $\theta_0 = 4.0^\circ$ and $E_\mathrm{d} = 3.20 \pm \qty{0.13}{lx}$ (@fig:pol-lab-fit). Each reading was weighted by its error. The readings scatter about the curve by no more than their errors, so the model fits.

::: figure fig:pol-lab-fit {fig=e3-05-lab-fit width=1}
The simulated readings of @tbl:pol-lab-readings, not a measurement, with the fit of @eq:pol-lab-model. (a) The illuminance against the angle from $0^\circ$ to $180^\circ$. The curve is the fit, with $E_\mathrm{s} = \qty{385}{lx}$ and $\theta_0 = 4.0^\circ$. (b) The region from $60^\circ$ to $120^\circ$ on a scale 20 times larger. The dashed line is the fitted dark level $E_\mathrm{d} = \qty{3.20}{lx}$, and the dotted line is the room light $E_\mathrm{r} = \qty{2.63}{lx}$.
:::

The room gave $E_\mathrm{r} = \qty{2.63}{lx}$, so the crossed pair leaks $E_\mathrm{d} - E_\mathrm{r} = 0.57 \pm \qty{0.15}{lx}$. The extinction ratio of the pair is $E_\mathrm{s}/(E_\mathrm{d} - E_\mathrm{r}) \approx 670$, from about 530 to 920 within the errors. This agrees with the 760 of an HN38 sheet with $T_2 = 0.001$ (@sec:pol-polarizers). The error of the ratio is large, because the leak is a small difference of two small readings. The light of the screen is not perfectly linear either, so the ratio is a lower limit for the sheet.

In the second part, the plastic shows the colours of @fig:pol-colours. The colours of the tape stair depend on the tape. Each layer adds the same $\lvert\Delta n\rvert d$, so the stair steps along the strip of @fig:pol-colours. Each colour turns into its complement when the sheet turns by $90^\circ$. The colours do not change when the object turns, but they go dark where its axes lie along those of the polarizers, as @eq:pol-crossed-plate predicts.

In the third part, @eq:pol-degree turns the largest and the smallest reading at each angle into $P$. Compare your values with @fig:pol-sky. The sensor sees a wide patch of sky, which mixes light from many scattering angles, so expect values below the curve.

*Uncertainty.* An angle read to $2^\circ$ moves a reading near $45^\circ$ by about \qty{13}{lx}, three to four per cent of $E_\mathrm{s}$. The sensor of a phone rounds its readings and is not exactly linear at low light, so the dark level is the weakest part. Readings near $90^\circ$, taken at steps of $5^\circ$, find $\theta_0$ and $E_\mathrm{d}$ better than more readings near $0^\circ$.
