---
title: Summary
---

- A string of two densities, a hanging chain and a rod of varying section all separate into one form. It is $(pX')' - qX + \lambda wX = 0$, with one condition at each end. The weight $w$ holds the inertia, such as the mass per length.
- On a string of two densities the mode is a sine on each cord. The two sines join at the knot with the same value and the same slope. A string \qty{1.0}{m} long at \qty{4.0}{N}, with halves of \qty{1.0}{g/m} and \qty{4.0}{g/m}, rings at \qty{19.232}{Hz}, \qty{44.013}{Hz} and \qty{63.246}{Hz}, in the ratios $1 : 2.289 : 3.289$.
- A hanging chain has the tension $\mu g x$, which grows from zero at the lower end. Its modes are $S(\lambda x)$ with $S(z) = \sum(-z)^k/(k!)^2$, and the hook asks $S(\lambda L) = 0$, at $\lambda L = 1.4458$, $7.6178$ and $18.7218$.
- A chain \qty{80}{cm} long swings at \qty{0.6701}{Hz}, \qty{1.5382}{Hz} and \qty{2.4115}{Hz}, whatever its mass. The still point of mode 2 is \qty{15.18}{cm} above the lower end.
- The operator $-(pX')' + qX$ is symmetric: with the end conditions, $\int v\,\mathcal{L}u\,\mathrm{d}x = \int u\,\mathcal{L}v\,\mathrm{d}x$. As for a symmetric matrix, its eigenvalues are real.
- Two modes with different eigenvalues are orthogonal with the weight, $\int w X_m X_n\,\mathrm{d}x = 0$. On the string of two densities the two halves give \qty{0.19148}{g} and \qty{-0.19148}{g} for modes 1 and 2. The overlap without the weight is \qty{0.14361}{m}.
- The energies of the modes add, because the cross terms of the kinetic energy are weighted overlaps.
- The mode with the $n$th eigenvalue has $n - 1$ zeros inside. On the chain they crowd toward the lower end, where the waves are slow.
- Any shape is a sum of modes, with $c_n = \int w f X_n\,\mathrm{d}x/N_n$ and the norm $N_n = \int w X_n^2\,\mathrm{d}x$. These coefficients give the least mean-square error for each number of modes.
- A chain let go from a straight tilt holds \qty{95.68}{\%} of its energy in mode 1. One mode leaves \qty{0.73}{\%} of the mean square, but the energy counts the high modes more.
- The modes are complete: the mean-square error of the partial sums goes to zero for every shape with a finite $\int w f^2\,\mathrm{d}x$.
- The Rayleigh quotient $R[Y] = \int(pY'^2 + qY^2)\,\mathrm{d}x/\int wY^2\,\mathrm{d}x$ of any trial that vanishes at the held ends is at least $\lambda_1$. Its error is of the second order in the error of the shape.
- The straight trial for the chain gives $\lambda_1 L \le 1.5$, the stiff rod, and \qty{0.6826}{Hz} against \qty{0.6701}{Hz}. The trial $(1 - u)(1 - 0.39u)$ gives $1.44603$, only \qty{0.016}{\%} high.
- The Legendre, Hermite and Laguerre polynomials are the modes of Sturm-Liouville problems with $p = 1 - x^2$, $p = w = e^{-x^2}$ and $p = x\,e^{-x}$, $w = e^{-x}$. Their eigenvalues are $n(n + 1)$, $2n$ and $n$, and each family is orthogonal with its own weight.
- An operator that keeps the degree of a polynomial has polynomial modes. Making $1$, $x$, $x^2$, $\dots$ orthogonal with the weight builds the same family, so the weight fixes it.
- Shooting finds the modes of any chain: step $X' = Z/p$, $Z' = (q - \lambda w)X$ from one end with Runge-Kutta, and change $\lambda$ until the far condition holds. Bisection on the miss gives $\lambda_1 L = 1.4458$ for the plain chain and $1.1160$ with a bead of the mass of the chain.
- The count of zeros of a shot tells which mode a bracket holds. Runge-Kutta of order four with $20$ steps is good to $4 \times 10^{-6}$, and Euler with $160$ steps is still off by $0.012$.
- The lab films a ball chain at five lengths. The period follows $T = \qty{1.6684}{s/m^{1/2}} \times \sqrt{L}$, which gives $g$ to about \qty{0.05}{\%}, and the node of mode 2 sits at $\lambda_1/\lambda_2 = 0.1898$ of the length.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mu$ | the mass per length of a string or chain | @sec:stl-form |
| $u$ | the sideways swing of a string, later the height $x/L$ | @sec:stl-form |
| $F_\mathrm{T}$ | the tension of a string or chain | @sec:stl-form |
| $X(x)$ | the shape of a mode, an eigenfunction | @sec:stl-form |
| $\omega$ | the angular frequency of a mode | @sec:stl-form |
| $k$ | the wave number $\omega\sqrt{\mu/F_\mathrm{T}}$ of a string | @sec:stl-form |
| $L$ | the length of the string or chain | @sec:stl-form |
| $\lambda$ | the eigenvalue, $\omega^2/g$ for the chain | @sec:stl-form |
| $S(z)$ | the power series that gives the modes of the chain | @sec:stl-form |
| $z_n$ | the $n$th zero of $S$ | @sec:stl-form |
| $A$ | the area of the section of a rod | @sec:stl-form |
| $p(x)$ | the tension or conductance function of the Sturm-Liouville form | @sec:stl-form |
| $q(x)$ | the spring term of the Sturm-Liouville form | @sec:stl-form |
| $w(x)$ | the weight function, which holds the inertia | @sec:stl-form |
| $s$ | the stiffness per length of a bed of springs | @sec:stl-form |
| $\mathcal{L}$ | the Sturm-Liouville operator $-(pX')' + qX$ | @sec:stl-eigen |
| $f(x)$ | the shape expanded in modes | @sec:stl-expansion |
| $c_n$ | the coefficient of mode $n$ in an expansion | @sec:stl-expansion |
| $N_n$ | the norm of mode $n$ | @sec:stl-expansion |
| $E_N$ | the mean-square error after $N$ modes | @sec:stl-expansion |
| $R[Y]$ | the Rayleigh quotient of a trial shape $Y$ | @sec:stl-rayleigh |
| $P_n$ | the Legendre polynomial of degree $n$ | @sec:stl-polynomials |
| $H_n$ | the Hermite polynomial of degree $n$ | @sec:stl-polynomials |
| $L_n$ | the Laguerre polynomial of degree $n$ | @sec:stl-polynomials |
| $Z$ | the product $pX'$, a sideways pull divided by $\mu g$ | @sec:stl-shooting |
| $\Lambda$ | the eigenvalue of the chain times its length, $\lambda L$ | @sec:stl-shooting |
| $T_1$ | the period of the first mode of the chain | @sec:stl-chain-lab |
| $C$ | the factor $2\pi/\sqrt{g\lambda_1 L}$ in $T_1 = C\sqrt{L}$ | @sec:stl-chain-lab |
