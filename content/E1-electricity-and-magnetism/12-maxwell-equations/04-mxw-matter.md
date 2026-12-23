---
title: The equations in matter
---

A glass of water seems to hold no charge. Yet it is full of electrons and nuclei, and an electric field shifts them a little. The equations of @sec:mxw-equations hold inside the water too, but there $\rho$ and $\mathbf{J}$ must count every one of these charges. Nobody can follow them one by one. In this section we hide the bound charges in two new fields, $\mathbf{D}$ and $\mathbf{H}$, and write the equations with only the free charges and the free currents, which we control and measure.

## Bound charge and the polarization current

Chapter 5 described a dielectric by its polarization $\mathbf{P}$, the dipole moment per volume (@def:cap-polarization). When a field polarizes a slab, the charges in each molecule shift a little, and [bound charge]{.idx} $\sigma_\mathrm{b} = \mathbf{P}\cdot\hat{\mathbf{n}}$ appears on each face (@eq:cap-bound). The same counting works for any closed surface in the material. Where $\mathbf{P}$ is the same everywhere, the bound charges of neighbouring molecules cancel inside, and charge is left only on the faces. Where $\mathbf{P}$ changes from place to place, they do not cancel, as @fig:mxw-bound-density shows.

::: figure fig:mxw-bound-density {fig=e1-12-bound-density width=1}
A polarized slab cut into four cells. Each cell has the bound charge $-P$ per area on its left face and $+P$ on its right face, and one sign stands for one unit. (a) For a uniform $\mathbf{P}$ the charges on the inner faces cancel. (b) For a $\mathbf{P}$ that grows to the right, each inner face keeps a negative charge: $\rho_\mathrm{b} = -\nabla\cdot\mathbf{P}$ is negative where $\mathbf{P}$ grows. The total is still zero.
:::

