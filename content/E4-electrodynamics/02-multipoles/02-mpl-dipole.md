---
title: The electric dipole
---

E1 found the field of a dipole on its axis and on its bisector, and quoted the field in other directions without proof (@eq:efl-dipole-far). It also found the torque and the energy of a dipole in a uniform field. This section derives the field in every direction from the second term of @eq:mpl-expansion, and finds the energy and the force in a field that varies. It then spreads dipoles over a surface, and finds the charges of a water molecule from its measured moment.

## The field of a dipole

A point dipole is the limit of a charge $q$ and a charge $-q$ at the distance $d$, with $d \to 0$ and $qd$ held fixed. All its moments vanish except $\mathbf{p}$, so its potential is the second term of @eq:mpl-expansion at every distance:
$$ V = \frac{1}{4\pi\varepsilon_0}\,\frac{\mathbf{p}\cdot\mathbf{r}}{r^3} = \frac{1}{4\pi\varepsilon_0}\,\frac{p\cos\theta}{r^2} , $$ {#eq:mpl-dipole-potential}
with $\theta$ measured from $\mathbf{p}$. Away from the origin this potential obeys Laplace's equation, since it is $-\mathbf{p}\cdot\nabla(1/r)$, a derivative of a harmonic function (@exr:mpl-dipole-lines). The field is minus its gradient. With $\partial_i(p_jx_j) = p_i$ and $\partial_i r^{-3} = -3x_i/r^5$,
$$ E_i = -\frac{1}{4\pi\varepsilon_0}\left(\frac{p_i}{r^3} - \frac{3\,p_jx_j\,x_i}{r^5}\right) , \qquad \mathbf{E} = \frac{1}{4\pi\varepsilon_0}\,\frac{3(\mathbf{p}\cdot\hat{\mathbf{r}})\,\hat{\mathbf{r}} - \mathbf{p}}{r^3} . $$ {#eq:mpl-dipole-field}
This is @eq:efl-dipole-far, now derived. In spherical coordinates its parts are
$$ E_r = \frac{2p\cos\theta}{4\pi\varepsilon_0r^3} , \qquad E_\theta = \frac{p\sin\theta}{4\pi\varepsilon_0r^3} . $$
A field line obeys $\mathrm{d}r/(r\,\mathrm{d}\theta) = E_r/E_\theta = 2\cot\theta$, which gives $r = C\sin^2\theta$. Each line leaves the dipole along its axis and returns from the other side, and the line through the point at the distance $C$ on the equator reaches no farther (@fig:mpl-dipole).

::: figure fig:mpl-dipole {fig=e4-02-dipole width=1}
Field lines in a plane through the axis of a dipole. (a) A point dipole, $\mathbf{p}$ up: the lines $r = C\sin^2\theta$ (ink) for six values of $C$, and the equipotentials (grey). (b) A charge $+q$ and a charge $-q$ at the distance $d$, drawn to the same scale with the same six values of $C$, one more line with $C = 0.75d$, and the axis between the charges. Beyond a few times $d$ the lines are those of (a), and between the charges they run from $+q$ to $-q$, against $\mathbf{p}$.
:::

Between the two charges of a real dipole the field points from $+q$ to $-q$, against $\mathbf{p}$, and it is strong there. The point dipole hides this region in a point.

## Torque, energy and force

Put a rigid set of charges in an external potential $V_\mathrm{e}$ that varies slowly across it. Its energy is $U = \sum q_nV_\mathrm{e}(\mathbf{r}_n)$. Expand $V_\mathrm{e}$ about the origin, $V_\mathrm{e}(\mathbf{r}_n) = V_\mathrm{e}(0) + x_{n,i}\,\partial_iV_\mathrm{e} + \cdots$, and the sum becomes
$$ U = q\,V_\mathrm{e}(0) - \mathbf{p}\cdot\mathbf{E}(0) + \cdots , $$ {#eq:mpl-dipole-energy}
since $\partial_iV_\mathrm{e} = -E_i$. For a neutral body the first term is zero, and the energy is $-pE\cos\theta$, as in E1 (@eq:efl-dipole-energy). The energy is lowest with $\mathbf{p}$ along $\mathbf{E}$. A turn by $\mathrm{d}\theta$ changes it by $pE\sin\theta\,\mathrm{d}\theta$, which is minus the work of the torque, so $\boldsymbol{\tau} = \mathbf{p}\times\mathbf{E}$.

A shift of the whole body by $\mathrm{d}\mathbf{r}$, with $\mathbf{p}$ fixed, changes $U$ by $-\mathrm{d}\mathbf{r}\cdot\nabla(\mathbf{p}\cdot\mathbf{E})$. The force is
$$ \mathbf{F} = \nabla(\mathbf{p}\cdot\mathbf{E}) = (\mathbf{p}\cdot\nabla)\,\mathbf{E} . $$ {#eq:mpl-dipole-force}
The two forms are equal because a static field has no curl. A uniform field turns a dipole and does not push it. In a field that varies, a dipole along the field is pulled toward the place where the field is stronger (@fig:mpl-torque). A molecule of water near an ion of either sign turns its matching end toward the ion and is drawn in. At the distance $r$ from a charge $Q$ the field is $Q/(4\pi\varepsilon_0r^2)$, and @eq:mpl-dipole-force gives the pull $2pQ/(4\pi\varepsilon_0r^3)$ on a dipole that points along it. This is how a shell of water molecules gathers round each ion of salt dissolved in water.

::: figure fig:mpl-torque {fig=e4-02-torque width=1}
A dipole in a field. (a) In a uniform field $\mathbf{E}$ the forces $q\mathbf{E}$ and $-q\mathbf{E}$ are equal and opposite, and the torque $\mathbf{p}\times\mathbf{E}$ turns $\mathbf{p}$ toward $\mathbf{E}$. (b) Near a positive charge the field is stronger on the side of $-q$, and a dipole that points away from the charge is pulled in with $(\mathbf{p}\cdot\nabla)\mathbf{E}$.
:::

::: example ex:mpl-torque (A water molecule in 1 MV/m)
A molecule of water has the moment $p = \qty{6.2e-30}{C.m}$. Find the largest torque on it in a field of \qty{1}{MV/m}, and compare the energy $pE$ with the thermal energy $k_\mathrm{B}T$ at \qty{300}{K}. Does the field line up the molecules of steam?

*Estimate.* A field of \qty{1}{MV/m} is a third of the field at which air breaks down, as strong as a lab field gets in a gas. The moment is an electron charge times \qty{0.04}{nm}.

*Solution.* The torque is largest at $\theta = 90°$: $\tau = pE = \qty{6.2e-30}{C.m} \times \qty{1e6}{V/m} = \qty{6.2e-24}{N.m}$. The energy $pE$ is \qty{6.2e-24}{J}, while $k_\mathrm{B}T = \qty{4.14e-21}{J}$. The ratio is $1.5 \times 10^{-3}$. Collisions turn the molecules far more than the field does, so the field only biases their directions. Statistical mechanics gives the mean of $\cos\theta$ as $pE/(3k_\mathrm{B}T) = 5.0 \times 10^{-4}$ when $pE \ll k_\mathrm{B}T$. To make $pE$ equal to $k_\mathrm{B}T$ would take \qty{6.7e8}{V/m}.

*Check.* The bias is small, but there are about $10^{25}$ molecules in each cubic metre of steam, each with a small mean moment along the field. @exr:mpl-steam adds them up, and Chapter 3 turns the sum into a permittivity.
:::

## The dipole layer

Spread dipoles over a surface, all pointing along its normal $\hat{\mathbf{n}}$, with the moment $\mathcal{D}$ for each square metre. Such a dipole layer is two sheets of charge $\pm\sigma$ a small distance $t$ apart, with $\mathcal{D} = \sigma t$. The potential of a patch $\mathrm{d}A'$ at $\mathbf{r}'$ is @eq:mpl-dipole-potential with $\mathbf{p} = \mathcal{D}\hat{\mathbf{n}}\,\mathrm{d}A'$:
$$ V(\mathbf{r}) = \frac{1}{4\pi\varepsilon_0}\int\mathcal{D}\,\frac{\hat{\mathbf{n}}\cdot(\mathbf{r} - \mathbf{r}')}{\lvert\mathbf{r} - \mathbf{r}'\rvert^3}\,\mathrm{d}A' = \frac{\mathcal{D}\,\Omega}{4\pi\varepsilon_0} \quad (\mathcal{D}\ \text{uniform}) . $$ {#eq:mpl-layer}
The integrand is the solid angle that the patch fills as seen from $\mathbf{r}$, so $\Omega$ is the solid angle of the whole layer, counted positive when $\mathbf{r}$ faces the positive sheet (@fig:mpl-layer). Close in front of the layer it fills half the sky, $\Omega = 2\pi$. Close behind it, $\Omega = -2\pi$. The potential jumps across the layer by
$$ \Delta V = \frac{\mathcal{D}}{\varepsilon_0} . $$ {#eq:mpl-layer-jump}
The field between the sheets is $\sigma/\varepsilon_0$ over the small distance $t$, and its integral is the jump. Outside, the field of a large flat layer is zero. A closed layer goes one step further. If its positive sheet faces in, $\Omega = 4\pi$ at every point inside and zero outside. So there is no field anywhere off the layer, and the inside sits $\mathcal{D}/\varepsilon_0$ above the outside. If the positive sheet faces out, $\Omega = -4\pi$ inside, and the inside sits that much below.

::: figure fig:mpl-layer {fig=e4-02-layer width=1}
A dipole layer. (a) Two sheets $+\sigma$ and $-\sigma$ at the small distance $t$, and the potential along a line across them: flat, a steep rise of $\sigma t/\varepsilon_0$ between the sheets, flat again. (b) A finite layer seen from a point P: the potential at P is $\mathcal{D}\,\Omega/4\pi\varepsilon_0$, with $\Omega$ the solid angle of the layer seen from P (accent cone).
:::

Dipole layers are common at surfaces. At the surface of a metal the electrons spill a little beyond the last row of ions, which leaves a layer with its negative side out. It adds to the work that pulls an electron out of the metal, and two metals in contact differ in it, which is one source of the contact potential between them. The double layer of ions at an electrode in water and the layer of charge on the two faces of the membrane of a cell are two more. The membrane has charge on its two faces but almost none inside, so its field stays in the membrane, and the inside of the cell sits some tens of millivolts below the outside.

## The water molecule

E1 drew the molecule of water to scale (@fig:efl-water) and quoted its moment, $p = \qty{6.19e-30}{C.m}$ or 1.855 debye, from the shift of its microwave lines in a field [@clough1973]. The moment is a sum over all the electrons and nuclei, but a simple model gives a feel for it: a charge $+\delta$ on each hydrogen atom and $-2\delta$ on the oxygen atom (@fig:mpl-water).

::: figure fig:mpl-water {fig=e4-02-water width=0.8}
A point-charge model of the water molecule: $-2\delta$ on the oxygen atom, $+\delta$ on each hydrogen atom, bonds of \qty{95.8}{pm} at $104.5°$ [@hoy1979]. Each bond carries a dipole $\delta b$ that points from the oxygen atom toward the hydrogen atom, and the two add along the line that halves the angle. The moment $\mathbf{p}$ points from the oxygen toward the middle of the hydrogen atoms.
:::

::: example ex:mpl-water (The charges of a water molecule)
Find the charge $\delta$ that the measured moment needs in the model of @fig:mpl-water. A model of liquid water used in many simulations puts $\delta = 0.417\,e$ on bonds of \qty{95.72}{pm} at $104.52°$ [@jorgensen1983]. What moment does it give, and why is it larger?

*Estimate.* The molecule is neutral, so its moment does not depend on the origin (@thm:mpl-first-moment). Put the origin on the oxygen atom. Each hydrogen atom sits about \qty{0.1}{nm} away, so $p \approx 2\delta \times \qty{0.1}{nm} \times \cos 52°$. For $\delta = e$ that is about \qty{2e-29}{C.m}, three times the measured value, so $\delta$ should be near $e/3$.

*Solution.* About the oxygen atom only the two hydrogen atoms count. Their parts across the halving line cancel, and along it each gives $\delta\,b\cos(\alpha/2)$, with $b = \qty{95.8}{pm}$ and $\alpha = 104.5°$. So $p = 2\delta b\cos(\alpha/2)$, and
$$ \delta = \frac{p}{2b\cos(\alpha/2)} = \frac{\qty{6.19e-30}{C.m}}{2 \times \qty{95.8e-12}{m} \times 0.6122} = \qty{5.27e-20}{C} = 0.329\,e . $$
The model of liquid water gives $p = 2 \times 0.417\,e \times \qty{95.72}{pm} \times \cos 52.26° = \qty{7.83e-30}{C.m}$, or 2.35 debye, about a quarter more than the moment of a free molecule.

*Check.* The electrons are shared, so a charge of a third of $e$ on each hydrogen atom is a summary of the cloud, not a count of particles. In the liquid each molecule sits in the field of its neighbours, which pulls its electrons further toward the oxygen and adds to its moment. A model with fixed charges must fold that extra moment into $\delta$, and it does.
:::

::: check chk:mpl-dipole
1. At the point $r = \qty{1}{nm}$, $\theta = 45°$ from a water molecule, how large are $E_r$ and $E_\theta$, and at what angle to $\hat{\mathbf{r}}$ does the field point?
2. A dipole sits in the field of a long charged wire, $E = \lambda/(2\pi\varepsilon_0s)$, pointing away from the wire. Which way is the force, and how does it fall with $s$?
3. A closed dipole layer has $\mathcal{D} = \qty{1e-12}{C/m}$. What is the jump of the potential across it, and what is the field outside?
:::
