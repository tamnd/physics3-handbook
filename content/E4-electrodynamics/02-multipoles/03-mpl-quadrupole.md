---
title: The quadrupole
---

When the charge and the dipole are both zero, the third term of @eq:mpl-expansion leads, and by @thm:mpl-first-moment it no longer depends on the origin. This section finds the axes of the tensor $Q_{ij}$, its field, and its energy in a field that varies. The measured quadrupoles of a molecule and of two nuclei then tell which way their charge is stretched.

## The tensor and its axes

The tensor $Q_{ij}$ of @eq:mpl-moments is real and symmetric. Under a turn of the axes its components change by the rule of F4, $Q'_{ij} = R_{ik}R_{jl}Q_{kl}$ (@eq:tns-tensor-rule), and the trace stays zero. Like the inertia tensor (@sec:tns-inertia), it has three **principal axes** at right angles, and in them it is diagonal:
$$ Q = \begin{pmatrix} Q_1 & 0 & 0 \\ 0 & Q_2 & 0 \\ 0 & 0 & Q_3 \end{pmatrix} , \qquad Q_1 + Q_2 + Q_3 = 0 . $$ {#eq:mpl-principal}
The five numbers of $Q_{ij}$ are now three angles that place the axes and two principal values. A body with an axis of symmetry along $z$ has $Q_1 = Q_2 = -Q_3/2$, so one number, $Q_{zz}$, says all. If $Q_{zz} > 0$, the charge is stretched along the axis or the positive charge sits at its ends. If $Q_{zz} < 0$, the charge is squashed toward the plane $z = 0$ or the negative charge sits at the ends.

The likeness to the inertia tensor is closer than a shared method. For a set of masses, $\sum m(3x_ix_j - r^2\delta_{ij}) = I_{kk}\delta_{ij} - 3I_{ij}$, as the definitions show in one line. So the mass quadrupole of a body has the axes of its inertia tensor. The flattening of the Earth, which gives the coefficient $J_2$ of F4 (@eq:lgd-j2), is a difference of two principal moments of inertia, and @sec:mpl-interaction meets it again as the source of a torque.

@fig:mpl-quads shows two simple quadrupoles. The linear one has $q$ at $z = \pm d$ and $-2q$ at the origin, so $Q_{zz} = 2(qd^2 + qd^2) = 4qd^2$ and $Q_{xx} = Q_{yy} = -2qd^2$. The square one has $q$ at $(\pm a, 0, 0)$ and $-q$ at $(0, \pm a, 0)$. Then $Q_{xx} = 2q(3a^2 - a^2) - 2q(-a^2) = 6qa^2$, $Q_{yy} = -6qa^2$ and $Q_{zz} = 0$. It has no axis of symmetry, and its principal values are $6qa^2$, $-6qa^2$ and $0$. Turn the same square by $45°$ about $z$, and the tensor in the old axes has only $Q_{xy} = Q_{yx} = 6qa^2$. A tensor with only off-diagonal parts is a square quadrupole seen at an angle.

::: figure fig:mpl-quads {fig=e4-02-quads width=1}
Field lines (ink) and equipotentials (grey) in a plane through the charges. (a) The linear quadrupole, $q$, $-2q$, $q$ on the $z$ axis: the field leaves the two ends and returns along the equator. (b) The square quadrupole, $+q$ on the $x$ axis and $-q$ on the $y$ axis: the lines run from each positive charge to the two negative ones beside it. The equipotential $V = 0$ is the pair of diagonals.
:::

## The field of a quadrupole

Far away the potential is the third term of @eq:mpl-expansion, $V = Q_{ij}x_ix_j/(8\pi\varepsilon_0r^5)$. It falls as $1/r^3$, and the field as $1/r^4$. For an axial quadrupole it is $Q_{zz}P_2(\cos\theta)/(8\pi\varepsilon_0r^3)$, and its gradient gives
$$ E_r = \frac{3Q_{zz}}{8\pi\varepsilon_0r^4}\,P_2(\cos\theta) , \qquad E_\theta = \frac{3Q_{zz}}{8\pi\varepsilon_0r^4}\,\cos\theta\sin\theta . $$ {#eq:mpl-quad-field}
On the axis the field is $3Q_{zz}/(8\pi\varepsilon_0r^4)$, pointing out for $Q_{zz} > 0$. On the equator it is half as large and points in. At $45°$ from the axis, where $P_2$ is $1/4$, it is largest across the radius.

::: example ex:mpl-linear (The linear quadrupole)
Take $q = \qty{1}{nC}$ and $d = \qty{1}{cm}$ in the linear quadrupole of @fig:mpl-quads (a). Find the field on the axis at \qty{5}{cm} from the middle, from the quadrupole term and exactly.

*Estimate.* $Q_{zz} = 4qd^2 = \qty{4e-13}{C.m^2}$. The size of the field is about $Q_{zz}/(4\pi\varepsilon_0r^4) = \qty{575}{V/m}$, times a factor of order 1.

*Solution.* @eq:mpl-quad-field on the axis gives
$$ E = \frac{3Q_{zz}}{8\pi\varepsilon_0r^4} = \frac{3 \times \qty{4e-13}{C.m^2} \times \qty{8.988e9}{N.m^2/C^2}}{2 \times (\qty{0.05}{m})^4} = \qty{863}{V/m} . $$
The exact field is the sum of three point fields, $q/(4\pi\varepsilon_0)\,[1/(r - d)^2 + 1/(r + d)^2 - 2/r^2] = \qty{924}{V/m}$. The quadrupole term is \qty{6.6}{\%} low.

*Check.* The potential of this line is the one of F4 (@ex:lgd-three-charges): there $2q\,d^2P_2/(4\pi\varepsilon_0r^3)$, here $Q_{zz}P_2/(8\pi\varepsilon_0r^3)$ with $Q_{zz} = 4qd^2$. The next term is the hexadecapole, $\ell = 4$, and on the axis it adds $(d/r)^2$ times $5/3$ of the quadrupole field, \qty{6.7}{\%}.
:::

The pair of opposite magnets of the opening is the same kind of object with magnetic dipoles. Two dipoles $+\mathbf{m}$ and $-\mathbf{m}$ at the distance $s$ form a quadrupole whose moment is of order $ms$, and its field is the difference of two dipole fields a distance $s$ apart. On the line through their centres that difference is $s$ times the derivative of $\mu_0m/(4\pi x^3)$, which is $3\mu_0ms/(4\pi x^4)$. So the field of the pair is that of one disc times $3s/x$. This answers the Predict question. With the discs \qty{2}{cm} apart instead of \qty{1}{cm}, the reading at \qty{15}{cm} doubles. The far-field formula gives \qty{1.44}{\micro T} and \qty{2.89}{\micro T}, and the exact sums of two dipole fields give \qty{1.45}{\micro T} and \qty{2.93}{\micro T}. Two opposite dipoles do not cancel. They leave a quadrupole that grows with their distance apart.

## Carbon dioxide

A molecule of carbon dioxide is straight, O=C=O, with the carbon atom in the middle and bonds of \qty{116.0}{pm}. Its symmetry kills the dipole, so its first moment is the quadrupole, and that moment does not depend on the origin. It has been measured by the birefringence that a field gradient makes in the gas, an effect that Buckingham and Disch first used for it [@buckingham1963]. A recent value is $\Theta = (-14.31 \pm 0.74) \times 10^{-40}\ \unit{C.m^2}$ [@chetty2011].

::: example ex:mpl-co2 (The charges of carbon dioxide)
Model the molecule with $-\delta$ on each oxygen atom at $z = \pm b$ and $+2\delta$ on the carbon atom at the origin, with $b = \qty{116.0}{pm}$. Find $\delta$ from the measured $\Theta$, and the field \qty{1}{nm} away on the axis.

*Estimate.* The model is the linear quadrupole with $q = -\delta$ and $d = b$, so $Q_{zz} = -4\delta b^2$ and $\Theta = Q_{zz}/2 = -2\delta b^2$. For $\delta = e$, $\Theta$ would be $\qty{-4.3e-39}{C.m^2}$, three times the measured value.

*Solution.* The sign is negative, so the oxygen ends are negative, as the model has them. In size,
$$ \delta = \frac{\lvert\Theta\rvert}{2b^2} = \frac{\qty{14.31e-40}{C.m^2}}{2 \times (\qty{116.0e-12}{m})^2} = \qty{5.32e-20}{C} = 0.332\,e . $$
On the axis, @eq:mpl-quad-field with $Q_{zz} = 2\Theta$ gives the size $3\lvert\Theta\rvert/(4\pi\varepsilon_0r^4) = \qty{3.9e7}{V/m}$ at \qty{1}{nm}, pointing in toward the molecule. A water molecule gives \qty{1.1e8}{V/m} at the same distance on its axis (@ex:efl-water-field), three times more, and its field falls one power more slowly.

*Check.* The charges come out near a third of $e$, as for water in @ex:mpl-water. Buckingham's first value, $-4.1 \times 10^{-26}$ in the units of electrostatics, $\unit{esu.cm^2}$, is $\qty{-13.7e-40}{C.m^2}$, within the error of the recent one.
:::

The quadrupole of carbon dioxide is why the gas sticks to some surfaces and not to others. A positive ion in the wall of a porous solid pulls on the negative ends of the molecule, and the molecule settles end on. @exr:mpl-ion-co2 finds the energy of the two ways for it to sit.

## The quadrupole of a nucleus

A nucleus has no electric dipole moment in its ground state, for reasons of symmetry that quantum mechanics gives. Its first moment after the charge is the quadrupole. Nuclear physics quotes it as an area,
$$ Q = \frac{1}{e}\int\rho\,(3z^2 - r^2)\,\mathrm{d}V = \frac{Q_{zz}}{e} , $$ {#eq:mpl-nuclear-q}
taken in the state whose spin points as nearly along $z$ as quantum mechanics allows. The unit is the barn, $\qty{1}{b} = \qty{1e-28}{m^2} = \qty{100}{fm^2}$. A positive $Q$ means a nucleus stretched along its spin, like a rugby ball, which is called prolate. A negative $Q$ means one squashed along it, like a lentil, which is called oblate (@fig:mpl-nuclei).

::: figure fig:mpl-nuclei {fig=e4-02-nuclei width=1}
The shapes behind the sign of $Q$, drawn as spheroids of uniform charge round the axis of the spin (dashed). (a) Prolate, $Q > 0$: longer along the axis. (b) A sphere, $Q = 0$. (c) Oblate, $Q < 0$: shorter along the axis. The shape of (a) is drawn for $^{175}\mathrm{Lu}$, whose half axes in its own frame are about \qty{7.7}{fm} and \qty{5.7}{fm} (@exr:mpl-spheroid).
:::

The deuteron, one proton and one neutron, has $Q = \qty{0.286}{fm^2}$: it is slightly prolate, and a spherical deuteron would have $Q = 0$. That small number showed in 1939 that the force between a proton and a neutron depends on the direction of their spins relative to the line that joins them [@krane1988]. Most light nuclei have moments of a tenth of a barn or less. The nucleus $^{17}\mathrm{O}$ has about $-0.026$ b and is oblate. Between the closed shells of protons and neutrons the moments grow large. The table of Stone gives $Q = \qty{+3.49}{b}$ for $^{175}\mathrm{Lu}$, the most common isotope of lutetium [@stone2021].

How stretched is lutetium? A spheroid of uniform charge $Ze$ with the half axis $a$ along its symmetry axis and $b$ across it has $Q_0 = \tfrac{2}{5}Z(a^2 - b^2)$ in its own frame (@exr:mpl-spheroid). The measured $Q$ is smaller than $Q_0$: the spin $I$ cannot point exactly along $z$, so the axis of the nucleus wobbles round $z$ and the moment averages down. For a deformed nucleus in its lowest state the factor is $I(2I - 1)/((I + 1)(2I + 3))$ [@krane1988], which is $7/15$ for $I = 7/2$. Then $Q_0 = \qty{7.48}{b}$ and $a^2 - b^2 = 5Q_0/2Z = \qty{26.3}{fm^2}$. Take $(a + b)/2$ as the radius $1.2A^{1/3}\ \unit{fm} = \qty{6.71}{fm}$. Then $a - b = \qty{26.3}{fm^2}/\qty{13.42}{fm} = \qty{1.96}{fm}$, about \qty{29}{\%} of the radius.

## The energy in a field gradient

Carry the expansion of @eq:mpl-dipole-energy one step further. The next term is $\tfrac{1}{2}\sum_n q_n\,x_{n,i}x_{n,j}\,\partial_i\partial_jV_\mathrm{e}$. The external potential has its sources elsewhere, so $\partial_i\partial_iV_\mathrm{e} = 0$, and we may subtract $\tfrac{1}{6}\sum_n q_n r_n^2\,\delta_{ij}$ from the second moment without changing the sum. What is left is $Q_{ij}$:
$$ U = q\,V_\mathrm{e} - p_i\,E_i - \frac{1}{6}\,Q_{ij}\,\partial_iE_j + \cdots , $$ {#eq:mpl-energy-series}
with the field and its derivatives at the origin. A uniform field acts on the charge and on the dipole. A quadrupole feels only the gradient of the field, and it is turned and pushed by it.

For an axial quadrupole in a gradient with the same axis, write $V_{zz} = \partial^2V_\mathrm{e}/\partial z^2 = -\partial E_z/\partial z$. Since the gradient has no trace, $V_{xx} = V_{yy} = -V_{zz}/2$, and the sum $Q_{ij}V_{ij}$ is $Q_{zz}V_{zz}(1 + \tfrac{1}{4} + \tfrac{1}{4})$. The energy is
$$ U = \frac{Q_{zz}\,V_{zz}}{4} . $$ {#eq:mpl-quad-energy}
It changes when the axis of the quadrupole turns away from that of the gradient. For a nucleus this energy depends on the direction of the spin, so it splits the levels of the spin by small amounts that radio waves can measure.

::: example ex:mpl-gradient (A deuteron near a charge)
A deuteron sits \qty{0.1}{nm} from a point charge $e$, with its spin along the line between them. Find the field gradient, the energy of @eq:mpl-quad-energy, and the frequency $U/h$.

*Estimate.* The gradient of the field of a charge is about $e/(4\pi\varepsilon_0a^3) = \qty{1.4e21}{V/m^2}$, and $eQ$ is about \qty{5e-50}{C.m^2}, and with the factor $1/2$ from $V_{zz}/4$ the energy should be a few times $10^{-29}$ J.

*Solution.* Along the line from the charge, $V_\mathrm{e} = e/(4\pi\varepsilon_0\lvert z - a\rvert)$, and at the deuteron $V_{zz} = 2e/(4\pi\varepsilon_0a^3) = \qty{2.88e21}{V/m^2}$. With $Q_{zz} = eQ = \qty{1.602e-19}{C} \times \qty{0.286e-30}{m^2}$,
$$ U = \frac{eQ\,V_{zz}}{4} = \qty{3.3e-29}{J} , \qquad \frac{U}{h} = \qty{50}{kHz} . $$

*Check.* The energy is positive. The positive charge pushes on the positive tips of the prolate deuteron more than it pulls on its waist, so the deuteron would rather lie across the line. A frequency of tens of kilohertz is a radio frequency, and the splittings of this kind are measured by nuclear magnetic resonance in molecules and crystals.
:::

::: check chk:mpl-quadrupole
1. Charges $q$ at $(\pm a, 0, 0)$ and $(0, \pm a, 0)$, and $-4q$ at the origin. Find $Q_{ij}$. Is it axial, and about which axis?
2. A quadrupole sits in a uniform field. Is there a torque on it? A force?
3. In the Predict question, what does the far-field formula give at \qty{15}{cm} for discs \qty{3}{cm} apart, and why does it then begin to fail?
:::
