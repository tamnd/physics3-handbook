---
title: Summary
---

- A drum head is a membrane with the tension $S$ per length and the mass $\sigma$ per area. Its waves obey $u_{tt} = c^2\nabla^2u$ with $c = \sqrt{S/\sigma}$.
- A head pressed at its centre dips as a logarithm, $u = (F/2\pi S)\ln(r/a)$. A press of \qty{10}{N} that dips a head of radius \qty{15}{cm} by \qty{2.3}{mm} at \qty{8}{mm} gives $S = \qty{2.0e3}{N/m}$ and, with \qty{0.26}{kg/m^2}, $c = \qty{88}{m/s}$.
- In polar coordinates the Helmholtz equation separates. The angle part is $\cos n\varphi$ or $\sin n\varphi$ with $n$ whole, since the head closes on itself. The radial part solves Bessel's equation, $x^2y'' + xy' + (x^2 - n^2)y = 0$, a Sturm-Liouville problem with the weight $r$.
- The solution that is finite at the centre is $J_n(x) = \sum(-1)^j(x/2)^{2j+n}/\bigl(j!\,(j + n)!\bigr)$. With the gamma function in place of the factorial it holds for any order. $J_0(1) = 0.765198$ from five terms.
- The hanging chain of Chapter 8 is $J_0$: its series $S(z)$ is $J_0(2\sqrt{z})$.
- The second solution $Y_n$ is infinite at the centre. A head with no hole uses only $J_n$; a ring needs both.
- Far from the centre $J_n(x) \approx \sqrt{2/(\pi x)}\cos(x - n\pi/2 - \pi/4)$. The height falls as $1/\sqrt{x}$, as a ripple spreads its energy round a growing ring. The form is within \qty{2}{\%} at $x = 1$ for $J_0$.
- The zeros $j_{n,k}$ grow apart toward a gap of $\pi$; far out they sit near $(k + n/2 - 1/4)\pi$. The first zeros of $J_0$ are $2.4048$, $5.5201$ and $8.6537$.
- The modes of a head of radius $a$ are $J_n(j_{n,k}r/a)\cos n\varphi$, with $f_{n,k} = j_{n,k}c/(2\pi a)$. Their ratios $1$, $1.593$, $2.136$, $2.295$ are not whole numbers, so an ideal head has no clear pitch.
- Mode $(n, k)$ has $n$ nodal diameters and $k - 1$ nodal circles. Mode $(0, 2)$ is still on the circle at $0.436\,a$.
- A sharp strike at $\mathbf{r}_0$ gives each mode an energy $\psi(\mathbf{r}_0)^2/\int\psi^2\,\mathrm{d}A$. A strike at the centre feeds only $n = 0$; a strike on a nodal line leaves that mode silent.
- In timpani the air moves with the head and lowers the low modes most, which brings $(1, 1)$, $(2, 1)$ and $(3, 1)$ close to $2 : 3 : 4$.
- A long cylinder that starts at one temperature and has its surface held fixed relaxes as $\sum 2J_0(j_{0,k}r/a)e^{-Dj_{0,k}^2t/a^2}/\bigl(j_{0,k}J_1(j_{0,k})\bigr)$. A can \qty{7.4}{cm} across, filled at \qty{70}{°C} and held at \qty{121}{°C}, has its centre at \qty{115}{°C} after \qty{69}{min}; its ends cut this to \qty{63}{min}.
