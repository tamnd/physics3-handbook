---
title: The magnetic dipole
---

The disc magnet of the opening has no magnetic charge, yet its field falls as $1/r^3$, as the field of an electric dipole does. E1 summed the law of Biot and Savart round a loop of current and found the same far field (@eq:bsv-dipole), with the moment $\mathbf{m} = IA\,\hat{\mathbf{n}}$ (@sec:mag-torque). This section finds that field again in a way that mirrors the dipole layer of @sec:mpl-dipole. It then compares the magnetic dipole with the electric one, and finds the one place where they differ: at the source. The line of hydrogen at \qty{21}{cm} measures that difference.

## A loop is a dipole layer

A loop of wire carries the current $I$. Look at the loop from a point P where no current flows. The loop fills a solid angle $\Omega$ of the sky of P. Count $\Omega$ as positive when P sees the current go round counterclockwise, which is the side that $\hat{\mathbf{n}}$ points to by the right-hand rule (@fig:mpl-loop).

::: derivation der:mpl-loop-angle (The field of a loop from its solid angle)
The law of Biot and Savart gives the field at $\mathbf{r}$ as
$$ \mathbf{B} = \frac{\mu_0I}{4\pi}\oint\frac{\mathrm{d}\mathbf{l}'\times\mathbf{R}}{R^3} , \qquad \mathbf{R} = \mathbf{r} - \mathbf{r}' . $$
Move P by a small step $\delta\mathbf{r}$. Seen from P, that is the same as moving the loop by $-\delta\mathbf{r}$. The solid angle is the flux of $\mathbf{R}/R^3$ through any surface that the loop bounds, and $\mathbf{R}/R^3$ has no divergence away from P. So the flux through the old surface, the new surface and the strip between them adds up to zero, and the change of $\Omega$ is minus the flux out through the strip. Take a step that moves the loop along $\hat{\mathbf{n}}$; the signs of the result hold for any step. The element $\mathrm{d}\mathbf{l}'$ sweeps the piece $\mathrm{d}\mathbf{l}'\times(-\delta\mathbf{r})$ of the strip, with its normal pointing out. Thus
$$ \delta\Omega = \oint(\mathrm{d}\mathbf{l}'\times\delta\mathbf{r})\cdot\frac{\mathbf{R}}{R^3} = -\,\delta\mathbf{r}\cdot\oint\frac{\mathrm{d}\mathbf{l}'\times\mathbf{R}}{R^3} = -\frac{4\pi}{\mu_0I}\,\mathbf{B}\cdot\delta\mathbf{r} , $$
where the middle step turns the triple product round. Since $\delta\Omega = \delta\mathbf{r}\cdot\nabla\Omega$ for every step,
$$ \mathbf{B} = -\mu_0\nabla\psi , \qquad \psi = \frac{I\,\Omega}{4\pi} . $$ {#eq:mpl-loop-potential}
:::

Compare @eq:mpl-layer: a dipole layer of strength $\mathcal{D}$ has the potential $\mathcal{D}\,\Omega/4\pi\varepsilon_0$. So a loop of current makes the field of a magnetic dipole layer of strength $I$, spread over any surface that the loop bounds. On the axis of a circular loop of radius $b$, at the height $z$, the solid angle is $2\pi(1 - z/\sqrt{z^2 + b^2})$, and @eq:mpl-loop-potential gives $B_z = \mu_0Ib^2/2(z^2 + b^2)^{3/2}$, as in E1 (@eq:bsv-loop-axis). There is one difference from the electric layer. A path that threads the loop once, in the direction of the field through it, comes back to its start with $\Omega$ fallen by $4\pi$, so $\psi$ has fallen by $I$. With $\mathbf{B} = -\mu_0\nabla\psi$ that is Ampère's law, $\oint\mathbf{B}\cdot\mathrm{d}\mathbf{l} = \mu_0I$, and it is why $\psi$ is a potential only on paths that do not thread the loop.

::: figure fig:mpl-loop {fig=e4-02-loop width=1}
A loop and a pair of charges with the same far field. (a) A loop of current $I$, cut through its axis, and the solid angle $\Omega$ that it fills as seen from P. The lines of $\mathbf{B}$ go up through the loop and come back down outside it. (b) A charge $+q$ above a charge $-q$, with $\mathbf{p}$ up. Far out the lines of (a) and (b) are the same. Between the charges the lines of $\mathbf{E}$ point down, against $\mathbf{p}$; inside the loop the lines of $\mathbf{B}$ point up, along $\mathbf{m}$.
:::

Far from a small flat loop of area $A$, the loop fills the solid angle $\Omega = A\cos\theta/r^2$, with $\theta$ measured from $\hat{\mathbf{n}}$. So $\psi = \mathbf{m}\cdot\mathbf{r}/4\pi r^3$ with $\mathbf{m} = IA\,\hat{\mathbf{n}}$. This is @eq:mpl-dipole-potential with $\mathbf{p}/\varepsilon_0$ replaced by $\mathbf{m}$, and the gradient that gave @eq:mpl-dipole-field now gives
$$ \mathbf{B} = \frac{\mu_0}{4\pi}\,\frac{3(\mathbf{m}\cdot\hat{\mathbf{r}})\,\hat{\mathbf{r}} - \mathbf{m}}{r^3} . $$ {#eq:mpl-magnetic-field}
A loop that is not flat fills the solid angle $\mathbf{a}\cdot\hat{\mathbf{r}}/r^2$ far away, where $\mathbf{a} = \tfrac{1}{2}\oint\mathbf{r}'\times\mathrm{d}\mathbf{l}'$ is its vector area. So its moment is $\mathbf{m} = I\mathbf{a}$, whatever its shape. A magnet is a crowd of such moments. Each atom of iron or neodymium carries a moment from the spins of its electrons, and in a magnet they point the same way. The moments add, so a body with the magnetization $\mathbf{M}$, the moment in each cubic metre, has $\mathbf{m} = \mathbf{M}V$.

::: example ex:mpl-disc-moment (The moment of a disc magnet)
The phone of the opening reads \qty{195}{\micro T} at \qty{5}{cm} from the disc, on the table in the plane of the disc, pointing down. Find the moment of the disc, its magnetization and $\mu_0M$. The disc is \qty{10}{mm} across and \qty{3}{mm} thick.

*Estimate.* The field is about $\mu_0m/4\pi r^3$, so $m \approx \qty{2e-4}{T} \times \qty{1.25e-4}{m^3}/(\qty{1e-7}{T.m/A}) = \qty{0.25}{A.m^2}$.

*Solution.* The table is the plane of the disc, so P is on the equator of the dipole, $\mathbf{m}\cdot\hat{\mathbf{r}} = 0$, and @eq:mpl-magnetic-field gives $\mathbf{B} = -\mu_0\mathbf{m}/4\pi r^3$. The field points against $\mathbf{m}$, down when the north pole is up. With $r = \qty{0.05}{m}$ and $B = \qty{195e-6}{T}$,
$$ m = \frac{4\pi r^3B}{\mu_0} = \qty{0.244}{A.m^2} . $$
The disc has the radius $a = \qty{0.005}{m}$ and the thickness $t = \qty{0.003}{m}$, so its volume is $V = \pi a^2t = \qty{2.36e-7}{m^3}$, and
$$ M = \frac{m}{V} = \qty{1.03e6}{A/m} , \qquad \mu_0M = \qty{1.30}{T} . $$

*Check.* The units: $\unit{T.m^3}/(\unit{T.m/A}) = \unit{A.m^2}$. Magnets of neodymium, iron and boron are sold with a remanence of 1.2 to \qty{1.4}{T}, and the remanence is $\mu_0M$ for a magnet that keeps its magnetization. The moment of one atom of iron is about $2\mu_\mathrm{B}$, so the disc holds the aligned moments of about $10^{22}$ atoms.
:::

## The field at the source

Far away the two dipoles have the same field. Close in they do not, as @fig:mpl-loop shows. A flux argument gives the size of the difference. Draw the plane of a small loop, and in it a disc of radius $R$, centred on the loop and larger than it. Outside the disc the field in the plane is the dipole field on its equator, $-\mu_0\mathbf{m}/4\pi r^3$. Its flux down through the plane outside the disc is
$$ \int_R^\infty\frac{\mu_0m}{4\pi r^3}\,2\pi r\,\mathrm{d}r = \frac{\mu_0m}{2R} . $$
The lines of $\mathbf{B}$ never end, so every line that goes down through the plane outside the disc must come up through the disc. The flux up through the disc is $\mu_0m/2R$, and the mean field over it is $\mu_0\mathbf{m}/2\pi R^3$, along $\mathbf{m}$ (@fig:mpl-contact (a)).

The lines of $\mathbf{E}$ do end, on charges. Between the charges of an electric dipole the field points against $\mathbf{p}$, and for a point dipole this field is squeezed into the point. The mean of $\mathbf{E}$ over a ball of radius $R$ that holds all the charges has a clean form. Give the ball the uniform density $1/V$. Then the mean of the field of one charge $q$ at $\mathbf{r}'$ over the ball is minus the force that the charge feels from the ball (Newton's third law). Inside a uniform ball that field is $\mathbf{r}'/3\varepsilon_0V$, so the mean field of $q$ is $-q\mathbf{r}'/3\varepsilon_0V$. The sum over the charges gives $-\mathbf{p}/3\varepsilon_0V$. The mean of $\mathbf{B}$ over a ball that holds all the currents needs the vector potential of Chapter 4, and comes out as $2\mu_0\mathbf{m}/3V$ [@jackson1999, Section 5.6]. Side by side, with $V = 4\pi R^3/3$,
$$ \overline{\mathbf{E}} = -\frac{\mathbf{p}}{4\pi\varepsilon_0R^3} , \qquad \overline{\mathbf{B}} = \frac{2\mu_0\mathbf{m}}{4\pi R^3} . $$ {#eq:mpl-mean-fields}
The mean of $\mathbf{B}$ over the ball is the same as over the disc. Outside the sources, the dipole fields add nothing to these means, because the mean of $3\hat{r}_i\hat{r}_j$ over all directions is $\delta_{ij}$, and that cancels the $-\mathbf{p}$ or the $-\mathbf{m}$. So the whole mean comes from the source. A point dipole must carry it as a term at the origin, with the delta function $\delta^3(\mathbf{r})$:
$$ \mathbf{E} = \frac{1}{4\pi\varepsilon_0}\,\frac{3(\mathbf{p}\cdot\hat{\mathbf{r}})\hat{\mathbf{r}} - \mathbf{p}}{r^3} - \frac{\mathbf{p}}{3\varepsilon_0}\,\delta^3(\mathbf{r}) , \qquad \mathbf{B} = \frac{\mu_0}{4\pi}\,\frac{3(\mathbf{m}\cdot\hat{\mathbf{r}})\hat{\mathbf{r}} - \mathbf{m}}{r^3} + \frac{2\mu_0\mathbf{m}}{3}\,\delta^3(\mathbf{r}) . $$ {#eq:mpl-contact}
The integral of each delta term over the ball, divided by $V$, gives @eq:mpl-mean-fields. These contact terms do not change the field at any point away from the source. They count only when the field is averaged over a region that holds the source, and an electron in an atom does exactly that.

::: figure fig:mpl-contact {fig=e4-02-contact width=1}
The field at the source. (a) The plane of a small loop, cut through its axis. The flux down through the plane outside the disc of radius $R$ (grey arrows) comes back up through the disc (accent arrows), so the mean field over the disc is $\mu_0\mathbf{m}/2\pi R^3$, along $\mathbf{m}$. (b) The same cut through a pair of charges. The lines that cross the plane between the charges point down, against $\mathbf{p}$. (c) The electron cloud of a hydrogen atom in its lowest state, drawn as a density that is largest at the proton. Averaged over the cloud, the dipole field of the proton cancels and only the contact term is left.
:::

## The line at 21 centimetres

In its lowest state the electron of hydrogen is a round cloud with its largest density at the proton, $1/\pi a_0^3$ in each cubic metre, where $a_0$ is the Bohr radius. The proton is a small magnet with the moment $\mu_\mathrm{p}$, and the electron is a magnet with the moment $\mu_\mathrm{e}$ that sits in the field of the proton. Averaged over a round cloud, the dipole part of @eq:mpl-contact gives zero. Only the contact term is left, and the mean field at the electron is $\tfrac{2}{3}\mu_0\mathbf{m}_\mathrm{p}/\pi a_0^3$. The energy $-\mathbf{m}_\mathrm{e}\cdot\overline{\mathbf{B}}$ is lowest when the two moments point the same way. The electron has a negative charge, so its moment points against its spin, and the lower state has the two spins opposite. Quantum mechanics of two spins of one half puts the two states apart by $4\mu_\mathrm{e}\mu_\mathrm{p}$ times $\tfrac{2}{3}\mu_0/\pi a_0^3$. Two classical magnets turned from one way to the other would differ by $2\mu_\mathrm{e}\mu_\mathrm{p}$ times the same factor. The gap is
$$ \Delta E = \frac{8\mu_0}{3}\,\frac{\mu_\mathrm{e}\,\mu_\mathrm{p}}{\pi a_0^3} . $$ {#eq:mpl-hyperfine}
When the spin of the electron flips, the atom gives out or takes in a photon of this energy (@fig:mpl-hydrogen).

::: figure fig:mpl-hydrogen {fig=e4-02-hydrogen width=0.9}
The two lowest states of hydrogen. (a) With the contact term of a current loop (the measured case), the state with the spins of the electron and the proton the same way lies above the state with them opposite, by $h \times \qty{1420}{MHz}$. (b) If the proton were a pair of magnetic charges, its contact term would have the sign and the size of the electric one, $-\tfrac{1}{3}$ in place of $\tfrac{2}{3}$. The order of the two states would turn round, with half the gap.
:::

::: example ex:mpl-hydrogen (The line of hydrogen from the contact term)
Find the frequency and the wavelength of the photon from @eq:mpl-hyperfine. The moments are $\mu_\mathrm{e} = \qty{9.2848e-24}{J/T}$ and $\mu_\mathrm{p} = \qty{1.4106e-26}{J/T}$.

*Estimate.* The field of the proton at the distance $a_0$ is about $\mu_0\mu_\mathrm{p}/4\pi a_0^3 = \qty{1e-7}{T.m/A} \times \qty{1.4e-26}{J/T}/\qty{1.5e-31}{m^3} \approx \qty{0.01}{T}$. The electron in it has the energy $\mu_\mathrm{e}B \approx \qty{1e-25}{J}$. A few times that, divided by $h$, is about a gigahertz.

*Solution.* With $a_0 = \const{a_0}$,
$$ \Delta E = \frac{8\mu_0\mu_\mathrm{e}\mu_\mathrm{p}}{3\pi a_0^3} = \qty{9.43e-25}{J} , $$
or 5.88 microelectronvolts. The frequency is $\nu = \Delta E/h = \qty{1.4228e9}{Hz}$, and the wavelength is $\lambda = c/\nu = \qty{0.2107}{m}$. The proton is not fixed. The electron and the proton turn about their centre of mass, which shrinks the cloud by the factor $1 + m_\mathrm{e}/m_\mathrm{p}$ and lowers its density at the proton by the cube of it. That brings the frequency down to \qty{1420.49}{MHz}.

*Check.* The measured frequency is \qty{1420.405751766}{MHz} [@gould1994], which the calculation misses by 6 parts in $10^5$. The rest comes from small effects of quantum electrodynamics and from the size of the proton. If the proton were a pair of magnetic charges, the contact term $-\tfrac{1}{3}$ would give a gap of half the size, \qty{711}{MHz}, with the states in the other order. The measured line says that the field inside the proton points along its moment. The moment of the proton is made by moving charges, not by magnetic charges.
:::

Ewen and Purcell found this line in the radio sky in 1951, from the hydrogen gas between the stars [@ewen1951]. Its wavelength of \qty{21}{cm} passes through the dust that hides the light of the stars, and radio astronomers use it to map the arms of the Milky Way.

## The magnet inside the Earth

F4 fitted the field of the Earth with spherical harmonics (@sec:lgd-earth). The terms of degree 1 are a dipole at the centre, with the field $B_0 = \qty{29733}{nT}$ on its equator in 2025 (@ex:lgd-earth-dipole). By @eq:mpl-magnetic-field its moment is $4\pi a^3B_0/\mu_0$, with $a$ the radius of the model, about $\qty{7.7e22}{A.m^2}$. Its axis is tilted by \qty{9.21}{°} from the axis of spin, and the moment points south, so the end of the magnet under the Arctic is a south pole. This dipole carries 93 % of the power of the field at the ground (@eq:lgd-lowes). No one thinks a bar magnet sits in the core: iron loses its magnetization above about \qty{770}{°C}, and the core is far hotter. The dipole comes from currents in the liquid iron of the outer core. Its shape is that of @eq:mpl-magnetic-field because the core is far below the ground. The higher terms have fallen away by the time the field reaches us, as the terms of a far charge do.

::: check chk:mpl-magnetic
1. A square loop with sides of \qty{2}{cm} carries \qty{3}{A}. What is its moment, and what field does it make \qty{50}{cm} away on its axis and on its equator?
2. The phone reads \qty{24.4}{\micro T} at \qty{10}{cm} from a disc, on the table. What reading do you expect at \qty{10}{cm} straight above the disc, on its axis?
3. The mean of $\mathbf{B}$ over a ball that holds a loop points along $\mathbf{m}$. Why does the same argument not make the mean of $\mathbf{E}$ over a ball round a dipole point along $\mathbf{p}$?
:::
