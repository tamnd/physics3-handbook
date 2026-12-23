---
title: Radiation in a hot cavity
---

Look into a kiln or a coal fire through a small hole. Inside, the walls and the objects glow with one colour, and the edges of the objects are hard to see. The light in a closed hot space does not depend on what the walls are made of. This section applies the equipartition theorem of @sec:cri-equipartition to that light, and the theorem gives a result that is not only wrong but infinite.

## Light in a closed box

Take a closed box with walls at the temperature $T$. The walls send out light and take it in, and after some time the light in the box and the walls are in equilibrium. This light is **cavity radiation**. In 1860 Gustav Kirchhoff showed from the second law of thermodynamics that its colour and its energy per unit volume depend only on $T$. They do not depend on the material or on the shape of the walls. Suppose that they did. Then two cavities at the same temperature, joined through a filter, could send energy from one to the other without work. The second law forbids that. So cavity radiation is a property of light and temperature only, and a theory of light and heat must predict it.

A small hole in the wall lets out a sample of the radiation without changing it much. The kiln of the opening paragraph is such a cavity, and @fig:cri-opening shows the light of hot bodies that are near to it.

## Standing waves in a box

To apply equipartition, we count the ways the field in the box can move. A string fixed at both ends vibrates as a sum of its harmonics (M2). In the same way, the field in a closed box with conducting walls is a sum of standing waves, the normal modes of the box. In @fig:cri-cavity-waves you see the first three modes along one edge of the box.

::: figure fig:cri-cavity-waves {fig=q1-01-cavity-waves width=0.8 alt="A box of width L drawn as two vertical walls. Between the walls three standing waves, one above the other: one half wavelength, two half wavelengths and three half wavelengths fit between the walls. Each wave is zero at both walls. Labels give n equals 1, 2 and 3."}
The first three standing waves between two conducting walls a distance $L$ apart. The electric field along the walls is zero there, so a whole number $n$ of half wavelengths fits between them: $\lambda = 2L/n$.
:::

In a cube of side $L$, a mode has a whole number of half wavelengths along each edge. Its wave vector has the components

