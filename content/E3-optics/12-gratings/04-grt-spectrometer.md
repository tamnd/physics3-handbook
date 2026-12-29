---
title: The spectrometer
---

A grating spreads the colours, but a spread of colours is not yet a measurement. A spectrometer adds a slit in front of the grating and a camera behind it. Each line of the light then becomes a narrow image on a row of pixels. This section follows the light through the three parts. It finds three widths that blur a line, from the slit, from the pupil of the camera and from the pixels. Then it turns pixels into wavelengths by calibration on lines of known wavelength.

## Slit, grating and camera

The grating equation links one direction in to one direction out, for each wavelength (@eq:grt-equation). A lamp sends its light in every direction, so the light must first be sorted by its direction. A spectrometer does this with a narrow slit, parallel to the lines of the grating (@fig:grt-spectrometer). The slit stands in the focal plane of a lens, the collimator. Each point of the slit then sends a parallel beam onto the grating. Behind the grating a camera lens brings each direction to one place on its sensor. So each wavelength makes its own image of the slit, and these images are the lines of the spectrum.

::: figure fig:grt-spectrometer {fig=e3-12-spectrometer width=1 interactive=grt-spectrometer}
Two grating spectrometers seen from above, sketches not to scale. (a) A slit in the focal plane of a collimator, a transmission grating, and a camera lens with a sensor in its focal plane. Two wavelengths make two images of the slit. (b) A camera close to a grating that parallel light from a collimator meets square on. The light leaves at $\theta_m$. Its pupil of diameter $D$ takes in light from a strip $W = D/\cos\theta_m$ of the grating. In the moving figure, turn the camera and widen the slit, and watch the lines cross the sensor and the D lines merge. It offers four gratings and four lamps.
:::

Could a phone do without the collimator? Let the slit stand at the distance $L$ from the grating, with nothing between them. Each point of the slit then sends a diverging beam, and the grating changes how fast it diverges.

