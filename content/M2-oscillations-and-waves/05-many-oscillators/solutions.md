---
title: Solutions
---

## Check yourself

::: answer chk:chn-ready
1. $\omega_1 = \sqrt{k/m}$ and $\omega_2 = \sqrt{3k/m}$, because the coupling spring has $k_\mathrm{c} = k$.
2. An eigenvalue $s$ makes $\det\begin{pmatrix} 2 - s & -1 \\ -1 & 2 - s \end{pmatrix} = (2 - s)^2 - 1 = 0$, so the eigenvalues are 1, with the eigenvector $(1, 1)$, and 3, with $(1, -1)$.
3. $\sin(\alpha + \beta) + \sin(\alpha - \beta) = 2\sin\alpha\cos\beta$.
4. $F_\mathrm{T}\sin\theta \approx F_\mathrm{T}\theta = \qty{6.0}{N} \times 0.050 = \qty{0.30}{N}$.
:::

::: answer chk:chn-forces
With $y_0 = y_5 = 0$, @eq:chn-chain gives the forces $\kappa(y_{j+1} - 2y_j + y_{j-1})$: \qty{+0.50}{N} on block 1, \qty{-1.0}{N} on block 2, \qty{-1.0}{N} on block 3 and \qty{+0.50}{N} on block 4. Blocks 2 and 3 are pulled toward equilibrium. Blocks 1 and 4 are pushed further out, because they lie below the straight line through their neighbours.
:::

::: answer chk:chn-kappa
$\kappa = \qty{20}{N}/\qty{0.10}{m} = \qty{200}{N/m}$, and $\omega_0 = \sqrt{\qty{200}{N/m}/\qty{0.010}{kg}} = \qty{141}{rad/s}$.
:::

::: answer chk:chn-four
(a) $u_{2j} = \sin(2j\pi/5)$: $(0.951, 0.588, -0.588, -0.951)$. It changes sign once, between blocks 2 and 3. (b) $\omega_2/\omega_0 = 2\sin(\pi/5) = 1.176$. The row of block 1 gives $\kappa(u_2 - 2u_1) = -1.314\,\kappa$, and $-m\omega_2^2u_1 = -1.382 \times 0.951\,\kappa = -1.314\,\kappa$, the same.
:::

::: answer chk:chn-dispersion
(a) $\lambda = \qty{40}{cm}$: $ka = 0.314$, and $\omega = 2\omega_0\sin(0.157) = \qty{31}{rad/s}$. $\lambda = \qty{4.0}{cm} = 2a$: $ka = \pi$, and $\omega = 2\omega_0 = \qty{200}{rad/s}$, the cut-off. (b) $k = 2\pi/\qty{3.0}{cm}$ is above $\pi/a$. The wave with $k' = 2\pi/a - k$ has $1/\lambda' = 1/a - 1/\lambda$, so $\lambda' = \qty{6.0}{cm}$.
:::

::: answer chk:chn-three-start
(a) $q_n(0) = \frac24\sin(n\pi/4) \times \qty{1.0}{cm}$: \qty{0.35}{cm}, \qty{0.50}{cm} and \qty{0.35}{cm}. (b) The shares are in the ratio of $\omega_n^2q_n(0)^2$, that is \qty{7.3}{\%}, \qty{50}{\%} and \qty{42.7}{\%}. Mode 2 has the largest share.
:::

::: answer chk:chn-symmetry
(a) The start is antisymmetric, so only the even modes 2, 4 and 6 take part. (b) $ka = 2\pi p/6$ for $p = -2$ to 3: $0$, $\pm\pi/3$, $\pm2\pi/3$ and $\pi$. There are four different frequencies: $0$, $\omega_0$, $1.732\,\omega_0$ and $2\omega_0$.
:::

## Problems

::: answer exr:chn-two-check
(a) and (b) $f_1 = \qty{1.59}{Hz}$ and $f_2 = \qty{2.76}{Hz}$.
:::

::: solution exr:chn-two-check
(a) $\omega_0 = \sqrt{\qty{20}{N/m}/\qty{0.20}{kg}} = \qty{10}{rad/s}$. For $N = 2$, $\omega_1 = 2\omega_0\sin 30^\circ = \qty{10.0}{rad/s}$ and $\omega_2 = 2\omega_0\sin 60^\circ = \qty{17.3}{rad/s}$, so $f_1 = \qty{1.59}{Hz}$ and $f_2 = \qty{2.76}{Hz}$. (b) With $k = k_\mathrm{c} = \qty{20}{N/m}$, $\omega_1 = \sqrt{k/m} = \qty{10.0}{rad/s}$ and $\omega_2 = \sqrt{3k/m} = \qty{17.3}{rad/s}$. The two methods agree, because $2\sin 60^\circ = \sqrt3$.
:::

