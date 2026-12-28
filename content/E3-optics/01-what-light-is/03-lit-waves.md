---
title: Light as a wave
---

Rays explain shadows and the pinhole camera, but not the spread of light behind a slit in @fig:lit-opening, or the blur of a pinhole that is too small. For these you need a second picture: light is a wave, with a wavelength that is short compared with everyday objects but not with a slit or a hair.

## Particles or waves

In the 17th century two pictures competed. Isaac Newton thought that light is a stream of small particles that move in straight lines [@newton1704]. Particles explain sharp shadows and the law of reflection at once. Christiaan Huygens thought that light is a wave in a medium that fills space [@huygens1690]. A wave explains why two beams cross without a collision. But sound and water waves bend round corners, and light seemed not to.

The evidence came slowly, and most of it says wave:

- *Fringes at the edges of shadows.* Francesco Grimaldi saw in 1665 that the shadow of a thin rod in a narrow beam of sunlight has coloured bands at its edges and is not sharp [@grimaldi1665]. He called the effect diffraction.
- *Two slits.* Thomas Young let sunlight from one small hole fall on two holes close together. On a screen behind them he saw bright and dark bands, which he explained as the addition and the cancelling of two waves [@young1804]. M2 gives the same pattern for two loudspeakers, in @sec:itf-two-sources.
- *The bright spot.* Augustin Fresnel built a full wave theory of diffraction in 1818, and the Academy of Sciences in Paris gave it its prize in 1819 [@fresnel1826]. Siméon Poisson found that it predicts a bright spot at the centre of the shadow of a round disc, and thought this absurd. François Arago looked and found the spot.
- *Polarization.* Light that has passed one crystal of calcite, or reflected from glass at a certain angle, behaves differently in different directions across the beam. A longitudinal wave such as sound cannot do this, so the wave of light must be transverse. Chapter 5 takes this up.
- *The speed in water.* Particles that bend toward the normal at a water surface must go faster in water, but waves that bend the same way must go slower. In 1850 Foucault put a tube of water into the path of his turning mirror and found that light is slower in water [@foucault1850].

Fresnel's theory and Foucault's water settled the question for the 19th century. In the **wave model** of light, light is a wave that goes out from each source, and the light at a point is the sum of the waves that arrive there. Two waves can add or cancel, as in M2. Where the wave goes through a wide opening, its fronts stay flat, and the directions at right angles to the fronts are the rays of @sec:lit-rays. The ray model is the wave model when the wavelength is small.

## Fringes at the edge of a shadow

The edge of a shadow is the simplest test of the two models. Let the beam of a red pointer, \qty{650}{nm}, pass the straight edge of a razor blade, and look at the light on a screen \qty{2.0}{m} behind it. The ray model gives a sharp step from dark to light. The wave model gives the curve of @fig:lit-edge-fringes, which Chapter 10 derives from the Fresnel integrals.

::: figure fig:lit-edge-fringes {fig=e3-01-edge-fringes width=0.8}
The light behind a straight edge, \qty{650}{nm}, on a screen \qty{2.0}{m} away, against the distance $x$ from the edge of the geometric shadow, relative to the open beam. The ray model gives the dashed step. The wave model gives the solid curve: a quarter of the light at the edge of the shadow, a smooth fall into the shadow, and fringes on the lit side. The first fringe is \qty{0.98}{mm} from the edge and 1.37 times as bright as the open beam.
:::

The wave model makes three predictions that the rays do not. Some light goes into the shadow, and it fades smoothly. At the edge of the shadow, the light is a quarter of the open beam, not a half. And on the lit side there are fringes, brighter and darker than the open beam. The width of the pattern is set by the length $\sqrt{\lambda L/2}$, which is \qty{0.81}{mm} here, and the first bright fringe is at 1.22 times this length, at \qty{0.98}{mm}. With a pointer, a blade and a wall you can see the fringes. In @exr:lit-edge-wavelength you go the other way and find the wavelength from the place of the first fringe.

## When rays are enough

How large must an opening be before the rays are enough? @fig:lit-rays-or-waves shows the light of the pointer \qty{2.0}{m} behind slits of three widths. A slit of \qty{5}{mm} gives a patch as wide as the slit, with small fringes at its edges: the ray picture. A slit of \qty{0.5}{mm} gives a patch several times wider than the slit. A slit of \qty{0.05}{mm} gives a band whose centre is \qty{52}{mm} wide, a thousand times the slit.

