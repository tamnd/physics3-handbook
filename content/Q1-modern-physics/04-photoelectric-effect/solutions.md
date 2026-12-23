---
title: Solutions
---

## Check yourself

::: answer chk:pho-observations
1. $K_\mathrm{max} = eV_0 = \qty{1.5}{eV}$, which is $1.5 \times \const{e} \times \qty{1}{V} = \qty{2.40e-19}{J}$.
2. The saturation current falls to a third, because a third as many electrons leave each second. The stopping potential stays the same.
3. Near $-V_0$ the current goes to zero smoothly, with a slope that is also zero at $-V_0$ (@eq:pho-retarding). So a small noise hides where it ends. The saturation current is a flat, large value that is easy to read.
:::

::: answer chk:pho-waves-fail
1. Doubling the intensity halves the delay. Doubling the work function doubles it.
2. $\bar{K}$ grows as $1/\omega^2$, which is as $\lambda^2$. Half the wavelength gives a quarter of the mean energy.
3. The trigger explains result 2: if the energy comes from the atom, it does not depend on the intensity. It also allows result 5, since the light does not need to supply the energy. Result 1 follows from any theory in which more light frees more electrons. It does not explain results 3 and 4. It does not say why the energy grows on a line with the frequency, with the same slope for every metal. Nor does it say why each metal has a threshold where that line meets zero.
:::

::: answer chk:pho-einstein-equation
1. $h\nu = 1239.84/650 = \qty{1.91}{eV}$. This is less than $\qty{2.30}{eV}$, so the red light frees no electrons from potassium, at any power.
2. The photon energy doubles, but $K_\mathrm{max} = h\nu - \phi$ becomes $2h\nu - \phi$, which is more than $2(h\nu - \phi)$. So $K_\mathrm{max}$ more than doubles.
3. The lines are parallel, and each lies $\phi/e$ below the line through the origin, so they are $(\qty{4.3}{eV} - \qty{2.3}{eV})/e = \qty{2.0}{V}$ apart.
:::

::: answer chk:pho-millikan
1. The photon has $hc/\lambda = \qty{1239.84}{eV.nm}/\qty{365.0}{nm} = \qty{3.397}{eV}$. By @eq:pho-millikan-line, $P_\mathrm{s} = (h\nu - \phi_\mathrm{C})/e = \qty{3.397}{V} - \qty{4.65}{V} = \qty{-1.253}{V}$. The emitter must be more than $\qty{1.253}{V}$ negative for any current to flow, although $h\nu - \phi_\mathrm{E} = \qty{1.10}{eV}$.
2. Yes. The slope in $\mathrm{mV/Hz}$ is the slope in $\mathrm{V}/(10^{14}\ \mathrm{Hz})$ times $10^{3}/10^{14}$. The same physical slope gives the same $h$ once the units are written out.
3. Here $\partial\nu_0/\partial a = -1/b$ and $\partial\nu_0/\partial b = (a + V_\mathrm{c})/b^2$ are both negative, so their product is positive, and the covariance is negative: the last term is negative. A line that is steeper meets the axis of $P$ lower. The two changes move the crossing point in opposite directions, so they cancel in part.
:::

::: answer chk:pho-photons
1. $3.27 \times 10^{15}$ photons each second, more than the $2.68 \times 10^{15}$ of the green pointer. A red photon has less energy, $\qty{1.907}{eV}$ in place of $\qty{2.331}{eV}$, so the same power needs more photons.
2. $G = 3.5^{12} = 3.38 \times 10^{6}$.
3. A count that grows at random times, on average in proportion to the time, with no pattern. The fringes show only in the places of the photons.
:::

::: answer chk:pho-applications
1. $\lambda_\mathrm{g} = \qty{1239.84}{eV.nm}/\qty{0.67}{eV} = \qty{1851}{nm}$. Yes: a photon of $\qty{630}{nm}$ has $\qty{1.97}{eV}$, more than the gap.
2. Fewer photons are above a larger gap. The photons between the old and the new gap pass through. This loss is larger than the gain per photon when the gap is above the best value.
3. $\sqrt{400} = 20$, which is 5 percent.
:::

## Problems

