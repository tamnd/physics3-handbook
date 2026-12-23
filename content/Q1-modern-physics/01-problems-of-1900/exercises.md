---
title: Problems
---

Give each answer with the number of significant figures of the data. Take $R = \const[4]{R}$ and $k_\mathrm{B} = \const[4]{k_B}$. The data files are in `data/Q1/`.

## Classical physics and equipartition

::: exercise exr:cri-helium-speed (Helium and nitrogen) {level=1 kind=computation}
Find the root-mean-square speed of a helium atom at $\qty{300}{K}$; the molar mass of helium is $\qty{4.0026}{g/mol}$. Compare it with the speed of a nitrogen molecule in @ex:cri-nitrogen-speed, and explain the ratio without a calculator.
:::

::: exercise exr:cri-co2 (Carbon dioxide) {level=2 kind=data}
A molecule of carbon dioxide, $\mathrm{CO_2}$, is a straight line of three atoms, O=C=O. (a) Count its degrees of freedom: translations, rotations and vibrations. (b) How many quadratic terms does its energy have, and what $C_V$ does equipartition predict if every motion counts? What if no vibration counts? (c) The JANAF tables give $C_p = \qty{37.129}{J/(mol.K)}$ at $\qty{298.15}{K}$ (file `janaf-heat-capacities/extract/298K.csv`). Find $C_V/R$ for the ideal gas and say what it tells you about the vibrations.
:::

::: exercise exr:cri-atomic-weight (An atomic weight from a heat capacity) {level=1 kind=computation}
In the nineteenth century chemists used the law of Dulong and Petit to choose between possible atomic weights. A white metal has the specific heat $\qty{0.235}{J/(g.K)}$ at room temperature. Estimate its molar mass and name the metal.
:::

::: exercise exr:cri-hydrogen-half (When does rotation count?) {level=2 kind=data}
Use the file `webbook-h2/extract/h2-isobar.csv`, which gives $C_V$ of normal hydrogen from $\qty{15}{K}$ to $\qty{400}{K}$. (a) Find $C_V/R$ at $\qty{50}{K}$, $\qty{150}{K}$ and $\qty{400}{K}$, and say which motions count at each temperature. (b) Find the temperature at which the rotations hold half of their share, $C_V/R = 2.0$, to the nearest $\qty{5}{K}$. (c) The rotations of nitrogen count fully already at its boiling point, $\qty{77}{K}$. A molecule of nitrogen has about 30 times the moment of inertia of a molecule of hydrogen. What does this suggest about the energy that a slow rotation needs?
:::

::: exercise exr:cri-equipartition-cond (Where equipartition does not apply) {level=2 kind=context}
For each case, say which condition of @thm:cri-equipartition fails, or say that none fails. (a) A ball rolls in a bowl and slowly comes to rest. (b) A pendulum swings with an amplitude of $60^\circ$ in air at room temperature, set going by hand. (c) A speck of dust hangs in still air and is hit by the molecules. (d) The vibration of a molecule of hydrogen at $\qty{300}{K}$.
:::

## Radiation in a cavity

::: exercise exr:cri-modes-red (Modes of red light) {level=1 kind=computation}
How many modes does a box of $\qty{1}{cm^3}$ have with wavelengths between $\qty{700}{nm}$ and $\qty{701}{nm}$? Compare with @ex:cri-modes-green, and explain the ratio from the form of $g(\nu)$.
:::

::: exercise exr:cri-membrane (Modes of a drum) {level=2 kind=derivation}
A square drum of side $L$ has waves of speed $v$ that are zero at the edges, with $k_x = n_x\pi/L$ and $k_y = n_y\pi/L$. Follow @der:cri-mode-count in two dimensions. Show that the number of modes with a frequency below $\nu$ is $N(\nu) = \pi A\nu^2/v^2$ for a large drum of area $A$ and one direction of vibration. Then find the number of modes per unit area per unit frequency.
:::

