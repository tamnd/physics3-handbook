---
title: Birefringence
---

In 1669 Rasmus Bartholin put a clear crystal from Iceland on a page and saw every letter twice. The crystal was calcite, and Huygens explained the two images in 1690 with two kinds of wavelet [@huygens1690]. Why does one piece of crystal make two images, and why do the two images behave differently under a polarizer?

## Two indices in one crystal

The index of a medium is $n = \sqrt{\kappa}$ (@eq:lit-maxwell-index), where $\kappa$ measures how strongly the field of the light pushes the electrons of the medium. In glass the electrons answer the same way in every direction. In many crystals the atoms sit in rows and layers, and the electrons move more easily along some directions than along others. Then $\kappa$, and so the index, depends on the direction of $\mathbf{E}$ in the crystal.

Calcite and quartz have one special direction, called the **optic axis** of the crystal. It is a direction, not a line, so every line parallel to it is an optic axis. Light whose field is at a right angle to the optic axis meets the index $n_\mathrm{o}$, the ordinary index. Light whose field is along the optic axis meets the extraordinary index $n_\mathrm{e}$. A crystal of this kind is uniaxial. Its **birefringence** is the difference $\Delta n = n_\mathrm{e} - n_\mathrm{o}$.

| Crystal | $\lambda$ (nm) | $n_\mathrm{o}$ | $n_\mathrm{e}$ | $\Delta n$ |
| --- | --- | --- | --- | --- |
| calcite | 589.3 | 1.65834 | 1.48613 | $-0.17221$ |
| calcite | 632.8 | 1.65569 | 1.48491 | $-0.17078$ |
| quartz | 589.3 | 1.54421 | 1.55331 | $+0.00910$ |
| quartz | 632.8 | 1.54261 | 1.55165 | $+0.00904$ |

