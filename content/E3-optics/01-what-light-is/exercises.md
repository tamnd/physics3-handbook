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

::: exercise exr:lit-camera-obscura {level=2 kind=context}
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

## The electromagnetic wave

::: exercise exr:lit-green-pointer {level=1 kind=computation}
A green pointer of \qty{532}{nm} sends \qty{1.0}{mW} in a beam \qty{1.5}{mm} across. (a) Find the irradiance in the beam and the amplitudes $E_0$ and $B_0$, with the power spread evenly over the beam. (b) Find the energy of one photon and the number of photons that leave in each second. (c) Compare your answers with the red pointer of @ex:lit-pointer-field and @ex:lit-photon-rate.
:::

::: exercise exr:lit-square-window {level=3 kind=derivation}
A detector averages $E^2 = E_0^2\cos^2(\omega t)$ over the time from $t = 0$ to $t = T$, which is not a whole number of periods. (a) Show that the mean is
$$ \overline{E^2} = \frac{E_0^2}{2}\left(1 + \frac{\sin 2\omega T}{2\omega T}\right) . $$
(b) Show that the mean differs from $\tfrac{1}{2}E_0^2$ by at most the fraction $1/(2\omega T)$ (@fig:lit-exr-window). (c) Find this fraction for red light of \qty{461}{THz} and a photodiode with $T = \qty{1}{ns}$. (d) Over how many periods must the detector average to read $\tfrac{1}{2}E_0^2$ within 1 percent at the worst?

::: figure fig:lit-exr-window {fig=e3-01-exr-window width=0.8}
The mean of $\cos^2(\omega t)$ over the time from 0 to $T$, against $T$ in periods. The mean swings round $\tfrac{1}{2}$ and settles inside the bounds $\tfrac{1}{2}(1 \pm 1/(2\omega T))$, drawn dashed.
:::
:::

::: exercise exr:lit-taylor {level=2 kind=estimation}
Taylor's weakest light needed an exposure of 2000 hours (@fig:lit-exr-taylor). Suppose that with the full light of his lamp a good picture of the fringes takes \qty{3}{s}, and that the full light puts \qty{1.0e-6}{W} of light of \qty{550}{nm} on the needle and the plate. (a) By what factor did the screens of smoked glass make the light weaker? (b) Find the power of the weak light and the number of photons in each second. (c) Find the mean distance between the photons along the beam. The apparatus was about \qty{1}{m} long. How many photons were in it at a time, on average?

::: figure fig:lit-exr-taylor {fig=e3-01-exr-taylor width=1}
Taylor's experiment, drawn after his description. A lamp sends light through a slit and screens of smoked glass into a long box. The light passes a needle and makes the fringes of its shadow on a photographic plate. The box is about \qty{1}{m} long, and it is dark inside except for this light.
:::
:::

## Light in matter

::: exercise exr:lit-diver {level=1 kind=computation}
A diver under water looks at the yellow light of a sodium lamp, \qty{589}{nm} in vacuum. The index of water is 1.333. (a) Find the frequency of the light in the water. (b) Find its speed and its wavelength in the water. (c) The wavelength in the water is that of violet light in air. What colour does the diver see, and why?
:::

::: exercise exr:lit-fibre-index {level=1 kind=computation}
A short pulse of light takes \qty{49.0}{ns} to go through a coil of optical fibre \qty{10.0}{m} long. (a) Find the index of the fibre for the pulse. (b) How long does the pulse need for \qty{100}{km} of the same fibre? (c) How much longer is this than the time in vacuum?
:::

::: exercise exr:lit-routes {level=2 kind=context}
Traders send orders between Chicago and New York, and a millisecond matters to them (@fig:lit-exr-routes). A fibre route is \qty{1331}{km} long, in glass with the index 1.468 for the signal. A chain of microwave towers sends the signal through the air, with $n = 1.0003$, on a path of \qty{1186}{km}. (a) Find the time from one city to the other on each route. (b) By how much is the round trip shorter on the microwave route? (c) The distance on the surface of the Earth is about \qty{1145}{km}. What is the least time that any signal can take?

