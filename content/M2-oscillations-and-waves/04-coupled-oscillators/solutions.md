---
title: Solutions
---

## Check yourself

::: answer chk:cpl-ready
1. $\omega = \sqrt{k/m} = \sqrt{(\qty{20}{N/m})/(\qty{0.20}{kg})} = \qty{10}{rad/s}$, and $T = 2\pi/\omega = \qty{0.63}{s}$.
2. For small angles the pendulum has $\omega = \sqrt{g/L} = \sqrt{\const{g}/\qty{0.50}{m}} = \qty{4.4}{rad/s}$.
3. $\det\begin{pmatrix} 3 - \lambda & 1 \\ 1 & 3 - \lambda \end{pmatrix} = (3 - \lambda)^2 - 1 = 0$, so $\lambda = 2$ and $\lambda = 4$. The eigenvectors are $(1, -1)$ for 2 and $(1, 1)$ for 4.
4. $\cos\alpha + \cos\beta = 2\cos\frac{\alpha + \beta}{2}\cos\frac{\alpha - \beta}{2}$.
:::

::: answer chk:cpl-forces
(a) The outer spring of block 2 is at its relaxed length. The middle spring has $x_2 - x_1 = \qty{-2.0}{cm}$: block 1 has moved toward block 2, so the spring is compressed. @eq:cpl-equations gives the force $-k_\mathrm{c}(x_2 - x_1) = \qty{5.0}{N/m} \times \qty{0.020}{m} = \qty{0.10}{N}$ on block 2, to the right: the compressed spring pushes block 2 away from block 1. (b) Zero. The middle spring keeps its length, so it pulls on neither block.
:::

::: answer chk:cpl-pendulum-k
$mg/L = \qty{0.30}{kg} \times \const{g}/\qty{0.80}{m} = \qty{3.7}{N/m}$, and $\omega = \sqrt{g/L} = \qty{3.5}{rad/s}$. The mass does not enter $\omega$.
:::

::: answer chk:cpl-mode-ratio
$\omega_2 = 2\omega_1$ needs $k + 2k_\mathrm{c} = 4k$, so $k_\mathrm{c} = 1.5k = \qty{75}{N/m}$, stiffer than the outer springs.
:::

::: answer chk:cpl-pure-start
(a) Mode 1 only, with $q_1(0) = \qty{2}{cm}$ and $q_2(0) = 0$. (b) Mode 2 only, with $q_1(0) = 0$ and $q_2(0) = \qty{2}{cm}$. (c) Not a pure mode: $q_1(0) = \qty{1.5}{cm}$ and $q_2(0) = \qty{0.5}{cm}$, so mode 1 has three times the amplitude of mode 2.
:::

::: answer chk:cpl-matrix
$\mathsf{K} = \begin{pmatrix} 15 & -5 \\ -5 & 25 \end{pmatrix}\,\mathrm{N/m}$ and $\mathsf{M} = \begin{pmatrix} 0.20 & 0 \\ 0 & 0.30 \end{pmatrix}\,\mathrm{kg}$.
:::

::: answer chk:cpl-coefficients
With $\mathbf{a} = (1, 1.366)$ and $\mathbf{b} = (1, -0.366)$: $\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{a} = 1 + 2(1.366)^2 = 4.732$ and $\mathbf{a}^\mathsf{T}\mathsf{M}\,\mathbf{x}(0) = 2 \times 1.366 \times \qty{1.0}{cm}$, so $c_1 = \qty{0.577}{cm}$. In the same way $\mathbf{b}^\mathsf{T}\mathsf{M}\mathbf{b} = 1.268$ and $c_2 = \qty{-0.577}{cm}$. Check: $c_1 + c_2 = 0 = x_1(0)$, and $(0.577)(1.366) + (-0.577)(-0.366) = 1.000$, so $x_2(0) = \qty{1.0}{cm}$. The exact values are $c_{1,2} = \pm(\qty{1}{cm})/\sqrt3$.
:::

::: answer chk:cpl-coupling-from-beats
By @eq:cpl-weak, $\varepsilon \approx T_0/T_\mathrm{b} = \qty{1.5}{s}/\qty{60}{s} = 0.025$.
:::

::: answer chk:cpl-sound-beats
$f_\mathrm{b} = \qty{3}{Hz}$, so $T_\mathrm{b} = \qty{0.33}{s}$. You hear one tone at the mean frequency, \qty{257.5}{Hz}, whose loudness rises and falls three times a second.
:::

