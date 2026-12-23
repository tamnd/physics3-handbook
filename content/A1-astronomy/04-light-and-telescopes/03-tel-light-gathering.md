---
title: Gathering light
---

Most stars send us too little light for the eye to see. So a telescope collects the light that falls on a large opening and brings it together in a small image. How much does it gain from the size of its opening, in the magnitudes of @sec:tel-magnitudes? We find out, and then we follow the light through the lenses and mirrors to the focal plane, where a detector records it.

## The pupil of the eye

The eye is the first instrument to compare with, so we start with it. It collects light through the pupil, the dark hole in the middle of the iris. In bright light the pupil of a person is about $\qty{1.5}{mm}$ across, but in the dark it opens to about $\qty{8}{mm}$ [@mcdougal2015], @fig:tel-pupil. Its area then grows by $(8/1.5)^2 = 28$ times, so the eye takes in 28 times more of the light that falls on it.

::: figure fig:tel-pupil {fig=a1-04-pupil width=0.9}
The pupil of the eye, to scale. (a) In bright light it is about $\qty{1.5}{mm}$ across. (b) In the dark it opens to about $\qty{8}{mm}$, with 28 times the area [@mcdougal2015]. The size of the iris around it is a sketch.
:::

The opening through which an instrument collects light is its **aperture**. For the eye it is the pupil; for a telescope it is the main lens or mirror, and we write its diameter $D$. But the largest pupil differs from one person to another and shrinks with age. So this chapter takes $D = \qty{7}{mm}$ for the eye in the dark, a round value a little below the largest pupil.

## The collecting area and the gain

