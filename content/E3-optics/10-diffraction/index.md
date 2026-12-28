---
title: Diffraction
---

Tape a hair across the beam of a red laser pointer, and look at a wall \qty{2.0}{m} away. You do not see the thin shadow of a hair. You see a row of bright spots that runs across the wall at right angles to the hair, with dark gaps between them (@fig:dif-opening). For a hair \qty{70}{\micro m} thick the gaps lie \qty{18.6}{mm} apart. A thicker hair brings them closer together. So a tape measure on the wall can find the thickness of a hair to a few percent, with no microscope at all.

::: figure fig:dif-opening {fig=e3-10-opening width=1}
The light of a red laser pointer, \qty{650}{nm}, on a wall \qty{2.0}{m} behind a hair \qty{70}{\micro m} thick, computed. (a) The spots on the wall, a band across the hair, with the bright middle drawn cut off. (b) The irradiance along the band, against the distance $y$ from the middle, on a scale that shows the weak spots. The dark gaps lie \qty{18.6}{mm} apart.
:::

Chapter 1 met the same effect at the edge of a razor blade, where the shadow has fringes on its lit side (@fig:lit-edge-fringes). It gave the rule that an opening of width $a$ spreads light by an angle of about $\lambda/a$ (@eq:lit-spread). Why does light bend round an edge at all, and how does a row of spots measure a hair? Light that passes an edge or a small opening and spreads into the shadow is said to be diffracted. This chapter finds the pattern of the light by adding up waves, as Chapter 7 added two beams and Chapter 9 added many.

The chapter first sets up the sum. Each point of an opening sends out a wavelet with its own phase, and the Fresnel number tells when the sum becomes simple (@sec:dif-huygens-fresnel). Then it finds the pattern of a slit far away, with its central band and its dark zeros (@sec:dif-slit). It also derives the Airy pattern of a round hole, and the Rayleigh limit of a telescope and an eye (@sec:dif-circle). After that it treats a hair by Babinet's principle. That principle links the pattern of an obstacle to the pattern of a hole of the same shape (@sec:dif-babinet). Then it turns to Fresnel diffraction, close to an opening. It cuts a round hole into rings, each a Fresnel zone, and builds a zone plate that focuses light. It also finds Poisson's spot and the fringes at an edge (@sec:dif-fresnel). It ends with a lab that measures a hair (@sec:dif-hair-lab).

## Goals

After this chapter you can:

- state the Huygens-Fresnel principle and sum the wavelets of an opening;
- tell near from far with the Fresnel number, and find the far pattern of a slit and of a rectangle;
- find the Airy pattern of a round hole and the Rayleigh criterion;
- use Babinet's principle for a hair and a slit;
- describe the pattern at an edge, the zone plate and Poisson's spot;
- measure the width of a hair and of a slit with a laser.

## Are you ready?

This chapter uses the phasors of Chapter 7, the spread of light of Chapter 1 and the angles of small triangles. Try the questions, and if an answer is wrong, read the section that the question names.

::: check chk:dif-ready
1. Two equal phasors of length 1 differ in phase by $90^\circ$. Find the length of their sum, and the irradiance relative to one of them. (Chapter 7, @fig:ifr-phasors)
2. Two waves from points \qty{0.10}{mm} apart travel to a far screen at the angle $\theta$ to the normal. Find the difference of their paths for $\sin\theta = 0.0065$. (Chapter 7, @sec:ifr-young)
3. Light of \qty{650}{nm} passes a slit \qty{0.10}{mm} wide. Find the angle of spread $\lambda/a$, and the width that it adds to a patch on a wall \qty{2.0}{m} away. (Chapter 1, @eq:lit-spread)
4. An arc of a circle has the length $s$ and turns through the angle $\phi$. Find its radius, and the length of the straight chord between its ends.
5. Find $(\sin x)/x$ for $x = 0.1$, $\pi/2$ and $\pi$.
:::

## Predict

::: figure fig:dif-predict {fig=e3-10-predict width=0.8}
The beam of a red laser pointer passes a slit \qty{0.10}{mm} wide between two razor blades. On a wall \qty{2.0}{m} away it makes a bright central band with weaker bands beside it.
:::

Before you read on, write down your answer to this question about @fig:dif-predict. The central band on the wall is \qty{26}{mm} wide. Now the blades close until the slit is \qty{0.05}{mm} wide. Does the band become narrower, does it keep its width, or does it become wider? Think also about how much light reaches the wall. @sec:dif-slit gives the answer.