::: answer chk:cpl-double-pendulum
One pendulum of \qty{0.50}{m} has $\omega_0 = \qty{4.43}{rad/s}$ and $T_0 = \qty{1.42}{s}$. By @eq:cpl-double-pendulum, $T_1 = T_0/0.765 = \qty{1.85}{s}$ and $T_2 = T_0/1.848 = \qty{0.768}{s}$. The slow mode is slower than one pendulum, and the fast mode faster.
:::

## Problems

::: answer exr:cpl-modes-small
$f_1 = \qty{2.01}{Hz}$, $f_2 = \qty{2.38}{Hz}$, and $T_\mathrm{b} = \qty{2.7}{s}$.
:::

::: solution exr:cpl-modes-small
$\omega_1 = \sqrt{k/m} = \sqrt{(\qty{40}{N/m})/(\qty{0.25}{kg})} = \qty{12.6}{rad/s}$, so $f_1 = \omega_1/(2\pi) = \qty{2.01}{Hz}$. $\omega_2 = \sqrt{(k + 2k_\mathrm{c})/m} = \sqrt{(\qty{56}{N/m})/(\qty{0.25}{kg})} = \qty{15.0}{rad/s}$, so $f_2 = \qty{2.38}{Hz}$. By @eq:cpl-beat-period, $T_\mathrm{b} = 1/(f_2 - f_1) = 1/(\qty{0.369}{Hz}) = \qty{2.7}{s}$.
:::

::: answer exr:cpl-start-31
(a) $q_1(0) = \qty{4.0}{cm}$, $q_2(0) = \qty{2.0}{cm}$; $x_1 = (\qty{2.0}{cm})\cos\omega_1 t + (\qty{1.0}{cm})\cos\omega_2 t$ and $x_2 = (\qty{2.0}{cm})\cos\omega_1 t - (\qty{1.0}{cm})\cos\omega_2 t$. (b) Close to \qty{3.0}{cm}. (c) No.
:::

::: solution exr:cpl-start-31
(a) $q_1(0) = x_1(0) + x_2(0) = \qty{4.0}{cm}$ and $q_2(0) = x_1(0) - x_2(0) = \qty{2.0}{cm}$. The blocks start at rest, so both phase constants are zero, and @eq:cpl-general gives the two sums of the answer.

(b) $x_2$ is largest when $\cos\omega_1 t$ and $\cos\omega_2 t$ have opposite signs and are both close to $\pm1$. The two modes come into opposite phase once in each beat period, so block 2 comes close to $\qty{2.0}{cm} + \qty{1.0}{cm} = \qty{3.0}{cm}$. It reaches the full \qty{3.0}{cm} only if the two cosines reach $\pm1$ at one instant, which needs a ratio $\omega_2/\omega_1$ of whole numbers.

(c) The swing of block 1 has an envelope that goes between $\qty{2.0}{cm} - \qty{1.0}{cm} = \qty{1.0}{cm}$ and \qty{3.0}{cm}. It never goes to zero, because the two modes have different amplitudes and cannot cancel. Only a start with equal amplitudes in the two modes, as in @sec:cpl-beats, brings a block to rest.
:::

::: answer exr:cpl-trace
(a) About \qty{1.57}{s} and \qty{41}{s}. (b) $\bar\omega = \qty{4.00}{rad/s}$, $\omega_2 - \omega_1 = \qty{0.154}{rad/s}$, $\omega_1 = \qty{3.93}{rad/s}$, $\omega_2 = \qty{4.08}{rad/s}$. (c) $\varepsilon = 0.04$ and $L = \qty{0.64}{m}$.
:::

::: solution exr:cpl-trace
(a) Count the swings between two zeros of the envelope: about 26 swings in \qty{40.8}{s}, so a swing takes \qty{1.57}{s}. The envelope has its zeros at about \qty{20}{s}, \qty{61}{s} and so on, so $T_\mathrm{b} \approx \qty{41}{s}$.

(b) $\bar\omega = 2\pi/\qty{1.57}{s} = \qty{4.00}{rad/s}$, and by @eq:cpl-beat-period $\omega_2 - \omega_1 = 2\pi/T_\mathrm{b} = \qty{0.154}{rad/s}$. So $\omega_1 = \bar\omega - \qty{0.077}{rad/s} = \qty{3.93}{rad/s}$ and $\omega_2 = \qty{4.08}{rad/s}$.

