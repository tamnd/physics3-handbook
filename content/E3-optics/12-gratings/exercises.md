---
title: Exercises
---

## The grating equation

::: exercise exr:grt-wall {level=1 kind=computation}
A green laser of \qty{532}{nm} shines square onto a grating. A wall stands \qty{1.50}{m} behind the grating, square to the beam. @fig:grt-exr-wall shows the spots on the wall. (a) From the first spots, find the period of the grating and its number of lines per millimetre. (b) Check the result with the second spots. (c) Where on the wall would the third spots land, and is there a fourth order?

::: figure fig:grt-exr-wall {fig=e3-12-exr-wall width=0.9}
Seen from above: a green laser, a grating and a wall \qty{1.50}{m} behind it. The spots on the wall lie at 0, $\pm\qty{414}{mm}$ and $\pm\qty{943}{mm}$ from the straight beam.
:::
:::

::: exercise exr:grt-oblique {level=2 kind=computation}
Green light of \qty{532}{nm} falls on a grating of 1200 lines per millimetre at $\theta_\mathrm{i} = 40^\circ$. (a) Find the directions of all the orders that leave a transmission grating. (b) At which angle of incidence does the order $-1$ leave along the normal? (c) The grating is now a mirror. At which angle of incidence does the order $-1$ go straight back along the incoming beam?
:::

::: exercise exr:grt-missing {level=2 kind=derivation}
A grating has six slits, each a third of a period wide, $a = d/3$, and the light falls square on. (a) Which orders are missing? (b) Find the irradiance of the orders 1 and 2 as fractions of the order 0. (c) How many zeros and weak tops lie between the orders 0 and 1? (d) The period is \qty{1.50}{\micro m}. How many orders leave the grating in light of \qty{532}{nm}?
:::

::: exercise exr:grt-peak-shape {level=3 kind=derivation}
Near a principal maximum, put $\phi = 2\pi m + \psi$ in the array factor of @eq:grt-pattern, with $\psi$ small. (a) Show that the factor becomes $[\sin(N\psi/2)/(N\psi/2)]^2$, the pattern of one wide slit. (b) The function $(\sin u/u)^2$ falls to one half at $u = 1.392$. Find the full width of the order at half its height, in $\psi$ and in $\sin\theta$. (c) Compare it with the half width $\lambda/(Nd)$ from the top to the first zero.
:::

## Dispersion and resolving power

::: exercise exr:grt-dispersion-camera {level=1 kind=computation}
A grating of 1200 lines per millimetre is lit square on and used in the first order near \qty{500}{nm}. A camera lens of \qty{50}{mm} forms the spectrum on a sensor with pixels \qty{5.0}{\micro m} wide. (a) Find the angular dispersion. (b) Find how many micrometres along the sensor each nanometre covers. (c) Find how many nanometres one pixel covers.
:::

::: exercise exr:grt-deuterium {level=2 kind=computation}
The red line of hydrogen, H-alpha, lies at \qty{656.279}{nm} in air. The same line of deuterium lies \qty{0.179}{nm} shorter, because its nucleus is twice as heavy. (a) Find the resolving power needed to split the two lines. (b) Which orders of a grating of 1200 lines per millimetre exist at this wavelength, with the light square on? How wide a part of the grating must be lit? (c) Answer (b) again for a grating of 300 lines per millimetre in its third order.
:::

::: exercise exr:grt-echelle {level=2 kind=computation}
An echelle is a coarse blazed grating used in a high order. One has 79 lines per millimetre and the blaze angle $63.4^\circ$, and it is used in the Littrow arrangement (@fig:grt-exr-echelle). (a) Find the order whose blaze wavelength lies nearest to \qty{589}{nm}, and that blaze wavelength. (b) Find the free spectral range there. (c) The light fills \qty{50}{mm} of the grating. Find the resolving power and the smallest step it resolves. (d) Explain why an echelle needs a second grating or a prism that spreads the light at right angles.

::: figure fig:grt-exr-echelle {fig=e3-12-exr-echelle width=0.8}
An echelle in the Littrow arrangement, a sketch not to scale. The steep facets, tilted by $63.4^\circ$, face the incoming beam, and the light of the blaze wavelength goes straight back. The grooves are \qty{12.7}{\micro m} apart.
:::
:::

::: exercise exr:grt-etalon-grating {level=3 kind=context}
The etalon of @ex:fpi-etalon-5mm, with a gap of \qty{5.00}{mm}, has the free spectral range \qty{0.0347}{nm} near \qty{589}{nm}. A grating must first tell which peak of the etalon a line belongs to. (a) Explain why the grating must resolve steps smaller than the free spectral range of the etalon. (b) Find the resolving power it needs, and compare it with the order of the etalon. (c) How wide a part of a grating of 1200 lines per millimetre must be lit in the first order?
:::