::: answer exr:pho-stop-energy
$\qty{3.36e-19}{J}$, $\qty{8.59e5}{m/s}$ and $2.50 \times 10^{12}$ electrons per second.
:::

::: solution exr:pho-stop-energy
By @eq:pho-kmax, $K_\mathrm{max} = eV_0 = \qty{2.1}{eV} = 2.1 \times \const{e} \times \qty{1}{V} = \qty{3.36e-19}{J}$. This is far below the rest energy of the electron, $\qty{511}{keV}$, so $K = \frac{1}{2}m_\mathrm{e}v^2$ holds, and $v_\mathrm{max} = \sqrt{2K_\mathrm{max}/m_\mathrm{e}} = \qty{8.59e5}{m/s}$. At large positive $V$ every electron reaches the anode, so the number per second is $I_\mathrm{s}/e = \qty{0.40e-6}{A}/\const{e} = 2.50 \times 10^{12}$.
:::

::: answer exr:pho-half-current
$x = 0.187$, at $V = \qty{-0.142}{V}$.
:::

::: solution exr:pho-half-current
Let $f(x) = 1 - x + x\ln x$. Then $f(0.1) = 0.670$, $f(0.2) = 0.478$, $f(0.18) = 0.511$, $f(0.19) = 0.494$, and bisection gives $f(x) = 0.5$ at $x = 0.187$. The voltage is $V = -xV_0 = -0.187 \times \qty{0.76}{V} = \qty{-0.142}{V}$: half the electrons are already turned back at a fifth of the stopping potential. The slope is $f'(x) = -1 + \ln x + 1 = \ln x$, which is zero at $x = 1$.
:::

::: answer exr:pho-efficiency
$2.04 \times 10^{14}$ photons per second; 0.061 of them, about one in sixteen.
:::

::: solution exr:pho-efficiency
A photon of $\qty{404.7}{nm}$ has $h\nu = \qty{1239.84}{eV.nm}/\qty{404.7}{nm} = \qty{3.064}{eV} = \qty{4.909e-19}{J}$. The power $\qty{1.00e-4}{W}$ brings $\qty{1.00e-4}{W}/\qty{4.909e-19}{J} = 2.04 \times 10^{14}$ photons each second. The current brings $\qty{2.0e-6}{A}/\const{e} = 1.25 \times 10^{13}$ electrons each second. The fraction is $1.25 \times 10^{13}/(2.04 \times 10^{14}) = 0.061$. The other photons are reflected, or they give their energy to electrons that lose it before they reach the surface. The number is a property of the model figure; real cathodes of pure metals free fewer electrons per photon.
:::

::: answer exr:pho-delay-sodium
$\qty{3.80e3}{s}$, about an hour.
:::

::: solution exr:pho-delay-sodium
$n = \rho N_\mathrm{A}/M = \qty{2.536e28}{m^-3}$, so $a = n^{-2/3} = \qty{1.159e-19}{m^2}$. The work function is $\qty{2.75}{eV} = \qty{4.406e-19}{J}$. By @eq:pho-delay, $t = \phi/(Ia) = \qty{4.406e-19}{J}/(\qty{1e-3}{W/m^2} \times \qty{1.159e-19}{m^2}) = \qty{3.80e3}{s}$, about 63 minutes. The measured delay is less than $\qty{3e-9}{s}$.
:::

::: answer exr:pho-thresholds
$\qty{539}{nm}$, $\qty{432}{nm}$ and $\qty{291}{nm}$. Potassium and calcium send out electrons in light of $\qty{404.7}{nm}$; silver does not.
:::

::: solution exr:pho-thresholds
By @eq:pho-threshold, $\lambda_0 = hc/\phi = \qty{1239.84}{eV.nm}/\phi$. This gives $\qty{539}{nm}$ for potassium, $\qty{432}{nm}$ for calcium and $\qty{291}{nm}$ for silver. Light frees electrons when its wavelength is shorter than $\lambda_0$. The violet line is shorter than the first two thresholds and longer than the third.
:::

::: answer exr:pho-two-points
The slope is $\qty{4.197e-15}{V.s}$, $h = \qty{6.724e-34}{J.s}$ and $\phi = \qty{2.35}{eV}$.
:::

