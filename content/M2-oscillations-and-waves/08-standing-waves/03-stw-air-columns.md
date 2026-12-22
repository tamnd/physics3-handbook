---
title: Air columns
---

Blow across the top of a [test tube]{.idx key="test tube"}, or into a [flute]{.idx key="flute"}, and the air inside the tube sings. The air in a tube has modes, as a string does, and the length of the tube sets their frequencies. This section treats the tube in the same way as the string. Volume M6 (Acoustics) derives the wave equation of sound and treats real instruments in full; here we use the measured speed of sound and the conditions at the ends.

## Sound in a tube {#sec:stw-sound}

Sound in air is a longitudinal wave. The layers of air move to and fro along the direction in which the wave moves, like the coils of the slinky of Chapter 6. Write $\xi(x, t)$ for the displacement of the layer of air whose place of rest is $x$. In a narrow tube $\xi$ obeys the same wave equation as a string, with the speed of sound in place of $\sqrt{F_\mathrm{T}/\mu}$. Where two neighbouring layers move toward each other the air is squeezed and its pressure rises. Where they move apart the pressure falls. So the change of the pressure is largest where $\xi$ changes fastest along the tube, and it is zero where $\xi$ is largest. In a standing wave, a node of the displacement is an antinode of the pressure, and an antinode of the displacement is a node of the pressure.

The [speed of sound in air]{.idx key="speed of sound!in air"} is a measured number, and it depends on the temperature. In dry air at sea-level pressure it is \qty{331.5}{m/s} at \qty{0}{°C} and \qty{343.4}{m/s} at \qty{20}{°C}, and it rises by about \qty{0.6}{m/s} for each kelvin [@cramer1993]. Damp air is a little faster. At \qty{20}{°C} and 50 percent [humidity]{.idx key="speed of sound!and humidity"} it adds about \qty{0.6}{m/s}, less than one percent. The data set `speed-of-sound-air` lists the speed from \qty{0}{°C} to \qty{30}{°C}, for dry, half-saturated and saturated air. In this chapter we take $v = \qty{343}{m/s}$, the speed in dry air at \qty{20}{°C}, unless a problem gives another temperature.

## Open ends and closed ends {#sec:stw-tube-ends}

At a [closed end]{.idx key="tube!closed end"} the air cannot move, so a closed end is a node of the displacement, like the fixed end of a string. At an [open end]{.idx key="tube!open end"} the air inside the tube meets the open room, which holds the pressure at the pressure of the room. So an open end is a node of the pressure, which is an antinode of the displacement. @fig:stw-tube-modes shows the first modes of the two kinds of tube.

::: figure fig:stw-tube-modes {fig=m2-08-tube-modes width=1 interactive=stw-tube-modes}
The first three modes of (a) a tube open at both ends and (b) a tube closed at the left end and open at the right end. In each mode the ink curve is the largest displacement of the air along the tube and the accent curve is the largest change of the pressure. The dots show layers of air at the moment of largest displacement. Find the nodes of the displacement in each tube, and compare the number of quarter wavelengths that fit.
:::

