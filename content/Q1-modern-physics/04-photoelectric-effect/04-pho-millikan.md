---
title: "Millikan's measurement of $h/e$"
---

Einstein's line was a prediction, and the man who tested it most carefully expected it to fail. Robert Millikan at the University of Chicago worked on the photoelectric effect for ten years. He did not believe that light was made of quanta. In 1916 he published the line for sodium, measured at six lines of mercury, and its slope gave Planck's constant within one percent [@millikan1916]. Here we read his table and find the stopping potentials with a method that you can repeat. Then we fit the line by least squares and give $h$ with its uncertainty. The data are in `data/Q1/millikan1916/`.

## The apparatus

Millikan's tube is the apparatus of @fig:pho-opening. The alkali metals have the smallest work functions, so they send out electrons in visible light. But in air a layer of oxide forms on them in seconds. So Millikan cut a fresh surface with the knife inside the vacuum. With the pump on, the pressure was about $10^{-7}$ millimetres of mercury. He took the readings of his main table from one to seven hours after a cut. The pump was then off, and the pressure was one or two hundredths of a millimetre. Light of one line of a quartz mercury arc, selected by a monochromator, fell on the fresh sodium. The electrons went to a cage of oxidised copper gauze. An electrometer measured the charge that reached it in 30 seconds, as a deflection in millimetres.

Near the end of the current, few electrons reach the cage. Millikan used deflections from 3 to 80 millimetres, while the full current of the same light gave 3000 to 31000 millimetres. So his readings are in the last few percent of the current, where @eq:pho-retarding says that the current meets the axis without a corner. Light of shorter wavelengths, scattered in the monochromator, adds electrons that are too fast, and they move the end of the current. So Millikan put filters in the light to test each line for this error.

## The contact potential

The sodium and the copper gauze are two different metals, joined through the potentiometer. This matters, because two metals in contact do not stay at the same potential. Electrons flow from the metal with the smaller work function to the other, until the tops of their seas are at the same level. After this the space close outside the sodium is at a higher electric potential than the space close outside the copper, by