::: solution exr:pho-two-points
The frequencies are $\nu = c/\lambda$: $\qty{8.2135e14}{Hz}$ and $\qty{6.8791e14}{Hz}$, with the difference $\qty{1.3344e14}{Hz}$. The slope is $(\qty{1.10}{V} - \qty{0.54}{V})/\qty{1.3344e14}{Hz} = \qty{4.197e-15}{V.s}$, and $h = e \times \text{slope} = \qty{6.724e-34}{J.s}$, which is 1.5 percent above $\const{h}$. By @eq:pho-line, $\phi = h\nu - eV_0$, which is $\qty{3.447}{eV} - \qty{1.10}{eV} = \qty{2.35}{eV}$ at the first point. Each $V_0$ is rounded to $\qty{0.01}{V}$, so each can be off by up to $\qty{0.005}{V}$. The difference $\qty{0.56}{V}$ by up to $\qty{0.01}{V}$, which is 1.8 percent. Two points close together give a poor slope, so Section 4 uses many points over a wide range of frequencies.
:::

::: answer exr:pho-entropy-count
About 2520 quanta; the entropy changes by $\qty{-2.41e-20}{J/K}$.
:::

::: solution exr:pho-entropy-count
A photon of $\qty{500}{nm}$ has $h\nu = \qty{2.480}{eV} = \qty{3.973e-19}{J}$, so $E/(h\nu) = \qty{1e-15}{J}/\qty{3.973e-19}{J} = 2517$, about 2520. For half the volume, @eq:pho-entropy gives $S - S_0 = 2517\,k_\mathrm{B}\ln\frac{1}{2} = \qty{-2.41e-20}{J/K}$. For the gas, each molecule is in the part $\mathcal{V}$ with the probability $\mathcal{V}/\mathcal{V}_0$. The molecules move independently, so the probability that all $n$ are there is the product of $n$ such factors, $(\mathcal{V}/\mathcal{V}_0)^n$.
:::

::: answer exr:pho-two-photon
Two photons together give $\qty{3.10}{eV}$, so $K_\mathrm{max} = \qty{0.80}{eV}$. The condition of one photon per electron fails. The current grows as the square of the intensity.
:::

::: hint exr:pho-two-photon
Count the energy of two photons of $\qty{800}{nm}$. Then ask how the chance that one electron meets two photons within a short time depends on the number of photons per second.
:::

::: solution exr:pho-two-photon
One photon of $\qty{800}{nm}$ has $h\nu = \qty{1239.84}{eV.nm}/\qty{800}{nm} = \qty{1.55}{eV}$, less than $\phi$. In an intense pulse the photons are so dense that one electron can take two of them. It takes them within the short time that it keeps the energy of the first. Two photons give $2h\nu = \qty{3.10}{eV}$, and the electron can leave with up to $2h\nu - \phi = \qty{0.80}{eV}$. The condition of @law:pho-einstein that each electron takes one photon fails. The chance of the first photon is proportional to the intensity. The chance of a second one in the short time after it is proportional to the intensity again. So the current grows as $I^2$: twice the intensity, four times the current.
:::

::: answer exr:pho-table-two
The mean is $4.131$, the standard deviation $0.089$ and the standard error $0.030$, in units of $10^{-15}\ \mathrm{V/Hz}$. The two values agree.
:::

::: solution exr:pho-table-two
The sum of the nine values is 37.18, so the mean is $37.18/9 = 4.131$. The squared deviations add up to 0.0627, so the standard deviation is $\sqrt{0.0627/8} = 0.089$, and the standard error of the mean is $0.089/\sqrt{9} = 0.030$. The fit of @xp:pho-millikan gives $4.171 \pm 0.057$. The difference is $0.040$, and the two values come from different readings, so their errors are independent and add in quadrature: $\sqrt{0.057^2 + 0.030^2} = 0.064$. The difference is 0.63 times this, so the two agree.
:::

::: answer exr:pho-collector
$h = \qty{6.599e-34}{J.s}$; the line gives $\qty{4.39}{eV}$, the work function of the collector; $V_\mathrm{c} = \qty{2.25}{V}$.
:::