(c) $\omega_2^2/\omega_1^2 = 1 + 2\varepsilon$ gives $\varepsilon = 0.039$, or 0.04 to the precision of the readings. @eq:cpl-weak gives the same: $\varepsilon \approx (\omega_2 - \omega_1)/\omega_1 = 0.039$. Mode 1 is the swing of one pendulum, so $L = g/\omega_1^2 = \qty{0.64}{m}$.
:::

::: answer exr:cpl-hanging
(b) $\mathsf{K} = k\begin{pmatrix} 2 & -1 \\ -1 & 1 \end{pmatrix}$; $\omega = 0.618\sqrt{k/m}$ and $1.618\sqrt{k/m}$. (c) $x_2/x_1 = 1.618$ in the slow mode, and $-0.618$ in the fast mode.
:::

::: solution exr:cpl-hanging
(a) At equilibrium each spring is stretched so that its force holds the weight below it. Measure $x_1$ and $x_2$ downward from these positions. The extra force of each spring is then $k$ times its extra stretch, and the weights cancel against the stretches at equilibrium, as for one block on a hanging spring. So gravity drops out of the equations of the motion.

(b) The upper spring is stretched by $x_1$, and the lower spring by $x_2 - x_1$. So $m\ddot x_1 = -kx_1 + k(x_2 - x_1)$ and $m\ddot x_2 = -k(x_2 - x_1)$, which give the matrix of the answer. With $\lambda = m\omega^2/k$, $(2 - \lambda)(1 - \lambda) - 1 = \lambda^2 - 3\lambda + 1 = 0$, so $\lambda = (3 \mp \sqrt5)/2 = 0.382$ and $2.618$, and $\omega = 0.618\sqrt{k/m}$ and $1.618\sqrt{k/m}$.

(c) The second row gives $-a_1 + (1 - \lambda)a_2 = 0$, so $a_2/a_1 = 1/(1 - \lambda)$. This is $1.618$ for the slow mode, where both blocks move the same way and the lower block more. It is $-0.618$ for the fast mode, where they move in opposite directions. The numbers are the golden ratio and its inverse.
:::

::: answer exr:cpl-spring-pendulums
$\varepsilon = 0.016$, $\omega_1 = \qty{4.95}{rad/s}$, $\omega_2 = \qty{5.03}{rad/s}$, $T_\mathrm{b} = \qty{78}{s}$, about 62 swings.
:::

::: solution exr:cpl-spring-pendulums
Each pendulum acts as a spring with $k = mg/L = (\qty{0.25}{kg})(\const{g})/(\qty{0.40}{m}) = \qty{6.13}{N/m}$, so $\varepsilon = k_\mathrm{c}/k = 0.016$. Mode 1 is the swing of one pendulum, $\omega_1 = \sqrt{g/L} = \qty{4.95}{rad/s}$, and $\omega_2 = \omega_1\sqrt{1 + 2\varepsilon} = \qty{5.03}{rad/s}$. @eq:cpl-beat-period gives $T_\mathrm{b} = 2\pi/(\omega_2 - \omega_1) = \qty{78}{s}$. One swing takes $T_0 = 2\pi/\omega_1 = \qty{1.27}{s}$, so a pendulum makes about $T_\mathrm{b}/T_0 = 62$ swings in one beat period. @eq:cpl-weak gives the same to 1 percent.
:::

::: answer exr:cpl-config-read
(a) Path (a): mode 1 only. Path (b): mode 2 only. Path (c): both modes. (b) \qty{3.0}{cm} and \qty{1.0}{cm}. (c) 0.13.
:::

::: solution exr:cpl-config-read
(a) Path (a) lies on the diagonal $x_2 = x_1$, so $q_2 = 0$ at all times: only mode 1. Path (b) lies on $x_2 = -x_1$, so $q_1 = 0$: only mode 2. Path (c) fills a region, so both modes are present.

(b) Path (c) fills a rectangle whose sides are parallel to the diagonals. Its sides lie on $x_1 + x_2 = \pm\qty{3.0}{cm}$ and $x_1 - x_2 = \pm\qty{1.0}{cm}$. So $q_1$ goes between $\pm\qty{3.0}{cm}$ and $q_2$ between $\pm\qty{1.0}{cm}$.

(c) At a turning point of each mode, @eq:cpl-mode-energy gives $E_{q_1} = \tfrac14 kq_1^2$ and $E_{q_2} = \tfrac14(k + 2k_\mathrm{c})q_2^2 = \tfrac14 k(1 + 2\varepsilon)q_2^2$. The fraction in mode 2 is $1.4 \times 1.0^2/(3.0^2 + 1.4 \times 1.0^2) = 1.4/10.4 = 0.13$.
:::