::: exercise exr:grt-blaze-range {level=3 kind=derivation}
In the Littrow arrangement at the blaze angle, the path of the light there and back grows across each period by $2d\sin\theta_\mathrm{B} = \lambda_\mathrm{B}$. In a simple picture, the grating multiplies the field by the phase $e^{i2\pi\alpha x/d}$ across each period, with $\alpha = \lambda_\mathrm{B}/\lambda$. (a) Show that the share of the light in the order $m$ is $\eta_m = [\sin(\pi(m - \alpha))/(\pi(m - \alpha))]^2$. (b) Show that at $\lambda = \lambda_\mathrm{B}$ all the light goes into the order 1. (c) Find the two wavelengths at which $\eta_1 = 1/2$.
:::

## Tracks as gratings

::: exercise exr:grt-cd-spots {level=1 kind=computation}
A red pointer of \qty{650}{nm} shines through a hole in a sheet of A4 card, \qty{297}{mm} long, square onto a CD \qty{75}{mm} away. (a) How far apart are the first spots on the card, and the second spots? (b) Do all four spots fit on the card? (c) The card is moved to \qty{150}{mm} from the disc. Which spots still fit?
:::

::: exercise exr:grt-bluray {level=2 kind=context}
A Blu-ray disc has tracks \qty{0.32}{\micro m} apart. (a) Show that a violet pointer of \qty{405}{nm}, square on, sends no first order off the disc. (b) At which angles of incidence does the order $-1$ exist for this light? (c) Find the longest wavelength that a Blu-ray disc can send into any first order. (d) A Blu-ray disc under a lamp shows colours only when you look from near the direction of the lamp, at a slant. Explain why.
:::

::: exercise exr:grt-disc-colour {level=2 kind=context}
A lamp stands straight above a CD on a desk, and you look at the disc at the angle $\theta$ from its normal (@fig:grt-exr-disc). (a) Which wavelengths reach your eye at $\theta = 25^\circ$, $40^\circ$ and $60^\circ$? (b) Which colour do you see in each direction? (c) Which colour does a DVD show at $40^\circ$?

::: figure fig:grt-exr-disc {fig=e3-12-exr-disc width=0.8}
A lamp straight above a CD on a desk, and an eye that looks at the disc at the angle $\theta$ from its normal. The tracks run into the page.
:::
:::

::: exercise exr:grt-green-pitch {level=3 kind=context}
Repeat the measurement of @ex:grt-dvd-pitch with a green pointer of \qty{532}{nm}, good to \qty{1}{nm}, and the result $d = \qty{741}{nm}$. Read $L$ and $X$ to \qty{1}{mm}. (a) Find the spots and the uncertainty of $d$ with the card at \qty{75}{mm}. (b) The spots must stay at least \qty{3}{mm} inside the ends of the A4 card, \qty{297}{mm} long, with the hole in the middle. Find the largest distance $L$ that keeps them on it. (c) Find the uncertainty of $d$ at that distance. Which source of error is now the largest?
:::

## The spectrometer

::: exercise exr:grt-slit-choice {level=1 kind=computation}
A spectrometer has a collimator of \qty{100}{mm}, a grating of 600 lines per millimetre lit square on, and a camera lens of \qty{100}{mm} with pixels \qty{5.0}{\micro m} wide. It works in the first order near \qty{589}{nm}. (a) How wide may the slit be, if its image should cover \qty{0.20}{nm}? (b) How many nanometres does one pixel cover? (c) How many pixels wide is the image of the slit, and is that enough by the rule of sampling?
:::

::: exercise exr:grt-pupil-limit {level=2 kind=computation}
A phone camera with $f = \qty{4.25}{mm}$ at f/1.8 and pixels \qty{1.41}{\micro m} apart looks at a transmission grating of 1000 lines per millimetre. The grating is lit square on, and the camera takes the first order near the D lines. (a) Find the angle of the order, and the resolving power that the pupil allows. (b) Find the step in wavelength from one pixel to the next, and the distance of the D lines in pixels. (c) Which limit is the worst here: the pupil, the pixels or a slit \qty{0.1}{mm} wide behind a collimator of \qty{333}{mm}? (d) Is this grating or a DVD the better choice for a phone?
:::

::: exercise exr:grt-two-lines {level=2 kind=computation}
Calibrate the sample record of @sec:grt-dvd-lab on two lines only. The blue line of mercury, at \qty{435.8335}{nm}, lies at pixel 1290.2, and the green line, at \qty{546.0750}{nm}, at pixel 1913.0. Take $f = 3014$ and $x_0 = 2016$. (a) Solve @eq:grt-calibration for its two coefficients, and find $d$ and $\theta_\mathrm{c}$. (b) Read the D lines at pixels 2190.0 and 2194.2. (c) Read the violet line at pixel 1123.7 and the yellow line at pixel 2122.8, and compare them with NIST. What do five lines give that two lines cannot?
:::