::: solution exr:pho-collector
The frequencies are $\nu_1 = c/\qty{404.7}{nm} = \qty{7.4078e14}{Hz}$ and $\nu_2 = \qty{5.4897e14}{Hz}$. The slope is $(-1.34 + 2.13)\ \mathrm{V}/(\qty{1.9181e14}{Hz}) = \qty{4.119e-15}{V.s}$, so $h = e \times 4.119 \times 10^{-15}\ \mathrm{V\,s} = \qty{6.599e-34}{J.s}$, 0.4 percent below the exact value. By @eq:pho-millikan-line, $\phi_\mathrm{C} = h\nu_1 - eP_\mathrm{s} = \qty{3.051}{eV} + \qty{1.34}{eV} = \qty{4.39}{eV}$, with the $h$ of the fit. The line gives the work function of the collector, not that of the caesium. By @eq:pho-contact, $V_\mathrm{c} = (\qty{4.39}{eV} - \qty{2.14}{eV})/e = \qty{2.25}{V}$.
:::

::: answer exr:pho-end-series
$I/I_\mathrm{s} = \varepsilon^2/2 + \varepsilon^3/6 + \varepsilon^4/12 + \dots$; at $\varepsilon = 0.1$ the series gives $0.005175$ and the exact value is $0.005176$; at $\varepsilon = 0.3$, $0.050175$ and $0.050328$.
:::

::: solution exr:pho-end-series
With $\ln(1 - \varepsilon) = -\varepsilon - \varepsilon^2/2 - \varepsilon^3/3 - \varepsilon^4/4 - \dots$,
$$
x\ln x = (1 - \varepsilon)\left(-\varepsilon - \frac{\varepsilon^2}{2} - \frac{\varepsilon^3}{3} - \frac{\varepsilon^4}{4}\right) = -\varepsilon + \frac{\varepsilon^2}{2} + \frac{\varepsilon^3}{6} + \frac{\varepsilon^4}{12} + \dots,
$$
and $1 - x = \varepsilon$, so $I/I_\mathrm{s} = \varepsilon^2/2 + \varepsilon^3/6 + \varepsilon^4/12 + \dots$. At $\varepsilon = 0.1$ the three terms give $0.005175$, and the exact value is $0.0051755$. At $\varepsilon = 0.3$ they give $0.050175$ against $0.050328$; the first term by itself, $0.045$, is 11 percent low. Near the end $\sqrt{I/I_\mathrm{s}} = (\varepsilon/\sqrt{2})(1 + \varepsilon/6 + \dots)$. This is a straight line in $\varepsilon$ and so in the potential, with a small bend that grows with $\varepsilon$.
:::

::: answer exr:pho-drop-line
$b = (4.152 \pm 0.029) \times 10^{-15}\ \mathrm{V/Hz}$ and $h = \qty{6.653e-34}{J.s}$. The slope changes by $0.019 \times 10^{-15}$, less than its uncertainty.
:::

::: solution exr:pho-drop-line
@eq:pho-lsq with the five points 5461, 4339, 3650, 3126 and 2535 gives $b = 4.152 \times 10^{-15}\ \mathrm{V/Hz}$, $a = \qty{-4.314}{V}$, $s = \qty{0.014}{V}$ and $\sigma_b = 0.029 \times 10^{-15}\ \mathrm{V/Hz}$. Then $h = eb = \qty{6.653e-34}{J.s}$, 0.40 percent above the exact value. The slope moves from 4.171 to 4.152, by $0.019 \times 10^{-15}$, which is a third of the standard error of the fit to six lines. The standard error is smaller because the left-out point had the largest residual, so $s$ falls from 0.028 to $\qty{0.014}{V}$. To leave out a point because its residual is large makes the uncertainty look smaller than it is. A point may be left out only for a reason found in the measurement itself.
:::

::: answer exr:pho-radio
$\qty{6.63e-26}{J}$, which is $\qty{4.14e-7}{eV}$, and $1.51 \times 10^{30}$ photons each second.
:::

