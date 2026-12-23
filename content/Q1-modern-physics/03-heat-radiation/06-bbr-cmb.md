---
title: The cosmic microwave background
---

The best black body that has been measured is not in a laboratory. It is the sky. We tell how the background radiation was found and fit Planck's law to the 43 points of FIRAS. Then we ask what the fit says and what it does not say.

## A noise from all directions

In 1964 and 1965 Arno Penzias and Robert Wilson at Bell Laboratories measured the radio noise of the sky at $\qty{4.08}{GHz}$. Their horn antenna was built for satellite links. They removed every source of noise that they knew, from the antenna, the receiver and the air. An excess of $\qty{3.5}{K}$ was left, with an uncertainty of $\qty{1.0}{K}$. It was the same in all directions, and it did not change from July 1964 to April 1965 [@penzias1965]. At Princeton a group led by Robert Dicke was building a receiver to look for radiation left from a hot early universe. They gave the explanation in a paper in the same issue [@dicke1965].

One point does not make a spectrum. A black body at $\qty{2.7}{K}$ has its peak near $\qty{160}{GHz}$ (@ex:bbr-cmb-peaks), where the air absorbs and sends out strongly. So for 25 years, measurements from the ground, from balloons and from rockets gave points at different frequencies. Their errors were 10 percent and more, and some of them disagreed with a black body.

## FIRAS

The way around the air was to go above it. The satellite COBE was launched in November 1989. Its instrument FIRAS (Far Infrared Absolute Spectrophotometer) had two inputs. One was the sky, seen through a horn. The other was an internal reference black body whose temperature was set near that of the sky. The instrument measured the difference of the two spectra. For the calibration, an external black body could be moved into the horn in place of the sky [@fixsen2002]. It was a cone of absorbing material with thermometers. Suppose that the cone at a temperature $T$ gave the same signal as the sky at all frequencies. Then the sky was a black body at $T$. A difference near zero is almost free of the calibration of the detector, which is the hard part of an absolute measurement. The spectrum of @fig:bbr-opening, from the data of 1989 and 1990, has 43 frequencies from $\qty{68}{GHz}$ to $\qty{639}{GHz}$ [@fixsen1996]. For each frequency, the data set `cobe-firas` gives the residual from a black body at $\qty{2.725}{K}$ and its uncertainty. The intensity is the radiance of that black body plus the residual.

## The fit

::: lab lab:bbr-firas-fit (Fit the temperature of the sky) {kind=data data=cobe-firas}
*Goal.* Find the temperature $T$ for which Planck's law @eq:bbr-planck-nu fits the 43 points of FIRAS best, with its uncertainty. Then test whether the fit is good.

*Data.* The file `data/Q1/cobe-firas/extract/firas-monopole.csv` gives, for each point, the wavenumber, from which $\nu_i$ follows, the intensity $I_i$ and its standard uncertainty $\sigma_i$ [@fixsen1996]. The file gives no correlations, so this lab takes the 43 uncertainties as independent. An error common to all the points, such as the scale of the thermometers, is not in these uncertainties. The last part of this section treats it.

*Analysis.*