::: answer exr:cpl-unequal-springs
(b) $\omega^2 = k/m$ and $(k + 2k_\mathrm{c})/m$. (c) $\omega^2 = k_1/m$ and $k_2/m$, each block by itself.
:::

::: solution exr:cpl-unequal-springs
(a) With $\lambda = m\omega^2$, $\det(\mathsf{K} - \lambda\mathsf{I}) = (k_1 + k_\mathrm{c} - \lambda)(k_2 + k_\mathrm{c} - \lambda) - k_\mathrm{c}^2 = 0$. This is $\lambda^2 - (k_1 + k_2 + 2k_\mathrm{c})\lambda + (k_1 + k_\mathrm{c})(k_2 + k_\mathrm{c}) - k_\mathrm{c}^2 = 0$. Its discriminant is
$$ (k_1 + k_2 + 2k_\mathrm{c})^2 - 4(k_1 + k_\mathrm{c})(k_2 + k_\mathrm{c}) + 4k_\mathrm{c}^2 = (k_1 - k_2)^2 + 4k_\mathrm{c}^2 , $$
because $(u + v)^2 - 4uv = (u - v)^2$ with $u = k_1 + k_\mathrm{c}$ and $v = k_2 + k_\mathrm{c}$. The formula for the roots of a quadratic gives the result.

(b) With $k_1 = k_2 = k$, the square root is $2k_\mathrm{c}$, and $m\omega^2 = (2k + 2k_\mathrm{c} \pm 2k_\mathrm{c})/2 = k + 2k_\mathrm{c}$ or $k$.

(c) With $k_\mathrm{c} = 0$, the square root is $|k_1 - k_2|$, and $m\omega^2 = k_1$ or $k_2$. Each block oscillates on its own spring, and the two motions do not affect each other.
:::

::: answer exr:cpl-decompose
(a) $c_1 = \qty{0.211}{cm}$ and $c_2 = \qty{0.789}{cm}$. (b) $x_2 = (\qty{0.289}{cm})(\cos\omega_1 t - \cos\omega_2 t)$, which comes close to \qty{0.58}{cm}.
:::

::: solution exr:cpl-decompose
(a) With $\mathbf{a} = (1, 1.366)$, $\mathbf{b} = (1, -0.366)$ and $\mathbf{x}(0) = (\qty{1.0}{cm}, 0)$: $\mathbf{a}^\mathsf{T}\mathsf{M}\,\mathbf{x}(0) = \qty{1.0}{cm}$ and $\mathbf{a}^\mathsf{T}\mathsf{M}\mathbf{a} = 4.732$, so $c_1 = \qty{0.211}{cm}$. Also $\mathbf{b}^\mathsf{T}\mathsf{M}\,\mathbf{x}(0) = \qty{1.0}{cm}$ and $\mathbf{b}^\mathsf{T}\mathsf{M}\mathbf{b} = 1.268$, so $c_2 = \qty{0.789}{cm}$. Check: $c_1 + c_2 = \qty{1.000}{cm}$.

(b) $x_2 = c_1(1.366)\cos\omega_1 t + c_2(-0.366)\cos\omega_2 t$. Both products are \qty{0.289}{cm}, so $x_2 = (\qty{0.289}{cm})(\cos\omega_1 t - \cos\omega_2 t)$. When the two cosines have opposite signs near $\pm1$, $x_2$ comes close to \qty{0.58}{cm}. The heavy block never takes all the motion: its largest swing is \qty{0.58}{cm}, and the light block keeps a swing of at least $c_2 - c_1 = \qty{0.58}{cm}$.
:::

::: answer exr:cpl-double-unequal
(a) $3mg$ in the upper thread and $mg$ in the lower one. (b) $\mathsf{K} = \frac{mg}{L}\begin{pmatrix} 4 & -1 \\ -1 & 1 \end{pmatrix}$, $\mathsf{M} = m\begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$. (c) $\omega = 0.796\,\omega_0$ with $x_2/x_1 = 2.73$, and $\omega = 1.538\,\omega_0$ with $x_2/x_1 = -0.73$.
:::

::: solution exr:cpl-double-unequal
(a) The upper thread holds both bobs, $3mg$, and the lower thread holds the lower bob, $mg$.

(b) On bob 1 the upper thread pulls sideways with $-3mg\,x_1/L$, and the lower thread with $mg(x_2 - x_1)/L$. On bob 2 the lower thread pulls with $-mg(x_2 - x_1)/L$. This gives the matrices of the answer.