: The indices of calcite and of crystal quartz at room temperature, from the dispersion formulas fitted by Ghosh to measured indices [@ghosh1999]. Calcite has a large negative birefringence, and quartz a small positive one. {#tbl:pol-indices}

The birefringence of calcite is about 19 times that of quartz (@tbl:pol-indices). This is why calcite shows two images and quartz, to the eye, does not.

## The ordinary and the extraordinary wave

Now let a plane wave cross the crystal with its wave vector $\mathbf{k}$ at the angle $\theta$ to the optic axis. The plane that holds $\mathbf{k}$ and the optic axis is the principal plane. The crystal lets two linear states through without change. In the ordinary wave, $\mathbf{E}$ is at a right angle to the principal plane and so to the optic axis. Its index is $n_\mathrm{o}$ in every direction. In the extraordinary wave, $\mathbf{E}$ lies in the principal plane. Its index changes with the direction of the wave:
$$ \frac{1}{n^2(\theta)} = \frac{\cos^2\theta}{n_\mathrm{o}^2} + \frac{\sin^2\theta}{n_\mathrm{e}^2} . $$ {#eq:pol-index-ellipse}
Along the optic axis, $n(0) = n_\mathrm{o}$ and the two waves are the same (@fig:pol-wavelets). At a right angle to it, $n(90^\circ) = n_\mathrm{e}$. Light in any other state splits into an ordinary and an extraordinary part, which cross the crystal on their own.

::: figure fig:pol-wavelets {fig=e3-05-wavelets width=0.8}
The wavelets from one point in calcite, after the same time, in a plane that holds the optic axis. The ordinary wavelet is a circle of radius $c/n_\mathrm{o}$. The extraordinary wavelet is an ellipse that touches the circle on the optic axis and reaches $c/n_\mathrm{e}$ at a right angle to it. Calcite has $n_\mathrm{e} < n_\mathrm{o}$, so the ellipse lies outside the circle. Take a plane wavefront whose wave vector $\mathbf{k}$ is at the angle $\theta$ to the optic axis. It touches the ellipse at a point $Q$ off the line of $\mathbf{k}$. The energy of the wave moves along the ray to $Q$, at the angle $\rho$ to $\mathbf{k}$.
:::

## Two images

Huygens built each new wavefront from wavelets, as in @sec:rfr-snell. In calcite, the ordinary wavelets are spheres. The extraordinary wavelets are spheroids, with the radius $c/n_\mathrm{o}$ along the optic axis and $c/n_\mathrm{e}$ at a right angle to it (@fig:pol-wavelets). A plane wavefront is the plane that touches all the wavelets. For a spheroid, the point where the plane touches does not lie along the normal of the plane. So the energy of the extraordinary wave moves at an angle to its wave vector.

::: derivation der:pol-walk-off (The walk-off angle)
Work in the principal plane, with the $X$ axis along the optic axis. The extraordinary wavelet after the time $t$ is the ellipse $X^2/a^2 + Y^2/b^2 = 1$, with $a = ct/n_\mathrm{o}$ and $b = ct/n_\mathrm{e}$. A wavefront with the unit normal $(\cos\theta,\ \sin\theta)$ touches the ellipse where the normal of the ellipse, $(X/a^2,\ Y/b^2)$, is parallel to $(\cos\theta,\ \sin\theta)$. So the point of contact is
$$ (X,\ Y) \propto (a^2\cos\theta,\ b^2\sin\theta) . $$
The ray from the centre to this point makes the angle $\theta + \rho$ with the optic axis, where
$$ \tan(\theta + \rho) = \frac{b^2}{a^2}\tan\theta = \frac{n_\mathrm{o}^2}{n_\mathrm{e}^2}\tan\theta . $$ {#eq:pol-walk-off}
The point lies on the ellipse, and this fixes the factor. The distance from the centre to the wavefront is then $X\cos\theta + Y\sin\theta = \sqrt{a^2\cos^2\theta + b^2\sin^2\theta}$. This distance is $ct/n(\theta)$, and it gives @eq:pol-index-ellipse.
:::

At normal incidence on a face of the crystal, the wave vector of each wave stays along the normal of the face, by Snell's law. The ordinary ray goes straight on. The extraordinary ray walks off by the angle $\rho$, in the principal plane, and leaves the crystal shifted sideways. So a dot under the crystal shows twice (@fig:pol-calcite).

::: example ex:pol-calcite-split (How thick a crystal?)
A plate of calcite has its optic axis at $45^\circ$ to the normal of its faces, close to the case of a natural crystal. Yellow light of \qty{589}{nm} falls at normal incidence. Find the walk-off angle, and the thickness that splits the two images by \qty{1.0}{mm}.

*Estimate.* $(n_\mathrm{o}/n_\mathrm{e})^2 \approx 1.25$, so the tangent of the angle between the ray and the axis is about $25\,\%$ larger than for the wave vector. That is a few degrees, and the plate must be some millimetres thick.

*Solution.* @eq:pol-walk-off with $\theta = 45^\circ$ gives $\tan(\theta + \rho) = (1.65834/1.48613)^2 = 1.2452$, so $\theta + \rho = 51.23^\circ$ and $\rho = 6.23^\circ$. The sideways shift is $d\tan\rho = 0.1092\,d$. A shift of \qty{1.0}{mm} needs $d = 1.0/0.1092 = \qty{9.2}{mm}$.

*Check.* The largest walk-off of calcite, from $\tan\rho_\mathrm{max} = (n_\mathrm{o}^2 - n_\mathrm{e}^2)/(2n_\mathrm{o}n_\mathrm{e})$, is $6.27^\circ$ at $\theta = 41.9^\circ$. So $45^\circ$ is close to the best cut. A crystal \qty{1}{cm} thick gives a split of about \qty{1}{mm}, as you see with a crystal from a shop.
:::

::: figure fig:pol-calcite {fig=e3-05-calcite width=1}
A plate of calcite over a dot. (a) A side view in the principal plane. The ordinary ray o goes straight through. The extraordinary ray e walks off by $\rho = 6.2^\circ$ and leaves shifted. Dots on the o ray show $\mathbf{E}$ out of the page, and short lines on the e ray show $\mathbf{E}$ in the page. (b) Seen from above through a polarizer. With the axis of the polarizer at a right angle to the principal plane, only the o image shows. With the axis in the principal plane, only the e image shows.
:::

Now return to the Predict question. As you turn the crystal on the page, the principal plane turns with it. The o image stays in place, and the e image goes round it in a circle. The two images are linear at right angles to each other. The o wave has $\mathbf{E}$ across the principal plane, and the e wave has it in the plane. So a polarizer above the crystal dims one image as it brightens the other. Every $90^\circ$ of turn, one image goes out.

## A phase between the two waves

Cut a plate of crystal with the optic axis in its faces, and send light at normal incidence. Now $\theta = 90^\circ$, the walk-off is zero, and the two waves stay together. They still cross the plate at different speeds, with the indices $n_\mathrm{o}$ and $n_\mathrm{e}$. In the face, the direction with the lower index is the fast axis, and the direction at a right angle is the slow axis. In quartz the fast axis is at a right angle to the optic axis, and in calcite the fast axis is the optic axis.

A plate of thickness $d$ gives the two waves different optical paths (@eq:lit-optical-path), and so the phase difference
$$ \Gamma = \frac{2\pi\,\lvert\Delta n\rvert\,d}{\lambda} . $$ {#eq:pol-retardance}
The wave along the slow axis comes out behind by $\Gamma$. With the fast axis along $x$, the plate has the Jones matrix
$$ \mathsf{W}(\Gamma) = \begin{pmatrix} 1 & 0 \\ 0 & e^{-i\Gamma} \end{pmatrix} , $$ {#eq:pol-plate-matrix}
up to a common phase. The sign comes from the waves $e^{i(\omega t - kz)}$ of this book: a longer optical path means a phase behind, which is a factor $e^{-i\Gamma}$.

How large is $\Gamma$? A plate of quartz \qty{1.00}{mm} thick has $\lvert\Delta n\rvert d = \qty{9.04}{\micro m}$ at \qty{633}{nm}, so $\Gamma = 89.76$ rad, or 14.29 waves. At \qty{589}{nm} the same plate gives 15.44 waves. A small change in the colour or in the thickness changes the state that leaves the plate. To give a phase of a quarter of a wave at \qty{633}{nm}, a single plate of quartz must be only \qty{17.5}{\micro m} thick. Later in this chapter such thin plates turn linear light into circular light, and thick layers of stressed plastic show colours between polarizers.

::: check chk:pol-birefringence
1. Use @tbl:pol-indices to find which of the two waves is faster in calcite, and which in quartz, for light at a right angle to the optic axis.
2. Find the index of the extraordinary wave in quartz at \qty{633}{nm} for $\theta = 30^\circ$.
3. Light along the optic axis of calcite shows one image of a dot, not two. Why?
4. Find $\Gamma$ in waves for a plate of calcite \qty{0.10}{mm} thick at \qty{589}{nm}, with the optic axis in its faces.
:::
