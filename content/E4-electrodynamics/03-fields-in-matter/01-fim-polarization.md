---
title: Polarization and bound charge
---

E1 described a polarized material by its polarization density $\mathbf{P}$, the dipole moment per volume, and found the bound charge $\sigma_\mathrm{b} = \mathbf{P}\cdot\hat{\mathbf{n}}$ on the face of a uniformly polarized slab (@eq:cap-bound). This section lets $\mathbf{P}$ vary from point to point, so that bound charge can sit inside the body as well as on its faces. It then finds the field of a uniformly polarized sphere, inside and out, and meets materials that stay polarized with no field at all.

## The potential of a polarized body

A small volume $\mathrm{d}V'$ at $\mathbf{r}'$ holds the dipole moment $\mathbf{P}\,\mathrm{d}V'$. Its potential at $\mathbf{r}$ is that of a dipole (@eq:mpl-dipole-potential), and the body gives the sum of all of them.

::: derivation der:fim-bound-charge (The bound charges of any polarization)
With $\mathbf{R} = \mathbf{r} - \mathbf{r}'$, the potential of the body is
$$ V(\mathbf{r}) = \frac{1}{4\pi\varepsilon_0}\int_\mathcal{V} \frac{\mathbf{P}(\mathbf{r}')\cdot\mathbf{R}}{R^3}\,\mathrm{d}V' . $$
The gradient with respect to $\mathbf{r}'$ of $1/R$ is $\mathbf{R}/R^3$. So the integrand is $\mathbf{P}\cdot\nabla'(1/R)$, which equals $\nabla'\cdot(\mathbf{P}/R) - (\nabla'\cdot\mathbf{P})/R$. The divergence theorem turns the first term into an integral over the surface $S$ of the body, with $\hat{\mathbf{n}}$ its outward normal:
$$ V(\mathbf{r}) = \frac{1}{4\pi\varepsilon_0}\oint_S \frac{\sigma_\mathrm{b}}{R}\,\mathrm{d}A' + \frac{1}{4\pi\varepsilon_0}\int_\mathcal{V} \frac{\rho_\mathrm{b}}{R}\,\mathrm{d}V' , $$
$$ \sigma_\mathrm{b} = \mathbf{P}\cdot\hat{\mathbf{n}} , \qquad \rho_\mathrm{b} = -\nabla\cdot\mathbf{P} . $$ {#eq:fim-bound}
The potential of the body is that of a surface charge $\sigma_\mathrm{b}$ and a volume charge $\rho_\mathrm{b}$.
:::

The surface term is the result of E1, now for any shape. The volume term is new. Where $\mathbf{P}$ grows along its own direction, more positive ends of the dipoles leave a small volume through one side than enter through the other. The volume is left with a net negative charge (@fig:fim-bound). Where $\mathbf{P}$ is uniform, $\nabla\cdot\mathbf{P} = 0$ and all the bound charge is on the surface. The total bound charge of a body is zero, since the divergence theorem gives $\oint\mathbf{P}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \int\nabla\cdot\mathbf{P}\,\mathrm{d}V$, and the two terms cancel.

::: figure fig:fim-bound {fig=e4-03-bound width=1}
A slab whose polarization grows from left to right, drawn as rows of dipoles that are longer toward the right. (a) Inside a small box (dashed), the positive ends that leave through the right face outnumber those that come in through the left face, so the box keeps a net negative charge, $\rho_\mathrm{b} = -\nabla\cdot\mathbf{P}$. (b) The bound charge of the whole slab: negative through the volume and positive on the right face, with no charge on the left face, where $\mathbf{P} = 0$; the total is zero.
:::

Is the field of @eq:fim-bound the field inside the material too? Close to one molecule the true field swings wildly from point to point over a tenth of a nanometre. What the equations give is that field averaged over a region small next to the body but large next to the molecules, such as a cube \qty{10}{nm} on a side. This average is the *macroscopic field* $\mathbf{E}$, and in a material $\mathbf{E}$ always means it. @sec:fim-microscopic returns to the field at one molecule, which is not the same.

## The uniformly polarized sphere

A sphere of radius $a$ with a uniform $\mathbf{P}$ along $z$ has no volume charge. Its surface charge is $\sigma_\mathrm{b} = P\cos\theta$, positive on the upper half and negative on the lower half.

::: derivation der:fim-polarized-sphere (The field of a uniformly polarized sphere)
Think of the sphere as two balls of charge, one of density $+\rho$ and one of $-\rho$, with the positive one shifted by a small $\boldsymbol{\delta}$ along $\mathbf{P}$, so that $\mathbf{P} = \rho\boldsymbol{\delta}$. Inside a uniform ball of charge centred at $\mathbf{c}$, Gauss's law gives the field $\rho(\mathbf{r} - \mathbf{c})/(3\varepsilon_0)$. The two balls overlap everywhere inside, and their fields add to
$$ \mathbf{E}_\text{in} = \frac{\rho(\mathbf{r} - \boldsymbol{\delta})}{3\varepsilon_0} - \frac{\rho\mathbf{r}}{3\varepsilon_0} = -\frac{\mathbf{P}}{3\varepsilon_0} . $$ {#eq:fim-sphere-in}
Outside, each ball acts as a point charge $\pm Q$ with $Q = \tfrac43\pi a^3\rho$, at the distance $\delta$ apart. That is a dipole of moment
$$ \mathbf{p} = \tfrac43\pi a^3\,\mathbf{P} , $$ {#eq:fim-sphere-out}
and outside the sphere its field is the dipole field of @eq:mpl-dipole-field, down to the surface.
:::

The field inside is uniform and points against $\mathbf{P}$, and it is weaker than the field $P/\varepsilon_0$ of a slab polarized across its faces by a factor of 3. This factor is the one met twice before. In Chapter 1 a conducting sphere in a field $E_0$ took the charge $3\varepsilon_0E_0\cos\theta$, and its charges made the field $-E_0$ inside, cancelling $E_0$ (@eq:bnd-charged-ball). That charge is the $P\cos\theta$ of a sphere with $P = 3\varepsilon_0E_0$, and @eq:fim-sphere-in gives $-P/3\varepsilon_0 = -E_0$. In Chapter 2 the mean field inside any sphere that holds a dipole $\mathbf{p}$ was $-\mathbf{p}/(3\varepsilon_0V)$ (@sec:mpl-magnetic). The polarized sphere is that rule with $\mathbf{p}/V = \mathbf{P}$, and here the field inside is uniform, not only uniform on average.

The displacement $\mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P}$ inside is $\tfrac23\mathbf{P}$, along $\mathbf{P}$, while $\mathbf{E}$ points the other way (@fig:fim-sphere). The lines of $\mathbf{E}$ start on the positive bound charge of the upper half and end on the negative charge of the lower half, both outside and inside. The lines of $\mathbf{D}$ have no ends at all here, since there is no free charge. They run round in closed loops, up through the sphere and back down outside.

::: figure fig:fim-sphere {fig=e4-03-sphere width=1}
A sphere with a uniform polarization $\mathbf{P}$ upward, and its bound charge $P\cos\theta$, plus on the upper half and minus on the lower half. (a) The lines of $\mathbf{E}$: a dipole field outside, and a uniform field $-\mathbf{P}/3\varepsilon_0$ inside, pointing down. (b) The lines of $\mathbf{D}$: the same lines outside, where $\mathbf{D} = \varepsilon_0\mathbf{E}$, and a uniform $\tfrac23\mathbf{P}$ inside, pointing up, so that each line closes on itself.
:::

::: example ex:fim-sphere (A sphere with $P = 1\ \mu\mathrm{C/m^2}$)
A plastic ball of radius \qty{1.0}{cm} carries a uniform polarization of \qty{1.0}{\micro C/m^2} along $z$. Find the field inside, the dipole moment, and the field just outside at the pole and on the equator.

*Estimate.* The bound charge at the pole is \qty{1}{\micro C/m^2}, and a plane sheet of it would make $\sigma/2\varepsilon_0 = \qty{5.6e4}{V/m}$ on each side. A sphere spreads the charge over a curved surface with a weaker part near the equator, so expect a few times \qty{1e4}{V/m}.

*Solution.* Inside, $E = P/(3\varepsilon_0) = \qty{1.0e-6}{C/m^2}/(3 \times \qty{8.854e-12}{F/m}) = \qty{3.76e4}{V/m}$, pointing down. The moment is $p = \tfrac43\pi a^3P = 4.189 \times \qty{1.0e-6}{m^3} \times \qty{1.0e-6}{C/m^2} = \qty{4.19e-12}{C.m}$. Just outside the pole the dipole field is $2p/(4\pi\varepsilon_0a^3) = 2P/(3\varepsilon_0) = \qty{7.53e4}{V/m}$, pointing up. Just outside the equator it is $P/(3\varepsilon_0) = \qty{3.76e4}{V/m}$, pointing down.

*Check.* At the pole the field jumps from \qty{-3.76e4}{V/m} inside to \qty{+7.53e4}{V/m} outside, a jump of $P/\varepsilon_0 = \qty{1.13e5}{V/m}$. This is $\sigma_\mathrm{b}/\varepsilon_0$ for the charge $P$ at the pole, the jump that Gauss's law requires across a sheet of charge. At the equator $\sigma_\mathrm{b} = 0$, and the field does not jump.
:::

## Bodies that stay polarized

In most materials $\mathbf{P}$ vanishes when the field is switched off. Some keep it. A ferroelectric, such as barium titanate, has a polarization of its own below a critical temperature, \qty{0.26}{C/m^2} at room temperature [@kittel2005]. A slab of it polarized across its faces would make the field $P/\varepsilon_0 = \qty{2.9e10}{V/m}$ inside, thousands of times the field that breaks down any solid. That field is never seen. Ions from the air and charges that leak through the crystal settle on the faces until they cancel the bound charge, and a slab at rest shows no field.

What can be seen is a change. When the crystal warms, its polarization falls, the bound charge falls with it, and the charges that covered the faces are now too many. Electrodes on the faces pass a current until the balance returns. This is the pyroelectric effect, and the motion sensor of a lamp at a door uses it. A small crystal behind a plastic lens warms by a fraction of a kelvin when a warm body moves across its view, and the current is amplified. A slow change shows nothing, since the faces have time to settle again.

A body that holds a lasting polarization or a trapped charge is called an electret, the electric partner of a permanent magnet. The film in the microphone of a cheap headset is an electret of a fluorinated plastic that holds a trapped charge for years. The second part of this chapter meets the magnetic case, where nothing in the air cancels the bound current, and the field of a magnet is there to see.

::: check chk:fim-polarization
1. A slab of thickness $d$ between $x = 0$ and $x = d$ has $\mathbf{P} = P_0(x/d)\,\hat{\mathbf{x}}$. Find $\rho_\mathrm{b}$ and $\sigma_\mathrm{b}$ on each face, and show that the total is zero.
2. A sphere has the uniform polarization $\mathbf{P}$. Show that the field just inside and just outside the equator are equal.
3. A long cylinder is polarized uniformly along its axis. Where is the bound charge, and what is the field near its middle, far from the ends?
:::
