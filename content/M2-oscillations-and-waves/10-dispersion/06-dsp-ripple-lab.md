---
title: Lab
---

This chapter has two labs. In the first you make ripples in a glass dish with a [small loudspeaker]{.idx key="speaker"} and measure their speed against their wavelength. The ripples are short enough that surface tension and gravity both matter, so you see the smallest speed of @sec:dsp-min-speed in your own kitchen. The table and the graphs of the first lab show simulated readings, not a measurement. In the second you read the swell of a far storm in the buoy record of @sec:dsp-swell-buoy and test how much the distance depends on the way you read the ridge.

::: lab lab:dsp-ripples (The speed of ripples) {kind=home kit=kitchen}
*Goal.* Measure the wavelength $\lambda$ of ripples on water at several frequencies $f$ from $\qty{8}{Hz}$ to $\qty{60}{Hz}$. Plot the phase velocity $v_\mathrm{p} = f\lambda$ against $\lambda$ and compare it with the relation of @eq:dsp-water. Find the surface tension of your water and the smallest speed of the ripples.

*Kit.* A glass baking dish, about $\qty{20}{cm}$ by $\qty{30}{cm}$, and a sheet of white paper under it. Water from the tap. A small loudspeaker, 5 to 10 cm across, with an amplifier, for example one of a pair of powered computer speakers, and a cable from a phone. A free tone generator app on the phone, for example [phyphox]{.idx}. A bendy drinking straw and some tape. Plastic food wrap. A small lamp or the torch of a second phone, and a pile of books or a stand to hold it about $\qty{1}{m}$ above the paper. A ruler and a tape measure. A phone camera.

*Set-up.* @fig:dsp-lab-setup shows the set-up.

1. Put the dish on the white paper on a firm table. Pour in water to a depth $h$ of about $\qty{1.5}{cm}$ and measure $h$ with the ruler.
2. Wrap the loudspeaker in food wrap to keep it dry. Lay it next to the dish with its cone facing up, on books, so that the cone is a few centimetres above the water.
3. Tape the long part of the straw flat on the middle of the cone so that it reaches over the wall of the dish. Bend the short end down at the joint, and cut it so that its tip dips $\qty{1}{mm}$ to $\qty{2}{mm}$ into the water near one end of the dish.
4. Hold the lamp $H = \qty{1.0}{m}$ above the paper, straight above the middle of the dish, and turn off the other lights. Lay the ruler on the paper beside the dish, where the camera can see it. Measure the height $s$ of the water surface above the paper.

::: figure fig:dsp-lab-setup {fig=m2-10-lab-setup width=1.0}
The set-up of the lab, from the side. The dish, the water and the straw are to scale; the lamp is higher than the drawing shows. Each crest acts as a weak lens and makes a bright line on the paper under the dish.
:::

*Method.*

1. Start the tone generator at $\qty{20}{Hz}$ and turn up the volume until you see circles of ripples spread from the tip. Keep the volume low: the tip must stay in the water. If you see two spacings of the lines, the tip leaves the water once in each cycle, so turn the volume down.
2. Each crest bends the light of the lamp to a bright line on the paper. Take a photo from straight above, with the ruler in view. In a bright room most phones use an exposure near $\qty{1}{ms}$, and the ripples move less than $\qty{0.3}{mm}$ in that time.
3. On the photo, measure the distance across ten spaces between bright lines, along a line from the tip, from about $\qty{3}{cm}$ from the tip, as in @fig:dsp-lab-pattern. Divide by ten. For the low tones ten spaces do not fit in the dish: use as many spaces as you can see, at least four, and divide by that number.
4. The lamp is a point at the height $H$, so the pattern on the paper is larger than the ripples by the factor $H/(H - s)$. Multiply each spacing by $(H - s)/H$ to get $\lambda$. For $H = \qty{1.0}{m}$ and $s = \qty{2.2}{cm}$ the factor is $0.978$.
5. Repeat for the frequencies $8$, $10$, $12$, $15$, $25$, $30$, $40$, $50$ and $\qty{60}{Hz}$.

::: figure fig:dsp-lab-pattern {fig=m2-10-lab-pattern width=1.0}
How to read the wavelength: the simulated pattern of bright lines at $\qty{20}{Hz}$ on the paper, seen from above, with the ruler beside them. Count the spaces, not the lines, and measure from the middle of one bright line to the middle of another. This picture is computed from the simulated readings, not a photo.
:::

