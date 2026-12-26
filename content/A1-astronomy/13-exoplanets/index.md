---
title: Planets of other stars
---

::: figure fig:exo-opening {fig=a1-13-opening width=1}
Top: the light of the star HD 209458 over 28 days, as the TESS satellite recorded it, with the planet HD 209458 b passing in front of it every 3.52 days. Bottom: all the dips folded onto one period. Each dot is the mean of 30 minutes of data. Data: TESS, from MAST [@ricker2015].
:::

For most of history, nobody knew whether the Sun was the only star with planets. Philosophers had guessed for centuries that the stars have worlds of their own. Yet a planet shines only by the light it reflects, and it sits close to a star a billion times brighter. Until 1992 no planet of another star had been confirmed.

Now more than 6000 are known. Almost none of them has been seen as a point of light. They were found by what they do to their star. A planet pulls its star in a small circle, and the star's spectral lines swing back and forth. A planet that crosses the face of its star blocks a little of its light, as in @fig:exo-opening. The question of this chapter is: how do you find a planet you cannot see?

@sec:exo-wobble weighs a planet from the wobble of its star. @sec:exo-transits measures its size from the dip in the light. @sec:exo-other-methods adds the other ways: the timing of a pulsar, direct pictures and the bending of light by gravity. @sec:exo-census reads the census of all known planets, with the biases of each method. @sec:exo-habitable asks which planets could hold liquid water, and what a sign of life would look like. The lab makes a transit on a desk, and then finds the size of HD 209458 b from the data of TESS.

## Goals

After this chapter you can:

- explain the wobble of a star around the centre of mass with its planet, and get the minimum mass of the planet from the velocity curve;
- explain a transit, and get the radius of the planet from the depth and the size of the orbit from the period;
- name the other methods (timing, imaging, microlensing, astrometry) and say what each finds best;
- read the census of the NASA Exoplanet Archive with its biases, and say why hot Jupiters were found first;
- compute the equilibrium temperature of a planet, and the edges of the habitable zone of a star;
- make a transit on a desk with a lamp and a ball, and find the radius of a planet from a TESS light curve.

## Are you ready?

This chapter uses Kepler's third law and the centre of mass of a binary from Chapter 8. It also uses the Doppler shift of Chapter 5 and the luminosity of a star from Chapter 7. Try the questions, and if an answer is wrong, read again the place named after the question.

::: check chk:exo-ready
1. A planet circles a star of 2 solar masses at $\qty{1}{au}$. Find its period in years. (@eq:hrd-third-law)
2. A line of rest wavelength $\qty{656.28}{nm}$ is seen $\qty{0.0010}{nm}$ longer. How fast does the star move away from us? (@eq:spc-radial-velocity)
3. Two stars of 2 and 1 solar masses orbit $\qty{9}{au}$ apart. How far is the heavier star from their centre of mass? (@eq:hrd-orbit-ratio)
4. A star has half the radius of the Sun and the temperature $\qty{4000}{K}$. Find its luminosity in units of $L_\odot$, with $T_\odot = \qty{5772}{K}$. (@eq:str-luminosity-radius)
5. The Earth gets $\qty{1361}{W/m^2}$ from the Sun. What does Mars get, at $\qty{1.52}{au}$? (@eq:tel-inverse-square)
:::

## Predict

Before you read on, make a guess. A planet the size of Jupiter crosses the face of a star like the Sun, as in @fig:exo-predict. By how much does the star grow dimmer: by a half, a tenth, a hundredth or a ten-thousandth? And a planet the size of the Earth? Write down your guesses. @sec:exo-transits gives the answers.

::: figure fig:exo-predict {fig=a1-13-predict width=0.8}
A planet passes in front of its star. How much of the star's light does it block? Make your guess before you read on.
:::
