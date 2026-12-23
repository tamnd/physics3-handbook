---
title: How fine a detail
---

With shorter focal lengths, the magnifications of the earlier sections can grow without end, but the detail in the image cannot. Two limits stop it. Light is a wave, so the aperture stop spreads each point of the image into a small patch. And the image falls on cells or pixels of a finite size. This section finds both limits for the eye, the microscope and the phone camera.

## The diffraction limit

A lens never brings a point to a point. The aperture stop cuts the wave, so the image of a point is the Airy pattern, a bright disc with faint rings around it. A1 Chapter 4 shows the pattern (@sec:tel-resolution), and Chapter 10 derives it. Its first dark ring lies at the angle $1.22\,\lambda/D$ from the centre. Two points are barely seen apart when the centre of one image falls on the first dark ring of the other. This is the Rayleigh criterion. Their angle is then the Rayleigh limit of @eq:tel-rayleigh,
$$ \theta_\mathrm{R} = 1.22\,\frac{\lambda}{D} . $$
At the distance $f$ behind the lens, this angle becomes the radius of the Airy disc on the sensor, $f\theta_\mathrm{R}$. With @eq:opi-f-number,
$$ r_\mathrm{A} = 1.22\,\lambda N . $$ {#eq:opi-airy-radius}
The size of the patch on the sensor depends only on the f-number. At f/1.8 and \qty{550}{nm} it is \qty{1.2}{\micro m}, and at f/8 it is \qty{5.4}{\micro m}. So closing the iris for a larger depth of field costs detail.

::: example ex:opi-eye-resolution (The resolution of the eye at a pupil of 3 mm)
In daylight the pupil of the eye is about \qty{3}{mm} wide. Find the Rayleigh limit of the eye at \qty{550}{nm}, the middle of the visible band. How large is the Airy disc on the retina?

*Estimate.* $\lambda/D \approx 0.55 \times 10^{-6}/(3 \times 10^{-3}) \approx 2 \times 10^{-4}$ rad, a little under one arcminute.

*Solution.* $\theta_\mathrm{R} = 1.22 \times 550 \times 10^{-9}/(3 \times 10^{-3}) = 2.24 \times 10^{-4}$ rad, or $0.77'$, or $46''$. By @eq:opi-retina the reduced eye turns this angle into $\qty{16.7}{mm} \times 2.24 \times 10^{-4} = \qty{3.7}{\micro m}$ on the retina. That is the radius of the Airy disc.

*Check.* A1 Chapter 4 finds the same $46''$ for this pupil (@sec:tel-resolution). A pupil of \qty{7}{mm} at night would give $0.33'$. But the edges of a wide pupil add the aberrations of @sec:lns-aberrations, so the eye sees no finer detail at night.
:::

A microscope looks at an object close to the objective, not at a far one. The same rule, applied to the cone of @eq:opi-na, gives the smallest distance between two points that the objective shows apart,
$$ d_\mathrm{min} = \frac{0.61\,\lambda}{\mathrm{NA}} . $$ {#eq:opi-microscope-limit}
Chapter 10 shows where the factor 0.61 comes from. At \qty{550}{nm} the dry objective with $\mathrm{NA} = 0.65$ separates points \qty{0.52}{\micro m} apart. The oil objective with $\mathrm{NA} = 1.25$ reaches \qty{0.27}{\micro m}, about half the wavelength.

A larger magnification cannot beat this limit, because it only enlarges the blurred image. The eye sees points apart when they are about $1'$ apart, which is \qty{73}{\micro m} at \qty{25}{cm}. To show \qty{0.27}{\micro m} as \qty{73}{\micro m}, the microscope needs $M_\mathrm{A} \approx 270$. Users like two to four times more, so that the eye does not strain. Above about 1000 times the numerical aperture, the image grows but shows nothing new. This is empty magnification.

## The cells of the retina

The image on the retina is caught by cells. At the centre of the fovea, the cones that see in daylight are packed in a hexagonal pattern. Their density there is about 199 000 in a square millimetre on average, with a range from 100 000 to 324 000 between people [@curcio1990]. In such a pattern the centres of the cells are about \qty{2.4}{\micro m} apart. By @eq:opi-retina this distance covers $2.4/16\,700 = 1.44 \times 10^{-4}$ rad, or $0.50'$.

A pattern of dark and bright lines needs at least one cell on each dark line and one on each bright line. So the finest pattern that the cones can report has a period of two cells, \qty{4.8}{\micro m}, or about $1.0'$. The Airy disc of a pupil of \qty{3}{mm} has a radius of \qty{3.7}{\micro m}, about one and a half cells (@fig:opi-airy-cones). The optics and the cells set nearly the same limit. Would finer cells or a sharper image help? Finer cells would see only the blur of the optics, and a sharper image would fall on cells that are too coarse to report it.

::: figure fig:opi-airy-cones {fig=e3-04-airy-cones width=0.8}
The cones at the centre of the fovea, drawn as a hexagonal pattern with centres \qty{2.4}{\micro m} apart. The images of two points of light lie on top. Each image is an Airy disc of radius \qty{3.7}{\micro m}, for a pupil of \qty{3}{mm} at \qty{550}{nm}. The two points are $0.77'$ apart at the eye, at the Rayleigh limit, so their discs lie \qty{3.7}{\micro m} apart on the retina.
:::

## Snellen's chart

In 1862 Herman Snellen printed letters to test the sharpness of sight [@snellen1862]. Each letter fills a square that covers $5'$ at the eye, and its strokes and the gaps between them are $1'$ wide (@fig:opi-snellen). A normal eye reads the letters that cover $5'$ at the distance of the test. At \qty{6}{m} such a letter is $\qty{6}{m} \times 5 \times 2.91 \times 10^{-4} = \qty{8.7}{mm}$ tall.

::: figure fig:opi-snellen {fig=e3-04-snellen width=1}
(a) A letter E of Snellen's chart on a grid of five by five squares [@snellen1862]. The letter covers $5'$ at the eye, and each stroke and each gap covers $1'$. (b) The eye at \qty{6}{m} from the letter, not to scale. The letter is \qty{8.7}{mm} tall. (c) The image of one stroke on the retina, \qty{4.9}{\micro m} wide, against the cones of @fig:opi-airy-cones.
:::

The sharpness of sight is written as a fraction, the distance of the test over the distance at which the smallest letters read cover $5'$. A normal eye has 6/6, or 20/20 in feet. Someone who reads at \qty{6}{m} only the letters that a normal eye reads at \qty{12}{m} has 6/12. One stroke of $1'$ makes a line $\qty{16.7}{mm} \times 2.91 \times 10^{-4} = \qty{4.9}{\micro m}$ wide on the retina, two cones wide. So Snellen's minute of arc, found by testing people, matches the finest pattern of the cones and the diffraction limit of a pupil of \qty{3}{mm}. Many young eyes do a little better and read 6/5.

## The pixels of a sensor

A sensor catches the image in a square grid of pixels. A phone sensor of 12 megapixels has 4032 by 3024 pixels. The phone sensor of @sec:opi-camera, with its diagonal of \qty{7.1}{mm}, measures \qty{5.68}{mm} by \qty{4.26}{mm}. Its pixels then lie \qty{1.41}{\micro m} apart. At f/1.8, @eq:opi-airy-radius gives an Airy disc of radius \qty{1.2}{\micro m}, close to the size of one pixel. Do more pixels then give a sharper photo? A sensor of 48 megapixels of the same size has pixels \qty{0.70}{\micro m} apart. The Airy disc then covers about three pixels across. Now the lens, not the pixels, sets the finest detail, and still smaller pixels would add nothing. In dim light such phones often join each group of four pixels into one, which lowers the noise but gives up the finer sampling.

A large camera has larger pixels, often 4 to \qty{6}{\micro m} apart. At f/8 its Airy disc has a radius of \qty{5.4}{\micro m}, about one pixel. So a photographer who closes the iris further for a larger depth of field (@sec:opi-camera) starts to lose detail to diffraction.

::: check chk:opi-resolution
1. Find the Rayleigh limit of a telescope with $D = \qty{100}{mm}$ at \qty{550}{nm}, in arcseconds.
2. Find the radius of the Airy disc on the sensor at f/4 and \qty{550}{nm}.
3. An objective has $\mathrm{NA} = 0.25$. Find the smallest distance that it shows apart at \qty{550}{nm}.
4. How tall is a letter of the 6/6 line on a chart \qty{3.0}{m} from the eye?
5. Why does a sensor with smaller pixels not always give a sharper photo?
:::