A star is so far away that its light arrives as a flux $F$, a power per unit area. The flux is the same over the whole opening (@sec:tel-flux-and-luminosity), so a bigger opening collects more of it. An opening of diameter $D$ has the area $\pi D^2/4$, so it collects the power
$$ P = F\,\frac{\pi D^2}{4} . $$ {#eq:tel-collected-power}
The power grows as the square of the diameter, so a telescope with twice the diameter collects four times the light. The power that an aperture collects from a given flux is its **light-gathering power**, and it is usually given relative to the dark-adapted eye. The aperture of a 4 m telescope collects 16 times as much light as one of 1 m [@fraknoi2022, Section 6.1].

::: derivation der:tel-gain (The gain in magnitudes)
Take a star seen through two apertures of diameters $D_1$ and $D_2$. Let all the light collected by each reach the eye or the detector, with the same losses in both. The collected powers are in the ratio $P_1/P_2 = D_1^2/D_2^2$ by @eq:tel-collected-power. A star gives the power $P_1$ through the first aperture. Through the second one, a star gives the same power when its flux is $D_1^2/D_2^2$ times larger. By @eq:tel-magnitude-difference, a flux larger by this factor is brighter by $2.5 \log_{10}(D_1^2/D_2^2)$ magnitudes. So the faintest star that each aperture shows differs by
$$ \Delta m = 5 \log_{10} \frac{D_1}{D_2} . $$ {#eq:tel-gain}
The rule holds for a point source, a star, whose light all falls into the image of the aperture. But the light of an extended object, such as a nebula, spreads over a larger image. So its gain in brightness per unit area is not the same.
:::

Each factor of 10 in the diameter adds 5 magnitudes, and each factor of 2 adds $5 \log_{10} 2 = 1.5$ magnitudes. @fig:tel-apertures draws the apertures from the eye to the largest telescopes to scale, with the gain of each over the eye.

::: figure fig:tel-apertures {fig=a1-04-apertures width=1}
Apertures to scale, with the gain in magnitudes of each over the dark-adapted eye of $\qty{7}{mm}$, from @eq:tel-gain. (a) The eye, one objective of binoculars 10 × 50 ($\qty{50}{mm}$) and a telescope of $\qty{20}{cm}$. (b) Hubble, $\qty{2.4}{m}$ [@nasa2026hubble]; JWST, $\qty{6.5}{m}$ [@stsci2026jwst]; one Keck telescope, $\qty{10}{m}$ [@keck2026]; and the Extremely Large Telescope (ELT), $\qty{39}{m}$ [@eso2026]. JWST, Keck and the ELT have mirrors of hexagonal segments, drawn here as circles of their stated diameters.
:::

::: example ex:tel-binoculars (Binoculars against the eye)
Binoculars marked 10 × 50 magnify 10 times and have objective lenses $\qty{50}{mm}$ across. By how many magnitudes do they gain over the dark-adapted eye, with $D_2 = \qty{7}{mm}$?

Take one objective and one eye. With $D_1 = \qty{50}{mm}$, @eq:tel-gain gives
<!-- phb:allow N002 5 log10(50/7) = 4.27; the checker reads this log as the natural log -->
$$ \Delta m = 5 \log_{10} \frac{\qty{50}{mm}}{\qty{7}{mm}} = 5 \times 0.854 = 4.27 , $$
about 4.3 magnitudes. The objective collects $(50/7)^2 = 51$ times as much light as the pupil. The rule assumes that all of this light enters the eye. It does when the beam that leaves the eyepiece is no wider than the pupil, the subject of @exr:tel-exit-pupil.
:::

## The limiting magnitude

The gain tells us how much fainter a telescope reaches than the eye, but we need a starting point. The faintest star that an observer can see with an instrument, under a given sky, is the **limiting magnitude**. With the eye in the dark, far from city lights, it is about $+6$; with binoculars it is about $+10$ [@fraknoi2022, Figure 17.2]. The limit depends on the darkness of the sky, on the height of the star and on the eye of the observer. The lab of @sec:tel-dark-sky-lab measures it for your own sky.

::: example ex:tel-20cm (The faintest star in a 20 cm telescope)
A dark-adapted eye reaches magnitude 6.0 on a dark night. Estimate the faintest star the same observer sees through a telescope of $\qty{20}{cm}$ aperture under the same sky.

The gain over the pupil of $\qty{7}{mm}$ is
<!-- phb:allow N002 5 log10(200/7) = 7.28; the checker reads this log as the natural log -->
$$ \Delta m = 5 \log_{10} \frac{\qty{200}{mm}}{\qty{7}{mm}} = 5 \times 1.456 = 7.28 , $$
so the limit is $6.0 + 7.28 = 13.3$. This is a model: it takes the limit of the eye as fixed and the losses in the telescope as zero. A real telescope loses some light in its mirrors and lenses. The glow of the sky behind the star changes the limit too, so the result is an estimate.
:::

## Refractors and reflectors

A telescope must bring the light to a focus, with a lens or with a curved mirror, @fig:tel-refractor-reflector. A *refractor* uses a lens, the objective. Hans Lippershey, Zacharias Janssen and Jacob Metius are each credited with the invention of this telescope around 1608. Galileo turned one to the sky in 1610 [@fraknoi2022, Section 6.1]. A *reflector* uses a concave mirror, and Newton built the first working one in 1668 [@fraknoi2022, Section 6.1].

::: figure fig:tel-refractor-reflector {fig=a1-04-refractor-reflector width=1}
Ray diagrams, not to scale. (a) A refractor: the objective lens brings the parallel rays from a star to the focus $F$, at the focal length $f$ behind the lens. (b) A reflector of Newton's design. The concave primary mirror, a parabola, sends the rays back towards its focus. A small flat mirror at $\qty{45}{°}$ turns them out of the side of the tube to $F$.
:::

In both kinds the parallel rays of a star meet at the focus $F$. The distance from the lens or mirror to the focus is the *focal length* $f$. Large telescopes are reflectors, for three reasons. First, a lens bends blue light more than red, so the colours come to a focus at slightly different places. This is the chromatic aberration, and a mirror avoids it because it reflects all colours alike. Second, a lens must be held at its edge and sags under its own weight, while a mirror can be held from behind. So the largest refractor in use, at Yerkes Observatory, has a lens of 40 inches, $\qty{1}{m}$ [@fraknoi2022, Section 6.1]. Third, a mirror can be made of segments: Keck has 36 hexagonal segments [@fraknoi2022, Section 6.2], and the ELT has 798 segments of $\qty{1.45}{m}$ [@eso2026m1].

## The image scale

A telescope turns angles on the sky into distances in the focal plane, and the focal length sets the scale. A star on the axis gives an image at the focus. A star at the small angle $\theta$ from the axis gives an image in the same focal plane, a distance $s$ from the axis, @fig:tel-image-scale. The ray through the centre of the lens goes straight on, so $\tan\theta = s/f$, and for small angles
$$ s = f\,\theta , $$ {#eq:tel-image-scale}
with $\theta$ in radians. The image scale is $1/f$ in radians per unit length. With $f = \qty{1}{m}$, an angle of one arcsecond, $\qty{4.848e-6}{rad}$, spans $\qty{4.848}{\mu m}$ in the focal plane. So a longer focal length gives a larger image; the full Moon, about $\qty{0.5}{°}$ across, makes an image about $\qty{17}{mm}$ wide with $f = \qty{2}{m}$.

::: figure fig:tel-image-scale {fig=a1-04-image-scale width=0.9}
The image scale, not to scale. A lens of focal length $f$ takes the parallel light of a star on the axis. It brings this light to a point on the axis in the focal plane. The light of a second star, at the angle $\theta$, meets at the distance $s = f\tan\theta \approx f\theta$ from the axis. The angle is drawn far larger than for real stars.
:::

With the eye, an eyepiece of focal length $f_e$ makes the light parallel again, and the angles grow by the magnification $f/f_e$. The magnification does not bring in more light; the aperture does. @sec:tel-misconceptions returns to this.

## Detectors

The eye records only part of the light that reaches it. Hecht, Shlaer and Pirenne measured this in a classic test. The dark-adapted eye saw flashes of blue-green light that brought 54 to 148 quanta of light to the cornea [@hecht1942]. But only 5 to 14 of them were absorbed by the rods, about one in ten. The share of the arriving photons that a detector records is its *quantum efficiency*. Photographic film records about 1 percent of the light. A charge-coupled device (CCD) typically records 60 to 70 percent, the best more than 90 percent, out to wavelengths of about $\qty{1}{\mu m}$ [@fraknoi2022, Section 6.3], @fig:tel-quantum-efficiency.

::: figure fig:tel-quantum-efficiency {fig=a1-04-quantum-efficiency width=0.9}
A labelled schematic, not measured curves, of the quantum efficiency of the dark-adapted eye, of photographic film and of a CCD against the wavelength. The wavelength axis is logarithmic. The heights follow the text: about 10 percent for the eye near $\qty{510}{nm}$ [@hecht1942] and about 1 percent for film. A good CCD reaches up to about 90 percent, out to about $\qty{1}{\mu m}$ [@fraknoi2022, Section 6.3]. The shapes are sketches.
:::

A CCD with an efficiency of 90 percent records 9 times as many photons as the eye at 10 percent. By @eq:tel-magnitude-difference this is worth $2.5 \log_{10} 9 = 2.4$ magnitudes, on the same telescope. A CCD can also collect light for minutes or hours, while the eye adds it up over a fraction of a second. So the faintest objects are found on long exposures, never by eye.

::: check chk:tel-light-gathering
1. A telescope has an aperture of $\qty{70}{mm}$. How many times as much light as the eye of $\qty{7}{mm}$ does it collect, and what is its gain in magnitudes?
2. One telescope is twice as long as another, with the same aperture. Which one shows fainter stars? Which one gives the larger image of the Moon?
3. Why does @eq:tel-gain not give the gain in the brightness of a large nebula?
:::
