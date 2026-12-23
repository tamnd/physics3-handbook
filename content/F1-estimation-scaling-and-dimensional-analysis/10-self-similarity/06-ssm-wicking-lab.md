---
title: "Lab: water climbing a paper towel"
---

@sec:ssm-rising-liquids gave the law $h \propto \sqrt{t}$ for water in the gaps of paper, and @sec:ssm-limits gave its end. You can test both with a paper towel, a glass of coloured water and the camera of a phone. The lab also tests the window of @eq:ssm-window: the exponent comes out right only for the points inside it.

::: lab lab:ssm-wicking (Water climbing a paper towel) {kind=home kit=kitchen}
*Goal.* Film the wet front as it climbs a strip of paper towel. Find the exponent of the rise from a fit on log axes, compare it with 1/2, and find the height where the rise stops.

*Kit.* A roll of paper towels. Scissors. A tall glass or a jar. Water and a few drops of food colouring. A ruler of 30 cm, sticky tape, a pencil and an old plate. A phone that films video.

*Steps.*

1. Cut a strip of paper towel about 2 cm wide and 25 cm long. Cut it along the roll, so that every strip of a repeat has the same direction of the fibres.
2. Fill the glass with coloured water to about 3 cm from the top, and put it on the plate.
3. Tape the top of the strip to the pencil. Tape the ruler upright to the glass, with its 0 at the surface of the water, as in @fig:ssm-lab-setup.
4. Start the video. Put the pencil across the glass so that the lower end of the strip goes about 1 cm into the water, and leave it there. The start of the rise is the frame where the strip touches the water.
5. Film for at least 30 minutes, with the phone fixed. Later you can stop the phone and take one photograph every few minutes.
6. From the video, read the height of the front against the ruler at about 12 times, closer together at the start. Take the time from the counter of the video. Use the middle of the front, where it is not even.
7. Plot $\log_{10} h$ against $\log_{10} t$. Fit a line by least squares to the points below a third of the last height, and then to all the points.
8. Repeat with two more strips.

::: safety
Food colouring stains clothes and tables. Work on the old plate, and wipe up drops at once.
:::
:::

::: figure fig:ssm-lab-setup {fig=f1-10-lab-setup width=0.8}
The set-up of @lab:ssm-wicking. A strip of paper towel hangs from a pencil across a glass of coloured water, with its lower end in the water. A ruler with its 0 at the surface reads the height $h$ of the wet front. Not to scale.
:::

## The analysis

*Simulated readings.* The readings of this section are simulated, not measured, so use your own. They come from @eq:ssm-rise-full with $h_\text{J} = \qty{12}{cm}$ and $\tau_\text{J} = \qty{1150}{s}$, the values of @fig:ssm-wick-stop. Each height has a random error of about 1 mm, and is read to the nearest millimetre.

| $t$ (s) | $h$ (cm) | $t$ (s) | $h$ (cm) |
| --- | --- | --- | --- |
| 2 | 0.6 | 120 | 4.7 |
| 4 | 0.9 | 240 | 6.1 |
| 8 | 1.3 | 480 | 7.8 |
| 15 | 1.8 | 900 | 9.5 |
| 30 | 2.6 | 1800 | 11.0 |
| 60 | 3.3 | 3600 | 12.0 |

@fig:ssm-lab-data plots the 12 readings. The last height is 12.0 cm, and a third of it is 4 cm. The seven points up to 120 s lie below 4.7 cm, nearly within this limit. A fit of $\log_{10} h = k + n \log_{10} t$ to these seven gives
$$ n = 0.498 \pm 0.014 , $$
with $10^{k} = 0.45$ for $h$ in centimetres and $t$ in seconds. The value 1/2 lies within one uncertainty. The constant gives $h^{2}/t = \qty{0.20}{cm^2/s}$, or $\qty{2.0e-5}{m^2/s}$.

::: figure fig:ssm-lab-data {fig=f1-10-lab-data width=0.8}
The height of the wet front against the time, on log axes, from the simulated readings of this section. Solid: the fit to the seven early points, with the slope 0.498. Dashed: the fit to all 12 points, with the slope 0.41. Dotted: the last height, 12.0 cm.
:::

The same fit to all 12 points gives $n = 0.41 \pm 0.02$. It is wrong, since the late points lie outside the window of @eq:ssm-window. On the log axes they bend away from the line and pull its slope down. The residuals show this as a curve. The front of the simulation stops near 12 cm, and the height where your own strips stop gives you $h_\text{J}$.

## What your own strips may give

Real paper can give an exponent a little below 1/2, and the difference has causes. Water evaporates from the faces of the strip, and the gaps are not the same at all heights. The start also matters: if you misread the first frame by one second, the time of the early points is wrong by a large fraction. Leave out the points of the first few seconds if they bend away from the line.

Then test the law with your fit. Read the time for the front to reach 1 cm. By @eq:ssm-washburn, the time for 3 cm is 9 times longer. Compare that with your video. Strips of other kinds of paper, such as filter paper or newspaper, give other values of $h^{2}/t$, but the same exponent.

::: check chk:ssm-wicking-lab
1. A fit to the early points gives $h = 0.5\ \unit{cm} \times (t/\unit{s})^{0.5}$. When does the front reach 4 cm, if the strip stays in the window?
2. Why does a fit to all the points give an exponent smaller than 1/2?
3. A strip of filter paper reaches 2 cm in 25 s. Find its $h^{2}/t$ in square metres per second.
:::
