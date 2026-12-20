---
title: Summary
---

- A vector quantity has a size and a direction, and it adds like a displacement: head to tail, or by the parallelogram rule. Forces, velocities and small turns are vector quantities. Large turns are not, because their order matters.
- Choose two or three axes at right angles, and a vector becomes its components. Vectors add component by component. The length is $\sqrt{a_x^2 + a_y^2 + a_z^2}$, and the angle in the plane comes from $\operatorname{atan2}(a_y, a_x)$, which picks the right quarter of the plane.
- A body is in equilibrium when the forces on it add to zero. With components this is one equation for each axis. Choose the axes to suit the problem, as along and across a slope.
- The dot product $\mathbf{a} \cdot \mathbf{b} = ab\cos\theta = a_x b_x + a_y b_y + a_z b_z$ is a number. It gives the work $\mathbf{F} \cdot \mathbf{d}$, the angle between two vectors and the component of a vector along a unit vector. Two vectors are at a right angle when their dot product is zero.
- The cross product $\mathbf{a} \times \mathbf{b}$ is a vector at a right angle to both, of length $ab\sin\theta$, the area of the parallelogram that they make. The right-hand rule fixes its direction, and $\mathbf{b} \times \mathbf{a} = -\mathbf{a} \times \mathbf{b}$. It gives the torque $\mathbf{r} \times \mathbf{F}$, the magnetic force $q\mathbf{v} \times \mathbf{B}$ and the velocity $\boldsymbol{\omega} \times \mathbf{r}$ of a point on a turning body.
- The triple product $\mathbf{c} \cdot (\mathbf{a} \times \mathbf{b})$ is the volume of the box with the three edges, with a sign. It is zero when the three vectors lie in one plane.
- For the Earth in its orbit, $\mathbf{h} = \mathbf{r} \times \mathbf{v}$ stays the same to 2 parts in $10^5$ through the year, in the data of JPL Horizons. Its constant length is Kepler's second law.
- A complex number $z = x + iy$, with $i^2 = -1$, is a point of the plane and an arrow from the origin. Complex numbers add as vectors. In the polar form $z = re^{i\varphi}$, with $e^{i\varphi} = \cos\varphi + i\sin\varphi$, the product multiplies the lengths and adds the angles. A product with $e^{i\varphi}$ turns an arrow by $\varphi$.
- The complex representation writes an oscillation $A\cos(\omega t - \varphi)$ as the real part of $\tilde{x}e^{i\omega t}$, with $\tilde{x} = Ae^{-i\varphi}$: an arrow that turns at $\omega$. Oscillations of one frequency add as their complex amplitudes add. A time derivative multiplies $\tilde{x}$ by $i\omega$. Take the real part at the end, and for products of two oscillations take the real parts first.
- The accelerometer of a phone at rest reads a vector of length $g$ in its own axes. In the lab the lengths of five readings agreed to about 1 percent, and the angles from the dot product agreed with a protractor to $0.5^\circ$. A scale and an offset for each axis, from readings with the phone up and down, remove most of the error.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbf{a}$, $\lvert \mathbf{a} \rvert$, $a$ | a vector, and its length | @sec:vec-adding |
| $\hat{\mathbf{x}}$, $\hat{\mathbf{y}}$, $\hat{\mathbf{z}}$ | the unit vectors along the axes | @sec:vec-adding |
| $a_x$, $a_y$, $a_z$ | the components of $\mathbf{a}$ | @sec:vec-adding |
| $\theta$ | the angle of a vector from the $+x$ axis, or between two vectors | @sec:vec-adding |
| $\mathbf{a} \cdot \mathbf{b}$ | the dot product | @sec:vec-dot-product |
| $\hat{\mathbf{u}}$ | a unit vector | @sec:vec-dot-product |
| $a_u$ | the component of $\mathbf{a}$ along $\hat{\mathbf{u}}$ | @sec:vec-dot-product |
| $\mathbf{a} \times \mathbf{b}$ | the cross product | @sec:vec-cross-product |
| $\boldsymbol{\tau}$ | the torque | @sec:vec-cross-product |
| $\cos\alpha$, $\cos\beta$, $\cos\gamma$ | the direction cosines | @sec:vec-three-dimensions |
| $\boldsymbol{\omega}$ | the angular velocity | @sec:vec-three-dimensions |
| $\lambda$ | the latitude | @sec:vec-three-dimensions |
| $\mathbf{h}$ | the angular momentum per unit mass, $\mathbf{r} \times \mathbf{v}$ | @sec:vec-three-dimensions |
| $i$ | the imaginary unit, $i^2 = -1$ | @sec:vec-complex |
| $z$, $\bar{z}$ | a complex number, and its conjugate | @sec:vec-complex |
| $r$, $\varphi$ | the modulus and the argument of $z$ | @sec:vec-complex |
| $\omega$ | the angular frequency | @sec:vec-oscillations |
| $A$ | the amplitude | @sec:vec-oscillations |
| $\tilde{x}$ | the complex amplitude | @sec:vec-oscillations |
