---
title: Summary
---

- A complex function $w = f(z)$ is a pair of real functions $u(x, y)$ and $v(x, y)$, drawn as a map of a grid. Under $z^2$ the lines $x = c$ go to parabolas $u = c^2 - v^2/4c^2$, and the line $x = 1$ crosses the imaginary axis at $\pm 2i$. Under $1/z$ lines go to circles through $0$. Under $e^z$ vertical lines go to circles and horizontal lines to rays, and the strip $-\pi < y \le \pi$ covers the plane but $0$ once.
- The logarithm $\ln z = \ln|z| + i(\theta + 2\pi k)$ has many values. Its principal value takes $-\pi < \theta \le \pi$ and jumps by $2\pi$ across the cut along the negative real axis: $\ln(-1 \pm 0.01i)$ has the imaginary parts $\pm 3.131593$. The square root has two branches, and one walk round the branch point $0$ trades them.
- The complex derivative is the limit of the difference quotient for $h \to 0$ from every direction. For $z^2$ the quotient is $2z_0 + h$; for $\bar{z}$ it is $e^{-2i\alpha}$, which depends on the direction, so $\bar{z}$ has no derivative.
- A derivative requires the Cauchy-Riemann equations $u_x = v_y$, $v_x = -u_y$. With continuous partial derivatives in a region they are also enough, and $f' = u_x + iv_x$. A function with a derivative throughout an open region is analytic there. The function $|z|^2$ has a derivative at $0$ only, and is analytic nowhere.
- Near a point where $f' \ne 0$, $f(z_0 + h) \approx f(z_0) + f'(z_0)h$: an analytic map turns each small square by $\arg f'$ and stretches it by $|f'|$, so it keeps angles. For $z^2$ at $1 + 0.5i$ the stretch is $2.236$ and the turn $26.57^\circ$; for $e^z$ at $1 + i$ they are $e$ and \qty{1}{rad}. The conjugate mirrors the square.
- The real and the imaginary parts of an analytic function are harmonic, and their gradients are at right angles with the same length $|f'|$, so their level curves cross at right angles. The partner of $x^3 - 3xy^2$ is $3x^2y - y^3$.
- The complex potential $\Phi = \phi + i\psi$ of a field in the plane has the potential as its real part and the field lines as the level curves of its imaginary part. The field is $E_x + iE_y = -\overline{\Phi'}$, of size $|\Phi'|$, and the flux across a curve from $A$ to $B$ is $\psi(A) - \psi(B)$.
- A line charge has $\Phi = -(\lambda/2\pi\varepsilon_0)\ln z$. The jump $\lambda/\varepsilon_0$ of $\psi$ across the cut is Gauss's law. A pair $\pm\lambda$ at $\mp a$ has $\Phi = (\lambda/2\pi\varepsilon_0)\ln\bigl((z - a)/(z + a)\bigr)$, with circles of Apollonius as equipotentials and arcs through both charges as field lines. For \qty{2.0}{nC/m} and $a = \qty{5.0}{cm}$, at $(3, 4)\,\unit{cm}$ the potential is \qty{-24.9188}{V} and the field is $(719.004, -539.253)\,\unit{V/m}$, \qty{898.755}{V/m}.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $z$ | a point of the plane of the variable, $z = x + iy$ | @sec:anf-maps |
| $w$ | a point of the plane of the values, $w = u + iv$ | @sec:anf-maps |
| $u$ | the real part of a function | @sec:anf-maps |
| $v$ | the imaginary part of a function | @sec:anf-maps |
| $\ln z$ | the principal value of the logarithm | @sec:anf-maps |
| $f'(z)$ | the complex derivative | @sec:anf-derivative |
| $h$ | a complex step | @sec:anf-derivative |
| $\Phi$ | the complex potential | @sec:anf-potentials |
| $\phi$ | the potential, the real part of $\Phi$ | @sec:anf-potentials |
| $\psi$ | the imaginary part of $\Phi$, constant on a field line | @sec:anf-potentials |
| $\lambda$ | the linear charge density | @sec:anf-potentials |