::: derivation der:mxw-bound-density (The bound charge density and the polarization current)
How much charge is left in a volume? While the polarization builds up from zero to $\mathbf{P}$, the bound charge $\mathbf{P}\cdot\mathrm{d}\mathbf{A}$ crosses each small piece $\mathrm{d}\mathbf{A}$ of a surface, as on the face of the slab in Chapter 5. So the bound charge that leaves a closed surface $S$ is $\oint_S \mathbf{P}\cdot\mathrm{d}\mathbf{A}$. The volume $V$ inside was neutral at the start, so the bound charge left in it is
$$ Q_\mathrm{b} = -\oint_S \mathbf{P}\cdot\mathrm{d}\mathbf{A} = -\int_V \nabla\cdot\mathbf{P}\,\mathrm{d}V , $$
by the divergence theorem. This holds for every volume, so the bound charge density is
$$ \rho_\mathrm{b} = -\nabla\cdot\mathbf{P} . $$ {#eq:mxw-bound-density}
Now let $\mathbf{P}$ change in time. Each second the bound charge $(\partial\mathbf{P}/\partial t)\cdot\mathrm{d}\mathbf{A}$ crosses $\mathrm{d}\mathbf{A}$, so the moving bound charge is a current with the density
$$ \mathbf{J}_\mathrm{p} = \frac{\partial\mathbf{P}}{\partial t} . $$ {#eq:mxw-polarization-current}
Check it with @eq:mxw-continuity: $\partial\rho_\mathrm{b}/\partial t = -\nabla\cdot(\partial\mathbf{P}/\partial t) = -\nabla\cdot\mathbf{J}_\mathrm{p}$. The bound charge is conserved.
:::

$\mathbf{J}_\mathrm{p}$ is the **polarization current**. It is a real flow of charge: each charge in each molecule moves a short distance, and many molecules together carry a current, as @fig:mxw-polarization-current shows. It cannot flow for long in one direction, because the charges stay in their molecules. In a field that alternates it flows to and fro, and the dielectric of a capacitor in a circuit of alternating current carries it all the time.

::: figure fig:mxw-polarization-current {fig=e1-12-pol-current width=1}
A dielectric between the plates of a capacitor that charges. (a) The molecules are dipoles, and each one stretches a little more while the field grows. (b) The bound charge on the faces of the slab grows, and the moving charges inside carry the polarization current $\partial\mathbf{P}/\partial t$ across every plane in the slab.
:::

In magnetic matter there are [bound currents]{.idx key="bound current"} as well. Chapter 9 describes a magnetized material by its magnetization $\mathbf{M}$, the magnetic moment per volume, and shows that its atomic current loops act on the field as a current with the density $\nabla\times\mathbf{M}$. The [divergence of a curl]{.idx key="divergence!of a curl"} is zero (@eq:mxw-div-curl), so this current moves no charge into or out of any region. @fig:mxw-mag-current shows where this current flows in a rod that is magnetized uniformly: the atomic loops cancel inside, and a current is left on the surface.

::: figure fig:mxw-mag-current {fig=e1-12-mag-current width=1}
The bound current of a magnetized rod. (a) In a cross-section, with $\mathbf{M}$ out of the page, the atomic currents of neighbouring cells run in opposite directions along each inner side and cancel. Round the edge nothing cancels. (b) The rod seen from the side: the bound current goes round its surface, as the current of a solenoid does. Inside a uniform $\mathbf{M}$ the curl is zero.
:::

## Free charges and the fields D and H

Now we can sort the charges. Split each density into a free part and a bound part:
$$ \rho = \rho_\mathrm{f} - \nabla\cdot\mathbf{P} , \qquad \mathbf{J} = \mathbf{J}_\mathrm{f} + \frac{\partial\mathbf{P}}{\partial t} + \nabla\times\mathbf{M} . $$
Here $\rho_\mathrm{f}$ and $\mathbf{J}_\mathrm{f}$ are the charges and currents that we put in: the charge on the plates, the current in the wires, the ions that drift in salt water.

::: derivation der:mxw-matter (The equations of Maxwell in matter)
Put $\rho$ into Gauss's law, @eq:mxw-diff-gauss, and multiply by $\varepsilon_0$:
$$ \nabla\cdot(\varepsilon_0\mathbf{E}) = \rho_\mathrm{f} - \nabla\cdot\mathbf{P} , \qquad \text{so} \qquad \nabla\cdot(\varepsilon_0\mathbf{E} + \mathbf{P}) = \rho_\mathrm{f} . $$
The field in brackets is the [displacement field]{.idx} $\mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P}$ of Chapter 5 (@def:cap-displacement). Put $\mathbf{J}$ into the Ampère-Maxwell law, @eq:mxw-diff-ampere, and divide by $\mu_0$:
$$ \nabla\times\frac{\mathbf{B}}{\mu_0} = \mathbf{J}_\mathrm{f} + \frac{\partial\mathbf{P}}{\partial t} + \nabla\times\mathbf{M} + \varepsilon_0\frac{\partial\mathbf{E}}{\partial t} . $$
Move $\nabla\times\mathbf{M}$ to the left, and join the two time derivatives into $\partial\mathbf{D}/\partial t$:
$$ \nabla\times\left(\frac{\mathbf{B}}{\mu_0} - \mathbf{M}\right) = \mathbf{J}_\mathrm{f} + \frac{\partial\mathbf{D}}{\partial t} . $$
The field in brackets is $\mathbf{H} = \mathbf{B}/\mu_0 - \mathbf{M}$, which Chapter 9 introduces. The other two equations contain no charge and no current, so they do not change.
:::

::: lean der:mxw-matter
Lean checks this derivation for $\varepsilon_0 \ne 0$ and $\mu_0 \ne 0$, with the divergence, the curl and the time derivative as any linear maps. It takes $\rho = \rho_\mathrm{f} - \nabla\cdot\mathbf{P}$ and $\mathbf{J} = \mathbf{J}_\mathrm{f} + \partial\mathbf{P}/\partial t + \nabla\times\mathbf{M}$. It shows that Gauss's law holds exactly when $\nabla\cdot\mathbf{D} = \rho_\mathrm{f}$, and that the Ampère-Maxwell law holds exactly when $\nabla\times\mathbf{H} = \mathbf{J}_\mathrm{f} + \partial\mathbf{D}/\partial t$. The proof uses only that the three operations are linear.
:::

In matter the equations of Maxwell read
$$ \nabla\cdot\mathbf{D} = \rho_\mathrm{f} , $$ {#eq:mxw-matter-gauss}
$$ \nabla\times\mathbf{H} = \mathbf{J}_\mathrm{f} + \frac{\partial\mathbf{D}}{\partial t} , $$ {#eq:mxw-matter-ampere}
with $\nabla\cdot\mathbf{B} = 0$ and $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$ as before. The first is the differential form of Gauss's law for $\mathbf{D}$ in Chapter 5, @eq:cap-gauss-d. They are not new laws. They are the same four equations, with the bound charges and currents counted inside $\mathbf{D}$ and $\mathbf{H}$. The table puts the two sets side by side.

| Law | Vacuum, all charges | Matter, free charges |
| --- | --- | --- |
| Gauss | $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$ | $\nabla\cdot\mathbf{D} = \rho_\mathrm{f}$ |
| No magnetic charge | $\nabla\cdot\mathbf{B} = 0$ | $\nabla\cdot\mathbf{B} = 0$ |
| Faraday | $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$ | $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$ |
| Ampère-Maxwell | $\nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$ | $\nabla\times\mathbf{H} = \mathbf{J}_\mathrm{f} + \partial\mathbf{D}/\partial t$ |
| Integral, Gauss | $\oint_S \mathbf{E}\cdot\mathrm{d}\mathbf{A} = Q_\text{enc}/\varepsilon_0$ | $\oint_S \mathbf{D}\cdot\mathrm{d}\mathbf{A} = Q_\text{f,enc}$ |
| Integral, Ampère-Maxwell | $\oint_C \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \mu_0 I_\text{enc} + \mu_0\varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t$ | $\oint_C \mathbf{H}\cdot\mathrm{d}\boldsymbol{\ell} = I_\text{f,enc} + \mathrm{d}\Phi_D/\mathrm{d}t$ |

Here $\Phi_D$ is the flux of $\mathbf{D}$ through a surface on $C$. The free form has a price: we now have four fields, and only two of them, $\mathbf{E}$ and $\mathbf{B}$, push on charges. We need the material to tie $\mathbf{D}$ to $\mathbf{E}$ and $\mathbf{H}$ to $\mathbf{B}$. For the simple materials of this volume these ties are
$$ \mathbf{D} = \kappa\varepsilon_0\mathbf{E} , \qquad \mathbf{B} = \mu_\mathrm{r}\mu_0\mathbf{H} , \qquad \mathbf{J}_\mathrm{f} = \sigma\mathbf{E} , $$ {#eq:mxw-linear}
with the dielectric constant $\kappa$ of Chapter 5, the relative permeability $\mu_\mathrm{r}$ of Chapter 9 and the conductivity $\sigma$ of Chapter 6. They are models, not laws: each holds for one material, for fields that are not too strong, and for one range of frequency.

::: example ex:mxw-dielectric-gap (The displacement current in a dielectric)
A capacitor with round plates of area $A$ has a slab of paper in its gap, with $\kappa = 2.69$ from the lab of Chapter 5 (@lab:cap-epsilon0). A steady current $I = \qty{1.0}{mA}$ charges it. Which part of the displacement current in the paper is a current of charges, and what is the magnetic field between the plates?

*The free charge.* The plates carry $\pm Q$, and Gauss's law for $\mathbf{D}$ (@eq:cap-gauss-d) gives $D = Q/A$ in the gap. So $\partial D/\partial t = I/A$, and the flux of $\partial\mathbf{D}/\partial t$ through the gap is $I$, with or without the paper.

*The two parts.* With $D = \kappa\varepsilon_0 E$, the vacuum part is $\varepsilon_0\,\partial E/\partial t = I/(\kappa A)$. The rest, $\partial P/\partial t = (1 - 1/\kappa)\,I/A$, is the polarization current. So $1/\kappa$, or 37 percent, of the displacement current is the changing field, and 63 percent is bound charge that moves in the paper.

*The field.* Paper is not magnetic, so $\mu_\mathrm{r} = 1$ and $\mathbf{B} = \mu_0\mathbf{H}$. The right side of @eq:mxw-matter-ampere has the same flux as without the paper, so the field between the plates is @eq:mxw-b-inside again: $B = \mu_0 I r/(2\pi R^2)$. The paper changes the voltage across the capacitor for a given charge, but not the magnetic field for a given current.
:::

@fig:mxw-d-and-e shows the two fields in a gap that the paper fills only in part. $\mathbf{D}$ has the same size in the air and in the paper, because only the free charge on the plates sets it. $\mathbf{E}$ is smaller in the paper by the factor $\kappa$, because the field of the bound charge on the faces of the slab points against the field of the plates.

::: figure fig:mxw-d-and-e {fig=e1-12-d-and-e width=1}
A charged capacitor with a slab of paper, $\kappa = 2.69$, in the middle of its gap. (a) The arrows of $\mathbf{D}$ have the same length in the air and in the paper. (b) The arrows of $\varepsilon_0\mathbf{E}$ match them in the air and are $1/\kappa$ as long in the paper, where the bound charge on the faces of the slab weakens the field.
:::

## A capacitor that leaks

Charge a capacitor, take the wires away, and come back later: some of the charge is gone, because no insulator is perfect. Fill the gap of a capacitor with a material that has both a dielectric constant $\kappa$ and a small conductivity $\sigma$, charge the plates to $\pm Q_0$, and take the wires away. The [charge leaks]{.idx key="capacitor!leakage of"} through the material from one plate to the other, as in @fig:mxw-leaky.

::: example ex:mxw-leaky (The leaky capacitor)
The plates have the area $A$ and the gap $d$, and the edges are far away. How fast does the charge leak, and what magnetic field does the leak make?

*The rate.* Gauss's law for $\mathbf{D}$ gives $D = Q/A$, so $E = Q/(\kappa\varepsilon_0 A)$. The free current density is $J_\mathrm{f} = \sigma E$, and it carries the current $J_\mathrm{f}A = \sigma Q/(\kappa\varepsilon_0)$ from the positive plate to the negative plate. So
$$ \frac{\mathrm{d}Q}{\mathrm{d}t} = -\frac{\sigma}{\kappa\varepsilon_0}\,Q , \qquad Q = Q_0\,e^{-t/\tau} , \qquad \tau = \frac{\kappa\varepsilon_0}{\sigma} . $$ {#eq:mxw-relaxation}
The time $\tau$ depends only on the material. The area and the gap cancel, because the resistance $d/(\sigma A)$ times the capacitance $\kappa\varepsilon_0 A/d$ is $\kappa\varepsilon_0/\sigma$.

*The field.* At each point of the gap, $\partial D/\partial t = (\mathrm{d}Q/\mathrm{d}t)/A = -J_\mathrm{f}$. The free current flows from the positive plate to the negative plate, and the displacement current flows back. Their sum is zero, so the right side of @eq:mxw-matter-ampere is zero and the leak makes no magnetic field, as for the ball in @ex:mxw-leaking-sphere.

*Numbers.* For window glass, with $\kappa = 7$ and $\sigma = \qty{1e-12}{S/m}$ as in @fig:mxw-ratio, $\tau = \qty{62}{s}$. For sea water, with $\kappa = 80$ and $\sigma = \qty{5}{S/m}$, $\tau = \qty{1.4e-10}{s}$. A charge put into sea water spreads to its surface in a fraction of a nanosecond.
:::

::: figure fig:mxw-leaky {fig=e1-12-leaky width=0.8}
A charged capacitor whose gap is filled with a material that conducts a little. In the gap the current density $\mathbf{J}_\mathrm{f}$ points from the positive plate to the negative plate, and $\partial\mathbf{D}/\partial t$ points back with the same size. The plot shows the charge $Q$ falling with the time constant $\tau = \kappa\varepsilon_0/\sigma$.
:::

The time $\tau$ is the same one that @sec:mxw-displacement met as a frequency. The current of charges and the displacement current in a material are equal at $\omega = \sigma/(\kappa\varepsilon_0) = 1/\tau$. For a field that changes slowly compared with $\tau$, the material behaves as a conductor; for a field that changes fast, it behaves as an insulator.

In a uniform material with no free charges and no currents, @eq:mxw-linear turns the equations in matter into the vacuum equations @eq:mxw-vacuum with $\varepsilon_0$ replaced by $\kappa\varepsilon_0$ and $\mu_0$ by $\mu_\mathrm{r}\mu_0$. Then the pattern of @ex:mxw-check-field moves at the speed $c/\sqrt{\kappa\mu_\mathrm{r}}$, slower than in vacuum. Here $\kappa$ is the value at the frequency of the field. For water at the frequency of light, $\kappa$ is about $1.78$ and not 80, because the water molecules cannot turn so fast; the square root, 1.33, is the refractive index of water.

::: check chk:mxw-matter
1. In a dielectric the polarization is $\mathbf{P} = (\qty{2.0e-6}{C/m^3})\,x\,\hat{\mathbf{x}}$. What is the bound charge density?
2. A capacitor filled with glass, $\kappa = 7$, is charged by a current $I$. What fraction of the displacement current in the glass is the polarization current?
3. The equations in matter use only free charges. Are the bound charges left out of the physics?
:::