*Analysis.* The water is shallow, but not for the ripples. In $\qty{1.5}{cm}$ of water, $\tanh(kh) > 0.995$ for every wavelength of the lab, so the deep-water form of @eq:dsp-water holds to better than 0.3 percent in $\omega$: $\omega^2 = gk + \gamma_\mathrm{s}k^3/\rho$. Divide by $k$:
$$ \frac{\omega^2}{k} = g + \frac{\gamma_\mathrm{s}}{\rho}\,k^2. $$ {#eq:dsp-lab-line}
So $\omega^2/k$ against $k^2$ is a straight line. Its intercept is $g$ and its slope is $\gamma_\mathrm{s}/\rho$.

1. For each tone, compute $k = 2\pi/\lambda$, $v_\mathrm{p} = f\lambda$, $k^2$ and $\omega^2/k$ with $\omega = 2\pi f$.
2. Plot $v_\mathrm{p}$ against $\lambda$. Draw the prediction of @sec:dsp-min-speed for clean water on the same graph.
3. Fit a straight line to $\omega^2/k$ against $k^2$ by least squares, with the fit of a spreadsheet. Find $g$ and $\gamma_\mathrm{s} = \rho \times \text{slope}$, with their uncertainties.
4. From your $g$ and $\gamma_\mathrm{s}$, find the wavelength of the smallest speed, $\lambda_\mathrm{c} = 2\pi\sqrt{\gamma_\mathrm{s}/(\rho g)}$, and that speed, by @eq:dsp-min-speed.

*Simulated readings.* The table gives simulated readings for ten tones, not a measurement. They were computed from @eq:dsp-water for clean water at 20 °C, 1.5 cm deep, with a random error of 2 percent added to each wavelength. Make your own run and use your own numbers. The wavelengths are after the correction of step 4 of the method, and each other column is computed from the wavelength in the table.

| $f$ (Hz) | $\lambda$ (cm) | $v_\mathrm{p}$ (m/s) | $k$ (rad/m) | $k^2$ ($10^4\ \mathrm{rad^2/m^2}$) | $\omega^2/k$ ($\mathrm{m/s^2}$) |
| --- | --- | --- | --- | --- | --- |
| 8 | 3.09 | 0.247 | 203 | 4.13 | 12.43 |
| 10 | 2.35 | 0.235 | 267 | 7.15 | 14.77 |
| 12 | 1.91 | 0.229 | 329 | 10.82 | 17.28 |
| 15 | 1.54 | 0.231 | 408 | 16.65 | 21.77 |
| 20 | 1.21 | 0.242 | 519 | 26.96 | 30.41 |
| 25 | 0.96 | 0.240 | 654 | 42.84 | 37.70 |
| 30 | 0.85 | 0.255 | 739 | 54.64 | 48.07 |
| 40 | 0.69 | 0.276 | 911 | 82.92 | 69.37 |
| 50 | 0.58 | 0.290 | 1083 | 117.36 | 91.11 |
| 60 | 0.52 | 0.312 | 1208 | 146.0 | 117.62 |

@fig:dsp-lab-results (a) plots $v_\mathrm{p}$ against $\lambda$. The speed falls from $\qty{0.247}{m/s}$ at $\qty{3.09}{cm}$ to about $\qty{0.23}{m/s}$ near $\qty{1.5}{cm}$ to $\qty{1.9}{cm}$, and then rises again to $\qty{0.312}{m/s}$ at $\qty{0.52}{cm}$. Ripples that are shorter or longer than about $\qty{1.7}{cm}$ are faster than the ripples near $\qty{1.7}{cm}$: that is the minimum.

::: figure fig:dsp-lab-results {fig=m2-10-lab-results width=1.0}
(a) The phase velocity of the ripples against the wavelength, for the simulated readings of the ten tones, not a measurement, with error bars of 2 percent. The curve is the prediction for clean water at 20 °C. Look for the lowest point of the curve, between the points at $\qty{12}{Hz}$ and $\qty{15}{Hz}$. (b) The same record as $\omega^2/k$ against $k^2$, with the straight line of the fit. The intercept of the line is $g$, and its slope is $\gamma_\mathrm{s}/\rho$.
:::

@fig:dsp-lab-results (b) shows the straight line. The fit of the simulated readings gives the intercept $g = \qty{9.21(86)}{m/s^2}$ and the slope $\gamma_\mathrm{s}/\rho = \qty{7.23(12)e-5}{m^3/s^2}$, so $\gamma_\mathrm{s} = \qty{0.0722(12)}{N/m}$. Both agree with the values in the model, $\const{g}$ and $\qty{0.0728}{N/m}$, within their uncertainties. With these values the smallest speed is $\qty{0.227}{m/s}$ at $\lambda_\mathrm{c} = \qty{1.76}{cm}$, close to the $\qty{0.231}{m/s}$ at $\qty{1.71}{cm}$ of @ex:dsp-ripple-minimum.

The fit gives the slope to better than 2 percent, but the intercept only to 9 percent. Most ripples of the lab are short, and for them the term $\gamma_\mathrm{s}k^2/\rho$ is much larger than $g$: at $\qty{60}{Hz}$ it is 11 times larger. So the ripples measure the surface tension well and gravity poorly. Only the tones below about $\qty{12}{Hz}$ give much information on $g$. A fit that gives each point a weight in proportion to the inverse square of its uncertainty would use these points better.

*Your record.* Make the table of your tones and the two graphs. If your $\gamma_\mathrm{s}$ is much smaller than $\qty{0.07}{N/m}$, the surface of your water is not clean: a trace of soap or of grease from the dish lowers the surface tension. Wash the dish with hot water and no soap, rinse it well, and use fresh water. If the points of the low tones lie far from the line, check $h$. At $\qty{8}{Hz}$ in water $\qty{0.5}{cm}$ deep, $\tanh(kh)$ is only $0.81$, and the wavelength is about 12 percent shorter than in deep water.

::: safety
Use a loudspeaker and an amplifier that run from a battery or from a low-voltage adapter, and keep all mains plugs and cables away from the water. Wipe up spilt water at once. A glass dish is heavy when it is full: carry it empty.
:::
:::

::: lab lab:dsp-buoy-ridge (Three ways to read a ridge of swell) {kind=data data=ndbc-spectra}
*Goal.* Find the distance to the storm of @sec:dsp-swell-buoy from the record of buoy 46086 in three ways, and see how much the result depends on the way you read the ridge.

*Data.* The data set `ndbc-spectra` holds the spectra of buoy 46086 from 26 to 30 November 2024, one every 30 minutes, in the file `extract/spectra.csv` [@ndbc2026]. Each row gives the time in UTC, the frequency of the band and the spectral density in $\mathrm{m^2/Hz}$. The script `fetch.py` makes the file again from the files of the National Data Buoy Center.

*Analysis.* Count the time $t$ in hours from 26 November 2024, 00:00 UTC, and use the window from $t = \qty{36}{h}$ to $t = \qty{102}{h}$ of @ex:dsp-swell-buoy.

1. *The peak band.* For each spectrum, take the band from $\qty{0.045}{Hz}$ to $\qty{0.080}{Hz}$ with the largest density. Fit a straight line to its frequency against $t$. From the slope $\dot{f}$ find $D = g/(4\pi \dot{f})$, and find the time $t_0$ at which the line reaches $f = 0$.
2. *Three bands.* Take the mean frequency of the peak band and its two neighbours, with the densities as weights, as in @sec:dsp-swell-buoy. Fit again.
3. *The time against the frequency.* Fit the other straight line to the ridge of step 2: $t$ against $f$. By @eq:dsp-swell-arrival its slope is $4\pi D/g$.

*Results.* The peak band of step 1 takes only five values in the window, from $\qty{0.0525}{Hz}$ to $\qty{0.0725}{Hz}$, so its ridge climbs in steps. Its fit gives $D = \qty{9800}{km}$ and $t_0 = \qty{-145}{h}$. The ridge of step 2 is smooth, and it gives $D = \qty{10000}{km}$ and $t_0 = \qty{-149}{h}$, as in @ex:dsp-swell-buoy. The fit of step 3 gives $D = \qty{9500}{km}$. The three values differ by 5 percent, less than the 7 percent of the change of window in @ex:dsp-swell-buoy. The storm was about $\qty{10000}{km}$ away whichever way you read the ridge.

*Doubts.* The fits of steps 2 and 3 use the same points, but they give different slopes. A least squares fit of $f$ against $t$ puts all the scatter in $f$, and a fit of $t$ against $f$ puts all of it in $t$. When the points scatter about the line, the two slopes differ, and the difference grows with the scatter. Neither fit is wrong. The difference is one more part of the uncertainty of $D$, next to the window and the size of the storm.
:::
