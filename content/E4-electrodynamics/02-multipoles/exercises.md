---
title: Exercises
---

## The expansion in 1/r

::: exercise exr:mpl-cross {level=1 kind=computation}
A charge $2q$ sits at the origin and charges $-q$ at $(\pm a, 0, 0)$, with $q = e$ and $a = \qty{0.1}{nm}$. (a) Find $q$, $\mathbf{p}$ and all the components of $Q_{ij}$. Is the tensor axial, and about which axis? (b) Find the potential from the quadrupole term at \qty{1}{nm} from the origin on the $z$ axis and on the $x$ axis, and compare each with the exact sum of three point potentials. (c) Move the origin to $(0, 0, a)$. Which moments change?
:::

::: exercise exr:mpl-shift {level=2 kind=derivation}
(a) Derive @eq:mpl-shift-q from @eq:mpl-moments. (b) Let $q = 0$ and $\mathbf{p} = p\hat{\mathbf{z}}$. Show that a shift by $\mathbf{a}$ changes $Q_{zz}$, $Q_{xz}$ and $Q_{yz}$, and that it leaves $Q_{xy}$ and $Q_{xx} - Q_{yy}$ as they are. (c) Find the shift that makes $Q'_{zz}$, $Q'_{xz}$ and $Q'_{yz}$ zero. (d) Explain why a neutral body with a dipole cannot in general be given an origin about which its whole quadrupole is zero, and say which part of the quadrupole belongs to the body.
:::

## The electric dipole

::: exercise exr:mpl-dipole-lines {level=2 kind=derivation}
(a) Show that $V = \mathbf{p}\cdot\mathbf{r}/r^3$ obeys Laplace's equation for $r \ne 0$, first by writing it as $-\mathbf{p}\cdot\nabla(1/r)$ and then by direct differentiation in Cartesian coordinates. (b) From @eq:mpl-dipole-field, show that the field lines are $r = C\sin^2\theta$. (c) At what angle $\theta$ is the field at right angles to $\mathbf{p}$? (d) Along a field line, how does the size of the field change from the equator, $\theta = 90°$, to the point where $r = C/2$?
:::

::: exercise exr:mpl-steam {level=2 kind=computation}
Steam at \qty{100}{°C} and one atmosphere sits in a field of \qty{1}{MV/m}. (a) Find the number of molecules in each cubic metre. (b) Find the mean moment of one molecule along the field, with $\langle\cos\theta\rangle = pE/(3k_\mathrm{B}T)$ and $p = \qty{6.19e-30}{C.m}$. (c) The dipole moment of each cubic metre is the **polarization** $P$. Find it, and the ratio $P/(\varepsilon_0E)$. (d) How does this ratio change if you double the field? If you heat the steam at fixed pressure from \qty{100}{°C} to \qty{200}{°C}?
:::

::: exercise exr:mpl-disc-layer {level=2 kind=computation}
A flat disc of radius $R$ carries a dipole layer of uniform $\mathcal{D}$, with its positive side facing $+z$ (@fig:mpl-exr-layer). (a) Use @eq:mpl-layer to show that on the axis $V = (\mathcal{D}/2\varepsilon_0)(1 - z/\sqrt{z^2 + R^2})$ for $z > 0$, and find $V$ for $z < 0$. (b) Show that $V$ jumps by $\mathcal{D}/\varepsilon_0$ across the disc. (c) Show that far away the disc is a dipole, and find its moment. (d) Take $\mathcal{D} = \qty{1e-12}{C/m}$ and $R = \qty{1}{cm}$. Find the jump, and $V$ at $z = \qty{1}{mm}$, \qty{1}{cm} and \qty{10}{cm}. Where does the far-field formula of (c) become good to \qty{1}{\%}?
:::

::: figure fig:mpl-exr-layer {fig=e4-02-exr-layer width=0.8}
A disc of radius $R$ with a dipole layer, its positive side up, seen edge on. A point on the axis at the height $z$ sees the disc in the cone of half angle $\alpha$, with $\cos\alpha = z/\sqrt{z^2 + R^2}$ (accent). Right: the potential on the axis against $z$, with its jump at $z = 0$.
:::

## The quadrupole

