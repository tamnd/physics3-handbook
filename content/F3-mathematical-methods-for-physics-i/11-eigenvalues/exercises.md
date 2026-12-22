---
title: Exercises
---

## Directions that do not turn

::: exercise exr:eig-shear {level=1 kind=computation}
The shear $\mathsf{S} = \begin{pmatrix} 1 & 0.5 \\ 0 & 1 \end{pmatrix}$ slides each horizontal line of a sheet to the right by half its height above the origin, as in @fig:eig-exr-shear. (a) Find the characteristic equation and the eigenvalues. (b) Find all the eigenvectors. How many directions stay on their line? (c) Explain from the picture why no other direction does, and why this does not contradict @sec:eig-symmetric.
:::

::: figure fig:eig-exr-shear {fig=f3-11-exr-shear width=0.7}
The shear of @exr:eig-shear on a unit square and a unit circle. The horizontal axis (accent) stays on its line.
:::

::: exercise exr:eig-rotation-3d {level=2 kind=computation}
(a) Show that the rotation $\mathsf{R}_z(\theta)$ of @eq:mtx-rotation-z has the eigenvector $(0, 0, 1)$ with the eigenvalue 1, and find its other two eigenvalues. (b) The matrix with the rows $(0, 0, 1)$, $(1, 0, 0)$ and $(0, 1, 0)$ sends the $x$ axis to the $y$ axis, the $y$ axis to the $z$ axis and the $z$ axis to the $x$ axis, as in @fig:eig-exr-rotation-3d. Find the eigenvector with the eigenvalue 1: this is the axis of the turn. (c) A rotation by $\theta$ about any axis has the trace $1 + 2\cos\theta$. Find the angle of the turn in (b).
:::

::: figure fig:eig-exr-rotation-3d {fig=f3-11-exr-rotation-3d width=0.7}
The turn of @exr:eig-rotation-3d takes each axis to the next one. The axis of the turn (accent) is the line through the origin and $(1, 1, 1)$.
:::

## Coupled masses

::: exercise exr:eig-three-masses {level=2 kind=computation}
Three equal masses $m$ on a line are joined to each other and to two walls by four springs $k$, as in @fig:eig-exr-three-masses. (a) Write $\mathsf{K}$, and show that its characteristic equation is $(2 - \lambda)\big[(2 - \lambda)^2 - 2\big] = 0$, with $\lambda$ in units of $k$. (b) Find the three eigenvalues and the mode shapes. (c) Give the frequencies as multiples of $\sqrt{k/m}$, and check the eigenvalues with the trace and the determinant. (d) In which mode does the middle mass stay at rest, and why?
:::

::: figure fig:eig-exr-three-masses {fig=f3-11-exr-three-masses width=1}
Three masses $m$ and four springs $k$ between two walls, for @exr:eig-three-masses, with the shifts $x_1$, $x_2$ and $x_3$.
:::

::: exercise exr:eig-unequal-carts {level=2 kind=computation}
The carts of @ex:eig-carts are changed: the right cart now has the mass $2m$, as in @fig:eig-exr-unequal-carts, with $m = \qty{0.50}{kg}$ and $k = \qty{20}{N/m}$. (a) Write $\det(\mathsf{K} - \omega^2\mathsf{M}) = 0$ as a quadratic in $u = m\omega^2/k$, and find the two frequencies. (b) Find the two mode shapes. Are they at right angles? (c) Show that $\mathbf{a}_1^\mathsf{T}\mathsf{M}\,\mathbf{a}_2 = 0$.
:::

::: figure fig:eig-exr-unequal-carts {fig=f3-11-exr-unequal-carts width=1}
Two carts of mass $m$ and $2m$ and three springs $k$, for @exr:eig-unequal-carts.
:::

::: exercise exr:eig-two-floor {level=1 kind=computation}
A tower has two floors of \qty{0.200}{kg} on storeys of \qty{800}{N/m}, as in @fig:eig-exr-two-floor. (a) Write $\mathsf{K}/k$ and find its eigenvalues. (b) Show that the two frequencies are $\sqrt{k/m}/\varphi$ and $\varphi\sqrt{k/m}$, where $\varphi = (1 + \sqrt{5})/2$ is the golden ratio, and give them in hertz. (c) Find the mode shapes, and say in which mode the two floors move in opposite directions.
:::

::: figure fig:eig-exr-two-floor {fig=f3-11-exr-two-floor width=0.6}
A tower of two floors of mass $m$ on storeys of stiffness $k$, for @exr:eig-two-floor.
:::

