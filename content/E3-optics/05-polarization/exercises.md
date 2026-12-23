---
title: Exercises
---

## States of polarization

::: exercise exr:pol-identify {level=1 kind=computation}
Describe the polarization of each wave, and give its handedness where it has one. All the waves move along $+z$, and the amplitudes are in V/m. (a) $E_x = 2\cos(\omega t - kz)$, $E_y = -2\cos(\omega t - kz)$. (b) $E_x = 4\cos(\omega t - kz)$, $E_y = 4\sin(\omega t - kz)$. (c) $E_x = 3\cos(\omega t - kz)$, $E_y = 1\cos(\omega t - kz + 90^\circ)$. (d) $E_x = 0$, $E_y = 5\sin(\omega t - kz)$.
:::

::: exercise exr:pol-ellipse-read {level=2 kind=computation}
@fig:pol-exr-ellipse shows the path of the tip of $\mathbf{E}$ at one point, as the receiver sees it. (a) Read $E_{0x}$ and $E_{0y}$ from the figure. (b) Show that the ellipse crosses the $y$ axis at $E_y = \pm E_{0y}\lvert\sin\delta\rvert$, and find $\lvert\sin\delta\rvert$. (c) Use the sense of the arrow and the tilt of the ellipse to find $\delta$. (d) Find the tilt $\psi$ of the major axis with @eq:pol-tilt.

::: figure fig:pol-exr-ellipse {fig=e3-05-exr-ellipse width=0.6}
The path of the tip of $\mathbf{E}$ at one point, seen by the receiver, on a grid of \qty{1}{V/m}. The ellipse fits in the dashed rectangle from $-3$ to $3$ in $E_x$ and from $-2$ to $2$ in $E_y$. It crosses the $E_y$ axis at $\pm 1.0$, and its major axis lies in the first and the third quadrants. The arrow shows the sense of the tip.
:::
:::

::: exercise exr:pol-helix {level=2 kind=derivation}
Take right circular light, $E_x = E_0\cos(\omega t - kz)$ and $E_y = E_0\cos(\omega t - kz + 90^\circ)$. (a) At $t = 0$, find the direction of $\mathbf{E}$ as a function of $z$. Show that the tips lie on a right-handed helix of pitch $\lambda$. (b) At $z = 0$, find the direction as a function of $t$. Show that the receiver sees it turn clockwise. (c) Explain why the helix seems to move along $z$ without turning.
:::

::: exercise exr:pol-mixture {level=1 kind=derivation}
A beam is a mixture of unpolarized light with the irradiance $I_\mathrm{u}$ and linear light with the irradiance $I_\mathrm{p}$. (a) An ideal polarizer turns in front of a sensor. Find $I_\mathrm{max}$ and $I_\mathrm{min}$. (b) Show that $P = I_\mathrm{p}/(I_\mathrm{p} + I_\mathrm{u})$. (c) Pust and Shaw measured $P = 0.66$ in the blue sky. What fraction of the light of that part of the sky is linear?
:::

## Polarizers and Malus's law

::: exercise exr:pol-many-sheets {level=2 kind=computation}
Linear light along $x$ meets $N$ ideal sheets (@fig:pol-exr-stack). The axis of the first is at $90^\circ/N$ from $x$, and each further sheet is turned by $90^\circ/N$ more. So the last sheet is along $y$. (a) Show that the fraction $\cos^{2N}(90^\circ/N)$ passes. Find it for $N = 2$, 3, 5 and 10. (b) For large $N$, use $\cos x \approx 1 - x^2/2$ to show that the fraction is about $e^{-\pi^2/(4N)}$. Check it for $N = 30$. (c) Real sheets pass $T_1 = 0.76$ along their axes. Find the fraction for $N = 10$ and comment.

::: figure fig:pol-exr-stack {fig=e3-05-exr-stack width=1}
Linear light along $x$ meets a stack of five ideal sheets, each turned by $18^\circ$ more than the one before it. Short lines on each sheet show its axis, and the arrows show $\mathbf{E}$ behind each sheet. The last sheet is along $y$.
:::
:::

::: exercise exr:pol-real-pair {level=1 kind=computation}
Two HN38 sheets with $T_1 = 0.76$ and $T_2 = 0.001$ have their axes at the angle $\theta$. Unpolarized light of the irradiance $I_\mathrm{u}$ falls on the first. (a) Show that
$$ I = \frac{I_\mathrm{u}}{2}\left[\left(T_1^2 + T_2^2\right)\cos^2\theta + 2T_1T_2\sin^2\theta\right] . $$
(b) Find $I/I_\mathrm{u}$ at $0^\circ$, $45^\circ$ and $90^\circ$, and compare each with ideal sheets.
:::