::: figure fig:lit-rays-or-waves {fig=e3-01-rays-or-waves width=1 interactive=lit-rays-or-waves}
The light of a \qty{650}{nm} beam \qty{2.0}{m} behind slits of three widths, across the wall, each curve scaled to its own highest point. The dashed lines are the edges of the geometric shadow of the slit. (a) \qty{5}{mm}: the ray picture. (b) \qty{0.5}{mm}: wider than the slit. (c) \qty{0.05}{mm}, on a scale ten times wider: a central band \qty{52}{mm} wide. In the moving figure, narrow the slit from \qty{10}{mm} to \qty{10}{\micro m} and watch a sharp shadow turn into a wide band.
:::

The rule behind the three pictures is the one from M2 for sound: a wave that goes through an opening of width $a$ spreads by an angle of about
$$ \theta \approx \frac{\lambda}{a} . $$ {#eq:lit-spread}
At the distance $L$ the spread adds about $\lambda L/a$ to the width of the patch. The rays are enough when this is small compared with the opening itself, $\lambda L/a \ll a$, or $a^2 \gg \lambda L$. For the slits of @fig:lit-rays-or-waves, $a^2/(\lambda L)$ is 19, 0.19 and 0.0019. Chapter 10 uses the half-width $b = a/2$, and calls $b^2/(\lambda L)$, a quarter of this ratio, the Fresnel number.

The angle $\lambda/a$ tells you at once which picture to use. For green light, \qty{550}{nm}, a door \qty{0.8}{m} wide spreads the light by $7 \times 10^{-7}$ of a radian, and nobody can see that. The pupil of your eye, \qty{3}{mm}, gives $2 \times 10^{-4}$ of a radian, about the finest detail that your eye can see. A hair \qty{60}{\micro m} thick gives $9 \times 10^{-3}$ of a radian, and at \qty{2}{m} its pattern is centimetres wide. Sound has wavelengths of a metre, so it goes round doors and corners. Light has wavelengths of half a micrometre, so it goes round hairs and slits but casts sharp shadows of doors.

## The visible band

The light that the eye sees has vacuum wavelengths from about \qty{380}{nm} to about \qty{750}{nm} (@fig:lit-visible). As for every wave, the wavelength and the frequency $\nu$ are tied by the speed:
$$ c = \lambda\nu . $$ {#eq:lit-nu-lambda}
Optics writes the frequency of light as $\nu$ and keeps $f$ for the focal length of a lens. The visible band reaches from about \qty{400}{THz} at its red end to about \qty{790}{THz} at its violet end, less than a factor of two. Shorter wavelengths are ultraviolet, and longer wavelengths are infrared. E1 places them in the whole electromagnetic spectrum, from radio waves to gamma rays.

::: figure fig:lit-visible {fig=e3-01-visible width=1}
The visible band, from \qty{380}{nm} to \qty{750}{nm} in vacuum, with the usual names of the colours. The frequency is on the scale above: from \qty{789}{THz} at \qty{380}{nm} to \qty{400}{THz} at \qty{750}{nm}. The arrow marks the \qty{650}{nm} of a red pointer. The edges of the band are soft, and eyes differ.
:::

::: example ex:lit-frequency (The frequency of red light)
A red laser pointer has the wavelength \qty{650}{nm} in vacuum. Find its frequency and the period of its wave.

*Estimate.* Light goes \qty{3e8}{m} in a second, and one wave is about $6.5 \times 10^{-7}$ m long, so about $3 \times 10^8/6.5 \times 10^{-7} \approx 5 \times 10^{14}$ waves pass each second.

*Solution.* By @eq:lit-nu-lambda, $\nu = c/\lambda = 2.998 \times 10^8/(650 \times 10^{-9}) = \qty{4.61e14}{Hz}$, or \qty{461}{THz}. The period is $1/\nu = \qty{2.17e-15}{s}$, or \qty{2.17}{fs}.

*Check.* The units: m/s divided by m gives 1/s. No electronic circuit follows a field that changes sign every femtosecond. Any detector of light averages over many periods. The second half of the chapter shows what such a detector measures.
:::

::: check chk:lit-waves
1. Which observation of the 19th century decided between Newton's particles and Huygens's waves, and how?
2. At the edge of the geometric shadow of a straight edge, what fraction of the open beam arrives?
3. Find the frequency of green light of \qty{532}{nm} and the wavelength of light of \qty{600}{THz}.
4. A slit of \qty{0.20}{mm} is lit by light of \qty{500}{nm}. About how wide is the patch of light \qty{3.0}{m} behind it?
5. Why do you hear a radio round the corner of a house, but not see the light of its display?
:::
