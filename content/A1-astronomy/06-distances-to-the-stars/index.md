---
title: Distances to the stars
---

::: figure fig:dst-opening {fig=a1-06-opening width=1}
The whole sky in Gaia DR3, drawn from the number of sources in each of 12 288 cells of equal area [@vallenari2023]. The map is in galactic coordinates, in an equal-area projection: the plane of the Milky Way runs across the middle, with its centre in the middle and the galactic longitude growing to the left. The darker a cell, the more sources in each square degree, on a log scale from about 2300 to about 1.3 million. The paler line along the middle of the band is dust in the plane of the Galaxy, which hides the stars behind it. The two dark patches below the plane on the right are the Large and the Small Magellanic Clouds. The counts come from a query to the Gaia archive of ESA.
:::

In 2022 the Gaia mission of the European Space Agency (ESA) gave the positions of 1 811 709 771 sources on the sky, nearly all of them stars [@vallenari2023]. @fig:dst-opening counts them in cells of equal area. The band of the Milky Way holds most of them: the strip within $\qty{10}{°}$ of its plane covers about a sixth of the sky and holds more than two thirds of the sources. A cell in the plane can hold more than 400 times as many as a cell near the north galactic pole. Gaia gave more than positions. For 1 467 744 818 of these sources it also measured how far away they are.

A map of the sky shows directions. It says nothing about distances, as Chapter 1 warned: two stars side by side on the sky can lie at very different distances. So the question of this chapter is: how far is the nearest star? No tape reaches it, and no radar echo comes back from it. The answer comes from geometry. As the Earth goes around the Sun, the near stars shift a little against the far ones, and the size of the shift gives the distance.

@sec:dst-parallax measures distances by this shift, the parallax, from a thumb at arm's length to the stars, and tells how long the stars hid their parallax. @sec:dst-parsec defines the parsec, the unit of distance that comes from the parallax, and measures the nearest star. @sec:dst-gaia follows Hipparcos and Gaia to a billion parallaxes, and @sec:dst-motions adds the motions of the stars. @sec:dst-luminosity turns the flux of Chapter 4 and the distance into the true brightness of a star. In the lab of @sec:dst-parallax-lab you measure the distance of a far tower with a phone, and @sec:dst-misconceptions corrects common wrong ideas.

## Goals

After this chapter you can:

- measure the parallax of a far object with a phone camera and a baseline of a few metres, and compute its distance;
- explain the parallax of a star and the parsec, and compute the distance of a star from its parallax with the uncertainty;
- say why the stars showed no parallax until Bessel in 1838, and how Hipparcos and Gaia reached a billion stars;
- say when $d = 1/\varpi$ is safe, and why it fails for a parallax with a large relative error;
- find the space velocity of a star from its proper motion, its distance and its radial velocity;
- turn an apparent magnitude into an absolute one with the distance modulus, and find the distance of the Hyades from Gaia DR3.

## Are you ready?

This chapter uses the degree, the arcminute and the arcsecond, the radian, the tangent of a small angle, the speed of the Earth on its orbit and the speed of light. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:dst-ready
1. Write $\qty{1}{°}$ in arcminutes and in arcseconds, and $\qty{1}{″}$ in radians. (math3:S16)
2. Find $\tan \qty{1}{°}$ and $\qty{1}{°}$ in radians. By what fraction do the two differ? (@eq:ems-small-angle)
3. A coin $\qty{2.3}{cm}$ across is $\qty{2.5}{m}$ from your eye. What angle does it cover, in degrees and in arcminutes? (@eq:ems-small-angle)
4. The Earth goes once around the Sun in a year, on a nearly round orbit of radius $\qty{1}{au}$. Find its speed in kilometres per second. (@ex:sky-orbit-speed)
5. How long does light take to travel $\qty{1}{au}$? (@sec:sky-celestial-sphere)
6. On about which date is the ecliptic longitude of the Sun $\qty{90}{°}$, and on which is it $\qty{270}{°}$? (@sec:sky-sun-year)
:::

## Predict

An astronomer photographs the same small field of stars through a telescope in January, and again in July, @fig:dst-predict. The two photos are a model, drawn so that the effect is easy to see.

::: figure fig:dst-predict {fig=a1-06-predict width=0.8}
Two photos of the same small field of stars, taken in January and in July, with north up and east on the left. A model, not real photos: one star near the middle is at a different place in July. Its shift is drawn far larger than that of any real star.
:::

Before you read on, write down your answers. Which star moved? Why does it move while the others stay? Where will it be next January? What would you see in two photos taken exactly a year apart? @sec:dst-parallax answers them.
