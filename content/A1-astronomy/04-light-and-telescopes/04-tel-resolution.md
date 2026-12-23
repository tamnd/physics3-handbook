---
title: Resolution
---

A telescope collects light, but it also shows detail: two stars close together, the edge of a crater, the belts of a planet. What limits the finest detail? Two things do. The light is a wave, so it spreads as it passes through the aperture. And the air above the telescope is not still, so it blurs the image. We find both limits here, and the ways around them.

## Diffraction at a round opening

The first limit comes from the wave itself. A wave that passes through an opening spreads into the shadow, the diffraction of M2 (@sec:itf-diffraction). Each point of the opening sends out waves, and their sum gives the pattern on a far screen (@sec:itf-huygens). For a slit of width $a$ the first dark direction is at $\sin\theta = \lambda/a$, @eq:itf-gap-zero. The same sum over a round opening of diameter $D$ is harder, but George Airy worked it out in 1835 [@airy1835]. @exr:tel-airy-grid does it by computer. The image of a star is a bright disk surrounded by faint rings, the *Airy pattern*, @fig:tel-airy. Its intensity at the angle $\theta$ is
$$ \frac{I}{I_0} = \left[\frac{2 J_1(x)}{x}\right]^2 , \qquad x = \frac{\pi D \sin\theta}{\lambda} , $$ {#eq:tel-airy}
where $I_0$ is the intensity at the centre and $J_1$ is a Bessel function, which we take here as a known curve. Its first zero is at $x = 3.832$. So the first dark ring is at $\sin\theta = 3.832\,\lambda/(\pi D) = 1.22\,\lambda/D$.

::: figure fig:tel-airy {fig=a1-04-airy width=1}
The Airy pattern of a round opening of diameter $D$, from @eq:tel-airy. (a) The image of a star, with a stretched scale of darkness so that the faint rings show. The arrow marks the first dark ring at $1.22\,\lambda/D$. (b) The cross-section against $\theta D/\lambda$, for small angles (solid), with the pattern of a slit of width $D$ from @eq:itf-gap-intensity (dashed). The slit has its first zero at $\lambda/D$.
:::

The disk is a little wider than the pattern of a slit of the same width. The reason is that a round opening is narrower than $D$ away from its middle. The disk inside the first dark ring holds 84 percent of the light. The brightest ring has only 1.75 percent of the intensity at the centre. Even a perfect telescope turns a star, a point, into a disk of angular radius $1.22\,\lambda/D$. A larger aperture or a shorter wavelength gives a smaller disk.

## The Rayleigh criterion

Two stars close together give two Airy patterns, and because the light of two stars does not interfere, their intensities add (@eq:itf-incoherent). The smallest angle at which two points can still be seen apart is the **angular resolution**. Lord Rayleigh proposed a rule for it in 1879 [@rayleigh1879]. Two equal points are barely resolved when the centre of one image falls on the first dark ring of the other. For small angles this gives
$$ \theta_\mathrm{R} = 1.22\,\frac{\lambda}{D} , $$ {#eq:tel-rayleigh}
in radians. The rule is for two points of equal brightness and a telescope limited only by diffraction. At this separation the sum of the two patterns dips to 73.5 percent of its peaks halfway between them, @fig:tel-rayleigh. The dip vanishes closer than $0.78\,\theta_\mathrm{R}$, and the two images make one oval.

::: figure fig:tel-rayleigh {fig=a1-04-rayleigh width=1 interactive=tel-rayleigh}
Two equal stars seen through a round opening at 1.5 times, 1 times and 0.6 times the Rayleigh limit $\theta_\mathrm{R}$ of @eq:tel-rayleigh. Top: the images, darker for more light. Bottom: the light along the line through the two stars, the two single patterns (dashed) and their sum (solid). At $\theta_\mathrm{R}$ the sum dips to 0.735 of its peaks; at $0.6\,\theta_\mathrm{R}$ it has one peak.
:::

But the criterion is a convention, not a sharp edge. A careful observer can split pairs a little closer, with a good detector and a known shape of the pattern.

::: example ex:tel-hubble (Hubble and the Moon)
The Hubble Space Telescope has a mirror of $D = \qty{2.4}{m}$ [@nasa2026hubble]. Find its diffraction limit at $\lambda = \qty{500}{nm}$, and the smallest detail it can resolve on the Moon, at the distance $d = \qty{384400}{km}$.

By @eq:tel-rayleigh,
$$ \theta_\mathrm{R} = 1.22 \times \frac{\qty{500e-9}{m}}{\qty{2.4}{m}} = \qty{2.54e-7}{rad} = \qty{0.052}{″} . $$
At the Moon this angle spans $s = d\,\theta_\mathrm{R} = \qty{3.844e8}{m} \times \qty{2.54e-7}{rad} = \qty{98}{m}$. Two points on the Moon must be about $\qty{100}{m}$ apart for Hubble to show them apart. To be seen as a crater, with a rim and a floor, a pit must span a few of these, some hundreds of metres.
:::

The eye is a small aperture: with a pupil of $\qty{3}{mm}$ in daylight, @eq:tel-rayleigh gives $\qty{46}{″}$ at $\qty{550}{nm}$. The normal eye of the Snellen chart sees details of one minute of arc, $\qty{60}{″}$ [@snellen1862]. That is a little worse than the diffraction limit of its pupil.

## Seeing

Diffraction is only the first limit, and on the ground the air sets a worse one. The air above a telescope is not still. Pockets of warmer and cooler air, with slightly different refractive indices, drift across the beam and wrinkle the wavefront of the starlight. David Fried measured the strength of the wrinkling by one length, $r_0$, now called the Fried parameter. It is the diameter over which the wavefront stays nearly flat [@fried1966]. An aperture smaller than $r_0$ sees a sharp image that moves about and flickers in brightness. To the eye, this is the twinkling of a star. But an aperture larger than $r_0$ sees the image break up. The blur of the image of a star by the air is called **seeing**. Its width is about
$$ \theta_\mathrm{s} \approx \frac{\lambda}{r_0} , $$ {#eq:tel-seeing}
however large the telescope. For $r_0 = \qty{10}{cm}$ at $\lambda = \qty{500}{nm}$, $\theta_\mathrm{s} = \qty{1.03}{″}$. The best sites on the ground give images of several tenths of an arcsecond [@fraknoi2022, Section 6.2]. So a telescope of $\qty{10}{m}$ shows about as much detail as one of $\qty{10}{cm}$. It collects 10 000 times more light, but its diffraction limit of $\qty{0.0126}{″}$ is lost.

@fig:tel-seeing is a computed model of this. In a short exposure, shorter than the time the air takes to change, the image is a cloud of small bright spots, the speckles. Each speckle is about as small as the Airy disk, and the cloud is about $\lambda/r_0$ wide. But in a long exposure the speckles move and blend into one smooth blur. In the model this blur is about $\lambda/r_0$ wide at half its peak. Its peak is less than 3 percent of the peak with no air.

::: figure fig:tel-seeing {fig=a1-04-seeing width=1 interactive=tel-seeing}
A computed model of the image of one star through a telescope of diameter $D = 10\,r_0$. (a) With no air: the Airy pattern. (b) One short exposure through a random screen of air with the statistics of Fried [@fried1966]: a cloud of speckles. (c) The sum of 100 short exposures: a smooth blur about $\lambda/r_0$ wide. (d) One short exposure with adaptive optics that removes the wide wrinkles of the screen. Each panel is scaled to its own brightest point; the bar is $10\,\lambda/D$.
:::

## Adaptive optics

If the wrinkles of the air can be measured, they can also be undone. Horace Babcock proposed this in 1953 [@babcock1953]. Systems that measure the wrinkles of the wavefront and undo them as they change are called **adaptive optics**, @fig:tel-ao-loop. A wavefront sensor measures the wrinkles in the light of a bright star near the target. A computer turns them into settings for a thin mirror whose shape is pushed by actuators behind it, the deformable mirror. The adaptive optics of Keck corrects the light up to 1000 times a second, and sharpens the images 10 to 20 times [@keck2026]. A laser makes an artificial guide star high in the air when no bright star lies near the target [@keck2026].

::: figure fig:tel-ao-loop {fig=a1-04-ao-loop width=0.9}
The loop of adaptive optics, a sketch not to scale. The light of a star arrives with a wrinkled wavefront and falls on a deformable mirror. A beam splitter sends part of it to a wavefront sensor. A computer turns the wrinkles that remain into new settings of the actuators behind the mirror. The rest of the light, with a flat wavefront, goes to the camera.
:::

In the model of @fig:tel-seeing, panel (d), the mirror removes the wide wrinkles, with one actuator for each $r_0$ across the aperture. The peak of the image comes back to about 0.7 of its value with no air. Adaptive optics works best in the infrared [@fraknoi2022, Section 6.2], because $r_0$ grows with the wavelength. So there are fewer and larger patches of wavefront to correct (@exr:tel-seeing-ao). The ELT has a deformable mirror built into the telescope itself, its fourth mirror [@eso2026].

## Interferometers

A single mirror can only grow so large, but two telescopes can work as one. Two telescopes a distance $B$ apart can combine their light, and the pair then shows detail down to an angle of about
$$ \theta \approx \frac{\lambda}{B} , $$ {#eq:tel-interferometer}
the angle at which the paths from a source to the two telescopes differ by one wavelength. The distance $B$ is the baseline, and the instrument is an *interferometer*. It does not collect more light than its telescopes, but it resolves like one aperture of the size of the baseline. The Event Horizon Telescope joins radio telescopes across the Earth at $\lambda = \qty{1.3}{mm}$ [@eht2019]. Its baseline is at most the diameter of the Earth, $B = 2 \times \const{R_E_mean} = \qty{1.274e7}{m}$. Then @eq:tel-interferometer gives $\theta = \qty{1.02e-10}{rad}$, or $\qty{2.1e-5}{″}$. In 2019 it showed the ring around the black hole of the galaxy M87, $\qty{4.2e-5}{″}$ across [@eht2019]. @fig:tel-resolution-scale sets these angles side by side.

::: figure fig:tel-resolution-scale {fig=a1-04-resolution-scale width=1}
The finest detail on a logarithmic axis of angle, in arcseconds. The eye: one minute of arc [@snellen1862]. The air: a seeing of about $\qty{1}{″}$, a typical value. The diffraction limits of @eq:tel-rayleigh: Hubble at $\qty{500}{nm}$, JWST at $\qty{2}{\mu m}$ and the ELT at $\qty{2.2}{\mu m}$. The Event Horizon Telescope (EHT), with @eq:tel-interferometer for a baseline of the diameter of the Earth at $\qty{1.3}{mm}$. The open dot is the ring of the black hole of M87 [@eht2019].
:::

::: example ex:tel-jupiter (A planet like Jupiter at 10 parsecs)
Jupiter has an equatorial radius of $\qty{71492}{km}$ [@williams2024jupiter], so a diameter of $\qty{142984}{km}$. What aperture would resolve the disk of a planet of this size around a star at $\qty{10}{pc}$, in light of $\qty{500}{nm}$?

The parsec is the distance at which 1 au makes an angle of one arcsecond, $\qty{3.086e16}{m}$, so the planet is at $d = \qty{3.086e17}{m}$. Its disk covers
$$ \theta = \frac{\qty{1.42984e8}{m}}{\qty{3.086e17}{m}} = \qty{4.63e-10}{rad} = \qty{9.6e-5}{″} . $$
Setting $\theta_\mathrm{R} = \theta$ in @eq:tel-rayleigh gives
$$ D = 1.22 \times \frac{\qty{500e-9}{m}}{\qty{4.63e-10}{rad}} = \qty{1.3}{km} . $$
This is an estimate of the size: a mirror more than a kilometre across. It must be in space, since a seeing of $\qty{1}{″}$ is about 10 000 times larger than $\theta$. The ELT, at $\qty{39}{m}$, is 34 times too small. The planet is also beside a star that outshines it by a large factor. At $\qty{5.2}{au}$ from the star, as Jupiter is from the Sun, it is only $\qty{0.52}{″}$ from it.
:::

::: check chk:tel-resolution
1. By how much does the diffraction limit of a telescope change when its aperture doubles? When the wavelength doubles?
2. A telescope of $\qty{4}{m}$ on a mountain has a seeing of $\qty{0.8}{″}$. Which limits its detail in visible light, diffraction or the air?
3. Why do two telescopes $\qty{100}{m}$ apart resolve finer detail than either one, but do not show fainter stars?
:::
