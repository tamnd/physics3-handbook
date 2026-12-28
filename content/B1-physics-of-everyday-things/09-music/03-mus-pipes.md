---
title: Pipes and bottles
---

Blow across the top of an empty bottle, and with a little practice it hums a low, soft note. Blow across a short pen cap and it whistles high. A flute player blows across a hole in the same way, and the long tube of the flute sings. There is no string in a flute, and nothing in it is stretched. What swings to make the note, and what sets its pitch?

## Air in a pipe

A sound wave can run along the inside of a tube, as it runs through the open air. It reflects at the ends, and the waves that run each way add up to a standing wave, as on a string. The air itself is what swings: layers of air move to and fro along the tube, and the pressure rises and falls between them. What happens at an end depends on whether the end is closed or open.

At a closed end the air cannot move. So the motion of the air has a node there, as at the fixed end of a string. The pressure swings most at a closed end, because the air piles up against it and thins out again. At an open end the air inside meets the room, which holds the pressure close to the pressure of the room. So the pressure has a node at an open end, and the air moves most there. @fig:mus-pipes shows the first three modes of a pipe open at both ends and of a pipe closed at one end.

::: figure fig:mus-pipes {fig=b1-09-pipes width=1 interactive=mus-pipes}
The first three modes of (a) a pipe open at both ends and (b) a pipe closed at the left end. In each mode the ink curve is the largest motion of the air along the pipe. The accent curve is the largest change of the pressure. An open end has no change of pressure, and a closed end has no motion. The open pipe fits $1$, $2$ and $3$ half wavelengths; the closed pipe fits $1$, $3$ and $5$ quarter wavelengths.
:::

