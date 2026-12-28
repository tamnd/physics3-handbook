---
title: "Lab: a DVD spectrometer"
---

Can a piece of a DVD and a phone split the D lines after all? @sec:grt-spectrometer says yes, if the slit is narrow, the light is made parallel, and the camera looks at a steep order. This lab builds such a spectrometer. It differs from the spectroscope of A1 in four ways (@sec:spc-dvd-lab). A lens of reading glasses makes the light parallel, so that all colours are sharp at once. The slit is three times narrower. The light meets the DVD square on, and the phone turns to catch the first order. The calibration uses @eq:grt-calibration instead of a straight line.

## The design

The numbers of @ex:grt-phone-dispersion set the design. The collimator is one lens of cheap reading glasses of $+3$ dioptres, with $f_\mathrm{c} = \qty{333}{mm}$. It stands right in front of the DVD, with the slit in its focal plane. A slit \qty{0.1}{mm} wide then gives lines $\qty{740}{nm} \times 0.1/333 = \qty{0.222}{nm}$ wide by @eq:grt-slit-width. Glasses labelled $+2.75$ to $+3.25$ dioptres give 0.20 to \qty{0.24}{nm}, which is as good. The focal length need not be known, since the slit is set by sliding it until the lines are sharp.

The slit sits at the end of a tube of black card that slides inside a second tube. Each is rolled from the long side of a sheet of A4, so each is \qty{297}{mm} long. Together they set the slit anywhere from about 300 to \qty{550}{mm} from the lens. How exactly must the slit sit? A slit \qty{5}{mm} off the focal plane sends beams that seem to come from, or go to, a point $f_\mathrm{c}^2/\qty{5}{mm} = \qty{22}{m}$ away. By @eq:grt-virtual-source that point lies \qty{8}{m} away for the D lines. The camera, focused at infinity, then blurs them by less than one pixel. A single lens has one more flaw: its focal length depends on the colour. For a plastic lens set on the D lines, the focal plane lies about \qty{9}{mm} nearer for \qty{405}{nm} and \qty{2}{mm} farther for \qty{656}{nm}. By the same reckoning these lines blur by 0.9 and 0.5 pixels, so every line stays sharp to within one pixel.

The camera looks at $\theta_\mathrm{c} = 50^\circ$ from the normal of the DVD. The phone of Chapter 4 takes in $33.8^\circ$ on each side of its axis, so the photo spans the directions from $16^\circ$ to $84^\circ$. The first order of the DVD runs from $32.7^\circ$ at \qty{400}{nm} to $71.1^\circ$ at \qty{700}{nm}, so the whole visible spectrum fits in one photo. The D lines fall at $52.8^\circ$, near its middle.

No other order spoils the photo. With the light square on, the second order needs $\lambda \le d/2 = \qty{370}{nm}$, in the ultraviolet. The zero order goes straight on along the tube, $50^\circ$ from the axis of the camera and outside its field. Near the D lines one pixel covers \qty{0.15}{nm}, and the two lines lie 4 pixels apart.

::: figure fig:grt-lab-setup {fig=e3-12-lab-setup width=1}
The DVD spectrometer of the lab seen from above, to scale except the slit. The slit, \qty{0.1}{mm} wide, closes the far end of the inner tube, which slides in the outer one. The lens of reading glasses and the piece of DVD close the near end of the outer tube. The slit lies in the focal plane of the lens, \qty{333}{mm} away. The phone rests on the end of the tube, turned by $50^\circ$ from the axis of the tubes. Its lens is 1 to \qty{1.5}{cm} from the DVD. The inset shows this end four times larger. The first order fans out from $32.7^\circ$ at \qty{400}{nm} to $71.1^\circ$ at \qty{700}{nm}, inside the field of the camera, shaded.
:::

The collimator lights the DVD through a mask with a hole \qty{2.5}{cm} across. The pupil, \qty{2.36}{mm} across, sees \qty{3.9}{mm} of the DVD in the first order (@sec:grt-spectrometer). That is about 5300 lines, more than five times the 987 that the D lines need. So the grating is not the limit, and the slit is. Each colour reaches the pupil from its own strip of the DVD. Let the lens of the phone be 1 to \qty{1.5}{cm} from the DVD. The strips from \qty{405}{nm} to \qty{656}{nm} then lie within about \qty{10}{mm} of the point at which the camera aims. So they all pass through the hole. Even at \qty{1.5}{cm} it passes every colour up to about \qty{670}{nm}.