::: exercise exr:cri-rj-wavelength (The law per unit wavelength) {level=2 kind=derivation}
The energy between $\lambda$ and $\lambda + \mathrm{d}\lambda$ equals the energy between the corresponding frequencies. Show from @eq:cri-rayleigh-jeans that the energy per unit volume, per unit wavelength, is $u_\lambda = 8\pi k_\mathrm{B}T/\lambda^4$. Why is $u_\lambda$ not $u_\nu$ with $\nu$ replaced by $c/\lambda$?
:::

::: exercise exr:cri-firas-ratio (How wrong is the law?) {level=2 kind=data}
Use the file `cobe-firas/extract/firas-monopole.csv` and $T = \qty{2.725}{K}$. (a) For the first three rows and for the row at $\qty{5.45}{cm^{-1}}$, find the frequency in gigahertz. Also find the ratio of the Rayleigh-Jeans brightness, @eq:cri-rj-radiance, to the measured brightness. (b) Plot the ratio against the frequency for the first ten rows. Does the trend agree with the claim that the law is right in the limit of low frequency?
:::

::: exercise exr:cri-cutoff (A cut-off saves the energy) {level=3 kind=derivation}
Suppose, against classical physics, that only the modes below a frequency $\nu_c$ hold the energy $k_\mathrm{B}T$, and the modes above it hold nothing. (a) Show that the energy per unit volume is then $8\pi k_\mathrm{B}T\nu_c^3/(3c^3)$. (b) The measured energy per unit volume is $aT^4$ with $a = \qty{7.566e-16}{J/(m^3 K^4)}$. Find $\nu_c$ at $\qty{500}{K}$ and at $\qty{1500}{K}$. (c) How does $\nu_c$ depend on $T$? What does that suggest?
:::

## Atoms