::: exercise exr:pol-sunglasses {level=1 kind=context}
The glare from a lake is partly polarized, with $\mathbf{E}$ mostly horizontal. Take $P = 0.80$. (a) Find the fraction of the glare that passes an ideal sheet with its axis vertical, and the fraction of unpolarized light from the trees. (b) By what factor do the sunglasses dim the glare more than the trees? (c) Explain why the glare comes back when you tilt your head on one side. (d) The screen of a phone is linear along its long side. Explain why it can go dark when you look at it through such sunglasses.
:::

## Jones vectors and matrices

::: exercise exr:pol-projection {level=2 kind=derivation}
(a) Show that $\mathsf{R}(\theta)\,\mathsf{P}(0)\,\mathsf{R}(-\theta)$ is @eq:pol-polarizer-matrix. (b) Show that $\mathsf{P}(\theta)^2 = \mathsf{P}(\theta)$, and that $\mathsf{P}(\theta + 90^\circ)\,\mathsf{P}(\theta) = 0$. Say what each result means for a pair of sheets. (c) Find the vectors $\mathbf{J}$ with $\mathsf{P}(\theta)\,\mathbf{J} = \mathbf{J}$, and those with $\mathsf{P}(\theta)\,\mathbf{J} = 0$.
:::

::: exercise exr:pol-rotator {level=1 kind=computation}
A cell of sugar solution is a rotator, $\mathsf{R}(\alpha)$. It stands between two ideal polarizers. (a) The polarizers are crossed, with axes along $x$ and $y$. Show that the fraction $\sin^2\alpha$ of the light behind the first sheet passes the second. (b) With the cell in place, the second sheet passes 0.050 of the light behind the first. Find the two angles $\alpha$ between $-90^\circ$ and $90^\circ$ that fit. (c) Suggest a way to tell which of the two is right.
:::

::: exercise exr:pol-real-sheet-matrix {level=2 kind=computation}
A real sheet with its axis along $x$ has the Jones matrix with $\sqrt{T_1}$ and $\sqrt{T_2}$ on the diagonal. Take $T_1 = 0.76$ and $T_2 = 0.001$. (a) Write the matrix of the sheet turned by $45^\circ$ and by $90^\circ$. (b) Find the product $\mathsf{M}$ for three sheets at $0^\circ$, $45^\circ$ and $90^\circ$, as in @ex:pol-three. (c) Send $(1,\ 0)$ and $(0,\ 1)$ through $\mathsf{M}$, and find the fraction of unpolarized light that passes. Compare it with the estimate $0.055$ of @ex:pol-three.
:::

## Birefringence

::: exercise exr:pol-two-crystals {level=3 kind=context}
Two equal plates of calcite lie one on the other over a dot (@fig:pol-exr-two-crystals). Each plate on its own splits the dot into two images a distance $s$ apart. The upper plate is turned by the angle $\beta$ about the vertical, relative to the lower plate. Unpolarized light comes up from the dot with the irradiance $I$. Find how many images you see, where they are, and how bright each one is, for $\beta = 0$, $45^\circ$ and $90^\circ$. Huygens did this experiment and found that he could not explain it [@huygens1690].

::: figure fig:pol-exr-two-crystals {fig=e3-05-exr-two-crystals width=1}
Two equal plates of calcite over a dot, seen from above. The arrow on each plate shows the direction in which it shifts the e image. (a) $\beta = 0$: the arrows are parallel. (b) $\beta = 45^\circ$. (c) $\beta = 90^\circ$.
:::
:::

::: exercise exr:pol-quartz-plate {level=2 kind=computation}
A plate of quartz has its optic axis in its faces. Use @tbl:pol-indices. (a) Find $\Gamma$ in waves for a thickness of \qty{1.00}{mm} at \qty{632.8}{nm} and at \qty{589.3}{nm}. (b) Find the two thicknesses closest to \qty{1}{mm} that give a phase of a whole number of waves plus a half at \qty{632.8}{nm}. (c) A thick plate gives phases far apart for colours close together. Explain why a plate for one wavelength is often made thin.
:::

::: exercise exr:pol-split-angle {level=1 kind=computation}
A plate of quartz \qty{10}{mm} thick has its optic axis at $45^\circ$ to the normal of its faces. Yellow light falls at normal incidence. (a) Find the walk-off angle $\rho$ and the split of the two images. (b) Explain why the e ray moves toward the optic axis in quartz and away from it in calcite. (c) Explain why a crystal of quartz does not show two images to the eye.
:::

## Wave plates

::: exercise exr:pol-qwp-states {level=1 kind=computation}
A quarter-wave plate has its fast axis along $x$. Find the state behind it, with its handedness where it has one, for each light in front of it. (a) Linear light at $30^\circ$. (b) Right circular light. (c) Linear light along $y$. (d) Left circular light.
:::

::: exercise exr:pol-half-wave-turn {level=2 kind=derivation}
(a) Derive @eq:pol-half-wave from @eq:pol-qwp-hwp and the rotation matrices. (b) Show that a half-wave plate with its fast axis at $\theta$ sends linear light at $\alpha$ to linear light at $2\theta - \alpha$. (c) The plate turns at a steady rate in front of a fixed linear beam. At what rate does the direction of the light behind it turn, and in which sense? (d) Show that the plate sends right circular light to left circular light at every $\theta$.
:::

