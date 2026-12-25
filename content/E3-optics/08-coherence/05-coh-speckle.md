---
title: Speckle and the laser
---

Shine a laser pointer on a painted wall and look at the spot. Why is it grainy? It looks like a crowd of bright and dark points that shimmer as you move your head. A torch on the same wall gives an even spot. The grains are fringes, and they show how coherent laser light is.

## Why the spot is grainy

A painted wall is rough on the scale of a wavelength. Each small patch of the lit spot sends light towards your eye from a slightly different height, so with its own phase. At any point of your retina the light of the whole spot adds. The sum is a random walk of many phasors, like the sum of wave trains in @sec:coh-wave-trains. At some points the phasors happen to add up to a large field, at others they almost cancel. The result is **speckle**, a pattern of bright and dark grains (@fig:coh-speckle).

::: figure fig:coh-speckle {fig=e3-08-speckle width=1}
A simulated model of speckle, not measured data. (a) The irradiance on a screen lit from a rough round spot whose patches have random phases, computed from the sum of their waves. The bar shows the size $\lambda z/D$ of @eq:coh-speckle. (b) The share of points of the screen against their irradiance $I$ over the mean $\bar I$, with the curve $e^{-I/\bar I}$. Dark points are the commonest, and a few are several times brighter than the mean.
:::

The grains need the light from all parts of the spot to keep step for the whole time of a look. With a lamp, each patch of the wall gets light from many points of the lamp, with unrelated phases. The grains of all these points fall at different places and wash out, as the fringes of a wide source did in @sec:coh-spatial. The light of a lamp also changes its phase in a few femtoseconds, so the grains change far faster than the eye can follow. The eye sees their mean, an even spot.

## The size of a grain

Two points on a screen see the same grain when the light of the whole spot reaches both with nearly the same phases. This is the coherence width of @eq:coh-width turned round. The lit spot, of width $D$ at the distance $z$, is a source of angle $D/z$. So the grains have a size of about
$$ w = \frac{\lambda z}{D} . $$ {#eq:coh-speckle}
A smaller spot makes larger grains, and so does a screen farther away.

::: example ex:coh-speckle-size (The size of speckle at 2 m)
A red laser pointer, \qty{650}{nm}, lights a spot \qty{1.0}{mm} across on a sheet of rough paper. A white screen faces the paper at \qty{2.0}{m}. Find the size of the grains on the screen. Then look at the lit spot from \qty{2.0}{m} with a pupil \qty{3}{mm} wide. Find the size of the grains that you see on the paper.

*Solution.* On the screen, @eq:coh-speckle gives
$$ w = \frac{\qty{650e-9}{m} \times \qty{2.0}{m}}{\qty{1.0e-3}{m}} = \qty{1.3}{mm} . $$
In the eye the roles turn round. The pupil is the opening through which the light of the spot passes, and the lens of the eye forms an image of the paper. Two points of the paper fall in one grain of the image when they are closer than $\lambda z/D$ with $D$ the pupil: $\qty{650e-9}{m} \times \qty{2.0}{m}/\qty{3e-3}{m} = \qty{0.43}{mm}$. Look through a pinhole in a card, and the grains grow.
:::

The grains on a screen stay put. The grains that you see move when you move your head, because they are formed in your eye. They move with your head if you are long-sighted and against it if you are short-sighted. The eye then focuses behind or in front of the wall.

## Why laser light is coherent

In a laser, an atom in an excited state is made to emit by a passing wave of the right frequency. The new wave has the frequency, direction and phase of the wave that made it. So the light grows as one wave, not as a crowd of wave trains with random phases. A pair of mirrors sends this wave back and forth, and only the waves that fit between them grow.

The beam of a good laser has one shape across, called one transverse mode. Then the whole beam keeps step from side to side, and its coherence width is the width of the beam. A laser pointer is coherent across its beam, and so its spot on a wall shows speckle. Its coherence length is short, about \qty{0.8}{mm}, because it runs on several frequencies at once (@tbl:coh-sources). A helium-neon laser on one frequency keeps its phase for hundreds of metres.

Speckle limits many instruments that use lasers. A laser projector must blur its speckle, for example by shaking a screen, or the picture looks grainy. But speckle is also a tool. The grains of a rough object shift when it moves or bends, and a camera that follows them measures the moves.

::: check chk:coh-speckle
1. A green laser, \qty{532}{nm}, lights a spot \qty{2}{mm} wide. Find the size of the speckle grains on a screen \qty{3}{m} away.
2. A torch gives no speckle on a wall. Give two reasons.
3. How do the grains change when you move the screen farther away?
:::
