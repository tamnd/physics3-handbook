---
title: The 1913 data against the formula
---

Section 4 ends with a formula that makes three predictions: the count falls as $1/\sin^4(\theta/2)$, grows as $Z^2$ and falls as $1/K^2$. A formula is only as good as the counts that test it. In 1913 Geiger and Marsden tested each factor of @eq:rth-rutherford in turn, with the thickness of the foil as a fourth test [@geiger1913]. This section takes their seven tables and asks how well each factor holds.

## The experiment

The counts of 1909 came from thick plates that turned particles back at many depths. A test of the formula needs thin foils, a narrow beam and a screen at a known angle.

::: experiment xp:rth-gm1913 (Geiger and Marsden's test of the formula, 1913)
A source R of radium emanation or of radium C sat in a tube, @fig:rth-opening. A slit D let a narrow pencil of alpha particles fall on a foil F, about $\qty{2.5}{cm}$ away. The box B, with the microscope M and its zinc sulphide screen S, turned around the foil on a ground joint. So the screen saw the foil from any angle between $5°$ and $150°$, at about $\qty{1.6}{cm}$. The box was pumped out, so the air did not slow or turn the particles. An observer counted the flashes through the microscope. Over the whole work they counted more than 100 000 flashes [@geiger1913]. The source decayed during a run, so every count was scaled to the same strength of the source. The counts with no foil, a few per minute, were taken away. The seven tables are the data set `data/Q1/geiger-marsden1913`.
:::

The tables give counts per minute after these corrections, not raw counts. A count of $N$ flashes is uncertain by about $\sqrt{N}$, so a count of 100 is uncertain by 10 percent. The counts of one table share one source and one foil, so their ratios are free of both.

## The angle

Do the counts follow the shape of the law? At a fixed energy and foil, @eq:rth-detector and @eq:rth-rutherford give $N \propto 1/\sin^4(\theta/2)$, so the product $N\sin^4(\theta/2)$ should be the same at every angle. Table II of the paper gives this product for a gold foil and a silver foil at eleven angles from $15°$ to $150°$.

::: lab lab:rth-gm1913-angle (Test the angle law with the counts of 1913) {kind=data data=geiger-marsden1913}
*Goal.* Find the power $p$ in $N \propto 1/\sin^p(\theta/2)$ from the counts of Geiger and Marsden, and compare it with the 4 of @eq:rth-rutherford.

*Data.* The file `data/Q1/geiger-marsden1913/extract/table2-angle.csv` gives the counts per minute of the first series of Table II, after the corrections of @xp:rth-gm1913 [@geiger1913]. The gold foil was $\qty{0.3}{cm}$ of air equivalent, about $\qty{0.6}{\micro m}$ thick.

| $\theta$ | $150°$ | $135°$ | $120°$ | $105°$ | $75°$ | $60°$ | $45°$ | $37.5°$ | $30°$ | $22.5°$ | $15°$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $1/\sin^4(\theta/2)$ | 1.15 | 1.38 | 1.79 | 2.53 | 7.25 | 16.0 | 46.6 | 93.7 | 223 | 690 | 3445 |
| Gold $N$ | 33.1 | 43.0 | 51.9 | 69.5 | 211 | 477 | 1435 | 3300 | 7800 | 27300 | 132000 |
| Gold $N\sin^4(\theta/2)$ | 28.8 | 31.2 | 29.0 | 27.5 | 29.1 | 29.8 | 30.8 | 35.3 | 35.0 | 39.6 | 38.4 |

The rows $1/\sin^4(\theta/2)$ and $N\sin^4(\theta/2)$ are as printed in the paper. A reader who computes them gets other values in some columns, such as 1.37, 1.78, 2.52 and 7.28 at $135°$, $120°$, $105°$ and $75°$.

*Analysis.*

1. Take the logarithm of the law: $\ln N = c + p\ln\left(1/\sin(\theta/2)\right)$. On these axes the law is a straight line with the slope $p$.
2. Fit the line to the eleven points by least squares (math3:P2, Chapter 10). Find $p$, its standard error, and the scatter $s$ of the points about the line.
3. Repeat the fit with the seven points from $45°$ to $150°$ only.
4. Do the same for the silver foil, whose counts are in the same file.

*Results.* The gold counts fall by a factor of 3988, from 132 000 at $15°$ to 33.1 at $150°$. The fit of all eleven points gives $p = 4.163 \pm 0.027$, with $s = 0.058$, @fig:rth-gm1913-angle. The seven points from $45°$ give $p = 4.039 \pm 0.053$, within one standard error of 4. For silver the two fits give $4.229 \pm 0.046$ and $4.089 \pm 0.048$. Over the large angles the law holds to about 1 percent in the power.

*Doubts.* The product $N\sin^4(\theta/2)$ for gold stays between 27.5 and 31.2 from $45°$ to $150°$, but it rises to 39.6 at $22.5°$. This rise is not random scatter, and it pulls the power of the full fit above 4. At small angles the pencil of particles is not narrow compared with the angle. The authors corrected the counts there by up to 20 percent for the width of the pencil, and this correction is itself uncertain. A second series, with a thinner gold foil and a narrower pencil, reached down to $5°$. It gives $p = 3.91 \pm 0.05$ from $5°$ to $30°$, below 4. Joined at the three common angles, the two series span a factor of about 280 000 from $5°$ to $150°$; the formula gives 240 000.
:::

::: figure fig:rth-gm1913-angle {fig=q1-06-gm1913-angle width=1 alt="Two panels. Panel a: a plot on logarithmic axes of the counts per minute, from 10 to 1 000 000, against one over the sine to the fourth of half the angle, from 1 to 10 000. Eleven dots for gold and eleven open circles for silver lie close to two parallel straight lines of slope one. The gold dots go from about 33 at the left to 132 000 at the right, and the silver circles lie a little lower. Panel b: the product of the count and the sine to the fourth of half the angle, divided by its mean from 45 to 150 degrees, against the angle from 0 to 150 degrees. A dashed horizontal line is at 1. The points lie near 1 from 45 to 150 degrees and rise to about 1.3 for gold and 1.5 for silver at 15 and 22.5 degrees."}
The counts of Geiger and Marsden (1913) for gold (dots) and silver (circles), Table II, first series [@geiger1913]. (a) The counts against $1/\sin^4(\theta/2)$ on logarithmic axes; the lines have the slope 1 of @eq:rth-rutherford. (b) $N\sin^4(\theta/2)$ divided by its mean from $45°$ to $150°$. The rise at small angles is where the authors corrected most for the width of the pencil.
:::

The angle law holds over a factor of about 280 000 in the count, with one free number, the overall scale. Thomson's atom gives a share that falls as $\exp(-\theta^2/\theta_0^2)$, @eq:rth-rayleigh, and no exponential can follow these points.

## Thickness, weight and speed

The angle test checks the shape of the law. Three more tests check the factors in front of it: the number of nuclei $nt$, the charge $Z$ and the energy $K$.

The count should grow as the thickness $t$ of the foil, by @eq:rth-detector, as long as each particle is turned by at most one nucleus. Table III gives the counts at one angle for one to nine gold foils, @fig:rth-gm1913-tests a. Their thickness is given in centimetres of air equivalent: the layer of air that slows the particles as much. For gold, $\qty{1}{cm}$ of air is about $\qty{2.1}{\micro m}$. A line through the origin fits the five points with the slope 158.3 counts per minute per centimetre of air. The largest residual is $-6.7$ for eight foils, about 5 percent of the count. A line with a free intercept gives $5.5 \pm 3.7$ at zero thickness, within 1.5 standard errors of zero. So the count grows in proportion to the thickness, from $\qty{0.23}{\micro m}$ to $\qty{1.9}{\micro m}$ of gold.

The count should grow as $Z^2$, the square of the charge of the nucleus. In 1913 the charge was not known, so the authors tested Rutherford's guess that it is in proportion to $A$. They compared foils of the same air equivalent. By a rule of the time, an atom slows alpha particles in proportion to $\sqrt{A}$. So a foil of the same air equivalent holds atoms in proportion to $1/\sqrt{A}$. The count then goes as $A^2/\sqrt{A} = A^{3/2}$. Table VI gives the counts for six metals and for carbon, as paraffin wax, @fig:rth-gm1913-tests b. A fit of $\ln N$ against $\ln A$ gives the slope $1.386 \pm 0.035$, near the predicted 1.5. The six metals by themselves give $1.43 \pm 0.05$. So the count per atom grows about as $A^{1.9}$, close to $A^2$, and the charge of the nucleus grows about as $A$.

The count should fall as $1/K^2$, that is as $1/v^4$. The authors slowed the particles with sheets of mica, and found their speed from the range in air that was left. Table VII gives the counts for seven speeds, from no mica to six sheets, @fig:rth-gm1913-tests c. Over this range $1/v^4$ changes by a factor of 9.22, and the counts by a factor of 10.3. A fit of $\ln N$ against $\ln(1/v^4)$ gives the slope $1.062 \pm 0.046$, against the predicted 1. The product $Nv^4$ in the units of the table lies between 22.3 and 28.5.

::: figure fig:rth-gm1913-tests {fig=q1-06-gm1913-tests width=1 alt="Three panels. Panel a: counts per minute, from 0 to 160, against the thickness of the gold foil in centimetres of air, from 0 to 1. Five dots lie close to a straight line from the origin. Panel b: on logarithmic axes, counts from 30 to 4000 against the atomic weight from 10 to 300. Seven dots labelled C, Al, Cu, Ag, Sn, Pt and Au rise close to a dashed line of slope three halves. Panel c: on logarithmic axes, counts from 20 to 400 against one over the speed to the fourth, relative, from 1 to 10. Seven dots rise close to a dashed line of slope one."}
The three other tests of Geiger and Marsden (1913) [@geiger1913]. (a) Gold foils at $25°$: the count against the thickness, with the line through the origin (Table III). (b) Foils of the same air equivalent, $\qty{0.6}{cm}$: the count against the atomic weight, with a line of slope $3/2$ (Table VI). (c) Particles slowed by mica: the count against $1/v^4$, relative to the speed with no mica, with a line of slope 1 (Table VII).
:::

## The charge of the nucleus

The tests above use ratios, so they do not need the strength of the source. To find $Z$ itself, the authors also measured the number of particles in the beam. They counted the flashes of the source directly, or found the number from its gamma rays. The screens showed only about 85 percent of the particles, and the counts were corrected for this.

::: example ex:rth-gm-charge (The charge of gold from one count)
A gold foil of $\qty{0.1}{cm}$ air equivalent, $\qty{2.1e-7}{m}$ thick, turned a share $3.7 \times 10^{-7}$ of the alpha particles of radium C onto a screen of $\qty{1}{mm^2}$. The screen stood $\qty{1}{cm}$ from the foil at $45°$ [@geiger1913]. The authors took the speed $\qty{2.06e7}{m/s}$. Find $Z$.

*Solution.* The screen sees $\Delta\Omega = \qty{1e-6}{m^2}/(\qty{0.01}{m})^2 = \qty{0.01}{sr}$. With @eq:rth-number-density, $nt = \qty{5.907e28}{m^{-3}} \times \qty{2.1e-7}{m} = \qty{1.2405e22}{m^{-2}}$. By @eq:rth-detector,
$$
\frac{\mathrm{d}\sigma}{\mathrm{d}\Omega} = \frac{3.7 \times 10^{-7}}{nt\,\Delta\Omega} = \qty{2.983e-27}{m^2/sr} = \qty{29.8}{b/sr}.
$$
@eq:rth-rutherford with $\sin^4 22.5° = 0.021447$ gives $(d/4)^2 = \qty{0.6397}{b}$, so $d = \qty{32.0}{fm}$. The speed gives $K = mv^2/2 = \qty{8.80}{MeV}$. With $d = 2Ze^2/(4\pi\varepsilon_0K)$ and $e^2/(4\pi\varepsilon_0) = \qty{1.440}{MeV.fm}$, $Z = dK/(2 \times \qty{1.440}{MeV.fm}) = 97.7$. The authors wrote that the charge is about half the atomic weight, 98.5, and probably correct to 20 percent. The alpha particles of radium C have $\qty{7.69}{MeV}$ by today's tables, not $\qty{8.80}{MeV}$. With this energy the same count gives $Z = 85$, 8 percent above 79.
:::

Rutherford's guess that $Z$ is about $A/2$ made way for the atomic number in the same year. Moseley's X-ray lines put the elements in a row by a whole number $Z$, @sec:xry-moseley. This number was taken to be the charge of the nucleus. In 1920 James Chadwick measured the charge directly, with alpha particles and foils of platinum, silver and copper [@chadwick1920]. He found $77.4 \pm 1.0$, $46.3 \pm 1.0$ and $29.3 \pm 0.5$, where the atomic numbers are 78, 47 and 29. So the charge of the nucleus is the atomic number, to about 1 percent.

::: check chk:rth-data
1. Why does a test of the angle law not need the number of particles in the beam?
2. A foil of the same air equivalent holds fewer atoms of a heavy element than of a light one. Why?
3. The count of 1913 at $150°$ is 33.1 per minute. How long must one count to know it to 5 percent?
:::