$$
k_x = \frac{n_x\pi}{L}, \qquad k_y = \frac{n_y\pi}{L}, \qquad k_z = \frac{n_z\pi}{L},
$$ {#eq:cri-mode-k}

with $n_x$, $n_y$, $n_z$ positive whole numbers. The frequency of the mode is $\nu = ck/(2\pi)$, where $k = \sqrt{k_x^2 + k_y^2 + k_z^2}$. Each set of three numbers gives two modes, because light has two independent directions of polarization at right angles to $\boldsymbol{k}$.

::: derivation der:cri-mode-count (Counting the modes)
Draw each mode as a point $(k_x, k_y, k_z)$ in a space of wave vectors, @fig:cri-k-space. The points lie on a cubic lattice with spacing $\pi/L$ in the octant where all three components are positive. Each point takes up a volume $(\pi/L)^3$ of that space.

The modes with a frequency below $\nu$ are the points inside the sphere of radius $K = 2\pi\nu/c$. When $K$ is much larger than $\pi/L$, we can count them by volume. Their number is the volume of one eighth of the sphere divided by the volume per point, times 2 for the two polarizations:

$$
N(\nu) = 2 \times \frac{1}{8}\,\frac{4\pi K^3/3}{(\pi/L)^3} = \frac{VK^3}{3\pi^2} = \frac{8\pi V\nu^3}{3c^3},
$$ {#eq:cri-mode-number}

where $V = L^3$ is the volume of the box. The number of modes per unit volume, per unit frequency, is the derivative of $N/V$:

$$
g(\nu) = \frac{1}{V}\frac{\mathrm{d}N}{\mathrm{d}\nu} = \frac{8\pi\nu^2}{c^3}.
$$ {#eq:cri-mode-density}
:::

The function $g(\nu)$ of @eq:cri-mode-density is the **density of modes**. It does not depend on $L$. A box twice as wide has eight times as many modes in each range of frequency, but also eight times the volume. A box of any other shape gives the same $g(\nu)$ when it is large compared with the wavelength. The density grows as $\nu^2$, because the shell of the sphere of radius $K$ grows as $K^2$.

::: figure fig:cri-k-space {fig=q1-01-k-space width=0.8 interactive=cavity-modes alt="The positive octant of the space of wave vectors, drawn as a square grid of points in the k x, k y plane with spacing pi over L. A quarter circle of radius K is drawn about the origin. The points inside the quarter circle are filled and those outside are open. A thin shell between K and K plus d K is shaded."}
The modes of a cube as points of a lattice in the space of wave vectors, here the slice $k_z = \pi/L$. The modes with a frequency below $\nu$ lie inside the sphere of radius $K = 2\pi\nu/c$. The shaded shell holds the modes between $\nu$ and $\nu + \mathrm{d}\nu$, and its volume grows as $K^2$.
:::

@eq:cri-mode-number replaces a count of points by a volume. @fig:cri-mode-count tests it by counting the points with a computer. For $R = KL/\pi = 5$ the count is $0.58$ of the formula, because the points on the faces of the octant are missing. For $R = 40$ it is $0.94$, and the error falls as $1/R$. For visible light in a box of $\qty{1}{cm}$, $R$ is about $40\,000$.

::: figure fig:cri-mode-count {fig=q1-01-mode-count width=0.8 alt="A log-log plot of the number of lattice points with positive whole coordinates inside a sphere of radius R, against R from 2 to 50. Dots from the exact count lie a little below a straight line of slope 3, the formula pi R cubed over 6, and come closer to it as R grows."}
The number of lattice points with $n_x, n_y, n_z \ge 1$ and $n_x^2 + n_y^2 + n_z^2 \le R^2$ (dots), counted by a computer, and the volume $\pi R^3/6$ of one eighth of the sphere (line). The ratio is $0.58$ at $R = 5$ and $0.94$ at $R = 40$.
:::

::: example ex:cri-modes-green (How many modes of green light?)
How many modes does a box of $\qty{1}{cm^3}$ have with wavelengths between $\qty{500}{nm}$ and $\qty{501}{nm}$?

With $\nu = c/\lambda$, @eq:cri-mode-number gives the number of modes with a wavelength below $\lambda$ as $N = 8\pi V/(3\lambda^3)$. Then

$$
\Delta N = \frac{8\pi V}{3}\left(\frac{1}{\lambda_1^3} - \frac{1}{\lambda_2^3}\right) = \frac{8\pi \times \qty{1e-6}{m^3}}{3}\left(\frac{1}{(\qty{500e-9}{m})^3} - \frac{1}{(\qty{501e-9}{m})^3}\right) = 4.0 \times 10^{11}.
$$

A box the size of a sugar cube has four hundred thousand million modes in a band of green light one nanometre wide.
:::

## The Rayleigh-Jeans law

Each mode is a field that oscillates as a harmonic oscillator. Its energy has two quadratic terms, one in the electric field and one in the magnetic field. They play the parts of the kinetic and the potential energy of a mass on a spring. So the equipartition theorem gives each mode a mean energy $2 \times \frac{1}{2}k_\mathrm{B}T = k_\mathrm{B}T$, if the radiation is in equilibrium with the walls. Multiply by the density of modes, and the energy per unit volume, per unit frequency, is

$$
u_\nu = \frac{8\pi\nu^2}{c^3}\,k_\mathrm{B}T.
$$ {#eq:cri-rayleigh-jeans}

This is the **Rayleigh-Jeans law**. Lord Rayleigh found its form in 1900 [@rayleigh1900], and James Jeans corrected its constant factor in 1905 [@jeans1905]. It follows from two results of classical physics with no free constant: the modes of Maxwell's equations and the equipartition theorem.

::: law law:cri-rayleigh-jeans (The Rayleigh-Jeans law) {evidence=xp:cri-firas lean="none: a classical prediction that holds only when the frequency is low enough; the volume compares it with data, and Planck's law replaces it in Chapter 3"}
Take cavity radiation in equilibrium at the temperature $T$. Classical physics predicts that it has the energy $u_\nu\,\mathrm{d}\nu = (8\pi\nu^2/c^3)\,k_\mathrm{B}T\,\mathrm{d}\nu$ per unit volume between the frequencies $\nu$ and $\nu + \mathrm{d}\nu$. Measurements agree with it only in the limit of low frequency, for radiation at $\qty{2.7}{K}$ below a few gigahertz. At higher frequencies the prediction is too large, and the error grows with the frequency.
:::

Light that comes out of a small hole carries the energy density $u_\nu$ with the speed $c$, spread over all directions. Chapter 3 shows that the power per unit area of the hole, per unit frequency, per unit solid angle, is $B_\nu = cu_\nu/(4\pi)$. For the Rayleigh-Jeans law

$$
B_\nu = \frac{2\nu^2 k_\mathrm{B}T}{c^2}.
$$ {#eq:cri-rj-radiance}

## A test with the sky

The best measured cavity radiation is not in a kiln. The whole universe is filled with radiation left from a time when it was hot and dense, the cosmic microwave background. The instrument FIRAS on the satellite COBE measured its spectrum from 1989 to 1990 against a cavity of known temperature on board.

::: experiment xp:cri-firas (The spectrum of the cosmic microwave background)
FIRAS measured the brightness $B_\nu$ of the sky at 43 frequencies from $\qty{68}{GHz}$ to $\qty{640}{GHz}$, with the light of our galaxy taken away [@fixsen1996]. The measurement fits cavity radiation at one temperature, $T = \qty{2.72548(57)}{K}$ [@fixsen2009]. The fit is so good that the departures are less than 50 parts per million of the peak brightness [@fixsen1996]. The file `data/Q1/cobe-firas/extract/firas-monopole.csv` lists the frequency as a wave number $1/\lambda$ in $\mathrm{cm^{-1}}$, so $\nu = c/\lambda$, and $B_\nu$ in $\mathrm{MJy/sr}$, where $1\ \mathrm{MJy} = \qty{1e-20}{W/(m^2 Hz)}$.
:::

@fig:cri-firas draws the Rayleigh-Jeans law at $\qty{2.725}{K}$ over the FIRAS points.

::: figure fig:cri-firas {fig=q1-01-firas width=1 interactive=rayleigh-jeans alt="A plot of brightness in MJy per steradian against frequency from 0 to 650 GHz. The FIRAS points rise from about 200 at 68 GHz to a peak of about 384 near 160 GHz and fall to near zero at 640 GHz. The Rayleigh-Jeans curve for 2.725 K is a parabola that starts at about 388 at 68 GHz, already above the points, and leaves the top of the plot near 100 GHz."}
The spectrum of the cosmic microwave background measured by FIRAS (points; the error bars are smaller than the dots) [@fixsen1996] and the Rayleigh-Jeans law, @eq:cri-rj-radiance, at the same temperature (curve). The law is too large at every frequency that FIRAS measured, and the error grows with the frequency.
:::

::: example ex:cri-firas-low (The lowest point of FIRAS)
The lowest frequency of FIRAS is $1/\lambda = \qty{2.27}{cm^{-1}}$, where the measured brightness is $200.7\ \mathrm{MJy/sr}$. Compare it with the Rayleigh-Jeans law at $T = \qty{2.725}{K}$.

The frequency is $\nu = c/\lambda = \const{c} \times \qty{227}{m^{-1}} = \qty{6.805e10}{Hz}$. Then

$$
B_\nu = \frac{2\nu^2 k_\mathrm{B}T}{c^2} = \frac{2 \times (\qty{6.805e10}{Hz})^2 \times \const{k_B} \times \qty{2.725}{K}}{(\const{c})^2} = \qty{3.88e-18}{W/(m^2 Hz sr)},
$$

which is $388\ \mathrm{MJy/sr}$, 1.93 times the measured value. At the peak of the spectrum, $\qty{5.45}{cm^{-1}}$, the law gives 5.8 times the measured value, and at $\qty{9.98}{cm^{-1}}$ it gives 37 times.
:::

The ratio falls towards 1 as the frequency falls. Radio telescopes at lower frequencies, a few gigahertz, find the brightness of the background near the Rayleigh-Jeans law. So the law is right in the limit of low frequency and wrong everywhere else. The error also has a clear direction: the modes of high frequency hold far less energy than $k_\mathrm{B}T$. That is the pattern of the hydrogen molecule in @fig:cri-hydrogen: a motion of high frequency at a low temperature does not take its share.

## The ultraviolet catastrophe

The Rayleigh-Jeans law has a worse fault than a wrong factor. Add up the energy of all the modes:

$$
\frac{U}{V} = \int_0^\infty u_\nu\,\mathrm{d}\nu = \frac{8\pi k_\mathrm{B}T}{c^3}\int_0^\infty \nu^2\,\mathrm{d}\nu.
$$ {#eq:cri-uv-catastrophe}

The integral has no finite value. The box has modes of every frequency, without limit, and equipartition gives each one $k_\mathrm{B}T$. So the theory predicts that a cavity at any temperature holds an infinite energy. Nearly all of it is at high frequencies, in the ultraviolet and beyond. Paul Ehrenfest called this the **ultraviolet catastrophe** in 1911. The name is from the high frequencies where the energy goes; the fault is in every part of the spectrum, @fig:cri-catastrophe.

::: figure fig:cri-catastrophe {fig=q1-01-catastrophe width=0.8 alt="A plot of the energy per unit volume per unit wavelength in a cavity at 1500 K against the wavelength from 0 to 10 micrometres. The Rayleigh-Jeans curve, 8 pi k T over lambda to the fourth, rises without limit towards short wavelengths. A shaded area under it from 1 micrometre to 10 micrometres is labelled finite, and the region towards zero wavelength is labelled infinite area."}
The Rayleigh-Jeans law per unit wavelength, $u_\lambda = 8\pi k_\mathrm{B}T/\lambda^4$, for a cavity at $\qty{1500}{K}$. The area under the curve from any wavelength $\lambda_0$ to infinity is finite, but it grows as $1/\lambda_0^3$, and the total is infinite.
:::

::: example ex:cri-oven (The energy in an oven)
An oven has an inner volume of $\qty{1}{L}$ at $\qty{500}{K}$. Find the energy of the radiation in it at wavelengths longer than $\qty{1}{\mu m}$, by the Rayleigh-Jeans law.

Per unit wavelength, $u_\lambda = 8\pi k_\mathrm{B}T/\lambda^4$, because $|\mathrm{d}\nu| = c\,\mathrm{d}\lambda/\lambda^2$. The energy at wavelengths longer than $\lambda_0$ is

$$
U = V\int_{\lambda_0}^{\infty} \frac{8\pi k_\mathrm{B}T}{\lambda^4}\,\mathrm{d}\lambda = \frac{8\pi k_\mathrm{B}TV}{3\lambda_0^3} = \frac{8\pi \times \const{k_B} \times \qty{500}{K} \times \qty{1e-3}{m^3}}{3 \times (\qty{1e-6}{m})^3} = \qty{5.8e-5}{J}.
$$

With $\lambda_0 = \qty{100}{nm}$ it is $\qty{0.058}{J}$, a thousand times more, and with $\lambda_0 \to 0$ it is infinite. Chapter 3 shows that the measured energy of all wavelengths is $aT^4V$ with $a = \qty{7.566e-16}{J/(m^3 K^4)}$, which here is $\qty{4.7e-8}{J}$. Even the part of the prediction beyond $\qty{1}{\mu m}$ is 1200 times too large.
:::

No change of the walls can save the result, because cavity radiation does not depend on the walls. No better count of the modes can save it, because the count is exact for a large box. The equipartition theorem fails here as it failed for the hydrogen molecule, and Chapter 3 shows that one new assumption cures both.

::: check chk:cri-cavity
1. By what factor does the number of modes in a box between $\nu$ and $\nu + \mathrm{d}\nu$ change when the frequency doubles?
2. Why can the result of @eq:cri-rayleigh-jeans not depend on the walls of the box?
3. Which part of the spectrum of the cosmic microwave background does the Rayleigh-Jeans law describe best?
:::