## Which sodium light?

The lab needs light with the D lines in it. Three sources are safe at home. The first is sunlight, scattered by a white sheet of paper in sunshine. Its dark D lines lie at the same wavelengths as the bright lines of a lamp (@sec:grt-lines). Through this spectrometer they dip to about 0.71 and 0.76 of the band around them. The second is a low-pressure sodium street lamp, if one still burns near you: deep yellow, almost without other colours. A high-pressure lamp, golden white, shows a broad band and no doublet. The third is a pinch of table salt in a gas flame. An adult should do this as a demonstration only, with the salt on a wet wooden stick held in the flame.

## The lab

::: lab lab:grt-dvd-spectrometer (A DVD spectrometer that splits the D lines) {kind=home kit=phone}
*Goal.* Build a spectrometer from a DVD, a lens of reading glasses, two tubes of black card and a phone. Calibrate it on five lines of mercury, measure the track spacing of the DVD, and split the D lines of sodium in sunlight.

*Kit.* A phone whose photo app shows the focal length of its lens. A recordable DVD that you no longer need. Cheap reading glasses of $+3$ dioptres; $+2.75$ to $+3.25$ will do. Two sheets of black A4 card, a scrap of card, black tape and scissors. Two new single-edged razor blades with a metal back, and a strip of printer paper. A protractor. A compact fluorescent lamp or a fluorescent tube in its fitting. A sheet of white paper in sunshine. A photo editor that shows the position of the pointer in pixels, and a spreadsheet.

*Set-up.*

1. Make a clear grating about \qty{4}{cm} across from the DVD, as in A1. Split the two layers of plastic and lift the film of dye or metal off with tape (@lab:spc-dvd-spectroscope). Mark on it the direction of the tracks, which run along the circles of the disc.
2. Take one lens out of the glasses. Roll one sheet of card along its long side into a tube that fits the lens snugly, and tape it. Push the lens into one end of this outer tube and tape it there. Close the end in front of the lens with card that has a round hole \qty{2.5}{cm} across in its middle.
3. Roll the second sheet along its long side into a tube that slides snugly inside the first. Close one end of this inner tube with card that has a hole \qty{1}{cm} across.
4. Make the slit across this hole. Hold the razor blades only by their metal backs. Lay one blade over the hole, sharp edge to the middle, and tape it down. Lay the strip of printer paper against its edge, and the second blade against the paper, with the two edges parallel. Tape the second blade, then pull the paper out. Printer paper is about \qty{0.1}{mm} thick, so the gap is about that wide.
5. Tape the grating over the hole at the lens end, with its tracks parallel to the slit. Slide the open end of the inner tube into the outer tube, so that the slit stands about \qty{330}{mm} from the lens.
6. Read the focal length of the lens in the photo details, and the width of the photo in pixels. Find the size of a pixel from the specifications of the phone, or as in Chapter 3 (@sec:lns-torch-lab). Divide the focal length by the pixel size to get $f$, the focal length in pixels. It is 3014 for the phone of Chapter 4. The pixel of the axis $x_0$ is the middle of the row.
7. Turn off the flash and HDR, and set the zoom to 1×. Point the camera at something far away, such as a building across the street, and lock the focus there. A manual mode, if the app has one, can set the focus to infinity instead. Keep the focus locked from now on.
8. With the protractor, set the axis of the camera at $50^\circ$ to the axis of the tubes, aimed at the middle of the hole. Rest the edge of the phone on the end of the outer tube, on the side to which the colours go. Its lens is then 1 to \qty{1.5}{cm} from the grating. The photo must show the spectrum from violet to red. Tape the phone to the tube so that it cannot move between photos.

*Steps.*