::: figure fig:lit-exr-routes {fig=e3-01-exr-routes width=0.9}
Two routes from Chicago to New York, drawn schematically. The fibre follows roads and railways for \qty{1331}{km}. The microwave link jumps from tower to tower, almost on a straight line, for \qty{1186}{km}. The towers are some tens of kilometres apart.
:::
:::

::: exercise exr:lit-plate-waves {level=2 kind=computation}
A thin glass plate with $n = 1.52$ is put into one of two beams of red light of \qty{633}{nm}. It makes the optical path of the beam longer by 100 wavelengths. (a) Find the thickness of the plate. (b) By how much does the plate delay the light? (c) The index is known only to $\pm 0.01$. Find the error of the thickness from (a).
:::

::: exercise exr:lit-maxwell-air {level=2 kind=derivation}
(a) For a gas, $\kappa = 1 + x$ with $x \ll 1$. Show that @eq:lit-maxwell-index gives $n - 1 \approx x/2$. (b) Air at \qty{0}{°C} and 1 atm has $\kappa = 1.00059$. Predict $n - 1$ and compare it with the measured $2.93 \times 10^{-4}$. (c) The index of water for yellow light is 1.333. Find the dielectric constant of water at the frequency of this light, and compare it with $\kappa = 78.5$ at low frequency.
:::

## How much light

::: exercise exr:lit-lux-to-watts {level=1 kind=computation}
(a) At noon on a clear day a phone reads \qty{100000}{lx} in direct sunlight. Sunlight at the ground has a luminous efficacy of about \qty{100}{lm/W}. Find the irradiance, and compare it with \qty{1361}{W/m^2} above the air. (b) The red pointer of @ex:lit-pointer-lux makes a spot \qty{3.0}{mm} across on a card. Find the illuminance in the spot. (c) Do the same for the green pointer of the same example, and compare both with sunlight.
:::

::: exercise exr:lit-desk-lamp {level=2 kind=computation}
A small lamp with the luminous intensity \qty{100}{cd} in all downward directions hangs at the height $h = \qty{0.50}{m}$ above a desk (@fig:lit-exr-desk-lamp). (a) Use @eq:lit-inverse-square to show that the illuminance at the distance $x$ from the point under the lamp is $E_\mathrm{v} = I_\mathrm{v}h/(h^2 + x^2)^{3/2}$. (b) Find the illuminance at $x = 0$ and at $x = \qty{0.50}{m}$. (c) At what distance $x$ is the illuminance half of its value under the lamp? (d) A book lies at $x = \qty{0.50}{m}$. At what height of the lamp is the illuminance on the book largest, and what is it?

::: figure fig:lit-exr-desk-lamp {fig=e3-01-exr-desk-lamp width=0.9}
A small lamp at the height $h$ above a desk. The light reaches a point at the distance $x$ along the desk from the distance $r = \sqrt{h^2 + x^2}$, at the angle $\theta$ from the vertical, where $\cos\theta = h/r$. The curve shows the illuminance along the desk for $h = \qty{0.50}{m}$.
:::
:::

::: exercise exr:lit-lab-check {level=2 kind=data}
Use the simulated readings of @sec:lit-torch-lab, with $E_\mathrm{b} = \qty{0.8}{lx}$. (a) Find $(E_\mathrm{v} - E_\mathrm{b})\,r^2$ at $r = \qty{0.20}{m}$ and at $r = \qty{1.50}{m}$. The inverse square law says that the two are equal. Are they? (b) Do the same with $(r + r_0)^2$ in place of $r^2$, with $r_0 = \qty{8.3}{mm}$. (c) The sensor phone of a reader leans back by \qty{10}{°} at all distances. By what factor does this change the fitted $I_\mathrm{v}$? Which way?
:::
