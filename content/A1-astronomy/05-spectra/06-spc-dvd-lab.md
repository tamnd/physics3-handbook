---
title: "Lab: a DVD spectroscope"
---

Can you see the lines of this chapter for yourself? A box, a piece of a DVD and a phone make a spectroscope. It shows the bright lines of @sec:spc-lines and the dark lines of @sec:spc-sun-lines. Q1 builds one in which the light meets the DVD at right angles and the camera turns by $\qty{50}{°}$ (@lab:cri-phone-spectrometer). This lab tilts the DVD instead, so that the phone can look straight at it. First you calibrate the pixels on the lines of mercury in a fluorescent lamp. Then you read the lines of a sodium street lamp, the peak of a white LED and the dark lines of the sky.

## The DVD at a slant

The tilt follows from the way a DVD spreads light. A DVD stores its data along a spiral whose turns lie $d = \qty{740}{nm}$ apart, as in Q1. So a small piece of it acts as a grating of 1351 lines per millimetre (@sec:spc-prism-grating). Light that meets it at right angles leaves it at large angles. By @eq:spc-grating with $m = 1$, the green line of mercury at $\qty{546.1}{nm}$ leaves at $\qty{47.6}{°}$, and red light of $\qty{700}{nm}$ at $\qty{71.1}{°}$. A camera that faces the DVD square on sees none of it.

So let the light of the slit come in at the angle $\alpha$ to the normal of the DVD, @fig:spc-lab-setup. The grating equation then gains a term.