A pipe open at both ends has the air moving most at each end. Between the two ends lies a whole number of half wavelengths, as between the two fixed ends of a string, so
$$ f_n = \frac{nv}{2L}, \qquad n = 1, 2, 3, \dots $$ {#eq:mus-open-pipe}
where $v$ is the speed of sound in the pipe. A pipe closed at one end has a node of the motion at the closed end and the largest motion at the open end. From one to the other is a quarter wavelength, or three quarters, or five, so
$$ f_n = \frac{nv}{4L}, \qquad n = 1, 3, 5, \dots $$ {#eq:mus-closed-pipe}
These are the laws of M2 (@eq:stw-open-tube and @eq:stw-closed-tube). They hold for a narrow pipe of one width, with a wavelength much longer than the width. The open pipe has all the harmonics. The closed pipe has only the odd ones. Its lowest note is half that of an open pipe of the same length, an octave lower.

## The end correction

The pressure at an open end is not held at the pressure of the room exactly at the rim. The air close outside the pipe moves with the air inside, a little way out, before the wave spreads into the room. So the pipe sounds as if it were a little longer (@fig:mus-end-correction). For a thin pipe whose end is not set in a wall, each open end adds about $0.6$ of the radius $r$ [@levine1948]:
$$ L_\mathrm{eff} = L + 0.6r \quad \text{for each open end} . $$ {#eq:mus-end-correction}
The rule holds when the wavelength is much longer than the radius, as for the low notes of an instrument. M2 treats it in @sec:stw-end-correction. The correction is small, but the ear hears a change of a few tenths of a percent, so instrument makers must allow for it.

::: figure fig:mus-end-correction {fig=b1-09-end-correction width=0.85}
The change of pressure in the lowest mode near the open end of a pipe of radius $r$. The curve does not stop at the rim. It runs on outside and reaches zero about $0.6r$ beyond the end. So the pipe sounds as if it had the length $L_\mathrm{eff}$.
:::

::: example ex:mus-flute (A flute and a closed pipe)
A simple flute is a pipe open at both ends, $\qty{0.60}{m}$ long, with an inner radius of $\qty{9.5}{mm}$. Find its lowest note in air at $\qty{20}{°C}$, where $v = \qty{343}{m/s}$, with the end correction. Then find the lowest note of a pipe of the same length and radius, closed at one end.

*Estimate.* The open pipe holds half a wavelength, so $\lambda$ is about $\qty{1.2}{m}$ and $f$ is about $340/1.2$, near $\qty{280}{Hz}$. The closed pipe holds a quarter wavelength, so it sounds an octave lower, near $\qty{140}{Hz}$.

*Solution.* The open pipe has two open ends, so by @eq:mus-end-correction
$$ L_\mathrm{eff} = \qty{0.60}{m} + 2 \times 0.6 \times \qty{0.0095}{m} = \qty{0.6114}{m} , $$
and @eq:mus-open-pipe with $n = 1$ gives
$$ f_1 = \frac{v}{2L_\mathrm{eff}} = \frac{\qty{343}{m/s}}{2 \times \qty{0.6114}{m}} = \qty{281}{Hz} . $$
The closed pipe has one open end, so $L_\mathrm{eff} = \qty{0.6057}{m}$, and @eq:mus-closed-pipe gives
$$ f_1 = \frac{v}{4L_\mathrm{eff}} = \frac{\qty{343}{m/s}}{4 \times \qty{0.6057}{m}} = \qty{142}{Hz} . $$

*Check.* Without the corrections the two notes would be $\qty{286}{Hz}$ and $\qty{143}{Hz}$. The correction lowers the open pipe by 1.9 percent, about a third of a fret, which a player hears. The closed pipe is a little less than an octave below the open one, $281/142 = 1.98$. It has only one end to correct, so the correction lowers it less.
:::

## The flute and the clarinet

A concert flute is about $\qty{0.67}{m}$ long, and its lowest note is C4, at $\qty{262}{Hz}$. The player blows across the mouth hole, which is open to the room, and the far end is open too. So the flute is an open pipe, and it has all the harmonics. Give it the bore of @ex:mus-flute, of radius $\qty{9.5}{mm}$, with its two end corrections. Then an open pipe of its length gives $\qty{252}{Hz}$, within 4 percent of the real note. The shape of the head and of the mouth hole makes up the rest.

A clarinet is about as long, but its lowest note is near $\qty{147}{Hz}$, far below the flute. The reed at the top closes the pipe for most of each cycle, so the clarinet acts as a pipe closed at one end. Its low notes are strong in the odd harmonics and weak in the even ones, as @eq:mus-closed-pipe says. That is part of why a clarinet sounds hollow and dark next to a flute.

Both instruments change their notes with holes. An open hole lets the pressure inside fall to the pressure of the room, so the pipe acts as if it ended near the hole. Opening the holes one by one from the far end shortens the pipe step by step and raises the note.

Here the speed of sound matters. The frequency of a pipe goes as $v$, so it rises with the temperature of the air inside. Take a flute from a hall at $\qty{20}{°C}$ into a tent at $\qty{30}{°C}$. It goes sharp by 1.7 percent, the ratio $349.15/343.36$ of the speeds in the data. Players warm their instruments with their breath before they tune. A guitar does not follow the air in this way, because its pitch comes from the string.

## A bottle that sounds

A bottle is not a pipe of one width. It has a wide body and a narrow neck, and its note is far lower than that of a pipe as long as the bottle. Its air swings in another way. The air in the neck moves in and out as one plug, with a mass. The air in the body acts as a spring: push the plug in, and the air in the body is squeezed and pushes it back. A mass on a spring swings with one frequency, as M2 shows (@sec:sho-restoring-force). This kind of resonator is called a Helmholtz resonator, and M6 treats it in full.

The model gives the frequency. @fig:mus-bottle shows the parts. Let the neck have the cross section $A$ and the length $L_\mathrm{n}$, and the body the volume $V$. The plug is a little longer than the neck, because the air close to each end moves with it. For a round neck of radius $r$ it is about $L_\mathrm{n} + 1.4r$, with $0.6r$ outside and about $0.8r$ inside [@rayleigh1878]. For the stiffness of the air we use a fact of acoustics. In a fluid of density $\rho$, the speed of sound is $\sqrt{K/\rho}$. The bulk modulus $K$ is the rise of pressure for each fraction by which the volume shrinks. So $K = \rho v^2$. Pushing the plug in by $x$ squeezes the body by $Ax$, which raises its pressure by $\rho v^2 Ax/V$. On the plug that is a force $\rho v^2 A^2 x/V$, while the mass of the plug is $\rho A L_\mathrm{eff}$. Their ratio gives the frequency:
$$ f = \frac{v}{2\pi}\sqrt{\frac{A}{V L_\mathrm{eff}}} . $$ {#eq:mus-helmholtz}
The model holds when the bottle is much smaller than the wavelength, so that the pressure in the body is the same all through. The density of the air drops out.

::: figure fig:mus-bottle {fig=b1-09-bottle width=0.7}
A bottle as a Helmholtz resonator. The air in the neck, of cross section $A$ and length $L_\mathrm{n}$, moves in and out as a plug of mass. The air in the body, of volume $V$, is squeezed and stretched and acts as the spring. Pouring in water makes $V$ smaller.
:::

::: example ex:mus-bottle (An empty and a half full bottle)
A bottle has a body of $\qty{0.75}{L}$ and a straight neck $\qty{8.0}{cm}$ long with an inner radius of $\qty{9.5}{mm}$. Find its note in air at $\qty{20}{°C}$, then the note when the bottle is half full of water.

*Estimate.* The ratio $A/(V L_\mathrm{eff})$ is about $3 \times 10^{-4}/(7.5 \times 10^{-4} \times 0.09)$, about 4 in units of one over square metres. Its root is 2, and $343/(2\pi)$ is about 55, so the note is near $\qty{110}{Hz}$.

*Solution.* The neck has $A = \pi r^2 = \qty{2.835e-4}{m^2}$ and $L_\mathrm{eff} = \qty{0.080}{m} + 1.4 \times \qty{0.0095}{m} = \qty{0.0933}{m}$. With $V = \qty{7.5e-4}{m^3}$, @eq:mus-helmholtz gives
$$ f = \frac{\qty{343}{m/s}}{2\pi}\sqrt{\frac{\qty{2.835e-4}{m^2}}{\qty{7.5e-4}{m^3} \times \qty{0.0933}{m}}} = \qty{110}{Hz} . $$
Half full, the air in the body has $V = \qty{3.75e-4}{m^3}$. The frequency goes as $1/\sqrt{V}$, so it rises by $\sqrt{2}$, to $\qty{155}{Hz}$.

*Check.* A pipe closed at one end and as long as the bottle, about $\qty{30}{cm}$, would sound at about $\qty{286}{Hz}$ by @eq:mus-closed-pipe. The bottle sounds far lower, because its large body is a soft spring. The water makes the spring stiffer and the note higher, which answers the second Predict question.
:::

The water raises the note because it takes the place of air, so less air is left to squeeze. Tap the same bottle with a spoon instead, and the note you hear comes from the glass, not from the air. Then the water lowers the note, because it adds mass to the swinging glass.

::: check chk:mus-pipes
1. An open pipe and a closed pipe both sound $\qty{220}{Hz}$ as their lowest note. Which one is longer, and by what factor, if you ignore the end corrections?
2. A test tube is $\qty{15}{cm}$ long with an inner radius of $\qty{8.0}{mm}$. Find its lowest note in air at $\qty{20}{°C}$, with the end correction.
3. By @eq:mus-helmholtz, how must the volume of a bottle change to lower its note by an octave?
:::
