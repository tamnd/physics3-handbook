---
title: Sound
---

Hum a low note with your fingers on your throat, and you feel a buzz. Put the same fingers on the cone of a loudspeaker playing music, and you feel the same kind of buzz. Clap your hands in front of a tall wall across a field, and the clap comes back a moment later as an echo. Something leaves your hands, crosses the field, bounces off the wall and returns. What is it that travels, if the air of the field stays where it is?

## A wave of pressure

A loudspeaker cone moves forwards and back. When it moves forwards it squeezes the layer of air in front of it, and the pressure there rises a little. That layer pushes on the next one, which pushes on the next. When the cone moves back, it leaves a layer of air at a little less than the pressure of the room. So a pattern of high and low pressure runs out from the cone. Each layer of air only moves to and fro about its own place. This pattern is a sound wave, and @fig:mus-wave shows it at one moment.

::: figure fig:mus-wave {fig=b1-09-wave width=1}
A sound wave at one moment. Top: layers of air, crowded where the pressure is high and spread out where it is low. Middle: the change of pressure from the pressure of the room along the wave. Bottom: the displacement of each layer from its place of rest. The displacement is zero where the pressure is highest and lowest, and largest in between. One wavelength $\lambda$ is marked. The changes are drawn far larger than in real sound.
:::

The air moves along the line in which the wave travels, so sound is a longitudinal wave. The changes are tiny. In a normal talk the pressure swings by about $\qty{0.02}{Pa}$ above and below the pressure of the room. That is two ten-millionths of $\const{atm}$. At $\qty{1}{kHz}$ the layers of air move by less than a hundred-thousandth of a millimetre. The ear still hears it. M2 treats the wave of sound in a tube in more detail (@sec:stw-sound).

## The speed of sound

Watch a firework burst far away, and the bang arrives after the flash. Light covers the distance almost at once, so the delay is the time that sound takes. The speed of sound in air at $\qty{20}{°C}$ is about $\qty{343}{m/s}$ [@cramer1993]. It covers a kilometre in about three seconds. That gives the rule for a thunderstorm. Count the seconds from the flash to the thunder, and divide by three to get the distance in kilometres.

The speed depends on the temperature of the air. Warmer air has faster molecules, and they pass a push on more quickly. @fig:mus-sound-speed plots the speed from the data set `speed-of-sound-air` of M2, which is computed from the formula of Cramer for real air [@cramer1993]. Between $\qty{0}{°C}$ and $\qty{30}{°C}$ the speed in dry air rises from $\qty{331.45}{m/s}$ to $\qty{349.15}{m/s}$, by $\qty{0.59}{m/s}$ for each degree. Damp air is a little faster, by up to $\qty{2.3}{m/s}$ at $\qty{30}{°C}$.

::: figure fig:mus-sound-speed {fig=b1-09-sound-speed width=0.85}
The speed of sound in air against the temperature, from the data set `speed-of-sound-air`. Dots are dry air, and open circles are air at a relative humidity of 100 percent. The line is the model of @eq:mus-sound-speed, which is fitted at $\qty{0}{°C}$ and passes through the dry points.
:::