(c) With $\lambda = \omega^2/\omega_0^2$, $\det\begin{pmatrix} 4 - 2\lambda & -1 \\ -1 & 1 - \lambda \end{pmatrix} = 2\lambda^2 - 6\lambda + 3 = 0$, so $\lambda = (3 \mp \sqrt3)/2 = 0.634$ and $2.366$, and $\omega = 0.796\,\omega_0$ and $1.538\,\omega_0$. The second row gives $x_2/x_1 = 1/(1 - \lambda) = 1 + \sqrt3 = 2.73$ and $1 - \sqrt3 = -0.73$. A heavier upper bob makes the slow mode faster and the fast mode slower than in @der:cpl-double-pendulum.
:::

::: answer exr:cpl-three-blocks
(b) $\omega = \sqrt{2 - \sqrt2}\,\omega_0$, $\sqrt2\,\omega_0$ and $\sqrt{2 + \sqrt2}\,\omega_0$, with $\omega_0 = \sqrt{k/m}$. (c) $(1, \sqrt2, 1)$, $(1, 0, -1)$ and $(1, -\sqrt2, 1)$. (d) The middle mode.
:::

::: hint exr:cpl-three-blocks
The matrix has 2 on its diagonal and $-1$ next to it, times $k$. Expand the determinant along the first row, and look for a common factor $2 - \lambda$. For the shapes, try motions that are symmetric or antisymmetric under the reflection that exchanges blocks 1 and 3.
:::

::: answer exr:cpl-tuning-fork
(a) \qty{439.2}{Hz} or \qty{440.8}{Hz}. (b) \qty{439.2}{Hz}.
:::

::: solution exr:cpl-tuning-fork
(a) $f_\mathrm{b} = 4/\qty{5.0}{s} = \qty{0.80}{Hz}$, so the second fork has $\qty{440}{Hz} \pm \qty{0.80}{Hz}$. (b) The wax lowers the frequency. If the fork were at \qty{440.8}{Hz}, it would move toward \qty{440}{Hz}, and the beats would become slower. They become faster, so the fork moves away from \qty{440}{Hz}, and it was at \qty{439.2}{Hz}.
:::

::: answer exr:cpl-piano
About $5 \times 10^{-4}$, or \qty{0.05}{\%}.
:::

::: solution exr:cpl-piano
A beat of one in \qty{5}{s} is $f_\mathrm{b} = \qty{0.2}{Hz}$. The tuner hears any larger difference and corrects it. So the strings differ by at most about $\qty{0.2}{Hz}/\qty{440}{Hz} = 5 \times 10^{-4}$ of the frequency.
:::

::: answer exr:cpl-coupling-energy
(b) A pure mode 2, at its turning points.
:::

::: solution exr:cpl-coupling-energy
(a) The energy of the coupling spring is $U_\mathrm{c} = \tfrac12 k_\mathrm{c}(x_2 - x_1)^2 = \tfrac12 k_\mathrm{c}q_2^2$, and for this start $q_2 = A\cos\omega_2 t$, so $U_\mathrm{c} \le \tfrac12 k_\mathrm{c}A^2$. At the start, the outer spring of block 1 and the coupling spring are both stretched by $A$, and nothing moves, so $E = \tfrac12(k + k_\mathrm{c})A^2$. The energy is constant, so $U_\mathrm{c}/E \le k_\mathrm{c}/(k + k_\mathrm{c})$.

(b) By @eq:cpl-mode-energy, $E \ge E_{q_2} \ge \tfrac14(k + 2k_\mathrm{c})q_2^2$. So $U_\mathrm{c}/E \le \tfrac12 k_\mathrm{c}q_2^2/(\tfrac14(k + 2k_\mathrm{c})q_2^2) = 2k_\mathrm{c}/(k + 2k_\mathrm{c})$. The two inequalities are equalities when $E_{q_1} = 0$ and $\dot q_2 = 0$: a pure mode 2 at the instants when the blocks are at their largest displacements.
:::

::: answer exr:cpl-damped-beats
(a) $T_\mathrm{b} \approx \qty{40}{s}$, a swing takes \qty{1.50}{s}, and the largest swings are about 8.0, 6.4 and \qty{5.1}{cm}. (b) $Q \approx 380$. (c) $\varepsilon \approx 0.038$. (d) After about 4.5 beat periods, \qty{180}{s}.
:::

