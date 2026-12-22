---
title: "Moseley's law"
---

What makes iron different from copper? In 1913 the periodic table put the elements in order, but nobody knew what that order counted. Barkla knew that each element has its own K and L rays. The Braggs had a spectrometer to measure their wavelengths. In 1913 and 1914 Henry Moseley put the two together, and he measured the K and L lines of 39 elements. The frequencies followed a simple rule. It gave each element a whole number, and that number turned out to be the charge of its nucleus. This section fits Moseley's data and compares them with the values of today. Then it reads the gaps in his list.

## Moseley's method

Moseley worked first at Manchester and then at Oxford [@moseley1913; @moseley1914]. He used the method of the Braggs, with a photographic plate in place of the ionization chamber. One crystal of potassium ferrocyanide, with the spacing $d = \qty{0.8454}{nm}$, served for all his measurements. To compare many elements, he needed to change the target quickly. So the targets sat on a small trolley inside the X-ray tube. He pulled it to and fro with a silk fishing line, and each element came in turn under the cathode rays. He never had to open the tube. On the plate each line of the target made a sharp line at its own Bragg angle. Put the plates of neighbouring elements one above the other, @fig:xry-moseley-ladder. From each element to the next, the lines step to shorter wavelengths like the rungs of a ladder.

::: figure fig:xry-moseley-ladder {fig=q1-05-moseley-ladder width=1 interactive=moseley-ladder alt="Ten horizontal strips, one above the other, labelled from top to bottom Ca 20, Ti 22, V 23, Cr 24, Mn 25, Fe 26, Co 27, Ni 28, Cu 29 and Zn 30, with a horizontal axis below them, the wavelength from 120 to 350 picometres. Each strip has a thick dark line labelled alpha and, to its left, a thinner line labelled beta; the strip of Mn has only the alpha line. From Ca at the top to Zn at the bottom the two lines move to the left, by smaller steps at the bottom. Between Ca and Ti a gap is left, labelled Sc 21 not measured."}
Moseley's K lines of calcium to zinc, redrawn as the strips of his photographs [@moseley1914]. The lines are at the wavelengths of his table. The lines alpha and beta move to shorter wavelengths from each element to the next. The beta line of manganese is left out, because the printed value cannot be right. In the moving version you step along $Z$, and the point of the element is added to the plot of $\sqrt{\nu}$ against $Z$.
:::

The wavelengths change smoothly from element to element, but the steps are not equal. Is there a quantity that grows by the same step each time? Moseley found one in the square root of the frequency, $\sqrt{\nu} = \sqrt{c/\lambda}$.

## The square root of the frequency