::: exercise exr:pol-oled {level=2 kind=context}
The screen of a phone with light-emitting diodes of organic material has metal electrodes that reflect like a mirror. To hide their reflection, the screen carries a polarizer along $x$ with a quarter-wave plate under it, its fast axis at $45^\circ$ (@fig:pol-exr-oled). (a) Room light passes the polarizer and then the plate. Find its state. (b) On the way back, the light crosses the same plate again, so the two passes act as one half-wave plate with its fast axis at $45^\circ$. Find the state that meets the polarizer, and the fraction of the room light that leaves the screen. (c) The diodes give unpolarized light. What fraction of it leaves the screen? (d) Explain why such a screen can look dark through polarizing sunglasses.

::: figure fig:pol-exr-oled {fig=e3-05-exr-oled width=0.9}
The layers of a phone screen with organic light-emitting diodes, seen from the side and not to scale. From the top: a polarizer with its axis along $x$, a quarter-wave plate with its fast axis at $45^\circ$, the diodes, and a metal electrode that reflects like a mirror. Room light comes in from above and is reflected by the electrode. The diodes send their own light up.
:::
:::

::: exercise exr:pol-tape-stair {level=2 kind=computation}
A stair of 1, 2, 3 and 4 layers of clear tape, all along the same direction, lies at $45^\circ$ between crossed polarizers in white light (@fig:pol-exr-tape). Take $\lvert\Delta n\rvert d = \qty{140}{nm}$ for one layer, an assumed value. (a) Find the fraction that each step passes at \qty{450}{nm}, \qty{550}{nm} and \qty{650}{nm}. (b) Which step stops the green almost completely, and what colour does it show? (c) Which step looks brightest, and why? (d) Find the fractions of the step of two layers between parallel polarizers.

::: figure fig:pol-exr-tape {fig=e3-05-exr-tape width=0.9}
A glass slide with a stair of clear tape between crossed polarizers, seen from the side and not to scale. The steps have 1, 2, 3 and 4 layers, all with the tape along the same direction, at $45^\circ$ to the axes of the polarizers. White light comes from below.
:::
:::

## Polarization in nature

::: exercise exr:pol-sky-sheet {level=1 kind=computation}
(a) Use @eq:pol-sky to find $P$ for light scattered once at $30^\circ$, $60^\circ$ and $90^\circ$ from the Sun. (b) At $90^\circ$ from the Sun the real sky has $P = 0.66$. Find $I_\mathrm{max}/I_\mathrm{min}$ behind a polarizer that turns in front of that part of the sky. (c) Explain why the sky close to the Sun shows hardly any polarization.
:::

::: exercise exr:pol-sunstone {level=3 kind=context}
A patch of sky gives partly polarized light with the irradiance $I$ and the degree of polarization $P$. You look at it through a crystal of calcite, which makes an o image and an e image (@fig:pol-exr-sunstone). The field of the polarized part makes the angle $\alpha$ with the direction of the field of the o image. (a) Find the irradiance of each image. (b) Show that the two images have the same brightness at $\alpha = 45^\circ$. (c) The eye notices a difference of \qty{5}{\%} between two patches side by side, $(I_\mathrm{o} - I_\mathrm{e})/(I_\mathrm{o} + I_\mathrm{e}) = 0.05$. How far from $45^\circ$ can the setting be for $P = 0.3$ and for $P = 0.6$? (d) Why is it better to set the two images equal than to look for the angle at which one image is darkest?

::: figure fig:pol-exr-sunstone {fig=e3-05-exr-sunstone width=0.7}
A crystal of calcite held against a patch of sky shows two images of a round hole, an o image and an e image. The double arrow on each image shows the direction of its field. The dashed double arrow shows the field of the polarized part of the sky, at the angle $\alpha$ to the field of the o image.
:::
:::

## The lab

::: exercise exr:pol-lab-fit {level=2 kind=computation}
Use the simulated readings of @tbl:pol-lab-readings and the fit $E_\mathrm{s} = \qty{385}{lx}$, $\theta_0 = 4.0^\circ$ and $E_\mathrm{d} = \qty{3.20}{lx}$. (a) Show that @eq:pol-lab-model predicts \qty{5.1}{lx} at $90^\circ$, and explain why the reading there lies above $E_\mathrm{d}$. (b) Find the extinction ratio that you would get from the smallest reading in place of $E_\mathrm{d}$, with the room light \qty{2.63}{lx} taken off. (c) In another run the room is not dark, and \qty{3.0}{lx} of room light adds to every reading. The sheet passes \qty{900}{lx} along its axis and has $T_1/T_2 = 760$. What ratio of the largest to the smallest reading would you find if you forgot the room light?
:::