::: answer exr:chn-tension
(a) \qty{48.7}{N}. (b) No: $f_{10}/f_1 = 6.96$ at any tension.
:::

::: solution exr:chn-tension
(a) Every $\omega_n$ is proportional to $\omega_0 = \sqrt{F_\mathrm{T}/(am)}$, so to $\sqrt{F_\mathrm{T}}$. Then $F_\mathrm{T} = \qty{20}{N} \times (10.0/6.41)^2 = \qty{48.7}{N}$. (b) The ratio $f_{10}/f_1 = \sin(10\pi/22)/\sin(\pi/22) = 6.96$ contains only $N$. The tension raises all the modes by the same factor.
:::

::: answer exr:chn-four
(b) $(0.951, 0.588, -0.588, -0.951)$, with the eigenvalue $1.382\,\kappa/m$. (c) $\omega_n/\omega_0 = 0.618$, 1.176, 1.618 and 1.902. Mode 3 is the golden ratio, and mode 1 is the golden ratio minus 1.
:::

::: solution exr:chn-four
(a) $\mathsf{K} = \kappa$ times the matrix with the rows $(2, -1, 0, 0)$, $(-1, 2, -1, 0)$, $(0, -1, 2, -1)$ and $(0, 0, -1, 2)$. (b) $u_{2j} = \sin(2j\pi/5)$ gives $(0.951, 0.588, -0.588, -0.951)$. Then $\mathsf{K}\mathbf{u}/\kappa = (1.314, 0.813, -0.813, -1.314)$, which is $1.382\,\mathbf{u}$ in each row. The eigenvalue of $\mathsf{K}/m$ is $1.382\,\kappa/m = 4\sin^2(\pi/5)\,\kappa/m$. (c) $2\sin(n\pi/10)$ gives 0.618, 1.176, 1.618 and 1.902. With $(1 + \sqrt5)/2 = 1.618$, $2\sin 54^\circ$ is the golden ratio and $2\sin 18^\circ = 0.618$ is the golden ratio minus 1.
:::

::: answer exr:chn-shape-read
(a) Mode 3. (b) $\omega/\omega_0 = 1.11$. (c) \qty{17.7}{Hz}.
:::

::: solution exr:chn-shape-read
(a) The beads change sign twice along the cord, and they follow a sine with one and a half waves between the posts, so $n = 3$. The values $\sin(3j\pi/8)$, 0.92, 0.71, $-0.38$, $-1$, $-0.38$, 0.71, 0.92, match the picture. (b) $\omega_3/\omega_0 = 2\sin(3\pi/16) = 1.11$. (c) $\kappa = \qty{5.0}{N}/\qty{0.10}{m} = \qty{50}{N/m}$ and $\omega_0 = \sqrt{\qty{50}{N/m}/\qty{0.0050}{kg}} = \qty{100}{rad/s}$, so $\omega_3 = \qty{111}{rad/s}$ and $f_3 = \qty{17.7}{Hz}$.
:::

::: answer exr:chn-spectrum
(b) $\omega_0 = \qty{64.6}{rad/s}$. (c) $F_\mathrm{T} = \qty{4.0}{N}$.
:::

::: solution exr:chn-spectrum
(a) $nf_1$ would be 4.6, 9.2, 13.8, 18.4, 23.0 and \qty{27.6}{Hz}. From mode 3 on the measured values are far below, more than the error of \qty{0.2}{Hz}: $f_6$ is \qty{27}{\%} low. (b) By @eq:chn-omega-n, $f_n = (\omega_0/\pi)\sin(n\pi/14)$ for $N = 6$. The values $\sin(n\pi/14)$ are 0.223, 0.434, 0.623, 0.782, 0.901 and 0.975. The best line through the origin has the slope $\sum f_ns_n/\sum s_n^2 = \qty{20.5}{Hz}$, where $s_n$ is the sine, and the points lie within \qty{0.15}{Hz} of it. So $\omega_0 = \pi \times \qty{20.5}{Hz} = \qty{64.6}{rad/s}$. (c) $\kappa = m\omega_0^2 = \qty{0.0080}{kg} \times (\qty{64.6}{rad/s})^2 = \qty{33.3}{N/m}$, and $F_\mathrm{T} = \kappa a = \qty{4.0}{N}$.
:::