$$
V_\mathrm{c} = \frac{\phi_\mathrm{C} - \phi_\mathrm{E}}{e},
$$ {#eq:pho-contact}

where $\phi_\mathrm{E}$ is the work function of the emitter, here the sodium, and $\phi_\mathrm{C}$ that of the collector, here the copper. This is the **contact potential**. An electron that leaves the sodium must climb $V_\mathrm{c}$ before it reaches the copper, @fig:pho-contact.

::: figure fig:pho-contact {fig=q1-04-contact width=1 alt="An energy scheme with two metals side by side, the emitter on the left and the collector on the right, separated by a gap of vacuum. Each metal is a shaded block up to the top of its sea; the top of the emitter is drawn lower than the top of the collector by e P. Above each block a dashed line marks the energy outside the metal, at the height phi E above the emitter and phi C above the collector. A vertical arrow labelled h nu rises from the top of the emitter to the level outside the collector. A double arrow on the far right marks the difference e P between the two tops."}
The energies of a phototube with two different metals, a scheme not to scale. The source holds the emitter at the potential $P$ with respect to the collector, which lowers the top of the sea of the emitter by $eP$. The fastest electron reaches the collector with zero speed when $h\nu = \phi_\mathrm{C} + eP$: the work function of the emitter drops out.
:::

Let the potentiometer hold the emitter at the potential $P$ with respect to the collector. An electron at the top of the emitter's sea then has the energy $-eP$, measured from the top of the collector's sea. A photon lifts it by $h\nu$. It reaches the collector only if it then lies above the energy outside the collector. That energy is $\phi_\mathrm{C}$ above the top of the sea of the collector. So the current stops at

$$
P_\mathrm{s} = \frac{h\nu - \phi_\mathrm{C}}{e} = \frac{h\nu - \phi_\mathrm{E}}{e} - V_\mathrm{c}.
$$ {#eq:pho-millikan-line}

The reading $P_\mathrm{s}$ is a straight line in $\nu$ with the slope $h/e$, as @thm:pho-line says. The contact potential moves the line by $V_\mathrm{c}$, but it does not change the slope. The work function in the line is that of the collector. To get the work function of the emitter, you must add $V_\mathrm{c}$, measured on its own.

Millikan measured $V_\mathrm{c}$ with the plate of his apparatus. Before a cut it was $\qty{2.819}{V}$, the cut made it fall to $\qty{2.30}{V}$, and in half an hour it rose to $\qty{2.520}{V}$. Then it stayed within $\qty{0.01}{V}$ of $\qty{2.51}{V}$ for nine hours, the time of his table. Sodium has the smaller work function, so the contact potential stops the electrons. To reach the end of the current for five of the six lines, he had to make the sodium negative, which helps the electrons.

## The table

Table I of the paper gives the readings for the lines 5461, 4339, 4047, 3650, 3126 and 2535, named by their wavelengths in ångströms. For the first five lines the printed volts are negative volts: the potential $P$ of the sodium is the printed value with a minus sign. For 2535 the readings have their own signs. One value is a misprint: the first reading of 4339 is printed as $\qty{1.581}{V}$. But the four readings of the column fall in steps of $\qty{0.052}{V}$, and the deflection drops from 44 to 20 between the first two. So the value must be $\qty{1.681}{V}$, and the data set keeps both.

The deflection $D$ is proportional to the current. Near the end, with $x = 1 - \varepsilon$, @eq:pho-retarding gives

$$
\frac{I}{I_\mathrm{s}} = \frac{\varepsilon^2}{2} + \frac{\varepsilon^3}{6} + \dots
$$ {#eq:pho-end}

so the current grows as the square of the distance from the end. Then $\sqrt{D}$ is a straight line in $P$ that meets the axis at $P_\mathrm{s}$. The model of @der:pho-retarding is not Millikan's tube, but any smooth end of the current that starts with a square gives the same rule. At Millikan's largest deflections the current is 2.7 percent of the full current, so $\varepsilon$ is at most 0.23. The term $\varepsilon^3/6$ then changes the current by at most 8 percent, and it changes $P_\mathrm{s}$ much less. In @fig:pho-millikan-curves you see $\sqrt{D}$ against $P$ for the six lines, with the straight lines fitted by least squares.

::: figure fig:pho-millikan-curves {fig=q1-04-millikan-curves width=1 alt="A plot of the square root of the deflection, from 0 to 10, against the potential P of the sodium from minus 2.4 to 0.8 volts. Six groups of four or five dots, labelled 5461, 4339, 4047, 3650, 3126 and 2535 from left to right, each lie close to a straight line that falls to the right and meets the horizontal axis. The lines meet the axis at about minus 2.03, minus 1.46, minus 1.29, minus 0.89, minus 0.33 and plus 0.60 volts, marked by open circles."}
The readings of Millikan's Table I for sodium, the square root of the deflection against the potential of the sodium (dots) [@millikan1916]. These are measurements of 1916, with the misprint of the line 4339 corrected. The lines are least-squares fits; each meets the axis at the stopping reading $P_\mathrm{s}$ of its line of mercury (circles).
:::

The intercepts are $\qty{-2.029}{V}$, $\qty{-1.462}{V}$, $\qty{-1.294}{V}$, $\qty{-0.887}{V}$, $\qty{-0.332}{V}$ and $\qty{+0.595}{V}$. The frequencies follow from $\nu = c/\lambda$ with the wavelengths in air that Millikan gives: 5.4900, 6.9086, 7.4081, 8.2130, 9.5918 and $11.8275 \times 10^{14}\ \mathrm{Hz}$. The wavelength in air is shorter than in vacuum by 0.03 percent. This changes all frequencies by the same factor and the slope by 0.03 percent, far less than its uncertainty. Millikan did not take the square root. He drew the curves by hand and read where they met the axis. He gave two hundredths of a volt as his largest error.

::: example ex:pho-millikan-two (The slope from two lines)
Find $h/e$ and $h$ from the lines 5461 and 3126 only.

The two points are $(5.4900 \times 10^{14}\ \mathrm{Hz},\ \qty{-2.0293}{V})$ and $(9.5918 \times 10^{14}\ \mathrm{Hz},\ \qty{-0.3321}{V})$. The slope is

$$
\frac{h}{e} = \frac{-0.3321 - (-2.0293)}{(9.5918 - 5.4900) \times 10^{14}}\ \mathrm{V/Hz} = \frac{1.6972}{4.1018 \times 10^{14}}\ \mathrm{V/Hz} = \qty{4.1376e-15}{V.s}.
$$

With $e = \const{e}$, $h = \qty{6.629e-34}{J.s}$, 0.05 percent above the exact value. But the agreement is better than the data allow. An error of $\qty{0.02}{V}$ in each intercept, in opposite directions, changes the slope by $0.04/4.1018 \times 10^{-14} = 0.98 \times 10^{-16}$, which is 2.4 percent. Two points give a line, but no test of the line and no uncertainty from the data.
:::

## The fit

With six points, the least-squares line tests the straight line and gives the uncertainty of the slope (math3:P2, Chapter 10). Let $y_i = P_{\mathrm{s},i}$ and $x_i = \nu_i$. The line $y = a + bx$ that makes the sum of the squared residuals least has

$$
b = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}, \qquad a = \bar{y} - b\bar{x},
$$ {#eq:pho-lsq}

and with the residuals $r_i = y_i - a - bx_i$ and $s^2 = \sum r_i^2/(n - 2)$, the standard errors are

$$
\sigma_b = \frac{s}{\sqrt{\sum (x_i - \bar{x})^2}}, \qquad \sigma_a = s\sqrt{\frac{1}{n} + \frac{\bar{x}^2}{\sum (x_i - \bar{x})^2}}, \qquad \mathrm{cov}(a, b) = -\frac{\bar{x}\,s^2}{\sum (x_i - \bar{x})^2}.
$$ {#eq:pho-lsq-errors}

These formulas hold when the errors are in $y$ only, independent, and of the same size for all points. The errors of the frequencies are far smaller than those of the intercepts, so the first condition holds here.

::: experiment xp:pho-millikan (Millikan's line for sodium, 1916)
The six intercepts of @fig:pho-millikan-curves, from the readings of Millikan [@millikan1916], against the frequency give, by @eq:pho-lsq and @eq:pho-lsq-errors,

$$
b = (4.171 \pm 0.057) \times 10^{-15}\ \mathrm{V/Hz}, \qquad a = (-4.339 \pm 0.048)\ \mathrm{V},
$$

with $s = \qty{0.028}{V}$. The residuals are $+0.019$, $-0.005$, $-0.045$, $+0.026$, $+0.006$ and $+0.000$ volts, with no pattern, @fig:pho-millikan-fit. Over the range of $\qty{2.6}{V}$, from $\qty{-2.03}{V}$ to $\qty{+0.60}{V}$, the points lie within a few hundredths of a volt of a straight line. This is what Einstein's equation predicts. The line 2535, which Millikan trusted least, has the residual 0.000; the five other lines by themselves give $b = (4.170 \pm 0.107) \times 10^{-15}\ \mathrm{V/Hz}$.
:::

::: figure fig:pho-millikan-fit {fig=q1-04-millikan-fit width=1 alt="Two panels, one above the other, with the same horizontal axis, the frequency from 5 to 12.5 times 10 to the 14 hertz. Top: the stopping reading P s in volts, from minus 2.5 to 1, with six dots that rise to the right on a straight line, labelled slope 4.171 times 10 to the minus 15 volt second. The line crosses zero near 10.4 times 10 to the 14 hertz. Bottom: the residuals in volts, from minus 0.08 to 0.08, six dots scattered about a horizontal zero line, all within 0.05 of it. A shaded band about the zero line widens towards both ends; the dots at 7.4 and 8.2 lie outside it."}
Millikan's sodium: the stopping readings of the six lines of mercury against the frequency (dots), from the measurements of 1916, and the least-squares line [@millikan1916]. Below: the residuals, in volts. The shaded band shows one standard error of the fitted line, which is narrowest at the mean frequency.
:::

The slope is $h/e$. With the exact $e = \const{e}$,

$$
h = eb = (6.683 \pm 0.091) \times 10^{-34}\ \mathrm{J\,s}.
$$

The exact value is $h = \const{h}$. The fit is 0.86 percent high, which is 0.63 standard errors: the data agree with the exact value. In 1916 $e$ was not exact, and Millikan used his own value from the oil drops of 1913, $e = 4.774 \times 10^{-10}$ electrostatic units, which is $\qty{1.5924e-19}{C}$ [@millikan1913]. With that $e$ the same slope gives $h = 6.642 \times 10^{-34}\ \mathrm{J\,s}$.

Millikan himself took the slope $4.124 \times 10^{-15}\ \mathrm{V/Hz}$ from his line through the intercepts. He also took the mean $4.131 \times 10^{-15}$ of nine slopes from pairs of lines measured on other days (his Table II, in the data set). The nine values scatter with the standard deviation $0.089 \times 10^{-15}$, so their mean has the standard error $0.030 \times 10^{-15}$. He gave the final slope $4.128 \times 10^{-15}$ and, with his $e$, $h = 6.569 \times 10^{-27}\ \mathrm{erg\,s}$, which is $6.569 \times 10^{-34}\ \mathrm{J\,s}$, @fig:pho-h-values. This is 0.86 percent below the exact value. But his slope is only 0.19 percent below the exact $h/e$. Most of the difference comes from his $e$. It was 0.61 percent low, because he used a value of the viscosity of air that was too small.

::: figure fig:pho-h-values {fig=q1-04-h-values width=1 alt="A horizontal axis of h from 6.5 to 6.8 times 10 to the minus 34 joule seconds, with four rows of dots. From top to bottom: Planck 1901 at 6.55; Millikan 1916 with his e at 6.569; this fit of his data with the exact e at 6.683 with an error bar from 6.592 to 6.774; and the fit with Millikan's e at 6.642 with an error bar of the same length. A vertical dashed line at 6.626 is labelled exact."}
Values of Planck's constant: Planck's fit of 1901 to the black-body data [@planck1901], Millikan's value of 1916 [@millikan1916], and the least-squares fit of this section to his Table I, with the exact $e$ and with Millikan's $e$. The bars show one standard error of the slope only. The dashed line is the exact value of the SI.
:::

## The threshold of sodium

The line of @fig:pho-millikan-fit crosses $P_\mathrm{s} = 0$ at $\nu = -a/b = 1.040 \times 10^{15}\ \mathrm{Hz}$. By @eq:pho-millikan-line this is $\phi_\mathrm{C}/h$, the threshold of the copper gauze, not of the sodium. Millikan pushed the line up by the contact potential of $\qty{2.51}{V}$ to get the line of the sodium itself. It meets the axis at

$$
\nu_0 = -\frac{a + V_\mathrm{c}}{b} = 4.384 \times 10^{14}\ \mathrm{Hz},
$$

which is the wavelength $\qty{684}{nm}$. Millikan found $43.9 \times 10^{13}\ \mathrm{Hz}$ and $\qty{680}{nm}$ (he wrote 6800 angstroms). He also checked it from the other side. The yellow lines of mercury, and even the red line at $\qty{623.5}{nm}$, gave a current from his sodium. The work function of this surface was $\phi_\mathrm{E} = h\nu_0 = \qty{1.83}{eV}$. Tables give $\qty{2.36}{eV}$ to $\qty{2.75}{eV}$ for clean sodium. But the surface in the tube had gas on it, hours after the cut, as the changes of $V_\mathrm{c}$ show.

The uncertainty of $\nu_0$ needs care, because $a$ and $b$ come from the same six points and are correlated. By @eq:pho-lsq-errors their correlation coefficient is $-0.971$: a line that is steeper meets the axis of $P$ lower. The rule for a function of two correlated quantities (math3:P2, Chapter 10) gives

$$
\sigma_{\nu_0}^2 = \left(\frac{\partial \nu_0}{\partial a}\right)^2\sigma_a^2 + \left(\frac{\partial \nu_0}{\partial b}\right)^2\sigma_b^2 + 2\frac{\partial \nu_0}{\partial a}\frac{\partial \nu_0}{\partial b}\,\mathrm{cov}(a, b),
$$

with $\partial\nu_0/\partial a = -1/b$ and $\partial\nu_0/\partial b = (a + V_\mathrm{c})/b^2$. This gives $\sigma_{\nu_0} = 0.059 \times 10^{14}\ \mathrm{Hz}$, and the uncertainty of $\qty{0.01}{V}$ of $V_\mathrm{c}$ raises it to $0.064 \times 10^{14}\ \mathrm{Hz}$. If you leave out the last term, you get $0.130 \times 10^{14}\ \mathrm{Hz}$, twice too large. The threshold is $\nu_0 = (4.38 \pm 0.06) \times 10^{14}\ \mathrm{Hz}$, and the work function is $\phi_\mathrm{E} = (1.83 \pm 0.05)\ \mathrm{eV}$.

## Millikan's doubts

Millikan wrote that the facts had been "correctly and exactly predicted nine years ago" by Einstein. The photoelectric effect, he wrote, "materializes, so to speak, the quantity $h$" [@millikan1916]. But he called the light quantum a "bold, not to say the reckless, hypothesis". He could not see how a corpuscle of light could give the interference of light, which the wave theory explains in every detail. So he accepted the equation and not its explanation. Seven years later, the scattering of X-rays by electrons showed that the photon also carries the momentum $h/\lambda$ (Chapter 5). Then most physicists accepted it.

::: check chk:pho-millikan
1. A tube with an emitter of potassium, $\phi_\mathrm{E} = \qty{2.30}{eV}$, and a collector of copper, $\phi_\mathrm{C} = \qty{4.65}{eV}$, gets light of $\qty{365.0}{nm}$. At which potential of the emitter does the current stop?
2. Two people fit the same six points, one in volts against $10^{14}\ \mathrm{Hz}$ and one in millivolts against hertz. Do they get the same $h$?
3. Why does the correlation of $a$ and $b$ make the uncertainty of $\nu_0$ smaller here, and not larger?
:::