::: exercise exr:grt-step-pixel {level=3 kind=derivation}
A camera looks at the angle $\theta_\mathrm{c}$ from the normal of a grating lit square on, in the first order. (a) From @eq:grt-calibration show that the step in wavelength from one pixel to the next is $(d/f)\cos(\theta_\mathrm{c} + \psi)\cos^2\psi$. (b) For the sample record of @sec:grt-dvd-lab, with $d = \qty{740}{nm}$, $\theta_\mathrm{c} = 50^\circ$ and $f = 3014$, find the step at $\psi = -16.5^\circ$, $0$, $3.3^\circ$ and $13.3^\circ$. (c) Explain why a straight line through the lines of mercury fails for this camera, though it served A1.
:::

## Reading lines

::: exercise exr:grt-doppler-hg {level=1 kind=computation}
The mercury in a fluorescent lamp is near \qty{310}{K}. A mercury atom has the mass \qty{200.59}{u}. (a) Find the typical speed $\sqrt{k_\mathrm{B}T/m}$ of its atoms along the line of sight. (b) Find the Doppler shift that this speed gives to the green line at \qty{546.075}{nm}. (c) How many times narrower is the line than the lines of the phone spectrometer, about \qty{0.24}{nm} wide?
:::

::: exercise exr:grt-unknown-lamp {level=2 kind=computation}
The spectrometer of the sample record of @sec:grt-dvd-lab looks at an unknown lamp. @fig:grt-exr-lamp shows its row of pixels. Use the coefficients of the fit, \qty{562.60}{nm} and \qty{474.77}{nm}, with $f = 3014$ and $x_0 = 2016$. (a) Find the wavelengths of the four lines. (b) Which gas is in the lamp? (c) One of the lines lies \qty{0.19}{nm} from its NIST value, more than the others. Which one, and why?

::: figure fig:grt-exr-lamp {fig=e3-12-exr-lamp width=0.9}
A simulated row of the photo of an unknown lamp, through the spectrometer of the sample record. Four lines stand at the pixels 1351.1, 1651.9, 2180.0 and 2841.2.
:::
:::

::: exercise exr:grt-equivalent-width {level=2 kind=derivation}
Model a dark line as a rectangle: the flux drops to 0.05 of the continuum over a width of \qty{0.08}{nm}. A spectrometer turns each wavelength into a rectangle \qty{0.30}{nm} wide, with the area 1. (a) Find the equivalent width of the line. (b) Sketch the line as the spectrometer records it, and find how deep it is in the middle. (c) Show that the area of the recorded dip equals the equivalent width.
:::

::: exercise exr:grt-d-vacuum {level=1 kind=computation}
(a) Turn the D lines, at \qty{588.9950}{nm} and \qty{589.5924}{nm} in air, into wavelengths in vacuum with @eq:bhr-edlen. (b) Find the difference of their values of $1/\lambda$ in $\mathrm{cm^{-1}}$, and the difference of the energies of their photons in electronvolts. (c) How large an error would you make in (b) with the wavelengths in air?
:::

## A DVD spectrometer

::: exercise exr:grt-wedge {level=2 kind=context}
The two razor blades of a slit are not exactly parallel. Along the slit its width grows from \qty{0.08}{mm} at the top to \qty{0.14}{mm} at the bottom (@fig:grt-exr-wedge). The slit stands in the focal plane of a collimator of \qty{333}{mm}, in front of a DVD lit square on. One pixel covers \qty{0.146}{nm} near the D lines. (a) Find the width of the image of the slit at the top and the bottom, in nanometres and in pixels. (b) At which width of the slit would its image be as wide as the distance of the D lines? (c) On which row of the photo are the D lines split best, and why must all the lines be read on one row?

::: figure fig:grt-exr-wedge {fig=e3-12-exr-wedge width=0.8}
A slit whose edges are not parallel, \qty{0.08}{mm} wide at the top and \qty{0.14}{mm} at the bottom. The D lines in the photo are narrow at the top and wide at the bottom. Not to scale.
:::
:::

::: exercise exr:grt-dvd-littrow {level=3 kind=context}
A piece of a DVD with its metal left on is a reflection grating. Light from the slit falls on it near the Littrow arrangement, and the phone looks back along the light (@fig:grt-exr-littrow). (a) Show that a DVD lit square on gives no second order of the D lines. (b) At which angle does the second order of \qty{589.29}{nm} go back along the light? (c) Find the angular dispersion there. With $f = 3014$ pixels, find the step in wavelength from one pixel to the next, and the distance of the D lines in pixels. (d) A slit \qty{0.1}{mm} wide stands \qty{297}{mm} from the DVD, with no collimator. Show that the D lines still come to a sharp focus, and find the width of the image of the slit in nanometres by @eq:grt-slit-width. (e) Which wavelength of the first order comes back at the same angle, and does it spoil the photo?

::: figure fig:grt-exr-littrow {fig=e3-12-exr-littrow width=0.8}
A DVD used as a reflection grating near the Littrow arrangement, seen from above. The tube with the slit and the phone lie side by side, and both point at the DVD at the angle $\theta_\mathrm{L}$ from its normal. The second order goes back along the light.
:::
:::