::: exercise exr:eig-beat-design {level=2 kind=estimation}
You want two pendulums of length \qty{1.00}{m} with bobs of \qty{0.50}{kg} to swap their swing every \qty{15}{s}, so that the beat period is \qty{30}{s}. (a) Find the stiffness of the coupling spring. (b) One string turns out \qty{1.0}{cm} longer than the other. Find $\delta$ and $c$ of @eq:eig-detuned, and say whether the swap is still nearly complete. (c) At most the share $c^2/(c^2 + \delta^2)$ of the energy passes to the second bob. How large may the difference of the strings be before only half of the energy passes?
:::

## Molecules and bodies

::: exercise exr:eig-co2-isotope {level=2 kind=data}
In carbon dioxide made with carbon-13, $m_\mathrm{C} = \qty{13.003}{u}$, and the springs are those of @ex:eig-co2. (a) Predict the wave number of the antisymmetric stretch, and compare it with the band at \qty{2284.5}{cm^-1} that Nielsen measured in 1938 [@nielsen1938]. (b) Predict the wave number of the symmetric stretch. Why does the model give no shift? (c) What does the agreement in (a) say about the claim that the springs do not depend on the masses?
:::

::: exercise exr:eig-plate-square {level=1 kind=computation}
A square plate of \qty{1.0}{kg} and side \qty{0.20}{m} turns about axes in its plane through one corner, as in @fig:eig-exr-plate-square. (a) Write its inertia tensor @eq:eig-inertia. (b) Find the principal moments and the principal axes. (c) One principal axis is the diagonal through the corner. Check its moment against the moment of a square about a line through its centre in its plane, $Ma^2/12$.
:::

::: figure fig:eig-exr-plate-square {fig=f3-11-exr-plate-square width=0.6}
A square plate about its corner, for @exr:eig-plate-square, with the diagonal through the corner (dashed).
:::

## Computation

::: exercise exr:eig-go-tower {level=2 kind=computation}
The Go package `examples/F3/towermodes` finds the modes of a tower of $n$ equal floors by the rotations of Jacobi, and `numpy.linalg.eigh` does the same in Python. (a) Run it for $n = 3$ with the tower of @ex:eig-tower, and check the three frequencies. (b) Run it for $n = 10$ floors of \qty{0.200}{kg} on storeys of \qty{800}{N/m}, and find the ratios $f_2/f_1$ and $f_3/f_1$. (c) A tall wall that bends only by shear has its mode frequencies in the ratio $1 : 3 : 5$. Compare with (b), and explain why the tower of 3 floors is further from it.
:::

## The tower lab

::: exercise exr:eig-lab-predict {level=1 kind=computation}
In @lab:eig-tower a reader finds the same stiffness \qty{800(20)}{N/m} for each storey, with one error common to all three, and weighs each floor at \qty{200}{g}. (a) From @ex:eig-tower, give the three mode frequencies with their uncertainties. (b) The video gives 4.42, 12.37 and \qty{17.82}{Hz}. How many uncertainties from the prediction is each? (c) What mass on each floor would bring the lowest frequency down to \qty{4.42}{Hz}? Compare the extra mass with the columns, \qty{7.2}{g} a storey.
:::

::: exercise exr:eig-lab-ratios {level=2 kind=derivation}
(a) Show that if every storey stiffness of a tower is multiplied by the same factor $s$ and every floor mass by the same factor $\mu$, each mode frequency is multiplied by $\sqrt{s/\mu}$, and the ratios $f_2/f_1$ and $f_3/f_1$ do not change. (b) In @lab:eig-tower the mm paper stands a little behind the marks, so that every shift is read \qty{2}{\%} too large. What does this do to the three $k$, to the model frequencies and to the ratios? (c) A tower has floors of \qty{200}{g} and storeys of \qty{800}{N/m}, except one storey of \qty{880}{N/m}. With a program, find the ratios for each choice of the stiff storey, and compare them with 2.802 and 4.049 for equal storeys. Can ratios measured to \qty{0.1}{\%} tell which storey is stiffer?
:::

::: exercise exr:eig-lab-shape {level=2 kind=data}
Tracker follows all three floors of @lab:eig-tower, so each peak has a height on each floor. After the tap on floor 3 the peak of mode 1 is 765.2, 1396.6 and \qty{1742.3}{\mu m} high on floors 1, 2 and 3. After the tap on floor 1 the peak of mode 3 is 50.5, 65.2 and \qty{30.2}{\mu m} high. (a) Scale each set so that its largest entry is 1, and compare with the shapes $\mathbf{a}_1$ and $\mathbf{a}_3$ of @ex:eig-tower. (b) The heights carry no signs. How can you find from the video which floors move against each other in mode 3? (c) The Hann window lowers each peak. Why does it not change the shape found in (a)?
:::
