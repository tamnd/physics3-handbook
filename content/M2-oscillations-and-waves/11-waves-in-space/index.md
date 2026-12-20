---
title: Waves in two and three dimensions
---

::: figure fig:wsp-opening {fig=m2-11-opening width=1}
(a) Chladni figures of a square metal plate that is held at its centre and bowed at an edge, at four frequencies that rise from $f_1$ to $f_4$. The sand leaves the parts that move and collects on the lines that stay still. The patterns come from a simple model of the plate, not from a photograph. (b) The frequency that a listener hears from a car horn of $\qty{400}{Hz}$, against time. The car passes at $\qty{30}{m/s}$ on a straight road $\qty{10}{m}$ from the listener, and sound moves at $\qty{343}{m/s}$. The curve is computed, not measured; $t = 0$ is the moment when the listener hears the sound from the nearest point. Look at the shape: the frequency stays almost constant while the car comes and while it goes, and the drop happens in about one second.
:::

Fix a thin metal plate at its centre, sprinkle sand on it, and draw a violin bow along one edge. The plate sings, and the sand jumps away from some places and gathers along lines. Bow at another place, or press a finger on another point of the edge, and the plate sings a higher note with a finer pattern. @fig:wsp-opening (a) shows four such patterns. Ernst Chladni showed them to audiences across Europe and published them in 1787 [@chladni1787]. The lines of sand are the places where the plate does not move. Each pattern belongs to one frequency, and each frequency has its own pattern.

A guitar string also has places that do not move, the nodes of its standing waves (Chapter 8). On a string the nodes are points, and the frequencies are whole multiples of the lowest one: $f_1$, $2f_1$, $3f_1$ and so on. These harmonics give a string a clear pitch. A plate, a drum head or the skin of a soap film moves in two dimensions. Its nodes are lines, and its frequencies follow another rule. A drum that you strike gives a thud or a boom, not a note that you can sing. This chapter shows why.

Waves in three dimensions bring a second surprise. Stand at the side of a road and listen to a car that passes with its horn on. The pitch is high while the car comes and low after it passes, as @fig:wsp-opening (b) shows. The horn does not change. The motion of the source changes the frequency that you hear. This is the Doppler effect. The same effect lets a police radar measure the speed of a car and lets astronomers measure the speed of a star.

Section 11.1 writes the wave equation of a stretched membrane and finds the modes of a rectangle. Section 11.2 does the same for a circle, the drum, and compares its frequencies with those of a string. Section 11.3 goes to three dimensions: plane waves, spherical waves and the inverse square law of intensity. Section 11.4 derives the Doppler shift and the shock cone of a body faster than sound. In the lab you swing a phone on a cord and measure the Doppler shift of its tone.

## Goals

After this chapter you can:

- write the wave equation of a stretched membrane, $\sigma\,\partial^2 z/\partial t^2 = S\nabla^2 z$, and find the modes of a rectangular membrane by separation of variables: a membrane \qty{0.40}{m} by \qty{0.30}{m} at a tension of \qty{2000}{N/m} has its lowest mode at \qty{157}{Hz};
- find the modes of a circular membrane from a table of the zeros of Bessel functions, and explain why the modes of a drum are not whole multiples of the lowest one: the first overtone is 1.593 times the fundamental, not 2 times;
- describe plane and spherical waves, and derive the inverse square law of intensity from the energy that crosses each sphere: a speaker of \qty{1}{W} gives \qty{0.0796}{W/m^2} at \qty{1}{m} and 100 times less at \qty{10}{m};
- derive the Doppler shift for a moving source and for a moving observer, and the shock cone at a speed above the speed of sound: a horn of \qty{400}{Hz} on a car at \qty{30}{m/s} sounds at \qty{438}{Hz} as the car comes and at \qty{368}{Hz} as it goes, and a jet at twice the speed of sound has a cone of half-angle \qty{30}{°};
- measure the Doppler shift of a phone that you swing on a cord, and compare the speed that it gives with the speed from the period of the swing.

## Are you ready?

1. A guitar string \qty{0.65}{m} long is fixed at both ends, and waves move on it at \qty{260}{m/s}. Find the frequencies of its three lowest standing waves. Chapter 8 has the standing waves of a string.
2. Show that $y = A\sin(kx)\cos(\omega t)$ solves the wave equation $\partial^2 y/\partial t^2 = v^2\,\partial^2 y/\partial x^2$ when $\omega = vk$. Chapter 6 has the wave equation.
3. Let $f(x, y) = \sin(2x)\sin(3y)$. Find $\partial^2 f/\partial x^2 + \partial^2 f/\partial y^2$ and write it as a multiple of $f$. Read math3:N2 on partial derivatives.
4. A tone of \qty{400}{Hz} travels in air at \qty{343}{m/s}. What is its wavelength? Chapter 7 has travelling waves.

The answers are \qty{200}{Hz}, \qty{400}{Hz} and \qty{600}{Hz}; both sides equal $-\omega^2 y = -v^2k^2 y$; $-13f$; \qty{0.858}{m}.

## Predict

::: figure fig:wsp-predict-overtones {fig=m2-11-predict-overtones width=0.8}
The frequencies of the modes of a string fixed at both ends, with its lowest mode at \qty{100}{Hz}, and the lowest frequency of a drum head tuned to \qty{100}{Hz}. Where is the next frequency of the drum?
:::

Look at @fig:wsp-predict-overtones. A string fixed at both ends has its lowest mode at \qty{100}{Hz}. Its next modes are at \qty{200}{Hz}, \qty{300}{Hz} and \qty{400}{Hz}. A round drum head is tuned so that its lowest mode is also at \qty{100}{Hz}. Is the next frequency of the drum at \qty{200}{Hz}, above \qty{200}{Hz}, or below it? Write down your answer and a reason before you read on. Section 11.2 gives the answer.