::: answer exr:chn-heavy-middle
(a) $\omega = \sqrt2\,\omega_0 = 1.414\,\omega_0$. (b) With $y_1 = y_3$: $\omega = 0.618\,\omega_0$ with $y_2 = 1.618\,y_1$, and $\omega = 1.618\,\omega_0$ with $y_2 = -0.618\,y_1$. (c) Three equal beads have $0.765\,\omega_0$, $1.414\,\omega_0$ and $1.848\,\omega_0$. The mode with bead 2 at rest does not change.
:::

::: solution exr:chn-heavy-middle
(a) With $y_2 = 0$ and $y_3 = -y_1$, bead 1 obeys $m\ddot y_1 = \kappa(y_2 - 2y_1) = -2\kappa y_1$, so $\omega^2 = 2\kappa/m$. Bead 2 feels the force $\kappa(y_1 - 2y_2 + y_3) = 0$, so it stays at rest, and bead 3 mirrors bead 1. (b) A symmetric mode has $y_1 = y_3 = A\cos\omega t$ and $y_2 = B\cos\omega t$. Let $s = \omega^2/\omega_0^2$. Bead 1 gives $sA = 2A - B$, and bead 2, of mass $2m$, gives $2sB = 2B - 2A$. So $B = (2 - s)A$ and $s(2 - s) = 1 - s$, that is $s^2 - 3s + 1 = 0$. The roots are $s = (3 \mp \sqrt5)/2 = 0.382$ and 2.618. Then $\omega = 0.618\,\omega_0$ with $B = 1.618A$, and $\omega = 1.618\,\omega_0$ with $B = -0.618A$. (c) By @eq:chn-omega-n with $N = 3$, $\omega_n = 2\omega_0\sin(n\pi/8)$: $0.765\,\omega_0$, $1.414\,\omega_0$ and $1.848\,\omega_0$. The heavy middle bead lowers both symmetric modes. In the antisymmetric mode it does not move, so its mass does not matter.
:::

::: answer exr:chn-metal
About \qty{5e12}{Hz}, some $10^8$ times the highest frequency that you can hear.
:::

::: solution exr:chn-metal
Long waves move at $v = a\omega_0$ (@eq:chn-long-wave), so $\omega_0 = v/a$ and $\omega_\mathrm{max} = 2v/a = 2 \times \qty{4e3}{m/s}/\qty{0.25e-9}{m} = \qty{3e13}{rad/s}$. That is $f_\mathrm{max} \approx \qty{5e12}{Hz}$. The ear hears up to about \qty{20}{kHz}, so the cut-off is about $2.5 \times 10^8$ times higher. Every sound that we hear is a long wave for the atoms.
:::

::: answer exr:chn-alias
(a) \qty{30}{cm}. (b) \qty{50}{rad/s}.
:::

::: solution exr:chn-alias
(a) $k = 2\pi/\qty{6.0}{cm}$ is above $\pi/a = 2\pi/\qty{10}{cm}$. The wave with $k' = 2\pi/a - k$ gives the same displacements, and $1/\lambda' = 1/a - 1/\lambda = (20.0 - 16.7)\,\mathrm{m^{-1}}$, so $\lambda' = \qty{30}{cm}$. (b) $k'a = 2\pi \times 5/30 = \pi/3$, so $\omega = 2\omega_0\sin(\pi/6) = \omega_0 = \qty{50}{rad/s}$.
:::

::: answer exr:chn-evanescent
(a) $r = 0.533$. (b) About 8 blocks: block 7 still has \qty{1.2}{\%} of the swing of the end, and block 8 has \qty{0.65}{\%}. (c) $r \to 1$, so the motion reaches further and further along the chain.
:::

::: hint exr:chn-evanescent
Put $y_j = A(-r)^j\cos\omega t$ into @eq:chn-chain as in @sec:chn-dispersion, and solve $r^2 - (\omega^2/\omega_0^2 - 2)\,r + 1 = 0$. The swing of block $n$ is $r^n$ times the swing of the end. For (c), the product of the two roots is 1, and they meet at $r = 1$ when $\omega = 2\omega_0$.
:::

::: answer exr:chn-dispersion-read
(a) $v = \qty{0.80}{m/s}$. (b) $\omega_0 = \qty{4.0}{rad/s}$. The cut-off is \qty{8.0}{rad/s}, at $k = \pi/a = \qty{15.7}{rad/m}$. (c) $\omega_6 = \qty{5.7}{rad/s}$, which agrees with the plot within its error bar.
:::