A tube open at both ends has an antinode of the displacement at each end. Between two antinodes there are a whole number of half wavelengths, as between the two nodes of a string. So the open tube has the same frequencies as a string,
$$ \lambda_n = \frac{2L}{n}, \qquad f_n = \frac{nv}{2L}, \qquad n = 1, 2, 3, \dots $$ {#eq:stw-open-tube}
with all the harmonics. A tube closed at one end has a node at the closed end and an antinode at the open end. From a node to the next antinode is a quarter wavelength, so the length must hold an odd number of quarter wavelengths, $L = \lambda/4, 3\lambda/4, 5\lambda/4, \dots$:
$$ \lambda_n = \frac{4L}{n}, \qquad f_n = \frac{nv}{4L}, \qquad n = 1, 3, 5, \dots $$ {#eq:stw-closed-tube}
The closed tube has only the [odd harmonics]{.idx key="harmonic!odd"}, and its fundamental is half that of an open tube of the same length, an octave lower.

::: example ex:stw-closed-tube (A test tube)
A test tube has the length $L = \qty{0.30}{m}$ and the radius $r = \qty{1.0}{cm}$, and the room is at \qty{20}{°C}, so $v = \qty{343}{m/s}$. Estimate first: the fundamental wavelength is four times the length, about \qty{1.2}{m}, and $340/1.2$ is close to \qty{300}{Hz}. In detail, @eq:stw-closed-tube gives
$$ f_1 = \frac{v}{4L} = \qty{286}{Hz} . $$
The next modes are at three and five times $f_1$, near \qty{860}{Hz} and \qty{1430}{Hz}. The [end correction]{.idx} below lowers all three by about two percent.
:::

## The end correction {#sec:stw-end-correction}

A real tube sounds a little lower than these formulas say, as if it were longer than it is. The reason is at the open end. The air near the opening, outside the tube, still moves with the air inside, so the antinode lies a little beyond the end. For a narrow tube of radius $r$ with a thin wall, [Levine]{.idx key="Levine, Harold"} and [Schwinger]{.idx key="Schwinger, Julian"} computed in 1948 that the antinode lies $0.61r$ outside the end [@levine1948]. So the tube acts as if it were longer by about $0.6r$ at each open end, and the formulas above hold with the length
$$ L_\mathrm{eff} = L + 0.6r $$ {#eq:stw-end-correction}
for a tube with one open end, and $L + 1.2r$ for a tube with two. For the test tube of @ex:stw-closed-tube, $L_\mathrm{eff} = \qty{0.306}{m}$ and the fundamental is $v/(4L_\mathrm{eff}) = \qty{280}{Hz}$. @lab:stw-string-tube measures the lengths at which a tube is loud, for several tones. The correction is the same at all of them, so it drops out of the difference of two lengths, and a fit to all the lengths finds it. @fig:stw-end-correction shows where the antinode lies.

::: figure fig:stw-end-correction {fig=m2-08-end-correction width=0.9}
A tube of radius $r$ closed at the bottom, drawn to scale, with the largest displacement of the air in its fundamental mode. The antinode lies a distance $0.6r$ above the open end. Compare the length of the tube with the quarter wavelength.
:::

## Flutes, clarinets and bottles {#sec:stw-instruments}

A flute is a tube open at both ends: the player blows across a hole near one end, which is open to the room. A clarinet is a tube of about the same length, but the reed at its mouthpiece opens and closes the end and acts as a closed end. @eq:stw-open-tube and @eq:stw-closed-tube predict two differences, and both are heard. First, the lowest note of the clarinet is about an octave below the lowest note of a flute of the same length. Second, the low notes of the clarinet are weak in the even harmonics, which gives them their hollow sound, while a flute has them all. A player who blows harder makes the instrument jump to its next mode: the flute jumps an octave, to $2f_1$, and the clarinet jumps to $3f_1$, an octave and a fifth. @fig:stw-flute-clarinet compares the two sets of modes.

::: figure fig:stw-flute-clarinet {fig=m2-08-flute-clarinet width=1}
(a) A flute as a tube open at both ends and a clarinet as a tube of the same length closed at the reed. (b) The frequencies of their modes for a tube \qty{0.60}{m} long at \qty{20}{°C}. Count the modes of each below \qty{1500}{Hz}, and find the frequency at which each jumps when the player blows harder.
:::

A bottle with a narrow neck is not a tube. When you blow across it, the air in the neck moves as one mass on the spring of the air in the body, and Chapter 1 found its frequency (@sec:sho-examples). Only a bottle with no neck, such as a test tube or a tall glass, follows @eq:stw-closed-tube. Real instruments add holes, a bell and a cone, which move the modes; Volume M6 treats them.

::: check chk:stw-air-columns
1. Find the fundamental of a tube \qty{0.50}{m} long at \qty{20}{°C}, open at both ends and then closed at one end. Leave out the end correction.
2. Give the ratios of the frequencies of the first three modes of a tube closed at one end.
3. A flute is tuned in a room at \qty{20}{°C} and then played outside at \qty{0}{°C}. By what fraction does its pitch change, if the air in it is at the temperature outside?
:::