1. Aim the tubes straight at the fluorescent lamp, with the slit about \qty{0.3}{m} from it. The spectrum crosses the photo, with lines on top of broad bands (@fig:grt-lab-mercury). Turn the inner tube about its axis until the lines stand square to the long side of the photo. Then slide it in or out until the lines are sharpest, and tape it. Lower the exposure until the green line is bright but not white. Take three photos.
2. Check the resolution first. The two yellow lines of mercury, \qty{2.11}{nm} apart, should stand about 14 pixels apart with a dark gap between them. If they merge, slide the inner tube in or out, a few millimetres at a time, until the gap between them is darkest. If they still merge, the slit is too wide.
3. Choose one row of pixels through the middle of the lines, and use the same row in every photo. For each line, read the brightness $y$ of the brightest pixel $x_k$ and of its two neighbours. The top of the line lies at
$$ x = x_k + \frac{y_{k-1} - y_{k+1}}{2\,(y_{k-1} - 2y_k + y_{k+1})} . $$ {#eq:grt-lab-top}
This is the top of the parabola through the three points, and it is good to a few tenths of a pixel. For a dark line, use the darkest pixel and its neighbours.
4. Point the slit at a sheet of white paper in full sunshine, from about \qty{0.5}{m}, with the Sun behind you. Take three photos. The dark D lines lie about 70 pixels beyond the yellow lines of mercury.
5. If you have a low-pressure sodium lamp, aim the tubes straight at it and photograph it too. Last, photograph the fluorescent lamp again. If its lines moved by more than half a pixel, the phone moved, and you must start again.

*Analysis.*

1. For each line of mercury find $\psi$ from $\tan\psi = (x - x_0)/f$, and then $\cos\psi$ and $\sin\psi$.
2. Fit @eq:grt-calibration by least squares, with the two columns $\cos\psi$ and $\sin\psi$ and no constant term. In most spreadsheets the function LINEST does this. The residuals are the wavelengths of mercury less the fit. Their standard deviation $s$ is the root of the sum of their squares divided by $5 - 2 = 3$.
3. From the two coefficients find $d$ and $\theta_\mathrm{c}$, and compare $d$ with \qty{740}{nm} [@ecma267].
4. Read the wavelengths of the two D lines. The step in wavelength from one pixel to the next near them is $k$, the change of the fit across one pixel. Take the uncertainty of a line as the root of $s^2 + (k\sigma_x)^2$, where $\sigma_x$ is the error of your reading in pixels. The difference of two close lines needs no calibration of its zero: it is $k$ times their distance in pixels, with the error $\sqrt{2}\,k\sigma_x$.

*A sample record.* The readings below are simulated, not measured. They come from a model DVD with $d = \qty{741}{nm}$, in front of the phone of Chapter 4 turned by $50.4^\circ$. The light meets the DVD $0.5^\circ$ from square, as it does when the slit stands \qty{3}{mm} off the axis of the lens. The axis of the camera lies 12 pixels from the middle of the row. Each row of the photo was computed with the line shape of the spectrometer, with noise added. Each top was then read with @eq:grt-lab-top, which put it up to 0.16 pixels from the true top. The fit takes $f = 3014$ and $x_0 = 2016$. Your phone and your tubes differ, so your numbers will too.

| line of mercury, in air (nm) | 404.6565 | 435.8335 | 546.0750 | 576.9610 | 579.0670 |
| --- | --- | --- | --- | --- | --- |
| pixel $x$ | 1123.7 | 1290.2 | 1913.0 | 2109.1 | 2122.8 |
| $\psi$ | $-16.491^\circ$ | $-13.540^\circ$ | $-1.957^\circ$ | $1.769^\circ$ | $2.029^\circ$ |
| residual (nm) | $-0.023$ | 0.023 | 0.020 | $-0.028$ | 0.008 |

The fit gives the coefficients $d\sin\theta_\mathrm{c} = \qty{562.60}{nm}$ and $d\cos\theta_\mathrm{c} = \qty{474.77}{nm}$. So $d = \sqrt{562.60^2 + 474.77^2}\ \mathrm{nm} = \qty{736.2}{nm}$ and $\theta_\mathrm{c} = 49.84^\circ$. The track spacing lies 0.7 percent below the model value of \qty{741}{nm}, and well within the standard. The fit took up the tilt of the light and the shift of the axis into $d$ and $\theta_\mathrm{c}$. The residuals give $s = \qty{0.028}{nm}$. Near the D lines one pixel covers $k = \qty{0.146}{nm}$. A real photo is read less well than the model, so take $\sigma_x = 0.3$ pixels, which adds \qty{0.044}{nm}. Together these give an uncertainty of \qty{0.05}{nm} for a line.

::: figure fig:grt-lab-mercury {fig=e3-12-lab-mercury width=1}
A simulated row of the photo of a fluorescent lamp, not a measurement, for the sample record. The brightness against the pixel $x$, with the row as a strip of colour above it. The five lines of mercury carry their wavelengths in air [@kramida2026]. The inset shows the yellow pair, 14 pixels apart. The broad bands come from the phosphor of the lamp.
:::

The D lines of the sample record:

| light | line | pixel $x$ | $\lambda$ (nm) | NIST (nm) | difference (nm) |
| --- | --- | --- | --- | --- | --- |
| sunlight on paper | D2 | 2190.0 | $589.03 \pm 0.05$ | 588.995 | $+0.03$ |
| sunlight on paper | D1 | 2194.2 | $589.64 \pm 0.05$ | 589.592 | $+0.05$ |
| low-pressure lamp | D2 | 2189.9 | $589.01 \pm 0.05$ | 588.995 | $+0.02$ |
| low-pressure lamp | D1 | 2194.0 | $589.61 \pm 0.05$ | 589.592 | $+0.02$ |

All four agree with NIST [@kramida2026] within their uncertainty. In sunlight the D lines lie 4.2 pixels apart, so they differ by $4.2 \times \qty{0.146}{nm} = \qty{0.61}{nm} \pm \qty{0.06}{nm}$. In the lamp they lie 4.1 pixels apart, $\qty{0.60}{nm} \pm \qty{0.06}{nm}$. Both agree with the true \qty{0.597}{nm} well within one standard deviation. So the two lines are split, and their distance is measured to 10 percent (@fig:grt-lab-sodium).

::: figure fig:grt-lab-sodium {fig=e3-12-lab-sodium width=1}
The D lines in the sample record, simulated, not measured. (a) Sunlight on white paper: the band near \qty{589}{nm}, with the two dark lines dipping to about 0.71 and 0.76. (b) A low-pressure sodium lamp: two bright lines, D2 twice as bright as D1. In both, the dots are pixels, and the curve is the computed light of the spectrometer of @ex:grt-phone-dispersion.
:::

*Your record.* Give the focal length and pixel size you used, with $f$ and $x_0$. Give the pixels of the five lines of mercury, the two coefficients of the fit, $s$, $d$ and $\theta_\mathrm{c}$. Then give the D lines with their uncertainties, their distance, and the NIST values you compare them with.

*What the method cannot do.* Outside the lines of mercury the fit is an extrapolation. In the sample record H$\alpha$ at \qty{656.28}{nm} reads \qty{0.14}{nm} high. A helium lamp, with its red line at \qty{667.82}{nm}, would extend the calibration. A slit set with a strip of paper is only roughly \qty{0.1}{mm} wide and only roughly parallel. A wedge-shaped slit gives a wider line in one part of the photo than in another, so read every line on the same row. The camera of a phone processes its photos, and its colour filters make neighbouring pixels see different colours. A line in yellow light falls on both red and green pixels, so it can look a little wider than computed. A raw photo, if the phone can save one, avoids some of this.

::: safety
Never point the spectrometer, the phone or your eyes at the Sun. Point the slit at white paper in sunshine, with the Sun behind you. A lens of reading glasses can start a fire in sunlight. Never leave the lens or the tubes lying in the sun, and never point the lens end at the Sun. Razor blades cut deeply: hold them only by their metal backs, and tape over their corners once they are fixed. Cut the DVD on a board, away from your hand. Use the fluorescent lamp only in its fitting, and do not break it, because it holds a small amount of mercury. A salt flame is for an adult to show, on a wet wooden stick, away from anything that can burn. At night, read a street lamp from the pavement, away from traffic, and go with another person.
:::
:::

::: check chk:grt-dvd-lab
1. Why does this spectrometer turn the phone by $50^\circ$, when the spectroscope of A1 lets it look along the normal of the DVD?
2. In the sample record, a line lies at pixel 1564.9. Use the coefficients of the fit to find its wavelength. Which line of the Sun is it?
3. The slit is opened to \qty{0.3}{mm}. Are the D lines still split?
:::
