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
Steam at \qty{100}{°C} and one atmosphere sits in a field of \qty{1}{MV/m}. (a) Find the number of molecules in each cubic metre. (b) Find the mean moment of one molecule along the field, with $\langle\cos\theta\rangle = pE/(3k_\mathrm{B}T)$ and $p = \qty{6.19e-30}{C.m}$. (c) The dipole moment of each cubic metre is the polarization $P$. Find it, and the ratio $P/(\varepsilon_0E)$. (d) How does this ratio change if you double the field? If you heat the steam at fixed pressure from \qty{100}{°C} to \qty{200}{°C}?
:::

::: exercise exr:mpl-disc-layer {level=2 kind=computation}
A flat disc of radius $R$ carries a dipole layer of uniform $\mathcal{D}$, with its positive side facing $+z$ (@fig:mpl-exr-layer). (a) Use @eq:mpl-layer to show that on the axis $V = (\mathcal{D}/2\varepsilon_0)(1 - z/\sqrt{z^2 + R^2})$ for $z > 0$, and find $V$ for $z < 0$. (b) Show that $V$ jumps by $\mathcal{D}/\varepsilon_0$ across the disc. (c) Show that far away the disc is a dipole, and find its moment. (d) Take $\mathcal{D} = \qty{1e-12}{C/m}$ and $R = \qty{1}{cm}$. Find the jump, and $V$ at $z = \qty{1}{mm}$, \qty{1}{cm} and \qty{10}{cm}. Where does the far-field formula of (c) become good to \qty{1}{\%}?
:::

::: figure fig:mpl-exr-layer {fig=e4-02-exr-layer width=0.95}
A disc of radius $R$ with a dipole layer, its positive side up, seen edge on. (a) A point on the axis at the height $z$ sees the disc in the cone of half angle $\alpha$, with $\cos\alpha = z/\sqrt{z^2 + R^2}$ (accent). (b) The potential on the axis against $z$, with its jump at $z = 0$.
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

## Magnetic moments

::: exercise exr:mpl-earth-current {level=1 kind=estimation}
@ex:lgd-earth-dipole found the dipole moment of the Earth, $m = \qty{7.69e22}{A.m^2}$. (a) Suppose it came from one ring of current at the edge of the core, of radius \qty{3480}{km}. Find the current. (b) Iron can be magnetized to about $M = \qty{1.7e6}{A/m}$. What volume of fully magnetized iron would give the moment of the Earth? Give the radius of a ball of that volume. (c) The core of the Earth is mostly iron. Why is it not a magnet of that kind?
:::

::: exercise exr:mpl-cube-loop {level=2 kind=derivation}
A wire carries the current $I$ round six edges of a cube of side $L$, through the corners $(0, 0, 0)$, $(L, 0, 0)$, $(L, L, 0)$, $(L, L, L)$, $(0, L, L)$, $(0, 0, L)$ and back (@fig:mpl-exr-cube). The loop is not flat. (a) Show that the vector area $\mathbf{a} = \tfrac{1}{2}\oint\mathbf{r}'\times\mathrm{d}\mathbf{l}'$ of any closed loop does not depend on the origin. (b) Show that for a flat loop it is the area times the unit normal. (c) Find $\mathbf{a}$ for the loop on the cube, and show that it is the sum of the vector areas of the three faces that meet at the corner $(L, 0, L)$. (d) Take $L = \qty{2}{cm}$ and $I = \qty{1}{A}$. Find the moment, its direction, and the field \qty{1}{m} away along it.
:::

::: figure fig:mpl-exr-cube {fig=e4-02-exr-cube width=0.6}
A loop of current round six edges of a cube (accent, with arrows). The loop is the edge of the three faces that meet at the far corner $(L, 0, L)$ (shaded), and its moment is the sum of their vector areas (ink arrows).
:::

