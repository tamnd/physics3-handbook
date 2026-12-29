---
title: Magnetization and H
---

E1 described a magnetized material by its magnetization $\mathbf{M}$, the magnetic moment per volume (@eq:mmt-magnetization). It found the bound current $K_\mathrm{b} = M$ on the side of a uniformly magnetized rod (@eq:mmt-bound-current), and defined $\mathbf{H} = \mathbf{B}/\mu_0 - \mathbf{M}$, whose line integral counts only the free current (@eq:mmt-ampere-h). This section follows the first part of the chapter step by step. It lets $\mathbf{M}$ vary, writes the laws at each point, finds the conditions at a surface, and ends with the part of the loop of a ferromagnet on which a permanent magnet works.

## Bound currents of any magnetization

E1 found that the bound current through any surface is the line integral of $\mathbf{M}$ round its edge, $I_\mathrm{b} = \oint\mathbf{M}\cdot\mathrm{d}\boldsymbol{\ell}$ (@eq:mmt-bound-loop). Apply it to two small shapes, as @sec:fim-displacement applied Gauss's law to a pillbox.

::: derivation der:fim-bound-current (The bound currents of any magnetization)
Take a small flat loop of area $\mathrm{d}A$ with normal $\hat{\mathbf{u}}$ inside the body. By Stokes's theorem (math3:N2), the line integral of $\mathbf{M}$ round it is $(\nabla\times\mathbf{M})\cdot\hat{\mathbf{u}}\,\mathrm{d}A$, and this is the bound current through it. A current density $\mathbf{J}_\mathrm{b}$ gives the current $\mathbf{J}_\mathrm{b}\cdot\hat{\mathbf{u}}\,\mathrm{d}A$ through the loop, for every $\hat{\mathbf{u}}$. Next take a thin loop across the surface of the body, with sides of length $\ell$ inside and outside along the direction $\hat{\mathbf{t}}$ on the surface. Its line integral is $\mathbf{M}\cdot\hat{\mathbf{t}}\,\ell$ from the inside side, since $\mathbf{M} = 0$ outside. The loop encloses no area, so this current must flow in a sheet on the surface. With $\hat{\mathbf{n}}$ the outward normal, the two results are
$$ \mathbf{J}_\mathrm{b} = \nabla\times\mathbf{M} , \qquad \mathbf{K}_\mathrm{b} = \mathbf{M}\times\hat{\mathbf{n}} . $$ {#eq:fim-bound-current}
The field of the body is the field of these currents, by the law of Biot and Savart.
:::

The surface term is the result of E1 for any shape. For the rod, $\mathbf{M}$ is along the axis and $\hat{\mathbf{n}}$ points out of the side, so $\mathbf{K}_\mathrm{b}$ goes round the rod with the size $M$. On the end faces $\mathbf{M}$ is along $\hat{\mathbf{n}}$, and no current flows there. The volume term is new. Where $\mathbf{M}$ grows across its own direction, the small loops of neighbouring atoms do not cancel, and a net current flows between them (@fig:fim-bound-current). The total bound current through any cross-section of the body is zero. A line integral of $\mathbf{M}$ round a loop that lies outside the body is zero, so whatever flows one way inside also flows back.

::: figure fig:fim-bound-current {fig=e4-03-bound-current width=1}
A slab magnetized out of the page, with $\mathbf{M}$ growing from left to right, drawn as rows of small current loops that carry more current toward the right. (a) Where two loops touch, the loop on the right carries more, so a net current flows down the boundary between them: the volume current $\mathbf{J}_\mathrm{b} = \nabla\times\mathbf{M}$. (b) The bound current of the whole slab: down through the volume, and up the right edge as the surface current $\mathbf{K}_\mathrm{b} = \mathbf{M}\times\hat{\mathbf{n}}$, with none on the left edge, where $\mathbf{M} = 0$.
:::

## The laws for H

Ampère's law at a point, $\nabla\times\mathbf{B} = \mu_0\mathbf{J}$, holds for all current. The bound part is $\nabla\times\mathbf{M}$, so it moves to the left side, as the bound charge did for $\mathbf{D}$:
$$ \nabla\times\mathbf{H} = \mathbf{J}_\mathrm{f} , \qquad \nabla\cdot\mathbf{H} = -\nabla\cdot\mathbf{M} . $$ {#eq:fim-laws-h}
The second law follows from $\nabla\cdot\mathbf{B} = 0$. It says that $\mathbf{H}$ has sources where $\mathbf{M}$ starts or ends, at a magnetic charge density $\rho_\mathrm{m} = -\nabla\cdot\mathbf{M}$ in the volume and $\sigma_\mathrm{m} = \mathbf{M}\cdot\hat{\mathbf{n}}$ on the surface. These are the bound charges of @eq:fim-bound with $\mathbf{P}$ replaced by $\mathbf{M}$, and they are not charges of any kind. No magnetic charge has ever been found, and the sources of $\mathbf{H}$ are a way to count the ends of $\mathbf{M}$.

With no free current, $\nabla\times\mathbf{H} = 0$ and $\mathbf{H} = -\nabla\psi$ for a scalar potential $\psi$. Then the problem of $\mathbf{H}$ in a magnet is the problem of $\varepsilon_0\mathbf{E}$ in an electret with the same shape, with $\sigma_\mathrm{m}$ in place of $\sigma_\mathrm{b}$. Every result of @sec:fim-polarization carries over. A uniformly magnetized sphere has $\mathbf{H} = -\mathbf{M}/3$ inside, and the next section builds on this. The two pictures, bound currents for $\mathbf{B}$ and magnetic charges for $\mathbf{H}$, give the same field outside the body.

The pictures differ inside. In a bar magnet $\mathbf{B}$ is the field of a short solenoid of bound current, and it points along $\mathbf{M}$. The field $\mathbf{H}$ runs from the north face, where $\sigma_\mathrm{m} = +M$, to the south face, and inside it points against $\mathbf{M}$ (@fig:mmt-bhm). The lines of $\mathbf{B}$ close on themselves, and the lines of $\mathbf{H}$ start and end on the faces.

The holes of @sec:fim-linear say which of the two a probe would read inside a magnet. In a thin needle-shaped hole along $\mathbf{M}$, the walls carry no $\sigma_\mathrm{m}$, $H_\parallel$ is continuous, and the field in the hole is $\mu_0\mathbf{H}$ of the material. In a thin flat slot across $\mathbf{M}$, $B_\perp$ is continuous, and the field in the slot is $\mathbf{B}$. In a bar magnet the two point opposite ways.

## The conditions at a magnetic surface

Where two materials meet, the pillbox and the thin loop of @der:fim-boundary give the conditions on $\mathbf{B}$ and $\mathbf{H}$ (@fig:fim-magnetic-surface). With $\hat{\mathbf{n}}$ the normal from material 1 into material 2, and $\mathbf{K}_\mathrm{f}$ a free current per length on the surface,
$$ B_{2\perp} = B_{1\perp} , \qquad \hat{\mathbf{n}}\times(\mathbf{H}_2 - \mathbf{H}_1) = \mathbf{K}_\mathrm{f} . $$ {#eq:fim-magnetic-boundary}
The flux of $\mathbf{B}$ through the pillbox is zero, so $B_\perp$ does not jump. The line integral of $\mathbf{H}$ round the loop counts only the free current that crosses it, so $H_\parallel$ jumps only at a sheet of free current. In most problems there is none, and $H_\parallel$ is continuous too.

These are the conditions of @eq:fim-boundary with the roles of the two fields swapped: $\mathbf{B}$ plays $\mathbf{D}$, and $\mathbf{H}$ plays $\mathbf{E}$. For two linear materials with $\mathbf{B} = \mu_0\mu_r\mathbf{H}$ and no free current on the surface, the lines bend by the law of @eq:fim-refraction,
$$ \frac{\tan\theta_2}{\tan\theta_1} = \frac{\mu_{r2}}{\mu_{r1}} , $$ {#eq:fim-magnetic-refraction}
with each angle measured from the normal.

::: figure fig:fim-magnetic-surface {fig=e4-03-magnetic-surface width=1}
The surface of a piece of iron with $\mu_r = 1000$ (below) and air (above). (a) A flat pillbox across the surface: the flux of $\mathbf{B}$ through it is zero, so $B_\perp$ is the same on both sides. A thin loop across the surface: with no free current on it, $H_\parallel$ is the same on both sides. (b) A line of $\mathbf{B}$ that runs in the iron at $85°$ to the normal leaves into the air at $0.65°$, almost along the normal. The field in the air is $\qty{0.087}{T}$, the normal part of the $\qty{1.0}{T}$ in the iron.
:::

::: example ex:fim-iron-surface (A field that leaves iron)
In a piece of soft iron with $\mu_r = 1000$, the field is $B = \qty{1.0}{T}$ at $85°$ to the normal of its surface, nearly along the surface. Find the field just outside in the air, and its direction.

*Estimate.* The iron multiplies $H_\parallel$ by a thousand to make $B_\parallel$, so outside, where $H_\parallel$ is the same, $B_\parallel$ is a thousand times smaller. The normal part, about a tenth of a tesla, passes unchanged. The field outside should be about \qty{0.1}{T} and almost normal to the surface.

*Solution.* The normal part is $B_\perp = \qty{1.0}{T} \times \cos 85° = \qty{0.0872}{T}$ on both sides. In the iron the part along the surface is $H_\parallel = B\sin 85°/(\mu_0\mu_r) = \qty{793}{A/m}$, and in the air it is the same, so $B_\parallel = \mu_0H_\parallel = \qty{9.96e-4}{T}$. The field outside is $\qty{0.0872}{T}$ at the angle $\arctan(\tan 85°/1000) = 0.65°$ from the normal.

*Check.* The angles obey @eq:fim-magnetic-refraction: $\tan 0.65°/\tan 85° = 0.01143/11.43 = 1/1000$. The field outside is about a twelfth of the field inside, since most of the field runs along the iron and does not leave it.
:::

The field in the air near iron stands at right angles to its surface, as the field near a conductor stands at right angles to the metal. This is why the makers of an electromagnet shape the ends of its iron to shape the field in the gap. The surface of soft iron is almost a surface of constant $\psi$, as the surface of a conductor is a surface of constant $V$. The field inside the iron follows the iron round corners, which is the magnetic circuit of E1 (@eq:mmt-circuit).

## Linear magnetic media

In a linear material $\mathbf{M} = \chi_m\mathbf{H}$ and $\mathbf{B} = \mu_0\mu_r\mathbf{H}$, with $\mu_r = 1 + \chi_m$ (@eq:mmt-permeability). If $\chi_m$ is the same at every point, the bound current follows the free current:
$$ \mathbf{J}_\mathrm{b} = \nabla\times(\chi_m\mathbf{H}) = \chi_m\mathbf{J}_\mathrm{f} . $$
Where there is no free current, there is no bound current in the volume either, and all of it flows on the surfaces. Inside each material $\psi$ obeys Laplace's equation, and at each surface $\psi$ and $\mu_r\,\partial\psi/\partial n$ are continuous. These are the problems of @sec:fim-linear with $\mu_r$ in place of $\varepsilon_\mathrm{r}$, and the sphere, the cylinder and the cavity carry over with no new work.

A wire in a tube of a linear material shows where the bound current goes. A long straight wire carries $I = \qty{10}{A}$ along the axis of a steel tube with $\mu_r = 500$, inner radius \qty{5}{mm} and outer radius \qty{10}{mm}. By symmetry $\mathbf{H}$ circles the wire, and @eq:mmt-ampere-h gives $H = I/2\pi s$ at the distance $s$, in the steel and out of it. In the steel $B = \mu_0\mu_rH$, which is \qty{0.20}{T} at the inner wall and \qty{0.10}{T} at the outer wall. Outside the tube $B = \mu_0I/2\pi s$, as if the tube were not there. The steel carries a bound current $\chi_mI = \qty{4990}{A}$ along its inner wall, in the direction of $I$, and the same current back along its outer wall. Inside the steel the field is that of $\mu_rI$ on the axis.

## The three kinds of magnetic matter

E1 sorted the materials by the sign and size of $\chi_m$. A diamagnet has $\chi_m < 0$, about $-10^{-5}$ for water and copper, from the change of the orbits of its electrons in the field. A paramagnet has $\chi_m > 0$, about $10^{-5}$ to $10^{-3}$, from atoms with moments of their own that the field turns against the thermal motion, with Curie's law $\chi_m = C/T$ (@eq:mmt-curie). For both, $\mu_r$ differs from 1 by less than a part in a thousand, and @eq:fim-magnetic-refraction bends the lines by less than a tenth of a degree. They change the field so little that most problems treat them as vacuum.

A ferromagnet is not linear at all. Its $\mathbf{M}$ depends on $\mathbf{H}$ and on what was done to it before, and it can keep $\mathbf{M}$ with no field, up to the saturation value $M_\mathrm{s}$. E1 traced its loop of $B$ against $H$, with the remanence $B_\mathrm{r}$ at $H = 0$ and the coercivity where $B = 0$ (@sec:mmt-ferro). A soft material such as transformer steel has a narrow loop, and in fields below saturation it acts as a linear material with a large $\mu_r$.

## The second quadrant

A permanent magnet with no current round it works where $\mathbf{H}$ points against $\mathbf{M}$, in the second quadrant of its loop. For a hard material it helps to draw two loops (@fig:fim-second-quadrant). The loop of $\mu_0M$ against $H$ shows what the material holds. The loop of $B = \mu_0(H + M)$ against $H$ shows the field that the magnet makes.

A good magnet of neodymium, iron and boron holds its magnetization almost unchanged in a reverse field of up to about \qty{1e6}{A/m}. Its loop of $\mu_0M$ is flat across the second quadrant, at $B_\mathrm{r} = \qty{1.3}{T}$. Then the line of $B$ is straight, with the slope $\mu_0$, and it reaches $B = 0$ at $H = -B_\mathrm{r}/\mu_0$. A real magnet has a slope a little larger, since its moments turn a little in the reverse field. The line is
$$ B = B_\mathrm{r} + \mu_0\mu_\text{rec}H , $$ {#eq:fim-recoil}
with the recoil permeability $\mu_\text{rec}$ about 1.05 for this material [@coey2010]. The line of $B$ meets zero at $H_\mathrm{cB} = B_\mathrm{r}/\mu_0\mu_\text{rec} = \qty{9.85e5}{A/m}$. Beyond the knee of the loop of $M$, at the intrinsic coercivity $H_\mathrm{cJ}$, the magnetization turns over and the magnet is lost. For the common grades $H_\mathrm{cJ}$ is about 1 to \qty{2e6}{A/m}, and it falls as the magnet warms.

::: figure fig:fim-second-quadrant {fig=e4-03-second-quadrant width=1}
The second quadrant of the loops of a magnet of neodymium, iron and boron with $B_\mathrm{r} = \qty{1.3}{T}$. The loop of $\mu_0M$ (accent) is almost flat until the knee near $H_\mathrm{cJ}$, where it drops. The line of $B$ (ink) falls with the slope $\mu_0\mu_\text{rec}$, $\mu_\text{rec} = 1.05$, from $B_\mathrm{r}$ at $H = 0$ to zero at $H_\mathrm{cB} = \qty{-9.85e5}{A/m}$. The product $|BH|$ is largest at the middle of the line, at $B = \qty{0.65}{T}$, where it is $\qty{320}{kJ/m^3}$.
:::

On the line of @eq:fim-recoil the product $|BH|$ is largest at its middle, where $B = B_\mathrm{r}/2 = \qty{0.65}{T}$ and $H = \qty{-4.93e5}{A/m}$. There $|BH| = \qty{320}{kJ/m^3}$, the $(BH)_\text{max}$ that E1 called the figure of merit of a magnet material. Where on the line a given magnet sits depends on its shape, not on its material, and the next section finds it.

::: check chk:fim-magnetization
1. A long cylinder of radius $a$ has the magnetization $\mathbf{M} = k s\,\hat{\boldsymbol{\phi}}$, where $s$ is the distance from the axis. Find $\mathbf{J}_\mathrm{b}$ and $\mathbf{K}_\mathrm{b}$, and show that the total current along the cylinder is zero.
2. A field of \qty{0.50}{T} in air meets the flat face of a block of iron with $\mu_r = 2000$ at $30°$ to the normal. Find the angle of the field in the iron.
3. Where are the magnetic charges $\sigma_\mathrm{m}$ of a uniformly magnetized bar? Which way does $\mathbf{H}$ point at its centre?
:::