::: exercise exr:cri-balmer-fit (Balmer's constant from the data) {level=2 kind=data}
Use the Balmer lines in air with $n = 3$ to $11$ from `nist-h-lines/extract/h-lines.csv`. (a) Plot $\lambda$ against $x = n^2/(n^2 - 4)$. What does @eq:cri-balmer predict for the plot? (b) Fit a line through the origin, $\lambda = Bx$, by least squares, and give $B$. (c) Find the largest difference between a line and the fit. Is it larger than the uncertainties of the file?
:::

::: exercise exr:cri-lyman (The ultraviolet series) {level=2 kind=data}
The lines of hydrogen in the vacuum ultraviolet, from the same file, start at $\qty{121.567}{nm}$, $\qty{102.573}{nm}$ and $\qty{97.252}{nm}$. Try the rule $\lambda = B'n^2/(n^2 - 1)$ with $n = 2, 3, 4$. (a) Find $B'$ from the first line and predict the other two. (b) Compare $4B'$ with $B$. Balmer's lines are in air, where wavelengths are shorter than in vacuum by $0.028$ percent. Does that explain the difference?
:::

::: exercise exr:cri-thomson-frequency (The frequency of Thomson's atom) {level=2 kind=derivation}
In Thomson's model of hydrogen, a charge $+e$ is spread evenly over a sphere of radius $R$, and one electron moves inside it. (a) Use Gauss's law (E1) to show that at a distance $r < R$ from the centre the force on the electron is $F = -e^2r/(4\pi\varepsilon_0R^3)$. (b) Show that the electron oscillates with $\omega = \sqrt{e^2/(4\pi\varepsilon_0 m_eR^3)}$, and find the wavelength of its light for $R = a_0$. (c) Compare with the frequency of a circular orbit of radius $a_0$ around a point charge.
:::

::: exercise exr:cri-collapse-size (Larger classical atoms) {level=2 kind=computation}
Use @eq:cri-collapse. (a) By what factor does the time of collapse grow when the starting radius doubles? (b) How long does a classical electron take to fall from a radius of $\qty{1}{\mu m}$, and from $\qty{1}{mm}$? (c) Is the classical collapse a problem only for atoms?
:::

::: exercise exr:cri-cyclotron (An electron in a magnetic field) {level=3 kind=computation}
An electron moves at $\qty{1.0e6}{m/s}$ on a circle at right angles to a magnetic field of $\qty{1.0}{T}$. (a) Find its acceleration and the power it sends out by the Larmor formula. (b) Find its kinetic energy and the time in which it would lose that energy at this power. (c) Experiments with single electrons in traps see this slowing down. Is the result a problem for classical physics?
:::

## Light, electrons and new rays

::: exercise exr:cri-delay-dim (Waiting in dim light) {level=1 kind=estimation}
Repeat the estimate of @est:cri-delay for light of $\qty{1e-6}{W/m^2}$, the light of a lamp far away at night. Give the time in convenient units. In such light a photographic film or a phone camera records an image in a fraction of a second. What does that say about the wave picture?
:::

::: exercise exr:cri-radium-life (The energy of a gram of radium) {level=2 kind=estimation}
Take the power of a gram of radium to be $\qty{0.116}{W}$ at the start (@ex:cri-radium-heat), and to fall by half every 1600 years. If the power falls as $P_0e^{-t/\tau}$ with $\tau = t_{1/2}/\ln 2$, the total energy is $P_0\tau$. Estimate it, and compare it with the energy of burning one gram of coal, $\qty{30}{kJ}$.
:::

## The spectrometer

::: exercise exr:cri-dvd-orders (Orders of a DVD and of a CD) {level=1 kind=computation}
Take light that meets the grating at right angles, so that @eq:cri-grating holds. (a) Find the angles of the first order of the mercury lines at $\qty{435.83}{nm}$ and $\qty{579.07}{nm}$ for the DVD of the lab, $d = \qty{740}{nm}$. (b) The track of a CD has $d = \qty{1.6}{\micro m}$. Find the angles of the first, second and third orders of light of $\qty{405}{nm}$ and of $\qty{700}{nm}$. (c) Which wavelengths of the second order of the CD leave at the same angles as wavelengths of the third order? Why is the DVD the better grating for the lab?
:::

::: exercise exr:cri-lab-phosphor (A peak of the phosphor) {level=2 kind=data}
In the simulated photo of the lamp, @fig:cri-lab-lamp, a peak of the phosphor stands at $X = 1549\ \mathrm{px}$. You can read its top to $3\ \mathrm{px}$. Use the calibration of the sample record in @sec:cri-spectrometer-lab, with its coefficients and their standard deviations. The correlations of $b_0$, $b_1$ and $b_2$ are $r_{01} = 0.02$, $r_{02} = -0.93$ and $r_{12} = -0.10$, so that $C_{ij} = r_{ij}\sigma_i\sigma_j$. (a) Find the wavelength of the peak. (b) Find its uncertainty from the fit, first with all six terms of $\mathbf{J}\mathbf{C}\mathbf{J}^\mathsf{T}$ and then without the terms off the diagonal. Add the reading error. (c) For the blue peak of the LED the terms off the diagonal made $\sigma_\mathrm{fit}$ 40 percent smaller. Why do they change it so little here? (d) Would you use this peak as a line of the calibration?
:::

::: exercise exr:cri-lab-extrapolate (Beyond the last line) {level=3 kind=computation}
In the model of the sample record, the camera turns the direction $\theta$ of @eq:cri-grating, with $d = \qty{740}{nm}$, into the position $X = X_0 + F\tan(\theta - \qty{50}{°})$. Here $F$ is the focal length of the lens in pixels and $X_0$ is the position of the axis of the camera. (a) Use the lines at $\qty{404.66}{nm}$, $X = 1120\ \mathrm{px}$, and $\qty{579.07}{nm}$, $X = 2074\ \mathrm{px}$, to find $F$ and $X_0$. (b) Find the wavelength at the blue end of the bulb, $X = 1214\ \mathrm{px}$, and at its red end, $X = 2846\ \mathrm{px}$. Compare them with the quadratic fit, which gives $\qty{423.0}{nm}$ and $\qty{695.7}{nm}$. (c) Why do the model and the fit agree at one end and not at the other? What would you need before you trust the model for your own spectrometer?
:::