For the K-alpha line, Moseley compared $\sqrt{\nu}$ with the Rydberg frequency of hydrogen, $\nu_\mathrm{R} = R_\infty c = \qty{3.28984e15}{Hz}$, and formed the number
$$
Q_\mathrm{K} = \sqrt{\frac{\nu}{\frac{3}{4}\nu_\mathrm{R}}}.
$$ {#eq:xry-qk}
For aluminium, $Q_\mathrm{K} = 12.05$; for silicon, 13.04; for calcium, 19.00; for zinc, 29.01. The numbers step by one from each element to the next. And each is one less than the place of the element in the periodic table. Aluminium is the thirteenth element, and zinc the thirtieth.

Why $\frac{3}{4}$, and why one less? Bohr's model of the atom gave the answer in 1913, and Chapter 8 derives it. A single electron bound to a nucleus of charge $Ze$ has the energy levels
$$
E_n = -\frac{h\nu_\mathrm{R}Z^2}{n^2}, \qquad n = 1, 2, 3, \ldots,
$$ {#eq:xry-bohr-levels}
where $h\nu_\mathrm{R} = \qty{13.606}{eV}$ is the Rydberg energy. With $Z = 1$, the differences of these levels give the frequencies $\nu_\mathrm{R}(1/2^2 - 1/n^2)$ of Balmer's lines of hydrogen (@eq:cri-balmer). Take this formula as given for now.

The K-alpha line is the jump of an electron from the L shell, $n = 2$, into a hole in the K shell, $n = 1$. Before the jump, one electron is left in the K shell. For most of the time it sits between the nucleus and the L electron. So it hides one unit of the charge of the nucleus, and the jumping electron sees about $(Z - 1)e$. With $Z - 1$ in place of $Z$ in @eq:xry-bohr-levels,
$$
h\nu_{\mathrm{K}\alpha} = h\nu_\mathrm{R}(Z - 1)^2\left(\frac{1}{1^2} - \frac{1}{2^2}\right) = \frac{3}{4}h\nu_\mathrm{R}(Z - 1)^2.
$$ {#eq:xry-moseley}
In electronvolts this is $E_{\mathrm{K}\alpha} = \qty{10.204}{eV} \times (Z - 1)^2$, and in Moseley's form $\sqrt{\nu} = \sqrt{\frac{3}{4}\nu_\mathrm{R}}\,(Z - 1)$, which is $Q_\mathrm{K} = Z - 1$.

::: law law:xry-moseley (Moseley's law) {evidence=xp:xry-moseley lean="none: an empirical law tested by measurement; the screening argument is a model, not a theorem"}
The frequency of a characteristic X-ray line of an element grows with its atomic number $Z$ as $\nu = A(Z - b)^2$. Here $A$ and $b$ are constants of the line. For K-alpha, $A = \frac{3}{4}\nu_\mathrm{R}$ and $b \approx 1$, @eq:xry-moseley; for L-alpha, $A = \frac{5}{36}\nu_\mathrm{R}$ and $b \approx 7.4$. The law is approximate. For K-alpha it holds within 0.6 percent from potassium to zinc. The error grows for lighter and for heavier elements, to 2.3 percent at silver.
:::

This is **Moseley's law**. The L lines follow it too. For L-alpha Moseley found $\sqrt{\nu/(\frac{5}{36}\nu_\mathrm{R})} \approx N - 7.4$ [@moseley1914]. The factor $\frac{5}{36} = \frac{1}{2^2} - \frac{1}{3^2}$ is that of a jump from $n = 3$ to $n = 2$. More electrons screen the L electron that falls, so its $b$ is larger.

::: example ex:xry-fe-cu (The K-alpha lines of iron and copper)
Use @eq:xry-moseley to predict the energy and the wavelength of the K-alpha line of iron, $Z = 26$, and of copper, $Z = 29$. Compare with the NIST database.

For iron, $E = \qty{10.2043}{eV} \times 25^2 = \qty{6377.7}{eV}$, and $\lambda = hc/E = \qty{1239.84}{eV.nm}/\qty{6377.7}{eV} = \qty{194.40}{pm}$. For copper, $E = \qty{10.2043}{eV} \times 28^2 = \qty{8000.1}{eV}$, and $\lambda = \qty{154.98}{pm}$.

The NIST database gives K-alpha 1 and K-alpha 2 of iron at $\qty{6404.01}{eV}$ and $\qty{6391.03}{eV}$ [@deslattes2003]. Their mean for the weights 2 and 1 is $\qty{6399.7}{eV}$. For copper the mean is $\qty{8041.2}{eV}$. So the law is 0.34 percent low for iron and 0.51 percent low for copper. A screening of exactly one charge and the levels of @eq:xry-bohr-levels are not the whole story. But with no adjustable constant, they give the line to better than one percent.
:::

::: example ex:xry-identify (Which element is the target?)
A target gives a K-alpha line at $\qty{229.1}{pm}$. Which element is it?

The energy is $E = \qty{1239.84}{eV.nm}/\qty{0.2291}{nm} = \qty{5411.8}{eV}$. By @eq:xry-moseley, $(Z - 1)^2 = 5411.8/10.2043 = 530.35$, so $Z - 1 = 23.03$ and $Z = 24.03$. The atomic number is a whole number, so $Z = 24$, and the target is chromium. The fraction $0.03$ is the error of the law, and the rounding absorbs it.
:::

## Moseley's ladder

::: experiment xp:xry-moseley (The K and L lines from aluminium to gold, 1913 and 1914)
Moseley measured the K-alpha lines of 21 elements, from aluminium ($N = 13$) to silver ($N = 47$) [@moseley1913; @moseley1914]. He also measured the L-alpha lines of 24 elements, from zirconium ($N = 40$) to gold ($N = 79$). His tables give the wavelengths in units of $10^{-8}$ cm and the numbers $Q_\mathrm{K}$ and $Q_\mathrm{L}$. He wrote that $Q_\mathrm{K} = N - 1$ to a good approximation, except for the shortest wavelengths, which drift away from it. For the L lines he wrote $Q_\mathrm{L} = N - 7.4$, with a systematic deviation. The data set `data/Q1/moseley1914` holds both tables. The data set `data/Q1/nist-xray` holds the energies of the same lines from the NIST database [@deslattes2003].
:::

Plot $\sqrt{\nu}$ against $N$ for all the lines, and they fall on two straight lines, one for K and one for L, @fig:xry-moseley-fit. Moseley took the order of the elements from their atomic weights. Where the line needed a place with no known element, he left that place empty. He called the whole number $N$ the **atomic number** of the element. It is the number of units of positive charge on its nucleus, and its place in the periodic table. Rutherford had found the nucleus in 1911 (Chapter 6). In 1913 van den Broek proposed that its charge in units of $e$ is the place of the element in the table. Moseley's lines measured that charge, element by element [@moseley1914].

::: figure fig:xry-moseley-fit {fig=q1-05-moseley-fit width=1 alt="A plot of the square root of the frequency, in units of 10 to the 8 per square root of a second, from 0 to 25, against the atomic number Z from 10 to 80. Twenty-one dots labelled K alpha rise steeply from Z equal to 13 to 47, close to a straight line. Twenty-four open circles labelled L alpha rise less steeply from Z equal to 40 to 79, close to a second straight line. Four vertical dotted lines at Z equal to 43, 61, 72 and 75 are labelled with these numbers."}
Moseley's data: the square root of the frequency of the K-alpha line (dots) and of the L-alpha line (circles) against the atomic number [@moseley1914]. Each series has its least-squares line. The dotted lines mark the four numbers from 13 to 79 with no element known in 1914.
:::

The ladder also settled the order of the elements where the weights and the chemistry disagree. Cobalt has the atomic weight 58.93 and nickel 58.69. So the order of the weights puts nickel first, but the chemistry of the two puts cobalt first. Moseley's lines put cobalt at 27 and nickel at 28. In the order of the weights, the two points would lie 0.5 off the line, on opposite sides. All the other points of the K series lie within 0.16 of it. In the same way the lines put argon before potassium and tellurium before iodine, against their weights [@moseley1914].

## The fit

::: lab lab:xry-moseley-fit (Fit Moseley's line and compare it with today's values) {kind=data data=moseley1914}
*Goal.* How well do Moseley's own data obey his law? Fit a straight line $\sqrt{\nu} = a + bZ$ to his K-alpha lines. Find the slope $b$ and the crossing $Z_0 = -a/b$ with their uncertainties. Then compare them with @eq:xry-moseley and with the values of today.

*Data.* The file `data/Q1/moseley1914/extract/k-series.csv` gives the wavelength of K-alpha for 21 elements [@moseley1914]. With $\nu = c/\lambda$, each gives a point $(Z_i, \sqrt{\nu_i})$; the unit of $\sqrt{\nu}$ here is $\qty{1e8}{Hz^{1/2}}$. The file `data/Q1/nist-xray/extract/xray-energies.csv` gives K-alpha 1 and K-alpha 2 of the same elements [@deslattes2003]. Moseley's spectrometer did not separate the two lines, so compare with their mean for the weights 2 and 1. His table gives no uncertainties for his wavelengths. So the fit gives all points the same weight and takes the scatter from the residuals.

*Analysis.*

1. Fit the line by least squares (math3:P2, Chapter 10). The slope and the intercept have the standard errors $\sigma_b$ and $\sigma_a$. Their covariance is $\operatorname{cov}(a, b) = -\bar{Z}\sigma_b^2$, where $\bar{Z}$ is the mean of the $Z_i$.
2. The crossing $Z_0 = -a/b$ depends on both $a$ and $b$. These two are correlated, so the variance of $Z_0$ is
$$
\sigma_{Z_0}^2 = \frac{\sigma_a^2}{b^2} + \frac{a^2\sigma_b^2}{b^4} + \frac{2a}{b^3}\operatorname{cov}(a, b).
$$ {#eq:xry-z0-var}
3. Compare $b$ with $\sqrt{\frac{3}{4}\nu_\mathrm{R}} = 0.49673$ in the same unit, and $Z_0$ with 1.
4. Repeat the fit with the ten elements from calcium to zinc only, and with the NIST values at the same 21 values of $Z$. Look at the residuals of each fit.

*Results.* All 21 points give $b = 0.5042 \pm 0.0016$ and $a = -0.660 \pm 0.049$, with the standard deviation $s = 0.075$ of the residuals. Then $Z_0 = 1.31 \pm 0.09$; without the covariance term the uncertainty would be 0.097. The largest residuals are at the short wavelengths: molybdenum, $-0.124$, and ruthenium, $+0.153$. The ten points from calcium to zinc agree far better. They give $b = 0.4983 \pm 0.0009$ and $Z_0 = 1.08 \pm 0.045$, with residuals no larger than 0.018. This slope is 0.32 percent above the slope of @eq:xry-moseley, which is 1.7 standard errors. And $Z_0$ is 1.8 standard errors above 1. The NIST values at the same 21 values of $Z$ give $b = 0.5040 \pm 0.0008$ and $Z_0 = 1.26 \pm 0.05$. But their residuals do not scatter at random, @fig:xry-moseley-residuals. They are positive at both ends and negative in the middle: $+0.076$ at aluminium, $-0.041$ at zinc and $+0.064$ at silver.

*Doubts.* A pattern in the residuals means that the model is not right. Then the standard errors of the fit do not give the real uncertainty, because they assume random scatter. The errors of the NIST values are far smaller than these residuals, so the curvature is real. The line of @eq:xry-moseley is an approximation, and the slope of the best line depends on the range of $Z$ that you fit. Moseley saw the curvature himself. What about his own errors? From aluminium to zinc his wavelengths are longer than the values of today by 0.17 to 0.59 percent. The mean is 0.39 percent. An offset of one sign at every element points to an error common to all his lines. The spacing $d$ of his crystal is such an error, because it enters every wavelength as a factor. From yttrium to silver his errors run from $-1.0$ to $+1.4$ percent. These lines reflect at small angles, where a small error of the angle is a large error of the wavelength.
:::

::: figure fig:xry-moseley-residuals {fig=q1-05-moseley-residuals width=1 alt="A plot of the residual of the square root of the frequency, from minus 0.2 to 0.2 in units of 10 to the 8 per square root of a second, against the atomic number from 10 to 50, with a horizontal line at zero. Twenty-one dots labelled NIST lie on a smooth curve shaped like a U: about plus 0.08 at Z equal to 13, below zero from Z equal to 20 to 41 with the lowest point near minus 0.04 at Z equal to 30, and back to plus 0.06 at Z equal to 47. Twenty-one open circles labelled Moseley lie near the dots from Z equal to 13 to 30, a little below them, and scatter from minus 0.14 to plus 0.13 from Z equal to 39 to 47."}
The residuals from one line, the least-squares line fitted to the NIST values of K-alpha at Moseley's 21 elements [@deslattes2003]. The dots are the NIST values themselves, and the circles are Moseley's values [@moseley1914]. The smooth U of the dots is the curvature of the law. The scatter of the circles at large $Z$ is the error of his measurements.
:::

## The gaps

Look again at @fig:xry-moseley-fit: the line has empty places. From aluminium to gold, Moseley found known elements at every number but three. These were 43, between molybdenum and ruthenium; 61, between neodymium and samarium; and 75, between tungsten and osmium. He wrote that three elements, and only three, should still exist in that range [@moseley1914]. Their X-ray spectra could be predicted. Element 75, rhenium, was found in 1925. Elements 43 and 61 have no stable isotope. Technetium was first made in 1937, and promethium was found in 1945 among the products of fission.

A fourth gap was hidden. Welsbach had claimed to split thulium into two elements, so Moseley gave thulium two places [@moseley1914]. The elements after thulium moved up by one place, and the number 72 seemed taken. In 1923 Dirk Coster and George de Hevesy found new X-ray lines in ores of zirconium. The lines were at the places that Moseley's law gives for $Z = 72$. They named the element hafnium [@coster1923]. The law that had shown the gap also found the element that filled it.

::: check chk:xry-moseley
1. Use @eq:xry-moseley to find the energy of the K-alpha line of nickel, $Z = 28$, in keV.
2. A K-alpha line has the energy $\qty{17.44}{keV}$. Find $Z$.
3. Moseley's points for cobalt and nickel would lie far off the line if the two were in the order of their atomic weights. Why does that show that $Z$, and not the weight, sets the X-ray spectrum?
:::