::: solution exr:pho-radio
$h\nu = \const{h} \times \qty{1e8}{Hz} = \qty{6.63e-26}{J}$, which is $\qty{4.14e-7}{eV}$. By @eq:pho-flux, $\dot{N} = \qty{1e5}{W}/\qty{6.63e-26}{J} = 1.51 \times 10^{30}$ each second. The photons are so many that the signal is a smooth wave. Each one is far smaller than the energy of the thermal noise of the receiver, $k_\mathrm{B}T = \qty{0.026}{eV}$ at room temperature.
:::

::: answer exr:pho-sail
$F = \qty{0.0911}{N}$ and $a = \qty{9.11e-4}{m/s^2}$.
:::

::: solution exr:pho-sail
The sail has the area $\qty{1e4}{m^2}$ and gets the power $\qty{1.366e7}{W}$. Light that is reflected straight back gives twice its momentum, so $F = 2P/c = 2 \times \qty{1.366e7}{W}/\qty{2.998e8}{m/s} = \qty{0.0911}{N}$, and $a = F/m = \qty{9.11e-4}{m/s^2}$. With photons: $6.535 \times 10^{21} \times 10^4 = 6.535 \times 10^{25}$ photons each second, each with the mean energy $\qty{2.090e-19}{J}$ and the mean momentum $\qty{2.090e-19}{J}/c$. Each gives twice its momentum, so $F = 6.535 \times 10^{25}\ \mathrm{s^{-1}} \times 2 \times \qty{2.090e-19}{J}/c = \qty{0.0911}{N}$, the same force, because $\dot{N}$ times the mean energy is the power.
:::

::: answer exr:pho-pmt-pulse
$G = 3.91 \times 10^{5}$, $q = \qty{6.26e-14}{C}$, a pulse of $\qty{0.78}{mV}$; $\delta = 3.83$.
:::

::: solution exr:pho-pmt-pulse
By @eq:pho-pmt-gain, $G = 5^8 = 390625$. The charge is $G\const{e} = \qty{6.26e-14}{C}$. In $\qty{4}{ns}$ this is a current of $\qty{15.6}{\micro A}$, and across $\qty{50}{\ohm}$ a pulse of $\qty{0.78}{mV}$. For $\delta^{12} = 10^7$, $\delta = 10^{7/12} = 3.83$.
:::

::: answer exr:pho-faint-star
About $\qty{410}{s}$, 7 minutes; with no dark counts, $\qty{159}{s}$.
:::

::: hint exr:pho-faint-star
In the time $t$ the tube counts $(s + b)t$ on average, with the scatter $\sqrt{(s + b)t}$. The star gives $st$ of them.
:::

::: solution exr:pho-faint-star
A photon of $\qty{500}{nm}$ has $\qty{3.973e-19}{J}$, so $\qty{1e-16}{W}$ brings 251.7 photons each second, and the tube counts $s = 0.25 \times 251.7 = 62.9$ of them. With the dark rate $b = 100$ each second, the total count in the time $t$ has the scatter $\sqrt{(s + b)t}$. The rate of the star has the relative error $\sqrt{(s + b)t}/(st)$. For 1 percent, $t = (s + b)/(10^{-4}s^2) = 162.9/(10^{-4} \times 62.9^2) = \qty{411}{s}$. With $b = 0$, $t = 1/(10^{-4}s) = \qty{159}{s}$. The dark counts make the measurement 2.6 times longer, although the dark rate is known.
:::

::: answer exr:pho-other-gaps
Gallium arsenide: $\qty{873}{nm}$, $\qty{39.0}{mA/cm^2}$, 0.406. Germanium: $\qty{1851}{nm}$, $\qty{80.6}{mA/cm^2}$, 0.395. Silicon has 0.436.
:::

::: solution exr:pho-other-gaps
By @eq:pho-gap-threshold, $\lambda_\mathrm{g} = \qty{1239.84}{eV.nm}/E_\mathrm{g}$: $\qty{873}{nm}$ and $\qty{1851}{nm}$. The current is $e\dot{N}$: $\const{e} \times 2.435 \times 10^{21}\ \mathrm{m^{-2}\,s^{-1}} = \qty{390}{A/m^2} = \qty{39.0}{mA/cm^2}$ and $\qty{806}{A/m^2} = \qty{80.6}{mA/cm^2}$. By @eq:pho-ultimate, $\eta_\mathrm{u} = \qty{1.42}{V} \times \qty{390.1}{A/m^2}/\qty{1366}{W/m^2} = 0.406$ and $\qty{0.67}{V} \times \qty{806.1}{A/m^2}/\qty{1366}{W/m^2} = 0.395$. Germanium uses 92 percent of the power of sunlight, but each photon delivers only $\qty{0.67}{eV}$, and 53 percent of the power becomes heat. Silicon lies between the two and has the largest ultimate efficiency of the three.
:::

