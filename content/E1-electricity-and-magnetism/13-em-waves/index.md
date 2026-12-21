---
title: Electromagnetic waves
---

::: figure fig:emw-opening {fig=e1-13-opening width=1 interactive=spectrum-slider}
The electromagnetic spectrum on one scale of wavelength, from radio waves of a kilometre to gamma rays shorter than a nucleus. Each step of the scale is a factor of 1000. Above the scale: a source of each kind of wave. Below it: an object of about the size of the wavelength. The visible part, the colours that the eye sees, is the narrow band in the middle.
:::

A radio, a lamp and an X-ray tube seem to have nothing in common. The radio picks up a signal from a mast many kilometres away. The lamp lights a room. The X-ray tube makes a picture of the bones in a hand. Yet all three send out the same thing: a pattern of electric and magnetic fields that moves through space at \const{c}. The only difference is the length of the pattern, its wavelength. @fig:emw-opening puts them on one scale. The radio wave is as long as a building, the light as short as a bacterium, and the X-ray as short as an atom.

The question of this chapter is: what is light? Before 1860 light was a mystery of its own, with its own laws of reflection, refraction and colour. Electricity and magnetism had nothing to do with it. Then Maxwell added the displacement current to the law of Ampère (@sec:mxw-displacement), and the four equations predicted waves of the fields, with a speed fixed by two constants of the laboratory. The speed was the speed of light. In 1888 Hertz made such waves with a spark and a loop of wire, and measured their wavelength [@hertz1888].

This chapter derives the waves from the equations. It shows that the fields of a wave stand at a right angle to its direction and to each other, and that the wave carries energy and momentum. A beam of sunlight carries more than a kilowatt through each square metre, and it pushes on what it falls on. You will test the law of a polarizer with a phone and measure the speed of light with a microwave oven.

## Goals

After this chapter you can:

- derive the wave equation for $\mathbf{E}$ and $\mathbf{B}$ from the equations of Maxwell in empty space, and compute its speed $1/\sqrt{\mu_0\varepsilon_0}$;
- check that a pattern $f(z - ct)$ solves the wave equation, and find the magnetic field that goes with a given electric field;
- describe a plane wave: $\mathbf{E}$, $\mathbf{B}$ and the direction of travel at right angles, $E = cB$, and linear, circular and unpolarized light;
- use Malus's law for a polarizer, and test it with a phone screen and a pair of sunglasses;
- compute the energy density, the Poynting vector and the intensity of a wave, and the fields of sunlight;
- compute the momentum and the pressure of light, and the push of sunlight on a solar sail;
- place radio, microwaves, light, X-rays and gamma rays on one spectrum, with their sources;
- measure the speed of light with chocolate in a microwave oven.

## Are you ready?

This chapter uses the equations of Maxwell of @sec:mxw-equations, partial derivatives, and the energy of the electric field of Chapter 4. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:emw-ready
1. Take $f(z, t) = \sin(kz - \omega t)$, with constants $k$ and $\omega$. Compute $\partial f/\partial z$, $\partial f/\partial t$, $\partial^2 f/\partial z^2$ and $\partial^2 f/\partial t^2$. (math3:N2, Chapter 4)
2. Let $g(s)$ be a function of one variable, and $s = z - ct$. Use the chain rule to write $\partial g/\partial z$ and $\partial g/\partial t$ with the derivative $g'(s)$. (math3:N2, Chapter 5)
3. Write the four equations of Maxwell at a point, in a region with no charges and no currents. Which two of them connect $\mathbf{E}$ with $\mathbf{B}$? (@sec:mxw-differential)
4. Find the energy per volume of an electric field of \qty{1000}{V/m}. (Chapter 4, @eq:pot-energy-density)
5. A wave on a rope has the frequency \qty{4.0}{Hz} and the wavelength \qty{0.50}{m}. How fast does it move? (school physics, waves)
:::

The answers are in the solutions at the end of the chapter.

## Predict

::: figure fig:emw-predict {fig=e1-13-predict width=0.9}
Two pictures of a wave of light at one moment. The wave moves to the right. The electric field $\mathbf{E}$ is in ink and points up and down; the magnetic field $\mathbf{B}$ is in the accent colour and points into and out of the page. (a) $\mathbf{B}$ is largest where $\mathbf{E}$ is largest. (b) $\mathbf{B}$ is largest where $\mathbf{E}$ is zero.
:::

@fig:emw-predict shows two guesses for a wave of light. In a pendulum, the energy goes back and forth between motion and height: the speed is largest where the height is smallest. So it seems natural that the energy of a wave goes back and forth between $\mathbf{E}$ and $\mathbf{B}$, as in picture (b). Which picture is right for a wave that moves through empty space? Write down your answer and one reason. @sec:emw-wave-equation and @sec:emw-plane-waves answer the question, and @sec:emw-energy shows where the energy of the wave is.