::: solution exr:chn-dispersion-read
(a) $k_1 = \pi/\qty{2.40}{m} = \qty{1.31}{rad/m}$ and $k_2 = \qty{2.62}{rad/m}$. The points give $\omega_1/k_1 = \qty{1.04}{rad/s}/\qty{1.31}{rad/m} = \qty{0.795}{m/s}$ and $\omega_2/k_2 = \qty{2.09}{rad/s}/\qty{2.62}{rad/m} = \qty{0.798}{m/s}$, so $v = \qty{0.80}{m/s}$. (b) $\omega_0 = v/a = \qty{4.0}{rad/s}$, so the cut-off is $2\omega_0 = \qty{8.0}{rad/s}$, at $k = \pi/a = \qty{15.7}{rad/m}$. This would be mode 12, which a chain of eleven gliders does not have. (c) $k_6 = \qty{7.85}{rad/m}$ and $k_6a/2 = \pi/4$, so $\omega_6 = 2 \times \qty{4.0}{rad/s} \times \sin 45^\circ = \qty{5.7}{rad/s}$. The plot shows \qty{5.68}{rad/s}.
:::

::: answer exr:chn-pendulum-row
(c) From \qty{0.705}{Hz} to \qty{1.00}{Hz}. The modes of the ten pendulums lie between \qty{0.712}{Hz} and \qty{0.997}{Hz}. A shake at \qty{0.5}{Hz} does not travel: each bob swings about 0.27 times as far as the one before.
:::

::: solution exr:chn-pendulum-row
(a) For a small angle, gravity pulls a bob back with $-(mg/\ell)\,y_j$, as for the pendulums of @sec:cpl-equations, and the springs add $\kappa(y_{j+1} - 2y_j + y_{j-1})$. (b) Put $y_j = u_j\cos\omega t$ with $u_j = \sin j\theta$. By @der:chn-sine-modes the springs give $-4\kappa\sin^2(\theta/2)\,u_j$, so $-m\omega^2 = -mg/\ell - 4\kappa\sin^2(\theta/2)$, and $\omega_n^2 = g/\ell + \omega_n'^2$. The ends fix $\theta = n\pi/11$ as before. (c) $\sqrt{g/\ell} = \qty{4.43}{rad/s}$, or \qty{0.705}{Hz}, and $\sqrt{g/\ell + 4\kappa/m} = \qty{6.29}{rad/s}$, or \qty{1.00}{Hz}. The machine has a lower cut-off too. Below it, $y_j = Ar^j\cos\omega t$ gives $r + 1/r = 2 + (g/\ell - \omega^2)\,m/\kappa = 3.95$ at \qty{0.5}{Hz}, so $r = 0.27$, and the motion dies out with all bobs on the same side.
:::

::: answer exr:chn-struck
(a) $\dot q_n(0) = \frac25\sin(n\pi/5)\,v_0$: $0.235\,v_0$, $0.380\,v_0$, $0.380\,v_0$ and $0.235\,v_0$. (b) \qty{13.8}{\%}, \qty{36.2}{\%}, \qty{36.2}{\%} and \qty{13.8}{\%}. Modes $n$ and $5 - n$ share equally.
:::

::: solution exr:chn-struck
(a) The start velocities are $(v_0, 0, 0, 0)$, and the sum of @eq:chn-coefficients has one term: $\dot q_n(0) = \frac25 u_{n1}v_0 = \frac25\sin(n\pi/5)\,v_0$. (b) At the start all $q_n$ are zero, so by @eq:chn-mode-energy $E_n = \frac54 m\dot q_n(0)^2$, in proportion to $\sin^2(n\pi/5)$. These are 0.345, 0.905, 0.905 and 0.345, with the sum $(N + 1)/2 = 2.5$, so the shares are \qty{13.8}{\%}, \qty{36.2}{\%}, \qty{36.2}{\%} and \qty{13.8}{\%}. The sum of the energies is $\frac12 mv_0^2$. Modes $n$ and $5 - n$ share equally because $\sin(n\pi/5) = \sin((5 - n)\pi/5)$.
:::

::: answer exr:chn-energy-read
(a) Block 2, 4 or 6. (b) Block 2 or block 6. The shares cannot tell these two apart.
:::

::: solution exr:chn-energy-read
(a) The start puts $q_n(0) \propto u_{nj}$ into mode $n$, where $j$ is the displaced block. Mode 4 has $u_{4j} = \sin(j\pi/2)$, which is zero for $j = 2$, 4 and 6. (b) Block 4 is the middle block, so by @eq:chn-mirror it would also leave the antisymmetric modes 2 and 6 empty. They have energy, so the block is 2 or 6. Blocks 2 and 6 are mirror images: by @eq:chn-mirror their $u_{nj}$ differ only in sign, so the shares, which go as $u_{nj}^2$, are the same. For block 2 the shares in the ratio $\sin^2(n\pi/16)\sin^2(n\pi/4)$ are 1.0, 7.3, 7.7, 0, 17.3, 42.7 and \qty{24.0}{\%}, as in the figure.
:::