::: derivation der:spc-lab-oblique (The grating at a slant)
Take two neighbouring lines of the grating, a distance $d$ apart, and call A the one nearer the slit. The light of the slit reaches A first, ahead of its neighbour by the path $d\sin\alpha$. Let the light leave at the angle $\theta$ from the normal, tilted towards the side the light comes from. Its path from A is then shorter again, by $d\sin\theta$. The waves of all the lines add up when the whole lead is a whole number $m$ of wavelengths:
$$ d\,(\sin\alpha + \sin\theta) = m\lambda . $$ {#eq:spc-lab-oblique}
An angle $\theta$ on the other side of the normal counts as negative. For $\alpha = 0$ this is @eq:spc-grating.
:::

The slant changes this. In the first order, the wavelength $\lambda = d\sin\alpha$ now leaves along the normal. For $\alpha = \qty{45}{°}$ this is $\qty{523.3}{nm}$, a green, and its neighbours leave at small angles. By @eq:spc-lab-oblique the violet line of mercury at $\qty{404.7}{nm}$ leaves at $\theta = \qty{-9.2}{°}$, the green line at $\qty{1.8}{°}$ and red light of $\qty{700}{nm}$ at $\qty{13.8}{°}$. The model phone of the lab of Chapter 6 takes in $\qty{33.7}{°}$ on each side of its axis. So the whole visible spectrum fits across the middle of its photo. In the zero order, $m = 0$, the light goes straight on through the DVD at $\theta = -\alpha$.

::: figure fig:spc-lab-setup {fig=a1-05-lab-setup width=0.9}
The DVD spectroscope seen from above, a sketch not to scale. The light of the slit comes down the tube and meets the piece of DVD at $\alpha = \qty{45}{°}$ to its normal. The first order leaves at $\theta$, @eq:spc-lab-oblique, drawn at the true angles from $\qty{405}{nm}$ to $\qty{700}{nm}$, into the camera of the phone, which looks along the normal. The zero order misses the phone.
:::

Can another order spoil the photo? The slant also makes room for a second order, where $d\,(\sin\alpha + \sin\theta) = 2\lambda$. Since $\sin\theta$ is at most 1, it exists only for wavelengths below $d\,(\sin\alpha + 1)/2 = \qty{631.6}{nm}$. Inside the photo it holds only violet and blue light below $\qty{466.9}{nm}$, and that falls beyond the red end of the first order. The zero order, at $\qty{-45}{°}$, misses the photo, so no two orders overlap in it.

## From pixels to wavelengths

The photo records directions, not wavelengths, so we need the link between the two. As in the lab of Chapter 6, light at the angle $\theta$ from the axis of the camera lands at the pixel
$$ x = x_0 + f\tan\theta , $$ {#eq:spc-lab-pixel}
counted along a row of the photo, where $x_0$ is the pixel of the axis and $f$ the focal length of the camera in pixels. Near the middle of the photo $\theta$ is small, so $\sin\theta$ is close to $\tan\theta$. Then the first order of @eq:spc-lab-oblique becomes a straight line, $\lambda \approx d\sin\alpha + (d/f)(x - x_0)$.

The slope $d/f$ is the step in wavelength from one pixel to the next. For the DVD and the model phone, with $f = 3000$ pixels, it is $\qty{0.2467}{nm}$ per pixel, and $\qty{400}{nm}$ to $\qty{700}{nm}$ cover 1245 pixels. But the steps are not all equal: farther out they shrink. A small turn by the angle $\Delta\theta$ moves a line by $f\,\Delta\theta/\cos^2\theta$ pixels and its wavelength by $d\cos\theta\,\Delta\theta$. So one pixel covers $(d/f)\cos^3\theta$. At $\qty{700}{nm}$, where $\theta = \qty{13.8}{°}$, that is $\qty{0.2259}{nm}$, 8 percent less than in the middle.

So a straight line through the lines of mercury is a model of the calibration, not an exact law. In the model of this lab it is good to about $\qty{0.5}{nm}$ between $\qty{405}{nm}$ and $\qty{579}{nm}$, and worse beyond them. But it has one gain: you need not know $d$, $\alpha$, $f$ or $x_0$, because the lines of mercury fix the line.

How close can two lines be and still show as two? Each line in the photo is an image of the slit (@sec:spc-prism-grating). A slit $\qty{0.3}{mm}$ wide and $\qty{15}{cm}$ from the DVD spans $\qty{0.002}{rad}$. For one wavelength, @eq:spc-lab-oblique turns a small change of $\alpha$ into a change of $\theta$ smaller by the factor $\cos\alpha/\cos\theta$. So near the middle the image is 4.2 pixels wide, about $\qty{1.0}{nm}$. The yellow pair of mercury, $\qty{2.11}{nm}$ apart, lies 8.6 pixels apart and shows as two lines. But the D lines of sodium, $\qty{0.60}{nm}$ apart, lie only 2.5 pixels apart and merge into one. This resolution of about $\qty{1}{nm}$ agrees with the spectrometer of Q1.

::: example ex:spc-lab-sodium (A sodium lamp from two lines)
A first photo shows the violet line of mercury, $\qty{404.6565}{nm}$ in air, at pixel 1512 and the green line, $\qty{546.0750}{nm}$, at pixel 2091 [@kramida2026]. A low-pressure sodium street lamp gives one yellow line at pixel 2268. Each pixel is read to 1 pixel. Take the calibration as straight. What is the wavelength of the yellow line?

The step in wavelength for each pixel is
$$ k = \frac{\qty{546.0750}{nm} - \qty{404.6565}{nm}}{2091 - 1512} = \frac{\qty{141.4185}{nm}}{579} = \qty{0.244246}{nm} $$
per pixel, and the yellow line lies $2268 - 1512 = 756$ pixels beyond the violet one:
$$ \lambda = \qty{404.6565}{nm} + \qty{0.244246}{nm} \times 756 = \qty{589.31}{nm} . $$
An error of one pixel in the reading of the yellow line moves $\lambda$ by $k = \qty{0.244}{nm}$. In the violet line it moves $\lambda$ by $k \times (2268 - 2091)/579 = \qty{0.075}{nm}$, and in the green line by $k \times 756/579 = \qty{0.319}{nm}$. These errors are independent, so they add in quadrature to $\qty{0.41}{nm}$, and $\lambda = \qty{589.31}{nm} \pm \qty{0.41}{nm}$.

NIST gives the D lines of sodium at $\qty{588.995}{nm}$ and $\qty{589.592}{nm}$ in air [@kramida2026]. The result lies between them, within its uncertainty of both. The spectroscope shows one line, because the two are closer than its resolution of about $\qty{1}{nm}$.
:::

## The lab

::: lab lab:spc-dvd-spectroscope (A DVD spectroscope) {kind=home kit=phone}
*Goal.* Build a spectroscope from a box, a piece of a DVD and a phone, and calibrate its pixels on five lines of mercury. Then measure the lines of a sodium street lamp, the blue peak of a white LED and the dark lines of the sky.

*Kit.* A phone. A recordable DVD that you no longer need, or a transmission grating of 500 or 1000 lines per millimetre. A box or a tube about $\qty{15}{cm}$ long, black card, a craft knife, scissors, tape and a set square of $\qty{45}{°}$. A compact fluorescent lamp or a fluorescent tube in its fitting. A white LED lamp, a sodium street lamp and a blue sky. A photo editor that shows the position of the pointer in pixels.

*Set-up.*

1. Make a clear grating about $\qty{2}{cm}$ across from the DVD as Q1 does: split the two layers of plastic and lift the film of dye or metal off with tape (@lab:cri-phone-spectrometer).
2. Cut one end of the box at $\qty{45}{°}$ to its length, with the set square. Tape the grating over a hole in this slanted end, with its tracks parallel to the slit. The tracks run along the circles of the disc.
3. At the other end, tape two pieces of black card over a hole, with straight edges about $\qty{0.3}{mm}$ apart, three sheets of paper thick. This is the slit, $\qty{15}{cm}$ from the grating.
4. Hold the camera of the phone flat against the grating, so that it looks along the normal of the DVD, @fig:spc-lab-setup, and tape the phone to the box so that it cannot move between photos.
5. Turn off the flash and HDR, set the zoom to 1×, and lock the focus and the exposure, on most phones by touching and holding the screen.

*Steps.*

1. Hold the slit about $\qty{0.5}{m}$ from the fluorescent lamp. The spectrum lies across the middle of the photo: a band of colour with a faint violet line, a blue line, a bright green line and a close yellow pair, @fig:spc-lab-mercury. Take three photos.
2. Choose one row of pixels through the middle of the lines, and read the pixel of the top of each line. Use the same row in every photo.
3. Without moving the phone on the box, photograph a sodium street lamp at night from the pavement, a white LED lamp, and the blue sky well away from the Sun.
4. Photograph the fluorescent lamp again at the end. If its lines moved by more than a pixel, the phone moved, and the calibration of step 2 no longer holds.

*Analysis.*

1. Find the mean pixel $\bar{x}$ and the mean wavelength $\bar{\lambda}$ of the five lines of mercury, and fit the straight line
$$ \lambda = \bar{\lambda} + k\,(x - \bar{x}) , $$ {#eq:spc-lab-line}
by least squares, with a spreadsheet or a calculator. The residuals are the wavelengths less the line. Their standard deviation $s$ is the square root of the sum of their squares over $5 - 2 = 3$, since the line has two parameters. The slope has the uncertainty $\sigma_k = s/\sqrt{\sum (x - \bar{x})^2}$, summed over the five lines.
2. A line at the pixel $x$, read with the error $\sigma_x$, then has the uncertainty $\sigma_\lambda$ with
$$ \sigma_\lambda^2 = \frac{s^2}{5} + (x - \bar{x})^2\,\sigma_k^2 + k^2\sigma_x^2 . $$ {#eq:spc-lab-sigma}
The first term is the uncertainty of the line at its mean point, the second that of its slope, the third that of the reading. @eq:spc-lab-sigma holds when the five readings have independent errors of the same size and the calibration is straight. Written about the mean, $\bar{\lambda}$ and $k$ are uncorrelated, so it needs no covariance term.
3. Compare the wavelengths with those of NIST, in air, and say whether each agrees within its uncertainty.

*A sample record.* The readings below are simulated, not measured. They come from a model DVD with $d = \qty{740}{nm}$ at $\alpha = \qty{45}{°}$ in front of the model phone. The lines in the photo are 4 pixels wide, and each reading has a random error of 1 pixel. Your phone and your box differ, so your numbers will too.

| line of mercury, in air (nm) | 404.6565 | 435.8335 | 546.0750 | 576.9610 | 579.0670 |
| --- | --- | --- | --- | --- | --- |
| pixel $x$ | 1512 | 1643 | 2091 | 2220 | 2228 |
| residual (nm) | 0.32 | $-0.48$ | 0.40 | $-0.20$ | $-0.04$ |

::: figure fig:spc-lab-mercury {fig=a1-05-lab-mercury width=1}
A simulated row of the photo of a fluorescent lamp, not a measurement: the brightness against the pixel $x$, with the row as a strip of colour above it. The five lines of mercury carry their wavelengths in air in nanometres [@kramida2026] and their pixels in the sample record. The broader peaks come from the phosphor of the lamp, as in Q1.
:::

The fit gives $\bar{x} = 1938.8$, $\bar{\lambda} = \qty{508.519}{nm}$ and $k = \qty{0.24410}{nm}$ per pixel, @fig:spc-lab-fit. The five residuals have squares that add up to $\qty{0.538}{nm^2}$, so $s = \sqrt{\qty{0.538}{nm^2}/3} = \qty{0.423}{nm}$, and $s/\sqrt{5} = \qty{0.189}{nm}$. With $\sum (x - \bar{x})^2 = 455531$, $\sigma_k = 0.423/675 = \qty{0.000627}{nm}$ per pixel.

::: figure fig:spc-lab-fit {fig=a1-05-lab-fit width=1}
The calibration of the sample record, from simulated readings. (a) The wavelengths of the five lines of mercury against their pixels, with the line of @eq:spc-lab-line through the mean point (open circle). (b) The residuals, each with a bar of $k$ times the reading error of 1 pixel, and dashed lines at $\pm s = \pm\qty{0.42}{nm}$.
:::

The low-pressure sodium lamp gives one line at pixel 2268, $329.2$ pixels beyond $\bar{x}$. By @eq:spc-lab-line it lies at $\qty{508.519}{nm} + \qty{0.24410}{nm} \times 329.2 = \qty{588.88}{nm}$. By @eq:spc-lab-sigma, with $\sigma_x = 1$ pixel,
$$ \sigma_\lambda^2 = (\qty{0.189}{nm})^2 + (329.2 \times \qty{0.000627}{nm})^2 + (\qty{0.244}{nm})^2 = \qty{0.138}{nm^2} , $$
so $\lambda = \qty{588.88}{nm} \pm \qty{0.37}{nm}$. It agrees with D2 at $\qty{588.995}{nm}$, and the two D lines merge into it. The line is written about its mean point to avoid a covariance term. Written with its intercept at pixel 0, the same line has an intercept 1939 pixels from the data. That intercept is correlated with the slope, with the coefficient $-0.988$, so the covariance term is needed. Without it, the uncertainty from the fit at the sodium line would come out as $\qty{1.88}{nm}$ instead of $\qty{0.28}{nm}$.

The other lights of the sample record, with the uncertainty of @eq:spc-lab-sigma:

| light | pixel $x$ | $\lambda$ (nm) | compare with (nm) | difference (nm) |
| --- | --- | --- | --- | --- |
| white LED, blue peak | 1710 | $452.67 \pm 0.34$ | $452.2 \pm 0.6$, Q1 | $+0.5$ |
| sky, F | 1850 | $486.84 \pm 0.31$ | 486.135, H$\beta$ | $+0.71$ |
| sky, b | 1974 | $517.11 \pm 0.31$ | 517.268, b2 of magnesium | $-0.16$ |
| sky, D | 2268 | $588.88 \pm 0.37$ | 588.995, D2 of sodium | $-0.12$ |
| sky, C | 2549 | $657.47 \pm 0.49$ | 656.279, H$\alpha$ | $+1.19$ |

The blue peak of the LED agrees with Q1, and the dips b and D agree with NIST [@kramida2026]. But F and C lie 2.3 and 2.4 standard deviations high. Why? The calibration bends, and the straight line does not. In the model of this lab the straight line reads $\qty{0.51}{nm}$ long at $\qty{486}{nm}$, and $\qty{1.32}{nm}$ long at $\qty{656}{nm}$, beyond the last line of mercury. Less the bend, F and C differ by $\qty{0.20}{nm}$ and $\qty{-0.14}{nm}$, and they agree.

The spectra of the lamps show how each one makes its light, @fig:spc-lab-lamps. A low-pressure sodium lamp looks a pure yellow, because nearly all its light is in the D lines. A high-pressure sodium lamp is different: it gives a broad band with a dark gap at $\qty{589}{nm}$. The pressure widens the D lines, and the cooler sodium near the lamp wall then absorbs their middle, by the third of Kirchhoff's laws (@sec:spc-lines). Most of the light leaves in the red wing [@nijdam2022]. The white LED gives a narrow blue peak from its chip and a broad band from its phosphor. A street lamp of white LEDs gives the same spectrum, with no sodium line.

::: figure fig:spc-lab-lamps {fig=a1-05-lab-lamps width=1}
Simulated spectra as the model phone records them, not measurements, each scaled to its own top. (a) A low-pressure sodium lamp with one line at $\qty{589}{nm}$, and a model of a high-pressure lamp [@nijdam2022], dashed. (b) A white LED. (c) The blue sky: the atlas of the Sun [@kurucz2005] times a blackbody at $\qty{5772}{K}$ and $\lambda^{-4}$ for the scattering by the air, smoothed to $\qty{1}{nm}$, with the dips F, b, D and C.
:::

*Your record.* Make the same tables from your photos. Give the pixels of the lines of mercury, and the fit with $\bar{x}$, $\bar{\lambda}$, $k$, $s$ and $\sigma_k$. Give the wavelength of each light with its uncertainty and the value you compare it with.

*What the method cannot do.* A line is about $\qty{1}{nm}$ wide, so the spectroscope cannot split the D lines or measure the Doppler shift of a star (@exr:spc-lab-doppler). The straight line bends away from the true calibration by about $\qty{0.5}{nm}$ between the lines of mercury, and by more beyond them. To do better, fit @eq:spc-lab-oblique and @eq:spc-lab-pixel with $\alpha$, $f$ and $x_0$ as unknowns. The camera adds its own response, which shifts the peak of a broad band but not the centre of a narrow line. The sky shows only the strongest dark lines of the Sun, and not the bands A and B of the oxygen of the air. These lie at the red end, where the camera records little (@sec:spc-sun-lines).

::: safety
Never point the spectroscope or the phone at the Sun, and never look at the Sun through it. Point it at the blue sky well away from the Sun. Use the fluorescent lamp only in its fitting, and do not open or break it, because it holds a small amount of mercury. If a lamp breaks, open a window and leave the room for 15 minutes. Collect the pieces with stiff card and tape, not with a vacuum cleaner. The edges of the cut DVD are sharp: cut it on a board, away from your hand. At night, read the street lamp from the pavement, away from traffic, and go with another person.
:::
:::

::: check chk:spc-lab
1. Why does the green line of mercury fall near the middle of the photo here, while the camera of Q1 must turn by $\qty{50}{°}$?
2. In the sample record, a line lies at pixel 2400. What is its wavelength and its uncertainty?
3. Two lines lie $\qty{0.4}{nm}$ apart. Does the DVD spectroscope show them as two lines?
:::
