---
title: Light and telescopes
---

::: figure fig:tel-opening {fig=a1-04-opening width=1}
A model of the main mirror of the Extremely Large Telescope (ELT), with the sizes that ESO gives [@eso2026m1]. (a) The whole mirror, 39 m across and made of 798 hexagonal segments, beside a person 1.75 m tall at the same scale. (b) Seven segments near the rim, each 1.45 m from corner to corner, and the same person at four times the scale of (a). The layout of the segments is a model, not the drawing of ESO.
:::

The European Southern Observatory (ESO) is building the Extremely Large Telescope, the ELT. Its main mirror is 39 m across, but it is not one piece of glass. It is made of 798 hexagonal segments, each 1.45 m from corner to corner. Each is about 5 cm thick, with gaps of 4 mm between them [@eso2026m1]. @fig:tel-opening draws the mirror beside a person 1.75 m tall, and one segment is nearly as wide as the person is tall.

Each segment covers $\qty{1.37}{m^2}$, so the 798 segments together cover about $\qty{1090}{m^2}$. The pupil of your eye at night is about 7 mm across, an area of $\qty{3.85e-5}{m^2}$. The mirror of the ELT is about 28 million times as large. ESO says that it gathers tens of millions of times as much light as the eye. So the question of this chapter is: why build a bigger mirror? A bigger mirror gathers more light, so it sees fainter things. It also makes sharper images, so it sees finer detail. But to say how much fainter and how much finer, we first need a measure of light.

@sec:tel-flux-and-luminosity measures light by its power on each square metre, the flux. Then it links the flux to the power of the source by the inverse square. @sec:tel-magnitudes turns the flux into the magnitudes of the astronomers, a scale that began with the naked eye. @sec:tel-light-gathering and @sec:tel-resolution answer the question for the telescope, and @sec:tel-across-spectrum goes beyond visible light. In the lab of @sec:tel-dark-sky-lab you measure how dark your own sky is.

## Goals

After this chapter you can:

- relate flux, luminosity and distance by the inverse square, and compute the flux of the Sun at each planet;
- use the magnitude scale as a logarithm of flux, in both directions, and add the light of two stars;
- explain why the light that a telescope gathers grows as the square of its aperture, and find the faintest star that an eye or a telescope can see;
- compute the diffraction limit of a telescope, and explain why the air limits most telescopes on the ground to about one arcsecond;
- say which bands of light reach the ground, and why X-ray and far-infrared telescopes are in space;
- measure the brightness of the dusk sky with a phone, and the limiting magnitude of your sky by counting stars.

## Are you ready?

This chapter uses the area of a sphere and the logarithm with its rules. It also uses the speed, the frequency and the wavelength of a wave, and the inverse square of M2. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:tel-ready
1. A sphere has the radius $\qty{2.0}{m}$. Find its area. By what factor does the area grow when the radius doubles? (math3:S16)
2. Find $\log_{10} 1000$, $\log_{10} 0.01$ and $\log_{10} 2$. (math3:S18)
3. Write $\log_{10}(ab)$, $\log_{10}(a/b)$ and $\log_{10}(a^n)$ in terms of $\log_{10} a$ and $\log_{10} b$. If $\log_{10} x = 0.4$, what is $x$? (math3:S18)
4. A light wave has the frequency $\qty{5.0e14}{Hz}$ and moves at $c = \const[3]{c}$. Find its wavelength in nanometres. (M2, @eq:weq-omega-vk)
5. A small speaker sends out $\qty{1.0}{W}$ of sound evenly in all directions. Find the intensity of the sound $\qty{2.0}{m}$ away. (M2, @eq:wsp-inverse-square)
6. In January the Earth is $\qty{0.983}{au}$ from the Sun, and in July $\qty{1.017}{au}$. How many times as much sunlight does the Earth get in January as in July? (@sec:sky-sun-year)
:::

## Predict

Take a small lamp, such as a bare LED bulb, into a dark room. Open the light sensor of phyphox on a phone, and stand the phone on the floor facing the lamp, @fig:tel-predict. At $\qty{1.00}{m}$ from the lamp the phone reads $\qty{100}{lx}$. The lux is a unit of the light that falls on a surface, as the eye weighs it.

::: figure fig:tel-predict {fig=a1-04-predict width=0.8}
A small lamp in a dark room, and a phone facing it at 1, 2 and 3 m. At 1 m the light sensor reads 100 lx; the other two readings are left for you. The lamp and the phones are drawn larger than they are, so the figure is not to scale, but the distances along the floor are.
:::

Before you read on, write down your answers. What does the phone read at $\qty{2.00}{m}$ and at $\qty{3.00}{m}$? What would it read if the light fell off as one over the distance? Would white walls raise or lower the readings far from the lamp? @sec:tel-flux-and-luminosity answers them.