::: answer exr:pho-grain
150 electrons, a scatter of 12.2, which is 8.2 percent; 16700 photons.
:::

::: solution exr:pho-grain
The mean is $0.6 \times 250 = 150$ electrons, with the scatter $\sqrt{150} = 12.2$, which is 8.2 percent. For 1 percent, $1/\sqrt{\bar{N}} = 0.01$, so $\bar{N} = 10000$ electrons, which needs $10000/0.6 = 16700$ photons.
:::

::: answer exr:pho-seeing-width
For $n = 1$: $a = 0.223$, $0.916$ and $1.609$, ratio 7.21. For $n = 6$: $a = 3.90$, $6.29$ and $7.91$, ratio 2.03.
:::

::: hint exr:pho-seeing-width
For $n = 1$, solve $1 - e^{-a} = P_1$ for $a$. For $n = 6$, compute @eq:pho-seeing at a few values of $a$ between 3 and 9, and narrow the interval in which it crosses each level.
:::

::: solution exr:pho-seeing-width
For $n = 1$, $P_1 = 1 - e^{-a}$, so $a = -\ln(1 - P_1)$: $a = 0.223$, $0.916$ and $1.609$. The ratio of the values at 0.8 and 0.2 is $1.609/0.223 = 7.21$. For $n = 6$, trying values gives $a = 3.90$, $6.29$ and $7.91$, and the ratio $7.91/3.90 = 2.03$. The eye absorbs the fraction $f$ of the $N$ photons at the cornea, so $a = fN$ and $\log a = \log f + \log N$. On a logarithmic axis of $N$, a change of $f$ shifts the curve without a change of its shape. So the ratio of two values of $N$ at two levels of $P$ is the same as for $a$. The measured ratio gives $n$ with no knowledge of $f$.
:::

::: answer exr:pho-led-two
$h = \qty{7.24e-34}{J.s}$, 9.2 percent above the exact value.
:::

::: solution exr:pho-led-two
The frequencies are $c/\qty{631}{nm} = \qty{4.7511e14}{Hz}$ and $c/\qty{406}{nm} = \qty{7.3841e14}{Hz}$. The slope is $(2.997 - 1.808)\ \mathrm{V}/(\qty{2.6330e14}{Hz}) = \qty{4.516e-15}{V.s}$, and $h = eb = \qty{7.24e-34}{J.s}$. It is 9.2 percent above $\const{h}$. The two LEDs are of the two materials, so their difference of offsets, $\qty{0.10}{eV}$, goes into the slope.
:::

::: answer exr:pho-led-three-ma
$V_\mathrm{on} = \qty{3.101}{V}$ at $\qty{3}{mA}$, $\qty{0.104}{V}$ above the value at $\qty{1}{mA}$; the model gives $\qty{0.109}{V}$.
:::

::: solution exr:pho-led-three-ma
The readings on each side are those with $\qty{1}{k\ohm}$, $I_1 = (4.961 - 3.052)/1000 = \qty{1.909}{mA}$, and with $\qty{470}{\ohm}$, $I_2 = (4.961 - 3.130)/470 = \qty{3.896}{mA}$. On a straight line in $\ln I$, $V_\mathrm{on} = 3.052 + 0.078 \times \ln(3/1.909)/\ln(3.896/1.909) = \qty{3.101}{V}$. The value at $\qty{1}{mA}$ is $\qty{2.997}{V}$, so the difference is $\qty{0.104}{V}$. @eq:pho-led-model gives $3 \times \qty{25.69}{mV} \times \ln 3 + \qty{2}{mA} \times \qty{12}{\ohm} = \qty{84.7}{mV} + \qty{24}{mV} = \qty{109}{mV}$. The two differ by $\qty{5}{mV}$, about one step of the input.
:::
