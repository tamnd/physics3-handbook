---
title: Turning
---

Stir a bucket of water with a stick and take the stick out. The water goes on turning. None is added and none is lost, so the divergence is zero at every point and tells you nothing about this motion. It counts what crosses the faces of a small box, and here the water runs along them.

To catch the turning, swim once round the bucket in your mind. With the water, the flow pushes you forward the whole way. Against it, the flow holds you back the whole way. This push round a closed loop is what we add up in this section. For a small loop it becomes the second derivative of the chapter, the curl, and a small paddle wheel measures it.

## Circulation round a small loop

Go round a closed loop in a flow, in small steps $\Delta\mathbf{l}$. At each step, multiply the component of $\mathbf{v}$ along the step by the length of the step: this is $\mathbf{v} \cdot \Delta\mathbf{l}$. The sum of these products round the whole loop is the circulation of the flow round the loop:
$$ \Gamma = \oint \mathbf{v} \cdot \mathrm{d}\mathbf{l} . $$ {#eq:dvc-circulation}
The circle on the integral sign marks a closed loop, and the loop has a direction. A flow that runs with the loop on every side gives a positive circulation, and a flow that runs against it gives a negative one. If the flow runs with the loop on one side and against it on the other, the two parts can cancel. Circulation has the unit $\mathrm{m^2/s}$. Chapter 7 treats integrals along paths in general. Here the loops are small squares, and the sum has four terms.

Take a square loop in the $xy$ plane with one corner at $(x, y)$ and the sides $\Delta x$ and $\Delta y$, traced counterclockwise as seen from the side of positive $z$ (@fig:dvc-loop). On the bottom side the step is $+\Delta x\,\hat{\mathbf{x}}$, and the side adds $v_x(x, y)\,\Delta x$. On the top side the step is $-\Delta x\,\hat{\mathbf{x}}$, and the side adds $-v_x(x, y + \Delta y)\,\Delta x$. The two sides together give
$$ -\bigl[v_x(x, y + \Delta y) - v_x(x, y)\bigr]\,\Delta x \approx -\frac{\partial v_x}{\partial y}\,\Delta x\,\Delta y . $$
The right side, with the step $+\Delta y\,\hat{\mathbf{y}}$ at $x + \Delta x$, and the left side, with the step $-\Delta y\,\hat{\mathbf{y}}$ at $x$, give $(\partial v_y/\partial x)\,\Delta x\,\Delta y$ in the same way. Divide the circulation by the area $\Delta A = \Delta x\,\Delta y$ of the loop and let the loop shrink to the point:
$$ (\nabla \times \mathbf{v})_z = \lim_{\Delta A \to 0} \frac{\Gamma}{\Delta A} = \frac{\partial v_y}{\partial x} - \frac{\partial v_x}{\partial y} . $$ {#eq:dvc-curl-z}
This is the $z$ component of the curl of $\mathbf{v}$: the circulation per unit area round a small loop at right angles to $z$, traced counterclockwise as seen from positive $z$. It is the **circulation density** of the flow. Its unit is that of the field per metre, the same as for the divergence: $\mathrm{s^{-1}}$ for a velocity. For a flow in a plane, this one component is the whole curl. It is often called the scalar curl or, for a fluid, the vorticity.

::: figure fig:dvc-loop {fig=f3-06-loop width=1}
(a) A small square loop in the plane, traced counterclockwise, in a flow $\mathbf{v}$. On each side, the part of $\mathbf{v}$ along the side is drawn. (b) A flow $v_x$ that grows with $y$: it runs against the loop on the top side more than it runs with it on the bottom side.
:::

Each term of @eq:dvc-curl-z pairs a component with the other axis. The divergence asks whether $v_x$ grows along $x$. The curl asks whether $v_y$ grows along $x$ and whether $v_x$ grows along $y$. The minus sign has a plain meaning. Let $v_x$ be larger on the top side of the loop than on the bottom. Going round counterclockwise, you are pushed back on the top more than you are pushed forward on the bottom, so the circulation is negative.

## Three components

In space the water can turn about any axis, and one number is not enough. A loop in the $yz$ plane gives the $x$ component of the curl, and a loop in the $zx$ plane gives the $y$ component. The letters move round in the order $x \to y \to z \to x$, and each loop is traced counterclockwise as seen from the positive end of its own axis:
$$ \nabla \times \mathbf{v} = \left(\frac{\partial v_z}{\partial y} - \frac{\partial v_y}{\partial z}\right)\hat{\mathbf{x}} + \left(\frac{\partial v_x}{\partial z} - \frac{\partial v_z}{\partial x}\right)\hat{\mathbf{y}} + \left(\frac{\partial v_y}{\partial x} - \frac{\partial v_x}{\partial y}\right)\hat{\mathbf{z}} . $$ {#eq:dvc-curl}
The pattern is that of the cross product in @eq:vec-cross-components, with $\nabla$ in the place of the first vector. The $x$ component of the curl, for example, uses only $v_y$ and $v_z$, and each is differentiated along the axis of the other. The curl of a vector field is a vector field.

To see what this vector means, hold a small loop at one point and tilt it until the circulation per unit area is largest. The axis of the loop is then the direction of the curl, and that largest circulation density is its size. Tilt the axis away by the angle $\theta$, and the circulation density falls to $|\nabla \times \mathbf{v}| \cos\theta$, the component of the curl along the new axis. The sign follows the rule of the right hand (@fig:dvc-right-hand): if the fingers curl with the flow round the loop, the thumb points along the curl. A flow that turns counterclockwise as seen from above has a curl that points up.

::: figure fig:dvc-right-hand {fig=f3-06-right-hand width=0.7}
The direction of the curl. The fingers of the right hand curl round a small loop in the direction of the flow; the thumb gives the direction of $\nabla \times \mathbf{v}$, which is along the axis of the loop.
:::

## The paddle wheel

You can test the curl with a small wheel with light vanes (@fig:dvc-paddle-wheel). Hold it at a point in the flow with its axis fixed, and let it turn freely. Suppose that it has two arms at right angles, each of the small length $2\ell$, one along $x$ and one along $y$. Each arm moves with the water at its ends.

::: figure fig:dvc-paddle-wheel {fig=f3-06-paddle-wheel width=1 interactive=paddle-wheel}
A small paddle wheel with two arms, at right angles, in a flow $v_x$ that grows with $y$. (a) The flow carries the top end of the vertical arm faster than its bottom end, and turns that arm clockwise. The horizontal arm sees the same flow at both ends and does not turn. (b) The wheel turns at the mean of the two, half the turning of the vertical arm.
:::

The arm along $x$ has its ends at $x \pm \ell$. The water carries the right end up at $v_y(x + \ell, y)$ and the left end at $v_y(x - \ell, y)$, so the arm turns counterclockwise at the rate
$$ \frac{v_y(x + \ell, y) - v_y(x - \ell, y)}{2\ell} \approx \frac{\partial v_y}{\partial x} . $$
The arm along $y$ has its ends at $y \pm \ell$. The water carries the top end to the right at $v_x(x, y + \ell)$ and the bottom end at $v_x(x, y - \ell)$, and the arm turns counterclockwise at $-\partial v_x/\partial y$. If the two rates differ, the rigid wheel cannot follow both. An arm at any other angle would turn at a rate that mixes the two, and the mean over all directions is the mean of the two rates. The water pushes on the vanes from all sides, and the wheel turns at that mean:
$$ \omega = \frac12\left(\frac{\partial v_y}{\partial x} - \frac{\partial v_x}{\partial y}\right) = \frac12\,(\nabla \times \mathbf{v})_z . $$ {#eq:dvc-paddle}
A small paddle wheel turns at half the curl. It turns fastest with its axis along the curl, at $\tfrac12|\nabla \times \mathbf{v}|$, and slower with its axis tilted away. A small parcel of the water itself turns at the same rate, $\tfrac12\nabla \times \mathbf{v}$, while it also stretches and shears. In 1858 Helmholtz used this half of the curl as the rate of turning of the parts of a fluid [@helmholtz1858].

If the wheel does not turn, the water may still move, and its lines may still be curved. The wheel tells you only that the turning of the two arms cancels: one arm would turn one way and the other back as fast, or neither would turn. @sec:dvc-examples gives flows of both kinds.

## The turning of a river

::: example ex:dvc-river (The turning of a river)
The river of @ex:grd-river has the width $W = \qty{20}{m}$, and its current is $\mathbf{v} = v_\text{max}(1 - 4y^2/W^2)\,\hat{\mathbf{x}}$ with $v_\text{max} = \qty{1.5}{m/s}$. Here $x$ points downstream, $y$ from the middle toward the left bank as you look downstream, and $z$ up. Find the curl of the current. A small paddle wheel has a vertical axis. Find its rate and its period of turning near the left bank and at $y = \qty{5.0}{m}$ (@fig:dvc-river).

*Estimate.* From the middle to the bank, the speed falls from \qty{1.5}{m/s} to zero over half the width, \qty{10}{m}, so the mean shear is $\qty{0.15}{s^{-1}}$. The profile is steepest at the bank, so the curl there should be larger, perhaps twice as large.

*Curl.* The only component is $v_x$, and it depends only on $y$. By @eq:dvc-curl the only term left is
$$ (\nabla \times \mathbf{v})_z = -\frac{\partial v_x}{\partial y} = \frac{8 v_\text{max}\,y}{W^2} . $$
At the left bank, $y = W/2 = \qty{10}{m}$, this is $4v_\text{max}/W = \qty{0.30}{s^{-1}}$, and at $y = \qty{5.0}{m}$ it is $\qty{0.15}{s^{-1}}$. It points up: seen from above, the water near the left bank turns counterclockwise.

*Wheel.* By @eq:dvc-paddle, a wheel near the left bank turns at $\omega = \qty{0.15}{rad/s}$, once in
$$ T = \frac{2\pi}{\omega} = \frac{2\pi}{\qty{0.15}{rad/s}} = \qty{41.9}{s} , $$
and at $y = \qty{5.0}{m}$ it turns at \qty{0.075}{rad/s}, once in \qty{83.8}{s}. In the middle, $y = 0$, it does not turn, and near the right bank, at negative $y$, it turns clockwise.

*Check.* Look down on the river with the stream running to the right and the left bank at the top. The water is faster toward the middle, so it carries the lower side of the wheel to the right faster than the upper side. The wheel turns counterclockwise, as the sign says. The units of $v_\text{max}\,y/W^2$ are $(\mathrm{m/s})\,\mathrm{m}/\mathrm{m^2} = \mathrm{s^{-1}}$.
:::

::: figure fig:dvc-river {fig=f3-06-river width=1}
(a) The current of a straight river of width $W$, fastest in the middle, with three paddle wheels: one in the middle and one halfway to each bank. (b) The curl of the current across the river, zero in the middle and largest at the banks, with opposite signs on the two sides.
:::

The lines of the flow in a straight river are straight, and still a paddle wheel turns on every one of them except the line in the middle. It turns because the speed changes across the flow. No bend in the lines is needed.

::: check chk:dvc-turning
1. Find the curl of $\mathbf{v} = 3y\,\hat{\mathbf{x}} + 5x\,\hat{\mathbf{y}}$. Which way does a small paddle wheel with a vertical axis turn, and at what rate?
2. Find the curl of $\mathbf{v} = yz\,\hat{\mathbf{x}} + zx\,\hat{\mathbf{y}} + xy\,\hat{\mathbf{z}}$.
3. A flow has the curl $\nabla \times \mathbf{v} = (\qty{0.40}{s^{-1}})\,\hat{\mathbf{z}}$ at a point. A small paddle wheel there has its axis along $\hat{\mathbf{x}}$. Does it turn?
4. The circulation round a small square of side \qty{2.0}{cm} in a flow is \qty{6.0e-5}{m^2/s}, traced counterclockwise. Estimate the component of the curl along the axis of the square.
:::