::: answer exr:chn-ring-four
(a) $ka = 0$, $\pm\pi/2$ and $\pi$, with $\omega = 0$, $\sqrt2\,\omega_0$ (two modes) and $2\omega_0$.
:::

::: solution exr:chn-ring-four
(a) A ring of four has $ka = 2\pi p/4$ with $p = -1$, 0, 1 and 2. @eq:chn-dispersion gives $\omega = 0$ for $p = 0$, $2\omega_0\sin(\pi/4) = \sqrt2\,\omega_0$ for $p = \pm1$, and $2\omega_0$ for $p = 2$. (b) $p = 0$: all four arrows equal, so the ring turns as a whole. $\sqrt2\,\omega_0$: two standing shapes, $(1, 0, -1, 0)$ and $(0, 1, 0, -1)$, or the two waves that travel around the ring. $2\omega_0$: $(1, -1, 1, -1)$, neighbours opposite. (c) In the last shape block 1 has the displacement $y$ and both neighbours $-y$. Its two springs are each stretched by $2y$, so the force is $-4\kappa y$, and $\omega^2 = 4\kappa/m$.
:::

::: answer exr:chn-building
(b) $\omega_n = 2\omega_0\sin\dfrac{(2n - 1)\pi}{2(2N + 1)}$. (c) $f_1 = \qty{1.06}{Hz}$, close to the rule, \qty{1}{Hz}.
:::

::: hint exr:chn-building
The top floor has a spring only below it, so $m\ddot y_N = -\kappa(y_N - y_{N-1})$. Compare it with @eq:chn-chain for $j = N$. With $u_j = \sin j\theta$ the condition $u_{N+1} = u_N$ needs $\sin(N + 1)\theta = \sin N\theta$, which holds when $(N + 1)\theta = \pi - N\theta$. For (c), $\omega_0 = \sqrt{\kappa/m} = \qty{44.7}{rad/s}$ and $N = 10$.
:::

::: answer exr:chn-ringdown
(a) $f_2 = \qty{6.85}{Hz}$. (b) $\omega_0 = \qty{36.6}{rad/s}$. (c) $F_\mathrm{T} = \qty{3.0}{N}$.
:::

::: solution exr:chn-ringdown
(a) The two maxima lie at \qty{0.20}{s} and \qty{1.66}{s}, so 10 swings take \qty{1.46}{s}. Then $f_2 = 10/\qty{1.46}{s} = \qty{6.85}{Hz}$, and $\omega_2 = 2\pi f_2 = \qty{43.0}{rad/s}$. (b) For $N = 4$, $\omega_2 = 2\omega_0\sin(2\pi/10) = 1.176\,\omega_0$, so $\omega_0 = \qty{36.6}{rad/s}$. (c) $\omega_0^2 = \kappa/m = F_\mathrm{T}/(ma)$, so $F_\mathrm{T} = ma\,\omega_0^2 = \qty{0.015}{kg} \times \qty{0.15}{m} \times (\qty{36.6}{rad/s})^2 = \qty{3.0}{N}$.
:::

::: answer exr:chn-hand-drive
(a) $F_\mathrm{T} = \qty{1.1}{N}$. (b) $mg/F_\mathrm{T} = \qty{0.18}{rad}$ and $s = \qty{17}{cm}$. The steepest pieces have the slope \qty{0.46}{rad}, and the sag raises the tension by about 30 percent, so the chain model fails. (c) The same beads at the same tension, \qty{2.5}{N}, with the spacing $a = \qty{0.46}{m}$, so the clamps are \qty{2.7}{m} apart.
:::

::: hint exr:chn-hand-drive
(a) For the same beads and spacing, $f_n$ grows as $\sqrt{F_\mathrm{T}}$, and the lab measured $f_5 = \qty{7.51}{Hz}$ at \qty{2.48}{N}. (b) Compare the steepest slope, $2.5\,mg/F_\mathrm{T}$, with the \qty{0.21}{rad} of the lab. Find $\Delta L$ and the rise of the tension $k_\mathrm{b}\Delta L$. (c) Eliminate $F_\mathrm{T}/m$ between $\theta = mg/F_\mathrm{T}$ and $\omega_0^2 = F_\mathrm{T}/(ma)$. For $f_5 = \qty{5.0}{Hz}$, $\omega_0 = \pi f_5/\sin 75^\circ = \qty{16.3}{rad/s}$. A larger spacing lowers $\omega_0$ and keeps the angle.
:::