::: exercise exr:mpl-muonium {level=2 kind=computation}
Muonium is an atom of an electron round a positive muon. The muon has the moment $\mu_\mu = \qty{4.4904e-26}{J/T}$ and the mass $m_\mu = 206.768\,m_\mathrm{e}$, and it has no size that has been measured. (a) Find the hyperfine frequency of muonium from @eq:mpl-hyperfine, with $\mu_\mathrm{e} = \qty{9.2848e-24}{J/T}$ and the cloud shrunk by the factor $(1 + m_\mathrm{e}/m_\mu)^{-3}$ for the density at the muon. (b) The measured frequency is \qty{4463.302765}{MHz} [@liu1999]. By what fraction does the formula miss? (c) Hydrogen missed by $6 \times 10^{-5}$ (@ex:mpl-hydrogen). Why is muonium the cleaner test of the contact term?
:::

## Moments in fields

::: exercise exr:mpl-two-turn {level=2 kind=derivation}
Two equal dipoles $p$ sit on the $x$ axis at the fixed distance $r$, and each can turn in the $xy$ plane. Their angles from the $x$ axis are $\theta_1$ and $\theta_2$. (a) Show from @eq:mpl-two-dipoles that $U = (p^2/4\pi\varepsilon_0r^3)(\sin\theta_1\sin\theta_2 - 2\cos\theta_1\cos\theta_2)$. (b) Find the arrangements in which neither dipole feels a torque. Show that head to tail is the minimum, and that side by side and opposite is a saddle: there is a way to turn both dipoles that lowers the energy. (c) Two light disc magnets on a table snap together side by side, one north up and one south up. Sometimes they flip up onto their edges and form a short chain. Explain why, and say what holds a heavier pair flat. (d) For the discs of @ex:mpl-snap, with $m = \qty{0.244}{A.m^2}$ and centres \qty{1}{cm} apart, find the energy of the two arrangements in the dipole approximation.
:::

::: exercise exr:mpl-tide-height {level=2 kind=derivation}
(a) Show that the tidal part of the potential of a mass $M'$ at the distance $d$ is $\Phi_\mathrm{t} = -(GM'r^2/d^3)P_2(\cos\theta)$ near the centre of the Earth, with $\theta$ the angle from the line to the body. (b) The surface of a sea that covers the whole Earth is a surface of constant total potential. Show that the tide raises it by $h = (M'/M)(R^4/d^3)P_2(\cos\theta)$, where $M$ and $R$ are the mass and the radius of the Earth and $g = GM/R^2$. (c) Find the difference between high and low water for the Moon, with $M'/M = 0.0123$ and $d = \qty{3.844e8}{m}$, and for the Sun, with $GM_\odot = \const{GM_sun}$, $GM = \const{GM_E}$ and $d = \const{au}$. Take $R = \const{R_E_mean}$. (d) Tides in some bays reach ten metres. What does the model of (b) leave out?
:::

::: exercise exr:mpl-mars {level=2 kind=computation}
Mars has $H = (C - A)/C = 0.00537$, spins once in \qty{24.623}{h}, has its axis tilted by \qty{25.19}{°} from the normal of its orbit, and goes round the Sun in \qty{686.98}{d}. (a) Find the rate of its precession from @eq:mpl-precession, in arcseconds a year, and the time of one turn. (b) Its moon Phobos has $GM' = \qty{7.09e5}{m^3/s^2}$ and goes round at $d = \qty{9376}{km}$, almost in the plane of the equator of Mars. Find $GM'/d^3$ and compare it with $n^2$ of the Sun. Why does Phobos add almost nothing to the precession?
:::

## The lab

::: exercise exr:mpl-lab-offset {level=2 kind=derivation}
In @lab:mpl-magnet-quadrupole the mark of the sensor is off, so that the true distance is $r + \delta$ when the ruler reads $r$. (a) Show that the local slope of $\ln|B_z|$ against $\ln r$ for one disc is $-3r/(r + \delta)$. (b) Take $\delta = \qty{3}{mm}$. Find the local slope at 3 and \qty{15}{cm}. A least-squares line through the nine distances of the lab gives the slope $-2.86$, and through the six from 5 to \qty{15}{cm} gives $-2.90$. Explain why the close points pull the slope further from $-3$. (c) Show that $|B_z|^{-1/3}$ is a straight line in $r$, and say how its intercept gives $\delta$. (d) Does the same offset spoil the slope of the pair more or less?
:::