::: exercise exr:mpl-ion-co2 {level=2 kind=computation}
A positive ion of charge $e$ sits \qty{0.5}{nm} from the centre of a molecule of carbon dioxide, $\Theta = \qty{-14.31e-40}{C.m^2}$ (@fig:mpl-exr-ion). (a) Show that for an axial quadrupole in the field of a point charge $Q'$ on its axis, at the distance $R$, the energy is $Q'\Theta/(4\pi\varepsilon_0R^3)$. (b) Show that with the charge on the equator instead, at the same distance, the energy is $-Q'\Theta/(8\pi\varepsilon_0R^3)$. (c) Find both energies in electronvolts, and their difference in units of $k_\mathrm{B}T$ at \qty{300}{K}. Which way does the molecule sit? (d) Compare with the exact energies of the point-charge model of @ex:mpl-co2, and with the energy of a water molecule that points at the same ion from the same distance.
:::

::: figure fig:mpl-exr-ion {fig=e4-02-exr-ion width=0.8}
A positive ion and a molecule of carbon dioxide at the distance $R$ between the ion and the carbon atom. (a) End on: the ion on the axis of the molecule. (b) Side on: the ion on the line through the carbon atom at right angles to the axis.
:::

::: exercise exr:mpl-spheroid {level=2 kind=derivation}
A spheroid of uniform charge $Ze$ has the half axis $a$ along $z$ and $b$ across it (@fig:mpl-exr-spheroid). (a) Use the stretch $z = (a/b)z''$, which turns it into a sphere of radius $b$, to show that the means over its volume are $\langle z^2\rangle = a^2/5$ and $\langle x^2\rangle = \langle y^2\rangle = b^2/5$. (b) Show that $Q_0 = \tfrac{2}{5}Z(a^2 - b^2)$, in the units of @eq:mpl-nuclear-q. (c) For $^{175}\mathrm{Lu}$, with $Q_0 = \qty{7.48}{b}$ and $(a + b)/2 = \qty{6.71}{fm}$, find $a$, $b$ and $a/b$. (d) Why would the same formula say little about the deuteron?
:::

::: figure fig:mpl-exr-spheroid {fig=e4-02-exr-spheroid width=0.7}
A prolate spheroid with the half axes $a$ along $z$ and $b$ across, and the sphere of radius $b$ that the stretch $z = (a/b)z''$ maps onto it.
:::

::: exercise exr:mpl-gradient-turn {level=2 kind=derivation}
An axial quadrupole has its axis along the unit vector $\hat{\mathbf{n}}$, so $Q_{ij} = \tfrac{1}{2}Q_{zz}(3n_in_j - \delta_{ij})$, where $Q_{zz}$ is the value along its own axis. It sits in an axial field gradient with $V_{zz}$ along $z$. (a) Show from @eq:mpl-energy-series that $U = \tfrac{1}{4}Q_{zz}V_{zz}P_2(\cos\beta)$, where $\beta$ is the angle between $\hat{\mathbf{n}}$ and $z$. (b) Find the torque, and the angles at which it is zero. Which of them are stable for $Q_{zz}V_{zz} > 0$? (c) For the deuteron of @ex:mpl-gradient, find the energy at $\beta = 90°$ and the difference from $\beta = 0$, as frequencies.
:::

## Spherical moments

::: exercise exr:mpl-inner-square {level=2 kind=derivation}
Four equal charges $q$ sit at $(\pm a, 0, 0)$ and $(0, \pm a, 0)$. (a) Use @eq:mpl-inside, or the sum of $P_2(\cos\gamma_n)$ over the charges, to find the terms up to $r^2$ of the potential near the centre, along $z$ and along $x$. (b) Check that the three second derivatives at the centre add to zero. (c) Is a positive test charge at the centre held in the plane? Along $z$? (d) The terms $\ell = 2$ are the same along $x$ and along the diagonal $x = y$. Which is the first $\ell$ whose terms tell the two apart, and which $m$ does it carry?
:::

::: exercise exr:mpl-magnet-pair {level=2 kind=derivation}
Two magnetic dipoles $+m\hat{\mathbf{z}}$ and $-m\hat{\mathbf{z}}$ sit at $x = s/2$ and $x = -s/2$. Far away the field is $\mathbf{B} = -\mu_0\nabla\Phi$ with the magnetic potential $\Phi = \mathbf{m}\cdot\mathbf{r}/(4\pi r^3)$ for each dipole. (a) Show that for $r \gg s$ the pair has $\Phi = 3ms\,xz/(4\pi r^5)$. (b) Find $\mathbf{B}$ on the $x$ axis and on the $z$ axis. In which direction does the field point straight above the pair? (c) Which spherical moments does $\Phi$ have? (d) The discs of the opening have $m = \qty{0.244}{A.m^2}$, and $s = \qty{1}{cm}$. Find the field \qty{10}{cm} above the middle of the pair, and compare it with the field \qty{10}{cm} above one disc on its axis. Check your result on the $x$ axis against the opening.
:::
