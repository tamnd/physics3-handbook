---
title: Answers to the test
---

## Are you ready?

These are the answers to @sec:m2-are-you-ready at the start of the book. After each answer, the brackets name the section of M1 Mechanics or the chapter of Math 3.0 that teaches the skill. If you missed a question, read that section or chapter, and then do the question again.

1. At rest the spring force balances the weight: $k\,\Delta x = mg$, so $\Delta x = mg/k = \qty{0.12}{m}$. (@sec:springs.)
2. $\ddot{x} = -\omega^2 A\cos(\omega t) = -\omega^2 x$, so the equation holds when $\omega^2 = k/m$. Then $\omega = \qty{20}{rad/s}$ and the period is $2\pi/\omega = \qty{0.31}{s}$. (@sec:springs, and math3:N1, Chapter 17.)
3. For a small angle, $T = 2\pi\sqrt{L/g} = \qty{1.79}{s}$. The period does not depend on the mass. (@sec:energy-diagrams.)
4. The energy of the spring, $\tfrac12 k x^2 = \qty{1.0}{J}$, becomes kinetic energy: $v = \sqrt{k x^2/m} = \qty{6.3}{m/s}$. (@sec:conservation-of-energy.)
5. $U'(x) = (U_0/a)\sin(x/a)$ is zero at $x = 0$, so $x = 0$ is an equilibrium. $U''(0) = U_0/a^2 = \qty{8.0}{N/m}$, which is positive, so the equilibrium is stable and acts as a spring with this spring constant. Then $\omega = \sqrt{U''(0)/m} = \qty{8.9}{rad/s}$ and the period is $2\pi/\omega = \qty{0.70}{s}$. (@sec:energy-diagrams.)
6. $v(t) = v_0 e^{-t/\tau}$. The speed is $v_0/2$ when $e^{-t/\tau} = 1/2$, that is at $t = \tau \ln 2$, a little more than two thirds of $\tau$. (@sec:drag, and math3:N1, Chapter 17.)
7. The general solution is $x = C\cos 3t + D\sin 3t$. Then $x(0) = C = 2$ and $\dot{x}(0) = 3D = -6$, so $x = 2\cos 3t - 2\sin 3t$. Since $A\cos(3t - \varphi) = A\cos\varphi\cos 3t + A\sin\varphi\sin 3t$, we need $A\cos\varphi = 2$ and $A\sin\varphi = -2$. So $A = 2\sqrt{2} = 2.83$ and $\varphi = -\pi/4$. (math3:N1, Chapter 17.)
8. $s = -1 \pm 2i$. The solutions $e^{st}$ are complex; their real and imaginary parts, $e^{-t}\cos 2t$ and $e^{-t}\sin 2t$, are two real solutions. Each is an oscillation with an amplitude that decays. (math3:N1, Chapter 17.)
9. $r = \lvert z \rvert = 2$ and $\theta = \pi/3$, so $z = 2e^{i\pi/3}$. Then $z^2 = 4e^{2i\pi/3} = 4\left(-\tfrac12 + i\tfrac{\sqrt{3}}{2}\right) = -2 + 2\sqrt{3}\,i$. Directly, $(1 + i\sqrt{3})^2 = 1 + 2i\sqrt{3} - 3 = -2 + 2\sqrt{3}\,i$, the same number. (math3:N1.)
10. $\cos a + \cos b = 2\cos\frac{a - b}{2}\cos\frac{a + b}{2}$ gives $2\cos(0.1\,t)\cos(3.1\,t)$. The factor $\cos(0.1\,t)$ changes slowly. It acts as an amplitude that rises and falls: these are beats, which Chapter 4 treats, @fig:m2-back-beats. (math3:N1.)
11. The eigenvalue $1$ has the eigenvector $(1, 1)$, and the eigenvalue $3$ has the eigenvector $(1, -1)$. The two eigenvectors are perpendicular, as for every symmetric matrix. (math3:A1.)
12. The eigenvalues are $2 - \sqrt{2}$, $2$ and $2 + \sqrt{2}$, with the eigenvectors $(1, \sqrt{2}, 1)$, $(1, 0, -1)$ and $(1, -\sqrt{2}, 1)$. Chapter 5 shows that the parts of these eigenvectors are sines, @fig:m2-back-chain-modes. (math3:A1.)
13. $\partial^2 f/\partial t^2 = -9\sin(x - 3t)$ and $\partial^2 f/\partial x^2 = -\sin(x - 3t)$, so $c = 3$. The function is a wave that moves towards $+x$ at the speed 3. (math3:N2.)
14. With $\sin u \sin v = \tfrac12\left(\cos(u - v) - \cos(u + v)\right)$, the integral is $0$ for $n \ne m$ and $L/2$ for $n = m$. (math3:N1.)
15. $\sin 0.30 = 0.2955$, so the relative error is $(0.30 - 0.2955)/0.2955 = 1.5\,\%$. The Taylor series $\sin\theta = \theta - \theta^3/6 + \dots$ gives the relative error $\theta^2/6 = 1.5\,\%$, the same to two figures. (math3:N1.)

::: figure fig:m2-back-beats {fig=m2-back-beats width=1 alt="A graph against t from 0 to 63 of a fast oscillation whose size swells and shrinks. Two dashed curves, plus and minus 2 cos of 0.1 t, enclose it. The size is 2 at t equals 0, falls to zero near 15.7, is 2 again near 31.4, and falls to zero near 47.1."}
The sum $\cos(3.0\,t) + \cos(3.2\,t)$ of Question 10 (red) inside the slow factor $\pm 2\cos(0.1\,t)$ (dashed). The sum is zero where the slow factor is zero (open circles), so its size rises and falls every $\pi/0.1 = 31.4$.
:::

::: figure fig:m2-back-chain-modes {fig=m2-back-chain-modes width=1 alt="Three drawings of a string fixed at both ends with three beads. In the first, all three beads are pushed up, the middle one most, on one arch of a dashed sine curve. In the second, the first bead is up, the middle one is on the axis and the third is down, on a full wave. In the third, the outer beads are up and the middle one is down, on one and a half waves."}
The three eigenvectors of Question 12, drawn as the sideways displacements of three beads on a string with fixed ends. Each eigenvector lies on a sine curve (dashed) with one, two or three half waves. Under each drawing is its eigenvalue $\lambda$.
:::
