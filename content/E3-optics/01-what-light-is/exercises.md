---
title: Exercises
---

## Rays and shadows

::: exercise exr:lit-predict-check {level=1 kind=computation}
Go back to the square hole of @fig:lit-predict and to your prediction. (a) Find the width of the image of the Sun on the floor, \qty{2.0}{m} below the card, and the width of the patch of light. (b) At what height of the card would the image of the Sun be as wide as the hole, so that the patch shows the square and the round shape equally? (c) Was your prediction right? If not, which idea led you to the wrong answer?
:::

::: exercise exr:lit-penumbra {level=1 kind=computation}
At noon, with the Sun almost overhead, the edge of a flat roof \qty{4.0}{m} above a floor throws a shadow with a band of penumbra \qty{37}{mm} wide (@fig:lit-exr-shadow). (a) Find the angle of the Sun's disc. (b) Find the ratio of the Sun's distance to its diameter. (c) The distance of the Sun is \qty{1.496e11}{m}. Find its diameter.

::: figure fig:lit-exr-shadow {fig=e3-01-exr-shadow width=0.7}
The edge of a flat roof \qty{4.0}{m} above a floor, with the Sun high. The rays from the two sides of the Sun's disc that graze the edge bound a band of penumbra \qty{37}{mm} wide. The angle is drawn much larger than it is.
:::
:::

::: exercise exr:lit-camera-obscura {level=2 kind=context-rich}
You want to watch a partial eclipse of the Sun safely, with a pinhole camera made from a long cardboard box. You would like an image of the Sun at least \qty{10}{mm} across, so that you can see the bite that the Moon takes out of it. (a) How long must the box be? (b) Choose the size of the hole, using @eq:lit-pinhole-blur for green light, and find the blur. Is the bite still clear? (c) The image is faint. Estimate how much of the light of the Sun that falls on the hole reaches each square millimetre of the image, compared with the sunlight on a white card outside the box. What can you do to see it better?
:::

## The speed of light

::: exercise exr:lit-galileo {level=1 kind=estimation}
Galileo's two lanterns were less than a mile apart. (a) How far apart would they have to be for the light time there and back to equal a reaction time of \qty{0.2}{s}? Compare the distance with the size of the Earth. (b) A modern version uses a photodiode and an electronic timer that resolves \qty{1}{ns}. How far apart must the lantern and a mirror be to measure $c$ to 1 percent?
:::

::: exercise exr:lit-io-period {level=2 kind=computation}
About three months before Jupiter is opposite the Sun, the distance between the Earth and Jupiter shrinks at \qty{27.3}{km/s}. (a) Is each eclipse of Io earlier or later than the table predicts, and by how much? (b) Over 40 orbits of Io the mean rate at which the distance shrinks is \qty{20}{km/s}. Find the total shift of the eclipses. (c) An observer measures this total shift as \qty{400}{s}, with an uncertainty of \qty{30}{s}. What speed of light, with its uncertainty, does she find?
:::

::: exercise exr:lit-fizeau-design {level=2 kind=computation}
You want to repeat Fizeau's experiment in a corridor \qty{50}{m} long, with a mirror at the far end, so that $L = \qty{50}{m}$. (a) With a wheel of 1000 teeth, at what rate must the wheel turn for the first dark? (b) A rim of \qty{0.10}{m} radius would move at what speed at this rate? Is that possible? (c) Keep the wheel at a rate of 100 turns per second. How many teeth must it have, and how wide would each tooth be on a rim of \qty{0.10}{m}? Explain why a turning mirror suits a short path better.
:::

::: exercise exr:lit-ranging {level=1 kind=computation}
(a) A laser pulse to the Moon comes back after \qty{2.5643}{s}. Find the distance to the reflector. (b) The timing has an uncertainty of \qty{10}{ps}. What is the uncertainty of the distance? (c) A car's sensor uses the same method and must find a wall \qty{30}{m} away to \qty{5}{cm}. Find the round-trip time and the timing that it needs.
:::

::: exercise exr:lit-michelson-data {level=2 kind=data}
In June 1879 Michelson made one hundred measurements of the speed of light with a turning mirror. The first twenty, in the order in which he made them, are these values of the speed in air, in km/s [@michelson1880] (@fig:lit-exr-michelson):

299 850, 299 740, 299 900, 300 070, 299 930, 299 850, 299 950, 299 980, 299 980, 299 880, 300 000, 299 980, 299 930, 299 650, 299 760, 299 810, 300 000, 300 000, 299 960, 299 960.

(a) Find their mean, their sample standard deviation and the standard deviation of the mean. (b) Michelson added \qty{12}{km/s} for the temperature and \qty{80}{km/s} to go from air to vacuum. Add both to your mean, and compare the result with the defined $c$. By how many standard deviations of the mean do they differ? (c) What does this tell you about the errors of the experiment? Michelson's mean of all one hundred readings, corrected in the same way, was \qty{299944}{km/s}.

::: figure fig:lit-exr-michelson {fig=e3-01-exr-michelson width=0.8}
The first twenty of Michelson's readings of the speed of light in air, in km/s, in the order in which he made them in June 1879 [@michelson1880], before his corrections. The dashed line is their mean.
:::
:::

## Waves

::: exercise exr:lit-edge-wavelength {level=2 kind=computation}
A beam of unknown wavelength passes the straight edge of a razor blade. On a screen \qty{2.00}{m} behind the blade, the first bright fringe is \qty{0.98}{mm} from the edge of the geometric shadow. The first fringe is at $x_1 = 1.217\sqrt{\lambda L/2}$. (a) Find the wavelength. (b) The position of the fringe is uncertain by \qty{0.05}{mm}. What is the uncertainty of the wavelength? (c) What colour is the light?
:::

::: exercise exr:lit-best-pinhole {level=3 kind=derivation}
(a) Start from @eq:lit-pinhole-blur and show that the blur is least for the hole $a^* = \sqrt{2.44\,\lambda d'}$, and that the least blur is $2a^*$. (b) For a box \qty{0.30}{m} deep and green light of \qty{550}{nm}, find $a^*$ and the least blur, and compare the blur with the image of the Sun. (c) Show that the angle that the least blur subtends at the hole, $2a^*/d'$, falls as $1/\sqrt{d'}$. Why does a longer camera give a sharper picture of a distant scene?
:::
