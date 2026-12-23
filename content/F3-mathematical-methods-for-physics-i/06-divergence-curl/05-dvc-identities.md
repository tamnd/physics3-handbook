---
title: Two zeros
---

You leave a hut in the hills, walk all day, and come back to the hut in the evening. Whatever path you took, you have climbed as much as you have descended. This plain fact about heights is the first result of this section in disguise: the gradient of a field never has a curl. It gives you a quick test of whether a force can have a potential energy.

You now know three derivatives. The gradient turns a scalar field into a vector field, the divergence turns a vector field into a scalar field, and the curl turns a vector field into another vector field. So you can take one after another. Two of these chains always give zero, whatever the field, and a third gives a new derivative, the Laplacian.

## The curl of a gradient

Let $f$ be a scalar field whose second partial derivatives are continuous. The $z$ component of the curl of its gradient is, by @eq:dvc-curl-z,
$$ (\nabla \times \nabla f)_z = \frac{\partial}{\partial x}\,\frac{\partial f}{\partial y} - \frac{\partial}{\partial y}\,\frac{\partial f}{\partial x} . $$
The two mixed derivatives are equal: for such a field, the order in which you take the two partial derivatives does not matter. This is the theorem of the symmetry of the second derivatives, proved in math3:N2, Chapter 6. It needs the continuity, and fails for some fields without it. So the $z$ component is zero, and the other two are zero in the same way:
$$ \nabla \times (\nabla f) = \mathbf{0} . $$ {#eq:dvc-curl-grad}
A gradient has no curl. The walk from the hut and back shows why. Round a small loop, each step adds $\nabla f \cdot \Delta\mathbf{l}$ to the circulation, and by @eq:grd-df this is the change of $f$ along the step. When you are back at the start, $f$ has its old value again, so the changes add up to zero.

## A test for a potential

With a potential energy, many problems of mechanics become short, so you want to know whether a given force has one. A force that comes from a potential energy, $\mathbf{F} = -\nabla U$ as in @eq:grd-force-potential, has no curl, by @eq:dvc-curl-grad. So a force with a curl at some point cannot come from a potential, and the work it does round a closed loop need not be zero. You can run this test on the components of the force, without looking for $U$.

The reverse holds with a condition on the region. Every closed loop in it must be able to shrink to a point without leaving the region. If this is so, and $\nabla \times \mathbf{F} = \mathbf{0}$ at every point, then $\mathbf{F} = -\nabla U$ for some $U$ in that region. Chapter 7 shows it with integrals along paths.

The vortex of @eq:dvc-vortex shows that the condition matters. It has no curl away from its axis. But its circulation round every loop that encloses the axis is $\Gamma$, not zero, so it is not a gradient in any region that goes round the axis. The region of all points off the axis has a hole, the axis itself, and a loop round it cannot shrink to a point without crossing the axis.

::: example ex:dvc-force-test (Two forces, one test)
Two forces are $\mathbf{F} = (2axy + bz)\,\hat{\mathbf{x}} + ax^2\,\hat{\mathbf{y}} + bx\,\hat{\mathbf{z}}$ and $\mathbf{G} = k\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$, with $a$, $b$ and $k$ constants. Test which of them can come from a potential energy. For the one that can, find $U$. For the other, take $k = \qty{3.0}{N/m}$ and a circle of radius $R = \qty{0.50}{m}$ about the origin in the $xy$ plane. Find the work that the force does on a body taken once round it counterclockwise.

*Estimate.* $\mathbf{G}$ has the form of a rigid rotation. It has the curl $2k\,\hat{\mathbf{z}}$ and pushes the body along the circle all the way round, so it fails the test. Its size on the circle is $kR = \qty{1.5}{N}$, over a length of about \qty{3}{m}, so its work is near \qty{5}{J}.

*Test.* By @eq:dvc-curl, the components of $\nabla \times \mathbf{F}$ are
$$ \frac{\partial (bx)}{\partial y} - \frac{\partial (ax^2)}{\partial z} = 0 , \qquad \frac{\partial (2axy + bz)}{\partial z} - \frac{\partial (bx)}{\partial x} = b - b = 0 , \qquad \frac{\partial (ax^2)}{\partial x} - \frac{\partial (2axy + bz)}{\partial y} = 2ax - 2ax = 0 . $$
So $\nabla \times \mathbf{F} = \mathbf{0}$ everywhere, and all of space has no holes: $\mathbf{F}$ comes from a potential. For $\mathbf{G}$, $(\nabla \times \mathbf{G})_z = k - (-k) = 2k \ne 0$, and $\mathbf{G}$ does not.

*Potential.* $-\partial U/\partial y = ax^2$ gives $U = -ax^2 y + h(x, z)$. Then $-\partial U/\partial z = bx$ gives $h = -bxz + p(x)$, and $-\partial U/\partial x = 2axy + bz + p'(x)$ must equal $F_x$, so $p$ is a constant:
$$ U = -ax^2 y - bxz + \text{const} . $$
*Work.* On the circle, $\mathbf{G}$ points along the path counterclockwise with the size $kR$, so the work is $kR \cdot 2\pi R = 2\pi k R^2 = \qty{4.712}{J}$.

*Check.* The work of $\mathbf{G}$ is the circulation of @eq:dvc-circulation, and its curl $2k$ times the area $\pi R^2$ of the circle is $2\pi kR^2$ too. A force from a potential would give zero round any closed path.
:::

## The divergence of a curl

Let $\mathbf{A}$ be a vector field with continuous second partial derivatives. The divergence of its curl is, by @eq:dvc-div and @eq:dvc-curl,
$$ \frac{\partial}{\partial x}\left(\frac{\partial A_z}{\partial y} - \frac{\partial A_y}{\partial z}\right) + \frac{\partial}{\partial y}\left(\frac{\partial A_x}{\partial z} - \frac{\partial A_z}{\partial x}\right) + \frac{\partial}{\partial z}\left(\frac{\partial A_y}{\partial x} - \frac{\partial A_x}{\partial y}\right) . $$
Each of the six terms has a partner with the same two derivatives in the other order and the opposite sign, and by the symmetry of the second derivatives the pairs cancel:
$$ \nabla \cdot (\nabla \times \mathbf{A}) = 0 . $$ {#eq:dvc-div-curl}
A curl has no sources. This is the second zero, and it is useful in magnetism. The field $\mathbf{B}$ can be written as the curl of a vector potential $\mathbf{A}$, which E1 uses, and then @eq:dvc-div-curl gives @eq:dvc-div-b at once.

The same zero tells you something about currents. If @eq:dvc-curl-b holds, then $\mu_0\,\nabla \cdot \mathbf{J} = \nabla \cdot (\nabla \times \mathbf{B}) = 0$. So a steady current has no sources, and as much charge flows out of each small box as flows in. On the plates of a capacitor that is being charged, charge piles up. The current is then not steady, and @eq:dvc-curl-b does not hold as written.

## The Laplacian

The third chain is the divergence of a gradient. For a scalar field $f$,
$$ \nabla \cdot \nabla f = \nabla^2 f = \frac{\partial^2 f}{\partial x^2} + \frac{\partial^2 f}{\partial y^2} + \frac{\partial^2 f}{\partial z^2} . $$ {#eq:dvc-laplacian}
This is the Laplacian of $f$, a scalar field. It is not zero in general. It tells you whether the arrows of the gradient close in on a point or spread out from it. On the hill of @fig:dvc-hill, the arrows near the top all point inward, toward the top, so the Laplacian of the height is negative there. Near the foot, where the ground curves up, it is positive.

::: figure fig:dvc-hill {fig=f3-06-hill width=1}
The round hill of Chapter 5. (a) Its contours and the arrows of its gradient, which point up the slope. Near the top the arrows close in on the top, and near the foot they spread out. (b) The Laplacian of the height along a line through the top: negative inside the circle $r = w$ and positive outside it.
:::

There is a second way to read the Laplacian: it compares a value with the values round it (@fig:dvc-laplacian). Take the four neighbours of a point at the distance $h$ along $\pm x$ and $\pm y$ in the plane. By the series of Chapter 2, $f(x + h, y) + f(x - h, y) = 2f + h^2\,\partial^2 f/\partial x^2$ up to terms in $h^4$, and the same for $y$. So the mean of the four neighbours exceeds the value at the point by
$$ \bar f_\text{neighbours} - f \approx \frac{h^2}{4}\,\nabla^2 f . $$ {#eq:dvc-laplacian-mean}
A negative Laplacian means that the point stands above the mean of its neighbours, as a hilltop does. A positive one means that it lies below their mean, as the floor of a valley does. If the Laplacian is zero everywhere in a region, each value equals the mean of its neighbours. Such a field can have no maximum and no minimum inside the region.

::: figure fig:dvc-laplacian {fig=f3-06-laplacian width=0.8}
The Laplacian compares a value with its neighbours. (a) A point at the top of a hill and its four neighbours at the distance $h$: the neighbours are lower, and the Laplacian is negative. (b) A point on a saddle: two neighbours are higher and two lower, and their mean equals the value at the point.
:::

::: example ex:dvc-hill (The Laplacian of a round hill)
The round hill of @ex:grd-hill-slopes has the height $h = h_0 e^{-r^2/w^2}$, with $h_0 = \qty{120}{m}$, $w = \qty{400}{m}$ and $r^2 = x^2 + y^2$. Find its Laplacian at the top and at the point P with $x = \qty{200}{m}$ and $y = \qty{300}{m}$, and check the value at the top with the four neighbours at \qty{10}{m}.

*Estimate.* From the top, the height falls by about $h_0$ over a distance near $w$, so each second derivative is near $-2h_0/w^2$, and the two add to a few thousandths per metre. P is inside the circle $r = w$, so its Laplacian is negative too, but smaller in size.

*Laplacian.* From Chapter 5, $\partial h/\partial x = -(2x/w^2)\,h$. Its derivative along $x$, by the product rule, is
$$ \frac{\partial^2 h}{\partial x^2} = -\frac{2}{w^2}\,h + \frac{4x^2}{w^4}\,h , $$
and the term in $y$ is the same with $y$ for $x$. So
$$ \nabla^2 h = \frac{4h}{w^2}\left(\frac{r^2}{w^2} - 1\right) . $$
At the top, $r = 0$ and $h = h_0$: $\nabla^2 h = -4h_0/w^2 = \qty{-3.000e-3}{m^{-1}}$. At P, $r^2/w^2 = 0.8125$ and $h = h_0 e^{-0.8125} = \qty{53.25}{m}$, so $\nabla^2 h = \qty{-2.496e-4}{m^{-1}}$.

*Neighbours.* At \qty{10}{m} from the top, each neighbour has the height $h_0 e^{-100/160000} = \qty{119.92502}{m}$. The mean is lower than the top by \qty{0.07498}{m}, and by @eq:dvc-laplacian-mean the estimate is $4(\qty{-0.07498}{m})/(\qty{10}{m})^2 = \qty{-2.999e-3}{m^{-1}}$.

*Check.* The Laplacian is negative near the top, where the hill bulges up. It changes sign at $r = w$ and is positive at the foot, where the ground curves up to meet the plain. The unit of a height differentiated twice by a length is $\mathrm{m/m^2} = \mathrm{m^{-1}}$.
:::

The Laplacian joins a potential to its sources. For gravity, $\mathbf{g} = -\nabla\phi$, where $\phi = U/m$ is the potential energy per unit mass. With @eq:dvc-div-g,
$$ \nabla^2 \phi = 4\pi G\rho , $$ {#eq:dvc-poisson}
and in empty space $\nabla^2\phi = 0$, which is the equation of Laplace. So the potential of gravity has no maximum and no minimum in empty space. A body that feels only gravity can therefore never rest in a stable balance at a point away from all mass.

The temperature of a body gives a second example. In a steady state, with no heat made inside the body, the flow of heat $-\lambda\nabla T$ of @eq:grd-fourier has no divergence. So $\nabla^2 T = 0$, and the hottest point lies on the surface. Chapter 9 finds the fields with zero Laplacian that depend only on the distance from a point or from a line.

::: check chk:dvc-identities
1. Show that the force $\mathbf{F} = (y + z)\,\hat{\mathbf{x}} + (x + z)\,\hat{\mathbf{y}} + (x + y)\,\hat{\mathbf{z}}$ has no curl, and find a potential energy for it.
2. Find the Laplacian of $f = x^2 - y^2$ and of $f = x^2 + y^2$. Which can be the temperature of a plate in a steady state with no heat made inside it?
3. A vector field has the divergence $2x$ everywhere. Can it be the curl of another field?
:::
