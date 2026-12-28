---
title: Stress
---

A test press squeezes a cylinder of concrete \qty{150}{mm} across until it breaks. A common concrete gives way at about \qty{530}{kN}, a stress of \qty{30}{MPa} on the round face. The cracks do not run straight down, along the push, but at a slant, and the broken cylinder often leaves two cones point to point. The push is along the axis, yet the material fails on slanted planes. The force on a plane through a loaded body depends on how the plane is tilted, and this section finds it for every tilt from one table, the stress tensor.

## The force on a cut

Imagine a plane through a loaded body, with the unit normal $\hat{\mathbf{n}}$. The material on the side to which $\hat{\mathbf{n}}$ points pulls or pushes on the material on the other side, across the plane. Divide that force by the area of a small patch of the plane. The result, a vector in pascals, is the **traction on a plane**, $\mathbf{t}(\hat{\mathbf{n}})$. Its part along $\hat{\mathbf{n}}$ is the normal stress $\sigma_\mathrm{n} = \hat{\mathbf{n}}\cdot\mathbf{t}$, positive for a pull, and its part along the plane is the shear stress $\tau$.

Take a bar of the cross section $A$ pulled along its axis with the force $F$, so that a cut straight across carries the stress $\sigma_0 = F/A$. Cut it at a slant instead, with the normal at the angle $\theta$ to the axis (@fig:tns-cut). The slanted cut has the larger area $A/\cos\theta$, and it carries the same force $F$ along the axis. So the traction is $\sigma_0\cos\theta$ along the axis. Split along the normal and along the cut:
$$ \sigma_\mathrm{n} = \sigma_0\cos^2\theta , \qquad \tau = \sigma_0\sin\theta\cos\theta = \tfrac{1}{2}\,\sigma_0\sin 2\theta . $$ {#eq:tns-slant}
The normal stress is largest on the straight cut. The shear is zero there and largest, $\sigma_0/2$, on cuts at $45^\circ$. The concrete cylinder carries \qty{15}{MPa} of shear on those planes. Concrete resists shear less well than a push, so it gives way along slanted planes. A steel bar pulled until it yields shows slanted lines near $45^\circ$ on its polished surface for the same reason.

::: figure fig:tns-cut {fig=f4-12-cut width=1}
A bar pulled with the stress $\sigma_0$ along its axis. (a) A cut straight across: the traction is $\sigma_0$, along the normal, with no shear. (b) A cut with its normal $\hat{\mathbf{n}}$ at $\theta = 30^\circ$ to the axis: the traction $\mathbf{t}$ is still along the axis, with the size $\sigma_0\cos\theta$, and splits into the normal part $\sigma_\mathrm{n} = 0.75\,\sigma_0$ and the shear $\tau = 0.43\,\sigma_0$. (c) $\sigma_\mathrm{n}$ and $\tau$ against the angle $\theta$: the shear is largest at $45^\circ$.
:::

## The stress tensor

In a body loaded in several directions at once, the traction on a plane can point anywhere. Yet it is fixed by the tractions on three planes. Cut a small wedge out of the body, with three faces at right angles to the axes and a fourth with the normal $\hat{\mathbf{n}}$ (@fig:tns-wedge). If the slanted face has the area $A$, the face at right angles to $x_j$ has the area $A\,n_j$. On it acts the traction of a plane whose outward normal is $-\hat{\mathbf{e}}_j$. Write $\sigma_{ij}$ for the component $i$ of the traction on a plane with the normal $+\hat{\mathbf{e}}_j$. The material outside the wedge then pushes on that face with $-\sigma_{ij}A\,n_j$, by Newton's third law. The forces on the wedge must add up to its mass times its acceleration. Both go as its volume, which shrinks faster than the areas as the wedge shrinks. So the forces on the faces balance:
$$ t_i(\hat{\mathbf{n}})\,A - \sigma_{ij}\,A\,n_j = 0 , \qquad t_i(\hat{\mathbf{n}}) = \sigma_{ij}\,n_j . $$ {#eq:tns-cauchy}
The nine numbers $\sigma_{ij}$ give the traction on every plane through a point. They link two vectors, $\hat{\mathbf{n}}$ and $\mathbf{t}$, in a law that holds in all axes, so they form a tensor of rank 2, the stress tensor. Its diagonal entries are the normal stresses on the three faces of a small cube, and the others are the shears. For the bar, with $x_1$ along the axis, the only entry is $\sigma_{11} = \sigma_0$, and @eq:tns-cauchy gives $\mathbf{t} = \sigma_0 n_1\hat{\mathbf{e}}_1$, the traction found above.

In a fluid at rest there is no shear. Every plane feels a push along its normal, the same for every tilt, so $\mathbf{t} = -p\,\hat{\mathbf{n}}$ and
$$ \sigma_{ij} = -p\,\delta_{ij} . $$ {#eq:tns-pressure}
Pressure is a stress with the same table in every set of axes, since $R_{ik}R_{jl}\delta_{kl} = \delta_{ij}$. It has no direction of its own. The force that it gives, $-p\,\hat{\mathbf{n}}A$, takes its direction from the surface it acts on, which is why water pushes on the bottom of a glass downward and on its wall sideways.

The stress tensor is symmetric. Take a small square of side $h$, of unit thickness, from a body in a plane stress. The shear $\sigma_{21}$ on its faces at right angles to $x_1$ gives two opposite forces $\sigma_{21}h$, a distance $h$ apart, so a torque $\sigma_{21}h^2$. The shear $\sigma_{12}$ on the other two faces gives the torque $\sigma_{12}h^2$ the other way. The moment of inertia of the square goes as $h^4$. If the two torques did not cancel, the smaller the square, the faster it would spin up. So $\sigma_{12} = \sigma_{21}$, and in the same way $\sigma_{ij} = \sigma_{ji}$. Of the nine entries only six are free.

::: figure fig:tns-wedge {fig=f4-12-wedge width=1}
Why the stress is a tensor, drawn in a plane. (a) A small wedge with faces at right angles to $x_1$ and $x_2$ and a slanted face with the normal $\hat{\mathbf{n}}$. The faces have the lengths $\ell n_1$, $\ell n_2$ and $\ell$, and the forces on them balance, which gives $t_i = \sigma_{ij}n_j$. (b) A small square with the shears $\sigma_{21}$ on two faces and $\sigma_{12}$ on the other two. Their torques cancel only if $\sigma_{12} = \sigma_{21}$.
:::

::: example ex:tns-can (A scratch on a drink can)
A drink can holds its gas at about \qty{250}{kPa} above the air. The can is \qty{66}{mm} across, and its wall is about \qty{0.10}{mm} thick. Find the stresses in the wall along the axis of the can and round it. Then find the normal stress and the shear on a scratch at $30^\circ$ to the axis, and on a scratch along the axis.

*Estimate.* The wall is $330$ times thinner than the radius, so it must carry hundreds of times the gas pressure: tens of megapascals.

*Solution.* Cut the can along its length. The gas pushes the two halves apart with $p$ times $2r$ for each metre of length, and two walls of the thickness $t$ hold them together, so the stress round the can is $\sigma_\mathrm{h} = pr/t = \qty{250}{kPa}\times\qty{33}{mm}/\qty{0.10}{mm} = \qty{82.5}{MPa}$. Cut it across. The gas pushes on the end with $p\pi r^2$, and the ring of wall $2\pi rt$ holds it, so the stress along the axis is $\sigma_\mathrm{a} = pr/(2t) = \qty{41.25}{MPa}$. With $x_1$ along the axis and $x_2$ round the can, the stress in the wall is $\sigma_{11} = \qty{41.25}{MPa}$, $\sigma_{22} = \qty{82.5}{MPa}$ and no shear. Turn the axes by $30^\circ$, so that $x'_1$ runs along the scratch (@fig:tns-can). By @eq:tns-tensor-rule and @eq:tns-turn-plane,
$$ \sigma'_{11} = \sigma_{11}\cos^2 30^\circ + \sigma_{22}\sin^2 30^\circ = \qty{51.6}{MPa} , \qquad \sigma'_{22} = \sigma_{11}\sin^2 30^\circ + \sigma_{22}\cos^2 30^\circ = \qty{72.2}{MPa} , $$
$$ \sigma'_{12} = (\sigma_{22} - \sigma_{11})\sin 30^\circ\cos 30^\circ = \qty{17.9}{MPa} . $$
The scratch has its normal along $x'_2$. The stress that opens it is $\sigma'_{22} = \qty{72.2}{MPa}$, and the shear along it is \qty{17.9}{MPa}. A scratch along the axis has its normal round the can, and the stress that opens it is the whole of $\sigma_\mathrm{h} = \qty{82.5}{MPa}$, the most of any direction.

*Check.* The trace is $51.6 + 72.2 = 123.8$, the same as $41.25 + 82.5$. At $0^\circ$ the formulas give back $\sigma_{11}$ and $\sigma_{22}$. The stress round the can is twice that along it, so a can, a sausage in boiling water or a frozen water pipe splits along its length. Aluminium for cans yields at about \qty{250}{MPa}, three times the largest stress here.
:::

::: figure fig:tns-can {fig=f4-12-can width=1}
The wall of the drink can of @ex:tns-can. (a) The can with a small square of its wall, which carries \qty{41.25}{MPa} along the axis and \qty{82.5}{MPa} round the can, and a scratch at $30^\circ$ to the axis. (b) A square of the wall turned with the scratch: \qty{51.6}{MPa} along it, \qty{72.2}{MPa} across it, which opens it, and the shear \qty{17.9}{MPa} on all four faces.
:::

## Principal stresses

The stress tensor is symmetric, so it has three principal axes. On a plane at right angles to one of them, the traction lies along the normal and there is no shear. The three normal stresses on those planes are the principal stresses. In the can they lie along the axis and round the can. In a plane stress, with $\sigma_{11}$, $\sigma_{22}$ and $\sigma_{12}$, the eigenvalues of the 2 by 2 table are
$$ \sigma_\pm = \frac{\sigma_{11} + \sigma_{22}}{2} \pm \sqrt{\left(\frac{\sigma_{11} - \sigma_{22}}{2}\right)^2 + \sigma_{12}^2} , \qquad \tan 2\theta_\mathrm{p} = \frac{2\sigma_{12}}{\sigma_{11} - \sigma_{22}} , $$ {#eq:tns-principal-stress}
where $\theta_\mathrm{p}$ is the angle of the first principal axis from $x_1$. Turn the normal of a cut by $\theta$ from $x_1$. By @eq:tns-cauchy and the double angles, the normal stress and the shear on the cut are
$$ \sigma_\mathrm{n} = \sigma_\mathrm{c} + \sigma_\mathrm{d}\cos 2\theta + \sigma_{12}\sin 2\theta , \qquad \tau = -\sigma_\mathrm{d}\sin 2\theta + \sigma_{12}\cos 2\theta , $$ {#eq:tns-mohr}
with $\sigma_\mathrm{c} = (\sigma_{11} + \sigma_{22})/2$, $\sigma_\mathrm{d} = (\sigma_{11} - \sigma_{22})/2$, and the shear taken along the direction $90^\circ$ ahead of the normal. As $\theta$ goes round, the point $(\sigma_\mathrm{n}, \tau)$ runs round a circle with its centre at $\sigma_\mathrm{c}$ and the radius $\sqrt{\sigma_\mathrm{d}^2 + \sigma_{12}^2}$, twice as fast as the cut turns. This is Mohr's circle (@fig:tns-mohr). It crosses the axis $\tau = 0$ at the two principal stresses, and its top and bottom give the largest shear, on cuts $45^\circ$ from the principal axes.

A piece of chalk twisted in the fingers shows it. Its surface is in pure shear, $\sigma_{11} = \sigma_{22} = 0$ and $\sigma_{12} = \tau_0$. By @eq:tns-principal-stress the principal stresses are $\pm\tau_0$, at $45^\circ$ to the axis. Chalk breaks under a pull, so it breaks along a spiral at $45^\circ$ to its length.

::: example ex:tns-bolt (The principal stresses in a bolt)
As a steel bolt is tightened, its shank is stretched along its axis with \qty{400}{MPa}, and the twist of the spanner adds a shear of \qty{150}{MPa} on its surface. Find the principal stresses at the surface, their directions and the largest shear.

*Estimate.* The pull and the shear add up to more than either. The largest principal stress should be above \qty{400}{MPa}, and the second, small, should be a squeeze.

*Solution.* With $x_1$ along the axis and $x_2$ round the shank, $\sigma_{11} = \qty{400}{MPa}$, $\sigma_{22} = 0$ and $\sigma_{12} = \qty{150}{MPa}$. Then $\sigma_\mathrm{c} = \sigma_\mathrm{d} = \qty{200}{MPa}$, and the radius of Mohr's circle is $\sqrt{200^2 + 150^2} = \qty{250}{MPa}$. By @eq:tns-principal-stress
$$ \sigma_+ = 200 + 250 = \qty{450}{MPa} , \qquad \sigma_- = 200 - 250 = \qty{-50}{MPa} , \qquad \tan 2\theta_\mathrm{p} = \frac{2\times 150}{400} = 0.75 , $$
so $2\theta_\mathrm{p} = 36.9^\circ$ and $\theta_\mathrm{p} = 18.4^\circ$. The largest pull, \qty{450}{MPa}, acts $18.4^\circ$ from the axis, and a squeeze of \qty{50}{MPa} at right angles to it. The largest shear is the radius, \qty{250}{MPa}, on cuts $45^\circ$ from these.

*Check.* The sum $450 - 50 = 400$ is the trace $\sigma_{11} + \sigma_{22}$. The product $450\times(-50) = -22\,500$ is the determinant $400\times 0 - 150^2$. Put $\theta = 18.4^\circ$ into @eq:tns-mohr: $\tau = -200\times 0.600 + 150\times 0.800 = 0$, so there is no shear on that plane. The twist raises the largest stress from \qty{400}{MPa} to \qty{450}{MPa}, which is one reason a bolt can snap while it is tightened and not later.
:::

::: figure fig:tns-mohr {fig=f4-12-mohr width=1 interactive=tns-cut}
The stress at the surface of the bolt of @ex:tns-bolt. (a) A square of the surface with \qty{400}{MPa} along the axis and the shear \qty{150}{MPa}, and a cut with the normal $\hat{\mathbf{n}}$ at the angle $\theta$, with its traction $\mathbf{t}$ split into $\sigma_\mathrm{n}$ and $\tau$. (b) Mohr's circle, with its centre at \qty{200}{MPa} and the radius \qty{250}{MPa}. The cut at $\theta = 0$ is the point $(400, 150)$. The principal stresses, \qty{450}{MPa} and \qty{-50}{MPa}, are where the circle crosses the axis, and the top and the bottom are the largest shear. In the moving figure, turn the cut: the point runs round the circle twice as fast.
:::

::: check chk:tns-stress
1. A bar pulled with \qty{100}{MPa} is cut at $60^\circ$ from straight across. Find $\sigma_\mathrm{n}$ and $\tau$ on the cut.
2. Water at a depth of \qty{10}{m} has the pressure \qty{200}{kPa}. Write its stress tensor. What is the traction on a plane tilted at $30^\circ$?
3. The can of @ex:tns-can is cooled, and the pressure falls to \qty{150}{kPa}. What happens to each entry of the stress?
:::