1. The best $T$ makes the sum
$$
\chi^2(T) = \sum_{i=1}^{43}\left(\frac{I_i - B_\nu(\nu_i, T)}{\sigma_i}\right)^2
$$ {#eq:bbr-chi2}
smallest. The model depends on $T$ in a nonlinear way, but near the best value it is close to linear: $B_\nu(\nu_i, T) \approx B_\nu(\nu_i, T_0) + J_i(T - T_0)$ with $J_i = \partial B_\nu/\partial T$ at $T_0$.
2. With $r_i = I_i - B_\nu(\nu_i, T_0)$, the best value is
$$
T = T_0 + \frac{\sum_i J_ir_i/\sigma_i^2}{\sum_i J_i^2/\sigma_i^2},
$$ {#eq:bbr-fit-t}
and its standard uncertainty is $\sigma_T = (\sum_i J_i^2/\sigma_i^2)^{-1/2}$ (math3:P2). Start at $T_0 = \qty{2.725}{K}$ and repeat once from the new value.
3. Compute $\chi^2$ at the best $T$ and the residual of each point in units of its $\sigma_i$.

*Results.* The fit gives $T = \qty{2.725015}{K}$ with $\sigma_T = \qty{7.6e-6}{K}$, and $\chi^2 = 45.1$ for 42 degrees of freedom. If the model and the uncertainties are right, $\chi^2$ is near the number of degrees of freedom. The spread is about $\sqrt{2 \times 42} = 9.2$, and 45.1 is well inside. Of the 43 residuals, 31 are within one standard uncertainty, near the 68 percent that a normal distribution gives, @fig:bbr-firas-fit. At $\qty{2.725}{K}$ itself, $\chi^2 = 49.2$, 4.1 above the minimum. So the best $T$ is 2 standard uncertainties, $\qty{15}{\micro K}$, above the temperature of the file.

*Doubts.* The 43 points are the average over the whole sky after the radiation of the Galaxy was taken out with a model. That model has its own errors, largest at the high frequencies. The highest point, at $\qty{639}{GHz}$, has an uncertainty 28 times that of the best points. The shift of $\qty{15}{\micro K}$ does not come from the sky. Within their rounding, the intensities of the file are $B_\nu$ at $\qty{2.725}{K}$ plus the residuals. Here $B_\nu$ was computed from the values of $h$ and $k_\mathrm{B}$ of 1986. Their $c_2 = hc/k_\mathrm{B} = \qty{1.4387687e-2}{m K}$ is 5.7 parts per million smaller than today's $\qty{1.4387769e-2}{m K}$. In Planck's law the temperature enters only through $c_2/T$, since $h\nu/(k_\mathrm{B}T) = c_2\nu/(cT)$. The factor $2h/c^2$ in front changed by less than 1 part per million. So with today's constants the same intensities give a temperature about 5.7 parts per million higher, which is $\qty{15.5}{\micro K}$. A change of a constant in its sixth digit moves the result by 2 standard uncertainties, and $\chi^2$ does not show it (@exr:bbr-firas-chi2).
:::

::: figure fig:bbr-firas-fit {fig=q1-03-firas-fit width=1 interactive=firas-fit alt="Two panels. Left: a plot of the residual divided by its standard uncertainty, from minus 3 to 3, against frequency from 0 to 700 GHz, with a shaded band from minus 1 to 1. Forty-three dots scatter about 0 from 68 to 639 GHz; 31 lie inside the band and 12 lie outside it, the farthest at 2.5 above and 2.1 below. Right: a plot of chi squared, from 43 to 56, against T minus 2.725 K from minus 10 to 40 micro K. A parabola has its lowest point, a dot at 15 micro K and 45.1, and a dotted horizontal line 1 above the minimum crosses the parabola at about 8 and 23 micro K."}
Left: the residuals of the 43 FIRAS points from Planck's law at the best temperature, each divided by its standard uncertainty $\sigma$, against frequency; the band from $-1$ to 1 is shaded. Right: $\chi^2$ against $T$ near the minimum, a parabola with its lowest point at $\qty{2.725015}{K}$. The dotted line is 1 above the minimum; it meets the parabola one standard uncertainty from the minimum on each side. In the moving version you drag $T$ and watch the residuals and $\chi^2$.
:::

## What the fit measures

The fit seems to give the temperature of the sky to $\qty{7.6}{\micro K}$. It does not. The intensities of the file are tied to the scale of the thermometers of the calibrator. So the fit only finds how far the sky is from the temperature of the file, on that scale. The absolute temperature depends on the calibration of the thermometers. Fixsen and Mather gave $\qty{2.725}{K}$ with an uncertainty of $\qty{1}{mK}$ [@fixsen2002]. In 2009 Fixsen combined FIRAS with other measurements and gave $T = \qty{2.72548}{K}$ with the uncertainty $\qty{0.57}{mK}$ [@fixsen2009]. The statistical uncertainty of the fit is 75 times smaller than this. Here, as in most precise measurements, the systematic error sets the limit.

What the fit does show, with great sensitivity, is the shape. A spectrum that differs from Planck's law by a small distortion would show in the residuals. Weighted by $1/\sigma_i^2$, the root mean square of the residuals is about 50 parts per million of the peak, and no distortion is seen. Energy put into the radiation after the first few months of the universe would have changed the shape. From the residuals, Fixsen and others limited such energy to less than about 1 part in 10 000 of the energy of the radiation [@fixsen1996].

## What it says about the early universe

The radiation is a black body because it was once in equilibrium with matter. In the early universe, hydrogen was ionized, and the free electrons scattered light so often that matter and light had one temperature. When the universe cooled to about $\qty{3000}{K}$, about 380 000 years after the start, the electrons joined the protons into atoms. Since then the light has moved freely. The expansion of the universe has stretched each wavelength by a factor of about 1100 since that time. A stretch of all wavelengths by one factor $s$ turns a Planck spectrum at $T$ into a Planck spectrum at $T/s$ (@ex:bbr-redshift-shape). So the spectrum is still that of a black body, now at $\qty{2.7}{K}$. Volume A1 treats the expansion. Here, the shape of the spectrum is the evidence that the universe was once hot and in equilibrium.

::: example ex:bbr-redshift-shape (A stretched black body is a black body)
Stretch every wavelength of radiation with the Planck spectrum at the temperature $T$ by the factor $s$. Let the volume grow by $s^3$, with no photons made or lost. Show that the radiation has the Planck spectrum at $T/s$.

The number of photons per unit volume per unit frequency is $g(\nu)/(e^{h\nu/(k_\mathrm{B}T)} - 1)$ with $g(\nu) = 8\pi\nu^2/c^3$ (@sec:bbr-integrals). The photons in a band $\mathrm{d}\nu$ at $\nu$ move to the band $\mathrm{d}\nu/s$ at $\nu' = \nu/s$. Their number stays the same while the volume grows by $s^3$. At $\nu'$ the number per unit volume per unit frequency is then $s^{-3} \times s \times g(s\nu')/(e^{hs\nu'/(k_\mathrm{B}T)} - 1) = g(\nu')/(e^{h\nu'/(k_\mathrm{B}T/s)} - 1)$, since $g(s\nu') = s^2g(\nu')$. This is Planck's law at $T/s$.
:::

::: check chk:bbr-cmb
1. Why did FIRAS compare the sky with a black body on board instead of measuring only the sky?
2. The fit gives an uncertainty of $\qty{7.6}{\micro K}$, but the temperature of the sky is known to $\qty{0.57}{mK}$. Explain the difference.
3. Why is a stretched black body still a black body, while a stretched spectrum of a lamp is not the spectrum of a cooler lamp?
:::