A simple model follows the dry points. For an ideal gas the speed of sound grows as the square root of the absolute temperature $T$:
$$ v = \qty{331.45}{m/s}\,\sqrt{\frac{T}{\qty{273.15}{K}}} . $$ {#eq:mus-sound-speed}
The model holds for dry air near the pressure of the sea, and it ignores the small changes of the gas with the temperature. At $\qty{30}{°C}$ it gives $\qty{349.18}{m/s}$, which differs from the data by $\qty{0.03}{m/s}$.

::: example ex:mus-wavelength (The wavelength of A4)
The note A4, to which an orchestra tunes, has the frequency $\qty{440}{Hz}$. Find its wavelength in dry air at $\qty{20}{°C}$, and on a hot day at $\qty{35}{°C}$.

*Estimate.* A wave with the speed $v$ and the frequency $f$ moves one wavelength in each period $1/f$, so $\lambda = v/f$. That is about $340/440$, a little less than a metre.

*Solution.* The data give $\qty{343.36}{m/s}$ at $\qty{20}{°C}$, so
$$ \lambda = \frac{v}{f} = \frac{\qty{343.36}{m/s}}{\qty{440}{Hz}} = \qty{0.780}{m} . $$
The data stop at $\qty{30}{°C}$, so for $\qty{35}{°C}$ we use the model. @eq:mus-sound-speed gives $v = \qty{331.45}{m/s} \times \sqrt{308.15/273.15} = \qty{352.0}{m/s}$, and
$$ \lambda = \frac{\qty{352.0}{m/s}}{\qty{440}{Hz}} = \qty{0.800}{m} . $$

*Check.* The wave is 2.5 percent longer on the hot day. That is half of the 5 percent rise of the absolute temperature, as the square root says. The frequency stays $\qty{440}{Hz}$, because the source sets it.
:::

The source sets the frequency, and the air sets the speed. That is why a hot room changes the tuning of a flute, as @sec:mus-pipes shows, but not the tuning of a guitar.

## Frequency and pitch

A sound that repeats has a period $T_\mathrm{p}$, the time of one cycle. Its frequency $f = 1/T_\mathrm{p}$ is the number of cycles in each second, in hertz. Along the air, one cycle takes up the wavelength $\lambda$, and
$$ v = f\lambda . $$ {#eq:mus-wave-speed}
The ear hears the frequency as the [pitch]{.idx} of the sound. A higher frequency is a higher note. The pitch is how we sense a frequency, so it does not change when the sound gets louder or crosses a warmer room.

A young ear hears from about $\qty{20}{Hz}$ to about $\qty{20}{kHz}$. The top of the range falls with age, and many adults hear little above $\qty{15}{kHz}$. At $\qty{20}{°C}$ the lowest sound we hear has a wavelength of $\qty{17}{m}$, longer than a bus. The highest one has $\qty{1.7}{cm}$, the width of a fingertip. @fig:mus-ranges puts the notes of some instruments on this range.

::: figure fig:mus-ranges {fig=b1-09-ranges width=1}
The range of hearing and the ranges of the fundamentals of some instruments, on a log axis of frequency from $\qty{10}{Hz}$ to $\qty{20}{kHz}$. The bars show the fundamental of each note. A piano runs from $\qty{27.5}{Hz}$ to $\qty{4186}{Hz}$. A guitar starts at $\qty{82.4}{Hz}$, a violin at $\qty{196}{Hz}$ and a flute at $\qty{262}{Hz}$, and one bar shows a singing voice. The higher harmonics of each note reach further up.
:::

The axis of @fig:mus-ranges is logarithmic, and that matches the ear. Two notes an octave apart differ by a factor of 2 in frequency, wherever they lie. So $\qty{110}{Hz}$ and $\qty{220}{Hz}$ sound as far apart as $\qty{1760}{Hz}$ and $\qty{3520}{Hz}$. The range of hearing spans about ten octaves. Later in this chapter the musical scale is built on this factor.

## Loudness

A loud note and a soft note can have the same pitch. What changes is the size of the swing of the pressure, its amplitude. The ear handles an enormous range. The faintest sound a young ear hears at $\qty{1}{kHz}$ has a pressure amplitude of about $\qty{20}{µPa}$. A sound that hurts has about $\qty{20}{Pa}$, a million times more.

So loudness is given on a log scale, in decibels. The sound level of a sound with the pressure amplitude $p$ is
$$ L_p = 20\log_{10}\frac{p}{p_0}\ \mathrm{dB}, \qquad p_0 = \qty{20}{µPa} . $$ {#eq:mus-decibel}
Here $p$ and $p_0$ are both amplitudes. A sound meter takes the root mean square of the pressure in place of the amplitude, so for a pure tone it reads 3 dB lower. The faintest sound is 0 dB, a talk at $\qty{0.02}{Pa}$ is 60 dB, and the sound that hurts is 120 dB. A sound with twice the pressure amplitude is 6 dB louder. The decibel and the way the ear weighs each frequency belong to acoustics, and M6 treats them in full. For this chapter, loudness and pitch are separate: one is the amplitude, the other the frequency.

::: check chk:mus-sound
1. You see lightning and hear the thunder $\qty{6.0}{s}$ later, in air at $\qty{20}{°C}$. How far away was the flash?
2. Find the wavelength of the lowest note of a guitar, $\qty{82.4}{Hz}$, in air at $\qty{0}{°C}$.
3. A street is at 80 dB and a quiet room at 40 dB. By what factor do their pressure amplitudes differ?
:::