::: solution exr:cpl-damped-beats
(a) The swing of the pendulum dies to zero at about 20, 60 and \qty{100}{s}, so $T_\mathrm{b} \approx \qty{40}{s}$. There are about 27 swings in each beat period, so a swing takes $\qty{40}{s}/27 \approx \qty{1.50}{s}$. The largest swings are at 0, 40 and \qty{80}{s}.

(b) The largest swing falls by the factor $6.4/8.0 = 0.80$ in each beat period. With the damping of Chapter 2 the amplitude falls as $e^{-\gamma t/2}$, so $\gamma = 2\ln(1.25)/(\qty{40}{s}) = \qty{0.0112}{1/s}$. With $\bar\omega = 2\pi/(\qty{1.50}{s}) = \qty{4.19}{rad/s}$, $Q = \bar\omega/\gamma \approx 380$. The beats and the damping do not mix: each mode decays at the same rate, so the whole record decays as $e^{-\gamma t/2}$.

(c) By @eq:cpl-weak, $\varepsilon \approx T_0/T_\mathrm{b} = \qty{1.50}{s}/\qty{40}{s} = 0.038$.

(d) The amplitude falls to $1/e$ at $t = 2/\gamma = \qty{180}{s}$, after about 4.5 beat periods. A weaker coupling, with a longer beat period, would show fewer beats before the swing dies away.
:::

::: answer exr:cpl-co2-k
$k = \qty{1.42e3}{N/m}$, \qty{15}{\%} less than the \qty{1.68e3}{N/m} of the symmetric stretch.
:::

::: solution exr:cpl-co2-k
$f_\mathrm{a} = c\tilde\nu_\mathrm{a} = \qty{70.4}{THz}$. By @eq:cpl-co2, $k = m_\mathrm{O}(2\pi f_\mathrm{a})^2/(1 + 2m_\mathrm{O}/m_\mathrm{C})$, with $m_\mathrm{O} = \qty{2.66e-26}{kg}$ and $1 + 2m_\mathrm{O}/m_\mathrm{C} = 3.667$. This gives $k = \qty{1.42e3}{N/m}$. One spring constant cannot fit both stretches, so the model leaves out some physics: the direct coupling between the two bonds, and the mixing of the symmetric stretch with the bend.
:::

::: answer exr:cpl-avoided-data
(a) About \qty{0.015}{Hz}, at $L_\mathrm{b} = \qty{1.00}{m}$. (b) $\Omega_\mathrm{c} \approx \qty{0.55}{rad/s}$. (c) $\varepsilon \approx 0.03$.
:::

::: solution exr:cpl-avoided-data
(a) At $L_\mathrm{b} = \qty{1.00}{m}$, where the two pendulums have the same length, $f_+ \approx \qty{0.513}{Hz}$ and $f_- \approx \qty{0.498}{Hz}$, so the gap is about \qty{0.015}{Hz}. Elsewhere the gap is larger.

(b) At the smallest gap $\Omega_\mathrm{a} = \Omega_\mathrm{b}$, and @eq:cpl-avoided gives $\omega_+^2 - \omega_-^2 = 2\Omega_\mathrm{c}^2$. So $\Omega_\mathrm{c}^2 = \tfrac12(2\pi)^2(f_+^2 - f_-^2) = \qty{0.30}{rad^2/s^2}$, and $\Omega_\mathrm{c} \approx \qty{0.55}{rad/s}$. The gap is the difference of two close readings, so this is good to about 15 percent.

(c) At the smallest gap $\omega_-^2 = \Omega_\mathrm{a}^2 - \Omega_\mathrm{c}^2 = k/m$, the frequency of one pendulum by itself. So $\varepsilon = k_\mathrm{c}/k = \Omega_\mathrm{c}^2/\omega_-^2 = 0.30/(2\pi \times \qty{0.498}{Hz})^2 \approx 0.03$.
:::

::: answer exr:cpl-lab-design
(a) $d \approx \qty{0.72}{m}$. (b) The swings die away in a few minutes, and the threads must then agree within about \qty{1}{mm}.
:::

::: hint exr:cpl-lab-design
(a) Find $\omega_1$ from @eq:cpl-lab-modes, add $2\pi/T_\mathrm{b}$ to get $\omega_2$, and solve the formula for $\omega_2$ for $d$. (b) Compare five minutes with the time in which the swing of a bottle in air falls to $1/e$, and use @eq:cpl-weak to find the coupling ratio. Two threads that differ by $\delta L$ tune the bottles apart by about $\delta L/2L$.
:::