::: derivation der:grt-virtual-source (Where a diffracted beam seems to come from)
Keep the wavelength fixed, and let the direction in change by a small angle $\Delta\theta_\mathrm{i}$. The left side of @eq:grt-equation must stay equal to $m\lambda$, so $d\cos\theta_m\,\Delta\theta_m = d\cos\theta_\mathrm{i}\,\Delta\theta_\mathrm{i}$. The direction out therefore changes by
$$ \Delta\theta_m = \frac{\cos\theta_\mathrm{i}}{\cos\theta_m}\,\Delta\theta_\mathrm{i} . $$ {#eq:grt-slit-angle}
Now take two rays from one point of the slit, which meet the grating a small distance $\Delta x$ apart. Across the beam they lie $\Delta x\cos\theta_\mathrm{i}$ apart, so their directions differ by $\Delta\theta_\mathrm{i} = \Delta x\cos\theta_\mathrm{i}/L$. After the grating they lie $\Delta x\cos\theta_m$ apart across the beam. Traced back, they meet at the distance $L_\mathrm{a} = \Delta x\cos\theta_m/\Delta\theta_m$ from the grating. Put in $\Delta\theta_m$ and $\Delta\theta_\mathrm{i}$:
$$ L_\mathrm{a} = L\,\frac{\cos^2\theta_m}{\cos^2\theta_\mathrm{i}} . $$ {#eq:grt-virtual-source}
:::

So the camera sees each colour come from its own distance. Take a DVD lit square on and a slit at $L = \qty{297}{mm}$. The D lines, at $52.8^\circ$, then seem to come from \qty{109}{mm}. The blue line of mercury at \qty{436}{nm} seems to come from \qty{194}{mm}, and red light of \qty{700}{nm} from \qty{31}{mm}. A camera focuses on one distance at a time. For the phone of Chapter 4, an error of one dioptre in the focus blurs a line over $\qty{2.36}{mm} \times \qty{1}{m^{-1}} = \qty{2.36e-3}{rad}$, or 7 pixels. Set its lens \qty{1}{cm} from the DVD and focus it on the D lines. It then blurs the line at \qty{436}{nm} over 25 pixels and H$\alpha$ at \qty{656}{nm} over 37.

The collimator cures this. With the slit in its focal plane, $L$ is infinite, and by @eq:grt-virtual-source so is $L_\mathrm{a}$ for every colour. A camera focused at infinity then draws every line sharp.

The spectroscope of A1 has no collimator, and it does not need one (@sec:spc-dvd-lab). Its light meets the DVD at $45^\circ$, so $\cos^2\theta_\mathrm{i} = 1/2$ and $L_\mathrm{a} = 2L\cos^2\theta_m$. Its camera looks near the normal, where the lines leave between $-9.2^\circ$ and $13.8^\circ$. With $L = \qty{150}{mm}$, $L_\mathrm{a}$ stays between 283 and \qty{300}{mm} for all colours, so one focus serves them all.

In both instruments only one thing about the slit matters: the angle that its width $w$ spans as seen from the grating. With a collimator of focal length $f_\mathrm{c}$ it is $w/f_\mathrm{c}$, and without one it is $w/L$.

## The width set by the slit

Why not open the slit wide and let in more light? Each point of the slit sends its light onto the grating from its own direction. The grating turns each of these directions into a direction out, so each point of the slit makes its own image of the line. A wide slit therefore draws a wide line.

::: derivation der:grt-slit-image (The image of the slit)
From one edge of the slit to the other, the direction in changes by $\Delta\theta_\mathrm{i} = w/f_\mathrm{c}$. By @eq:grt-slit-angle the image of the slit spans the angle $\Delta\theta_m = (\cos\theta_\mathrm{i}/\cos\theta_m)\,w/f_\mathrm{c}$. Now keep the direction in fixed and change the wavelength instead. By @eq:grt-dispersion, the order turns by $\Delta\theta_m$ when the wavelength changes by $(d\cos\theta_m/m)\,\Delta\theta_m$. Put in $\Delta\theta_m$, and $\cos\theta_m$ cancels. The image of the slit covers the range of wavelengths
$$ \Delta\lambda_\mathrm{s} = \frac{d\cos\theta_\mathrm{i}}{m}\,\frac{w}{f_\mathrm{c}} , $$ {#eq:grt-slit-width}
for a slit of width $w$ in the focal plane of a collimator of focal length $f_\mathrm{c}$. Without a collimator, $L$ takes the place of $f_\mathrm{c}$.
:::

Two lines closer than $\Delta\lambda_\mathrm{s}$ give images of the slit that overlap, and they merge into one. The angle out has dropped from @eq:grt-slit-width. So turning the camera does not change the width of a line in nanometres. It changes only how many pixels that width covers.

The spectroscope of A1 has a slit \qty{0.3}{mm} wide at \qty{150}{mm} from the DVD, and the light meets the DVD at $\theta_\mathrm{i} = 45^\circ$ (@sec:spc-dvd-lab). By @eq:grt-slit-width with $L$ in place of $f_\mathrm{c}$, its lines are $\qty{740}{nm} \times 0.707 \times 0.3/150 = \qty{1.05}{nm}$ wide. This is the width of about \qty{1}{nm} that A1 found, and it is why that spectroscope cannot split the D lines. A lens of $+3$ dioptres from cheap reading glasses makes a collimator with $f_\mathrm{c} = \qty{333}{mm}$. A slit \qty{0.1}{mm} wide in its focal plane, with the light square on, gives $\qty{740}{nm} \times 0.1/333 = \qty{0.222}{nm}$. That is well below the \qty{0.597}{nm} between the D lines.

A narrower slit lets in less light, in proportion to its width. Below some width it also stops helping, because another width then takes over. That width comes from the camera.

## Pupil and pixels

The camera adds two more widths. The first comes from its pupil, the opening of diameter $D$ that admits the light. The camera sits close to the grating. Light that leaves the grating at $\theta_m$ and enters the pupil then comes from a strip of the grating $W = D/\cos\theta_m$ wide. Only the $N = W/d$ lines of that strip take part. So by @eq:grt-resolving the camera sees the resolving power
$$ \mathcal{R} = \frac{mD}{d\cos\theta_m} . $$ {#eq:grt-pupil-r}
The phone camera of Chapter 4 has $f = \qty{4.25}{mm}$ at f/1.8, so $D = \qty{2.36}{mm}$ (@sec:opi-camera). On a DVD, with the light square on, the D lines leave at $\theta_1 = 52.8^\circ$. The pupil then sees $W = \qty{3.90}{mm}$ of the DVD, about 5270 lines, and $\delta\lambda = \lambda/\mathcal{R} = \qty{0.112}{nm}$. The D lines need only 987 lines, or \qty{0.73}{mm} of the DVD, and the pupil sees five times as much.

The same width follows from the diffraction of the pupil itself. A pupil of diameter $D$ blurs each direction by about $\lambda/D$ (@sec:opi-resolution). By @eq:grt-dispersion that blur is a range of wavelengths $(d\cos\theta_m/m)(\lambda/D)$, which is $\lambda/\mathcal{R}$ of @eq:grt-pupil-r. The two pictures describe one effect. The grating limits the light to a strip of width $W$, and the pupil is that strip seen along the beam.

The second width comes from the pixels. A pixel of size $p$ behind a lens of focal length $f$ spans the angle $p/f$ near the middle of the photo. By @eq:grt-dispersion one pixel then covers
$$ \delta\lambda_\mathrm{px} = \frac{d\cos\theta_m}{m}\,\frac{p}{f} . $$ {#eq:grt-pixel}
Two lines show as two only if a darker pixel lies between their tops. So their tops must lie at least two pixels apart, and better three or four. This is the rule of sampling of Chapter 11, two pixels for each period (@sec:fop-imaging).

Unlike the slit width, @eq:grt-pixel holds $\cos\theta_m$. So a camera that looks at a steep order spreads each nanometre over more pixels. The spectroscope of A1 looks along the normal of the DVD, where $\cos\theta_m$ is close to 1. A camera turned to the first order of a DVD lit square on gains the factor $1/\cos 52.8^\circ = 1.65$.

::: example ex:grt-phone-dispersion (A phone spectrometer in nanometres per pixel)
Light falls square onto a DVD, with $d = \qty{740}{nm}$. A phone camera with $f = \qty{4.25}{mm}$, f/1.8 and pixels \qty{1.41}{\micro m} apart looks at the first order of the D lines. Find the step in wavelength from one pixel to the next, and how many pixels apart the two D lines lie. Compare the widths that the slit, \qty{0.1}{mm} wide in the focal plane of a collimator of \qty{333}{mm}, and the pupil add.

*Estimate.* The lens spans about 3000 pixels for each radian. The order lies near $53^\circ$, where the dispersion is about $1/(\qty{740}{nm} \times 0.6) = \qty{0.0022}{rad/nm}$. That makes about 7 pixels for each nanometre.

*Solution.* The mean of the D lines is \qty{589.29}{nm}, so $\sin\theta_1 = 589.29/740 = 0.79634$, $\theta_1 = 52.78^\circ$ and $\cos\theta_1 = 0.6048$. The lens has $f/p = \qty{4.25}{mm}/\qty{1.41}{\micro m} = 3014$ pixels. By @eq:grt-pixel,
$$ \delta\lambda_\mathrm{px} = \frac{\qty{740}{nm} \times 0.6048}{3014} = \qty{0.1485}{nm} . $$
The D lines, \qty{0.597}{nm} apart, lie $0.597/0.1485 = 4.0$ pixels apart. The slit adds $\qty{0.222}{nm}$, or 1.5 pixels, and the pupil \qty{0.112}{nm}, or 0.75 pixels.

*Check.* The two lines leave at $\arcsin(588.995/740) = 52.7465^\circ$ and $\arcsin(589.592/740) = 52.8229^\circ$. They differ by $0.0764^\circ$, or $\qty{1.334e-3}{rad}$, and $3014 \times \qty{1.334e-3}{rad} = 4.0$ pixels.
:::

Each line in the photo is then less than two pixels wide at half its height, and the two tops lie four pixels apart. So a dark pixel lies between them, and the D lines show as two. In the spectroscope of A1 they lie only about 2.5 pixels apart, inside lines about 4 pixels wide.

## Calibration

The photo gives pixels, but we want wavelengths. The link between the two needs four numbers: $d$, the angle of the camera, its focal length in pixels and the pixel of its axis. None of these is known well. The tracks of a DVD may differ from \qty{740}{nm} by \qty{30}{nm} [@ecma267], and the phone is turned by hand. So we fix the link by **spectrometer calibration**: we photograph lines whose wavelengths are known and fit the link to them. A fluorescent lamp gives five sharp lines of mercury, from \qty{404.66}{nm} to \qty{579.07}{nm} in air [@kramida2026].

A1 fitted a straight line, $\lambda = \bar{\lambda} + k(x - \bar{x})$, for a camera that looks along the normal (@eq:spc-lab-line). For a camera turned to a steep order this is not good enough. Let the axis of the camera point at the angle $\theta_\mathrm{c}$ from the normal of the grating. A pixel at $x$, counted along a row, then sees the direction $\theta = \theta_\mathrm{c} + \psi$. Here $\tan\psi = (x - x_0)/f$, where $x_0$ is the pixel of the axis and $f$ the focal length in pixels. Both the factor $\cos\theta$ of @eq:grt-pixel and the slope of $\tan\psi$ change across the photo. With the camera at $50^\circ$, a straight line through the five lines of mercury misses them by up to \qty{2.3}{nm}.

::: derivation der:grt-calibration (A calibration that is linear in its unknowns)
With the light square on, the first order of @eq:grt-equation reads $\lambda = d\sin\theta$. Put in $\theta = \theta_\mathrm{c} + \psi$ and expand the sine of a sum:
$$ \lambda = (d\sin\theta_\mathrm{c})\cos\psi + (d\cos\theta_\mathrm{c})\sin\psi . $$ {#eq:grt-calibration}
For each line, $\psi$ follows from its pixel with $\tan\psi = (x - x_0)/f$. Take $x_0$ as the middle of the row and $f$ from the focal length and the pixel size. The two unknowns $d\sin\theta_\mathrm{c}$ and $d\cos\theta_\mathrm{c}$ then enter as the coefficients of $\cos\psi$ and $\sin\psi$. So a least-squares fit with these two columns finds them, as a fit of a straight line does.
:::

The fit returns more than a calibration. The root of the sum of the squares of the two coefficients is $d$, and their ratio gives $\tan\theta_\mathrm{c}$. So the lines of mercury also measure the track spacing of the DVD, as the laser did in @sec:grt-cd-dvd. The result is good to about one percent if $f$ is right.

How much do the guesses for $x_0$ and $f$ matter? A shift of $x_0$ adds nearly the same angle to every $\psi$, and the fit takes it up as a change of $\theta_\mathrm{c}$. An error of $f$ stretches the scale a little, and the fit takes up most of it as changes of $d$ and $\theta_\mathrm{c}$. In a model of the lab, an error of 3 percent in $f$ leaves the five lines within \qty{0.14}{nm} of the fit. It reads the D lines within \qty{0.18}{nm}. A tilt of $2^\circ$ in the light, which should fall square on, does about as much harm (@fig:grt-calibration). It leaves \qty{0.16}{nm} at the lines of mercury and \qty{0.20}{nm} at the D lines. Beyond the last line of mercury the errors grow, up to \qty{1.6}{nm} at \qty{656}{nm}. So a line far outside the calibration needs another known line near it.

::: figure fig:grt-calibration {fig=e3-12-calibration width=1}
The calibration of a phone spectrometer, computed for a DVD lit square on and a camera turned by $50^\circ$. (a) The wavelength against the pixel: the five lines of mercury [@kramida2026], the curve of @eq:grt-calibration, and the best straight line, dashed. (b) The residuals of the two fits at the five lines. The straight line misses by up to \qty{2.3}{nm}. @eq:grt-calibration fits within \qty{0.14}{nm} even with $f$ wrong by 3 percent.
:::

::: check chk:grt-spectrometer
1. A slit \qty{0.2}{mm} wide stands in the focal plane of a collimator of \qty{200}{mm}, in front of a DVD lit square on. Find the width of its lines in the first order, in nanometres.
2. Why does the angle at which the camera looks not change the width of a line in nanometres, though it changes its width in pixels?
3. A phone camera at f/2.2 has $f = \qty{4.0}{mm}$. How many lines of a DVD does its pupil see in the first order at $52.8^\circ$?
4. Why does @eq:grt-calibration need two known lines at least, and why is it better to use five?
:::
